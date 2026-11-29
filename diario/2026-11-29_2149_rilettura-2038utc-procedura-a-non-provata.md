# Checkpoint verificabile SuperBot-Trading — 29/11/2026 21:49 Europe/Rome

## Esito

Nuova rilettura accessibile dopo il checkpoint 20:47: alle **20:38 UTC (21:38 Europe/Rome)** è stato riferito un controllo delle impronte dei pacchetti e dello stato Evolution X. La stessa conversazione presenta un comando Termius per la procedura A, ma non contiene prova che il proprietario lo abbia eseguito né un esito post-installazione.

Questo checkpoint è solo documentazione: nessun comando operativo, merge, deploy, Action, VPS, reboot, reset, ordine o API a pagamento è stato eseguito qui.

## Stato consolidato

- Obiettivo invariato: Evolution X futuro motore principale; Falco, Toro e Brain precedente conservati come portafogli PAPER storici, con storici ed EventJournal intatti.
- Falco/Toro: motori precedenti fermi, nessuna nuova apertura. Parametri storici preservati: Falco 1.000 USDT/10 slot/margine 100→250/soglia 60; Toro 1.000 USDT/3 slot/margine 350/soglia 70.
- Brain/Evolution X desiderato: 2.000 USDT, 10 slot, 27 strumenti, margine indicativo 350–400, leva 20–50× con rischio dimensionato, DeepSeek principale e Claude consulente, strategie versionate senza reset.
- Stato live **riferito** alle 20:38 UTC: EVX ancora su stage `a968` (installato `d1778c0` secondo i checkpoint precedenti), servizi attivi, 2.089 MiB RAM disponibili, pausa attiva, solo PAPER, budget/spesa AI zero. Non sono state fornite nuove prove di posizioni aperte; l'ultimo stato documentato resta 0 posizioni.
- Le impronte del pacchetto di installazione e del pacchetto interfaccia sono state riferite come corrispondenti. Nessun hash completo o output grezzo è stato esposto nella conversazione accessibile; non trasformare questa frase in prova di installazione.
- Procedura A: autorizzata (Budget Pacing + interfaccia) e comando preparato, ma **esecuzione non provata**. Mancano esito root, stage `19e4c4470e00b070`/commit `5aba2ed6` installati, campioni post-installazione, rollback e verifica del sito.
- Procedura B/collaudo PAPER 48 h: preparata con tetto 3,00 USD, ma spesa AI non autorizzata e run non avviata.
- Procedura C, connettore Android V2.1, chiave chiusure, copia esterna via Termux e bundle del repository privato restano preparati/consegnati, non collaudati end-to-end.
- Ramo app già pubblicato senza merge: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`.

## Rischio, backup e chiavi

- Vincoli invariati: PAPER, pausa, NO_TRADE valido, protezione equity storica 450 USDT, rischio indicativo 1–1,5% per stop 0,5–0,7%, nessun LIVE implicito.
- Copia cifrata age sul PC: output PowerShell disponibile `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova locale soltanto, non certifica VPS, backup off-host completo o restore.
- Ramo `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato, non installato.
- Nessuna chiave privata, passphrase, token o valore di credenziale è stato letto o scritto.

## PR, SHA e prove

- `diario` prima di questo checkpoint: `0e1c2f86d313841742e27c06d14dbe42ebd7fdc3`.
- RC84 PR #80: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La PR continua a dichiarare test scritti ma non eseguiti indipendentemente.
- App: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`, senza merge.
- Test storici riportati e non rieseguiti qui: transizione 133/133; mutazioni definitive 90/90; procedura C 13/13; Android 27 test e 10 mutazioni; app Jest 216/216, mobile 30/30, pubblicazione 7/7; Budget Pacing 106/106, mutazioni 64/64, EVX 583/583.
- Nuova fonte: conversazione recente accessibile con rilettura alle 20:38 UTC; non equivale a controllo live autonomo di questa esecuzione.

## Modifiche: eseguite, preparate, non approvate

- **Eseguito:** push ramo app senza merge; checkpoint documentali; verifica riferita delle impronte.
- **Preparato/autorizzato ma non provato eseguito:** procedura A.
- **Preparato ma non completato end-to-end:** V2.1, procedura C, copia esterna Termux, bundle repository privato.
- **Non approvato:** spesa AI, procedura B/48 h, LIVE, ordini, merge, reset.

## Blocker e ripresa

1. Non dichiarare la procedura A eseguita finché non esiste l'output root e un controllo post-installazione con stage/commit, servizi, campioni, uscite, protezioni, sito e rollback.
2. Se il comando viene eseguito, leggere il nuovo stato VPS in sola lettura e registrare data/ora precise; preservare pausa e PAPER.
3. Completare telefono/V2.1 e procedura C prima di dichiarare operativa la chiave di chiusura o il backup Termux.
4. Non dichiarare off-host il backup finché non sono verificati file cifrato, impronta, dimensione e prova di decifratura/restore.
5. RC84 resta da verificare offline sullo SHA esatto; nessun merge/deploy.
6. Alla ripresa leggere `STATO.md`, questo checkpoint, quello 20:47 e la versione corrente Library; distinguere sempre osservato, riferito, preparato, autorizzato ed eseguito.
