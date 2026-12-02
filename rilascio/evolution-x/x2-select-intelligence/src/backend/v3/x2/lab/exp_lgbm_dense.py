"""ESPERIMENTO E16 (solo ricerca) - esiste una combinazione di caratteristiche che prevede la DIREZIONE?

Campione denso: ogni mercato Select, ogni ora chiusa. Etichetta: rendimento delle 12 ore successive in unita' di
volatilita' (ATR a 1 ora). Walk-forward mensile a finestra crescente con purga/embargo di 2 giorni. Fuori campione:
correlazione di rango (IC), rendimento medio del decimo piu' alto (LONG) e piu' basso (SHORT) in bp, al netto di 16 bp.
Base di confronto: regressione lineare sulle stesse caratteristiche e «segno del rendimento a 12 ore»."""
import sys

import numpy as np

from backend.v3.x2.lab import rs

DAY = 86_400_000
HZ = 12


def features(p):
    h1 = p.agg(12)
    c, S, N = h1.c, h1.c.shape[0], h1.c.shape[1]
    a = rs.atr(h1)
    av = a / c
    out, names = [], []

    def add(n, x):
        names.append(n); out.append(x)

    for n, k in (("r1h", 1), ("r4h", 4), ("r12h", 12), ("r24h", 24), ("r3d", 72), ("r7d", 168), ("r14d", 336)):
        add(n, rs.past(c, k) / (av * np.sqrt(k)))
    add("rsi1h", rs.rsi(c))
    add("rsi6", rs.rsi(c, 6))
    for n, k in (("e20", 20), ("e50", 50), ("e200", 200)):
        add("gap_" + n, (c - rs.ema(c, k)) / a)
    hi, lo = rs.roll_max(h1.h, 24), rs.roll_min(h1.l, 24)
    add("pos24", (c - lo) / np.maximum(hi - lo, 1e-12))
    hi, lo = rs.roll_max(h1.h, 168), rs.roll_min(h1.l, 168)
    add("pos7d", (c - lo) / np.maximum(hi - lo, 1e-12))
    add("atr_ratio", a / rs.roll_mean(a, 168))
    add("vol1_24", h1.v / rs.roll_mean(h1.v, 24))
    add("vol24_7d", rs.roll_mean(h1.v, 24) / rs.roll_mean(h1.v, 168))
    rng = np.maximum(h1.h - h1.l, 1e-12)
    add("wick_lo", (np.minimum(h1.o, c) - h1.l) / rng)
    add("wick_hi", (h1.h - np.maximum(h1.o, c)) / rng)
    add("body", (c - h1.o) / a)
    b = p.symbols.index("BTCUSDT")
    for n, k in (("btc_r1h", 1), ("btc_r4h", 4), ("btc_r24h", 24)):
        add(n, np.broadcast_to((rs.past(c, k) / (av * np.sqrt(k)))[b], c.shape).copy())
    r4, r24 = rs.past(c, 4), rs.past(c, 24)
    add("breadth4", np.broadcast_to((r4 > 0).mean(axis=0), c.shape).copy())
    add("breadth24", np.broadcast_to((r24 > 0).mean(axis=0), c.shape).copy())
    add("xs24", (r24 - np.nanmean(r24, axis=0, keepdims=True)) / av)
    add("xs4", (r4 - np.nanmean(r4, axis=0, keepdims=True)) / av)
    # niente ora e giorno della settimana: sono uguali per tutti i mercati e permettono agli alberi di memorizzare
    # gli episodi (osservazione della revisione indipendente)
    y = rs.fwd(c, HZ) / (av * np.sqrt(HZ))
    yb = rs.fwd(c, HZ) * 1e4
    return h1, np.stack(out, axis=2), names, y, yb


def main() -> int:
    import lightgbm as lgb
    p = rs.Panel(symbols=rs.SELECT)
    h1, X, names, y, yb = features(p)
    S, N, F = X.shape
    T = np.broadcast_to(h1.T, (S, N))
    ok = np.isfinite(y) & np.isfinite(X[:, :, names.index("r14d")]) & np.isfinite(X[:, :, names.index("gap_e200")])
    ok[:, :400] = False
    Xf, yf, ybf, Tf = X[ok], y[ok], yb[ok], T[ok]
    mon = rs.months(Tf)
    months = sorted(set(mon.tolist()))
    print(f"campione denso: {len(yf)} righe, {F} caratteristiche, {len(months)} mesi")
    params = dict(objective="regression", learning_rate=0.03, num_leaves=8, min_data_in_leaf=400, feature_fraction=0.6,
                  bagging_fraction=0.6, bagging_freq=1, lambda_l2=20.0, verbose=-1, seed=7, num_threads=1)
    res = {k: ([], []) for k in ("lgb_long", "lgb_short", "lin_long", "lin_short", "mom_long", "mom_short")}
    ics = {"lgb": [], "lin": []}
    imp = np.zeros(F)
    print("mese     n     IC lgbm  IC lineare   LONG decimo alto (bp)   SHORT decimo basso (bp)")
    for m in months[3:]:
        te = mon == m
        tr = Tf < Tf[te].min() - 2 * DAY - HZ * 3_600_000
        if tr.sum() < 10000 or te.sum() < 500:
            continue
        model = lgb.train(params, lgb.Dataset(Xf[tr], np.clip(yf[tr], -4, 4), feature_name=names), 300)
        pred = model.predict(Xf[te])
        imp += model.feature_importance("gain")
        mu, sd = np.nanmean(Xf[tr], axis=0), np.nanstd(Xf[tr], axis=0) + 1e-9
        Z = np.nan_to_num((Xf[tr] - mu) / sd)
        w = np.linalg.solve(Z.T @ Z + 500.0 * np.eye(F), Z.T @ np.clip(yf[tr], -4, 4))
        plin = np.nan_to_num((Xf[te] - mu) / sd) @ w
        rk = lambda v: np.argsort(np.argsort(v))
        ic_l, ic_n = np.corrcoef(rk(pred), rk(yf[te]))[0, 1], np.corrcoef(rk(plin), rk(yf[te]))[0, 1]
        ics["lgb"].append(ic_l); ics["lin"].append(ic_n)
        bt, tt = ybf[te], Tf[te]
        mom = Xf[te][:, names.index("r12h")]
        for key, pr in (("lgb", pred), ("lin", plin), ("mom", mom)):
            hi, lo = pr >= np.quantile(pr, 0.9), pr <= np.quantile(pr, 0.1)
            res[key + "_long"][0].extend((bt[hi] - 16).tolist()); res[key + "_long"][1].extend(tt[hi].tolist())
            res[key + "_short"][0].extend((-bt[lo] - 16).tolist()); res[key + "_short"][1].extend(tt[lo].tolist())
        hi, lo = pred >= np.quantile(pred, 0.9), pred <= np.quantile(pred, 0.1)
        print(f"{m % 12 + 1:02d}   {int(te.sum()):6d}   {ic_l:+.3f}    {ic_n:+.3f}      {bt[hi].mean() - 16:+8.1f}               {-bt[lo].mean() - 16:+8.1f}")
    print("\nFUORI CAMPIONE (bp netti per operazione da 12 ore; t robusto a blocchi di 3 giorni):")
    for k, lab in (("lgb_long", "LightGBM  LONG  decimo alto"), ("lgb_short", "LightGBM  SHORT decimo basso"),
                   ("lin_long", "lineare   LONG  decimo alto"), ("lin_short", "lineare   SHORT decimo basso"),
                   ("mom_long", "momentum  LONG  (12h piu' forte)"), ("mom_short", "momentum  SHORT (12h piu' debole)")):
        print(f"  {lab:34s} {rs.fmt(np.array(res[k][0]), np.array(res[k][1]), 3 * DAY)}")
    print(f"  IC medio: LightGBM {np.mean(ics['lgb']):+.4f} (mesi + {np.mean(np.array(ics['lgb']) > 0):.0%}), lineare {np.mean(ics['lin']):+.4f} (mesi + {np.mean(np.array(ics['lin']) > 0):.0%})")
    order = np.argsort(-imp)[:10]
    print("  caratteristiche piu' usate: " + ", ".join(f"{names[i]} {imp[i] / imp.sum():.0%}" for i in order))
    return 0


if __name__ == "__main__":
    sys.exit(main())
