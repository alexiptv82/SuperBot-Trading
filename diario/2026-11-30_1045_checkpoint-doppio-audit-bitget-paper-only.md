# Checkpoint verificabile SuperBot-Trading — 30/11/2026 10:45 Europe/Rome

## Esito e perimetro

Novità verificata: un audit in sola lettura ha chiarito la separazione tra Evolution X e le vecchie integrazioni Bitget.

- **Evolution X è PAPER per costruzione**: non contiene oggi un esecutore exchange operativo né credenziali Bitget.
- Il vecchio desk Falco/Toro possiede un connettore più maturo, esterno a Evolution X, con una prova storica minima documentata a metà ottobre 2026 su entrambi i sub-account. I bot non sono mai stati messi in LIVE.
- La versione iniziale del connettore importata in Evolution X è incompleta e **non deve essere riutilizzata**.
- L'audit non ha eseguito ordini, chiamate autenticate, modifiche ai servizi o letture di valori segreti.

Questo checkpoint è esclusivamente documentale. Non autorizza Demo o LIVE e non esegue merge, deploy, Action, VPS, reboot, reset, ordini o API a pagamento.

## Obiettivi e decisioni utente

- Trading esclusivamente **PAPER** finché non esiste un'autorizzazione esplicita diversa.
- Storici, contabilità ed `EventJournal` devono essere preservati senza reset.
- Evolution X resta il futuro motore principale, con strategie versionate e memoria storica.
- `NO_TRADE` e slot vuoto sono scelte valide; l'advisory LONG non deve forzare ingressi.
- DeepSeek resta l'analista principale desiderato; Claude consulente. La spesa AI e la procedura B/48h richiedono approvazione separata.
- Nessuna vecchia credenziale Falco/Toro deve essere riutilizzata automaticamente in Evolution X.

## Tre portafogli PAPER: desiderato vs implementato/provato

| Portafoglio | Configurazione/rischio desiderati o storici | Stato implementato/provato |
| --- | --- | --- |
| **Falco** | Classico rules-only; 1.000 USDT storici, 10 slot, margine 100→250, soglia 60; protezioni e storico preservati. | Motore legacy fermo. Il desk storico disponeva di un connettore exchange maturo e fu provato manualmente con importo minimo; ciò non autorizza uso attuale. Nessuna nuova apertura documentata. |
| **Toro** | Classico rules-only; 1.000 USDT storici, 3 slot, margine 350, soglia 70; rischio dimensionato e stop protetti. | Motore legacy fermo. Stessa distinzione del connettore storico: prova minima manuale, bot mai avviato in LIVE. Storico ed EventJournal da conservare. |
| **Brain / Evolution X** | PAPER 2.000 USDT, 10 slot, 27 strumenti, size/margine indicativi 350–400, leva 20–50× solo entro il rischio allo stop; memoria e strategie versionate. | Stage `19e4c4470e00b070` / commit `5aba2ed61cc9`; Pacing e interfaccia installati. EVX resta PAPER, in pausa e con budget AI zero. Ultima prova esplicita: 0 posizioni alle 05:02 UTC. Nessun esecutore exchange o credenziale Bitget in EVX. |

## Stato servizi, app e procedure

- Procedura A documentata completa: Budget Pacing installato e interfaccia Evolution X pubblicata/verificata online; rollback UI pronto.
- Connettore Android V2.1: pacchetto scaricato e funzionamento manuale di base confermato dall'utente con «funziona ✅».
- Non sono ancora certificati separatamente: avvio automatico dopo riavvio, pairing/impronta, confronto della chiave pubblica del telefono e Procedura C end-to-end.
- EVX resta documentato in pausa, PAPER e con budget AI zero. Questo checkpoint non esegue una nuova lettura live.

## Audit Bitget: provato, mancante, non autorizzato

### Provato/documentato

- Il vecchio desk possiede un connettore maturo esterno a EVX, con gestione di ordini, protezioni, riduzioni e riconciliazione.
- A metà ottobre 2026 furono eseguite prove manuali reali con importo minimo su entrambi i sub-account; i flussi fondamentali risultarono provati e i costi furono minimi.
- I bot Falco/Toro non sono mai stati messi in esecuzione LIVE.
- L'audit corrente ha letto solo codice e metadati; nessun ordine o chiamata autenticata.

### Mancante in Evolution X

- Esecutore exchange sicuro e unificato PAPER/DEMO/LIVE.
- Protezioni SL/TP native sull'exchange, sincronizzate dopo aggiunte e riduzioni.
- Riconciliazione con exchange come fonte di verità e blocco fail-closed.
- Registrazione di commissioni, funding e slippage reali.
- Arresto di emergenza LIVE provato.
- Separazione completa di run, portafoglio, database e contabilità per PAPER, DEMO e LIVE.

### Demo e LIVE

- Il Demo Trading Bitget è tecnicamente possibile con credenziale Demo dedicata e configurazione specifica; oggi non risulta configurata alcuna credenziale Demo.
- Percorso soltanto proposto, non autorizzato:
  1. **L0** — progettazione/test offline dell'interfaccia di esecuzione senza accesso autenticato;
  2. **L1** — Demo isolata con run/journal propri;
  3. **L2** — eventuale prova LIVE minima solo con autorizzazione scritta, sub-account dedicato e arresto d'emergenza provato;
  4. **L3** — crescita solo dopo valutazione PAPER fuori campione e nuova decisione utente.
- Nessuno di questi passi è approvato da questo checkpoint.

## GitHub, RC84 e test

- Ramo `diario` verificato prima di questo checkpoint a `0194a0ee66477efba385191b5bbddc5aad97d62a`.
- Audit Bitget fonte: `diario/2026-11-30_1026_audit-predisposizione-bitget-live.md`.
- Ramo app pubblicato senza merge: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`.
- RC84 PR #80: **open, draft, non merged**; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Test UI/script documentati: 111/111 e mutazioni 39/39, più prova sui servizi reali su copia del sito.
- RC84 conserva il caveat della descrizione corrente sui test non eseguiti indipendentemente; lo storico registra la run `42681449471` con backend 7.003 passed / 9 deselected / 3 xfailed, frontend 124/124 e build, browser 71/71 sintetici.
- Nessuna Action avviata da questo checkpoint.

## Backup e chiavi, senza segreti

- Ramo `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: backup esterno **preparato e testato offline, non installato**.
- Verifica locale PC della copia cifrata age: output PowerShell **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente con quella attesa.
- Questa verifica non certifica backup VPS, copia off-host/Termux o restore end-to-end.
- L'audit Bitget non ha letto valori di credenziali. EVX non risulta avere credenziali exchange; l'eventuale stato delle vecchie credenziali dei bot legacy non è certificato da questo checkpoint.
- Nessuna chiave privata, passphrase, token, nome sensibile o dettaglio di accesso è incluso.

## Eseguito, preparato, non approvato

### Eseguito/provato
- Budget Pacing e interfaccia Evolution X installati/verificati.
- Android V2.1 scaricato e funzionante nel test manuale di base riferito dall'utente.
- Audit in sola lettura della predisposizione Bitget e della separazione PAPER/LIVE.

### Preparato o incompleto
- Autostart/riavvio/pairing e Procedura C del connettore Android.
- Copia esterna Termux e backup off-host con restore.
- Backup esterno del ramo `work/extbackup-bot-stopped-20261109`.
- RC84 #80, ancora DRAFT.
- Progettazione offline L0 dell'esecutore unificato; non autorizza implementazione in questo checkpoint.

### Non approvato
- Credenziale Demo, collaudo Demo, qualsiasi LIVE o riuso delle vecchie chiavi.
- Procedura B / run PAPER 48h con consumo AI.
- Spesa AI, merge, deploy, restart, reset o nuovi ordini.

## Blocker e prossime attività

1. Completare autostart, riavvio, pairing e Procedura C Android con prove riproducibili.
2. Installare e collaudare backup esterno/off-host con restore.
3. Se l'utente lo autorizzerà separatamente, progettare L0 offline partendo dal connettore maturo e non dalla versione iniziale importata in EVX.
4. Non creare né usare credenziali Demo/LIVE finché i gate L0 e le autorizzazioni non sono espliciti.
5. Fare review RC84 sullo SHA esatto.
6. Conservare storici, contabilità ed EventJournal.

## Istruzioni di ripresa per un'altra AI

1. Leggere `STATO.md`, questo checkpoint, l'audit Bitget delle 10:26 e i checkpoint delle 09:45/09:32/06:08.
2. Trattare Evolution X come esclusivamente PAPER e privo di esecutore exchange/credenziali.
3. Non interpretare la prova storica minima del vecchio desk come autorizzazione LIVE o prova che i bot abbiano operato LIVE.
4. Non riusare la versione iniziale del connettore presente in EVX.
5. Non leggere o esporre segreti; verificare solo presenza/stato in forma non sensibile se espressamente autorizzato.
6. Verificare di nuovo branch/SHA, PR #80 ed extbackup prima di proseguire.
