"""ESPERIMENTO E22 (solo ricerca) - perche' gli short perdono? LONG e SHORT a confronto sul Ghost di 11 mesi.

    python -m backend.v3.x2.lab.exp_shorts registro.pkl.gz

Per lato: esito netto e LORDO (senza costi) in R, quota di costi, stop colpiti, massimo favorevole (MFE) e contrario
(MAE), per regime e per mese con il rendimento del mercato; distanza dello stop."""
import sys

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.ledger_tool import load

DAY = 86_400_000


def main(argv) -> int:
    rows, info = load(argv[0])
    mode = "LIMIT_CLOSE"
    data = [(r.cand, r.outcomes[mode]) for r in rows if r.outcomes[mode].filled and not r.outcomes[mode].truncated]
    side = np.array([c.side for c, _ in data]); T = np.array([c.at_ms for c, _ in data])
    R = np.array([o.r_net for _, o in data])
    denom = np.array([o.stop_frac + 16e-4 for _, o in data])
    gross = np.array([o.gross_frac for _, o in data]) / denom
    cost = np.array([o.fee_frac + o.funding_frac for _, o in data]) / denom
    stopbp = np.array([c.stop_bp for c, _ in data])
    mfe = np.array([o.mfe_r for _, o in data]); mae = np.array([o.mae_r for _, o in data])
    reason = np.array([o.reason for _, o in data]); regime = np.array([c.regime for c, _ in data])
    strat = np.array([c.strategy for c, _ in data])
    hold = np.array([(o.exit_ms - o.fill_ms) / 3_600_000 for _, o in data])
    print(f"{info['periodo']}: {len(data)} candidati eseguiti con ordine limite (tutte le strategie)")
    for s, lab in ((1, "LONG "), (-1, "SHORT")):
        m = side == s
        print(f" {lab}: netto {rs.fmt(R[m], T[m], 3 * DAY)}  lordo {gross[m].mean():+.3f}  costi {cost[m].mean():.3f} R  stop mediano {np.median(stopbp[m]):.0f} bp  "
              f"stop iniziale colpito {np.mean(reason[m] == 'stop'):.0%}  MFE mediano {np.median(mfe[m]):.2f} R  MFE>=1R {np.mean(mfe[m] >= 1):.0%}  MFE>=2R {np.mean(mfe[m] >= 2):.0%}  "
              f"MAE mediano {np.median(mae[m]):.2f} R  durata mediana {np.median(hold[m]):.1f} h")
    print("\n per regime (netto R, n):")
    for g in sorted(set(regime.tolist())):
        print(f"  {g:11s} LONG {R[(regime == g) & (side == 1)].mean() if ((regime == g) & (side == 1)).sum() > 30 else float('nan'):+.3f} ({((regime == g) & (side == 1)).sum():5d})   "
              f"SHORT {R[(regime == g) & (side == -1)].mean() if ((regime == g) & (side == -1)).sum() > 30 else float('nan'):+.3f} ({((regime == g) & (side == -1)).sum():5d})")
    print("\n per strategia (netto R, n):")
    for g in sorted(set(strat.tolist())):
        a, b = (strat == g) & (side == 1), (strat == g) & (side == -1)
        print(f"  {g:13s} LONG {R[a].mean() if a.sum() > 30 else float('nan'):+.3f} ({a.sum():5d})   SHORT {R[b].mean() if b.sum() > 30 else float('nan'):+.3f} ({b.sum():5d})")
    p = rs.Panel(symbols=("BTCUSDT",))
    d = p.agg(288)
    mon = rs.months(T)
    dm = rs.months(d.T)
    print("\n per mese: rendimento di BTC, poi netto R di LONG e SHORT (n)")
    for k in np.unique(mon):
        dd = np.flatnonzero(dm == k)
        btc = (d.c[0, dd[-1]] / d.o[0, dd[0]] - 1) * 100 if len(dd) else float("nan")
        a, b = (mon == k) & (side == 1), (mon == k) & (side == -1)
        print(f"  {int(k) % 12 + 1:02d}: BTC {btc:+6.1f} %   LONG {R[a].mean() if a.sum() > 20 else float('nan'):+.3f} ({a.sum():4d})   SHORT {R[b].mean() if b.sum() > 20 else float('nan'):+.3f} ({b.sum():4d})")
    # short nei mesi di ribasso: vincono?
    down = np.array([k for k in np.unique(mon) if len(np.flatnonzero(dm == k)) and d.c[0, np.flatnonzero(dm == k)[-1]] < d.o[0, np.flatnonzero(dm == k)[0]]])
    md = np.isin(mon, down)
    print(f"\n SHORT nei mesi in cui BTC scende: {rs.fmt(R[md & (side == -1)], T[md & (side == -1)], 3 * DAY)}   LONG nei mesi in cui BTC sale: {rs.fmt(R[~md & (side == 1)], T[~md & (side == 1)], 3 * DAY)}")
    print(f" SHORT nei mesi in cui BTC sale:   {rs.fmt(R[~md & (side == -1)], T[~md & (side == -1)], 3 * DAY)}   LONG nei mesi in cui BTC scende: {rs.fmt(R[md & (side == 1)], T[md & (side == 1)], 3 * DAY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
