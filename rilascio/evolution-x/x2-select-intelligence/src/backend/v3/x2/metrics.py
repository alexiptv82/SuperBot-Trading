"""X2 - misure del replay (solo aritmetica sui risultati; nessuna stima abbellita)."""
from __future__ import annotations

from math import sqrt

from backend.v3.x2.engine import DAY_MS


def _group(trades, key) -> dict:
    out: dict = {}
    for t in trades:
        out.setdefault(key(t), []).append(t)
    return out


def _month(ms: int) -> str:
    import time
    t = time.gmtime(ms / 1000)
    return f"{t.tm_year}-{t.tm_mon:02d}"


def basic(trades) -> dict:
    n = len(trades)
    if not n:
        return {"n": 0}
    pnl = [t.pnl for t in trades]
    r = [t.r_net for t in trades]
    gp, gl = sum(x for x in pnl if x > 0), -sum(x for x in pnl if x < 0)
    mean_r = sum(r) / n
    sd = sqrt(sum((x - mean_r) ** 2 for x in r) / (n - 1)) if n > 1 else 0.0
    return {"n": n, "net": round(sum(pnl), 2), "expectancy_r": round(mean_r, 4),
            "t_stat": round(mean_r / (sd / sqrt(n)), 2) if sd > 0 else None,
            "profit_factor": round(gp / gl, 3) if gl > 0 else None, "win_rate": round(sum(x > 0 for x in pnl) / n, 3),
            "fees": round(sum(t.fees for t in trades), 2), "funding": round(sum(t.funding for t in trades), 2),
            "slippage": round(sum(t.slippage for t in trades), 2),
            "avg_hold_h": round(sum(t.exit_ms - t.at_ms for t in trades) / n / 3_600_000, 2),
            "avg_risk_usd": round(sum(t.risk_usd for t in trades) / n, 2)}


def max_drawdown(curve, initial: float) -> tuple:
    peak, dd = initial, 0.0
    for _, eq in curve:
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    return round(dd, 2), round(dd / initial * 100, 2)


def report(res) -> dict:
    tr = [t for t in res.trades if t.reason != "truncated"]
    span_days = max(1.0, (res.end_ms - res.start_ms) / DAY_MS)
    out = basic(tr)
    dd, dd_pct = max_drawdown(res.equity_curve, res.initial_equity)
    days = [d for d in res.days]
    day_pnl = sorted(d[1] for d in days)
    peaks = [(d[1], d[2]) for d in days if d[2] > 0]
    kept = sum(max(p[0], 0.0) for p in peaks)
    out.update({
        "days": round(span_days, 1), "trades_per_day": round(len(tr) / span_days, 2),
        "net_per_day": round(out.get("net", 0.0) / span_days, 2),
        "max_drawdown_usd": dd, "max_drawdown_pct": dd_pct,
        "day_median": round(day_pnl[len(day_pnl) // 2], 2) if day_pnl else None,
        "day_best": round(day_pnl[-1], 2) if day_pnl else None, "day_worst": round(day_pnl[0], 2) if day_pnl else None,
        "days_positive": round(sum(x > 0 for x in day_pnl) / len(day_pnl), 3) if day_pnl else None,
        # conservazione: di tutto il massimo realizzato nei giorni andati in utile, quanto e' rimasto a fine giorno
        "profit_retention": round(kept / sum(p[1] for p in peaks), 3) if peaks else None,
        "days_protection_engaged": sum(1 for d in days if d[4]),
        "unfilled_orders": len(res.unfilled),
        "unfilled_market_r": round(sum(u[2] for u in res.unfilled if u[2] is not None), 2),
        "skips": dict(sorted(res.skips.items(), key=lambda kv: -kv[1])),
        "truncated": res.truncated,
        "by_month": {k: basic(v) for k, v in sorted(_group(tr, lambda t: _month(t.at_ms)).items())},
        "by_strategy": {k: basic(v) for k, v in sorted(_group(tr, lambda t: t.strategy).items())},
        "by_regime": {k: basic(v) for k, v in sorted(_group(tr, lambda t: t.regime).items())},
        "by_profile": {k: basic(v) for k, v in sorted(_group(tr, lambda t: t.profile).items())},
        "by_mode": {k: basic(v) for k, v in sorted(_group(tr, lambda t: t.mode).items())},
        "by_side": {("LONG" if k == 1 else "SHORT"): basic(v) for k, v in sorted(_group(tr, lambda t: t.side).items())},
        "by_reason": {k: basic(v) for k, v in sorted(_group(tr, lambda t: t.reason).items())},
        "explore_vs_gated": {("explore" if k else "gated"): basic(v) for k, v in _group(tr, lambda t: t.explore).items()},
    })
    return out


def ghost_report(table: dict) -> dict:
    out = {}
    for (strat, mode), a in sorted(table.items()):
        f = a["filled"]
        out[f"{strat}|{mode}"] = {
            "candidates": a["n"], "fill_rate": round(f / a["n"], 3) if a["n"] else None,
            "expectancy_r": round(a["sum_r"] / f, 4) if f else None,
            "ev_per_attempt_r": round(a["sum_r"] / a["n"], 4) if a["n"] else None,
            "win_rate": round(a["wins"] / f, 3) if f else None,
            "profit_factor": round(a["gp"] / a["gl"], 3) if a["gl"] > 0 else None}
    return out
