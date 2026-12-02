"""ESPERIMENTO E14 (solo ricerca) - rimbalzo dopo capitolazione come OPERAZIONE: inneschi, ingressi, uscite.

Inneschi: T1 candela da 15m in calo >= 3 ATR con volume >= 3x; T2 RSI a 1 ora <= 20; T3 calo di 4 ore >= 4 ATR 1h.
Ingressi: subito; dopo 1 ora; alla prima candela da 15m di reazione (chiude sopra il massimo della precedente) entro 4h.
Uscite:   stop sotto il minimo dall'innesco (minimo 1,2 ATR 1h, massimo 3,4 %), durata 24h; con o senza bersaglio 2R.
Misura:   R netto (costi 16 bp), media semplice con errore robusto a blocchi di 3 giorni; mesi concordi."""
import sys

import numpy as np

from backend.v3.x2.lab import rs

COST, DAY = 16.0, 86_400_000


def dedupe(ev, gap):
    for s in range(ev.shape[0]):
        last = -10**9
        for i in np.flatnonzero(ev[s]):
            if i - last < gap:
                ev[s, i] = False
            else:
                last = i
    return ev


def main() -> int:
    p = rs.Panel(symbols=rs.ALL)
    q, h1 = p.agg(3), p.agg(12)
    S, N = q.c.shape
    sel = np.array([s in rs.SELECT for s in p.symbols])
    a15 = rs.atr(q)
    a_prev = np.concatenate([a15[:, :1], a15[:, :-1]], axis=1)
    vavg = rs.roll_mean(q.v, 96)
    vprev = np.concatenate([np.full((S, 1), np.nan), vavg[:, :-1]], axis=1)
    a1h, r1h = rs.atr(h1), rs.rsi(h1.c)
    # grandezze a 1 ora riportate sulle candele da 15m: solo ore gia' CHIUSE
    k1 = np.searchsorted(h1.T, q.T, side="right") - 1
    ok1 = k1 >= 20
    A1 = np.where(ok1[None, :], a1h[:, np.maximum(k1, 0)], np.nan)
    R1 = np.where(ok1[None, :], r1h[:, np.maximum(k1, 0)], np.nan)
    ret4h = np.full_like(q.c, np.nan)
    ret4h[:, 16:] = q.c[:, 16:] - q.c[:, :-16]
    ret14 = rs.past(q.c, 1344)
    trig = {
        "T1 shock 15m": dedupe(((q.o - q.c) / a_prev >= 3.0) & (q.v / vprev >= 3.0) & sel[:, None], 16),
        "T2 RSI1h<=20": dedupe((R1 <= 20) & sel[:, None], 48),
        "T3 calo 4h>=4ATR": dedupe((ret4h <= -4.0 * A1) & sel[:, None], 16),
    }
    trig["T1 o T2 o T3"] = dedupe(trig["T1 shock 15m"] | trig["T2 RSI1h<=20"] | trig["T3 calo 4h>=4ATR"], 16)

    def run(ev, entry_mode, tp_r, hold_h=24, split=None):
        R, T, B = [], [], []
        ss, ii = np.nonzero(ev)
        for s, i in zip(ss, ii):
            if split is not None and not split(s, i):
                continue
            j = i
            if entry_mode == "1h":
                j = i + 4
            elif entry_mode == "reazione":
                j = None
                for k in range(i + 1, min(i + 17, N)):
                    if q.c[s, k] > q.h[s, k - 1] and q.c[s, k] > q.o[s, k]:
                        j = k
                        break
                if j is None:
                    continue
            if j >= N - 1 or not np.isfinite(A1[s, j]):
                continue
            i5 = q.i5[j]
            if i5 >= p.n:
                continue
            entry, atr = p.o[s, i5], A1[s, j]
            low = q.l[s, i:j + 1].min()
            dist = max(entry - (low - 0.25 * atr), 1.2 * atr)
            dist = min(dist, 0.034 * entry)
            stop = entry - dist
            r = rs.bracket(p, s, i5, 1, stop, entry + tp_r * dist if tp_r else entry * 10, hold_h * 12)
            if r is None:
                continue
            e, x, _, why = r
            net = (x / e - 1) * 1e4 - COST
            R.append(net / (dist / e * 1e4 + COST)); B.append(net); T.append(q.T[i])
        if len(R) < 20:
            return f"n={len(R)}"
        return f"R {rs.fmt(np.array(R), np.array(T), 3 * DAY)}  bp {np.mean(B):+6.1f}  vincenti {np.mean(np.array(R) > 0):4.0%}"

    for name, ev in trig.items():
        print(f"\n== {name}: {int(ev.sum())} inneschi")
        for em in ("subito", "1h", "reazione"):
            for tp in (None, 2.0):
                print(f"  ingresso {em:8s} bersaglio {str(tp):4s}: {run(ev, em, tp)}")
    ev = trig["T1 o T2 o T3"]
    cnt = np.zeros(N)
    for i in range(N):
        cnt[i] = ev[:, max(0, i - 4):i + 1].any(axis=1).sum()      # mercati innescati nell'ultima ora (causale)
    print("\n== spaccati dell'innesco combinato, ingresso alla reazione, senza bersaglio")
    for lab, f in (("ampio (>=3 mercati nell'ultima ora)", lambda s, i: cnt[i] >= 3), ("isolato (1-2 mercati)", lambda s, i: cnt[i] < 3),
                   ("fondo a 14 giorni in rialzo", lambda s, i: ret14[s, i] > 0), ("fondo a 14 giorni in ribasso", lambda s, i: ret14[s, i] <= 0),
                   ("ore 00-12 UTC", lambda s, i: (q.T[i] // 3_600_000) % 24 < 12), ("ore 12-24 UTC", lambda s, i: (q.T[i] // 3_600_000) % 24 >= 12)):
        print(f"  {lab:38s}: {run(ev, 'reazione', None, split=f)}")
    print("\n== durata (innesco combinato, reazione, senza bersaglio)")
    for hh in (8, 12, 24, 48):
        print(f"  {hh:2d}h: {run(ev, 'reazione', None, hold_h=hh)}")
    # controllo speculare: stesso disegno sugli SHORT dopo un'impennata (atteso: nessun vantaggio)
    return 0


if __name__ == "__main__":
    sys.exit(main())
