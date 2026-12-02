"""Scarica dall'archivio PUBBLICO di Binance (data.binance.vision, nessuna chiave) le metriche a 5 minuti dei futures:
open interest, rapporto long/short dei conti e dei grandi operatori, rapporto dei volumi a mercato; e lo storico
completo del funding. SOLO il periodo di ricerca (le riserve non si scaricano).

    python -m backend.v3.x2.lab.fetch_binance_metrics --out-dir DIR [--symbols ...]

CSV per mercato: time_ms, oi, oi_value, top_ls_accounts, top_ls_positions, ls_accounts, taker_ls. ``time_ms`` e'
l'istante della rilevazione: il valore e' noto DA quell'istante. Funding: ``funding.json`` {mercato: [[ms, tasso]]}."""
from __future__ import annotations

import argparse
import calendar
import csv
import io
import json
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from backend.v3.x2.engine import X2Config
from backend.v3.x2.lab.periods import PERIODS

ARCHIVE = "https://data.binance.vision/data/futures/um/daily/metrics/{s}/{s}-metrics-{d}.zip"
FUNDING = "https://fapi.binance.com/fapi/v1/fundingRate?symbol={s}&startTime={a}&endTime={b}&limit=1000"
DAY = 86_400_000
STORICO = (calendar.timegm(time.strptime("2021-01-01", "%Y-%m-%d")) * 1000,
           calendar.timegm(time.strptime("2025-06-01", "%Y-%m-%d")) * 1000)


def get(url: str, tries: int = 5) -> bytes:
    wait = 2.0
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "lab-research/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                raise
            last = exc
        except Exception as exc:
            last = exc
        time.sleep(wait)
        wait *= 2
    raise RuntimeError(f"rete: {last}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--symbols", default=",".join(X2Config().symbols))
    ap.add_argument("--zone", choices=("ricerca", "storico"), default="ricerca",
                    help="storico = 2021-01-01 -> 2025-06-01 (prima di ogni riserva), una rilevazione all'ora")
    a = ap.parse_args(argv)
    hourly = a.zone == "storico"
    lo, hi = PERIODS["ricerca"] if a.zone == "ricerca" else STORICO
    if not (hi <= PERIODS["riserva_storica"][1] and hi <= STORICO[1] or (lo, hi) == PERIODS["ricerca"]):
        raise SystemExit("intervallo non consentito")          # mai dentro le riserve
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fpath = out / "funding.json"
    funding = json.loads(fpath.read_text()) if fpath.exists() else {}
    for sym in a.symbols.split(","):
        path = out / f"{sym}_metrics_{'1h' if hourly else '5m'}.csv"
        if not path.exists():
            rows, missing = [], 0
            for day in range(lo, hi, DAY):
                d = time.strftime("%Y-%m-%d", time.gmtime(day / 1000))
                try:
                    z = zipfile.ZipFile(io.BytesIO(get(ARCHIVE.format(s=sym, d=d))))
                except urllib.error.HTTPError:
                    missing += 1
                    continue
                for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode("utf-8"))):
                    if r[0] == "create_time":
                        continue
                    ms = calendar.timegm(time.strptime(r[0], "%Y-%m-%d %H:%M:%S")) * 1000
                    if lo <= ms < hi and (not hourly or ms % 3_600_000 == 0):
                        rows.append((ms, r[2], r[3], r[4], r[5], r[6], r[7]))
                time.sleep(0.12)
            rows = sorted({r[0]: r for r in rows}.values())    # alcune giornate dell'archivio hanno righe doppie
            with path.open("w", newline="", encoding="utf-8") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(["time_ms", "oi", "oi_value", "top_ls_accounts", "top_ls_positions", "ls_accounts", "taker_ls"])
                w.writerows(rows)
            print(f"{sym}: {len(rows)} rilevazioni, giorni mancanti {missing}", flush=True)
        if sym not in funding:
            fr, t = [], lo
            while t < hi:
                data = json.loads(get(FUNDING.format(s=sym, a=t, b=hi - 1)))
                if not data:
                    break
                fr.extend([int(x["fundingTime"]), float(x["fundingRate"])] for x in data if lo <= int(x["fundingTime"]) < hi)
                t = int(data[-1]["fundingTime"]) + 1
                time.sleep(0.3)
                if len(data) < 1000:
                    break
            funding[sym] = fr
            fpath.write_text(json.dumps(funding), encoding="utf-8")
            print(f"{sym}: funding {len(fr)} regolamenti", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
