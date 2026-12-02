"""ESPERIMENTO E21 (solo ricerca) - il FLUSSO degli ordini aggressivi (Binance futures) prevede il prezzo (Bitget)?

    python -m backend.v3.x2.lab.exp_flow DIR_FLUSSO

Ipotesi dichiarate PRIMA di guardare i risultati:
 F1 continuazione: uno sbilanciamento netto anomalo fra acquisti e vendite a mercato (z >= 1,5 sulla propria storia a
    7 giorni) prosegue nel prezzo delle ore successive;
 F2 assorbimento: vendite aggressive anomale SENZA calo del prezzo (o acquisti senza rialzo) -> inversione;
 F3 capitolazione + ritorno dei compratori: dopo un crollo con volume, il primo quarto d'ora con acquisti aggressivi
    netti e' un ingresso LONG migliore del semplice «candela di reazione»;
 F4 scambi grandi: quando la dimensione media degli scambi raddoppia, la direzione del flusso conta di piu'.
Misura: bp nel verso dell'ipotesi [t robusto a blocchi di 2 giorni | mesi concordi | n]. Costo di un giro: 16 bp."""
import csv
import sys
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs

DAY = 86_400_000


def load_flow(d, p):
    S, N = len(p.symbols), p.n
    vol, tb, ntr = (np.full((S, N), np.nan) for _ in range(3))
    for si, s in enumerate(p.symbols):
        a = np.array([[float(x) for x in r] for r in list(csv.reader(open(Path(d) / f"{s}_flow_5m.csv")))[1:]])
        idx = np.searchsorted(p.t, a[:, 0].astype(np.int64))
        ok = (idx < N) & (p.t[np.minimum(idx, N - 1)] == a[:, 0].astype(np.int64))
        vol[si, idx[ok]], ntr[si, idx[ok]], tb[si, idx[ok]] = a[ok, 2], a[ok, 3], a[ok, 4]
    return vol, tb, ntr


def rsum(x, k):
    cs = np.nancumsum(x, axis=1)
    out = np.full_like(x, np.nan)
    out[:, k - 1:] = cs[:, k - 1:] - np.concatenate([np.zeros((x.shape[0], 1)), cs[:, :-k]], axis=1)
    return out


def zscore(x, w):
    m = rsum(x, w) / w
    v = rsum(x * x, w) / w - m * m
    return (x - m) / np.sqrt(np.maximum(v, 1e-12))


def main(argv) -> int:
    p = rs.Panel(symbols=tuple(argv[1].split(",")) if len(argv) > 1 else rs.SELECT)
    vol, tb, ntr = load_flow(argv[0], p)
    cover = np.isfinite(vol).mean()
    delta = 2 * tb - vol                                    # comprato a mercato meno venduto a mercato
    c = p.c
    S, N = c.shape
    T = np.broadcast_to(p.t + 300_000, c.shape)
    dec = np.zeros(N, bool); dec[2::3] = ((p.t[2::3] + 300_000) % 900_000 == 0)     # chiusure dei quarti d'ora
    print(f"flusso Binance allineato alle candele Bitget: copertura {cover:.1%}; decisioni ai quarti d'ora")
    fw = {hn: (lambda h: np.concatenate([np.log(c[:, h:] / c[:, :-h]), np.full((S, h), np.nan)], axis=1) * 1e4)(h)
          for hn, h in (("1h", 12), ("4h", 48), ("12h", 144), ("24h", 288))}
    W = 7 * 288
    imb = {kn: rsum(delta, k) / np.maximum(rsum(vol, k), 1e-12) for kn, k in (("15m", 3), ("1h", 12), ("4h", 48), ("24h", 288))}
    z = {kn: zscore(v, W) for kn, v in imb.items()}
    ret = {kn: np.concatenate([np.full((S, k), np.nan), np.log(c[:, k:] / c[:, :-k])], axis=1) * 1e4 for kn, k in (("1h", 12), ("4h", 48))}
    D = dec[None, :]

    def line(lab, sig):
        """sig: +1 LONG, -1 SHORT, 0/NaN niente."""
        out = f" {lab:44s}"
        for hn in ("1h", "4h", "12h", "24h"):
            x = np.where(D & (sig != 0) & np.isfinite(sig), sig * fw[hn], np.nan)
            out += f" {hn}:{rs.fmt(x, T, 2 * DAY)}"
        print(out)

    print("\nF1 continuazione dello sbilanciamento (segno dello z quando |z| >= soglia)")
    for kn in ("15m", "1h", "4h", "24h"):
        for thr in (1.5, 2.5):
            line(f"sbilanciamento {kn:3s} |z|>={thr}", np.where(np.abs(z[kn]) >= thr, np.sign(z[kn]), 0.0))
    print("\nF2 assorbimento (flusso anomalo SENZA movimento del prezzo -> inversione rispetto al flusso)")
    for kn in ("1h", "4h"):
        line(f"vendite {kn} z<=-1,5 e prezzo >= 0 -> LONG", np.where((z[kn] <= -1.5) & (ret[kn] >= 0), 1.0, 0.0))
        line(f"acquisti {kn} z>=+1,5 e prezzo <= 0 -> SHORT", np.where((z[kn] >= 1.5) & (ret[kn] <= 0), -1.0, 0.0))
    print("\nF1b flusso e prezzo CONCORDI (z e rendimento dello stesso segno): continuazione?")
    for kn in ("1h", "4h"):
        line(f"concordi {kn} |z|>=1,5", np.where((np.abs(z[kn]) >= 1.5) & (np.sign(z[kn]) == np.sign(ret[kn])), np.sign(z[kn]), 0.0))
    print("\nF4 scambi grandi: dimensione media a 1h >= 2x la media a 7 giorni; segno dello sbilanciamento a 1h")
    size = rsum(vol, 12) / np.maximum(rsum(ntr, 12), 1.0)
    size_ratio = size / (rsum(size, W) / W)
    line("scambi grandi, verso del flusso", np.where(size_ratio >= 2.0, np.sign(imb["1h"]), 0.0))
    line("scambi grandi con |z 1h| >= 1,5", np.where((size_ratio >= 2.0) & (np.abs(z["1h"]) >= 1.5), np.sign(z["1h"]), 0.0))
    print("\nF3 capitolazione (candela 15m in calo >= 3 ATR, volume >= 3x) + ritorno dei compratori entro 4 ore")
    q = p.agg(3)
    a15 = rs.atr(q)
    a_prev = np.concatenate([a15[:, :1], a15[:, :-1]], axis=1)
    vavg = rs.roll_mean(q.v, 96)
    vprev = np.concatenate([np.full((S, 1), np.nan), vavg[:, :-1]], axis=1)
    ev = ((q.o - q.c) / a_prev >= 3.0) & (q.v / vprev >= 3.0)
    i15 = imb["15m"][:, q.i5 - 1]                           # sbilanciamento del quarto d'ora appena chiuso
    res = {"reazione di prezzo": [], "ritorno dei compratori": [], "entrambe": [], "nessuna entro 4h (ingresso a +4h)": []}
    tt = {k: [] for k in res}
    for s in range(S):
        last = -10**9
        for i in np.flatnonzero(ev[s]):
            if i - last < 16:
                continue
            last = i
            done = set()
            for k in range(i + 1, min(i + 17, q.c.shape[1] - 97)):
                price = q.c[s, k] > q.h[s, k - 1] and q.c[s, k] > q.o[s, k]
                flow = i15[s, k] >= 0.10
                for name, cond in (("reazione di prezzo", price), ("ritorno dei compratori", flow), ("entrambe", price and flow)):
                    if cond and name not in done:
                        done.add(name)
                        res[name].append(np.log(q.c[s, k + 96] / q.c[s, k]) * 1e4); tt[name].append(q.T[i])
            if not done and i + 16 + 96 < q.c.shape[1]:
                res["nessuna entro 4h (ingresso a +4h)"].append(np.log(q.c[s, i + 16 + 96] / q.c[s, i + 16]) * 1e4)
                tt["nessuna entro 4h (ingresso a +4h)"].append(q.T[i])
    for name in res:
        print(f"  ingresso su {name:34s} -> +24h: {rs.fmt(np.array(res[name]), np.array(tt[name]), 3 * DAY) if len(res[name]) > 5 else len(res[name])}")
    # F3 come OPERAZIONE: stop sotto il minimo dall'innesco (minimo 1,2 ATR 1h, tetto 3,4 % = leva autorizzata), costi 16 bp
    h1 = p.agg(12)
    a1h = rs.atr(h1)
    k1 = np.searchsorted(h1.T, q.T, side="right") - 1
    print("\n F3 come operazione LONG (ingresso al ritorno dei compratori), in R netti:")
    for flow_thr in (0.10, 0.20):
        for tp, hold in ((None, 24), (2.0, 24), (None, 12)):
            R, TT, B = [], [], []
            for s_ in range(S):
                last = -10**9
                for i in np.flatnonzero(ev[s_]):
                    if i - last < 16:
                        continue
                    last = i
                    for k in range(i + 1, min(i + 17, q.c.shape[1] - 1)):
                        if i15[s_, k] >= flow_thr:
                            i5 = q.i5[k]
                            atr = a1h[s_, max(k1[k], 0)]
                            entry = p.o[s_, i5] if i5 < p.n else None
                            if entry is None or not np.isfinite(atr):
                                break
                            dist = min(max(entry - (q.l[s_, i:k + 1].min() - 0.25 * atr), 1.2 * atr), 0.034 * entry)
                            r = rs.bracket(p, s_, i5, 1, entry - dist, entry + tp * dist if tp else entry * 10, hold * 12)
                            if r is not None:
                                e, x, _, why = r
                                net = (x / e - 1) * 1e4 - 16
                                R.append(net / (dist / e * 1e4 + 16)); B.append(net); TT.append(q.T[i])
                            break
            if len(R) > 20:
                print(f"  flusso >= {flow_thr:.2f}, bersaglio {str(tp):4s}, durata {hold}h: R {rs.fmt(np.array(R), np.array(TT), 3 * DAY)}  bp {np.mean(B):+6.1f}  vincenti {np.mean(np.array(R) > 0):4.0%}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
