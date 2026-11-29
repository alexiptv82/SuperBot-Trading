# Checkpoint verificabile SuperBot-Trading — 29/11/2026 20:47 Europe/Rome

## Esito e perimetro

Novità materiale rispetto al checkpoint doppio delle 18:47: il ramo `diario` ha registrato l'autorizzazione della procedura A, la pubblicazione senza merge del ramo dell'app e una nuova procedura C preparata. Questo checkpoint è solo documentazione: non ha eseguito codice operativo, merge, deploy, GitHub Actions, comandi VPS, riavvii, reset, ordini o API a pagamento.

Fonti effettivamente consultate:
- ramo GitHub `diario`, `STATO.md`, checkpoint `diario/2026-11-29_2030_procedura-a-autorizzata-procedura-c-ramo-app.md` e commit `a05c432deaa1f8343af385c3d0988e2d462a022a`;
- PR RC84 #80 e ramo `work/extbackup-bot-stopped-20261109`;
- copia Library `ULTIMO-STATO-SUPERBOT.md`, versione 174;
- conversazioni recenti accessibili. Non sono disponibili trascrizioni integrali di chat eliminate e non è stato svolto un nuovo controllo live indipendente della VPS.

## Obiettivo e vincoli permanenti

- Conservare un sistema di trading algoritmico con memoria, apprendimento e strategie versionate, mantenendo storici ed EventJournal.
- Trading esclusivamente PAPER finché il proprietario non approva esplicitamente altro; nessuna autorizzazione LIVE implicita.
- Evolution X è il motore futuro principale; Falco, Toro e Brain precedente restano archivio storico e fonte di dati.
- NO_TRADE/slot vuoto è una scelta valida. Leve elevate non sostituiscono il dimensionamento sul rischio.
- Nessuna spesa AI, merge, deploy, reset o nuova run PAPER è implicita nelle autorizzazioni documentate.

## Tre portafogli PAPER: desiderato e implementato

| Portafoglio | Desiderato / storico | Stato implementato o verificato |
|---|---|---|
| Falco | Rules-only, scalp intraday; storico 1.000 USDT, 10 slot, margine 100→250, leva minima 10×, soglia 60/100. | Motore precedente fermato e conservato come storico; nessuna nuova apertura. Non è il motore EVX attivo. |
| Toro | Rules-only, scalp intraday; storico 1.000 USDT, 3 slot, margine 350, leva minima 10×, soglia 70/100. | Motore precedente fermato e conservato come storico; nessuna nuova apertura. |
| Brain / Evolution X | Capitale 2.000 USDT, 10 slot, 27 strumenti inclusi oro/argento; margine indicativo 350–400, leva 20–50×; DeepSeek cervello principale e Claude consulente; strategie versionate senza reset; ingresso unico più secondo facoltativo; parziali, salvadanaio, Signal Lab/Fusion e modelli di supporto. | Ultima lettura live **riferita dalla fonte** alle 18:55 e 19:24 UTC: stage `a968ff4d4d4bafaf` (`a968`), commit installato `d1778c0`, pausa, PAPER, 2.000, 0 posizioni, spesa AI 0; servizi principali, uscite e timer dichiarati attivi; vecchi motori fermi. Questo checkpoint non ha ripetuto la lettura VPS. |

## Configurazione e rischio: desiderato contro provato

- Desiderato storico: protezione equity 450 USDT; rischio indicativo 1–1,5% per stop 0,5–0,7%; cooldown 15–30 minuti; costi e stop valutati insieme; nessuna apertura forzata per riempire slot.
- Provato/documentato prima di questo checkpoint: pausa attiva, PAPER, 0 posizioni, spesa zero; uscite sane; chiusure manuali bloccate finché la chiave del connettore non viene installata; 21 servizi dei vecchi motori fermati e bloccati; laboratorio con limiti di risorse.
- Budget Pacing: commit candidato `5aba2ed6`, stage candidato `19e4c4470e00b070`. Ora **autorizzato come parte della procedura A**, ma alle ultime letture live riferite **non ancora installato né eseguito**.
- Collaudo PAPER 48 ore: preparato per due giorni UTC, tetto totale 3,00 USD tramite Credit Guardian, ma la spesa AI e la procedura B restano **non autorizzate**. Nessuna run è stata avviata.
- Le chiavi AI non vengono lette o riportate: la fonte riferisce che EVX ha solo le credenziali Telegram e che la procedura B è stata preparata per riprendere DeepSeek/Claude dal Brain precedente, cifrandole senza mostrarle. Non è prova che tale migrazione sia stata eseguita.

## Decisioni utente nuove e stato delle modifiche

### Autorizzato
- Procedura A completa: installazione Budget Pacing e pubblicazione della nuova interfaccia con Evolution X principale.
- Push del ramo app su GitHub senza merge.
- Queste autorizzazioni non comprendono spesa AI, LIVE, ordini, merge, reset o collaudo 48 ore.

### Eseguito e verificabile su GitHub
- Ramo app `claude/evx-connettore-app-20261129` pubblicato in avanzamento lineare `9bccad68..b73bb1d8f388c9744f3904afa7b4c93c295cc24a`, senza merge.
- Il commit terminale `b73bb1d8f388c9744f3904afa7b4c93c295cc24a` è presente nel repository e modifica la barra dell'app (`Performance` → `Risultati`).
- Diario aggiornato dal commit `a05c432deaa1f8343af385c3d0988e2d462a022a`.

### Preparato o consegnato, ma non installato/collaudato end-to-end
- Connettore Android V2.1: ZIP dichiarato verificato e consegnato; installazione sul telefono, riavvio, impronta e prova end-to-end restano aperti.
- Procedura C: installazione della chiave di chiusura PAPER e accesso Termux limitato al solo export storico; preparata e testata in laboratorio, non eseguita sul sistema reale.
- Bundle del repository privato Evolution X `d1778c0..5aba2ed`, albero `1dd249c0`: pronto ma non pubblicato; attende l'aggiunta della deploy key con permesso di scrittura. Non riportare materiale della chiave.
- Procedura A: autorizzata ma, secondo le ultime letture documentate, non eseguita.
- Procedura B: preparata ma non autorizzata perché comporta spesa AI.

## Servizi, backup e chiavi — senza segreti

- Ultima lettura live **riferita** dalla nuova fonte: servizi EVX principali e timer backup/dead-man attivi, pausa e PAPER, nessuna posizione e spesa zero. Nessuna verifica live autonoma in questa esecuzione.
- Backup storico dei vecchi motori: documentato come verificato e preservato; storici ed EventJournal non vanno cancellati.
- Ramo backup esterno `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: soluzione preparata, **non installata**, e non certifica un backup off-host.
- Copia cifrata age sul PC: la verifica PowerShell disponibile ha restituito **`ESITO: VERIFICA OK`** e la chiave pubblica derivata coincideva con quella attesa. Prova soltanto che quella copia locale cifrata era decifrabile con la chiave locale; **non certifica** backup sulla VPS, export off-host completo, restore o conservazione remota.
- Il nuovo piano operativo della fonte usa Termux sul telefono per lo scarico cifrato (~3,6 GB), con decifratura di prova durante il flusso. È un piano/preparazione: il checkpoint non prova che la copia esterna sia stata completata.
- Non sono stati letti o salvati valori di chiavi private, passphrase, token o credenziali.

## Branch, PR e SHA verificati

- `diario` prima di questo checkpoint: `a05c432deaa1f8343af385c3d0988e2d462a022a`.
- App pubblicata senza merge: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`.
- EVX installato secondo la fonte: stage `a968ff4d4d4bafaf`, commit `d1778c0`.
- Budget Pacing candidato: stage `19e4c4470e00b070`, commit `5aba2ed6`; non installato alle ultime letture.
- RC84 PR #80: **open, draft, non merged**, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La descrizione della PR continua a dichiarare test sintetici scritti ma non eseguiti indipendentemente: non considerare CI verde.
- Backup esterno preparato: `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, non installato.

## Test e fonte

| Prova | Esito riportato | Fonte e limite |
|---|---:|---|
| Transizione/pacchetto definitivo | 133/133 | checkpoint 20:30 e commit diario; non rieseguito qui |
| Mutazioni file definitivo | 90/90 | checkpoint 20:30; non rieseguite qui |
| Mutazioni procedura C | 13/13 | checkpoint 20:30; non rieseguite qui |
| Connettore Android V2.1 | 27 test, 10 mutazioni | checkpoint 20:30; consegna dichiarata, end-to-end telefono aperto |
| App | Jest 216/216, mobile 30/30, pubblicazione 7/7 | checkpoint precedente; ramo ora pubblicato, sito/telefono non collaudati qui |
| Budget Pacing | 106/106, mutazioni 64/64, EVX 583/583 | roadmap aggiornata nel commit diario; installazione non eseguita |
| RC84 #80 | test dichiarati scritti, non eseguiti indipendentemente | descrizione PR corrente |
| age su PC | `ESITO: VERIFICA OK`; chiave pubblica coincidente | output PowerShell disponibile; non prova VPS/off-host |

## Blocker e prossime attività

1. Eseguire la procedura A solo con il comando root già autorizzato; poi verificare stage/commit candidati, rollback, almeno 10 campioni, uscite, protezioni e sito pubblicato.
2. Installare e collaudare V2.1 sul telefono, riavviare, verificare Tailscale/batteria e trasmettere soltanto impronta e chiave pubblica.
3. Eseguire la procedura C solo dopo i dati del telefono; verificare rifiuto delle chiusure senza chiave e accesso Termux strettamente limitato.
4. Completare e verificare la copia esterna cifrata; non dichiararla riuscita finché esistono impronta, dimensione e prova di decifratura/restore indipendente.
5. Aggiungere la deploy key dedicata al repository privato senza esporla, poi pubblicare il bundle su ramo dedicato senza merge/force e verificarne gli SHA.
6. Richiedere autorizzazione separata prima della procedura B o di qualsiasi spesa AI; mantenere pausa e PAPER fino ad allora.
7. RC84 #80 resta da verificare offline sullo SHA esatto prima di review; nessun merge/deploy.
8. Il ramo `work/extbackup-bot-stopped-20261109` resta preparato e non installato.

## Istruzioni di ripresa per un'altra AI

1. Leggere per primi `STATO.md`, questo checkpoint e il checkpoint 20:30; verificare il tip reale del ramo `diario`.
2. Leggere la versione corrente di `ULTIMO-STATO-SUPERBOT.md`; non assumere che una chat persa sia ricostruibile.
3. Separare sempre: **verificato direttamente**, **riferito da una lettura live altrui**, **eseguito**, **preparato**, **autorizzato**, **non autorizzato**.
4. Prima di descrivere lo stato VPS come attuale, effettuare una nuova lettura reale; altrimenti riportare data/ora e fonte dell'ultima osservazione.
5. Non leggere o pubblicare segreti; non eseguire merge, deploy, Actions, VPS, reboot, reset, ordini, API a pagamento o nuova run senza mandato esplicito.
6. Preservare PAPER, pausa, storici, EventJournal e i tre portafogli.
