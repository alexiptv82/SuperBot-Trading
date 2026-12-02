"""ESPERIMENTO E27 - l'indizio «folla lunga all'estremo» (E23/E26) sul campione LUNGO 2021-01 -> 2025-06 (prima di ogni
riserva): candele a 4 ore Bitget + metriche orarie e funding dell'archivio pubblico Binance.

    python -m backend.v3.x2.lab.exp_crowd_history DIR_4H DIR_METRICHE_STORICO

Regole e criterio FISSATI PRIMA di guardare questi dati (02/12/2026):
 A  LONG alla chiusura di una candela a 4 ore quando lo z a 30 giorni del rapporto long/short dei conti e' >= 3
    (primo segnale dell'episodio, poi 24 ore di pausa per mercato); ingresso all'apertura successiva; stop 3,4 %
    (il massimo consentito dalla leva autorizzata); uscita dopo 24 oppure 72 ore; costi 16 bp + funding reale.
 Controlli: LONG senza condizione (stesso stop e durata); soglia 2,5; speculare SHORT con z <= -3.
 Secondarie: B SHORT con open interest in forte crescita (z a 7 giorni della variazione a 4 ore >= 2) e prezzo in
    rialzo; C LONG con open interest in crollo (z <= -2,5) e prezzo in calo. Durata 24 ore.
 SOSTEGNO per A: R netto >= +0,10 con t >= 2,5 (blocchi di almeno 14 giorni), anni positivi >= 3 fra quelli con almeno
    10 operazioni, ed eccesso sul controllo incondizionato chiaramente positivo. Altrimenti: escluso.
Un dato rilevato all'ora h si usa dalla chiusura a 4 ore successiva (mai lo stesso istante)."""
import csv
import json
import sys
import time
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.exp_long_history import SYMS
from backend.v3.x2.lab.exp_swing import load, trade

H1, H4, DAY = 3_600_000, 14_400_000, 86_400_000


def zroll(x, w):
    """z di x sulla finestra mobile delle w osservazioni precedenti (inclusa l'attuale), ignorando i vuoti."""
    out = np.full(len(x), np.nan)
    ok = np.isfinite(x)
    cs, cq, cn = np.cumsum(np.where(ok, x, 0.0)), np.cumsum(np.where(ok, x * x, 0.0)), np.cumsum(ok)
    for i in range(w, len(x)):
        n = cn[i] - cn[i - w]
        if n < w // 2 or not ok[i]:
            continue
        m = (cs[i] - cs[i - w]) / n
        v = (cq[i] - cq[i - w]) / n - m * m
        out[i] = (x[i] - m) / np.sqrt(max(v, 1e-18))
    return out


def main(argv) -> int:
    T, P = load(argv[0])                                   # T = aperture delle candele a 4 ore
    S, N = P["c"].shape
    c = P["c"]
    Tc = T + H4
    mdir = Path(argv[1])
    fund = json.loads((mdir / "funding.json").read_text()) if (mdir / "funding.json").exists() else {}
    Z = np.full((S, N), np.nan)                            # z della folla, noto alla chiusura della candela
    ZM = np.full((S, N), np.nan)                           # massimo dello z nelle 4 ore della candela (robustezza)
    OZ = np.full((S, N), np.nan)                           # z della variazione a 4 ore dell'open interest
    have = []
    for si, s in enumerate(SYMS):
        path = mdir / f"{s}_metrics_1h.csv"
        if not path.exists():
            continue
        have.append(s)
        a = np.array([[float(x) if x else np.nan for x in r] for r in list(csv.reader(open(path)))[1:]])
        t = a[:, 0].astype(np.int64)
        grid = np.arange(t[0], t[-1] + 1, H1)
        ls, oi = np.full(len(grid), np.nan), np.full(len(grid), np.nan)
        idx = ((t - t[0]) // H1).astype(int)
        ls[idx], oi[idx] = a[:, 5], a[:, 1]
        z = zroll(np.log(np.where(ls > 0, ls, np.nan)), 720)
        d4 = np.full(len(grid), np.nan)
        d4[4:] = np.log(np.where(oi[4:] > 0, oi[4:], np.nan) / np.where(oi[:-4] > 0, oi[:-4], np.nan))
        oz = zroll(d4, 168)
        j = ((Tc - H1 - t[0]) // H1).astype(int)           # rilevazione dell'ora PRECEDENTE la chiusura
        ok = (j >= 0) & (j < len(grid))
        Z[si, ok], OZ[si, ok] = z[j[ok]], oz[j[ok]]
        zz = np.where(np.isfinite(z), z, -np.inf)
        zm = np.full(len(grid), -np.inf)
        for k in range(4):
            zm[k:] = np.maximum(zm[k:], zz[:len(grid) - k])
        ZM[si, ok] = np.where(np.isfinite(zm[j[ok]]), zm[j[ok]], np.nan)
    print(f"mercati con metriche: {len(have)}/{len(SYMS)}; candele 4h {N}; copertura z folla {np.isfinite(Z).mean():.0%}")
    r4 = np.full_like(c, np.nan)
    r4[:, 1:] = np.log(c[:, 1:] / c[:, :-1])
    FT = {si: np.array(fund.get(s, []), dtype=float) for si, s in enumerate(SYMS)}

    def run(sig, side, hold, stop_frac=0.034, pause=6, phase=None):
        R, TT, B, W = [], [], [], []
        for s in range(S):
            last = -10**9
            for i in np.flatnonzero(sig[s]):
                if phase is not None and i % pause != phase:
                    continue
                if i - last < pause or i + 1 >= N or not np.isfinite(P["o"][s, i + 1]):
                    continue
                last = i
                e0 = P["o"][s, i + 1]
                r = trade(P, s, i + 1, side, stop_frac * e0, hold)
                if r is None:
                    continue
                g, bars, why = r
                t0, t1 = T[i + 1], T[i + 1] + bars * H4
                f = FT[s]
                paid = side * f[(f[:, 0] > t0) & (f[:, 0] <= t1), 1].sum() * 1e4 if len(f) else 0.0
                net = g * 1e4 - 16 - paid
                R.append(net / (stop_frac * 1e4 + 16)); B.append(net); TT.append(Tc[i]); W.append(why)
        return np.array(R), np.array(TT), np.array(B), np.array(W)

    def show(lab, res, hold):
        R, TT, B, W = res
        if len(R) < 15:
            print(f"  {lab:54s} n={len(R)}"); return
        n, m, t = rs.crse(R, TT, max(14 * DAY, 4 * hold * H4))
        yr = (TT // (365.25 * DAY)).astype(int) + 1970
        ys = [(int(y), int((yr == y).sum()), float(R[yr == y].mean())) for y in np.unique(yr)]
        pos = sum(1 for _, k, v in ys if k >= 10 and v > 0); tot = sum(1 for _, k, _v in ys if k >= 10)
        print(f"  {lab:54s} R {m:+.3f} [t{t:+5.1f}|anni+ {pos}/{tot}|n{n}]  bp {B.mean():+7.1f}  vincenti {np.mean(R > 0):4.0%}  stop {np.mean(W == 'stop'):4.0%}  "
              + " ".join(f"{y}:{v:+.2f}({k})" for y, k, v in ys))

    fin = np.isfinite(Z)
    for hold, hn in ((6, "24h"), (18, "72h")):
        print(f"\nA  durata {hn}")
        show("LONG folla lunga z>=3 (regola dichiarata)", run(Z >= 3.0, 1, hold), hold)
        show("LONG folla lunga z>=2,5", run(Z >= 2.5, 1, hold), hold)
        allp = [run(fin, 1, hold, phase=k) for k in range(6)]
        show("controllo: LONG senza condizione (tutte le 6 fasi)", tuple(np.concatenate([x[j] for x in allp]) for j in range(4)), hold)
        for k in range(6):
            show(f"   fase {k}", allp[k], hold)
        show("speculare: SHORT folla corta z<=-3", run(Z <= -3.0, -1, hold), hold)
        show("contrario: SHORT folla lunga z>=3", run(Z >= 3.0, -1, hold), hold)
    print("\nD  ROBUSTEZZA AGGIUNTA DOPO AVER VISTO A (la regola A, campionata ogni 4 ore, perde gli episodi brevi):")
    print("   segnale = z >= 3 in una qualsiasi delle 4 ore della candela; stesso criterio di sostegno")
    r24 = np.full_like(c, np.nan); r24[:, 6:] = np.log(c[:, 6:] / c[:, :-6])
    for hold, hn in ((6, "24h"), (18, "72h")):
        show(f"LONG folla lunga (qualsiasi ora) {hn}", run(ZM >= 3.0, 1, hold), hold)
        show(f"  ... solo dopo un calo a 24 ore {hn}", run((ZM >= 3.0) & (r24 < 0), 1, hold), hold)
        show(f"  ... senza stop (deriva pura) {hn}", run(ZM >= 3.0, 1, hold, stop_frac=0.99), hold)
        show(f"  controllo senza stop, tutte le fasi {hn}", tuple(np.concatenate([x[j] for x in [run(fin, 1, hold, stop_frac=0.99, phase=k) for k in range(6)]]) for j in range(4)), hold)
    print("\nB/C  open interest (durata 24h)")
    show("B SHORT: open interest in crescita (z>=2), prezzo su", run((OZ >= 2.0) & (r4 > 0), -1, 6), 6)
    show("C LONG: open interest in crollo (z<=-2,5), prezzo giu", run((OZ <= -2.5) & (r4 < 0), 1, 6), 6)
    show("controllo C: LONG dopo calo a 4 ore senza condizione OI", run(np.isfinite(OZ) & (r4 < 0), 1, 6), 6)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
