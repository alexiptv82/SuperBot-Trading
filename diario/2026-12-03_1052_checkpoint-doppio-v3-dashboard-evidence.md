# Checkpoint verificabile SuperBot-Trading — 03/12/2026 10:52 Europe/Rome

> Novità consolidata: due schermate della dashboard PAPER fornite dall'utente, acquisite alle 09:54–09:55 Europe/Rome, mostrano una rilevazione del 03/12/2026 08:54:17 UTC con strategia attiva V3, P&L giornaliero +112,99 USDT e chiusure recenti. È **evidenza puntuale dell'interfaccia**, non un controllo diretto della VPS né garanzia di continuità successiva. Repository e copia persistente risultavano coerenti con il checkpoint 09:45; il nuovo elemento materiale è questa fotografia operativa.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** documentazione e laboratorio esclusivamente PAPER; preservare storici ed EventJournal. Un solo portafoglio operativo, un cervello adattivo e Risk Manager indipendente. Ricercare una media sostenibile di 200–300 USDT netti/giorno dopo costi, senza garanzia, martingala, quota minima di trade o rincorsa al risultato.
- **Decisione utente recente verificata nelle conversazioni accessibili (03/12 09:03 Europe/Rome):** raggiungere la media/obiettivo è un confine decisionale, non una regola rigida. Dopo il target il bot può fermarsi, aprire operazioni piccole o continuare selettivamente in base a opportunità e rischio; deve evitare chiamate AI inutili e adattarne frequenza/profondità. L'esempio 500 USDT lordi − 90 di costi ≈ 400 netti è illustrativo, non una configurazione approvata. Monitoraggio posizioni, uscite e protezioni restano sempre attivi e indipendenti dall'AI.
- **Tre portafogli storici, non nuova architettura:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione; spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo il rapporto; APT circa −86 USD/−1 R.
- **Ultimo stato V3:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Le schermate utente mostrano alle 08:54:17 UTC: capitale contabilizzato 1.982,91 USDT, equity valorizzata 1.954,28, P&L realizzato complessivo −17,09, P&L aperto stimato −28,63, P&L giornaliero UTC +112,99; 6 chiusure (3 vinte/3 perse). La strategia indicata è base V2/attiva V3. Questa è una fotografia della dashboard, non una verifica live autonoma dei servizi.

## Desiderato, preparato, approvato

- **Desiderato dall'utente:** portafoglio unico adattivo; Opus può decidere strategia, lato, rischio proposto, margine/leva, numero e durata delle posizioni, stop, obiettivo e gestione della giornata. Il Risk Manager non amplia: verifica, riduce o rifiuta; arresto per perdita, tetti, pavimento capitale, Guardian e uscite restano indipendenti.
- **Preparato in X2/V4:** `LONG`/`SHORT`/`NO_TRADE`; conferma, rovesciamento o piano autonomo `AI_PLAN`; quadro con capitale, margine usato/disponibile, rischio aperto/residuo, posizioni e limiti reali; stato della giornata e costo AI ripristinabili dal journal; netto trading distinto dal netto dopo costi AI.
- **Analisi adattive preparate:** modalità intensa/normale/ridotta/minima; pause fra chiamate 15 minuti–4 ore e ronde 2–12 ore; eventi forti possono richiamare Opus, candidati identici non vengono pagati di nuovo entro due ore. È logica nel ramo, non prova di redditività.
- **Configurazione sperimentale preparata, non attivata:** 5.000 USDT PAPER; rischio richiesto per operazione 3% ma tetto X2 effettivo 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine per posizione 30% max 1.500, totale 60%, leva 1–50, pavimento 3.500. Il 3% richiede una nuova versione approvata e non si sblocca automaticamente. Capitale e limiti sono base sperimentale/raccomandazione, non una run installata.
- **Tetti di spesa solo proposti:** collaudo 5 giorni, 5 USD complessivi, 1 USD/giorno, massimo 24 chiamate/giorno. Non autorizzati; crediti reali non verificati; nessuna chiamata a pagamento eseguita.

## GitHub, rami, PR e SHA verificati

- **SuperBot-Trading `diario` prima di questo checkpoint:** HEAD `d34e568b44084b52773afd8a8d95705f307dea05`; ultimo checkpoint `2026-12-03_0945_checkpoint-doppio-autonomous-profit-intelligence.md` (blob `d9caff23cd09e52591dcb1818da76aec410c7eaf`). `STATO.md` prima di questo checkpoint: blob `a3048a5534845fa00c0239c42dcf7880de695e39`.
- **SuperBot-Trading `main`:** `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e` (ultimo commit 12/11, verifica read-only della snapshot PAPER); non modificato in questa esecuzione.
- **Evolution-X `main`:** `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, invariato.
- **Evolution-X `x2/select-intelligence`:** `fc7ced6bec295108bea6ca123cd1a20567a6913c`; commit verificato direttamente. Introduce limiti reali, tetto 2% esplicito, identità `AI_PLAN`, analisi adattive, contabilità netta e config 5.000.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, 135 commit. È distinta dalla PR #2 storica di SuperBot-Trading, che risulta merged il 23/10.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; 36 commit/44 file. La PR dichiara test sintetici scritti ma non eseguiti indipendentemente: non attribuire CI verde.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non prova backup off-host né restore sulla VPS.

## Evidenza dashboard PAPER del 03/12

- **Rilevazione mostrata:** 03/12/2026 08:54:17 UTC; dashboard `Evolution X — PAPER`, sola lettura. Non sono state lette credenziali né eseguiti comandi.
- **Chiusure visibili:** XLMUSDT SHORT +89,07 USDT per `take_profit` alle 05:52 UTC; BTCUSDT SHORT +1,20 e NEARUSDT SHORT +10,51 per `brain_close`; HYPEUSDT LONG −41,12, PEPEUSDT LONG −19,73 e APTUSDT SHORT −86,06 per stop. Il saldo giornaliero positivo non cancella la perdita realizzata complessiva né prova un edge.
- **Decisioni visibili:** ICPUSDT e SHIBUSDT `NO_TRADE` via `deepseek:analysis` alle 07:30 e 07:16 UTC. Questo supporta attività decisionale recente fino al timestamp, non lo stato corrente oltre la schermata.

## Pacchetti e test: fonte e limiti

- **Ghost/raccoglitore nuovo:** `x2-ghost-fc7ced6bec29.tar.gz`, 283 file, SHA-256 `8be61c812d7ef0ae3a48fe7aea950f3dd6812377423ada9d4d49be10ed72e799`; pacchetto ricostruito e prova a secco riferita dalla fonte, ma comando non eseguito da questo checkpoint.
- **Motore X2:** stage `6846c12581133797`, commit di rilascio `8952cba0fa9712503258b786dc32a481f4cab0ea`, SHA-256 `transizione.py` `8d55ea90540698bc077a1b92def4ffe489adbeb283a989415da7ae44b2eaa6cc`; preparato, non installato.
- **Test dichiarati dalla fonte 09:26:** 51 prove X2/runner/quadro/dashboard + 272 regressioni V3/runner/sonda/installatore; transizione 239 verdi. Questo checkpoint ha rieseguito **0 test**: non sommare esecuzioni sovrapposte e non inferire profitto. E29 conferma che il capitale moltiplica il risultato ma non crea edge: R medio misurato resta circa −0,05; 200–300 netti/giorno non sono sostenuti dai dati attuali.
- **Ghost reale noto:** una sola esecuzione manuale il 03/12 06:20 UTC, 25 nuove candele per 10 mercati, 13 candidati (S2×5, S6×8), catena di 13 righe integra, nessun allarme; zero esiti dopo 0,01 giorni. Service/timer automatico non installato; nessun verdetto statistico.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Questo prova leggibilità/coerenza della copia cifrata **locale** e non certifica la presenza, freschezza o ripristinabilità del backup sulla VPS. Nessuna chiave privata, passphrase, token o dato di accesso è stato letto o pubblicato.
- Nessuna verifica live VPS in questa esecuzione; nessun deploy, merge, Action, reboot, reset, ordine o modifica operativa.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle due copie persistenti; verifica dei commit/branch/PR indicati; ispezione delle due schermate effettivamente accessibili e registrazione dei valori senza estenderli a stato live; creazione di questo checkpoint documentale e aggiornamento dell'indice/copia persistente.
- **Preparato altrove, non eseguito:** X2/V4, configurazione 5.000, Ghost aggiornato, transizione e rollback; logica di analisi adattiva e `AI_PLAN`.
- **Non approvato/non fatto:** nuova identità/run 5.000, installazione X2, `collaudo-x2`, spesa 5/1/24, attivazione Ghost automatica, aumento tetto dal 2% al 3%, extbackup off-host, qualsiasi deploy/VPS/merge/ordine.

## Blocker e prossime attività

1. Rivedere tecnicamente `evolution-x/X2-RACCOMANDAZIONE.md` e `fc7ced6`, soprattutto interazione giornata/Guardian, tetto 2% non auto-sbloccabile e distinzione netto trading/netto dopo AI.
2. Preparare e verificare la procedura dedicata per una **nuova run PAPER 5.000**: archiviazione intatta della run attuale, nuova identità/config SHA, memoria riportata senza contaminare storici/EventJournal.
3. Definire `collaudo-x2`, durata, criteri stop/go e autorizzazione esplicita ai tetti di spesa prima di qualunque chiamata a pagamento.
4. Verificare end-to-end le uscite indipendenti con una apertura X2 PAPER reale solo dopo autorizzazione; oggi il percorso è provato per parti.
5. Lasciare RC84 #80 draft e extbackup non installato finché non esiste un via libera separato; non confondere pacchetti/prove a secco con stato live.

## Istruzioni di ripresa per un'altra AI

1. Leggere prima `STATO.md`, questo checkpoint e la versione più recente di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti, senza fidarsi di trascrizioni perse.
2. Trattare Falco/Toro/Brain come storia e dati comparativi; l'architettura desiderata è un solo portafoglio PAPER adattivo con Risk Manager indipendente.
3. Non trasformare 200–300 USDT netti medi/giorno in quota: è direzione/confine decisionale. Dopo il target sono ammesse pausa, operazioni piccole o continuazione selettiva; uscite/protezioni restano sempre attive.
4. Distinguere sempre **implementato nel ramo**, **pacchetto preparato**, **autorizzato**, **installato** e **verificato live**. Al momento X2/5.000 è preparata, non installata né avviata.
5. Usare la dashboard del 03/12 08:54:17 UTC soltanto come evidenza puntuale: non estrapolare salute futura, profitto sostenibile o stato VPS corrente.
6. Non esporre segreti e non dichiarare backup VPS, servizi live, profitto o test indipendenti senza controllo diretto e fonte.

