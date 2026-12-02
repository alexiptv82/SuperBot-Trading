"""Ricerca (SOLO periodo di sviluppo): esito Ghost per strategia, lato e allineamento con la tendenza di fondo,
con varianti dichiarate dello stop. Il periodo di verifica finale non viene mai letto da questo strumento."""
import json
import sys
import time
from math import sqrt
from pathlib import Path

from backend.v3.x2.data import M5, load_csv
from backend.v3.x2.engine import X2Config
from backend.v3.x2.replay import build_ledger, split_days
from backend.v3.x2.strategies import StrategyParams


def stat(x):
    n = len(x)
    if n < 20:
        return None
    m = sum(x) / n
    sd = sqrt(sum((v - m) ** 2 for v in x) / (n - 1))
    return f"n={n:5d} E={m:+.3f} t={m / (sd / sqrt(n)):+.1f}"


def main(argv) -> int:
    d, cfg = Path(argv[0]), X2Config()
    uni = {s: load_csv(d / f"{s}_5m.csv", M5) for s in cfg.symbols + cfg.ghost_symbols}
    start, end = min(s.t[0] for s in uni.values()), max(s.t[-1] for s in uni.values())
    cut = split_days(start, end)
    funding = {s: [tuple(x) for x in v] for s, v in json.loads((d.parent / "funding.json").read_text()).items()}
    for label, p in (("stop 1,2 ATR (base)", StrategyParams()),
                     ("stop 2,5 ATR, tetto 4", StrategyParams(stop_atr=2.5, stop_atr_max=4.0))):
        rows = build_ledger(uni, params=p, funding=funding, end_ms=cut)
        print(f"== {label}: candidati {len(rows)} (fino al {time.strftime('%Y-%m-%d', time.gmtime(cut / 1000))})")
        for mode in ("LIMIT_CLOSE", "MARKET"):
            g: dict = {}
            for r in rows:
                o, c = r.outcomes[mode], r.cand
                if not o.filled or o.truncated:
                    continue
                al = c.side * (c.features.get("macro") or 0)
                for k in ((c.strategy, "tutti"), (c.strategy, "LONG" if c.side == 1 else "SHORT"),
                          (c.strategy, "fondo " + ("a favore" if al > 0 else "contro" if al < 0 else "neutro"))):
                    g.setdefault(k, []).append(o.r_net)
            for k in sorted(g):
                if stat(g[k]):
                    print(f"  {mode:12s} {k[0]:13s} {k[1]:15s} {stat(g[k])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
