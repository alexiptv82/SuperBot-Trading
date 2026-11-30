# Checkpoint verificabile SuperBot-Trading — 30/11/2026 09:45 Europe/Rome

## Esito e perimetro

Novità verificata rispetto al checkpoint doppio delle 06:50:

1. la nuova interfaccia SuperBot con Evolution X come sezione principale è stata **pubblicata e verificata dal vivo**;
2. il proprietario ha confermato di aver scaricato il pacchetto Android V2.1 e, dopo il test mostrato nella conversazione, ha scritto **«funziona ✅»**.

La seconda evidenza certifica un collaudo manuale di base riferito dall'utente, non un collaudo completo di avvio automatico, riavvio, pairing sicuro, Procedura C o copia off-host.

Questo checkpoint è solo documentazione. Non esegue codice operativo, merge, deploy, GitHub Actions, accessi VPS, reboot, reset, ordini o API a pagamento.

## Obiettivo e decisioni invariati

- Trading esclusivamente **PAPER**; storici, contabilità ed `EventJournal` devono restare intatti.
- Evolution X è il futuro motore principale; strategie e regole devono essere versionate senza riscrivere la storia.
- `NO_TRADE` e slot vuoto restano scelte valide; l'advisory LONG non deve forzare ingressi.
- DeepSeek è l'analista principale desiderato, Claude consulente; spesa AI e procedura B/48h richiedono approvazione separata.
- Nessun LIVE, merge, deploy, reset o riavvio senza autorizzazione esplicita.

## Tre portafogli PAPER: desiderato vs implementato/provato

| Portafoglio | Configurazione/rischio desiderati o storici | Stato implementato/provato |
| --- | --- | --- |
| **Falco** | Classico rules-only; 1.000 USDT storici, 10 slot, margine 100→250, soglia 60; protezioni e storico preservati. | Motore legacy fermo nella dismissione reversibile; nessuna nuova apertura documentata. Storico ed EventJournal da conservare. |
| **Toro** | Classico rules-only; 1.000 USDT storici, 3 slot, margine 350, soglia 70; rischio dimensionato e stop protetti. | Motore legacy fermo; nessuna nuova apertura documentata. Storico ed EventJournal da conservare. |
| **Brain / Evolution X** | PAPER 2.000 USDT, 10 slot, 27 strumenti, size/margine indicativi 350–400, leva 20–50× solo entro il rischio allo stop; memoria e strategie versionate. | Budget Pacing installato su stage `19e4c4470e00b070` / commit `5aba2ed61cc9`; interfaccia Evolution X ora online. Ultimo stato documentato: pausa, PAPER e budget AI zero. Ultima prova esplicita di posizioni: 0 alle 05:02 UTC; nessuna nuova lettura indipendente qui. |

## Procedura A: completata secondo le prove disponibili

### Budget Pacing

- Esito OK alle 04:55:05 UTC.
- Stage `19e4c4470e00b070`, commit `5aba2ed61cc9`.
- Backup del passaggio verificato due volte; 10 campioni superati.
- Chiusura senza chiave rifiutata; nessun token consumato.
- Stato post-installazione documentato: PAPER, pausa, 2.000 USDT, 0 posizioni, budget AI disattivo e 8/8 servizi.

**Fonte:** checkpoint `diario/2026-11-30_0608_pacing-installato-interfaccia-fermata-script-corretto.md`.

### Interfaccia Evolution X

- Il proprietario ha eseguito il comando della sola interfaccia; esito `UI_EXIT_CODE=0`.
- Verifica in sola lettura documentata alle 08:30 UTC:
  - sito raggiungibile con risposta 200;
  - impronta dell'index online coincidente con build installata e candidata;
  - bundle online con Evolution X come sezione principale;
  - manifest e service worker rispondono 200: PWA invariata, senza necessità di reinstallazione;
  - backend dell'app risponde come atteso;
  - rollback della UI presente;
  - servizi Evolution X necessari dichiarati attivi.
- Procedura A può quindi essere considerata completa al livello di prova documentato.

**Fonte:** commit `diario` `ae9a99c7acefd2a64bd122957cd5dea282de9050` e checkpoint `diario/2026-11-30_0932_interfaccia-evx-pubblicata.md`. Questo checkpoint non ripete un controllo live VPS.

## Connettore Android V2.1

- Pacchetto reinviato: `EVX-connettore-android-20261129-v2-1.zip`, 21.111 byte.
- La fonte registra SHA-256 con prefisso `ef77c375…` e 12 file identici ai sorgenti collaudati; il digest completo non è ricostruito qui perché non è integralmente visibile nella fonte corrente.
- L'utente ha confermato prima **«zip ho scaricato»** e poi **«funziona ✅»**, accompagnando il test con screenshot.
- Stato prudente: **download e funzionamento manuale di base confermati dall'utente**.
- Non ancora provati separatamente: installazione ripetibile da zero, avvio automatico dopo riavvio, pairing/impronta, confronto della chiave pubblica del telefono, Procedura C e chiusura manuale end-to-end.

## GitHub, RC84 e test

- Ramo `diario` verificato prima di questo checkpoint a `ae9a99c7acefd2a64bd122957cd5dea282de9050`.
- Ramo app pubblicato senza merge: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`.
- RC84 PR #80: **open, draft, non merged**; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Test UI/script già documentati: 111/111 e mutazioni 39/39, più prova sui servizi reali su copia del sito.
- RC84 conserva il caveat della descrizione corrente sui test non eseguiti indipendentemente; lo storico registra la run `42681449471` con backend 7.003 passed / 9 deselected / 3 xfailed, frontend 124/124 e build, browser 71/71 sintetici. Non equivale a review, merge o deploy.
- Nessuna Action avviata da questo checkpoint.

## Backup e chiavi, senza segreti

- Ramo `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: backup esterno **preparato e testato offline, non installato**.
- Verifica locale PC della copia cifrata age: output PowerShell **`ESITO: VERIFICA OK`**; chiave pubblica derivata coincidente con quella attesa.
- Questa prova resta esclusivamente locale: non certifica backup su VPS, copia off-host/Termux o restore end-to-end.
- Nessuna chiave privata, passphrase, token o dettaglio di accesso è incluso.

## Eseguito, preparato, non approvato

### Eseguito/provato
- Budget Pacing installato e verificato.
- Interfaccia Evolution X pubblicata e verificata online; rollback pronto.
- Pacchetto Android V2.1 scaricato e funzionamento manuale di base confermato dall'utente.
- Ramo app pubblicato su GitHub senza merge.

### Preparato o incompleto
- Avvio automatico/riavvio, pairing e verifica impronta/chiave pubblica del telefono.
- Procedura C per chiusure manuali end-to-end.
- Copia esterna da Termux e bundle/deploy key del repository privato.
- Backup esterno del ramo `work/extbackup-bot-stopped-20261109`.
- RC84 #80, ancora DRAFT e non integrata.

### Non approvato
- Procedura B / run PAPER 48h con consumo AI.
- Qualsiasi spesa AI, LIVE trading, merge, deploy, restart, reset o nuovo ordine.

## Blocker e prossime attività

1. Verificare con output riproducibile avvio automatico del connettore V2.1 dopo riavvio, pairing e impronta.
2. Solo dopo, eseguire e collaudare la Procedura C senza trasformare il test manuale di base in certificazione E2E.
3. Installare e collaudare il backup esterno/off-host con prova di restore.
4. Fare review RC84 sullo SHA esatto, senza confondere test storici, review e deploy.
5. Avviare Procedura B/48h soltanto dopo approvazione esplicita della spesa AI.
6. Preservare sempre storici, contabilità ed EventJournal.

## Istruzioni di ripresa per un'altra AI

1. Leggere `STATO.md`, questo checkpoint, quello delle 09:32 e quello delle 06:08.
2. Trattare Procedura A come completata secondo le prove documentate.
3. Trattare il connettore V2.1 come scaricato e funzionante in un test manuale riferito dall'utente, non ancora certificato per autostart, riavvio, pairing o Procedura C.
4. Non inferire stato live VPS, telefono o posizioni oltre le prove esplicite.
5. Verificare nuovamente branch/SHA, PR #80 ed extbackup prima di proseguire.
6. Non esporre segreti e non eseguire operazioni operative senza mandato esplicito.
