# 01/12/2026 14:07 Europe/Rome (13:07 UTC) — Ripartenza: controllo pre-avvio superato, arresto alle 12:55, seconda correzione pronta

## Fatti
- **12:50:20, il proprietario lancia la ripartenza:**
  - sostituzione atomica di `transizione.py` (`6ac39b10…` → `e4e1e6dd…`) con backup;
  - timer di fine del vecchio collaudo fermato.
- **12:50–12:52:45, controllo pre-avvio superato in produzione:**
  - runner: 27/27 mercati, 604 richieste, 140 s;
  - contesto Fusion in 27 richieste DeepSeek; previsioni Kronos-mini (26), Chronos e LightGBM (27) nel contesto;
  - 27 proposte Ghost;
  - uscite: 27 regole, presa parziale una volta, residuo a take profit.
- **12:52:45, ripartenza:**
  - tetti caricati, quota di oggi, nuovi timer (fine 03/12 12:53:15, cioè 48 ore esatte), pausa tolta.
  - Il primo giro DeepSeek parte: spesa **0,027161 USD**.
- **12:54:52, la procedura ferma il collaudo** con «runner non operativo (StatusText runner_paused)».
  - Pausa rimessa, budget ritirato.
  - Runner riavviato: lo stop è stato pulito, uscita spontanea in 13 s su un limite di 60 s, `Result=success`.
- **Stato alle 13:07 UTC:**
  - stage `85620ed4`, uscite sane, runner fermo (pausa, nessuna autorizzazione);
  - equity 2.000, 0 posizioni;
  - tutti i timer del collaudo fermi e disabilitati.

## Causa (dimostrata dal codice e dai tempi)
- **Ripartenza:** il runner aggiorna lo StatusText solo a FINE tick, e il primo tick dopo la pausa tolta è un giro
  completo (dati dei 27 mercati e analisi DeepSeek della quota: minuti). La procedura aspettava `runner_running` per
  120 s e ha letto il valore precedente.
- **Fine del collaudo:** ha usato lo stesso valore vecchio come «giro concluso» e ha chiesto il riavvio a metà giro.
  Il runner ha comunque concluso il tick prima di uscire.
- **Spesa:** la regola «spesa diversa da zero = rifiuto» avrebbe impedito ogni nuova ripartenza.

## Seconda correzione (solo `transizione.py` `aeb56d5b…`; stage, uscite, strategia, capitale, rischio invariati)
- **Battito al posto dello StatusText:** ripartenza e fine del collaudo leggono `heartbeat.json` (ora e stato di fine
  tick) e aspettano un tick concluso **dopo** la pausa tolta o rimessa, fino a 20 minuti.
- **Spesa già fatta oggi:** ammessa solo se, per ogni AI, entra nella quota di oggi e non a meno di 30 minuti dalla
  mezzanotte UTC. Il Credit Guardian la conta, quindi il totale resta ≤ 3,00 USD. Simulazione nel caso peggiore con
  spesa precedente dello stesso giorno: 2,707 USD in 48 ore.
- **Prove:**
  - test 184/184, con 8 nuovi che usano il vero `heartbeat.json` e lo StatusText vecchio;
  - mutazioni 18/18, comprese quelle che rimettono il codice di prima.
- **Script di verifica:** `verifica_ciclo.py` legge anche il Credit Guardian in sola lettura (prenotazioni aperte, esiti,
  addebiti).
- **GitHub, senza merge:** ramo `claude/evx-collaudo-riparti-20261201`, commit `47382353` (precedente `7f97d78d`).
- In attesa dell'autorizzazione del proprietario.
