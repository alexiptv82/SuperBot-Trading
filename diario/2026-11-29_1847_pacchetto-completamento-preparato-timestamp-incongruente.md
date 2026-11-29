# 29/11/2026 18:47 Europe/Rome — pacchetto di completamento preparato; timestamp fonte incongruente

## Criterio e fonti
Checkpoint esclusivamente documentale e append-only. Sono stati verificati il ramo `diario`, `STATO.md`, il nuovo checkpoint `diario/2026-11-29_1930_completamento-bot-e-app-preparato.md`, gli ultimi commit, PR #80, il ramo del backup esterno, la copia persistente e le conversazioni recenti accessibili. Nessun controllo live autonomo della VPS è stato eseguito in questa sessione.

## Anomalia temporale da non ignorare
Il nuovo documento è etichettato **29/11/2026 19:30 Europe/Rome** e dichiara “stato verificato, sola lettura, 18:30 UTC”. Tuttavia:
- il commit GitHub che lo pubblica è `c43eccf7bb39ac7a178a6b0287d7e80c2750e835`;
- il timestamp del commit è 17:07:15 UTC, cioè 18:07:15 Europe/Rome;
- questo checkpoint di riscontro viene eseguito alle 18:47 Europe/Rome.

La cronologia dichiarata dal documento è quindi impossibile rispetto ai metadati disponibili. GitHub prova l'esistenza del documento e del suo contenuto, ma **non certifica che la lettura “18:30 UTC” sia avvenuta davvero a quell'ora**. Finché l'autore non corregge o corrobora l'orario, i nuovi dati operativi sono registrati come affermazioni documentate, non come verifica live indipendente.

## Novità documentata: completamento tecnico preparato, non eseguito
Il checkpoint sorgente riferisce:

- Stato EVX invariato: stage `a968` / commit `d1778c0`, 9/9 servizi, uscite sane, PAPER, pausa, capitale 2.000, 0 posizioni, spesa AI 0; nessun nuovo allarme dopo l'incidente RAM.
- Budget Pacing autorizzato dal proprietario ma **non eseguito**; l'esito pubblicato resta quello di `riprendi`.
- Difetti bloccanti trovati e corretti nel pacchetto:
  1. credenziali DeepSeek/Claude mai installate: nuova procedura interattiva cifrata;
  2. autorizzazione scaduta non ritirata: ora prevista revoca/conservazione a fine collaudo;
  3. scadenza corretta a D+2 00:00 UTC per evitare un terzo giorno;
  4. compatibilità della chiave di chiusura con lo stage Pacing.
- Collaudo 48 ore preparato: due giorni UTC esatti, tetto complessivo 3,00 USD tramite Credit Guardian, timer persistenti, pausa e autorizzazione ripristinate alla fine, nessuna chiusura forzata, arresto d'emergenza.
- Prove del pacchetto dichiarate: 127/127 test di transizione, 80/80 mutazioni, eseguite dentro il laboratorio limitato.
- Queste novità sono **preparate**, non installate né avviate da questa automazione.

## App SuperBot: pacchetto pronto, non pubblicato
Il documento riferisce:
- ramo locale `claude/evx-connettore-app-20261129`, 4 commit non pubblicati;
- Evolution X come sezione principale; bot dismessi solo come storico; nessuna chiusura verso i bot dismessi;
- prove Jest 216/216, mobile 360/412 px 30/30 e interfaccia 7/7;
- pacchetto `web-evx-principale-b73bb1d8`;
- sul telefono restano da completare connettore V2.1, avvio automatico, prova dopo riavvio e impronta della chiave di chiusura.

Poiché il ramo è dichiarato locale e non pubblicato, queste modifiche e prove non sono ispezionabili nel repository corrente. L'app non va dichiarata pronta sul telefono.

## Motore e portafogli
- Decisione vigente: Evolution X Fusion è l'unico motore operativo, esclusivamente PAPER.
- Falco, Toro e Brain restano identità, strategie e portafogli storici preservati con memoria, database, log, contabilità ed `EventJournal`; non sono tre motori simultaneamente attivi.
- Attivi secondo il documento: Signal Lab 27/27, Forecast con 8 modelli, Fusion consultiva, Market Event Memory con 416 eventi, Risk Manager, Credit Guardian, contabilità/salvadanaio, uscite protette, Telegram, backup notturni e protezioni VPS.
- Shadow: Smart AI Router, Opportunity Discovery, Adaptive Selectivity.
- In attesa di collaudo: DeepSeek, Claude, Ghost Trading, Profit Guardian e Budget Pacing.
- Nessun LIVE o ordine reale è autorizzato.

## Backup, chiavi, branch e PR
- Backup storico già verificato: 31.840 voci, 0 errori; archivio documentato a 3.608 MiB.
- Nuova procedura `esporta-storico` descritta: flusso cifrato verso il PC, senza seconda copia sulla VPS o GitHub; prova finale con la chiave del proprietario ancora da eseguire.
- Copia cifrata locale della chiave age verificata sul PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica coincidente. È prova locale e **non certifica** il backup sulla VPS o off-host.
- Backup esterno: `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato ma non installato.
- RC84 PR #80: aperta, draft, non fusa; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.

## Eseguito, preparato, non approvato
- Eseguito/provato dalla fonte precedente corroborata: ripresa EVX, protezioni e stabilità di 35 campioni.
- Preparato/riferito dal nuovo documento: correzioni per il collaudo, procedura 48 ore, app web e procedura di esportazione.
- Autorizzato ma non eseguito: Budget Pacing.
- Non approvato: pubblicazione interfaccia, attivazione budget AI, avvio collaudo 48 ore, credenziali AI, copia esterna finale, allineamento del repository EVX, LIVE, ordini reali e merge PR #80.

## Blocker e istruzioni di ripresa
1. Chiedere all'autore di correggere/corroborare il timestamp 19:30/18:30 UTC prima di trattare la lettura come prova temporale.
2. Non ripetere `protezioni` o `riprendi`; mantenere EVX PAPER in pausa e budget zero.
3. Trattare Pacing, collaudo, app e `esporta-storico` come preparati finché non esistono esiti pubblicati verificabili.
4. Pubblicare/versionare il ramo app prima di dichiarare il telefono pronto; poi collaudare connettore V2.1, avvio automatico, riavvio e chiave di chiusura.
5. Richiedere autorizzazioni separate per pubblicazione interfaccia, budget AI/collaudo e copia esterna.
6. Preservare storici, `EventJournal`, rollback e backup; nessuna spesa, LIVE, ordine, deploy o merge implicito.
