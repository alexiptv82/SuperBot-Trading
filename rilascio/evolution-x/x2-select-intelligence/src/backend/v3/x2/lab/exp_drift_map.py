"""ESPERIMENTO E3/E4 - mappa di continuazione/inversione (solo periodo di ricerca).

E3 (serie storica): il segno del rendimento passato a k candele predice il rendimento futuro a h candele?
E4 (trasversale):   i mercati piu' forti dell'universo a k candele battono i piu' deboli nelle h successive?
Valori in punti base per operazione ipotetica, con t e quota di mesi dello stesso segno. Costo di riferimento di un
giro completo a mercato: circa 16 bp (commissioni 12 + slippage 4)."""
import sys

import numpy as np

from backend.v3.x2.lab import rs

K = {"15m": 1, "1h": 4, "4h": 16, "12h": 48, "24h": 96, "3g": 288, "7g": 672, "14g": 1344}
H = {"1h": 4, "4h": 16, "12h": 48, "24h": 96, "3g": 288}


def main() -> int:
    p = rs.Panel(symbols=rs.ALL)
    b = p.agg(3)
    sel = [i for i, s in enumerate(p.symbols) if s in rs.SELECT]
    c = b.c
    print(f"periodo ricerca: {len(b.T)} candele da 15m, {len(p.symbols)} mercati")
    print("\nE3 serie storica: segno(passato k) x futuro h, bp [t | mesi concordi]  (campioni non sovrapposti)")
    print("k\\h   " + "".join(f"{h:>22s}" for h in H))
    for kn, k in K.items():
        line = f"{kn:5s} "
        pk = rs.past(c, k)
        for hn, h in H.items():
            f = rs.fwd(c, h)
            x = (np.sign(pk) * f * 1e4)[:, ::h][sel]
            n, m, t = rs.stat(x)
            bm = rs.by_month(x, b.T[::h])
            agree = sum(1 for _, nn, v in bm if nn > 5 and np.sign(v) == np.sign(m)) / max(1, sum(1 for _, nn, _v in bm if nn > 5))
            line += f"{m:+8.1f} [{t:+5.1f}|{agree:4.0%}]  "
        print(line)
    print("\nE3b solo mosse FORTI (|passato| nel terzo superiore, per mercato)")
    for kn, k in K.items():
        line = f"{kn:5s} "
        pk = rs.past(c, k)
        thr = np.nanquantile(np.abs(pk), 2 / 3, axis=1, keepdims=True)
        for hn, h in H.items():
            f = rs.fwd(c, h)
            x = np.where(np.abs(pk) >= thr, np.sign(pk) * f * 1e4, np.nan)[:, ::h][sel]
            n, m, t = rs.stat(x)
            line += f"{m:+8.1f} [{t:+5.1f}|n{n:6d}]  "
        print(line)
    print("\nE4 trasversale: (3 piu' forti - 3 piu' deboli) a k, rendimento medio nelle h successive, bp per gamba")
    cs = c[sel]
    for kn, k in K.items():
        line = f"{kn:5s} "
        pk = rs.past(cs, k)
        for hn, h in H.items():
            f = rs.fwd(cs, h)
            idx = np.arange(max(k, 1), cs.shape[1] - h, h)
            a, ff = pk[:, idx], f[:, idx]
            order = np.argsort(a, axis=0)
            top = np.take_along_axis(ff, order[-3:], axis=0).mean(axis=0)
            bot = np.take_along_axis(ff, order[:3], axis=0).mean(axis=0)
            x = (top - bot) * 1e4 / 2
            n, m, t = rs.stat(x)
            bm = rs.by_month(x, b.T[idx])
            agree = sum(1 for _, nn, v in bm if nn > 5 and np.sign(v) == np.sign(m)) / max(1, sum(1 for _, nn, _v in bm if nn > 5))
            line += f"{m:+8.1f} [{t:+5.1f}|{agree:4.0%}]  "
        print(line)
    print("\nBASE: sempre LONG, bp per h: " + "  ".join(f"{hn}:{rs.stat((rs.fwd(c, h) * 1e4)[:, ::h][sel])[1]:+.1f}" for hn, h in H.items()))
    bm = rs.by_month((rs.fwd(c, 96) * 1e4)[:, ::96][sel], b.T[::96])
    print("BASE per mese (24h, bp): " + " ".join(f"{k % 12 + 1:02d}:{v:+.0f}" for k, n, v in bm))
    return 0


if __name__ == "__main__":
    sys.exit(main())
