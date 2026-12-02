"""ESPERIMENTO E15 (solo ricerca) - LightGBM apporta qualcosa rispetto a una base semplice?

    python -m backend.v3.x2.lab.exp_lgbm registro.pkl.gz

Campione: tutti i candidati delle strategie (Ghost storico), etichetta = esito netto in R con ingresso a mercato.
Walk-forward a finestra crescente per mese: si addestra SOLO su candidati il cui esito si e' concluso prima dell'inizio
del mese di prova meno 2 giorni (purga + embargo), si prova sul mese successivo. Mai un dato del futuro.
Confronto fuori campione, mese per mese:
  B0 tutti i candidati;  B1 base semplice: gruppi (strategia, lato, regime) con media storica > 0;
  L1 LightGBM: candidati con previsione > 0;  L2 LightGBM: il 20 % migliore del mese;  IC = correlazione di rango."""
import sys

import numpy as np

from backend.v3.x2.lab import rs
from backend.v3.x2.lab.ledger_tool import load

DAY = 86_400_000


def main(argv) -> int:
    import lightgbm as lgb
    rows, info = load(argv[0])
    mode = argv[1] if len(argv) > 1 else "MARKET"
    data = [r for r in rows if r.outcomes[mode].filled and not r.outcomes[mode].truncated]
    strategies = sorted({r.cand.strategy for r in data})
    regimes = sorted({r.cand.regime for r in data})
    keys = sorted({k for r in data[:2000] for k, v in r.cand.features.items() if isinstance(v, (int, float)) or v is None})
    X = np.array([[np.nan if r.cand.features.get(k) is None else float(r.cand.features[k]) for k in keys]
                  + [r.cand.side, strategies.index(r.cand.strategy), regimes.index(r.cand.regime)] for r in data])
    names = keys + ["side", "strategy", "regime"]
    # caratteristiche «nel verso dell'operazione»: lo stesso segnale vale per LONG e SHORT
    side = X[:, names.index("side")]
    for k in ("ret6h", "ret24h", "ret7d", "ret14d", "trend1h", "trend4h", "macro", "ema20_gap", "ema50_gap", "rs",
              "btc_trend1h", "funding_bp"):
        if k in names:
            X = np.column_stack([X, X[:, names.index(k)] * side]); names.append(k + "_dir")
    y = np.array([r.outcomes[mode].r_net for r in data])
    t_dec = np.array([r.cand.at_ms for r in data])
    t_end = np.array([r.outcomes[mode].exit_ms for r in data])
    grp = np.array([f"{r.cand.strategy}|{r.cand.side}|{r.cand.regime}" for r in data])
    mon = rs.months(t_dec)
    months = sorted(set(mon.tolist()))
    print(f"{info['periodo']}: {len(data)} candidati ({mode}), {len(names)} caratteristiche, mesi {len(months)}; R medio {y.mean():+.3f}")
    params = dict(objective="regression", learning_rate=0.03, num_leaves=8, min_data_in_leaf=150, feature_fraction=0.7,
                  bagging_fraction=0.7, bagging_freq=1, lambda_l2=10.0, verbose=-1, seed=7, num_threads=1)
    cat = [names.index("strategy"), names.index("regime")]
    pool = {k: ([], []) for k in ("B0", "B1", "L1", "L2", "L2inv")}
    ics, imp = [], np.zeros(len(names))
    print("mese    n    B0      B1 (n)        L1 (n)        L2 top20%    IC")
    for m in months[3:]:
        te = mon == m
        start = t_dec[te].min()
        tr = t_end < start - 2 * DAY
        if tr.sum() < 1500 or te.sum() < 100:
            continue
        # base semplice: media storica per gruppo, con restringimento (k = 20) verso la media generale
        gm, mu = {}, y[tr].mean()
        for g in set(grp[tr].tolist()):
            v = y[tr][grp[tr] == g]
            gm[g] = (v.sum() + 20 * mu) / (len(v) + 20)
        b1 = np.array([gm.get(g, mu) > 0 for g in grp[te]])
        model = lgb.train(params, lgb.Dataset(X[tr], y[tr], feature_name=names, categorical_feature=cat), 250)
        pred = model.predict(X[te])
        imp += model.feature_importance("gain")
        yt, tt = y[te], t_dec[te]
        ic = np.corrcoef(np.argsort(np.argsort(pred)), np.argsort(np.argsort(yt)))[0, 1]
        ics.append(ic)
        ptr = model.predict(X[tr])                      # soglie dalle previsioni di ADDESTRAMENTO: nessuno sguardo al mese di prova
        top = pred >= np.quantile(ptr, 0.8)
        bot = pred <= np.quantile(ptr, 0.2)
        sel = {"B0": np.ones(len(yt), bool), "B1": b1, "L1": pred > 0, "L2": top, "L2inv": bot}
        for k, s in sel.items():
            pool[k][0].extend(yt[s].tolist()); pool[k][1].extend(tt[s].tolist())
        f = lambda s: f"{yt[s].mean():+.3f} ({int(s.sum()):4d})" if s.sum() else "   -   (   0)"
        print(f"{m % 12 + 1:02d}   {int(te.sum()):5d}  {yt.mean():+.3f}  {f(b1)}  {f(pred > 0)}  {f(top)}  {ic:+.3f}")
    print("\nFUORI CAMPIONE, tutti i mesi di prova (R netto per operazione; t robusto a blocchi di 3 giorni):")
    for k, lab in (("B0", "tutti i candidati"), ("B1", "base semplice (gruppi > 0)"), ("L1", "LightGBM previsione > 0"),
                   ("L2", "LightGBM 20 % migliore"), ("L2inv", "LightGBM 20 % peggiore")):
        v, t = np.array(pool[k][0]), np.array(pool[k][1])
        print(f"  {lab:28s} {rs.fmt(v, t, 3 * DAY) if len(v) > 5 else 'n=' + str(len(v))}")
    print(f"  IC medio {np.mean(ics):+.4f} (mesi positivi {np.mean(np.array(ics) > 0):.0%})")
    order = np.argsort(-imp)[:12]
    print("  caratteristiche piu' usate: " + ", ".join(f"{names[i]} {imp[i] / imp.sum():.0%}" for i in order))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
