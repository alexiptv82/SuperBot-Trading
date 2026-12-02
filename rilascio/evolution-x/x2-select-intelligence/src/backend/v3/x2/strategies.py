"""X2 - strategie quantitative (candidati). Funzioni pure sulla tabella delle caratteristiche.

Ogni strategia guarda la candela da 15 minuti appena chiusa e restituisce un candidato o niente. Un candidato NON e'
un'apertura: porta lato, stop (struttura + ATR 1h, mai sotto la soglia dei costi), piano d'uscita e modalita'
d'ingresso predefinita; decide il motore (valore atteso netto, rischio, protezione dei profitti).

S1 continuazione di tendenza su ritracciamento · S2 rottura dopo compressione · S3 forza relativa fra i mercati ·
S4 rientro nei mercati laterali · S5 eccesso di funding · S6 continuazione di momentum (eredita' Falco/Toro e scanner
V3: rottura nella direzione della tendenza 1h+4h; serve anche da riferimento «V3 senza AI») · S7 ritracciamento
profondo dentro la tendenza di fondo a 14 giorni (ipotesi nata dal primo replay, da verificare fuori campione).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

STRATEGIES = ("S1_PULLBACK", "S2_SQUEEZE", "S3_RELSTR", "S4_RANGE", "S5_FUNDING", "S6_MOMENTUM", "S7_MACRO_DIP")
MARKET, LIMIT_CLOSE, LIMIT_PULLBACK = "MARKET", "LIMIT_CLOSE", "LIMIT_PULLBACK"
ENTRY_MODES = (MARKET, LIMIT_CLOSE, LIMIT_PULLBACK)


@dataclass(frozen=True)
class ExitPlan:
    """Stessi nomi delle regole d'uscita di produzione (fotografia della posizione)."""
    take_profit_r: float
    partial_fraction: Optional[float] = None
    partial_at_r: Optional[float] = None
    be_at_r: Optional[float] = None
    trail_at_r: Optional[float] = None
    trail_dist_r: Optional[float] = None
    max_hold_hours: Optional[int] = None

    def snapshot(self) -> dict:
        ep = {"take_profit_r": _s(self.take_profit_r), "be_at_r": _s(self.be_at_r), "trail_at_r": _s(self.trail_at_r),
              "trail_dist_r": _s(self.trail_dist_r), "max_hold_hours": self.max_hold_hours}
        part = None if self.partial_fraction is None else {"fraction": _s(self.partial_fraction),
                                                           "at_r": _s(self.partial_at_r)}
        return {"exit_policy": ep, "partial_take_profit": part}


def _s(v) -> Optional[str]:
    return None if v is None else format(v, "g")


# Piani pre-registrati (pochi, dichiarati prima delle prove; il confronto e' nel rapporto del replay).
PLAN_V3 = ExitPlan(2.0, 0.35, 1.0, 1.0, 1.5, 0.8)                 # regole della V3 in collaudo
PLAN_RUNNER = ExitPlan(4.0, 0.30, 1.5, 1.5, 2.0, 1.5)             # lascia correre: storico Falco/Toro, vincenti lunghi
PLAN_REVERT = ExitPlan(1.5, None, None, 0.8, None, None, 8)       # rientro: bersaglio vicino, niente trailing, 8 ore


@dataclass(frozen=True)
class StrategyParams:
    stop_atr: float = 1.2            # distanza di base dello stop in ATR 1h
    stop_atr_max: float = 2.2
    structure_pad_atr: float = 0.2
    structure_bars: int = 8
    cost_floor_bp: float = 40.0      # stop mai piu' vicino di cosi' (costi <= ~30 % di 1R con ingresso maker)
    cooldown_bars: int = 8           # stesso mercato/strategia/lato: un candidato ogni 2 ore al massimo
    plans: dict = field(default_factory=lambda: {
        "S1_PULLBACK": PLAN_RUNNER, "S2_SQUEEZE": PLAN_RUNNER, "S3_RELSTR": PLAN_RUNNER,
        "S4_RANGE": PLAN_REVERT, "S5_FUNDING": PLAN_V3, "S6_MOMENTUM": PLAN_V3, "S7_MACRO_DIP": PLAN_RUNNER})
    entry_default: dict = field(default_factory=lambda: {
        "S1_PULLBACK": LIMIT_CLOSE, "S2_SQUEEZE": MARKET, "S3_RELSTR": LIMIT_CLOSE,
        "S4_RANGE": LIMIT_CLOSE, "S5_FUNDING": LIMIT_CLOSE, "S6_MOMENTUM": MARKET, "S7_MACRO_DIP": LIMIT_CLOSE})


@dataclass(frozen=True)
class Candidate:
    symbol: str
    strategy: str
    side: int
    at_ms: int                 # istante di decisione = chiusura della candela da 15 minuti
    ref_price: float           # chiusura della candela (riferimento dell'ingresso)
    stop_price: float
    stop_bp: float
    plan: ExitPlan
    entry_default: str
    regime: str
    atr15: float
    notes: tuple = ()
    features: dict = field(default_factory=dict)

    @property
    def key(self) -> tuple:
        return (self.symbol, self.strategy, self.side)


def stop_for(f: dict, i: int, side: int, p: StrategyParams, *, atr_mult: Optional[float] = None,
             atr_max: Optional[float] = None) -> Optional[tuple]:
    """(prezzo dello stop, distanza in bp): oltre la struttura recente e almeno ``atr_mult`` ATR 1h, mai oltre
    ``atr_max`` ATR, mai sotto la soglia dei costi."""
    c, a = f["c"][i], f["atr1h"][i]
    if a is None or a <= 0 or c <= 0:
        return None
    lo, hi = max(0, i - p.structure_bars + 1), i + 1
    struct = (c - min(f["l"][lo:hi])) if side == 1 else (max(f["h"][lo:hi]) - c)
    dist = max((atr_mult or p.stop_atr) * a, max(struct, 0.0) + p.structure_pad_atr * a)
    dist = min(dist, (atr_max or p.stop_atr_max) * a)
    dist = max(dist, c * p.cost_floor_bp / 1e4)
    stop = c - side * dist
    return (stop, dist / c * 1e4) if stop > 0 else None


def _cand(sym, strat, side, f, i, regime, p, notes, feats, *, stop=None, plan=None) -> Optional[Candidate]:
    st = stop if stop is not None else stop_for(f, i, side, p)
    if st is None:
        return None
    return Candidate(sym, strat, side, f["T"][i], f["c"][i], st[0], st[1], plan or p.plans[strat],
                     p.entry_default[strat], regime, f["atr15"][i], tuple(notes), feats)


def s1_pullback(sym, f, i, regime, xs, p, feats):
    """Tendenza 1h e 4h concordi; il prezzo e' tornato nella zona di valore (EMA20 a 15 minuti) e riparte."""
    side = f["trend1h"][i]
    if side == 0 or f["trend4h"][i] != side or f["adx1h"][i] < 18:
        return None
    a, c = f["atr15"][i], f["c"][i]
    touched = any(side * (f["ema20"][k] - (f["l"][k] if side == 1 else f["h"][k])) >= -0.1 * f["atr15"][k]
                  for k in range(i - 5, i + 1))
    resumed = side * (c - f["ema20"][i]) > 0 and side * (c - (f["h"][i - 1] if side == 1 else f["l"][i - 1])) > 0
    extended = side * (c - f["ema50"][i]) > 3.0 * a
    if not (touched and resumed) or extended:
        return None
    return _cand(sym, "S1_PULLBACK", side, f, i, regime, p, ("pullback", "trend_aligned"), feats)


def s2_squeeze(sym, f, i, regime, xs, p, feats):
    """Compressione recente della volatilita', poi chiusura oltre il canale a 20 candele con volume."""
    ranks = [x for x in f["bw_rank"][i - 11:i + 1] if x is not None]
    vr = f["vol_ratio"][i]
    if not ranks or min(ranks) > 0.20 or vr is None or vr < 1.5:
        return None
    c, a = f["c"][i], f["atr15"][i]
    side = 1 if c > f["don_hi"][i] else -1 if c < f["don_lo"][i] else 0
    if side == 0 or f["trend4h"][i] == -side:
        return None
    edge = f["don_hi"][i] if side == 1 else f["don_lo"][i]
    if side * (c - edge) > 1.5 * a:                      # rottura gia' esaurita nella stessa candela
        return None
    return _cand(sym, "S2_SQUEEZE", side, f, i, regime, p, ("squeeze", "breakout", "volume_confirms"), feats)


def s3_relstr(sym, f, i, regime, xs, p, feats):
    """Forza relativa: i mercati piu' forti (deboli) dell'universo nelle 24 ore, con tendenza 1h a favore e BTC non
    contrario; ingresso su piccola rottura a 15 minuti."""
    rs, rank, n = xs.get("rs"), xs.get("rank"), xs.get("n", 0)
    if rs is None or n < 5:
        return None
    side = 1 if rank < 2 and rs >= 150 else -1 if rank >= n - 2 and rs <= -150 else 0
    if side == 0 or f["trend1h"][i] != side or xs.get("btc_trend1h") == -side:
        return None
    c = f["c"][i]
    recent = max(f["h"][i - 4:i]) if side == 1 else min(f["l"][i - 4:i])
    if side * (c - recent) <= 0 or side * (c - f["ema20"][i]) <= 0:
        return None
    return _cand(sym, "S3_RELSTR", side, f, i, regime, p, ("relative_strength",), feats,
                 stop=stop_for(f, i, side, p, atr_mult=1.3))


def s4_range(sym, f, i, regime, xs, p, feats):
    """Mercato laterale: estremo delle bande con RSI scarico e candela di reazione; bersaglio la media."""
    if f["adx1h"][i] >= 20 or (f["trend4h"][i] != 0 and f["trend1h"][i] == f["trend4h"][i]):
        return None
    pb, r, c, o = f["pct_b"][i], f["rsi15"][i], f["c"][i], f["o"][i]
    if pb is None:
        return None
    side = 1 if pb <= 0.05 and r <= 30 and c > o else -1 if pb >= 0.95 and r >= 70 and c < o else 0
    if side == 0:
        return None
    st = stop_for(f, i, side, p, atr_mult=0.8, atr_max=1.6)
    if st is None:
        return None
    target_r = side * (f["bb_mid"][i] - c) / (c * st[1] / 1e4)
    if target_r < 1.0:                                   # la media e' troppo vicina: i costi mangiano il bersaglio
        return None
    base = p.plans["S4_RANGE"]
    plan = ExitPlan(min(round(target_r, 2), 2.0), base.partial_fraction, base.partial_at_r, base.be_at_r,
                    base.trail_at_r, base.trail_dist_r, base.max_hold_hours)
    return _cand(sym, "S4_RANGE", side, f, i, regime, p, ("range", "band_extreme"), feats, stop=st, plan=plan)


def s5_funding(sym, f, i, regime, xs, p, feats):
    """Funding estremo con prezzo esteso e prima candela contraria: contro la folla."""
    fr, r24, r1h = f["funding"][i], f["ret24h"][i], f["rsi1h"][i]
    if fr is None or abs(fr) < 0.0003:
        return None
    c = f["c"][i]
    if fr > 0 and r24 >= 300 and r1h >= 68 and c < f["ema20"][i] and c < f["l"][i - 1]:
        side = -1
    elif fr < 0 and r24 <= -300 and r1h <= 32 and c > f["ema20"][i] and c > f["h"][i - 1]:
        side = 1
    else:
        return None
    return _cand(sym, "S5_FUNDING", side, f, i, regime, p, ("funding_extreme", "overextended"), feats,
                 stop=stop_for(f, i, side, p, atr_mult=1.3))


def s6_momentum(sym, f, i, regime, xs, p, feats):
    """Tendenza 1h e 4h concordi e chiusura oltre il canale a 20 candele nella stessa direzione."""
    side = f["trend1h"][i]
    if side == 0 or f["trend4h"][i] != side:
        return None
    c = f["c"][i]
    if not (c > f["don_hi"][i] if side == 1 else c < f["don_lo"][i]):
        return None
    return _cand(sym, "S6_MOMENTUM", side, f, i, regime, p, ("breakout" if side == 1 else "breakdown",
                                                             "trend_aligned"), feats)


def s7_macro_dip(sym, f, i, regime, xs, p, feats):
    """Tendenza di fondo (14 giorni) chiara, ma 1h e 4h sono CONTRO: e' un ritracciamento profondo. Si entra nella
    direzione di fondo alla prima candela da 15 minuti che riparte (ipotesi nata dal replay: i ribassi brevi dentro
    una tendenza di fondo vengono riassorbiti). Stop largo: il rientro richiede ore."""
    side = f["macro"][i]
    if side == 0 or f["trend1h"][i] != -side or f["trend4h"][i] != -side:
        return None
    c = f["c"][i]
    if side * (c - f["ema20"][i]) <= 0 or side * (c - (f["h"][i - 1] if side == 1 else f["l"][i - 1])) <= 0:
        return None
    return _cand(sym, "S7_MACRO_DIP", side, f, i, regime, p, ("macro_trend", "deep_pullback"), feats,
                 stop=stop_for(f, i, side, p, atr_mult=2.0, atr_max=3.0))


_ALL = (s1_pullback, s2_squeeze, s3_relstr, s4_range, s5_funding, s6_momentum, s7_macro_dip)


def candidates_at(sym: str, f: dict, i: int, regime: str, xs: dict, p: StrategyParams, feats: dict,
                  enabled=STRATEGIES) -> list:
    """Tutti i candidati del mercato alla candela i (al piu' uno per strategia). Dati non validi = nessuno."""
    if i < 120 or not f["ok"][i]:
        return []
    out = []
    for fn in _ALL:
        cand = fn(sym, f, i, regime, xs, p, feats)
        if cand is not None and cand.strategy in enabled:
            out.append(cand)
    return out


def cross_section(frames: dict, idx: dict, btc: str = "BTCUSDT") -> dict:
    """Forza relativa dell'universo nell'istante: rendimento a 24 ore meno la mediana, e posizione in classifica."""
    rets = {s: frames[s]["ret24h"][i] for s, i in idx.items() if frames[s]["ok"][i] and frames[s]["ret24h"][i] is not None}
    if not rets:
        return {}
    vals = sorted(rets.values())
    m = len(vals)
    med = vals[m // 2] if m % 2 else (vals[m // 2 - 1] + vals[m // 2]) / 2
    order = sorted(rets, key=lambda s: (-rets[s], s))
    bt = frames[btc]["trend1h"][idx[btc]] if btc in idx and frames[btc]["ok"][idx[btc]] else 0
    up = sum(1 for s, i in idx.items() if frames[s]["ok"][i] and frames[s]["trend1h"][i] == 1)
    return {s: {"rs": rets[s] - med, "rank": order.index(s), "n": m, "btc_trend1h": bt,
                "breadth": up / max(1, len(idx))} for s in rets}
