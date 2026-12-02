"""Scarica un intervallo ESATTO di candele pubbliche Bitget (nessuna chiave), per estendere lo storico all'indietro.

    python -m backend.v3.x2.lab.fetch_history --symbols BTCUSDT,... --from-ms A --to-ms B --out-dir DIR

Stesso scaricatore di ``lab_tools.fetch_candles`` (limitatore, nuovi tentativi, sole candele chiuse); un file per mercato
``<SIMBOLO>_5m.csv`` e ``fetch_meta.json`` con conteggi, buchi e impronte. Non sovrascrive file esistenti."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from backend.v3.lab_tools.fetch_candles import fetch_rows, write_csv


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--symbols", required=True)
    ap.add_argument("--from-ms", type=int, required=True)
    ap.add_argument("--to-ms", type=int, required=True)
    ap.add_argument("--candle-ms", type=int, default=300_000)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args(argv)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    meta_path = out / "fetch_meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    expected = (a.to_ms - a.from_ms) // a.candle_ms
    for sym in [s.strip() for s in a.symbols.split(",") if s.strip()]:
        path = out / f"{sym}_{a.candle_ms // 60_000}m.csv"
        if path.exists():
            print(f"{sym}: gia' presente, non riscritto", flush=True)
            continue
        stats: dict = {}
        rows = fetch_rows(sym, a.from_ms, a.to_ms, candle_ms=a.candle_ms, stats=stats, max_requests=6000)
        ts = sorted(rows)
        n = len(ts)
        missing = (ts[-1] - ts[0]) // a.candle_ms + 1 - n if n else 0
        sha = write_csv(path, rows) if n else None
        meta[sym] = dict(n_bars=n, expected_bars=expected, first_open_ms=ts[0] if n else None,
                         last_open_ms=ts[-1] if n else None, n_missing_bars=missing,
                         n_invalid_rows_dropped=len(stats.get("invalid_ts", set()) - set(rows)), sha256=sha,
                         from_ms=a.from_ms, to_ms=a.to_ms,
                         fetched_at_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        print(f"{sym}: {n}/{expected} barre, buchi {missing}", flush=True)
        meta_path.write_text(json.dumps(meta, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
