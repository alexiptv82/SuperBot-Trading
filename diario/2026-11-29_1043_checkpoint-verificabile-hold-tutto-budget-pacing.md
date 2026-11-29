# Checkpoint verificabile: HOLD su `tutto`, verifica Bitget prima dell'esecuzione e Budget Pacing prima del budget AI (29/11/2026 10:43 Europe/Rome)

## Novità verificata

Una conversazione recente effettivamente accessibile contiene una decisione successiva al checkpoint etichettato 10:10:

- **non eseguire ancora `tutto`**;
- prima controllare il conto Bitget in sola lettura e ottenere l'output del comando `verifica`;
- dopo aver esaminato entrambi, serve una nuova autorizzazione esplicita prima della transizione coordinata;
- sviluppare il **Budget Pacing** prima di attivare qualunque budget AI, così il limite giornaliero viene distribuito dinamicamente e non consumato nelle prime ore.

Questa decisione restringe l'approvazione precedente: la direzione strategica verso Evolution X Fusion resta approvata, ma l'esecuzione operativa è in **HOLD** dopo la sola verifica.

## Stato consolidato

### Obiettivi e portafogli PAPER

- Evolution X Fusion resta il futuro unico motore operativo, esclusivamente **PAPER**.
- Falco, Toro e Brain restano tre portafogli storici separati; insieme ad Arena, strategie, configurazioni, wallet simulati, contabilità, memoria, database, log ed `EventJournal` devono essere conservati integralmente.
- Falco/Toro erano riportati già fermi; Brain originale resta in pausa e i motori legacy non risultano ancora dismessi. Non dedurre posizioni o P&L correnti senza una verifica live specifica.
- Nessun LIVE, ordine, chiusura forzata, reset, cancellazione dati o uso di API a pagamento è autorizzato.

### Desiderato rispetto a implementato

- **Desiderato:** eseguire soltanto `verifica`, controllare Bitget in sola lettura, esaminare i risultati e chiedere un nuovo via libera; solo successivamente potranno essere considerati `tutto` e `copia-esterna`.
- **Preparato, non eseguito:** pacchetto di transizione reversibile, backup storico/EVX con doppia verifica, rollback, dismissione dei servizi legacy, correzioni EVX, chiave di chiusura e copia esterna cifrata.
- **Budget AI:** la proposta 1 USD/giorno DeepSeek + 0,50 USD/giorno Claude resta non attivata. Prima va implementato e testato il Budget Pacing con priorità a posizioni aperte/radar e distribuzione sui cicli.
- **Stato documentale più recente:** nessuna modifica alla VPS; EVX in pausa, PAPER, budget zero, spesa zero e 0 posizioni. Non è una nuova ispezione live di questo checkpoint.

### Backup, chiavi e servizi

- Backup storico: evidenza precedente 4/4 run, 5.843 eventi, 33 file, 0 errori, archivi cifrati e manifest con verifica locale di decifratura/ripristino; non prova copia off-host o restore indipendente.
- Verifica PC della copia cifrata della chiave `age`: PowerShell **`ESITO: VERIFICA OK`** e chiave pubblica coincidente. È prova locale del PC e **non certifica** il backup sulla VPS o una copia esterna.
- `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: ancora preparato, non installato.
- Le vecchie chiavi Bitget non vanno lette, pubblicate o riutilizzate automaticamente. Il controllo di posizioni, ordini, TP/SL e trigger reali spetta al proprietario nell'app, in sola lettura.

### Branch, PR, SHA e test con fonte

- Prima di questo checkpoint, tip `diario`: `df0427ad1f7bc85266dcf11aa7bea44e408f5aee`.
- RC84 PR **#80** verificata open, draft, non mergiata; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Pacchetto di transizione: fonte checkpoint precedente, `test_transizione.py` 49/49 e mutation test 20/20; questi test non provano l'esecuzione sulla VPS.
- RC84, fonte storica run `42681449471`: backend 7.003 passed/9 deselected/3 xfailed; frontend 124/124 e build; browser 71/71 sintetici.

## Eseguito, preparato, non approvato

- **Eseguito/verificato:** decisione di HOLD; controllo documentale di GitHub, PR e ramo extbackup; questo checkpoint.
- **Preparato ma non eseguito:** `verifica`, `tutto`, `copia-esterna`, backup fresco EVX, dismissione reversibile e correzioni EVX.
- **Non approvato/non eseguito:** `tutto`, stop/modifiche VPS, merge/deploy PR #80, installazione extbackup, budget AI, API a pagamento, LIVE, ordini o operazioni sul conto reale.

## Blocker e prossime attività

1. Eseguire, soltanto quando autorizzato nel flusso operativo appropriato, il comando read-only `verifica` e conservarne l'output.
2. Controllare nell'app Bitget, senza operazioni, posizioni e ordini reali.
3. Valutare entrambi i risultati; se emergono anomalie, fermarsi.
4. Ottenere un nuovo consenso esplicito prima di `tutto`.
5. Implementare e testare Budget Pacing prima di qualsiasi attivazione del budget AI.
6. Conservare integralmente storici, wallet PAPER, database, memoria ed `EventJournal`.

## Istruzioni di ripresa

- Leggere questo checkpoint prima di quello etichettato 10:10: è la decisione più recente e restrittiva.
- Considerare la transizione strategicamente approvata ma operativamente in HOLD.
- Non confondere procedura preparata, test offline, verifica read-only ed esecuzione reale.
- Non leggere o pubblicare segreti; non dichiarare stato live, backup esterno o conto Bitget verificati senza prova diretta.
