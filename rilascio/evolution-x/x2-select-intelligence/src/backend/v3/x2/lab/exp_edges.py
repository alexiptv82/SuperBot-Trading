"""ESPERIMENTI E11-E12 (solo ricerca): le due derive emerse dalla mappa, misurate in modo prudente.

E11 RIMBALZO dopo capitolazione: candela da 15m in forte calo con volume anomalo -> che cosa succede dopo, e da quando.
E12 MOMENTUM di mezza giornata: il movimento delle ultime 4-12 ore prosegue nelle 12 successive?

Statistica «a grappoli»: i mercati si muovono insieme, quindi gli eventi dello stesso momento contano come UNO
(media nel grappolo, poi t fra grappoli). Operazione semplice con stop e durata, costi 16 bp andata e ritorno."""
import sys

import numpy as np

from backend.v3.x2.lab import rs

COST_BP = 16.0


def cluster(x, T, width_ms):
    """(n grappoli, media, t, quota di mesi positivi) con una osservazione per grappolo temporale."""
    x, T = np.asarray(x, float), np.asarray(T)
    ok = np.isfinite(x)
    x, T = x[ok], T[ok]
    if len(x) < 5:
        return f"n={len(x)}"
    key = T // width_ms
    u, inv = np.unique(key, return_inverse=True)
    m = np.bincount(inv, weights=x) / np.bincount(inv)
    n, mean, t = rs.stat(m)
    bm = [(nn, v) for _, nn, v in rs.by_month(m, u * width_ms) if nn >= 3]
    pos = sum(1 for nn, v in bm if v > 0) / max(1, len(bm))
    return f"{mean:+7.1f} [t{t:+5.1f}|grappoli {n:4d}|eventi {len(x):5d}|mesi+ {pos:4.0%}]"


def main() -> int:
    p = rs.Panel(symbols=rs.ALL)
    q = p.agg(3)
    h1 = p.agg(12)
    S, N = q.c.shape
    sel = np.array([s in rs.SELECT for s in p.symbols])
    a15 = rs.atr(q)
    a_prev = np.concatenate([a15[:, :1], a15[:, :-1]], axis=1)
    a1h = rs.atr(h1)
    vavg = rs.roll_mean(q.v, 96)
    vprev = np.concatenate([np.full((S, 1), np.nan), vavg[:, :-1]], axis=1)
    drop = (q.o - q.c) / a_prev
    volx = q.v / vprev
    H4 = 4 * 3_600_000

    print("E11 RIMBALZO: calo >= z ATR in una candela da 15m con volume >= v volte la media di 24 ore")
    for z, v in ((2.0, 3.0), (3.0, 3.0), (3.0, 5.0), (4.0, 3.0)):
        ev = (drop >= z) & (volx >= v) & sel[:, None]
        # un evento per mercato ogni 4 ore (il primo)
        for s in range(S):
            last = -10**9
            for i in np.flatnonzero(ev[s]):
                if i - last < 16:
                    ev[s, i] = False
                else:
                    last = i
        ss, ii = np.nonzero(ev)
        print(f"\n z>={z} volume>={v}x: {len(ss)} eventi")
        line = "  dalla chiusura dell'evento (bp):"
        for hn, h in (("15m", 1), ("1h", 4), ("2h", 8), ("4h", 16), ("8h", 32), ("12h", 48), ("24h", 96), ("48h", 192)):
            ok = ii + h < N
            x = np.log(q.c[ss[ok], ii[ok] + h] / q.c[ss[ok], ii[ok]]) * 1e4
            line += f"\n     +{hn:4s} {cluster(x, q.T[ii[ok]], H4)}"
        print(line)
        for dn, d in (("subito", 0), ("dopo 1h", 4), ("dopo 2h", 8), ("dopo 4h", 16)):
            ok = ii + d + 96 < N
            x = np.log(q.c[ss[ok], ii[ok] + d + 96] / q.c[ss[ok], ii[ok] + d]) * 1e4
            print(f"  ingresso {dn:8s} -> +24h: {cluster(x, q.T[ii[ok]], H4)}")
    # operazione semplice: LONG dopo l'evento (z3,v3), stop sotto il minimo dello shock, uscita a tempo
    ev = (drop >= 3.0) & (volx >= 3.0) & sel[:, None]
    for s in range(S):
        last = -10**9
        for i in np.flatnonzero(ev[s]):
            if i - last < 16:
                ev[s, i] = False
            else:
                last = i
    ss, ii = np.nonzero(ev)
    print("\n E11 come operazione (z>=3, volume>=3x): LONG, costi 16 bp, in R e in bp")
    for delay in (0, 4, 8):
        for stop_k in (1.5, 2.5, 4.0):
            for hold_h in (12, 24, 48):
                R, B, T = [], [], []
                for s, i in zip(ss, ii):
                    j = i + delay
                    if j >= N - 1:
                        continue
                    i5 = q.i5[j]
                    k1 = np.searchsorted(h1.T, q.T[j], side="right") - 1
                    atr = a1h[s, k1]
                    entry = p.o[s, i5] if i5 < p.n else None
                    if entry is None:
                        continue
                    stop = entry - stop_k * atr
                    r = rs.bracket(p, s, i5, 1, stop, entry * 10, hold_h * 12)
                    if r is None:
                        continue
                    e, x, _, why = r
                    net = (x / e - 1) * 1e4 - COST_BP
                    risk = (e - stop) / e * 1e4 + COST_BP
                    R.append(net / risk); B.append(net); T.append(q.T[i])
                if len(R) > 20:
                    print(f"  ritardo {delay * 15:3d}m stop {stop_k} ATR1h durata {hold_h:2d}h: R {cluster(R, T, H4)}   bp {np.mean(B):+6.1f}")

    print("\nE12 MOMENTUM di mezza giornata: decisione ogni 4 ore; segno(12h) concorde con segno(4h); mossa forte = oltre la mediana mobile di |12h| a 30 giorni")
    c1 = h1.c
    p12, p4 = rs.past(c1, 12), rs.past(c1, 4)
    absmed = np.full_like(p12, np.nan)
    from numpy.lib.stride_tricks import sliding_window_view
    w = 24 * 30
    absmed[:, w:] = np.nanmedian(sliding_window_view(np.abs(p12), w, axis=1), axis=2)[:, :-1]
    hod = (h1.T // 3_600_000) % 24
    dec = (hod % 4 == 0)
    for lab, cond in (("tutte", np.ones_like(p12, bool)), ("forti", np.abs(p12) >= absmed),
                      ("molto forti (2x mediana)", np.abs(p12) >= 2 * absmed)):
        m = dec[None, :] & (np.sign(p12) == np.sign(p4)) & cond & sel[:, None] & np.isfinite(absmed)
        for hn, h in (("4h", 4), ("12h", 12), ("24h", 24)):
            f = rs.fwd(c1, h) * 1e4
            for side, sl in ((1, "LONG "), (-1, "SHORT")):
                mm = m & (np.sign(p12) == side)
                ss2, ii2 = np.nonzero(mm)
                print(f"  {lab:24s} {sl} +{hn:3s}: {cluster(side * f[ss2, ii2], h1.T[ii2], max(h, 4) * 3_600_000)}")
    print("\n E12 come operazione (mosse forti): stop k ATR1h, uscita a tempo 12h, costi 16 bp")
    m = dec[None, :] & (np.sign(p12) == np.sign(p4)) & (np.abs(p12) >= absmed) & sel[:, None] & np.isfinite(absmed)
    ss2, ii2 = np.nonzero(m)
    for stop_k in (1.5, 2.5, 4.0):
        for hold_h in (8, 12, 24):
            out = {1: ([], []), -1: ([], [])}
            for s, i in zip(ss2, ii2):
                side = int(np.sign(p12[s, i]))
                i5 = h1.i5[i]
                if i5 >= p.n - 1:
                    continue
                entry, atr = p.o[s, i5], a1h[s, i]
                stop = entry - side * stop_k * atr
                r = rs.bracket(p, s, i5, side, stop, entry * (10 if side == 1 else 0.1), hold_h * 12)
                if r is None:
                    continue
                e, x, _, why = r
                net = side * (x / e - 1) * 1e4 - COST_BP
                out[side][0].append(net / (abs(e - stop) / e * 1e4 + COST_BP)); out[side][1].append(h1.T[i])
            print(f"  stop {stop_k} durata {hold_h:2d}h: LONG R {cluster(out[1][0], out[1][1], 12 * 3_600_000)}   SHORT R {cluster(out[-1][0], out[-1][1], 12 * 3_600_000)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
