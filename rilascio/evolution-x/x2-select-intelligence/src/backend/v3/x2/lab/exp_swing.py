"""ESPERIMENTO E18 - gli effetti a piu' giorni come OPERAZIONI con stop, durata e costi (4 ore, 2021-01 -> 2025-06).

    python -m backend.v3.x2.lab.exp_swing DIR_4H

R  RIMBALZO (solo LONG): RSI a 4 ore <= soglia (prima candela dell'episodio), ingresso all'apertura successiva.
T  TENDENZA: ogni 7 giorni, nel verso del rendimento a 28 giorni (se concorde con quello a 7 giorni).
Stop a k ATR giornalieri (tetto 12 %), uscita a tempo; stop e bersaglio nella stessa candela: vince lo stop.
Costi: 16 bp di giro + 1,5 bp ogni 8 ore di funding a sfavore (ipotesi prudente: lo storico del funding non c'e').
Formato: R netto [t robusto a blocchi di 14 giorni | anni concordi | n], bp netti, vincenti, stop colpiti."""
import csv
import sys
import time
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.exp_long_history import SYMS, fmt

H4, DAY = 14_400_000, 86_400_000


def load(d):
    raw = {s: np.array([[float(x) for x in r] for r in list(csv.reader(open(Path(d) / f"{s}_240m.csv")))[1:]]) for s in SYMS}
    t0 = min(a[0, 0] for a in raw.values()); t1 = max(a[-1, 0] for a in raw.values())
    T = np.arange(t0, t1 + 1, H4)
    P = {k: np.full((len(SYMS), len(T)), np.nan) for k in "ohlcv"}
    for i, s in enumerate(SYMS):
        idx = ((raw[s][:, 0] - t0) // H4).astype(int)
        for j, k in enumerate("ohlcv"):
            P[k][i, idx] = raw[s][:, j + 1]
    return T, P


def wilder(x, n=14):
    out = np.full_like(x, np.nan)
    for i in range(x.shape[0]):
        ok = np.isfinite(x[i]); v = x[i, ok]
        if not len(v):
            continue
        o = np.empty_like(v); o[0] = v[0]
        for j in range(1, len(v)):
            o[j] = o[j - 1] + (v[j] - o[j - 1]) / n
        out[i, ok] = o
    return out


def trade(P, s, i, side, stop_dist, hold, tp_r=None, trail_r=None):
    """Ingresso all'apertura della candela i; ritorna (rendimento lordo, candele tenute, motivo)."""
    o, h, l, c = P["o"][s], P["h"][s], P["l"][s], P["c"][s]
    if i >= len(o) or not np.isfinite(o[i]):
        return None
    e = o[i]
    stop = e - side * stop_dist
    tp = e + side * tp_r * stop_dist if tp_r else None
    best = e
    for k in range(i, min(i + hold, len(o))):
        if not np.isfinite(o[k]):
            return None
        adverse = l[k] if side == 1 else h[k]
        if side * (adverse - stop) <= 0:
            px = min(stop, o[k]) if side == 1 else max(stop, o[k])
            return side * (px / e - 1), k - i + 1, "stop"
        fav = h[k] if side == 1 else l[k]
        if tp is not None and side * (fav - tp) >= 0:
            return side * (tp / e - 1), k - i + 1, "tp"
        if trail_r is not None and side * (fav - best) > 0:
            best = fav
            new = best - side * trail_r * stop_dist
            if side * (new - stop) > 0 and side * (best - e) >= 1.0 * stop_dist:
                stop = new
    k = min(i + hold, len(o)) - 1
    if k - i + 1 < hold:
        return None
    return side * (c[k] / e - 1), hold, "time"


def summarize(res, lab):
    if len(res) < 20:
        print(f"  {lab}: n={len(res)}"); return
    R = np.array([r[0] for r in res]); T = np.array([r[1] for r in res]); B = np.array([r[2] for r in res])
    why = [r[3] for r in res]
    print(f"  {lab}: R {fmt(R * 100, T).replace('[', '/100 [')}  bp {B.mean():+7.1f}  vincenti {np.mean(R > 0):4.0%}  stop {np.mean(np.array(why) == 'stop'):4.0%}")


def main(argv) -> int:
    T, P = load(argv[0])
    S, N = P["c"].shape
    c = P["c"]
    Tc = T + H4
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    tr = np.fmax(P["h"] - P["l"], np.fmax(np.abs(P["h"] - pc), np.abs(P["l"] - pc)))
    atr4 = wilder(tr)
    atr_d = atr4 * np.sqrt(6)                              # stima dell'ATR giornaliero dall'ATR a 4 ore
    d = np.diff(c, axis=1, prepend=c[:, :1])
    up, dn = wilder(np.where(np.isfinite(d), np.maximum(d, 0), np.nan)), wilder(np.where(np.isfinite(d), np.maximum(-d, 0), np.nan))
    rsi = np.where(up + dn == 0, 50, 100 * up / np.maximum(up + dn, 1e-300))
    rsi[~np.isfinite(c)] = np.nan
    fund_bp_per_bar = 0.75                                 # 1,5 bp ogni 8 ore

    def run_rebound(thr, k_atr, hold, tp_r=None, trail_r=None, gap=18):
        res = []
        for s in range(S):
            last = -10**9
            for i in np.flatnonzero(rsi[s] <= thr):
                if i - last < gap or i + 1 >= N or not np.isfinite(atr_d[s, i]):
                    last = max(last, i) if i - last < gap else last
                    continue
                last = i
                dist = min(k_atr * atr_d[s, i], 0.12 * c[s, i])
                r = trade(P, s, i + 1, 1, dist, hold, tp_r, trail_r)
                if r is None:
                    continue
                g, bars, why = r
                net = g * 1e4 - 16 - fund_bp_per_bar * bars
                res.append((net / (dist / P["o"][s, i + 1] * 1e4 + 16), Tc[i], net, why))
        return res

    print("R  RIMBALZO dopo RSI 4h basso (LONG). R mostrato x100 (es. +25 = +0,25 R)")
    for thr in (25, 20):
        for k_atr in (1.0, 2.0):
            for hold, hn in ((6, "24h"), (18, "3g"), (42, "7g")):
                summarize(run_rebound(thr, k_atr, hold), f"RSI<={thr} stop {k_atr} ATR giorn. durata {hn}")
    summarize(run_rebound(20, 2.0, 42, tp_r=2.0), "RSI<=20 stop 2 ATR, 7g, bersaglio 2R")
    summarize(run_rebound(20, 2.0, 42, trail_r=1.5), "RSI<=20 stop 2 ATR, 7g, trailing 1,5R dopo +1R")

    def run_trend(k_atr, hold, look=168, confirm=42, min_abs=0.0, sides=(1, -1), step=42, offset=0, cap=0.12):
        res = []
        for s in range(S):
            for i in range(look + offset, N - 1, step):
                if not (np.isfinite(c[s, i]) and np.isfinite(c[s, i - look]) and np.isfinite(atr_d[s, i])):
                    continue
                r28 = np.log(c[s, i] / c[s, i - look]); r7 = np.log(c[s, i] / c[s, i - confirm])
                side = int(np.sign(r28))
                if side == 0 or side not in sides or np.sign(r7) != side or abs(r28) < min_abs:
                    continue
                dist = min(k_atr * atr_d[s, i], cap * c[s, i])
                r = trade(P, s, i + 1, side, dist, hold)
                if r is None:
                    continue
                g, bars, why = r
                net = g * 1e4 - 16 - fund_bp_per_bar * bars
                res.append((net / (dist / P["o"][s, i + 1] * 1e4 + 16), Tc[i], net, why))
        return res

    print("\nT  TENDENZA a 28 giorni confermata a 7 giorni, decisione ogni 7 giorni")
    for k_atr in (1.0, 2.0, 3.0):
        for hold, hn in ((18, "3g"), (42, "7g")):
            summarize(run_trend(k_atr, hold), f"stop {k_atr} ATR giorn. durata {hn}")
    summarize(run_trend(2.0, 42, sides=(1,)), "solo LONG  stop 2 ATR 7g")
    summarize(run_trend(2.0, 42, sides=(-1,)), "solo SHORT stop 2 ATR 7g")
    summarize(run_trend(2.0, 42, min_abs=0.15), "mossa a 28g oltre il 15 %, stop 2 ATR 7g")
    summarize(run_trend(2.0, 42, look=84), "tendenza a 14 giorni, stop 2 ATR 7g")
    print("\nT-bis  CONTROLLO DELLE FASI (revisione indipendente): la stessa regola partendo da 14 giorni/ore diversi")
    for lab, kw in (("stop 1 ATR giorn. durata 3g", dict(k_atr=1.0, hold=18)), ("stop 2 ATR giorn. durata 7g", dict(k_atr=2.0, hold=42)),
                    ("stop STRETTO 3,4 % durata 3g", dict(k_atr=9.0, hold=18, cap=0.034))):
        allres, per = [], []
        for off in range(0, 42, 3):
            r = run_trend(offset=off, **kw)
            allres.extend(r)
            per.append(np.mean([x[0] for x in r]))
        summarize(allres, f"{lab}, TUTTE le fasi")
        print(f"      per fase: minimo {min(per):+.3f}, massimo {max(per):+.3f}, fase 0 (quella della prima prova) {per[0]:+.3f}")
    print("\n  stop tipico: ATR giornaliero stimato mediano = " + f"{np.nanmedian(atr_d / c) * 100:.1f} % del prezzo")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
