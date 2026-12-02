"""Supporto alla RICERCA (numpy; mai importato dal motore ne' dal runner).

Carica le candele attraverso ``periods.load_universe``: valgono gli stessi confini (le riserve restano chiuse). Tutte
le grandezze sono causali: un segnale alla chiusura della candela t usa solo candele chiuse entro t; i rendimenti
futuri servono soltanto a MISURARE (etichette), mai a costruire un segnale."""
from __future__ import annotations

import os
from math import sqrt

import numpy as np

from backend.v3.x2.engine import X2Config
from backend.v3.x2.lab.periods import load_universe

DATA = [d for d in os.environ.get("X2_DATA", "").split(":") if d]
SELECT = X2Config().symbols
ALL = SELECT + X2Config().ghost_symbols


class Panel:
    """Pannello allineato [mercato, candela] a 5 minuti e sue aggregazioni."""

    def __init__(self, dirs=None, symbols=ALL, period="ricerca", **kw):
        uni = load_universe(dirs or DATA, symbols, period, warmup_days=0, **kw)
        t0 = max(s.t[0] for s in uni.values())
        t1 = min(s.t[-1] for s in uni.values())
        self.symbols = list(symbols)
        cols = {k: [] for k in "ohlcv"}
        for s in self.symbols:
            u = uni[s]
            t = np.frombuffer(u.t, dtype=np.int64)
            a, b = np.searchsorted(t, t0), np.searchsorted(t, t1) + 1
            tt = t[a:b]
            if len(tt) != (t1 - t0) // u.step_ms + 1:
                raise ValueError(f"buchi nei dati: {s}")
            for k in "ohlcv":
                cols[k].append(np.frombuffer(getattr(u, k), dtype=np.float64)[a:b].copy())
        self.t = np.arange(t0, t1 + 1, 300_000, dtype=np.int64)
        for k in "ohlcv":
            setattr(self, k, np.vstack(cols[k]))
        self.n = len(self.t)

    def agg(self, k: int) -> "Bars":
        """Candele da k x 5 minuti allineate all'epoca (solo secchi completi)."""
        step = 300_000 * k
        first = int(np.argmax(self.t % step == 0))
        m = (self.n - first) // k
        sl = slice(first, first + m * k)
        sh = (len(self.symbols), m, k)
        b = Bars()
        b.step = step
        b.t = self.t[sl].reshape(m, k)[:, 0]              # apertura
        b.T = b.t + step                                  # chiusura = istante di decisione
        b.o = self.o[:, sl].reshape(sh)[:, :, 0]
        b.h = self.h[:, sl].reshape(sh).max(axis=2)
        b.l = self.l[:, sl].reshape(sh).min(axis=2)
        b.c = self.c[:, sl].reshape(sh)[:, :, -1]
        b.v = self.v[:, sl].reshape(sh).sum(axis=2)
        b.i5 = first + np.arange(m) * k + k               # indice della prima candela da 5 minuti DOPO la chiusura
        return b


class Bars:
    pass


def ema(x: np.ndarray, n: int) -> np.ndarray:
    out = np.empty_like(x)
    k = 2.0 / (n + 1)
    out[..., 0] = x[..., 0]
    for i in range(1, x.shape[-1]):
        out[..., i] = out[..., i - 1] + k * (x[..., i] - out[..., i - 1])
    return out


def rma(x: np.ndarray, n: int) -> np.ndarray:
    out = np.empty_like(x)
    out[..., 0] = x[..., 0]
    for i in range(1, x.shape[-1]):
        out[..., i] = out[..., i - 1] + (x[..., i] - out[..., i - 1]) / n
    return out


def atr(b, n: int = 14) -> np.ndarray:
    pc = np.concatenate([b.c[:, :1], b.c[:, :-1]], axis=1)
    tr = np.maximum(b.h - b.l, np.maximum(np.abs(b.h - pc), np.abs(b.l - pc)))
    return rma(tr, n)


def rsi(c: np.ndarray, n: int = 14) -> np.ndarray:
    d = np.diff(c, axis=1, prepend=c[:, :1])
    up, dn = rma(np.maximum(d, 0), n), rma(np.maximum(-d, 0), n)
    return np.where(up + dn == 0, 50.0, 100.0 * up / np.maximum(up + dn, 1e-300))


def past(c: np.ndarray, k: int) -> np.ndarray:
    """Rendimento logaritmico delle ultime k candele (NaN dove manca la storia)."""
    out = np.full_like(c, np.nan)
    out[:, k:] = np.log(c[:, k:] / c[:, :-k])
    return out


def fwd(c: np.ndarray, h: int) -> np.ndarray:
    """ETICHETTA: rendimento logaritmico delle prossime h candele (NaN in coda). Solo per misurare."""
    out = np.full_like(c, np.nan)
    out[:, :-h] = np.log(c[:, h:] / c[:, :-h])
    return out


def roll_mean(x: np.ndarray, n: int) -> np.ndarray:
    cs = np.cumsum(np.nan_to_num(x), axis=1)
    out = np.full_like(x, np.nan)
    out[:, n - 1:] = (cs[:, n - 1:] - np.concatenate([np.zeros((x.shape[0], 1)), cs[:, :-n]], axis=1)) / n
    return out


def roll_max(x: np.ndarray, n: int) -> np.ndarray:
    """Massimo delle n candele PRECEDENTI (esclusa l'attuale)."""
    from numpy.lib.stride_tricks import sliding_window_view
    out = np.full_like(x, np.nan)
    out[:, n:] = sliding_window_view(x, n, axis=1).max(axis=2)[:, :-1]
    return out


def roll_min(x: np.ndarray, n: int) -> np.ndarray:
    return -roll_max(-x, n)


def stat(x) -> tuple:
    """(n, media, t) ignorando i NaN."""
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 3:
        return n, float("nan"), float("nan")
    sd = x.std(ddof=1)
    return n, float(x.mean()), float(x.mean() / (sd / sqrt(n))) if sd > 0 else float("nan")


def crse(x, T, block_ms: int = 86_400_000) -> tuple:
    """(n, media, t) con errore robusto «a blocchi di tempo»: la media e' quella di TUTTE le osservazioni (ognuna e'
    un segnale operabile, peso uguale); l'errore tiene conto che osservazioni dello stesso blocco (mercati che si
    muovono insieme, finestre sovrapposte) non sono indipendenti. ``x`` e ``T`` allineati sull'ultimo asse.
    NOTA: fare la media «per grappolo» e poi fra grappoli sarebbe distorto quando la numerosita' del grappolo dipende
    da cio' che accade dopo il segnale (verificato il 02/12/2026): per questo si usa la media semplice."""
    x = np.asarray(x, dtype=float)
    T = np.broadcast_to(np.asarray(T), x.shape)
    ok = np.isfinite(x)
    v, tt = x[ok], T[ok]
    n = len(v)
    if n < 5:
        return n, float("nan"), float("nan")
    mean = v.mean()
    u, inv = np.unique(tt // block_ms, return_inverse=True)
    sums = np.bincount(inv, weights=v - mean)
    g = len(u)
    corr = g / (g - 1) if g > 1 else 1.0                   # correzione per pochi blocchi
    se = sqrt(float((sums ** 2).sum()) * corr) / n
    # ATTENZIONE: con blocchi piu' corti di 3-4 volte l'orizzonte dell'etichetta, o con pochi blocchi, l'errore resta
    # SOTTOSTIMATO (t ottimistico). Un t sotto 3 qui non e' un'evidenza.
    return n, float(mean), float(mean / se) if se > 0 else float("nan")


def fmt(x, T, block_ms: int = 86_400_000) -> str:
    n, m, t = crse(x, T, block_ms)
    bm = [(nn, v) for _, nn, v in by_month(np.asarray(x, dtype=float), np.broadcast_to(np.asarray(T), np.shape(x)))
          if nn >= 10]
    agree = sum(1 for nn, v in bm if np.sign(v) == np.sign(m)) / max(1, len(bm))
    xs = np.asarray(x, dtype=float)
    small = np.nanstd(xs) < 5                              # grandezze in R: tre decimali; in punti base: uno
    return f"{m:+7.3f} [t{t:+5.1f}|{agree:4.0%}|n{n}]" if small else f"{m:+7.1f} [t{t:+5.1f}|{agree:4.0%}|n{n}]"


def months(T: np.ndarray) -> np.ndarray:
    """Etichetta AAAAMM per istante (ms)."""
    d = T.astype("datetime64[ms]").astype("datetime64[M]")
    return d.astype(int)                                   # mesi dall'epoca: basta per raggruppare


def by_month(x: np.ndarray, T: np.ndarray) -> list:
    """Media per mese di calendario (per giudicare la stabilita' nel tempo)."""
    m = months(np.asarray(T))
    out = []
    for k in np.unique(m):
        v = x[m == k] if m.shape == np.shape(x) else x[..., m == k]
        v = v[np.isfinite(v)]
        out.append((int(k), len(v), float(v.mean()) if len(v) else float("nan")))
    return out


def bracket(p5: Panel, s: int, i5: int, side: int, stop: float, tp: float, max_bars: int) -> tuple:
    """Esito di un'operazione semplice (stop e bersaglio fissi, durata massima) sulle candele da 5 minuti a partire
    dall'indice ``i5`` (ingresso all'apertura). Stop e bersaglio nella stessa candela: vince lo stop.
    Ritorna (prezzo d'ingresso, prezzo d'uscita, candele tenute, motivo)."""
    e = min(i5 + max_bars, p5.n)
    if i5 >= e:
        return None
    entry = p5.o[s, i5]
    lo, hi = p5.l[s, i5:e], p5.h[s, i5:e]
    hit_s = (lo <= stop) if side == 1 else (hi >= stop)
    hit_t = (hi >= tp) if side == 1 else (lo <= tp)
    ks = int(np.argmax(hit_s)) if hit_s.any() else 10**9
    kt = int(np.argmax(hit_t)) if hit_t.any() else 10**9
    if ks <= kt and ks < 10**9:
        px = min(stop, p5.o[s, i5 + ks]) if side == 1 else max(stop, p5.o[s, i5 + ks])
        return entry, px, ks + 1, "stop"
    if kt < 10**9:
        return entry, tp, kt + 1, "tp"
    if e - i5 < max_bars:
        return None                                        # la storia finisce prima: non e' un esito
    return entry, p5.c[s, e - 1], max_bars, "time"
