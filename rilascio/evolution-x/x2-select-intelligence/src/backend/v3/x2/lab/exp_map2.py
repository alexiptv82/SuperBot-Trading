"""ESPERIMENTO E3bis/E4bis/E11bis (solo ricerca) - mappa di continuazione/inversione con inferenza corretta.

La prima mappa (E3) campionava una sola fase oraria (00 e 12 UTC): stime rumorose. Qui si usano TUTTE le candele da
15 minuti, media semplice ed errore robusto a blocchi di tempo (2 giorni fino a 24h di orizzonte, 7 giorni oltre).
Formato: bp [t | mesi concordi | n]. Costo di riferimento di un giro completo a mercato: 16 bp."""
import sys

import numpy as np

from backend.v3.x2.lab import rs

K = {"1h": 4, "4h": 16, "12h": 48, "24h": 96, "3g": 288, "7g": 672, "14g": 1344}
H = {"1h": 4, "4h": 16, "12h": 48, "24h": 96, "3g": 288}
DAY = 86_400_000


def main() -> int:
    p = rs.Panel(symbols=rs.ALL)
    q = p.agg(3)
    sel = np.array([s in rs.SELECT for s in p.symbols])
    c = q.c[sel]
    T = q.T
    print(f"ricerca: {c.shape[1]} candele da 15m x {c.shape[0]} mercati")
    print("\nE3bis serie storica: segno(passato k) x futuro h")
    for kn, k in K.items():
        pk = rs.past(c, k)
        print(f" k={kn:4s} " + "  ".join(f"{hn}:{rs.fmt(np.sign(pk) * rs.fwd(c, h) * 1e4, T, (2 if h <= 96 else 7) * DAY)}" for hn, h in H.items()))
    print("\nE3ter per lato (solo k=4h,12h,24h; h=12h,24h): dopo un RIALZO / dopo un RIBASSO, rendimento futuro del mercato")
    for kn in ("4h", "12h", "24h"):
        pk = rs.past(c, K[kn])
        for hn in ("12h", "24h"):
            f = rs.fwd(c, H[hn]) * 1e4
            print(f" k={kn:4s} h={hn}: dopo rialzo {rs.fmt(np.where(pk > 0, f, np.nan), T, 2 * DAY)}   dopo ribasso {rs.fmt(np.where(pk < 0, f, np.nan), T, 2 * DAY)}")
    print("\nE4bis trasversale: (rendimento passato k - media dei mercati) x (futuro h - media dei mercati), segno")
    for kn, k in K.items():
        pk = rs.past(c, k)
        rel = pk - np.nanmean(pk, axis=0, keepdims=True)
        line = f" k={kn:4s} "
        for hn, h in H.items():
            f = rs.fwd(c, h)
            frel = (f - np.nanmean(f, axis=0, keepdims=True)) * 1e4
            line += f"{hn}:{rs.fmt(np.sign(rel) * frel, T, (2 if h <= 96 else 7) * DAY)}  "
        print(line)
    # E11bis: rimbalzo dopo capitolazione, misura corretta
    S, N = q.c.shape
    a15 = rs.atr(q)
    a_prev = np.concatenate([a15[:, :1], a15[:, :-1]], axis=1)
    vavg = rs.roll_mean(q.v, 96)
    vprev = np.concatenate([np.full((S, 1), np.nan), vavg[:, :-1]], axis=1)
    move = (q.c - q.o) / a_prev
    volx = q.v / vprev
    print("\nE11bis dopo uno SHOCK a 15m con volume >= 3x (un evento per mercato ogni 4 ore): rendimento nel verso CONTRARIO allo shock")
    for sgn, lab in ((-1, "crollo  -> LONG "), (1, "impennata -> SHORT")):
        for z in (2.0, 3.0, 4.0):
            ev = (sgn * move >= z) & (volx >= 3.0) & sel[:, None]
            for s in range(S):
                last = -10**9
                for i in np.flatnonzero(ev[s]):
                    if i - last < 16:
                        ev[s, i] = False
                    else:
                        last = i
            line = f" {lab} z>={z}:"
            for hn, h in (("1h", 4), ("4h", 16), ("12h", 48), ("24h", 96), ("48h", 192)):
                f = rs.fwd(q.c, h) * 1e4
                line += f" {hn}:{rs.fmt(np.where(ev, -sgn * f, np.nan), np.broadcast_to(T, ev.shape), 3 * DAY)}"
            print(line)
    # E13: ipervenduto/ipercomprato esteso (RSI 1h estremo) -> inversione?
    h1 = p.agg(12)
    r1 = rs.rsi(h1.c)
    c1, T1 = h1.c, h1.T
    print("\nE13 RSI a 1 ora estremo: rendimento futuro nel verso dell'INVERSIONE")
    for lo in (25, 20, 15):
        line = f" RSI<= {lo} (LONG):"
        for hn, h in (("4h", 4), ("12h", 12), ("24h", 24), ("48h", 48)):
            line += f" {hn}:{rs.fmt(np.where((r1 <= lo) & sel[:, None], rs.fwd(c1, h) * 1e4, np.nan), np.broadcast_to(T1, c1.shape), 3 * DAY)}"
        print(line)
        line = f" RSI>= {100 - lo} (SHORT):"
        for hn, h in (("4h", 4), ("12h", 12), ("24h", 24), ("48h", 48)):
            line += f" {hn}:{rs.fmt(np.where((r1 >= 100 - lo) & sel[:, None], -rs.fwd(c1, h) * 1e4, np.nan), np.broadcast_to(T1, c1.shape), 3 * DAY)}"
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
