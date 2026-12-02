"""Raccolta PROSPETTICA dei dati di posizionamento che lo storico delle candele non contiene (dati PUBBLICI Bitget,
nessuna chiave): open interest, funding corrente, rapporto long/short dei conti, volumi comprati/venduti a mercato.

    python -m backend.v3.x2.lab.collect_positioning --out posizionamento.jsonl [--symbols ...]

Una riga JSON per mercato a ogni esecuzione (da pianificare ogni 15 minuti SOLO dopo autorizzazione: e' una lettura
pubblica leggera, 4 richieste per mercato). Non e' usata da nessuna decisione: costruisce il campione su cui provare,
fra qualche settimana, le ipotesi di «eccesso di folla» (E20) che oggi non si possono verificare.
Endpoint verificati il 02/12/2026: open-interest, current-fund-rate, account-long-short, taker-buy-sell."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from backend.v3.lab_tools.fetch_candles import BASE, http_json
from backend.v3.x2.engine import X2Config

P = "/api/v2/mix/market/"


def snapshot(symbol: str, get=http_json) -> dict:
    q = f"symbol={symbol}&productType=USDT-FUTURES"
    out = {"symbol": symbol, "ms": int(time.time() * 1000)}
    for key, path in (("open_interest", f"open-interest?{q}"), ("funding", f"current-fund-rate?{q}"),
                      ("long_short", f"account-long-short?symbol={symbol}&period=5m"),
                      ("taker", f"taker-buy-sell?symbol={symbol}&period=5m")):
        try:
            d = get(BASE + P + path)
            data = d.get("data") if isinstance(d, dict) and d.get("code") == "00000" else None
            if key == "open_interest":
                out[key] = float(data["openInterestList"][0]["size"])
            elif key == "funding":
                out[key] = float(data[0]["fundingRate"])
            else:
                out[key] = data[-1] if data else None            # ultimo intervallo chiuso pubblicato
        except Exception as exc:                                # un dato mancante non ferma gli altri
            out[key] = None
            out.setdefault("errors", []).append(f"{key}:{type(exc).__name__}")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True)
    ap.add_argument("--symbols", default=",".join(X2Config().symbols + X2Config().ghost_symbols))
    a = ap.parse_args(argv)
    with Path(a.out).open("a", encoding="utf-8") as f:
        for sym in a.symbols.split(","):
            f.write(json.dumps(snapshot(sym), separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
