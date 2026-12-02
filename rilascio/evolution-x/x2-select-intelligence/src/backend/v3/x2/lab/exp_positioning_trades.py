"""ESPERIMENTO E26 (solo ricerca) - gli indizi del posizionamento (E23) come OPERAZIONI con stop, durata e costi veri.

    python -m backend.v3.x2.lab.exp_positioning_trades DIR_METRICHE

 A  LONG quando il rapporto long/short dei conti e' all'estremo alto (z a 30 giorni >= soglia): folla lunga dopo un calo.
 B  SHORT quando l'open interest cresce forte in 4 ore (z >= 2) con il prezzo in rialzo: long affollati.
 C  LONG quando l'open interest crolla in 1 ora (z <= -2,5) con il prezzo in calo: liquidazioni.
Primo segnale dell'episodio (poi pausa per mercato), ingresso all'apertura successiva, stop fisso 3,4 % (il massimo
consentito dalla leva autorizzata) oppure 2 %, uscita a tempo; costi 16 bp + funding REALE (Binance) per la durata.
R netto [t robusto, blocchi >= 4 volte la durata | mesi concordi | n], bp netti, vincenti, stop colpiti."""
import json
import sys
from pathlib import Path

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.exp_positioning import chg, load, zs

DAY, M5 = 86_400_000, 300_000


def main(argv) -> int:
    p = rs.Panel(symbols=rs.SELECT)
    M = load(argv[0], p)
    c = p.c
    S, N = c.shape
    fund = json.loads((Path(argv[0]) / "funding.json").read_text())
    FT = {si: np.array(fund.get(s, []), dtype=float) for si, s in enumerate(p.symbols)}
    dec = ((p.t + M5) % 900_000 == 0)
    W7, W30 = 7 * 288, 30 * 288
    lz = zs(np.log(M["ls_accounts"]), W30)
    z4, z1 = zs(chg(M["oi"], 48), W7), zs(chg(M["oi"], 12), W7)
    r4, r1 = chg(c, 48), chg(c, 12)

    def run(sig, side, stop_frac, hold_h, pause_h):
        R, T, B, why_ = [], [], [], []
        for s in range(S):
            last = -10**9
            for i in np.flatnonzero(sig[s] & dec):
                if i - last < pause_h * 12 or i + 1 >= N:
                    continue
                last = i
                entry = p.o[s, i + 1]
                stop = entry * (1 - side * stop_frac)
                r = rs.bracket(p, s, i + 1, side, stop, entry * (10 if side == 1 else 0.1), hold_h * 12)
                if r is None:
                    continue
                e, x, bars, why = r
                t0, t1 = p.t[i + 1], p.t[i + 1] + bars * M5
                f = FT[s]
                paid = side * f[(f[:, 0] > t0) & (f[:, 0] <= t1), 1].sum() * 1e4 if len(f) else 0.0      # il long paga il funding positivo
                net = side * (x / e - 1) * 1e4 - 16 - paid
                R.append(net / (stop_frac * 1e4 + 16)); B.append(net); T.append(p.t[i] + M5); why_.append(why)
        if len(R) < 15:
            return f"n={len(R)}"
        R, T = np.array(R), np.array(T)
        return (f"R {rs.fmt(R, T, max(3 * DAY, 4 * hold_h * 3_600_000))}  bp {np.mean(B):+7.1f}  vincenti {np.mean(R > 0):4.0%}  "
                f"stop {np.mean(np.array(why_) == 'stop'):4.0%}")

    print("A  LONG con folla lunga all'estremo (rapporto conti, z a 30 giorni)")
    for thr in (2.5, 3.0):
        for stop in (0.034, 0.02):
            for hold in (24, 72):
                print(f"  z>={thr} stop {stop:.1%} durata {hold:2d}h: {run(lz >= thr, 1, stop, hold, 24)}")
    print("   controllo: LONG senza condizione ogni 24 ore, stop 3,4 %, 72h: " + run(np.ones_like(lz, bool), 1, 0.034, 72, 24))
    print("   speculare: SHORT con folla corta all'estremo (z<=-3), stop 3,4 %, 72h: " + run(lz <= -3.0, -1, 0.034, 72, 24))
    print("\nB  SHORT con open interest in forte crescita (4h) e prezzo in rialzo")
    for thr in (2.0, 3.0):
        for hold in (12, 24):
            print(f"  z>={thr} stop 3.4% durata {hold}h: {run((z4 >= thr) & (r4 > 0), -1, 0.034, hold, 12)}")
    print("   speculare: LONG con open interest in crescita e prezzo in calo, 24h: " + run((z4 >= 2.0) & (r4 < 0), 1, 0.034, 24, 12))
    print("\nC  LONG dopo liquidazioni (open interest in crollo in 1h, prezzo in calo)")
    for thr in (-2.5, -4.0):
        for hold in (12, 24):
            print(f"  z<={thr} stop 3.4% durata {hold}h: {run((z1 <= thr) & (r1 < 0), 1, 0.034, hold, 12)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
