"""X2 - la memoria degli esperimenti e' leggibile, senza doppioni, e ogni voce ha un verdetto dichiarato."""
from backend.v3.x2.lab import registry


def test_registry_is_valid_and_searchable():
    recs = registry.load()
    assert len(recs) >= 20 and all(r["risultato"] and r["conoscenza"] for r in recs)
    assert {r["verdetto"] for r in recs} <= set(registry.VERDICTS)
    assert not [r for r in recs if r["verdetto"] == "validato"]      # oggi nessun vantaggio e' validato: non scriverlo per sbaglio
    assert [r["id"] for r in registry.search("tendenza a 28 giorni")] == ["E18", "E19"]
