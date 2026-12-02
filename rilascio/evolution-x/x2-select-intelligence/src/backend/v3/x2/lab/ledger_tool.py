"""Registro dei candidati (Ghost storico) di un periodo, costruito a blocchi per restare nei limiti del laboratorio.

    python -m backend.v3.x2.lab.ledger_tool --data DIR [--data DIR2] --period ricerca --out registro.pkl.gz

Ogni blocco carica solo le proprie candele (piu' il riscaldamento prima e una coda per far concludere gli esiti); la
coda non supera MAI la fine del periodo: un esito che la attraversa resta «troncato». Il file salvato contiene solo
righe del periodo richiesto."""
from __future__ import annotations

import argparse
import gzip
import json
import pickle
import sys
import time
from pathlib import Path
from typing import Optional, Sequence

from backend.v3.x2.engine import X2Config
from backend.v3.x2.lab.periods import DAY_MS, bounds, describe, load_universe
from backend.v3.x2.replay import build_ledger
from backend.v3.x2.sim import CostModel
from backend.v3.x2.strategies import StrategyParams


def build_period(dirs: Sequence, symbols: Sequence, period: str, *, params: Optional[StrategyParams] = None,
                 cost: Optional[CostModel] = None, funding: Optional[dict] = None, strategies=None,
                 chunk_days: int = 60, warmup_days: int = 20, tail_days: int = 15, start_ms: Optional[int] = None,
                 end_ms: Optional[int] = None, apri_riserva: bool = False, motivo: str = "", log=None) -> tuple:
    """(righe, descrizione). Le righe sono in ordine di tempo e appartengono tutte al periodo."""
    a, b = bounds(period, start_ms, end_ms)
    probe = load_universe(dirs, symbols[:1], period, start_ms=start_ms, end_ms=end_ms, warmup_days=0,
                          apri_riserva=apri_riserva, motivo=motivo)
    s = next(iter(probe.values()))
    a = s.t[0] if a is None else a
    b = s.t[-1] + s.step_ms if b is None else b
    info = describe(period, probe)
    rows, last, t = [], {}, a
    while t < b:
        u = min(t + chunk_days * DAY_MS, b)
        uni = load_universe(dirs, symbols, period, start_ms=t, end_ms=min(u + tail_days * DAY_MS, b),
                            warmup_days=warmup_days, apri_riserva=apri_riserva, motivo=motivo + " (blocco)")
        part = build_ledger(uni, params=params, cost=cost, funding=funding, start_ms=t, end_ms=u,
                            strategies=strategies, last=last)
        rows.extend(part)
        if log:
            log(f"blocco {time.strftime('%Y-%m-%d', time.gmtime(t / 1000))} -> "
                f"{time.strftime('%Y-%m-%d', time.gmtime(u / 1000))}: {len(part)} candidati")
        t = u
    return rows, info


def save(path, rows, info: dict) -> None:
    with gzip.open(path, "wb", compresslevel=4) as f:
        pickle.dump({"info": info, "rows": rows}, f, protocol=pickle.HIGHEST_PROTOCOL)


def load(path) -> tuple:
    with gzip.open(path, "rb") as f:
        d = pickle.load(f)
    return d["rows"], d["info"]


def load_funding(path) -> dict:
    if not path:
        return {}
    return {s: [tuple(x) for x in v] for s, v in json.loads(Path(path).read_text()).items()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", action="append", required=True, help="cartelle delle candele, in ordine di tempo")
    ap.add_argument("--period", default="ricerca")
    ap.add_argument("--funding")
    ap.add_argument("--out", required=True)
    ap.add_argument("--strategies", help="elenco separato da virgole (predefinito: tutte)")
    ap.add_argument("--apri-riserva", action="store_true")
    ap.add_argument("--motivo", default="")
    a = ap.parse_args(argv)
    cfg = X2Config()
    t0 = time.time()
    rows, info = build_period(a.data, cfg.symbols + cfg.ghost_symbols, a.period, funding=load_funding(a.funding),
                              strategies=a.strategies.split(",") if a.strategies else None,
                              apri_riserva=a.apri_riserva, motivo=a.motivo, log=lambda m: print(m, flush=True))
    info.update(candidati=len(rows), secondi=round(time.time() - t0, 1))
    save(a.out, rows, info)
    print(json.dumps(info, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
