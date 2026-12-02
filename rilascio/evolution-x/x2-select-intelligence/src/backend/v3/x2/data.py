"""X2 - serie di candele chiuse (colonne di float) e aggregazione causale.

Regole: solo candele CHIUSE; i buchi restano buchi (mai interpolati); una candela aggregata esiste solo se TUTTE le
candele che la compongono esistono. ``run`` = quante candele contigue terminano in ogni posizione (serve a dichiarare
non valide le caratteristiche calcolate a cavallo di un buco).
"""
from __future__ import annotations

import csv
from array import array
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Sequence

M5, M15, H1, H4 = 300_000, 900_000, 3_600_000, 14_400_000


@dataclass
class Series:
    step_ms: int
    t: list = field(default_factory=list)      # apertura (ms)
    o: list = field(default_factory=list)
    h: list = field(default_factory=list)
    l: list = field(default_factory=list)
    c: list = field(default_factory=list)
    v: list = field(default_factory=list)

    def __len__(self) -> int:
        return len(self.t)

    def append(self, t: int, o: float, h: float, l: float, c: float, v: float) -> None:
        if self.t and t <= self.t[-1]:
            raise ValueError("bars_not_increasing")
        if t % self.step_ms or not (0 < l <= min(o, c) and max(o, c) <= h) or v < 0:
            raise ValueError("invalid_bar")
        self.t.append(t); self.o.append(o); self.h.append(h); self.l.append(l); self.c.append(c); self.v.append(v)

    def run(self) -> list:
        """run[i] = numero di candele contigue che terminano in i (1 = la candela segue un buco)."""
        out, n = [], 0
        for i, t in enumerate(self.t):
            n = n + 1 if i and t - self.t[i - 1] == self.step_ms else 1
            out.append(n)
        return out

    def head(self, n: int) -> "Series":
        return Series(self.step_ms, self.t[:n], self.o[:n], self.h[:n], self.l[:n], self.c[:n], self.v[:n])


def load_csv(path, step_ms: int, start_ms: Optional[int] = None, end_ms: Optional[int] = None,
             into: Optional[Series] = None) -> Series:
    """CSV del laboratorio (``fetch_candles``): open_time_ms, open, high, low, close, volume.

    ``start_ms``/``end_ms``: entrano in memoria SOLO le candele con ``start_ms <= apertura`` e chiusura ``<= end_ms``
    (cio' che sta fuori dal periodo consentito non viene letto: e' cosi' che un periodo riservato resta riservato).
    ``into``: prosegue una serie gia' caricata (file successivi dello stesso mercato, in ordine di tempo)."""
    s = into if into is not None else Series(step_ms, array("q"), array("d"), array("d"), array("d"), array("d"),
                                             array("d"))
    with Path(path).open(newline="", encoding="utf-8") as f:
        rows = csv.reader(f)
        if next(rows) != ["open_time_ms", "open", "high", "low", "close", "volume"]:
            raise ValueError("invalid_header")
        for r in rows:
            t = int(r[0])
            if (start_ms is not None and t < start_ms) or (end_ms is not None and t + step_ms > end_ms):
                continue
            s.append(t, float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5]))
    return s


def load_market(dirs: Sequence, symbol: str, step_ms: int = M5, start_ms: Optional[int] = None,
                end_ms: Optional[int] = None) -> Series:
    """Lo stesso mercato da piu' cartelle in ordine di tempo (storico esteso + storico recente)."""
    s = None
    for d in dirs:
        path = Path(d) / f"{symbol}_{step_ms // 60_000}m.csv"
        if path.exists():
            s = load_csv(path, step_ms, start_ms, end_ms, into=s)
    if s is None:
        raise FileNotFoundError(symbol)
    return s


def from_bars(bars: Sequence, step_ms: int) -> Series:
    """Candele del runner (``features.indicators.Bar``, Decimal) -> serie di float. Stessa validazione."""
    s = Series(step_ms)
    for b in bars:
        s.append(int(b.open_time_ms), float(b.open), float(b.high), float(b.low), float(b.close), float(b.volume))
    return s


def aggregate(s: Series, step_ms: int) -> Series:
    """Candele piu' lunghe allineate all'epoca; solo secchi COMPLETI (tutte le candele presenti)."""
    if step_ms <= s.step_ms or step_ms % s.step_ms:
        raise ValueError("invalid_step")
    need = step_ms // s.step_ms
    out = Series(step_ms)
    i, n = 0, len(s)
    while i < n:
        start = s.t[i] - s.t[i] % step_ms
        j = i
        while j < n and s.t[j] < start + step_ms:
            j += 1
        if j - i == need and s.t[i] == start:              # contigue per costruzione: need candele distinte nel secchio
            out.append(start, s.o[i], max(s.h[i:j]), min(s.l[i:j]), s.c[j - 1], sum(s.v[i:j]))
        i = j
    return out
