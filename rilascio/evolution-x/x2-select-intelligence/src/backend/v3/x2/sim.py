"""X2 - simulazione prudente di ingresso e uscite sulle candele successive alla decisione.

E' il «Ghost con le regole vere»: stesse regole del servizio delle uscite (``runner/exits.py``): stop iniziale, presa
parziale, pareggio comprensivo dei costi, trailing dal miglior prezzo delle candele CHIUSE, take profit, durata massima.

Ipotesi prudenti (dichiarate, coperte da test):
* stop e bersaglio nella stessa candela -> vince lo stop; un salto oltre lo stop esce all'apertura (il peggiore);
* gli stop escono a mercato (commissione taker + slippage); pareggio/trailing si aggiornano a candela chiusa;
* ordine limite: NON e' eseguito perche' il prezzo lo sfiora; serve che il mercato lo ATTRAVERSI di ``limit_pen_bp``.
  Nella candela dell'esecuzione contano solo i movimenti contrari (lo stop), mai quelli favorevoli;
* un ordine limite non eseguito entro la scadenza e' un'occasione mancata (registrata con cio' che avrebbe reso
  l'ingresso a mercato), mai rincorsa.
"""
from __future__ import annotations

from bisect import bisect_left
from dataclasses import dataclass, field
from typing import Optional

from backend.v3.x2.data import Series
from backend.v3.x2.strategies import LIMIT_CLOSE, LIMIT_PULLBACK, MARKET, Candidate

H8 = 8 * 3_600_000


@dataclass(frozen=True)
class CostModel:
    maker_bp: float = 2.0            # Bitget USDT-M, livello base
    taker_bp: float = 6.0
    slip_bp: float = 2.0             # slippage sfavorevole sugli ordini a mercato (ingresso e stop)
    tp_maker: bool = False           # prudente: anche take profit e parziali pagano la commissione taker
    limit_pen_bp: float = 1.0        # penetrazione minima oltre il limite perche' l'ordine conti come eseguito
    limit_expiry_bars: int = 3       # 15 minuti (candele da 5)
    pullback_atr: float = 0.25       # LIMIT_PULLBACK: limite a 0,25 ATR(15m) dal prezzo di riferimento
    pullback_expiry_bars: int = 6
    sizing_cost_bp: float = 16.0     # costo di andata e ritorno usato dal RiskManager per dimensionare (invariato)


@dataclass
class Outcome:
    mode: str
    filled: bool
    fill_ms: Optional[int] = None
    fill_price: Optional[float] = None
    exit_ms: Optional[int] = None
    reason: str = "unfilled"          # stop | break_even | trailing | take_profit | timeout | truncated | unfilled | ...
    legs: list = field(default_factory=list)        # (ms, quota, prezzo, tipo)
    stop_path: list = field(default_factory=list)   # (ms da cui vale, prezzo dello stop)
    gross_frac: float = 0.0           # risultato lordo in frazione del nozionale
    fee_frac: float = 0.0
    slip_frac: float = 0.0
    funding_frac: float = 0.0
    net_frac: float = 0.0
    stop_frac: float = 0.0            # distanza dello stop dal prezzo di esecuzione
    r_net: float = 0.0                # risultato netto in R (R = perdita allo stop costi inclusi, come il RiskManager)
    mfe_r: float = 0.0
    mae_r: float = 0.0
    truncated: bool = False
    release_ms: Optional[int] = None  # non eseguito: istante in cui l'ordine scade


def _funding_between(funding, a_ms: int, b_ms: int) -> list:
    """Tassi regolati in (a, b]. Senza storico: nessuno (il rapporto lo dichiara)."""
    if not funding:
        return []
    times = [f[0] for f in funding]
    return funding[bisect_left(times, a_ms + 1):bisect_left(times, b_ms + 1)]


def simulate(s5: Series, k0: int, cand: Candidate, mode: str, cost: CostModel, funding=None) -> Outcome:
    """Esito del candidato con la modalita' d'ingresso ``mode``. ``k0`` = prima candela da 5 minuti che APRE
    all'istante di decisione o dopo."""
    side, plan, stop0 = cand.side, cand.plan, cand.stop_price
    n = len(s5)
    out = Outcome(mode, False)
    if k0 >= n or s5.t[k0] - cand.at_ms > 2 * s5.step_ms:      # buco subito dopo la decisione: nessun ingresso
        out.reason = "no_data"
        return out
    # ------------------------------------------------------------------ ingresso
    if mode == MARKET:
        kf, fill = k0, s5.o[k0] * (1 + side * cost.slip_bp / 1e4)
        fee_in, slip_in, favorable_from = cost.taker_bp, cost.slip_bp, k0
    else:
        off = 0.0 if mode == LIMIT_CLOSE else cost.pullback_atr * cand.atr15
        limit = cand.ref_price - side * off
        exp = cost.limit_expiry_bars if mode == LIMIT_CLOSE else cost.pullback_expiry_bars
        kf, cut = None, k0 + exp > n                            # la finestra dell'ordine supera la fine dei dati
        for k in range(k0, min(k0 + exp, n)):
            if k > k0 and s5.t[k] - s5.t[k - 1] != s5.step_ms:
                cut = True                                      # buco: non si sa che cosa sia successo
                break
            through = (s5.l[k] < limit * (1 - cost.limit_pen_bp / 1e4)) if side == 1 else \
                      (s5.h[k] > limit * (1 + cost.limit_pen_bp / 1e4))
            if through:
                kf = k
                break
        if kf is None:
            if cut:                                             # non e' un «non eseguito» genuino: non conta e non insegna
                out.truncated, out.reason = True, "truncated"
                return out
            out.release_ms = cand.at_ms + exp * s5.step_ms
            return out
        fill, fee_in, slip_in, favorable_from = limit, cost.maker_bp, 0.0, kf + 1
    if side * (fill - stop0) <= 0:
        out.reason = "gap_through_stop"
        return out
    risk = abs(fill - stop0)
    out.filled, out.fill_ms, out.fill_price, out.stop_frac = True, s5.t[kf], fill, risk / fill
    tp = fill + side * plan.take_profit_r * risk
    part_px = None if plan.partial_fraction is None else fill + side * plan.partial_at_r * risk
    hold_ms = None if plan.max_hold_hours is None else plan.max_hold_hours * 3_600_000
    exit_fee = cost.taker_bp
    limit_fee = cost.maker_bp if cost.tp_maker else cost.taker_bp
    # pareggio come il servizio delle uscite (``exits.protected_stop``): due commissioni piene + slippage dello stop,
    # qualunque sia stata la commissione d'ingresso effettiva
    be_px = fill + side * fill * (2 * cost.taker_bp + cost.slip_bp) / 1e4

    def protected(best: float) -> tuple:
        stop, kind = stop0, "stop"
        mfe = side * (best - fill)
        levels = []
        if plan.be_at_r is not None and mfe >= plan.be_at_r * risk:
            levels.append((be_px, "break_even"))
        if plan.trail_at_r is not None and mfe >= plan.trail_at_r * risk:
            levels.append((best - side * plan.trail_dist_r * risk, "trailing"))
        for level, why in levels:
            if side * (level - stop) > 0:
                stop, kind = level, why
        return stop, kind

    remaining, best, mae = 1.0, fill, 0.0
    stop_now, kind_now = stop0, "stop"
    out.stop_path.append((s5.t[kf], stop0))
    gross = fee = slip = 0.0
    fee += fee_in / 1e4
    slip += slip_in / 1e4

    def leg(k: int, frac: float, px: float, why: str, fee_bp: float, slip_bp: float = 0.0) -> None:
        nonlocal gross, fee, slip
        out.legs.append((s5.t[k] + s5.step_ms, frac, px, why))
        gross += frac * side * (px - fill) / fill
        fee += frac * fee_bp / 1e4 * px / fill
        slip += frac * slip_bp / 1e4

    k = last = kf
    while k < n:
        if k > kf and s5.t[k] - s5.t[k - 1] != s5.step_ms:
            break                                               # buco durante la posizione: esito non utilizzabile
        last = k
        lo, hi, op = s5.l[k], s5.h[k], s5.o[k]
        adverse = lo if side == 1 else hi
        mae = max(mae, side * (fill - adverse))
        if side * (adverse - stop_now) <= 0:
            base = min(stop_now, op) if side == 1 else max(stop_now, op)
            if k == kf and mode != MARKET:
                base = stop_now                                 # eseguito nella candela: l'apertura precede l'ingresso
            px = base * (1 - side * cost.slip_bp / 1e4)
            leg(k, remaining, px, kind_now, exit_fee, cost.slip_bp)
            remaining, out.reason = 0.0, kind_now
            break
        if k >= favorable_from:
            fav = hi if side == 1 else lo
            if part_px is not None and remaining == 1.0 and side * (fav - part_px) >= 0:
                leg(k, plan.partial_fraction, part_px, "partial", limit_fee)
                remaining = 1.0 - plan.partial_fraction
            if side * (fav - tp) >= 0:
                leg(k, remaining, tp, "take_profit", limit_fee)
                remaining, out.reason = 0.0, "take_profit"
                break
            if hold_ms is not None and s5.t[k] + s5.step_ms - s5.t[kf] >= hold_ms:
                leg(k, remaining, s5.c[k] * (1 - side * cost.slip_bp / 1e4), "timeout", exit_fee, cost.slip_bp)
                remaining, out.reason = 0.0, "timeout"
                break
            if side * (fav - best) > 0:                         # a candela CHIUSA: vale dalla candela successiva
                best = fav
                new_stop, new_kind = protected(best)
                if side * (new_stop - stop_now) > 0:
                    stop_now, kind_now = new_stop, new_kind
                    out.stop_path.append((s5.t[k] + s5.step_ms, stop_now))
        k += 1
    if remaining > 0:                                           # storia finita o buco: non e' un esito
        out.truncated = True
        out.reason = "truncated"
        leg(last, remaining, s5.c[last], "truncated", exit_fee)
    out.exit_ms = out.legs[-1][0]
    fund = 0.0
    for ms, rate in _funding_between(funding, out.fill_ms, out.exit_ms):
        open_frac = 1.0 - sum(l[1] for l in out.legs if l[0] <= ms)
        fund += side * rate * max(open_frac, 0.0)               # il long paga il funding positivo
    out.gross_frac, out.fee_frac, out.slip_frac, out.funding_frac = gross, fee, slip, fund
    out.net_frac = gross - fee - fund                           # lo slippage e' gia' nei prezzi di esecuzione
    denom = out.stop_frac + cost.sizing_cost_bp / 1e4
    out.r_net = out.net_frac / denom
    out.mfe_r, out.mae_r = side * (best - fill) / risk, mae / risk
    return out
