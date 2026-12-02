"""Ricerca (solo periodo di sviluppo): i candidati hanno una direzione prevedibile PRIMA dei costi?
Rendimento con segno (lato del candidato) dalla chiusura della decisione a +1h/+4h/+12h/+24h/+48h, in bp."""
import json, sys, time
from math import sqrt
from pathlib import Path
from backend.v3.x2.data import M5, M15, load_csv, aggregate
from backend.v3.x2.engine import X2Config
from backend.v3.x2.replay import build_ledger, split_days

D = Path(sys.argv[1]); cfg = X2Config()
uni = {s: load_csv(D / f"{s}_5m.csv", M5) for s in cfg.symbols + cfg.ghost_symbols}
start = min(s.t[0] for s in uni.values()); end = max(s.t[-1] for s in uni.values()); cut = split_days(start, end)
rows = [r for r in build_ledger(uni, end_ms=cut)]
close = {}
for s, s5 in uni.items():
    a = aggregate(s5, M15); close[s] = {t + M15: c for t, c in zip(a.t, a.c)}
H = {"1h": 4, "4h": 16, "12h": 48, "24h": 96, "48h": 192}
def stat(x):
    n = len(x)
    if n < 2: return None
    m = sum(x) / n; sd = sqrt(sum((v - m) ** 2 for v in x) / (n - 1))
    return [n, round(m, 1), round(m / (sd / sqrt(n)), 2) if sd else None]
out = {}
groups = {}
for r in rows:
    c = r.cand
    for key in ((c.strategy, "ALL"), (c.strategy, "LONG" if c.side == 1 else "SHORT"), (c.strategy, c.regime)):
        groups.setdefault(key, []).append(c)
for key, cs in sorted(groups.items()):
    line = {}
    for name, k in H.items():
        x = []
        for c in cs:
            p1 = close[c.symbol].get(c.at_ms + k * M15)
            if p1: x.append(c.side * (p1 / c.ref_price - 1) * 1e4)
        line[name] = stat(x)
    out["|".join(key)] = line
# base: deriva del mercato nel periodo (lungo sempre), per confronto
base = {}
for name, k in H.items():
    x = []
    for s in cfg.symbols:
        ts = sorted(t for t in close[s] if t < cut)
        for t in ts[::k]:
            p1 = close[s].get(t + k * M15)
            if p1: x.append((p1 / close[s][t] - 1) * 1e4)
    base[name] = stat(x)
out["BASE|sempre LONG"] = base
for k, v in out.items():
    print(f"{k:26s} " + "  ".join(f"{h}:{v[h]}" for h in H))
