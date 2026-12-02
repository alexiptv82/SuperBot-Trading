"""Periodi dello storico X2: ricerca e riserve. UNICO punto che decide quali candele entrano in memoria.

Storia (02/12/2026). Il primo replay teneva riservato l'«ultimo terzo» (dal 03/10/2026). La revisione ha trovato che
non era piu' pulito: (1) un'analisi per quindicine ha stampato il rendimento di BTC del 1-15 ottobre e ha incluso i
candidati del 3 ottobre; (2) gli esiti dei candidati di fine settembre erano simulati con prezzi successivi al
confine; (3) il registro esportato conteneva anche le righe del periodo riservato (mai analizzate, ma presenti);
(4) le 93 operazioni Golden di Falco/Toro (12-16/10) e le 251 successive stanno proprio li', e il loro esito era gia'
noto. Per studiarle servono quelle candele. Da qui la nuova ripartizione, applicata ALLA FONTE:

* ``ricerca``          2025-12-01 -> 2026-11-01: tutto il lavoro di ricerca (walk-forward compreso).
* ``riserva_recente``  2026-11-01 -> fine dati: mai letta da nessuno strumento (il vecchio controllo per quindicine si
                       fermava al 15/10; nessun esito la raggiungeva).
* ``riserva_storica``  inizio dati (06/2025) -> 2025-12-01: scaricata il 02/12/2026 e mai analizzata; altro regime.

Le riserve si aprono UNA volta, a regole ferme, con ``apri_riserva=True``: ogni apertura lascia una riga in
``ACCESSI-RISERVA.jsonl`` accanto ai dati. Le candele fuori dal periodo richiesto non vengono caricate."""
from __future__ import annotations

import calendar
import json
import time
from pathlib import Path
from typing import Optional, Sequence

from backend.v3.x2.data import M5, Series, load_market

DAY_MS = 86_400_000


def _ms(day: str) -> int:
    return calendar.timegm(time.strptime(day, "%Y-%m-%d")) * 1000


PERIODS = {
    "ricerca": (_ms("2025-12-01"), _ms("2026-11-01")),
    "riserva_recente": (_ms("2026-11-01"), None),
    "riserva_storica": (None, _ms("2025-12-01")),
}
SEALED = ("riserva_recente", "riserva_storica")


def bounds(period: str, start_ms: Optional[int] = None, end_ms: Optional[int] = None) -> tuple:
    """Confini del periodo, eventualmente ristretti (mai allargati) da ``start_ms``/``end_ms``."""
    a, b = PERIODS[period]
    if start_ms is not None:
        a = start_ms if a is None else max(a, start_ms)
    if end_ms is not None:
        b = end_ms if b is None else min(b, end_ms)
    return a, b


def load_universe(dirs: Sequence, symbols: Sequence, period: str, *, start_ms: Optional[int] = None,
                  end_ms: Optional[int] = None, warmup_days: int = 20, apri_riserva: bool = False,
                  motivo: str = "") -> dict:
    """{mercato: Series a 5 minuti} limitate al periodo. Le candele PRIMA dell'inizio (``warmup_days``) servono solo a
    scaldare le caratteristiche causali; quelle DOPO la fine non entrano mai in memoria."""
    if period in SEALED:
        if not apri_riserva:
            raise PermissionError(f"periodo riservato: {period} (si apre una volta, a regole ferme)")
        log = Path(dirs[-1]).parent / "ACCESSI-RISERVA.jsonl"
        with log.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "periodo": period,
                                "motivo": motivo, "mercati": list(symbols)}, ensure_ascii=False) + "\n")
    a, b = bounds(period, start_ms, end_ms)
    lo = None if a is None else a - warmup_days * DAY_MS
    if period == "ricerca" or period == "riserva_recente":
        # il riscaldamento non puo' pescare dalla riserva storica senza aprirla: per la ricerca si ferma al suo inizio
        floor = PERIODS["ricerca"][0]
        lo = floor if lo is None else max(lo, floor)
    return {s: load_market(dirs, s, M5, lo, b) for s in symbols}


def describe(period: str, universe: dict) -> dict:
    a, b = PERIODS[period]
    first = min(s.t[0] for s in universe.values())
    last = max(s.t[-1] + s.step_ms for s in universe.values())
    f = lambda ms: time.strftime("%Y-%m-%d %H:%M", time.gmtime(ms / 1000))
    return {"periodo": period, "dal_utc": f(a if a is not None else first), "al_utc": f(b if b is not None else last),
            "prima_candela_in_memoria": f(first), "ultima_chiusura_in_memoria": f(last)}


__all__ = ["PERIODS", "SEALED", "bounds", "load_universe", "describe", "Series"]
