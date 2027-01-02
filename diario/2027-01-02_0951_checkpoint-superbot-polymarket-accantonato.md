# Checkpoint SuperBot-Trading · 02/01/2027 09:51 Europe/Rome

## Decisione del 02/01 · Polymarket accantonato

Alle 08:51 CET l’utente ha deciso esplicitamente di lasciare da parte Polymarket, come riportato nella conversazione «Verifica redditività SuperBot» e nel registro EVX Infinity Fusion v185. La proposta di ricerca parallela del checkpoint precedente è sospesa. Account, adattatori, acquisizione di dati e migrazione Polymarket sono fuori dal piano attuale. Le due schede restano spunti quantitativi per il LAB offline SuperBot su Bitget. Priorità: più opportunità utili al netto dei costi, Canale 40 come riferimento e Guardian invariato. Usare dati già disponibili e budget aggiuntivo zero. Nuova campagna, deploy e modifiche operative richiedono un’autorizzazione distinta. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/addb1899ae846f41e25258578cef40f6d89cc699/diario/2027-01-02_0849_checkpoint-superbot-paper-intermedio-costi.md)

## EVX PAPER HP · snapshot intermedio del 02/01 alle 08:10 CET

Il rapporto nella conversazione «Verifica redditività SuperBot», registrato in EVX Infinity Fusion v183–184, riporta 235 barre consecutive, zero barre in recupero e zero revisioni registrate. Le misure sono attribuite al rapporto. Mancano lettura diretta dei registri HP e verbale finale. All'ora dello snapshot erano trascorse circa 19 h 30 min dall'inizio operativo.

| Strategia | Segnali di ingresso | Respinti | Operazioni aperte o concluse |
| --- | ---: | ---: | ---: |
| Canale 40 | 0 | 0 | 0 |
| Trend 1 | 1 | 0 | 1 |
| Momentum 2 H4 | 0 | 0 | 0 |
| Canale 24 M5 | 28 | 24 | 4 |
| Totale | 29 | 24 | 5 |

Il Guardian ha respinto 24/28 segnali del Canale 24 M5 per `stop_too_tight`, con soglia minima SL dichiarata dello 0,60% nello scenario base. Canale 40 e Trend 1 decidono giornalmente e Momentum 2 ogni quattro ore. Il **solo Canale 24 M5** riporta **+16,65 USDT lordi, 12,47 USDT di costi, +4,18 USDT netti e −13,71 USDT nello scenario stress**. Costi pari al 74,9% del lordo. Il rapporto non distingue P&L realizzato e non realizzato. Le cinque operazioni includono le posizioni eventualmente aperte. La stabilità osservata e il campione economico sono intermedi. Restano da attestare STOP, contatori GET e byte, copertura, costi e posizioni residue.

## Decisioni utente e ricerca LAB

L'utente chiede di valutare due strategie e aumentare le opportunità utili tenendo sotto controllo commissioni e risultato netto. Ha indicato come riferimento il **replay esplorativo Canale 40** su 27 mesi e 5.000 USDT virtuali: **+504,90 USDT netti, drawdown 6,16%, 31 ingressi, 29 operazioni chiuse e 2 posizioni residue valorizzate**. Fonte: storico riportato nel registro EVX v184 e richiamato dall'utente nella chat. Il periodo già osservato va tenuto distinto da un test indipendente.

Nel LAB offline i candidati da studiare sono HAR-RV con Student-t per volatilità e calibrazione del rischio, e un filtro selettivo BTC M5 con astensione quando il margine atteso non copre costi e incertezza. Il registro EVX v184 documenta le due schede di ricerca. Il confronto riguarda il LAB Bitget. Le metriche promozionali citate nelle schede sono prive di validazione indipendente.

**Prossimo passo LAB.** Su Codex ALE_HOME_SERVER, in un ambiente LAB isolato dal processo PAPER, dopo il verbale finale, confrontare offline la baseline Canale 40 e le due idee, singolarmente e insieme, su dati consentiti, periodi indipendenti e condizioni uguali. Misurare frequenza, netto dopo costi, drawdown e stress. Analizzare i rifiuti del Guardian con replay causale dedicato. Il pilota supervisionato conserva il perimetro congelato. Nessuna integrazione delle nuove strategie, modifica del Guardian o nuova spesa documentata.

## EVX PAPER HP · avvio documentato della campagna supervisionata

**Fonte.** Verbale Codex sul server domestico riportato nella conversazione «Verifica redditività SuperBot» e registrato in EVX Infinity Fusion v181. Codex dichiara di aver verificato il riscontro scritto Bitget nel ticket ufficiale. Questo checkpoint ha consultato il registro e gli estratti accessibili. Lo stato seguente si riferisce al verbale di avvio. Ticket, dashboard, registri grezzi, repository LAB e host restano da verificare direttamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/d520ebcbe49ef07d390eddc1576944e81b45469d/diario/2027-01-01_1144_checkpoint-superbot-riscontro-bitget.md)

- **Eseguito secondo il verbale.** Candidata `f7e7329417ee0bc779cfbec92feb20a7052f37e1`, tag `lab-evx-hp-01-f7e7329`. Processo avviato il 01/01 alle **12:28:19 CET**, PAPER operativo dalle **12:40:24 CET**. Quotazioni correnti BTCUSDT e ETHUSDT da API pubbliche Bitget. Capitale esclusivamente virtuale, ordini reali disabilitati. Prima candela confermata due volte, Guardian attivo, recupero automatico configurato, dashboard privata attiva. **19/19 richieste riuscite all’avvio**. Le misure successive disponibili sono quelle dello snapshot intermedio. Esito finale e contatori conclusivi da documentare.
- **Perimetro congelato.** Canale 40, Trend 1, Momentum 2 H4 e Canale 24 M5, ciascuno con 5.000 USDT virtuali indipendenti. P&L iniziale 0,00 per strategia e nessuna posizione alla prima candela. Arresto automatico al primo limite fra **02/01/2027 ore 12:40:19 CET**, **1.564 GET pubbliche** e **64 MiB**. Le 24 h 12 min includono il preflight. Budget incrementale €0. Nessuna estensione o riavvio automatico dopo STOP definitivo. H24 non supervisionato, LIVE e nuove campagne richiedono decisioni distinte. T1 resta chiusa con esito C e l’Arena conserva le proprie soglie e il proprio registro.
- **Collaudo precedente.** EVX v178 riporta D1–D3 risolti sulla candidata, Windows 40/40 e Linux 40/40, 14.400 cicli avversariali con 1.026 interruzioni simulate e zero blocchi permanenti finali, ripristino Git PASS e backup 95/95. I controesempi Claude sono stati rieseguiti da Codex. Il riesame diretto di Claude riguardava la candidata precedente. Replay su 115 intervalli M5: Canale 24 con Guardian −20,88 USDT e 3 chiusure, riferimento Claude −53,88 e 5 chiusure. I rapporti attribuiscono lo scarto a profili distinti. 920/920 confronti contabili del riferimento dichiarati coincidenti. Redditività ancora da dimostrare. [Finalizzazione LAB](https://github.com/alexiptv82/SuperBot-Trading/blob/d520ebcbe49ef07d390eddc1576944e81b45469d/diario/2027-01-01_0549_checkpoint-superbot-candidata-paper-subentro.md)

## Dashboard Fold7 · mandato consegnato, esecuzione da attestare

Il registro EVX Infinity Fusion v182 documenta che il prompt completo è stato consegnato all’utente nella conversazione «Verifica redditività SuperBot». Gli estratti accessibili confermano la consegna. L’inoltro alla sessione Codex sul server domestico, lo sviluppo, il collaudo, il rilascio e l’installazione restano da attestare. La dashboard privata sul server è quella riportata nel verbale di avvio. Mancano letture dirette della dashboard. Lo snapshot intermedio proviene dal rapporto PAPER.

Il mandato prevede l’integrazione nell’app esistente, con interfaccia scura adattiva per Fold7 aperto e chiuso. Usare la fonte privata in sola lettura già disponibile. Mostrare stato e freschezza dei dati, equity, P&L realizzato e non realizzato, costi, drawdown e storico per i quattro conti virtuali indipendenti. Mostrare dettagli delle operazioni e motivazioni del Guardian quando presenti. Segnalare disconnessione e dati obsoleti. Conservare accessi, versione precedente e possibilità di ripristino.

L’app deve essere priva di comandi operativi e non deve generare richieste Bitget. Durante il pilota sono esclusi interventi su motore, servizio, database, journal, strategie, limiti e riavvii. Se manca una fonte privata stabile già esposta, collaudare il client con dati di prova e rinviare la parte server a dopo la campagna. L’installazione richiede autorizzazione distinta. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/e1f5fad6144aaf7065f3f2957cdd4cb8ef44305f/diario/2027-01-01_1549_checkpoint-superbot-avvio-paper-ripresa.md)

## Archivio Master · ripresa dal PC provata, terza copia ancora da verificare

Il rapporto del 01/01 alle 15:03 CET nella conversazione «Archivio Master» documenta un collaudo di ripresa SuperBot in sola lettura da una sessione indipendente sul PC di sviluppo. L’SSD interno ha restituito la scheda SuperBot Infinity Fusion e il checkpoint `base-2027-01-01`, senza accesso a rete, Cloud o supporti esterni e senza scritture. Il risultato attesta il recupero della scheda locale. Alla ripresa, integrare lo stato restituito con questo diario e con il registro EVX corrente, perché la scheda locale precede il nuovo rapporto di avvio. Il rapporto è stato consultato negli estratti accessibili. [Trasferimento precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/d520ebcbe49ef07d390eddc1576944e81b45469d/diario/2027-01-01_1043_checkpoint-superbot-archivio-trasferito.md)

La terza copia da 4.137 file risulta trasferita sul server domestico, con dimensione a destinazione coincidente. Ricevuta, controllo SHA-256 lato server, replica automatica e ripristino da quella copia restano da attestare. Il collaudo da SSD non riguarda la terza copia né il backup VPS.

## Subentro e continuità

L’utente ha indicato ChatGPT come AI principale dopo la scadenza dell’accesso a Claude Code. ChatGPT coordina e Codex sul server domestico esegue il lavoro tecnico EVX. Il PC di sviluppo serve per i recuperi archivistici. Una sessione Codex Cloud separata può riesaminare prove riproducibili su una versione fissata quando gli artefatti sono accessibili. Conservare rapporti e controesempi Claude già consegnati. La ripresa non dipende da rinnovi o API a pagamento.

La consegna precedente documenta 25/25 sessioni cloud individuate archiviate in testo, senza immagini, comprese SuperBot Brain Unico e SuperBot Autonomous Brain. Le due copie locali risultano coincidenti per 4.137/4.137 file. Il backup della candidata PAPER, la replica dell’Archivio e il backup della VPS richiedono riscontri distinti.

## Obiettivi e rischio PAPER

Evolvere SuperBot da Evolution X a Infinity Fusion, con memoria, protezioni, avvio supervisionabile dall’app e autonomia sotto controllo dell’utente. Tenere separati motore legacy, LAB, replay, Arena scientifica e futuro PAPER funzionale. Preservare storici, EventJournal, contabilità e prove, senza reset o fusione dei registri.

| Portafoglio | Configurazione storica desiderata | Implementazione o ultima evidenza |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot, scalp intraday | 7 posizioni nello snapshot del 12/11. Parametri attivi e copertura stop da verificare. |
| Toro / Bull | 1.000 USDT, 3 slot, ingressi più selettivi nella proposta #85 | 3 posizioni nello snapshot del 12/11. Parametri e posizioni correnti da verificare. |
| Brain | 2.000 USDT, 10 slot, DeepSeek, attesa ammessa, soglia equity proposta 450 USDT | Brain legacy distinto da Infinity Fusion. Limiti, posizioni e responsabilità del worker delle uscite da verificare. |

Leva 20–50×, size 350–400 USDT, TP vicini, SL con margine, cooldown all’avvio 15–30 minuti e nessuna chiusura forzata a mezzanotte sono preferenze storiche. Applicazione effettiva da accertare per versione e configurazione. Il riscontro del 12/11 documenta 3/3 test isolati e controlli SQLite su copie temporanee. [Riscontro del 12/11](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819)

## Prove, servizi e backup

- **T1, eseguita.** Il rapporto Claude del 31/12, registrato in EVX v168, documenta esito C e nessuna fase B. Il replay supplementare, fuori preregistrazione, ha ottenuto 251/288 finestre. La nuova traccia ha confermato per la correzione LAB uno scarto massimo modello/misura di 0,4 ms entro 1 ms. EVX v167 riporta 9 regressioni nuove, 37 test esistenti superati e 10/10 mutazioni intercettate. Integrazione e rollback Codex, affidabilità al cambio di sorgente timesyncd e qualifica UTC restano aperti. Il checkpoint ha verificato la documentazione disponibile. [Consuntivo T1](https://github.com/alexiptv82/SuperBot-Trading/blob/4602e78c08f13a1207687d4faa275b58921ae49c/diario/2026-12-31_2142_checkpoint-superbot-esito-t1.md)
- **Arena, eseguita e interrotta.** EVX v159 riporta 115/288 intervalli M5 e contabilità riconciliata fino all’arresto. Valori e log sono storici e la campagna incompleta resta separata da un futuro test. Dashboard `20261229-3` come ultimo riferimento documentato. Un riepilogo Telegram risulta consegnato nel rapporto v157, con visualizzazione da attestare. Correzioni per lo stato «Interrotta», pacchetto `-4` e riserva Windows richiedono riscontri o decisioni distinti. Stato live non rilevato.
- **Profitability Lab.** Il verbale PL-06A del 31/12 attesta preflight PASS, 240/240 impronte manifest e 49/49 file motore. Acquisizione sospesa, replay A/B 0/2 e risultato economico assente. Confine preregistrato del giorno 14 il 07/01/2027 alle 15:15 CET. Verificare che gli archivi rispettino il perimetro autorizzato prima di acquisire. PL-03B sospeso con protocollo separato.
- **VPS e backup.** Stato effettivo della VPS, copertura stop, copertura dei backup e ripristino applicativo da attestare. Il rapporto del 19/12 riporta due copie fisiche, 263 archivi cifrati verificati, ripristino di 42/42 database, EventJournal e memoria AI verificati e un file vuoto assente. Sul PC PowerShell ha restituito `ESITO: VERIFICA OK` per la copia cifrata della chiave `age`, con chiave pubblica coincidente. La verifica riguarda la copia sul PC. Il backup della VPS richiede un riscontro separato.
- **Backup esterno, preparato.** Ramo `work/extbackup-bot-stopped-20261109`, head verificata `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`. Installazione assente secondo l’ultimo stato documentato. [Commit del ramo](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45)

## GitHub e RC84

Verificati prima della scrittura `diario` a `addb1899ae846f41e25258578cef40f6d89cc699` e `main` a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. RC84 PR #80 aperta in bozza, head `0e29a73a36f668643da4088178bacb8616a45ac0`. Le PR Brain #118–#123 restano riferimenti alla preparazione offline. Il resoconto RC84 documenta 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano aperti collaudo su dispositivo fisico, backend sulla VPS e copertura stop. TIME V3 ha riportato 0/4 entro 250 ms. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80) · [Rapporto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)

## Ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e il registro EVX corrente. Recuperare lo snapshot delle 08:10 come riferimento intermedio. Usare la sessione Codex già aperta sul server domestico per leggere dashboard e contatori esistenti, senza generare nuove sonde o modificare la candidata. Al termine verificare SHA, ora e causa dello STOP, copertura e gap, GET riuscite e fallite, byte, recuperi, esiti Guardian, posizioni residue e contabilità lorda/netta con costi, funding e drawdown per strategia.
2. Per il Fold7, riprendere dal mandato consegnato. Verificare che sia stato inoltrato alla sessione Codex sul server domestico e partire dalla fonte in sola lettura esistente e dai test isolati dell’app. Mantenere separati PAPER, replay, Arena e dati di prova. Per l’Archivio ripartire dal collaudo già svolto sull’SSD del PC di sviluppo e verificare separatamente il pacchetto sul server e la replica.
3. Per RC84 e backup esterno ripartire da branch e prove documentate. Per PL-06A seguire calendario e perimetro autorizzato. Preservare EventJournal, storici, journal PAPER e backup. Questa esecuzione è solo documentale.
