"""ESPERIMENTO E20 (ricerca; SOLO le settimane in cui la fonte pubblica da' il funding) - il funding prevede il prezzo?

    python -m backend.v3.x2.lab.exp_funding funding.json

A ogni regolamento (ogni 8 ore): rendimento successivo nel verso CONTRARIO al funding (funding positivo = folla long
= ci si aspetta debolezza). Serie storica e classifica fra mercati. Campione piccolo: serve solo a capire se vale la
pena raccogliere questo dato in modo continuativo."""
import json
import sys

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.periods import PERIODS

DAY = 86_400_000


def main(argv) -> int:
    fund = json.load(open(argv[0]))
    p = rs.Panel(symbols=rs.SELECT)
    h1 = p.agg(12)
    end = PERIODS["ricerca"][1]
    times = sorted({int(t) for s in rs.SELECT for t, _ in fund.get(s, []) if t < end - 3 * DAY and t >= h1.T[0]})
    idx = {int(t): i for i, t in enumerate(h1.T)}
    F = np.full((len(rs.SELECT), len(times)), np.nan)
    for si, s in enumerate(rs.SELECT):
        d = {int(t): float(r) for t, r in fund.get(s, [])}
        for j, t in enumerate(times):
            if t in d:
                F[si, j] = d[t] * 1e4
    ii = np.array([idx[t] for t in times if t in idx])
    keep = np.array([t in idx for t in times])
    F, T = F[:, keep], np.array(times)[keep]
    print(f"regolamenti: {len(T)} ({len(T) / 3:.0f} giorni), funding medio {np.nanmean(F):+.2f} bp, |funding| p90 {np.nanquantile(np.abs(F), 0.9):.2f} bp, massimo {np.nanmax(np.abs(F)):.1f} bp")
    c = h1.c
    for hn, h in (("8h", 8), ("24h", 24), ("72h", 72)):
        f = np.full_like(F, np.nan)
        ok = ii + h < c.shape[1]
        f[:, ok] = np.log(c[:, ii[ok] + h] / c[:, ii[ok]]) * 1e4
        ts = -np.sign(F) * f
        big = np.where(np.abs(F) >= np.nanquantile(np.abs(F), 0.8), ts, np.nan)
        rel = F - np.nanmean(F, axis=0, keepdims=True)
        frel = f - np.nanmean(f, axis=0, keepdims=True)
        xs = -np.sign(rel) * frel
        print(f" +{hn:3s}: contro il segno {rs.fmt(ts, T, 3 * DAY)}   solo funding estremo (20 %) {rs.fmt(big, T, 3 * DAY)}   classifica fra mercati {rs.fmt(xs, T, 3 * DAY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
