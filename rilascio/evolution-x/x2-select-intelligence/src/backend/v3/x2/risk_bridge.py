"""X2 - ponte verso il RiskManager EFFETTIVO (``backend/v3/risk.py``) e la politica autorizzata della run PAPER.

Il replay non reimplementa i limiti: chiede il preventivo allo stesso codice della produzione, con la stessa scelta
della leva del motore (``brain_f2/engine.py``, leva «fit»: la PIU' BASSA fra minima e massima con cui la posizione
raggiunge la dimensione massima consentita da rischio e margine). Quindi valgono per costruzione: rischio per
operazione, rischio aperto (12 %), stesso lato (10 %), margine per posizione (20 %, 400 USDT) e totale (55 %),
pavimento del capitale, distanza dalla liquidazione (stop entro il 60 % della distanza) e perdita/margine (60 %).

Il rischio aperto si ricostruisce come ``runner/cycle.snapshot_from_summary``: perdita stimata allo stop INIZIALE,
costi inclusi, sul prezzo di esecuzione (anche quando la posizione e' gia' protetta a pareggio)."""
from __future__ import annotations

from dataclasses import replace
from decimal import Decimal
from pathlib import Path
from typing import Optional

from backend.v3.risk import RiskPolicy, RiskQuote, RiskRequest, quote_paper_risk

_RETRY = ("margin_loss_ratio_exceeded", "stop_near_liquidation", "invalid_leverage", "below_min_margin")
CONFIG = Path(__file__).resolve().parents[1] / "runner" / "runner_config_brain_unico_2000_paper.json"


def authorized_policy(path: Optional[Path] = None) -> tuple:
    """(politica di rischio, frazione di mantenimento) della run PAPER autorizzata, lette con il caricatore del runner."""
    from backend.v3.runner.config import load_runner_config
    cfg = load_runner_config((path or CONFIG).read_bytes())
    return cfg.risk_policy, cfg.maintenance_fraction


def research_policy(policy: RiskPolicy) -> RiskPolicy:
    """SOLO RICERCA: stessa politica senza pavimento del capitale, per misurare un periodo intero anche in perdita."""
    return replace(policy, minimum_equity=Decimal("0"))


def _dec(x: float) -> Decimal:
    return Decimal(repr(float(x)))


def fit_quote(policy: RiskPolicy, *, equity: float, margin_used: float, open_risk: float, same_side_risk: float,
              open_positions: int, price: float, stop: float, side: int, risk_cap_usd: Optional[float],
              maintenance: Decimal = Decimal("0.005"), exchange_limit: int = 50,
              step: Decimal = Decimal("0.00000001"), min_notional: Decimal = Decimal("5")) -> tuple:
    """(leva, preventivo) come li calcola il motore. ``risk_cap_usd`` = tetto esterno del profilo X2 (None = rischio
    pieno autorizzato). Il preventivo rifiutato porta il motivo del RiskManager."""
    top = min(policy.max_leverage, exchange_limit)
    eq = _dec(equity)
    req = RiskRequest(
        equity=eq, available_cash=max(eq - _dec(margin_used), Decimal("0")), margin_used=_dec(margin_used),
        existing_open_risk=_dec(open_risk), entry_price=_dec(price), stop_price=_dec(stop), side=side,
        requested_leverage=policy.min_leverage, exchange_leverage_limit=exchange_limit, quantity_step=step,
        minimum_notional=min_notional, maintenance_fraction=maintenance, market_data_fresh=True, paused=False,
        daily_loss_latched=False, open_positions=open_positions, same_side_open_risk=_dec(same_side_risk),
        external_risk_cap=None if risk_cap_usd is None else _dec(risk_cap_usd))
    quote = quote_paper_risk(policy, req)
    lev = req.requested_leverage
    best = (lev, quote) if quote.allowed else None
    for trial in range(policy.min_leverage + 1, top + 1):
        q = quote_paper_risk(policy, replace(req, requested_leverage=trial))
        if q.allowed and (best is None or q.quantity > best[1].quantity):
            best = (trial, q)
        elif not q.allowed and q.reason not in _RETRY:
            break
    if best is not None:
        return best
    return lev, quote


def risk_scale_for(risk_fraction: float, policy: RiskPolicy) -> Optional[float]:
    """``OpenProposal.risk_scale`` da passare al runner per rischiare ``risk_fraction`` dell'equity.

    In produzione la quota e' una FRAZIONE del rischio massimo per operazione (``_scale_in_cap``: tetto = equity x
    massimo x quota) e deve stare strettamente fra 0 e 1: il valore 1 verrebbe rifiutato. Quindi il rischio pieno si
    esprime con ``None`` (nessun tetto esterno) e ogni profilo inferiore con il rapporto. Passare qui la frazione
    dell'equity cosi' com'e' (0,025) darebbe un tetto 40 volte troppo piccolo."""
    full = float(policy.max_loss_fraction)
    if risk_fraction >= full - 1e-12:
        return None
    if risk_fraction <= 0:
        raise ValueError("invalid_risk_fraction")
    return risk_fraction / full


def open_risk_usd(qty: float, fill: float, stop: float, cost_bp: float) -> float:
    """Rischio aperto di una posizione come lo conta la produzione (``estimated_loss_per_unit`` x quantita')."""
    return qty * (abs(fill - stop) + fill * cost_bp / 1e4)


def liquidation_distance(leverage: int, maintenance: float) -> float:
    """Frazione di prezzo contraria che porta alla liquidazione (margine isolato, stima del RiskManager senza costi)."""
    return 1.0 / leverage - maintenance


__all__ = ["authorized_policy", "research_policy", "fit_quote", "risk_scale_for", "open_risk_usd", "liquidation_distance", "RiskQuote"]
