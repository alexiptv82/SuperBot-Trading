"""ESPERIMENTO E19 (periodo di ricerca 2025-12 -> 2026-10) - la tendenza a 28 giorni regge sui dati recenti?

Stesse regole di E18 (decise sul campione lungo 2021-2025, quindi qui e' una verifica fuori campione nel tempo),
candele a 4 ore ricavate da quelle a 5 minuti. In piu': lo stop STRETTO imposto dalla leva autorizzata (3,4 %)."""
import sys

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.exp_long_history import fmt
from backend.v3.x2.lab.exp_swing import trade, wilder

H4, DAY = 14_400_000, 86_400_000


def main() -> int:
    p = rs.Panel(symbols=rs.SELECT)
    b = p.agg(48)
    P = {"o": b.o, "h": b.h, "l": b.l, "c": b.c, "v": b.v}
    c, Tc = b.c, b.T
    S, N = c.shape
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    atr_d = wilder(np.maximum(b.h - b.l, np.maximum(np.abs(b.h - pc), np.abs(b.l - pc)))) * np.sqrt(6)
    print(f"ricerca: {N} candele a 4 ore, {S} mercati; ATR giornaliero mediano {np.nanmedian(atr_d / c) * 100:.1f} %")

    def run(k_atr, hold, cap=0.12, sides=(1, -1), step=42, offset=0, look=168, confirm=42):
        res = []
        for s in range(S):
            for i in range(look + offset, N - 1, step):
                r28, r7 = np.log(c[s, i] / c[s, i - look]), np.log(c[s, i] / c[s, i - confirm])
                side = int(np.sign(r28))
                if side == 0 or side not in sides or np.sign(r7) != side:
                    continue
                dist = min(k_atr * atr_d[s, i], cap * c[s, i])
                r = trade(P, s, i + 1, side, dist, hold)
                if r is None:
                    continue
                g, bars, why = r
                net = g * 1e4 - 16 - 0.75 * bars
                res.append((net / (dist / P["o"][s, i + 1] * 1e4 + 16), Tc[i], net, why))
        return res

    def show(res, lab):
        R = np.array([r[0] for r in res]); T = np.array([r[1] for r in res]); B = np.array([r[2] for r in res])
        n, m, t = rs.crse(R, T, 14 * DAY)
        bm = [(nn, v) for _, nn, v in rs.by_month(R, T) if nn >= 5]
        print(f"  {lab:46s} R {m:+.3f} [t{t:+5.1f}|mesi+ {sum(v > 0 for _, v in bm)}/{len(bm)}|n{n}]  bp {B.mean():+7.1f}  "
              f"vincenti {np.mean(R > 0):4.0%}  stop {np.mean(np.array([r[3] for r in res]) == 'stop'):4.0%}")

    print("T  TENDENZA a 28 giorni confermata a 7 giorni (14 fasi di partenza distribuite sulla settimana, per non dipendere dal giorno)")
    for lab, kw in (("stop 1 ATR giorn., 3 giorni", dict(k_atr=1.0, hold=18)), ("stop 1 ATR giorn., 7 giorni", dict(k_atr=1.0, hold=42)),
                    ("stop 2 ATR giorn., 3 giorni", dict(k_atr=2.0, hold=18)), ("stop 2 ATR giorn., 7 giorni", dict(k_atr=2.0, hold=42)),
                    ("stop STRETTO 3,4 % (leva autorizzata), 3 giorni", dict(k_atr=9.0, hold=18, cap=0.034)),
                    ("stop STRETTO 3,4 % (leva autorizzata), 7 giorni", dict(k_atr=9.0, hold=42, cap=0.034)),
                    ("solo LONG, 1 ATR, 3 giorni", dict(k_atr=1.0, hold=18, sides=(1,))),
                    ("solo SHORT, 1 ATR, 3 giorni", dict(k_atr=1.0, hold=18, sides=(-1,)))):
        res = []
        for off in range(0, 42, 3):
            res.extend(run(offset=off, **kw))
        show(res, lab)
    return 0


if __name__ == "__main__":
    sys.exit(main())
