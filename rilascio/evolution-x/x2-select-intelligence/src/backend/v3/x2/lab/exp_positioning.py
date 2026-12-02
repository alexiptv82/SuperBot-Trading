"""ESPERIMENTO E23 (solo ricerca) - open interest, posizionamento e funding (archivio pubblico Binance) prevedono il
prezzo (Bitget)? Sono i dati «ortogonali» alle candele: dicono CHI e' esposto, non solo dove e' andato il prezzo.

    python -m backend.v3.x2.lab.exp_positioning DIR_METRICHE

Ipotesi dichiarate PRIMA di guardare i risultati:
 P1 liquidazioni: l'open interest crolla in un'ora (z <= -2,5) mentre il prezzo scende = long liquidati -> rimbalzo
    (LONG); speculare: crolla mentre il prezzo sale = short liquidati -> SHORT.
 P2 nuove posizioni: l'open interest cresce in 4 ore (z >= +2) nel verso del prezzo -> continuazione.
 P3 folla: rapporto long/short dei conti all'estremo (z a 30 giorni >= +2 folla long -> SHORT; <= -2 -> LONG).
 P4 grandi contro folla: i grandi operatori piu' long della folla (differenza degli z >= 2) -> LONG, e viceversa.
 P5 funding: funding nel decimo piu' alto dei suoi 30 giorni -> SHORT; nel decimo piu' basso -> LONG.
Un dato rilevato all'istante t si considera noto 5 minuti dopo. Decisioni ai quarti d'ora.
Misura: bp nel verso dell'ipotesi [t robusto, blocchi >= 4 volte l'orizzonte | mesi concordi | n]. Costo: 16 bp."""
import csv
import json
import sys
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs

DAY, M5 = 86_400_000, 300_000
COLS = ("oi", "oi_value", "top_ls_accounts", "top_ls_positions", "ls_accounts", "taker_ls")


def load(d, p):
    S, N = len(p.symbols), p.n
    out = {k: np.full((S, N), np.nan) for k in COLS}
    for si, s in enumerate(p.symbols):
        a = np.array([[float(x) if x else np.nan for x in r] for r in list(csv.reader(open(Path(d) / f"{s}_metrics_5m.csv")))[1:]])
        t = a[:, 0].astype(np.int64) + M5                    # noto 5 minuti dopo la rilevazione
        # per ogni candela da 5 minuti (chiusura = p.t + 5m): ultima rilevazione nota entro la chiusura
        j = np.searchsorted(t, p.t + M5, side="right") - 1
        ok = j >= 0
        fresh = ok & ((p.t + M5 - t[np.maximum(j, 0)]) <= 6 * M5)       # non piu' vecchia di mezz'ora
        for ci, k in enumerate(COLS):
            v = a[np.maximum(j, 0), ci + 1]
            out[k][si] = np.where(fresh, v, np.nan)
    return out


def rmean(x, w):
    ok = np.isfinite(x)
    cs = np.cumsum(np.where(ok, x, 0.0), axis=1); cn = np.cumsum(ok, axis=1)
    z = np.zeros((x.shape[0], 1))
    s = cs[:, w - 1:] - np.concatenate([z, cs[:, :-w]], axis=1)
    n = cn[:, w - 1:] - np.concatenate([z, cn[:, :-w]], axis=1)
    out = np.full_like(x, np.nan)
    out[:, w - 1:] = np.where(n >= w // 2, s / np.maximum(n, 1), np.nan)
    return out


def zs(x, w):
    m = rmean(x, w)
    v = rmean(x * x, w) - m * m
    return (x - m) / np.sqrt(np.maximum(v, 1e-18))


def chg(x, k):
    out = np.full_like(x, np.nan)
    out[:, k:] = np.log(x[:, k:] / x[:, :-k])
    return out


def main(argv) -> int:
    p = rs.Panel(symbols=tuple(argv[1].split(",")) if len(argv) > 1 else rs.SELECT)
    M = load(argv[0], p)
    c = p.c
    S, N = c.shape
    T = np.broadcast_to(p.t + M5, c.shape)
    dec = ((p.t + M5) % 900_000 == 0)[None, :]
    print(f"metriche allineate: copertura OI {np.isfinite(M['oi']).mean():.1%}, rapporto conti {np.isfinite(M['ls_accounts']).mean():.1%}")
    H = (("4h", 48), ("12h", 144), ("24h", 288), ("72h", 864))
    fw = {hn: np.concatenate([np.log(c[:, h:] / c[:, :-h]), np.full((S, h), np.nan)], axis=1) * 1e4 for hn, h in H}

    def line(lab, sig):
        out = f" {lab:50s}"
        for hn, h in H:
            x = np.where(dec & (sig != 0) & np.isfinite(sig), sig * fw[hn], np.nan)
            out += f" {hn}:{rs.fmt(x, T, max(2 * DAY, 4 * h * M5))}"
        print(out)

    W7, W30 = 7 * 288, 30 * 288
    oi1, oi4 = chg(M["oi"], 12), chg(M["oi"], 48)
    r1, r4 = chg(c, 12), chg(c, 48)
    z1, z4 = zs(oi1, W7), zs(oi4, W7)
    print("\nP1 liquidazioni (crollo dell'open interest in 1 ora)")
    for thr in (-2.5, -4.0):
        line(f"OI 1h z<={thr} e prezzo in calo -> LONG", np.where((z1 <= thr) & (r1 < 0), 1.0, 0.0))
        line(f"OI 1h z<={thr} e prezzo in rialzo -> SHORT", np.where((z1 <= thr) & (r1 > 0), -1.0, 0.0))
    print("\nP2 nuove posizioni (open interest in forte crescita in 4 ore) nel verso del prezzo -> continuazione")
    for thr in (2.0, 3.0):
        line(f"OI 4h z>={thr}, prezzo su -> LONG", np.where((z4 >= thr) & (r4 > 0), 1.0, 0.0))
        line(f"OI 4h z>={thr}, prezzo giu -> SHORT", np.where((z4 >= thr) & (r4 < 0), -1.0, 0.0))
    print("\nP3 folla (rapporto long/short dei conti, z a 30 giorni): contro la folla")
    lz = zs(np.log(M["ls_accounts"]), W30)
    for thr in (2.0, 3.0):
        line(f"folla long z>={thr} -> SHORT", np.where(lz >= thr, -1.0, 0.0))
        line(f"folla short z<=-{thr} -> LONG", np.where(lz <= -thr, 1.0, 0.0))
    print("\nP4 grandi operatori contro folla (z posizioni dei grandi - z conti della folla)")
    tz = zs(np.log(M["top_ls_positions"]), W30)
    dz = tz - lz
    for thr in (2.0, 3.0):
        line(f"grandi piu' long della folla (>= {thr}) -> LONG", np.where(dz >= thr, 1.0, 0.0))
        line(f"grandi piu' short della folla (<= -{thr}) -> SHORT", np.where(dz <= -thr, -1.0, 0.0))
    fpath = Path(argv[0]) / "funding.json"
    if fpath.exists():
        fund = json.loads(fpath.read_text())
        F = np.full((S, N), np.nan)
        for si, s in enumerate(p.symbols):
            fr = np.array(fund.get(s, []), dtype=float)
            if not len(fr):
                continue
            j = np.searchsorted(fr[:, 0], p.t + M5, side="right") - 1
            F[si] = np.where(j >= 0, fr[np.maximum(j, 0), 1] * 1e4, np.nan)         # ultimo funding regolato
        ok = np.isfinite(F)
        print(f"\nP5 funding (ultimo regolato; medio {np.nanmean(F):+.2f} bp, p10 {np.nanquantile(F[ok], 0.1):+.2f}, p90 {np.nanquantile(F[ok], 0.9):+.2f}, massimo {np.nanmax(np.abs(F)):.1f} bp)")
        fz = zs(F, W30)
        for thr in (1.5, 2.5):
            line(f"funding alto z>={thr} -> SHORT", np.where(fz >= thr, -1.0, 0.0))
            line(f"funding basso z<=-{thr} -> LONG", np.where(fz <= -thr, 1.0, 0.0))
        line("funding negativo (short pagano) -> LONG", np.where(F < 0, 1.0, 0.0))
        line("funding oltre 3 bp -> SHORT", np.where(F >= 3.0, -1.0, 0.0))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
