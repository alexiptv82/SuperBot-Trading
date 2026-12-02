"""Scarica dai futures USDT-M di Binance (dati PUBBLICI, nessuna chiave) le candele a 5 minuti con il FLUSSO degli
ordini aggressivi: volume, numero di scambi e volume comprato a mercato (taker buy). E' un'informazione che le candele
di Bitget non hanno. Solo dentro il periodo di RICERCA: le riserve non si scaricano.

    python -m backend.v3.x2.lab.fetch_binance_flow --out-dir DIR [--symbols ...]

CSV per mercato: open_time_ms, close, volume, trades, taker_buy_volume. Non sovrascrive file esistenti."""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.request
from pathlib import Path

from backend.v3.x2.engine import X2Config
from backend.v3.x2.lab.periods import PERIODS

URL = "https://fapi.binance.com/fapi/v1/klines?symbol={s}&interval=5m&startTime={a}&endTime={b}&limit=1500"
STEP = 300_000


def get(url: str, tries: int = 6):
    wait = 2.0
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "lab-research/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read())
        except Exception as exc:                       # rete o limite di frequenza: si riprova piu' piano
            last = exc
            time.sleep(wait)
            wait *= 2
    raise RuntimeError(f"rete: {last}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--symbols", default=",".join(X2Config().symbols))
    a = ap.parse_args(argv)
    lo, hi = PERIODS["ricerca"]
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for sym in a.symbols.split(","):
        path = out / f"{sym}_flow_5m.csv"
        if path.exists():
            print(f"{sym}: gia' presente", flush=True)
            continue
        rows, t = [], lo
        while t < hi:
            end = min(t + 1500 * STEP, hi) - 1
            data = get(URL.format(s=sym, a=t, b=end))
            for k in data:
                if lo <= int(k[0]) < hi:
                    rows.append((int(k[0]), k[4], k[5], int(k[8]), k[9]))
            t = end + 1
            time.sleep(0.35)
        rows.sort()
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["open_time_ms", "close", "volume", "trades", "taker_buy_volume"])
            w.writerows(rows)
        n = len(rows)
        gaps = (rows[-1][0] - rows[0][0]) // STEP + 1 - n if n else 0
        print(f"{sym}: {n} candele, buchi {gaps}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
