"""Replay X2 di portafoglio su un registro dei candidati gia' costruito (``ledger_tool``): varianti a confronto.

    python -m backend.v3.x2.lab.run_replay --ledger registro.pkl.gz --data DIR [--data DIR2] --out rapporto.json

Il registro contiene solo il periodo dichiarato (le candele oltre il confine non sono mai state caricate). Le candele
servono qui soltanto a valorizzare le posizioni aperte (equity valorizzata), dentro lo stesso periodo."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from backend.v3.x2.engine import X2Config, with_overrides
from backend.v3.x2.lab.ledger_tool import load, load_funding
from backend.v3.x2.lab.periods import load_universe
from backend.v3.x2.metrics import ghost_report, report
from backend.v3.x2.replay import ghost_table, run_portfolio
from backend.v3.x2.sim import CostModel

VARIANTS = {
    "x2_adattivo": {},
    "x2_soglia_010": {"ev_min": 0.10},
    "profilo_selettivo": {"fixed_profile": "SELETTIVO"},
    "profilo_dinamico": {"fixed_profile": "DINAMICO"},
    "profilo_offensivo": {"fixed_profile": "OFFENSIVO"},
    "ingresso_mercato": {"entry_policy": "market"},
    "profitti_senza_protezione": {"profit_mode": "off"},
    "profitti_soglia_fissa_5": {"profit_mode": "fixed"},
    "senza_filtro_tutto_dinamico": {"explore_n": 1e18, "fixed_profile": "DINAMICO", "profit_mode": "off"},
    "solo_S6_regole_V3_senza_AI": {"strategies": ("S6_MOMENTUM",), "explore_n": 1e18, "fixed_profile": "DINAMICO",
                                   "entry_policy": "market", "profit_mode": "off"},
}
SUMMARY = ("n", "net", "net_per_day", "expectancy_r", "profit_factor", "max_drawdown_pct", "trades_per_day")


def funding_note(funding: dict, rows: list) -> dict:
    if not funding:
        return {"modellato": False, "nota": "nessuno storico: il funding non e' addebitato"}
    first = min(v[0][0] for v in funding.values() if v)
    n_before = sum(1 for r in rows if r.cand.at_ms < first)
    return {"modellato_dal_utc": time.strftime("%Y-%m-%d", time.gmtime(first / 1000)),
            "candidati_senza_funding": n_before, "candidati_totali": len(rows),
            "nota": "la fonte pubblica da' solo gli ultimi 90 giorni: prima il funding NON e' addebitato "
                    "(risultati leggermente ottimistici per chi paga il funding, in genere i long)"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--data", action="append", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--funding")
    ap.add_argument("--warmup-days", type=int, default=21, help="giorni iniziali di solo Ghost (avvio a caldo)")
    ap.add_argument("--no-floor", action="store_true",
                    help="RICERCA: ignora il pavimento del capitale (1.400) per misurare tutto il periodo")
    ap.add_argument("--variants", help="sottoinsieme, separato da virgole")
    ap.add_argument("--apri-riserva", action="store_true")
    a = ap.parse_args(argv)
    cfg, cost, t0 = X2Config(), CostModel(), time.time()
    rows, info = load(a.ledger)
    period = info["periodo"]
    marks = load_universe(a.data, cfg.symbols, period, warmup_days=0, apri_riserva=a.apri_riserva,
                          motivo="valorizzazione del replay")
    first = rows[0].cand.at_ms if rows else 0
    out = dict(info, mercati=list(cfg.symbols), solo_ghost=list(cfg.ghost_symbols),
               funding=funding_note(load_funding(a.funding), rows), solo_ghost_giorni_iniziali=a.warmup_days,
               costi=cost.__dict__, rischio="RiskManager effettivo (politica della run PAPER autorizzata, leva fit)",
               pavimento_capitale="ignorato (ricerca)" if a.no_floor else "1400 (come il RiskManager)",
               ghost=ghost_report(ghost_table(rows)), varianti={})
    names = a.variants.split(",") if a.variants else list(VARIANTS)
    for name in names:
        res = run_portfolio(rows, with_overrides(cfg, **VARIANTS[name]), cost=cost, research_no_floor=a.no_floor,
                            trade_from_ms=first + a.warmup_days * 86_400_000, marks=marks)
        out["varianti"][name] = report(res)
        print(name, json.dumps({x: out["varianti"][name].get(x) for x in SUMMARY}), flush=True)
    out["secondi"] = round(time.time() - t0, 1)
    Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
