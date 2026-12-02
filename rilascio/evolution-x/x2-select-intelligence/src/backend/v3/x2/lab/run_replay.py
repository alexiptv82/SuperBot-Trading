"""Replay X2 sullo storico pubblico: registro dei candidati (Ghost), poi le varianti di portafoglio a confronto.

    python -m backend.v3.x2.lab.run_replay --data DIR --out rapporto.json [--funding funding.json] [--holdout]

Sviluppo e verifica sono separati: senza ``--holdout`` si lavora SOLO sui primi due terzi del periodo; l'ultimo terzo
si guarda una volta, a regole ferme. Il rapporto riporta i numeri cosi' come escono."""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from pathlib import Path

from backend.v3.x2.data import M5, load_csv
from backend.v3.x2.engine import X2Config, with_overrides
from backend.v3.x2.metrics import ghost_report, report
from backend.v3.x2.replay import build_ledger, ghost_table, run_portfolio, split_days
from backend.v3.x2.sim import CostModel

VARIANTS = {
    "x2_adattivo": {},
    "x2_soglia_005": {"ev_min": 0.05},
    "x2_soglia_010": {"ev_min": 0.10},
    "x2_soglia_015": {"ev_min": 0.15},
    "profilo_selettivo": {"fixed_profile": "SELETTIVO"},
    "profilo_dinamico": {"fixed_profile": "DINAMICO"},
    "profilo_offensivo": {"fixed_profile": "OFFENSIVO"},
    "ingresso_mercato": {"entry_policy": "market"},
    "ingresso_predefinito": {"entry_policy": "default"},
    "profitti_senza_protezione": {"profit_mode": "off"},
    "profitti_soglia_fissa_5": {"profit_mode": "fixed"},
    "memoria_90_giorni": {"half_life_days": 90.0},
    "memoria_lunga": {"half_life_days": 3650.0},
    "senza_filtro_tutto_dinamico": {"explore_n": 1e18, "fixed_profile": "DINAMICO", "profit_mode": "off"},
    "solo_S6_regole_V3_senza_AI": {"strategies": ("S6_MOMENTUM",), "explore_n": 1e18, "fixed_profile": "DINAMICO",
                                   "entry_policy": "market", "profit_mode": "off"},
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--funding")
    ap.add_argument("--ledger", help="salva il registro dei candidati (jsonl.gz) per il filtro quantitativo")
    ap.add_argument("--holdout", action="store_true", help="valuta l'ultimo terzo (verifica finale)")
    ap.add_argument("--warmup-days", type=int, default=21, help="giorni iniziali di solo Ghost (avvio a caldo)")
    ap.add_argument("--no-floor", action="store_true",
                    help="RICERCA: ignora il pavimento del capitale (1.400) per misurare tutto il periodo")
    a = ap.parse_args(argv)
    cfg = X2Config()
    t0 = time.time()
    universe = {s: load_csv(Path(a.data) / f"{s}_5m.csv", M5) for s in cfg.symbols + cfg.ghost_symbols}
    funding = json.loads(Path(a.funding).read_text()) if a.funding else {}
    funding = {s: [tuple(x) for x in v] for s, v in funding.items()}
    start = min(s.t[0] for s in universe.values())
    end = max(s.t[-1] for s in universe.values())
    cut = split_days(start, end)
    cost = CostModel()
    rows = build_ledger(universe, cost=cost, funding=funding)
    part = [r for r in rows if (r.cand.at_ms >= cut) == a.holdout]
    # nel periodo di verifica il libro degli esiti parte da cio' che si e' imparato prima (come in produzione)
    feed = rows if a.holdout else part
    first = rows[0].cand.at_ms if rows else start
    out = {"periodo": "verifica finale (ultimo terzo)" if a.holdout else "sviluppo (primi due terzi)",
           "dal_utc": time.strftime("%Y-%m-%d", time.gmtime((cut if a.holdout else start) / 1000)),
           "al_utc": time.strftime("%Y-%m-%d", time.gmtime((end if a.holdout else cut) / 1000)),
           "mercati": list(cfg.symbols), "solo_ghost": list(cfg.ghost_symbols), "candidati": len(part),
           "funding_modellato": "solo ultimi 90 giorni (limite della fonte pubblica)" if funding else False,
           "solo_ghost_giorni_iniziali": None if a.holdout else a.warmup_days, "costi": cost.__dict__,
           "pavimento_capitale": "ignorato (ricerca)" if a.no_floor else "1400 (come il RiskManager)",
           "ghost": ghost_report(ghost_table(part)), "varianti": {}}
    for name, kw in VARIANTS.items():
        res = run_portfolio(feed, with_overrides(cfg, **kw), cost=cost, min_equity=-1e18 if a.no_floor else 1400.0,
                            trade_from_ms=cut if a.holdout else first + a.warmup_days * 86_400_000)
        if a.holdout:                                   # si misurano solo le operazioni del periodo di verifica
            res.trades = [t for t in res.trades if t.at_ms >= cut]
            res.days = [d for d in res.days if d[0] * 86_400_000 >= cut]
            base = next((eq for ms, eq in reversed(res.equity_curve) if ms < cut), res.initial_equity)
            res.equity_curve = [(ms, eq - base + res.initial_equity) for ms, eq in res.equity_curve if ms >= cut]
            res.unfilled, res.skips, res.start_ms = [], {"(conteggi sull'intero periodo: omessi)": 0}, cut
        out["varianti"][name] = report(res)
    out["secondi"] = round(time.time() - t0, 1)
    Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if a.ledger:
        with gzip.open(a.ledger, "wt", encoding="utf-8") as f:
            for r in rows:
                c = r.cand
                f.write(json.dumps({"symbol": c.symbol, "strategy": c.strategy, "side": c.side, "at_ms": c.at_ms,
                                    "regime": c.regime, "stop_bp": round(c.stop_bp, 2), "features": c.features,
                                    "outcomes": {m: {"filled": o.filled, "r_net": round(o.r_net, 5),
                                                     "exit_ms": o.exit_ms, "reason": o.reason, "mfe_r": round(o.mfe_r, 3),
                                                     "truncated": o.truncated} for m, o in r.outcomes.items()}},
                                   separators=(",", ":")) + "\n")
    print(json.dumps({k: {x: v.get(x) for x in ("n", "net", "net_per_day", "expectancy_r", "profit_factor",
                                                "max_drawdown_pct", "trades_per_day")}
                      for k, v in out["varianti"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
