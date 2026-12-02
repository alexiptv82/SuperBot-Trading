"""ESPERIMENTO E1 - le operazioni storiche di Falco/Toro (357, di cui 93 Golden) rilette sulle candele pubbliche.

    python -m backend.v3.x2.lab.exp_golden positions.csv

(a) il simulatore X2 riproduce gli esiti storici reali (stop/bersaglio) sugli stessi ingressi?  (b) che cosa ha fatto
il mercato DOPO gli ingressi (deriva nel verso dell'operazione)?  (c) com'erano i giorni: direzione, ampiezza,
partecipazione dei mercati, volumi."""
import csv
import json
import sys
import time
from bisect import bisect_left

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.sim import CostModel, simulate
from backend.v3.x2.strategies import MARKET, Candidate, ExitPlan
from backend.v3.x2.lab.periods import load_universe

G = {("hawk", "2"), ("bull", "1")}


def main(argv) -> int:
    rows = list(csv.DictReader(open(argv[0])))
    syms = rs.ALL + ("DOTUSDT",)
    uni = load_universe(rs.DATA, syms, "ricerca", warmup_days=0)
    cost = CostModel()
    out = {"golden": [], "dopo": []}
    for r in rows:
        sym = r["symbol"] + "USDT"
        f = json.loads(r["features_json"] or "{}")
        sl = f.get("dec_sl_pct")
        if sym not in uni or not sl:
            continue
        s5 = uni[sym]
        side, t_open = int(r["side"]), int(r["open_ms"])
        k0 = bisect_left(s5.t, t_open)
        if k0 >= len(s5) - 300:
            continue
        ref = s5.o[k0]
        stop = ref * (1 + sl) if side == -1 else ref * (1 - sl)
        m, lev = float(r["entry_margin"] or r["margin_realized"] or 0), float(r["leverage"] or 0)
        r_real = float(r["net"]) / (m * lev * sl) if m and lev else None
        res = {}
        for name, plan in (("tp1.8", ExitPlan(1.8)), ("V3", ExitPlan(2.0, 0.35, 1.0, 1.0, 1.5, 0.8)),
                           ("runner", ExitPlan(4.0, 0.30, 1.5, 1.5, 2.0, 1.5))):
            c = Candidate(sym, "HIST", side, s5.t[k0], ref, stop, sl * 1e4, plan, MARKET, "MIXED", ref * sl / 3)
            o = simulate(s5, k0, c, MARKET, cost)
            res[name] = (o.r_net, o.reason) if o.filled and not o.truncated else (None, o.reason)
        drift = {}
        for hn, h in (("1h", 12), ("4h", 48), ("12h", 144), ("24h", 288)):
            drift[hn] = side * (s5.c[k0 + h - 1] / ref - 1) / sl if k0 + h - 1 < len(s5) else None
        out["golden" if (r["bot"], r["run_no"]) in G else "dopo"].append(
            dict(day=r["open_utc"][:10], kind=r["exit_kind"], r_real=r_real, res=res, drift=drift, side=side,
                 vol=f.get("vol_ratio"), hour=int(r["open_utc"][11:13])))
    for g, v in out.items():
        print(f"\n===== {g}: {len(v)} operazioni nei mercati con candele (su {sum(1 for r in rows if ((r['bot'], r['run_no']) in G) == (g == 'golden'))})")
        real = [x["r_real"] for x in v if x["r_real"] is not None]
        print(f" R reale storico      {rs.stat(real)[1]:+.3f} (n={len(real)})")
        for name in ("tp1.8", "V3", "runner"):
            sim = [x["res"][name][0] for x in v if x["res"][name][0] is not None]
            print(f" R simulato X2 {name:7s} {rs.stat(sim)[1]:+.3f} (n={len(sim)}, t={rs.stat(sim)[2]:+.1f})")
        st = [x for x in v if x["kind"] in ("SL", "TP") and x["res"]["tp1.8"][0] is not None]
        agree = sum(1 for x in st if (x["kind"] == "SL") == (x["res"]["tp1.8"][1] == "stop"))
        print(f" stesso esito (stop/bersaglio) fra storico e simulatore: {agree}/{len(st)}")
        pair = [(x["r_real"], x["res"]["tp1.8"][0]) for x in st if x["r_real"] is not None]
        if pair:
            a, b = np.array(pair).T
            print(f"   sugli stessi: R reale {a.mean():+.3f}, R simulato {b.mean():+.3f}, correlazione {np.corrcoef(a, b)[0, 1]:.2f}")
        print(" deriva dopo l'ingresso nel verso dell'operazione (in R, senza uscite): " + "  ".join(
            f"{h}:{rs.stat([x['drift'][h] for x in v if x['drift'][h] is not None])[1]:+.2f}" for h in ("1h", "4h", "12h", "24h")))
        days = sorted({x["day"] for x in v})
        for d in days:
            w = [x for x in v if x["day"] == d]
            print(f"   {d}: n={len(w):3d} reale {np.mean([x['r_real'] for x in w if x['r_real'] is not None]):+.2f} "
                  f"sim {np.mean([x['res']['tp1.8'][0] for x in w if x['res']['tp1.8'][0] is not None] or [np.nan]):+.2f} "
                  f"deriva4h {np.mean([x['drift']['4h'] for x in w if x['drift']['4h'] is not None]):+.2f} "
                  f"deriva24h {np.mean([x['drift']['24h'] for x in w if x['drift']['24h'] is not None] or [np.nan]):+.2f}")
        for lab, cond in (("volume >= 2x", lambda x: (x["vol"] or 0) >= 2), ("volume < 2x", lambda x: (x["vol"] or 0) < 2),
                          ("ore 12-24 UTC", lambda x: x["hour"] >= 12), ("ore 0-12 UTC", lambda x: x["hour"] < 12)):
            w = [x["r_real"] for x in v if cond(x) and x["r_real"] is not None]
            if len(w) >= 3:
                print(f"   {lab:14s} n={len(w):3d} R reale {np.mean(w):+.2f}")
    # (c) i giorni: mercato dal 10 al 27 ottobre
    p = rs.Panel(symbols=rs.ALL)
    d = p.agg(288)                                        # giornaliere
    h1 = p.agg(12)
    sel = [i for i, s in enumerate(p.symbols) if s in rs.SELECT]
    vol7 = rs.roll_mean(d.v, 7)
    print("\ngiorno      BTC%   media%  mercati_giu  efficienza_BTC  volume/7g  escursione_BTC%")
    for j in range(len(d.t)):
        day = time.strftime("%Y-%m-%d", time.gmtime(d.t[j] / 1000))
        if not ("2026-10-08" <= day <= "2026-10-27"):
            continue
        ret = (d.c[:, j] / d.o[:, j] - 1) * 100
        m = (h1.t >= d.t[j]) & (h1.t < d.t[j] + 86_400_000)
        hb = h1.c[0, m]
        eff = abs(hb[-1] - h1.o[0, m][0]) / np.abs(np.diff(np.concatenate([[h1.o[0, m][0]], hb]))).sum()
        vr = np.nanmean(d.v[sel, j] / vol7[sel, j - 1]) if j > 7 else float("nan")
        print(f"{day}  {ret[0]:+5.1f}  {ret[sel].mean():+5.1f}   {int((ret[sel] < 0).sum())}/{len(sel)}        "
              f"{eff:4.2f}          {vr:4.2f}      {(d.h[0, j] / d.l[0, j] - 1) * 100:4.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
