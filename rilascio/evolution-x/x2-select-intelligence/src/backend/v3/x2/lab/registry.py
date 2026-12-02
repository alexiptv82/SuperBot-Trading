"""Memoria degli esperimenti X2: un registro versionato (``esperimenti.jsonl``) da consultare PRIMA di una nuova prova.

    python -m backend.v3.x2.lab.registry                 # elenco
    python -m backend.v3.x2.lab.registry cerca momentum  # ricerca nel testo

Ogni riga: id, data, famiglia, ipotesi, dati, metodo, risultato (i numeri cosi' come sono usciti), verdetto
(escluso | debole | da_verificare | validato | strumento), cio' che resta riutilizzabile, file di output, commit.
Regola: non si ripete una prova gia' registrata cambiando solo piccoli parametri; se la si riapre, si spiega perche'."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PATH = Path(__file__).with_name("esperimenti.jsonl")
VERDICTS = ("escluso", "debole", "da_verificare", "validato", "strumento")
FIELDS = ("id", "data", "famiglia", "ipotesi", "dati", "metodo", "risultato", "verdetto", "conoscenza", "output")


def load(path: Path = PATH) -> list:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            if set(FIELDS) - set(rec) or rec["verdetto"] not in VERDICTS:
                raise ValueError(f"record non valido: {rec.get('id')}")
            out.append(rec)
    if len({r["id"] for r in out}) != len(out):
        raise ValueError("id duplicato")
    return out


def search(text: str, path: Path = PATH) -> list:
    t = text.lower()
    return [r for r in load(path) if t in json.dumps(r, ensure_ascii=False).lower()]


def main(argv) -> int:
    recs = search(argv[1]) if len(argv) > 1 and argv[0] == "cerca" else load()
    for r in recs:
        print(f"{r['id']:5s} {r['verdetto']:13s} {r['famiglia']:22s} {r['ipotesi']}")
        if len(argv) > 1:
            print(f"      risultato: {r['risultato']}\n      conoscenza: {r['conoscenza']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
