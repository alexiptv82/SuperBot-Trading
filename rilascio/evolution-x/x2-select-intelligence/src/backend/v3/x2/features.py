"""X2 - caratteristiche causali (15 minuti, con contesto 1h e 4h) e regime di mercato.

Tutto dipende SOLO da candele gia' chiuse nell'istante di decisione (chiusura della candela da 15 minuti): un test
verifica che troncare la storia non cambi nessun valore passato. Le candele 1h/4h usate in un istante sono solo quelle
che hanno chiuso entro quell'istante.
"""
from __future__ import annotations

from bisect import bisect_right
from math import sqrt
from typing import Optional

from backend.v3.x2.data import H1, H4, M15, Series

WARM_15M, WARM_1H, WARM_4H = 200, 60, 55          # candele contigue minime perche' le caratteristiche siano valide
REGIMES = ("TREND_UP", "TREND_DOWN", "RANGE", "SQUEEZE", "SHOCK", "MIXED")
MACRO_BARS, MACRO_BP = 336, 300.0                  # tendenza di fondo: rendimento a 14 giorni oltre +/-3 %


def ema(x: list, n: int) -> list:
    out, k, e = [], 2.0 / (n + 1), None
    for v in x:
        e = v if e is None else e + k * (v - e)
        out.append(e)
    return out


def rma(x: list, n: int) -> list:
    """Media di Wilder (alfa = 1/n), inizializzata al primo valore."""
    out, e = [], None
    for v in x:
        e = v if e is None else e + (v - e) / n
        out.append(e)
    return out


def true_range(s: Series) -> list:
    out = []
    for i in range(len(s)):
        pc = s.c[i - 1] if i else s.c[i]
        out.append(max(s.h[i] - s.l[i], abs(s.h[i] - pc), abs(s.l[i] - pc)))
    return out


def atr(s: Series, n: int = 14) -> list:
    return rma(true_range(s), n)


def rsi(c: list, n: int = 14) -> list:
    up, dn = [0.0], [0.0]
    for i in range(1, len(c)):
        d = c[i] - c[i - 1]
        up.append(max(d, 0.0)); dn.append(max(-d, 0.0))
    au, ad = rma(up, n), rma(dn, n)
    return [50.0 if (a + b) == 0 else 100.0 * a / (a + b) for a, b in zip(au, ad)]


def adx(s: Series, n: int = 14) -> list:
    pdm, mdm = [0.0], [0.0]
    for i in range(1, len(s)):
        u, d = s.h[i] - s.h[i - 1], s.l[i - 1] - s.l[i]
        pdm.append(u if u > d and u > 0 else 0.0); mdm.append(d if d > u and d > 0 else 0.0)
    tr, p, m = rma(true_range(s), n), rma(pdm, n), rma(mdm, n)
    dx = []
    for a, b, c in zip(tr, p, m):
        pdi, mdi = (100 * b / a, 100 * c / a) if a > 0 else (0.0, 0.0)
        dx.append(0.0 if pdi + mdi == 0 else 100 * abs(pdi - mdi) / (pdi + mdi))
    return rma(dx, n)


def trend(s: Series, fast: int = 20, slow: int = 50) -> list:
    """+1 / -1 se la media veloce e il prezzo stanno dallo stesso lato della media lenta; altrimenti 0."""
    f, sl = ema(s.c, fast), ema(s.c, slow)
    return [1 if a > b and c > b else -1 if a < b and c < b else 0 for a, b, c in zip(f, sl, s.c)]


def _last_closed(times_close: list, at_ms: int) -> int:
    """Indice dell'ultima candela che ha chiuso entro ``at_ms`` (-1 = nessuna)."""
    return bisect_right(times_close, at_ms) - 1


def build_frame(s15: Series, s1h: Series, s4h: Series, funding: Optional[list] = None) -> dict:
    """Colonne allineate alle candele da 15 minuti. ``funding`` = [(ms, tasso)] in ordine di tempo (facoltativo)."""
    if (s15.step_ms, s1h.step_ms, s4h.step_ms) != (M15, H1, H4):
        raise ValueError("invalid_timeframes")
    n = len(s15)
    c, h, l, v = s15.c, s15.h, s15.l, s15.v
    a15, e20, e50, r15 = atr(s15), ema(c, 20), ema(c, 50), rsi(c)
    mid, pct_b, bw = [None] * n, [None] * n, [None] * n
    don_hi, don_lo, vol_ratio = [None] * n, [None] * n, [None] * n
    for i in range(n):
        if i >= 19:
            w = c[i - 19:i + 1]
            m = sum(w) / 20
            sd = sqrt(sum((x - m) ** 2 for x in w) / 20)
            mid[i] = m
            if sd > 0:
                pct_b[i] = (c[i] - (m - 2 * sd)) / (4 * sd)
                bw[i] = 4 * sd / m
        if i >= 20:
            don_hi[i], don_lo[i] = max(h[i - 20:i]), min(l[i - 20:i])     # 20 candele PRECEDENTI (esclusa l'attuale)
            mv = sum(v[i - 20:i]) / 20
            vol_ratio[i] = v[i] / mv if mv > 0 else None
    bw_rank, atr_ratio = [None] * n, [None] * n
    for i in range(n):
        if i >= 115 and bw[i] is not None:
            w = [x for x in bw[i - 95:i + 1] if x is not None]
            bw_rank[i] = sum(1 for x in w if x <= bw[i]) / len(w)
        if i >= 96:
            base = sum(a15[i - 96:i]) / 96
            atr_ratio[i] = a15[i] / base if base > 0 else None
    ret6h = [None if i < 24 else (c[i] / c[i - 24] - 1) * 1e4 for i in range(n)]
    ret24h = [None if i < 96 else (c[i] / c[i - 96] - 1) * 1e4 for i in range(n)]
    # contesto 1h / 4h: solo candele chiuse entro la chiusura della candela da 15 minuti
    a1h, r1h, x1h, t1h = atr(s1h), rsi(s1h.c), adx(s1h), trend(s1h)
    t4h = trend(s4h)
    close1h, close4h = [t + H1 for t in s1h.t], [t + H4 for t in s4h.t]
    run15, run1h, run4h = s15.run(), s1h.run(), s4h.run()
    atr1h, rsi1h, adx1h, trend1h, trend4h, ok = ([None] * n for _ in range(6))
    ret7d, ret14d, macro = [None] * n, [None] * n, [0] * n
    c1h = s1h.c
    fund = [None] * n
    ftimes = [f[0] for f in funding] if funding else []
    for i in range(n):
        at = s15.t[i] + M15
        j, k = _last_closed(close1h, at), _last_closed(close4h, at)
        fresh = j >= 0 and k >= 0 and at - close1h[j] < H1 and at - close4h[k] < H4
        if j >= 0:
            atr1h[i], rsi1h[i], adx1h[i], trend1h[i] = a1h[j], r1h[j], x1h[j], t1h[j]
        if k >= 0:
            trend4h[i] = t4h[k]
        if fresh and run1h[j] > MACRO_BARS:            # contesto di piu' giorni: rendimento a 7 e 14 giorni (candele 1h)
            ret7d[i] = (c1h[j] / c1h[j - MACRO_BARS // 2] - 1) * 1e4
            ret14d[i] = (c1h[j] / c1h[j - MACRO_BARS] - 1) * 1e4
            macro[i] = 1 if ret14d[i] >= MACRO_BP else -1 if ret14d[i] <= -MACRO_BP else 0
        ok[i] = bool(fresh and run15[i] >= WARM_15M and run1h[j] >= WARM_1H and run4h[k] >= WARM_4H)
        if ftimes:
            q = bisect_right(ftimes, at) - 1
            if q >= 0 and at - ftimes[q] <= 9 * H1:        # ultimo tasso regolato, non piu' vecchio di un periodo
                fund[i] = funding[q][1]
    return {"n": n, "t": s15.t, "T": [t + M15 for t in s15.t], "o": s15.o, "h": h, "l": l, "c": c, "v": v,
            "atr15": a15, "atr1h": atr1h, "ema20": e20, "ema50": e50, "rsi15": r15, "rsi1h": rsi1h,
            "bb_mid": mid, "pct_b": pct_b, "bw_rank": bw_rank, "don_hi": don_hi, "don_lo": don_lo,
            "vol_ratio": vol_ratio, "atr_ratio": atr_ratio, "ret6h": ret6h, "ret24h": ret24h,
            "adx1h": adx1h, "trend1h": trend1h, "trend4h": trend4h, "funding": fund, "ok": ok,
            "ret7d": ret7d, "ret14d": ret14d, "macro": macro}


def regime_at(f: dict, i: int) -> str:
    """Regime del mercato alla chiusura della candela i (deterministico, sei stati)."""
    if not f["ok"][i]:
        return "MIXED"
    ar, t1, t4, ax, bw = f["atr_ratio"][i], f["trend1h"][i], f["trend4h"][i], f["adx1h"][i], f["bw_rank"][i]
    if ar is not None and ar >= 2.0:
        return "SHOCK"                                    # espansione violenta della volatilita'
    if t1 == 1 and t4 == 1 and ax >= 20:
        return "TREND_UP"
    if t1 == -1 and t4 == -1 and ax >= 20:
        return "TREND_DOWN"
    if bw is not None and bw <= 0.15:
        return "SQUEEZE"
    if ax < 20:
        return "RANGE"
    return "MIXED"


FEATURE_KEYS = ("atr15_bp", "atr1h_bp", "rsi15", "rsi1h", "pct_b", "bw_rank", "vol_ratio", "atr_ratio", "ret6h",
                "ret24h", "adx1h", "trend1h", "trend4h", "ema20_gap", "ema50_gap", "funding_bp", "ret7d", "ret14d",
                "macro")


def feature_row(f: dict, i: int) -> dict:
    """Fotografia numerica della candela i (per il journal, il Ghost e l'addestramento del filtro)."""
    c, a = f["c"][i], f["atr15"][i]
    return {"atr15_bp": a / c * 1e4, "atr1h_bp": None if f["atr1h"][i] is None else f["atr1h"][i] / c * 1e4,
            "rsi15": f["rsi15"][i], "rsi1h": f["rsi1h"][i], "pct_b": f["pct_b"][i], "bw_rank": f["bw_rank"][i],
            "vol_ratio": f["vol_ratio"][i], "atr_ratio": f["atr_ratio"][i], "ret6h": f["ret6h"][i],
            "ret24h": f["ret24h"][i], "adx1h": f["adx1h"][i], "trend1h": f["trend1h"][i], "trend4h": f["trend4h"][i],
            "ema20_gap": (c - f["ema20"][i]) / a if a > 0 else None,
            "ema50_gap": (c - f["ema50"][i]) / a if a > 0 else None,
            "funding_bp": None if f["funding"][i] is None else f["funding"][i] * 1e4,
            "ret7d": f["ret7d"][i], "ret14d": f["ret14d"][i], "macro": f["macro"][i]}
