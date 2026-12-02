# 02/12/2026 14:42 UTC — Dashboard: correzioni della revisione e comando definitivo

Dashboard approvata dal proprietario; due correzioni puntuali dalla revisione di ChatGPT, piu' l'indicazione delle stime:
1. `intel_marks.read`: oltre alla pubblicazione, deve essere fresca anche la candela di ogni posizione (oltre 5 minuti: senza prezzo).
2. `_results`: una posizione aperta senza valorizzazione rende il non realizzato sconosciuto (mai zero); le aperte si contano dal journal.
3. Stop dinamico, pareggio e trailing ricostruiti dalla dashboard sono indicati come **stima** (non conferma del servizio delle uscite).

- Stage `529095dce691e191` (commit `ecc43243`), `transizione.py` `adbb7ea4`.
- Test mirati: dashboard 37/37 (3 nuovi), transizione 18/18.
- Comando definitivo in `COMANDO-DASHBOARD.txt`: riavvia solo intel e dashboard; runner e uscite non riavviati. NON eseguito.
