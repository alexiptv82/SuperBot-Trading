# 02/12/2026 14:34 UTC — Dashboard EVX: correzione completa preparata e provata (NON installata)

**Richiesta del proprietario:** dopo l'apertura V3 PEPEUSDT LONG (15x, margine 74,37 USDT), la dashboard mostrava la
posizione ma senza equity, prezzo corrente, P&L; Fusion "non disponibile"; V2 e V3 mescolati; dati JSON grezzi.

## Diagnosi
- **App Android:** apre la pagina della dashboard EVX (porta locale 8765 verso il socket).
- **Valorizzazione assente:** la contabilita' verificata non valorizza le posizioni aperte (`null` per scelta); il
  publisher non ha rete; mancava una fonte di prezzi recenti.
- **Fusion:** il riquadro leggeva l'indicatore della Fusion di RICERCA del laboratorio (non collegata in produzione).
  La Fusion operativa (intel) e' attiva.
- **Risk Manager, uscite e perdita giornaliera non sono coinvolti:** usano i loro dati (equity senza prezzo di
  mercato e rischio allo stop; candele da 1 minuto proprie).

## Correzione (`DASHBOARD-20261202.md`)
- Il servizio intel pubblica ogni minuto i prezzi correnti delle posizioni (`intel/marks.json`, canale pubblico delle
  uscite).
- Per ogni posizione:
  - prezzo, P&L lordo e netto stimato, rendimento sul margine;
  - stop effettivo con la regola delle uscite, take profit, parziale, pareggio, trailing;
  - versione e setup, durata, ora dell'ultimo dato.
- Risultati complessivi, V2 e V3; equity valorizzata; Fusion dalla pubblicazione intel.
- Pagina leggibile e schede per posizione su telefono; contabilita' verificata (`snapshot.json`) invariata.

## Installazione a caldo (comando `dashboard-v3`, `COMANDO-DASHBOARD.txt`)
- Stage `981e218d0ffc958a` (commit `335a4043`) = V3 + soli file di dashboard e intel (verificato file per file).
- Riavvia solo intel e dashboard; runner e uscite mai riavviati (verificato con il PID); collaudo V3 invariato.
- Errore: ritorno allo stage V3. `transizione.py` sha `24a252b0` (solo aggiunte).

## Prove
- Dashboard 45/45 (7 nuovi); `transizione.py` 231/231 (5 nuovi).
- Anteprime: desktop e telefono, nessuno scorrimento orizzontale a 360 px.
- Ramo @ `617e9353`.

## Dimensionamento della prima posizione V3 (PEPE)
- Il journal e' leggibile solo dall'utente del servizio: comando in sola lettura `COMANDO-RICOSTRUZIONE-V3.txt`, che
  estrae `v3_entry` (scheda, gradino di esposizione, rischio) e `paper_open`.
- Dato certo dalla dashboard: margine 74,37 × 15x = nozionale circa 1.115,6 USDT.

**Nessuna installazione eseguita: serve l'autorizzazione del proprietario.**
