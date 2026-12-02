"""SuperBot Evolution X 2.0 - Select Intelligence (laboratorio, 02/12/2026).

Motore quantitativo deterministico: dati -> regime -> strategie -> ingresso -> valore atteso netto -> rischio adattivo
-> protezione dei profitti. Lo STESSO codice decide nel replay storico, nel Ghost e (dopo autorizzazione) in PAPER.

Solo libreria standard: il runner EVX non ha numpy e non deve dipendere da installazioni nuove. Nessuna rete, nessun
orologio, nessuna scrittura nei moduli del motore (``lab/`` contiene gli strumenti di laboratorio che leggono file).

Nessuna autorita' nuova: in produzione il motore PROPONE; RiskManager, Profit Guardian, Credit Guardian, mandato e
servizio indipendente delle uscite restano quelli di Evolution X. Solo PAPER.
"""
X2_VERSION = "x2-lab-0.1"
