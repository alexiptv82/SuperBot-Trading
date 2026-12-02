"""ESPERIMENTI E5-E7, E9 (solo periodo di ricerca) - bp per operazione ipotetica, t, mesi concordi.

E5 BTC anticipa le alt?   E6 stagionalita' (ora del giorno, giorno della settimana, sessioni)
E7 inversione dopo uno shock di prezzo e volume   E9 giornate di movimento ampio: proseguono?"""
import sys

import numpy as np

from backend.v3.x2.lab import rs


def agree(x, T):
    n, m, t = rs.stat(x)
    bm = [(nn, v) for _, nn, v in rs.by_month(x, T) if nn > 5]
    return f"{m:+7.1f} [t{t:+5.1f}|{sum(1 for nn, v in bm if np.sign(v) == np.sign(m)) / max(1, len(bm)):4.0%}|n{n}]"


def main() -> int:
    p = rs.Panel(symbols=rs.ALL)
    sel = np.array([i for i, s in enumerate(p.symbols) if s in rs.SELECT and s != "BTCUSDT"])
    selb = np.array([i for i, s in enumerate(p.symbols) if s in rs.SELECT])
    btc = p.symbols.index("BTCUSDT")
    print("E5 BTC anticipa le alt: segno(BTC t) x alt(t+1), bp, quando |BTC| supera k deviazioni")
    for name, k in (("5m", 1), ("15m", 3)):
        b = p.agg(k) if k > 1 else None
        c = b.c if b is not None else p.c
        T = b.T if b is not None else p.t + 300_000
        r = np.diff(np.log(c), axis=1)
        sd = r[btc].std()
        for z in (1.0, 2.0, 3.0):
            m = np.abs(r[btc, :-1]) >= z * sd
            x = np.sign(r[btc, :-1])[None, :] * r[sel, 1:] * 1e4
            own = np.sign(r[btc, :-1]) * r[btc, 1:] * 1e4
            print(f"  {name} z>={z}: alt {agree(x[:, m], T[1:-1][m])}   BTC stesso {agree(own[m][None, :], T[1:-1][m])}")
    b = p.agg(12)                                         # 1 ora
    r = np.diff(np.log(b.c), axis=1, prepend=np.nan)
    hour = (b.t // 3_600_000) % 24
    dow = (b.t // 86_400_000 + 3) % 7                      # 0 = lunedi'
    basket = r[selb].mean(axis=0) * 1e4
    print("\nE6 stagionalita' del paniere Select (bp per ora): ora UTC")
    for h in range(24):
        print(f"  {h:02d}: {agree(basket[None, hour == h], b.T[hour == h])}")
    print(" giorno della settimana (bp per ora, lun=0):")
    for d in range(7):
        print(f"  {d}: {agree(basket[None, dow == d], b.T[dow == d])}")
    print("\nE7 inversione dopo shock a 15m (|rendimento| >= z x ATR e volume >= 3x): -segno x futuro, bp")
    q = p.agg(3)
    a = rs.atr(q)
    ret = q.c - q.o
    vr = q.v / rs.roll_mean(q.v, 96)
    vr_prev = np.concatenate([np.full((len(p.symbols), 1), np.nan), vr[:, :-1]], axis=1)
    volx = q.v / np.concatenate([np.full((len(p.symbols), 96), np.nan), rs.roll_mean(q.v, 96)[:, 95:-1]], axis=1)
    a_prev = np.concatenate([a[:, :1], a[:, :-1]], axis=1)
    for z in (2.0, 3.0, 4.0):
        for sgn, lab in ((-1, "crollo"), (1, "impennata")):
            m = (sgn * ret >= z * a_prev) & (volx >= 3.0)
            line = f"  z>={z} {lab:9s}"
            for hn, h in (("1h", 4), ("4h", 16), ("12h", 48), ("24h", 96)):
                f = rs.fwd(q.c, h) * 1e4
                x = np.where(m, -sgn * f, np.nan)[selb]
                line += f" {hn}:{agree(x, q.T)}"
            print(line)
    print("\nE9 movimento ampio dall'apertura del giorno (00 UTC): prosegue fino a fine giornata? segno x resto del giorno, bp")
    d0 = (q.t // 86_400_000)
    first = np.concatenate([[True], d0[1:] != d0[:-1]])
    open_px = np.where(first[None, :], q.o, np.nan)
    for i in range(1, q.c.shape[1]):
        nanmask = np.isnan(open_px[:, i])
        open_px[nanmask, i] = open_px[nanmask, i - 1]
    since = np.log(q.c / open_px)
    last_idx = np.zeros(q.c.shape[1], dtype=int)           # indice dell'ultima candela del giorno
    j = q.c.shape[1] - 1
    for i in range(q.c.shape[1] - 1, -1, -1):
        if i < q.c.shape[1] - 1 and d0[i] != d0[i + 1]:
            j = i
        last_idx[i] = j
    rest = np.log(q.c[:, last_idx] / q.c)
    bas_since, bas_rest = since[selb].mean(axis=0), rest[selb].mean(axis=0)
    breadth_dn = (since[selb] < 0).mean(axis=0)
    hod = (q.T // 3_600_000) % 24
    for hh in (4, 8, 12, 14, 16, 18):
        at = (hod == hh) & ((q.T // 900_000) % 4 == 0)
        for thr in (0.01, 0.02, 0.03):
            dn = at & (bas_since <= -thr) & (breadth_dn >= 0.85)
            up = at & (bas_since >= thr) & (breadth_dn <= 0.15)
            x = np.concatenate([-bas_rest[dn], bas_rest[up]]) * 1e4
            T = np.concatenate([q.T[dn], q.T[up]])
            print(f"  ore {hh:02d} UTC, paniere oltre {thr:.0%} con quasi tutti i mercati concordi: {agree(x[None, :], T)} "
                  f"(giu {int(dn.sum())}, su {int(up.sum())}; solo giu: {rs.stat(-bas_rest[dn] * 1e4)[1]:+.0f}, solo su: {rs.stat(bas_rest[up] * 1e4)[1]:+.0f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
