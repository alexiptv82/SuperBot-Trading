"""X2 - decisione: valore atteso netto, modalita' d'ingresso, rischio adattivo, protezione dei profitti.

``X2Engine.decide`` e' l'unico punto che trasforma un candidato in OPEN / SKIP. E' lo stesso nel replay, nel Ghost e
(dopo autorizzazione) in PAPER: riceve solo fatti gia' noti nell'istante di decisione.

* **Valore atteso (cold start trasparente).** ``OutcomeBook`` = media pesata nel tempo (dimezzamento a 30 giorni) degli
  esiti NETTI in R di tutti i candidati precedenti gia' conclusi (aperti o solo Ghost: nessuna selezione), con
  restringimento verso il livello superiore: strategia -> lato -> regime. Nessuna probabilita' inventata: con pochi
  dati il motore ESPLORA con il profilo Selettivo e lo dichiara (``x2_explore``).
* **Ingresso.** Fra le modalita' con dati sufficienti sceglie quella con piu' valore atteso per tentativo
  (probabilita' di esecuzione x esito se eseguito); altrimenti la predefinita della strategia.
* **Rischio adattivo.** Selettivo 1,5 % · Dinamico 2,5 % · Offensivo fino al 4,3 %, scelto dalla qualita' misurata;
  sempre dentro i tetti gia' autorizzati (rischio aperto, stesso lato, posizioni). Dopo perdite il profilo scende,
  non sale mai: nessuna rincorsa.
* **Protezione dei profitti.** Sopra la soglia di attivazione il giorno ha un pavimento che sale con il massimo
  ASSICURATO (realizzato + posizioni valutate al loro stop): le nuove aperture possono rischiare solo cio' che sta
  sopra il pavimento. Blocca le nuove aperture, non chiude mai posizioni: con posizioni aperte il pavimento non e'
  una garanzia (salti di prezzo), e lo stato lo dice (``floor_secured``).
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Optional

from backend.v3.x2.strategies import ENTRY_MODES, MARKET, STRATEGIES, Candidate

DAY_MS = 86_400_000
PROFILES = {"SELETTIVO": 0.015, "DINAMICO": 0.025, "OFFENSIVO": 0.043}


@dataclass(frozen=True)
class X2Config:
    symbols: tuple = ("BTCUSDT", "SOLUSDT", "XRPUSDT", "LINKUSDT", "AVAXUSDT", "SUIUSDT", "UNIUSDT", "LTCUSDT",
                      "FILUSDT")
    ghost_symbols: tuple = ("ETHUSDT",)             # osservati e simulati, mai aperti
    strategies: tuple = STRATEGIES
    # valore atteso
    half_life_days: float = 30.0
    prior_k: float = 20.0
    explore_n: float = 25.0                         # esiti (pesati) sotto i quali la strategia e' in esplorazione
    ev_min: float = 0.0                             # soglia del valore atteso netto in R (da confrontare: 0-0,15)
    ev_dynamic: float = 0.08
    ev_offensive: float = 0.25
    offensive_min_n: float = 40.0
    # ingresso
    entry_policy: str = "adaptive"                  # adaptive | default | market
    entry_min_n: float = 15.0
    entry_margin_r: float = 0.03
    # rischio (i tetti sono quelli gia' autorizzati della run: mai superati)
    fixed_profile: Optional[str] = None             # confronto dei tre profili a parita' di condizioni
    base_profile: str = "DINAMICO"
    max_loss_fraction: float = 0.043
    max_open_risk_fraction: float = 0.12
    max_same_side_risk_fraction: float = 0.10
    max_positions: int = 10
    min_risk_fraction: float = 0.0075
    loss_streak_slow: int = 4
    day_slow_fraction: float = 0.05
    day_stop_fraction: float = 0.10
    # protezione dei profitti
    profit_mode: str = "dynamic"                    # dynamic | fixed | off
    profit_activation: float = 0.015
    profit_full: float = 0.08
    keep_low: float = 0.40
    keep_high: float = 0.70
    fixed_lock_fraction: float = 0.05
    day_offset_hours: int = 0                       # giorno operativo (UTC + scarto)


@dataclass(frozen=True)
class Estimate:
    ev: float              # esito netto atteso in R, se eseguito
    n: float               # evidenza pesata (esiti eseguiti della strategia con questa modalita')
    p_fill: float
    ev_attempt: float      # p_fill x ev


class _Acc:
    __slots__ = ("wr", "w", "att", "ms")

    def __init__(self):
        self.wr = self.w = self.att = 0.0
        self.ms = 0


class OutcomeBook:
    """Esiti conclusi, in ordine di tempo. ``add`` solo con istanti non decrescenti (lo garantisce chi chiama)."""

    def __init__(self, half_life_days: float = 30.0, prior_k: float = 20.0):
        self.hl = half_life_days * DAY_MS
        self.k = prior_k
        self._acc: dict = {}

    def _decay(self, a: _Acc, at_ms: int) -> None:
        if at_ms > a.ms:
            f = 0.5 ** ((at_ms - a.ms) / self.hl) if a.ms else 1.0
            a.wr *= f; a.w *= f; a.att *= f
            a.ms = at_ms

    def add(self, strategy: str, side: int, regime: str, mode: str, at_ms: int, filled: bool, r: float) -> None:
        for key in ((strategy, mode), (strategy, mode, side), (strategy, mode, side, regime)):
            a = self._acc.setdefault(key, _Acc())
            self._decay(a, at_ms)
            a.att += 1.0
            if filled:
                a.wr += r; a.w += 1.0

    def estimate(self, strategy: str, side: int, regime: str, mode: str, at_ms: int) -> Estimate:
        mean, n0, att0, first = 0.0, 0.0, 0.0, True
        for key in ((strategy, mode), (strategy, mode, side), (strategy, mode, side, regime)):
            a = self._acc.get(key)
            wr = w = att = 0.0
            if a is not None:
                f = 0.5 ** ((at_ms - a.ms) / self.hl) if at_ms > a.ms else 1.0
                wr, w, att = a.wr * f, a.w * f, a.att * f
            mean = (wr + self.k * mean) / (w + self.k)
            if first:
                n0, att0, first = w, att, False
        p_fill = 1.0 if mode == MARKET else (n0 + 1.0) / (att0 + 2.0)       # Laplace: senza dati 50 %
        return Estimate(mean, n0, p_fill, p_fill * mean)


@dataclass
class DayState:
    day: int = -1
    start_equity: float = 0.0
    realized: float = 0.0
    peak_secured: float = 0.0
    floor: float = 0.0
    loss_streak: int = 0
    locked: bool = False


@dataclass(frozen=True)
class Portfolio:
    """Fatti del portafoglio nell'istante di decisione (dal journal in produzione, dal simulatore nel replay)."""
    equity: float                  # capitale usato per dimensionare
    open_risk: float               # perdita agli stop attuali delle posizioni e degli ordini in attesa (USDT)
    side_risk: dict                # {+1: .., -1: ..}
    positions: int
    busy: frozenset                # mercati con posizione o ordine in attesa
    secured_open: float            # somma dei risultati delle posizioni aperte se uscissero ORA al loro stop (USDT)


@dataclass(frozen=True)
class Decision:
    open: bool
    code: str
    mode: Optional[str] = None
    profile: Optional[str] = None
    risk_fraction: float = 0.0
    ev: float = 0.0
    n: float = 0.0
    p_fill: float = 1.0
    profit_mode: str = "NORMAL"
    floor_secured: bool = True
    explore: bool = False

    def payload(self) -> dict:
        return {"open": self.open, "code": self.code, "mode": self.mode, "profile": self.profile,
                "risk_pct": round(self.risk_fraction * 100, 3), "ev_r": round(self.ev, 4), "evidence": round(self.n, 1),
                "p_fill": round(self.p_fill, 3), "profit_mode": self.profit_mode, "floor_secured": self.floor_secured,
                "explore": self.explore}


class X2Engine:
    def __init__(self, cfg: X2Config, book: Optional[OutcomeBook] = None):
        if cfg.fixed_profile is not None and cfg.fixed_profile not in PROFILES:
            raise ValueError("invalid_profile")
        if any(v > cfg.max_loss_fraction + 1e-12 for v in PROFILES.values()):
            raise ValueError("profile_above_authorized_risk")
        self.cfg = cfg
        self.book = book if book is not None else OutcomeBook(cfg.half_life_days, cfg.prior_k)
        self.day = DayState()

    # ------------------------------------------------------------------ giorno operativo
    def day_of(self, at_ms: int) -> int:
        return (at_ms + self.cfg.day_offset_hours * 3_600_000) // DAY_MS

    def roll_day(self, at_ms: int, equity: float) -> bool:
        d = self.day_of(at_ms)
        if d != self.day.day:
            streak = self.day.loss_streak                         # la serie di perdite non si azzera a mezzanotte
            self.day = DayState(day=d, start_equity=equity, loss_streak=streak)   # si riparte il giorno successivo
            return True
        return False

    def on_realized(self, pnl: float, closed_total: Optional[float] = None) -> None:
        """Registra un risultato realizzato oggi (commissione, parziale o chiusura). ``closed_total`` = risultato
        complessivo della posizione quando si chiude: una chiusura in perdita allunga la serie, una in utile la azzera."""
        self.day.realized += pnl
        if closed_total is not None:
            self.day.loss_streak = self.day.loss_streak + 1 if closed_total < 0 else 0

    def profit_state(self, pf: Portfolio) -> dict:
        """Stato della protezione dei profitti (sola lettura; aggiorna il massimo assicurato e il pavimento)."""
        c, d = self.cfg, self.day
        secured = d.realized + pf.secured_open
        ref = d.start_equity if d.start_equity > 0 else pf.equity
        d.peak_secured = max(d.peak_secured, secured)
        active = c.profit_mode == "dynamic" and d.peak_secured >= c.profit_activation * ref
        if active:
            span = max(c.profit_full - c.profit_activation, 1e-9) * ref
            keep = c.keep_low + (c.keep_high - c.keep_low) * min(1.0, (d.peak_secured - c.profit_activation * ref) / span)
            d.floor = max(d.floor, keep * d.peak_secured)         # il pavimento sale, non scende
        if c.profit_mode == "fixed" and d.realized >= c.fixed_lock_fraction * ref:
            d.locked = True
        return {"active": active, "secured": secured, "realized": d.realized, "peak_secured": d.peak_secured,
                "floor": d.floor, "budget": secured - d.floor if active else None, "locked": d.locked,
                "floor_secured": (not active) or secured >= d.floor - 1e-9}

    # ------------------------------------------------------------------ decisione
    def choose_mode(self, cand: Candidate) -> tuple:
        c = self.cfg
        default = MARKET if c.entry_policy == "market" else cand.entry_default
        best = self.book.estimate(cand.strategy, cand.side, cand.regime, default, cand.at_ms)
        mode = default
        if c.entry_policy == "adaptive":
            base = best.ev_attempt
            for m in ENTRY_MODES:
                if m == default:
                    continue
                e = self.book.estimate(cand.strategy, cand.side, cand.regime, m, cand.at_ms)
                if e.n >= c.entry_min_n and best.n >= c.entry_min_n and e.ev_attempt > base + c.entry_margin_r \
                        and e.ev_attempt > best.ev_attempt:
                    mode, best = m, e
        return mode, best

    def decide(self, cand: Candidate, pf: Portfolio, *, profile_hint: Optional[str] = None) -> Decision:
        """``profile_hint`` = profilo suggerito dallo stratega AI che ha CONFERMATO o proposto l'ingresso (configurazioni
        ibride): sostituisce il filtro del valore atteso e orienta il profilo, ma tetti, rallentamento dopo le perdite,
        protezione dei profitti e RiskManager restano identici. Senza suggerimento decide il motore quantitativo."""
        c, d = self.cfg, self.day
        if profile_hint is not None and profile_hint not in PROFILES:
            raise ValueError("invalid_profile")
        ai = profile_hint is not None
        mode, est = self.choose_mode(cand)
        base = dict(mode=mode, ev=est.ev, n=est.n, p_fill=est.p_fill)
        if cand.symbol not in c.symbols:
            return Decision(False, "x2_ghost_only_market", **base)
        if cand.strategy not in c.strategies:
            return Decision(False, "x2_strategy_disabled", **base)
        if cand.symbol in pf.busy:
            return Decision(False, "x2_symbol_busy", **base)
        if pf.positions >= c.max_positions:
            return Decision(False, "x2_no_free_slot", **base)
        ref = d.start_equity if d.start_equity > 0 else pf.equity
        if d.realized <= -c.day_stop_fraction * ref:
            return Decision(False, "x2_day_loss_stop", **base)
        explore = est.n < c.explore_n
        if not explore and not ai and est.ev < c.ev_min:
            return Decision(False, "x2_ev_below_min", **base)
        # profilo: dalla qualita' misurata; in esplorazione e dopo perdite il piu' prudente
        if c.fixed_profile is not None:
            profile = c.fixed_profile
        elif ai:
            profile = profile_hint
        elif explore:
            profile = "SELETTIVO"
        elif est.ev >= c.ev_offensive and est.n >= c.offensive_min_n:
            profile = "OFFENSIVO"
        elif est.ev >= c.ev_dynamic:
            profile = c.base_profile
        else:
            profile = "SELETTIVO"
        slowed = d.loss_streak >= c.loss_streak_slow or d.realized <= -c.day_slow_fraction * ref
        if slowed and c.fixed_profile is None:
            profile = "SELETTIVO"
        risk = min(PROFILES[profile], c.max_loss_fraction)
        eq = pf.equity
        risk = min(risk, c.max_open_risk_fraction - pf.open_risk / eq,
                   c.max_same_side_risk_fraction - pf.side_risk.get(cand.side, 0.0) / eq)
        ps = self.profit_state(pf)
        pmode = "NORMAL"
        if ps["locked"]:
            return Decision(False, "x2_profit_lock_fixed", profit_mode="LOCK", explore=explore, **base)
        if ps["active"]:
            budget = ps["budget"] / eq
            if budget < c.min_risk_fraction:
                return Decision(False, "x2_profit_lock", profile=profile, profit_mode="LOCK",
                                floor_secured=ps["floor_secured"], explore=explore, **base)
            pmode = "PRESS" if budget >= risk else "PROTECT"
            risk = min(risk, budget)
        if risk < c.min_risk_fraction:
            return Decision(False, "x2_risk_room_exhausted", profile=profile, profit_mode=pmode, explore=explore, **base)
        code = "x2_ai_open" if ai else "x2_explore" if explore else "x2_open_slowed" if slowed else "x2_open"
        return Decision(True, code, profile=profile, risk_fraction=risk, profit_mode=pmode,
                        floor_secured=ps["floor_secured"], explore=explore, **base)


def with_overrides(cfg: X2Config, **kw) -> X2Config:
    return replace(cfg, **kw)
