"""ESPERIMENTI E24-E25 (solo ricerca) - due ipotesi proposte dalla revisione indipendente (Opus, 02/12/2026).

E24 deriva dopo un'esplosione di volatilita': alla chiusura di una candela a 4 ore con ATR/ATR medio a 7 giorni >= 1,5
    -> LONG per 12 o 24 ore, stop 3,4 % (leva autorizzata), costi 16 bp. Controlli: SHORT sullo stesso segnale e LONG
    senza condizione nelle stesse ore. Sostegno: t > 2 e ECCESSO sul long incondizionato > 0.
E25 inversione del residuo rispetto a BTC, solo estremi, neutrale al mercato: ogni ora, residuo a 24 ore di ogni alt
    (beta sui 30 giorni precedenti); quando (piu' alto - piu' basso) supera 2 deviazioni standard: LONG il piu' basso,
    SHORT il piu' alto per 24 ore, 32 bp per le due gambe. Sostegno: netto con t > 2 e >= 70 % dei mesi positivi."""
import sys

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.exp_swing import trade, wilder

DAY, H4 = 86_400_000, 14_400_000


def main() -> int:
    p = rs.Panel(symbols=rs.SELECT)
    b = p.agg(48)
    P = {"o": b.o, "h": b.h, "l": b.l, "c": b.c, "v": b.v}
    c = b.c
    S, N = c.shape
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    atr = wilder(np.maximum(b.h - b.l, np.maximum(np.abs(b.h - pc), np.abs(b.l - pc))))
    ratio = atr / rs.roll_mean(atr, 42)
    print("E24 esplosione di volatilita' (ATR 4h / media 7 giorni >= 1,5), stop 3,4 %, costi 16 bp + funding ipotizzato")
    for hold, hn in ((3, "12h"), (6, "24h")):
        for lab, cond, side in (("LONG  sul segnale", lambda s, i: ratio[s, i] >= 1.5, 1), ("SHORT sul segnale", lambda s, i: ratio[s, i] >= 1.5, -1),
                                ("LONG  senza condizione", lambda s, i: np.isfinite(ratio[s, i]), 1)):
            R, T, B = [], [], []
            for s in range(S):
                for i in range(50, N - 1):
                    if not cond(s, i):
                        continue
                    dist = 0.034 * c[s, i]
                    r = trade(P, s, i + 1, side, dist, hold)
                    if r is None:
                        continue
                    g, bars, why = r
                    net = g * 1e4 - 16 - 0.75 * bars
                    R.append(net / (340 + 16)); B.append(net); T.append(b.T[i])
            R, T = np.array(R), np.array(T)
            n, m, t = rs.crse(R, T, max(2 * DAY, 4 * hold * H4))
            bm = [(nn, v) for _, nn, v in rs.by_month(R, T) if nn >= 10]
            print(f"  {hn} {lab:24s} R {m:+.3f} [t{t:+5.1f}|mesi+ {sum(v > 0 for _, v in bm)}/{len(bm)}|n{n}]  bp {np.mean(B):+6.1f}")
    h1 = p.agg(12)
    c1 = h1.c
    btc = p.symbols.index("BTCUSDT")
    alts = [i for i in range(S) if i != btc]
    r1 = np.diff(np.log(c1), axis=1, prepend=np.nan)
    W = 24 * 30
    cs = lambda x: np.nancumsum(x, axis=1)
    def rsum(x, w):
        a = cs(x); out = np.full_like(x, np.nan); out[:, w:] = a[:, w:] - a[:, :-w]; return out
    cov = rsum(r1 * r1[btc], W) / W - (rsum(r1, W) / W) * (rsum(r1[btc][None, :], W) / W)
    var = rsum((r1[btc] ** 2)[None, :], W) / W - (rsum(r1[btc][None, :], W) / W) ** 2
    beta = cov / np.maximum(var, 1e-18)
    beta_prev = np.concatenate([np.full((S, 24), np.nan), beta[:, :-24]], axis=1)          # beta nota PRIMA della finestra
    p24 = rs.past(c1, 24)
    resid = p24 - beta_prev * p24[btc]
    f24 = rs.fwd(c1, 24)
    fres = f24                                                                              # si misura il rendimento vero delle due gambe
    A = np.array(alts)
    spread = np.nanmax(resid[A], axis=0) - np.nanmin(resid[A], axis=0)
    sd = np.full(spread.shape, np.nan)
    from numpy.lib.stride_tricks import sliding_window_view
    sd[W:] = np.nanstd(sliding_window_view(spread, W), axis=1)[:-1]
    mu = np.full(spread.shape, np.nan)
    mu[W:] = np.nanmean(sliding_window_view(spread, W), axis=1)[:-1]
    print("\nE25 inversione del residuo rispetto a BTC (estremi), LONG il piu' debole / SHORT il piu' forte, 24 ore, 32 bp")
    for k in (0.0, 1.0, 2.0, 3.0):
        x, T = [], []
        for i in range(W + 24, c1.shape[1] - 24):
            if not np.isfinite(sd[i]) or spread[i] < mu[i] + k * sd[i] or not np.all(np.isfinite(resid[A, i])):
                continue
            lo, hi = A[np.argmin(resid[A, i])], A[np.argmax(resid[A, i])]
            x.append((f24[lo, i] - f24[hi, i]) * 1e4 - 32); T.append(h1.T[i])
        x, T = np.array(x), np.array(T)
        n, m, t = rs.crse(x, T, 4 * DAY)
        bm = [(nn, v) for _, nn, v in rs.by_month(x, T) if nn >= 10]
        print(f"  soglia media + {k:.0f} dev.: netto {m:+7.1f} bp [t{t:+5.1f}|mesi+ {sum(v > 0 for _, v in bm)}/{len(bm)}|n{n}]  (lordo {m + 32:+.1f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
