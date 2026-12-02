"""X2 - replay storico in due tempi (stesso codice del motore).

1. ``build_ledger``: per ogni mercato e ogni candela da 15 minuti chiusa, i candidati delle strategie e l'esito
   simulato di OGNI modalita' d'ingresso (regole d'uscita vere, costi, funding). E' il Ghost storico: non dipende dal
   portafoglio e diventa il campione per il filtro quantitativo.
2. ``run_portfolio``: scorre il registro in ordine di tempo con ``X2Engine``: il libro degli esiti riceve un esito
   solo DOPO la sua conclusione (nessuna informazione dal futuro), poi valore atteso, modalita', profilo di rischio,
   tetti del portafoglio e protezione dei profitti decidono che cosa si apre davvero.

Limiti dichiarati: candele da 5 minuti (non il libro ordini); nessuno storico di open interest e flussi (S5 usa il solo
funding); dimensionamento sul capitale di riferimento (i profitti oltre il capitale iniziale non si reinvestono, come
il salvadanaio); niente modello di liquidita' oltre spread/penetrazione fissi.
"""
from __future__ import annotations

import heapq
from bisect import bisect_left
from dataclasses import dataclass, field
from typing import Optional

from backend.v3.x2.data import H1, H4, M15, Series, aggregate
from backend.v3.x2.engine import DAY_MS, OutcomeBook, Portfolio, X2Config, X2Engine
from backend.v3.x2.features import build_frame, feature_row, regime_at
from backend.v3.x2.sim import CostModel, Outcome, simulate
from backend.v3.x2.strategies import ENTRY_MODES, Candidate, StrategyParams, candidates_at, cross_section


@dataclass
class Row:
    cand: Candidate
    outcomes: dict                     # modalita' -> Outcome


def build_ledger(universe: dict, *, params: Optional[StrategyParams] = None, cost: Optional[CostModel] = None,
                 funding: Optional[dict] = None, start_ms: Optional[int] = None, end_ms: Optional[int] = None,
                 strategies=None) -> list:
    """``universe`` = {simbolo: Series a 5 minuti}. Ritorna le righe in ordine di istante di decisione."""
    p, cost, funding = params or StrategyParams(), cost or CostModel(), funding or {}
    frames, idx_of, s5_idx = {}, {}, {}
    for sym, s5 in universe.items():
        s15 = aggregate(s5, M15)
        frames[sym] = build_frame(s15, aggregate(s5, H1), aggregate(s5, H4), funding.get(sym))
        idx_of[sym] = {t: i for i, t in enumerate(frames[sym]["T"])}
        s5_idx[sym] = s5.t
    times = sorted({t for sym in frames for t in frames[sym]["T"]})
    last, rows = {}, []
    kw = {} if strategies is None else {"enabled": tuple(strategies)}
    for T in times:
        if (start_ms is not None and T < start_ms) or (end_ms is not None and T >= end_ms):
            continue
        idx = {sym: idx_of[sym][T] for sym in frames if T in idx_of[sym]}
        xs = cross_section(frames, idx)
        for sym in sorted(idx):
            f, i = frames[sym], idx[sym]
            if not f["ok"][i]:
                continue
            regime = regime_at(f, i)
            feats = None
            for cand in candidates_at(sym, f, i, regime, xs.get(sym, {}), p, {}, **kw):
                if T - last.get(cand.key, -10**18) < p.cooldown_bars * M15:
                    continue                                    # stesso segnale ripetuto: un solo candidato
                last[cand.key] = T
                if feats is None:
                    feats = feature_row(f, i)
                    feats.update(rs=xs.get(sym, {}).get("rs"), breadth=xs.get(sym, {}).get("breadth"),
                                 btc_trend1h=xs.get(sym, {}).get("btc_trend1h"), hour=(T // 3_600_000) % 24)
                cand.features.update(feats)
                cand.features["stop_bp"] = cand.stop_bp
                k0 = bisect_left(s5_idx[sym], T)
                rows.append(Row(cand, {m: simulate(universe[sym], k0, cand, m, cost, funding.get(sym))
                                       for m in ENTRY_MODES}))
    return rows


@dataclass
class Trade:
    symbol: str
    strategy: str
    side: int
    regime: str
    mode: str
    profile: str
    explore: bool
    at_ms: int
    exit_ms: int
    risk_usd: float
    notional: float
    pnl: float
    fees: float
    funding: float
    slippage: float
    r_net: float
    reason: str
    ev: float
    mfe_r: float
    profit_mode: str


@dataclass
class Result:
    trades: list = field(default_factory=list)
    skips: dict = field(default_factory=dict)          # codice -> conteggio
    unfilled: list = field(default_factory=list)       # (strategia, modalita', R dell'ingresso a mercato)
    days: list = field(default_factory=list)           # (giorno, realizzato, massimo realizzato, aperture, bloccato)
    equity_curve: list = field(default_factory=list)   # (ms, equity realizzata)
    truncated: int = 0
    initial_equity: float = 0.0
    start_ms: int = 0
    end_ms: int = 0


def run_portfolio(rows: list, cfg: X2Config, *, initial_equity: float = 2000.0, cost: Optional[CostModel] = None,
                  compound: bool = False, max_leverage: int = 50, max_margin_usd: float = 400.0,
                  min_equity: float = 1400.0, trade_from_ms: Optional[int] = None) -> Result:
    """``trade_from_ms``: prima di questo istante i candidati insegnano soltanto (avvio a caldo dal Ghost storico,
    come avverra' in produzione: il libro degli esiti si carica dallo storico, non si esplora alla cieca)."""
    cost = cost or CostModel()
    eng = X2Engine(cfg, OutcomeBook(cfg.half_life_days, cfg.prior_k))
    res = Result(initial_equity=initial_equity)
    equity = initial_equity
    learn: list = []                                    # (ms, n, riga, modalita'): esiti in attesa di conclusione
    events: list = []                                   # (ms, n, posizione, indice della gamba)
    open_pos: dict = {}                                 # simbolo -> posizione
    pending: dict = {}                                  # simbolo -> (scadenza, rischio, lato)
    seq = 0
    day_peak = 0.0
    day_opens = 0

    def flush_day() -> None:
        if eng.day.day >= 0:
            res.days.append((eng.day.day, eng.day.realized, day_peak, day_opens,
                             eng.day.locked or eng.day.floor > 0))

    def roll(ms: int) -> None:
        nonlocal day_peak, day_opens
        if eng.day_of(ms) != eng.day.day:
            flush_day()
            eng.roll_day(ms, equity)
            day_peak, day_opens = 0.0, 0

    def advance(to_ms: int) -> None:
        """Realizza in ordine di tempo cio' che e' accaduto fino a ``to_ms`` e aggiorna il libro degli esiti."""
        nonlocal equity, day_peak
        while events and events[0][0] <= to_ms:
            ms, _, pos, li = heapq.heappop(events)
            roll(ms)
            o = pos["out"]
            _, frac, px, why = o.legs[li]
            fill = o.fill_price
            gross = pos["notional"] * frac * (pos["side"] * (px - fill) / fill)
            fee_bp = 0.0 if why == "truncated" else cost.maker_bp if (why in ("partial", "take_profit")
                                                                     and cost.tp_maker) else cost.taker_bp
            fee = pos["notional"] * frac * fee_bp / 1e4 * px / fill
            last = li == len(o.legs) - 1
            fund = pos["notional"] * o.funding_frac if last else 0.0       # funding regolato alla chiusura (stima)
            realized = gross - fee - fund
            pos["pnl"] += realized
            pos["fees"] += fee
            pos["left"] -= frac
            equity += realized
            eng.on_realized(realized, pos["pnl"] if last else None)
            if last:
                open_pos.pop(pos["symbol"], None)
                if o.truncated:
                    res.truncated += 1
                res.trades.append(Trade(pos["symbol"], pos["strategy"], pos["side"], pos["regime"], pos["mode"],
                                        pos["profile"], pos["explore"], pos["at_ms"], ms, pos["risk_usd"],
                                        pos["notional"], pos["pnl"], pos["fees"], fund,
                                        pos["notional"] * o.slip_frac, pos["pnl"] / pos["risk_usd"], o.reason,
                                        pos["ev"], o.mfe_r, pos["profit_mode"]))
            day_peak = max(day_peak, eng.day.realized)
            res.equity_curve.append((ms, equity))
        for sym in [s for s, p in pending.items() if p[0] <= to_ms]:
            pending.pop(sym)
        while learn and learn[0][0] <= to_ms:
            ms, _, row, m = heapq.heappop(learn)
            o = row.outcomes[m]
            if o.filled and o.truncated:
                continue
            eng.book.add(row.cand.strategy, row.cand.side, row.cand.regime, m, ms, o.filled, o.r_net)

    def portfolio(at_ms: int) -> Portfolio:
        open_risk, side_risk, secured = 0.0, {1: 0.0, -1: 0.0}, 0.0
        for pos in open_pos.values():
            o = pos["out"]
            stop = o.stop_path[0][1]
            for ms, s in o.stop_path:
                if ms <= at_ms:
                    stop = s
            at_stop = pos["side"] * (stop - o.fill_price) / o.fill_price - cost.taker_bp / 1e4 - cost.slip_bp / 1e4
            worst = pos["notional"] * pos["left"] * at_stop
            secured += worst
            risk = max(0.0, -worst)
            open_risk += risk
            side_risk[pos["side"]] += risk
        for exp, risk, side in pending.values():
            open_risk += risk; side_risk[side] += risk; secured -= risk
        size_eq = equity if compound else min(equity, initial_equity)
        return Portfolio(size_eq, open_risk, side_risk, len(open_pos) + len(pending),
                         frozenset(open_pos) | frozenset(pending), secured)

    i, n = 0, len(rows)
    if n:
        res.start_ms = max(rows[0].cand.at_ms, trade_from_ms or 0)
    while i < n:
        T = rows[i].cand.at_ms
        j = i
        while j < n and rows[j].cand.at_ms == T:
            j += 1
        advance(T)
        roll(T)
        batch = rows[i:j]
        for row in batch:                               # ogni candidato insegna (Ghost), aperto o no
            for m, o in row.outcomes.items():
                when = o.exit_ms if o.filled else o.release_ms
                if when is not None:
                    seq += 1
                    heapq.heappush(learn, (when, seq, row, m))
        ranked = sorted(batch, key=lambda r: (-eng.choose_mode(r.cand)[1].ev_attempt, r.cand.symbol, r.cand.strategy))
        for row in ranked:
            cand = row.cand
            if trade_from_ms is not None and T < trade_from_ms:
                continue
            if equity < min_equity:                     # pavimento del capitale del RiskManager: nessuna apertura
                res.skips["risk_minimum_equity"] = res.skips.get("risk_minimum_equity", 0) + 1
                continue
            dec = eng.decide(cand, portfolio(T))
            if not dec.open:
                res.skips[dec.code] = res.skips.get(dec.code, 0) + 1
                continue
            o: Outcome = row.outcomes[dec.mode]
            pf = portfolio(T)
            risk_usd = pf.equity * dec.risk_fraction
            if not o.filled:
                if o.release_ms is None:
                    res.skips["x2_" + o.reason] = res.skips.get("x2_" + o.reason, 0) + 1
                    continue
                pending[cand.symbol] = (o.release_ms, risk_usd, cand.side)
                mk = row.outcomes["MARKET"]
                res.unfilled.append((cand.strategy, dec.mode, mk.r_net if mk.filled and not mk.truncated else None))
                continue
            notional = risk_usd / (o.stop_frac + cost.sizing_cost_bp / 1e4)
            cap = max_leverage * min(max_margin_usd, 0.20 * pf.equity)
            if notional > cap:
                notional, risk_usd = cap, cap * (o.stop_frac + cost.sizing_cost_bp / 1e4)
                res.skips["(margine al tetto: dimensione ridotta)"] = res.skips.get(
                    "(margine al tetto: dimensione ridotta)", 0) + 1
            entry_fee = notional * (cost.taker_bp if dec.mode == "MARKET" else cost.maker_bp) / 1e4
            equity -= entry_fee
            eng.on_realized(-entry_fee)
            pos = {"symbol": cand.symbol, "strategy": cand.strategy, "side": cand.side, "regime": cand.regime,
                   "mode": dec.mode, "profile": dec.profile, "explore": dec.explore, "at_ms": T, "out": o,
                   "risk_usd": risk_usd, "notional": notional, "pnl": -entry_fee, "fees": entry_fee, "left": 1.0,
                   "ev": dec.ev, "profit_mode": dec.profit_mode}
            open_pos[cand.symbol] = pos
            day_opens += 1
            for li, leg in enumerate(o.legs):
                seq += 1
                heapq.heappush(events, (leg[0], seq, pos, li))
        i = j
    res.end_ms = rows[-1].cand.at_ms if n else 0
    advance(10**18)
    flush_day()
    return res


def ghost_table(rows: list) -> dict:
    """Esito di tutti i candidati per strategia e modalita' (nessun portafoglio): il Ghost storico."""
    out: dict = {}
    for row in rows:
        for m, o in row.outcomes.items():
            a = out.setdefault((row.cand.strategy, m), {"n": 0, "filled": 0, "sum_r": 0.0, "wins": 0, "gp": 0.0, "gl": 0.0})
            if o.filled and o.truncated:
                continue
            a["n"] += 1
            if o.filled:
                a["filled"] += 1; a["sum_r"] += o.r_net
                a["wins"] += o.r_net > 0
                a["gp" if o.r_net > 0 else "gl"] += abs(o.r_net)
    return out


def split_days(start_ms: int, end_ms: int, holdout_fraction: float = 1 / 3) -> int:
    """Istante (inizio di giorno UTC) che separa lo sviluppo dal periodo di verifica finale, mai guardato prima."""
    cut = end_ms - int((end_ms - start_ms) * holdout_fraction)
    return cut - cut % DAY_MS
