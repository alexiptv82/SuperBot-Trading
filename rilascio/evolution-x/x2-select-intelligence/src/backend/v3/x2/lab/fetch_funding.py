"""Scarica lo storico PUBBLICO dei tassi di funding dei futures USDT di Bitget (nessuna chiave) in un JSON per mercato.

Sola lettura di dati pubblici, solo libreria standard, stesso limitatore di ``fetch_candles``. Formato:
``{"BTCUSDT": [[ms, tasso], ...]}`` in ordine di tempo. I tassi restano quelli pubblicati (nessuna correzione)."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from backend.v3.lab_tools.fetch_candles import BASE, http_json

PATH = "/api/v2/mix/market/history-fund-rate"


def fetch(symbol: str, since_ms: int, get_json=http_json, max_pages: int = 60) -> list:
    rows = {}
    for page in range(1, max_pages + 1):
        d = get_json(f"{BASE}{PATH}?symbol={symbol}&productType=USDT-FUTURES&pageSize=100&pageNo={page}")
        data = d.get("data") if isinstance(d, dict) and d.get("code") == "00000" else None
        if not data:
            break
        oldest = None
        for x in data:
            try:
                ms, rate = int(x["fundingTime"]), float(x["fundingRate"])
            except (KeyError, TypeError, ValueError):
                continue
            if abs(rate) < 1:
                rows[ms] = rate
            oldest = ms if oldest is None else min(oldest, ms)
        if oldest is None or oldest <= since_ms:
            break
    return [[ms, rows[ms]] for ms in sorted(rows) if ms >= since_ms]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--symbols", required=True)
    ap.add_argument("--days", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    since = int(time.time() * 1000) - a.days * 86_400_000
    out = {}
    for sym in [s.strip() for s in a.symbols.split(",") if s.strip()]:
        out[sym] = fetch(sym, since)
        print(f"{sym}: {len(out[sym])} tassi", flush=True)
    Path(a.out).write_text(json.dumps(out, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
