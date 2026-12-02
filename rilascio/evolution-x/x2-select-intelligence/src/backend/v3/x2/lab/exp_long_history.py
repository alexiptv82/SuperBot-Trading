"""ESPERIMENTO E17 - effetti a piu' giorni su un campione LUNGO (candele a 4 ore, 2021-01 -> 2025-06, prima di ogni
riserva): tendenza (serie storica), forza relativa settimanale, rimbalzo dopo capitolazione, ipervenduto.

    python -m backend.v3.x2.lab.exp_long_history DIR_4H

bp per operazione ipotetica [t robusto a blocchi di 14 giorni | anni concordi | n]. Costo di un giro: 16 bp."""
import csv
import sys
import time
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs

H4, DAY = 14_400_000, 86_400_000
SYMS = ("BTCUSDT", "SOLUSDT", "XRPUSDT", "LINKUSDT", "AVAXUSDT", "SUIUSDT", "UNIUSDT", "LTCUSDT", "FILUSDT")


def fmt(x, T, block=14 * DAY):
    n, m, t = rs.crse(x, T, block)
    yr = (np.broadcast_to(T, np.shape(x)) // (365.25 * DAY)).astype(int)
    xs = np.asarray(x, float)
    agree, tot = 0, 0
    for y in np.unique(yr):
        v = xs[(yr == y) & np.isfinite(xs)]
        if len(v) >= 30:
            tot += 1; agree += np.sign(v.mean()) == np.sign(m)
    return f"{m:+7.1f} [t{t:+5.1f}|anni {agree}/{tot}|n{n}]"


def main(argv) -> int:
    d = Path(argv[0])
    raw = {}
    for s in SYMS:
        rows = list(csv.reader(open(d / f"{s}_240m.csv")))[1:]
        raw[s] = np.array([[float(x) for x in r] for r in rows])
    t0 = min(a[0, 0] for a in raw.values()); t1 = max(a[-1, 0] for a in raw.values())
    T = np.arange(t0, t1 + 1, H4)
    N, S = len(T), len(SYMS)
    P = {k: np.full((S, N), np.nan) for k in "ohlcv"}
    for i, s in enumerate(SYMS):
        a = raw[s]
        idx = ((a[:, 0] - t0) // H4).astype(int)
        for j, k in enumerate("ohlcv"):
            P[k][i, idx] = a[:, j + 1]
    c = P["c"]
    Tc = T + H4
    print(f"4 ore: {time.strftime('%Y-%m-%d', time.gmtime(t0 / 1000))} -> {time.strftime('%Y-%m-%d', time.gmtime(t1 / 1000))}, {N} candele, {S} mercati")

    def past(k):
        out = np.full_like(c, np.nan); out[:, k:] = np.log(c[:, k:] / c[:, :-k]); return out

    def fwd(h):
        out = np.full_like(c, np.nan); out[:, :-h] = np.log(c[:, h:] / c[:, :-h]); return out

    print("\nA. TENDENZA (serie storica): segno(passato k) x futuro h")
    for kn, k in (("12h", 3), ("24h", 6), ("3g", 18), ("7g", 42), ("14g", 84), ("28g", 168), ("56g", 336), ("112g", 672)):
        print(f" k={kn:5s} " + "  ".join(f"{hn}:{fmt(np.sign(past(k)) * fwd(h) * 1e4, Tc)}" for hn, h in (("12h", 3), ("24h", 6), ("3g", 18), ("7g", 42))))
    print("\nA2. come sopra per lato, k=28g h=7g: dopo rialzo / dopo ribasso (rendimento del mercato)")
    p28, f7 = past(168), fwd(42) * 1e4
    print(f"   dopo rialzo {fmt(np.where(p28 > 0, f7, np.nan), Tc)}   dopo ribasso {fmt(np.where(p28 < 0, f7, np.nan), Tc)}   sempre {fmt(f7, Tc)}")
    print("\nB. FORZA RELATIVA: (passato k - media dei mercati) -> (futuro h - media), segno")
    for kn, k in (("24h", 6), ("7g", 42), ("28g", 168), ("56g", 336)):
        pk = past(k); rel = pk - np.nanmean(pk, axis=0, keepdims=True)
        line = f" k={kn:5s} "
        for hn, h in (("24h", 6), ("7g", 42), ("14g", 84)):
            f = fwd(h); frel = (f - np.nanmean(f, axis=0, keepdims=True)) * 1e4
            line += f"{hn}:{fmt(np.sign(rel) * frel, Tc)}  "
        print(line)
    # ATR e volume a 4 ore
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    tr = np.fmax(P["h"] - P["l"], np.fmax(np.abs(P["h"] - pc), np.abs(P["l"] - pc)))
    atr = np.full_like(c, np.nan)
    for i in range(S):
        ok = np.isfinite(tr[i]); v = tr[i, ok]; o = np.empty_like(v); o[0] = v[0]
        for j in range(1, len(v)):
            o[j] = o[j - 1] + (v[j] - o[j - 1]) / 14
        atr[i, ok] = o
    aprev = np.concatenate([atr[:, :1], atr[:, :-1]], axis=1)
    vavg = np.full_like(c, np.nan)
    cs = np.nancumsum(P["v"], axis=1)
    vavg[:, 42:] = (cs[:, 41:-1] - np.concatenate([np.zeros((S, 1)), cs[:, :-43]], axis=1)) / 42
    move = (c - P["o"]) / aprev
    volx = P["v"] / vavg
    print("\nC. CAPITOLAZIONE a 4 ore (calo >= z ATR, volume >= 2x la media di 7 giorni): rendimento successivo (LONG)")
    for z in (2.0, 3.0):
        ev = (move <= -z) & (volx >= 2.0)
        print(f" z>={z}: " + "  ".join(f"{hn}:{fmt(np.where(ev, fwd(h) * 1e4, np.nan), Tc)}" for hn, h in (("4h", 1), ("12h", 3), ("24h", 6), ("3g", 18), ("7g", 42))))
        ev = (move >= z) & (volx >= 2.0)
        print(f" speculare (impennata, SHORT) z>={z}: " + "  ".join(f"{hn}:{fmt(np.where(ev, -fwd(h) * 1e4, np.nan), Tc)}" for hn, h in (("4h", 1), ("12h", 3), ("24h", 6), ("3g", 18), ("7g", 42))))
    d = np.diff(c, axis=1, prepend=c[:, :1])
    rsi = np.full_like(c, np.nan)
    for i in range(S):
        ok = np.isfinite(d[i]); v = d[i, ok]
        up = np.empty_like(v); dn = np.empty_like(v); up[0] = dn[0] = 0.0
        for j in range(1, len(v)):
            up[j] = up[j - 1] + (max(v[j], 0) - up[j - 1]) / 14; dn[j] = dn[j - 1] + (max(-v[j], 0) - dn[j - 1]) / 14
        rsi[i, ok] = np.where(up + dn == 0, 50, 100 * up / np.maximum(up + dn, 1e-300))
    print("\nD. RSI a 4 ore estremo: rendimento nel verso dell'inversione")
    for lo in (25, 20):
        print(f" RSI<={lo} LONG : " + "  ".join(f"{hn}:{fmt(np.where(rsi <= lo, fwd(h) * 1e4, np.nan), Tc)}" for hn, h in (("24h", 6), ("3g", 18), ("7g", 42))))
        print(f" RSI>={100 - lo} SHORT: " + "  ".join(f"{hn}:{fmt(np.where(rsi >= 100 - lo, -fwd(h) * 1e4, np.nan), Tc)}" for hn, h in (("24h", 6), ("3g", 18), ("7g", 42))))
    print("\nE. per anno, tendenza k=28g -> h=7g (bp):")
    x = np.sign(p28) * f7
    yr = (np.broadcast_to(Tc, x.shape) // (365.25 * DAY)).astype(int) + 1970
    print("   " + "  ".join(f"{y}: {np.nanmean(x[yr == y]):+.0f}" for y in np.unique(yr)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
