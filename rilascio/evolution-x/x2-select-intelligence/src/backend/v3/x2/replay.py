"""X2 - replay storico in due tempi (stesso codice del motore).

1. ``build_ledger``: per ogni mercato e ogni candela da 15 minuti chiusa, i candidati delle strategie e l'esito
   simulato di OGNI modalita' d'ingresso (regole d'uscita vere, costi, funding). E' il Ghost storico: non dipende dal
   portafoglio e diventa il campione per il filtro quantitativo.
2. ``run_portfolio``: scorre il registro in ordine di tempo con ``X2Engine``: il libro degli esiti riceve un esito
   solo DOPO la sua conclusione (nessuna informazione dal futuro), poi valore atteso, modalita', profilo di rischio,
   tetti del portafoglio e protezione dei profitti decidono che cosa si apre davvero.

Limiti dichiarati: candele da 5 minuti (non il libro ordini); nessuno storico di open interest e flussi; il funding
e' modellato solo dove la fonte pubblica lo fornisce (ultimi 90 giorni: prima il costo di funding NON e' addebitato e
il rapporto lo dichiara); dimensionamento sul capitale di riferimento (i profitti oltre il capitale iniziale non si
reinvestono, come il salvadanaio); niente modello di liquidita' oltre spread/penetrazione fissi. Il confine temporale
di un periodo e' rispettato alla fonte: le candele oltre il confine non sono in memoria, quindi un esito che lo
attraversa resta «troncato» e non entra ne' nell'apprendimento ne' nelle misure.
"""
from __future__ import annotations

import heapq
from bisect import bisect_left, bisect_right
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional

from backend.v3.x2.data import H1, H4, M5, M15, Series, aggregate
from backend.v3.x2.engine import DAY_MS, OutcomeBook, Portfolio, X2Config, X2Engine
from backend.v3.x2.risk_bridge import authorized_policy, fit_quote, liquidation_distance, open_risk_usd, research_policy
from backend.v3.x2.features import build_frame, feature_row, regime_at
from backend.v3.x2.sim import CostModel, Outcome, simulate
from backend.v3.x2.strategies import ENTRY_MODES, Candidate, StrategyParams, candidates_at, cross_section


@dataclass
class Row:
    cand: Candidate
    outcomes: dict                     # modalita' -> Outcome


def build_ledger(universe: dict, *, params: Optional[StrategyParams] = None, cost: Optional[CostModel] = None,
                 funding: Optional[dict] = None, start_ms: Optional[int] = None, end_ms: Optional[int] = None,
                 strategies=None, last: Optional[dict] = None) -> list:
    """``universe`` = {simbolo: Series a 5 minuti}. Ritorna le righe in ordine di istante di decisione.
    ``last`` = memoria dei segnali ripetuti (si passa lo stesso dizionario quando lo storico si costruisce a blocchi)."""
    p, cost, funding = params or StrategyParams(), cost or CostModel(), funding or {}
    frames, idx_of, s5_idx = {}, {}, {}
    for sym, s5 in universe.items():
        s15 = aggregate(s5, M15)
        frames[sym] = build_frame(s15, aggregate(s5, H1), aggregate(s5, H4), funding.get(sym))
        idx_of[sym] = {t: i for i, t in enumerate(frames[sym]["T"])}
        s5_idx[sym] = s5.t
    times = sorted({t for sym in frames for t in frames[sym]["T"]})
    last, rows = ({} if last is None else last), []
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
    at_ms: int                 # istante della decisione
    fill_ms: int
    exit_ms: int
    risk_usd: float            # perdita stimata allo stop dal RiskManager, alla decisione
    notional: float
    leverage: int
    margin: float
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
    equity_curve: list = field(default_factory=list)   # (ms, equity REALIZZATA, equity VALORIZZATA al mercato)
    usage: list = field(default_factory=list)          # (ms, margine/equity, rischio aperto/equity, posizioni, ordini)
    truncated: int = 0
    truncated_pnl: float = 0.0                         # posizioni ancora aperte a fine dati: fuori dalle misure, dentro l'equity
    liquidation_breaches: int = 0                      # escursione contraria oltre la distanza di liquidazione
    initial_equity: float = 0.0
    start_ms: int = 0
    end_ms: int = 0


def _mark(marks, sym: str, at_ms: int) -> Optional[float]:
    """Ultima chiusura da 5 minuti gia' avvenuta entro ``at_ms`` (per valorizzare le posizioni aperte)."""
    s = marks.get(sym) if marks else None
    if s is None:
        return None
    k = bisect_right(s.t, at_ms - s.step_ms) - 1
    return s.c[k] if k >= 0 else None


def _adverse(marks, sym: str, at_ms: int, side: int, bars: int = 3) -> Optional[float]:
    """Prezzo peggiore per la posizione nelle ultime ``bars`` candele da 5 minuti gia' chiuse entro ``at_ms``."""
    s = marks.get(sym) if marks else None
    if s is None:
        return None
    k = bisect_right(s.t, at_ms - s.step_ms) - 1
    if k < 0:
        return None
    lo = max(0, k - bars + 1)
    return min(s.l[lo:k + 1]) if side == 1 else max(s.h[lo:k + 1])


def run_portfolio(rows: list, cfg: X2Config, *, initial_equity: float = 2000.0, cost: Optional[CostModel] = None,
                  compound: bool = False, policy=None, maintenance=None, research_no_floor: bool = False,
                  trade_from_ms: Optional[int] = None, marks: Optional[dict] = None,
                  book: Optional[OutcomeBook] = None) -> Result:
    """Portafoglio in ordine di tempo, con il RiskManager effettivo (``risk_bridge``).

    * Una decisione crea un ORDINE che riserva rischio e margine con i soli fatti noti in quell'istante (prezzo
      previsto dell'ingresso, stop, preventivo del RiskManager). L'ordine diventa POSIZIONE solo all'evento di
      esecuzione; se scade senza esecuzione libera cio' che aveva riservato. Prezzo effettivo, esito dell'esecuzione
      e distanza reale dello stop non si leggono mai prima di quell'evento.
    * ``trade_from_ms``: prima di questo istante i candidati insegnano soltanto (avvio a caldo dal Ghost storico).
    * ``marks`` = {mercato: Series a 5 minuti}: valorizza le posizioni aperte (equity valorizzata).
    * ``research_no_floor``: SOLO RICERCA, ignora il pavimento del capitale per misurare tutto il periodo."""
    cost = cost or CostModel()
    if policy is None:
        policy, maint0 = authorized_policy()
        maintenance = maintenance if maintenance is not None else maint0
    if research_no_floor:
        policy = research_policy(policy)
    maint_f = float(maintenance) if maintenance is not None else 0.005
    cost_bp = float(policy.estimated_roundtrip_cost_bp)
    eng = X2Engine(cfg, book if book is not None else OutcomeBook(cfg.half_life_days, cfg.prior_k))
    res = Result(initial_equity=initial_equity)
    equity = initial_equity
    learn: list = []                                    # (ms, n, riga, modalita'): esiti in attesa di conclusione
    events: list = []                                   # (ms, n, tipo, oggetto, indice)
    open_pos: dict = {}                                 # simbolo -> posizione
    pending: dict = {}                                  # simbolo -> ordine in attesa
    seq = 0
    day_peak = 0.0
    day_opens = 0
    last_event_ms = 0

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

    def skip(code: str) -> None:
        res.skips[code] = res.skips.get(code, 0) + 1

    def on_fill(ms: int, od: dict) -> None:
        """L'ordine e' stato eseguito: solo ORA si leggono prezzo ed esito dell'esecuzione."""
        nonlocal equity, seq, day_opens
        pending.pop(od["symbol"], None)
        o: Outcome = od["row"].outcomes[od["mode"]]
        fill = o.fill_price
        entry_fee = od["qty"] * fill * (cost.taker_bp if od["mode"] == "MARKET" else cost.maker_bp) / 1e4
        equity -= entry_fee
        eng.on_realized(-entry_fee)
        pos = dict(od, out=o, fill=fill, fill_ms=ms, pnl=-entry_fee, fees=entry_fee, left=1.0)
        open_pos[od["symbol"]] = pos
        day_opens += 1
        for li, leg in enumerate(o.legs):
            seq += 1
            heapq.heappush(events, (leg[0], seq, "leg", pos, li))

    def on_leg(ms: int, pos: dict, li: int) -> None:
        nonlocal equity, day_peak
        o = pos["out"]
        _, frac, px, why = o.legs[li]
        fill, qty = pos["fill"], pos["qty"]
        gross = qty * frac * pos["side"] * (px - fill)
        fee_bp = cost.maker_bp if (why in ("partial", "take_profit") and cost.tp_maker) else cost.taker_bp
        fee = qty * frac * px * fee_bp / 1e4
        last = li == len(o.legs) - 1
        fund = qty * fill * o.funding_frac if last else 0.0             # funding regolato alla chiusura (stima)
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
                res.truncated_pnl += pos["pnl"]
            if o.mae_r * abs(fill - pos["stop"]) / fill >= liquidation_distance(pos["leverage"], maint_f):
                res.liquidation_breaches += 1
            res.trades.append(Trade(pos["symbol"], pos["strategy"], pos["side"], pos["regime"], pos["mode"],
                                    pos["profile"], pos["explore"], pos["at_ms"], pos["fill_ms"], ms, pos["risk_usd"],
                                    qty * fill, pos["leverage"], qty * fill / pos["leverage"], pos["pnl"],
                                    pos["fees"], fund, qty * fill * o.slip_frac, pos["pnl"] / pos["risk_usd"],
                                    o.reason, pos["ev"], o.mfe_r, pos["profit_mode"]))
        day_peak = max(day_peak, eng.day.realized)

    def advance(to_ms: int) -> None:
        """Realizza in ordine di tempo cio' che e' accaduto fino a ``to_ms`` e aggiorna il libro degli esiti."""
        nonlocal last_event_ms
        while events and events[0][0] <= to_ms:
            ms, _, kind, obj, li = heapq.heappop(events)
            last_event_ms = max(last_event_ms, ms)
            roll(ms)
            if kind == "fill":
                on_fill(ms, obj)
            elif kind == "cancel":
                pending.pop(obj["symbol"], None)
                mk = obj["row"].outcomes["MARKET"]
                why = obj["row"].outcomes[obj["mode"]].reason
                if why == "unfilled":
                    res.unfilled.append((obj["strategy"], obj["mode"],
                                         mk.r_net if mk.filled and not mk.truncated else None))
                else:
                    skip("x2_" + why)
            else:
                on_leg(ms, obj, li)
        while learn and learn[0][0] <= to_ms:
            ms, _, row, m = heapq.heappop(learn)
            o = row.outcomes[m]
            if o.truncated:
                continue
            eng.book.add(row.cand.strategy, row.cand.side, row.cand.regime, m, ms, o.filled, o.r_net)

    def facts(at_ms: int) -> tuple:
        """(Portfolio per il motore, margine in uso). Posizioni: rischio allo stop INIZIALE con i costi, come la
        produzione; ordini in attesa: rischio e margine riservati alla decisione."""
        open_risk, side_risk, secured, margin = 0.0, {1: 0.0, -1: 0.0}, 0.0, 0.0
        for pos in open_pos.values():
            o = pos["out"]
            q = pos["qty"] * pos["left"]
            risk = open_risk_usd(q, pos["fill"], pos["stop"], cost_bp)
            open_risk += risk
            side_risk[pos["side"]] += risk
            margin += q * pos["fill"] / pos["leverage"]
            stop = o.stop_path[0][1]
            for ms, s in o.stop_path:                   # stop protetto gia' in vigore (candele chiuse entro at_ms)
                if ms <= at_ms:
                    stop = s
            secured += q * (pos["side"] * (stop - pos["fill"]) - pos["fill"] * (cost.taker_bp + cost.slip_bp) / 1e4)
        for od in pending.values():
            open_risk += od["risk_usd"]; side_risk[od["side"]] += od["risk_usd"]; secured -= od["risk_usd"]
            margin += od["margin"]
        size_eq = equity if compound else min(equity, initial_equity)
        return Portfolio(size_eq, open_risk, side_risk, len(open_pos) + len(pending),
                         frozenset(open_pos) | frozenset(pending), secured), margin

    def sample(at_ms: int) -> None:
        """Equity realizzata e valorizzata. La valorizzata usa il prezzo PEGGIORE (minimo per i long, massimo per gli
        short) delle candele da 5 minuti chiuse nell'ultimo quarto d'ora: il calo massimo non salta le escursioni."""
        valued = equity
        for pos in open_pos.values():
            px = _adverse(marks, pos["symbol"], at_ms, pos["side"])
            if px is not None and at_ms > pos["fill_ms"]:
                valued += pos["qty"] * pos["left"] * pos["side"] * (px - pos["fill"])
        res.equity_curve.append((at_ms, equity, valued))
        pf, margin = facts(at_ms)
        eq = max(pf.equity, 1e-9)
        res.usage.append((at_ms, margin / eq, pf.open_risk / eq, len(open_pos), len(pending)))

    i, n = 0, len(rows)
    if n:
        res.start_ms = max(rows[0].cand.at_ms, trade_from_ms or 0)
    while i < n:
        T = rows[i].cand.at_ms
        j = i
        while j < n and rows[j].cand.at_ms == T:
            j += 1
        if marks and res.equity_curve:                  # griglia di 15 minuti fra un gruppo di candidati e il successivo
            g = res.equity_curve[-1][0] + M15
            while g < T and (open_pos or pending):
                advance(g)
                sample(g)
                g += M15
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
            pf, margin = facts(T)
            dec = eng.decide(cand, pf)
            if not dec.open:
                skip(dec.code)
                continue
            # prezzo PREVISTO dell'ingresso: noto alla decisione (chiusura della candela o limite dichiarato)
            off = cost.pullback_atr * cand.atr15 if dec.mode == "LIMIT_PULLBACK" else 0.0
            price = cand.ref_price - cand.side * off
            full = dec.risk_fraction >= float(policy.max_loss_fraction) - 1e-12
            lev, q = fit_quote(policy, equity=pf.equity, margin_used=margin, open_risk=pf.open_risk,
                               same_side_risk=pf.side_risk.get(cand.side, 0.0), open_positions=pf.positions,
                               price=price, stop=cand.stop_price, side=cand.side,
                               risk_cap_usd=None if full else pf.equity * dec.risk_fraction,
                               maintenance=Decimal(repr(maint_f)))
            if not q.allowed:
                skip("risk_" + q.reason)
                continue
            exp = cost.limit_expiry_bars if dec.mode == "LIMIT_CLOSE" else cost.pullback_expiry_bars
            od = {"symbol": cand.symbol, "strategy": cand.strategy, "side": cand.side, "regime": cand.regime,
                  "mode": dec.mode, "profile": dec.profile, "explore": dec.explore, "at_ms": T, "row": row,
                  "stop": cand.stop_price, "qty": float(q.quantity), "leverage": lev, "margin": float(q.margin),
                  "risk_usd": float(q.worst_case_loss_estimate), "ev": dec.ev, "profit_mode": dec.profit_mode}
            pending[cand.symbol] = od
            # L'ESITO serve solo a mettere in calendario l'evento: nessuna decisione lo vede prima che accada.
            o = row.outcomes[dec.mode]
            seq += 1
            if o.filled:
                when = o.fill_ms if dec.mode == "MARKET" else o.fill_ms + M5
                heapq.heappush(events, (max(when, T), seq, "fill", od, 0))
            else:
                when = o.release_ms if o.release_ms is not None else T
                heapq.heappush(events, (max(when, T), seq, "cancel", od, 0))
        sample(T)
        i = j
    res.end_ms = rows[-1].cand.at_ms if n else 0
    advance(10**18)
    if n:
        res.equity_curve.append((max(res.end_ms, last_event_ms) + 1, equity, equity))     # tutto chiuso
    flush_day()
    return res


def ghost_table(rows: list) -> dict:
    """Esito di tutti i candidati per strategia e modalita' (nessun portafoglio): il Ghost storico."""
    out: dict = {}
    for row in rows:
        for m, o in row.outcomes.items():
            a = out.setdefault((row.cand.strategy, m), {"n": 0, "filled": 0, "sum_r": 0.0, "wins": 0, "gp": 0.0, "gl": 0.0})
            if o.truncated:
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
