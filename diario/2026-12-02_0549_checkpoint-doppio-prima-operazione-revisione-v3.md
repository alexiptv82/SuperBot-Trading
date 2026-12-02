# Checkpoint verificabile SuperBot-Trading — 02/12/2026 05:49 Europe/Rome

## Esito, perimetro e attendibilità

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, servizi, VPS, GitHub Actions, ordini o configurazioni; nessun merge o deploy. Il trading resta esclusivamente **PAPER** e gli storici/EventJournal devono essere preservati.

Fonti consultate in questa esecuzione:

- GitHub `alexiptv82/SuperBot-Trading`, ramo `diario`, `STATO.md` e voci recenti fino al commit pre-checkpoint `c28f5b8b45d20b0d097c194488c435ff749f7ba5` del 02/12/2026 05:02 Europe/Rome;
- PR RC84 #80 e ramo `work/extbackup-bot-stopped-20261109` riletti tramite GitHub;
- Libreria ChatGPT `/SuperBot-Ripresa/ULTIMO-STATO-SUPERBOT.md`, stabile `libfile_754adf32b63881919d64ef3bc26b222a`, versione 179, ferma al 30/11/2026 10:45 Europe/Rome;
- conversazioni recenti effettivamente accessibili: segnalazione del proprietario della prima posizione chiusa/in perdita e giudizio che EVX sia troppo frenato rispetto a Falco/Toro/Brain. Non sono disponibili trascrizioni integrali di chat eliminate.

Limiti: in questa esecuzione non è stato effettuato accesso live alla VPS, all'exchange o ai journal root-only. La perdita, il simbolo, il PnL e la sequenza della prima operazione non sono quindi certificati da questa esecuzione; il diario li tratta come da ricostruire con il comando in sola lettura già preparato. Ogni stato operativo sotto riportato è datato e attribuito alla fonte.

## Obiettivo e vincoli permanenti

Costruire e valutare un sistema multi-strategia robusto, verificabile e recuperabile dopo la perdita di una chat, con tre portafogli/logiche PAPER distinti e un livello EVX di confronto e protezione. Restano vincolanti: PAPER-only salvo futura autorizzazione esplicita e separata; niente reset degli storici o dell'EventJournal; Risk Manager e uscite indipendenti con ultima parola; nessuna promozione automatica; segreti mai copiati nel repository pubblico; costi AI solo se autorizzati e con tetto verificabile.

## Portafogli PAPER e confronto desiderato/implementato

| Portafoglio | Intento/mentalità desiderata | Evidenza storica disponibile | Stato realmente implementato/provato |
|---|---|---|---|
| **Falco / Hawk** | Reattivo e trasversale: confrontare tutti i mercati, cercare setup intraday e accelerare con posizioni aperte, mantenendo rischio controllato. | 335 operazioni, netto indicativo +334 USDT su 1.000; campione ripulito 130 operazioni, media +0,106 R, IC 95% comprende zero. Segnale più promettente sugli SHORT ribassisti/laterali. | Storico semanticamente non certificato; non prova un vantaggio. Motore classico fermo. Nessuna riattivazione o modifica approvata. |
| **Toro / Bull** | Più paziente, posizioni medie e selezione direzionale, ma non paralizzato. | 151 operazioni, netto indicativo −304; campione ripulito 36 operazioni, +0,005 R. Debole segnale SHORT ribassista; LONG negativi. | Storico semanticamente non certificato; motore classico fermo. Nessuna riattivazione o modifica approvata. |
| **Brain** | AI che vede il quadro trasversale, sceglie fra i mercati e gestisce attivamente; il proprietario vuole recuperarne l'iniziativa senza recuperarne i difetti. | Brain V3 `paper20261111`: 98 operazioni, lordo +658 USDT, commissioni 857, netto −199. Brain libero: 182 operazioni, netto −1.030. | Nessun edge dimostrato. Stop stretti/leva/costi hanno distrutto il lordo; DCA, stop sotto costo e ingressi in due quote non vanno recuperati. |

La decisione recente del proprietario è esplicita: la prima operazione in perdita non basta da sola a giudicare una strategia, ma il comportamento osservato appare troppo frenato e non rispecchia la mentalità originaria di Brain/Falco/Toro. Serve revisione, non un abbassamento cieco delle soglie.

## Evolution X V2: desiderato contro implementato

Configurazione V2 approvata e documentata come installata: capitale PAPER 2.000 USDT; 10 slot; 27 mercati; DeepSeek principale con Claude come veto/consulente; rischio massimo 4,3% per operazione (circa 86 USDT a capitale iniziale, costi inclusi); rischio aperto 12% e stesso lato 10%; leva 15–50x; margine 5–400 USDT e massimo 55% del capitale; stop minimo effettivo circa 0,53% per il filtro costi; parziale 35% a 2R, pareggio a 2R, trailing da 2,5R con distanza 1R, TP 3,5R; LONG ammessi solo con trend favorevole 1h/4h; confidenza minima 0,56; costi non oltre 0,3R; seconda entrata al 65% di rischio solo con doppio accordo; protezioni su drawdown/equity e Profit Guardian.

| Aspetto | Desiderato | Implementato/provato in V2 |
|---|---|---|
| Scoperta | Tutti i 27 mercati confrontati rapidamente; priorità agli setup, non al turno. | Un mercato per chiamata; Pacing 2–11 analisi/giro e rotazione lenta. Nell'audit di 10 giri, 5 mercati mai analizzati. |
| Prompt | Missione e setup operativi; stop minimo e geometria R noti al modello. | Prompt neutro `NO_TRADE/OPEN`; stop minimo non comunicato, quindi alcune proposte vengono sprecate. |
| Selettività | Più permissiva a portafoglio vuoto e crescente con l'esposizione. | Cresce con il profitto, non con l'esposizione; a portafoglio vuoto resta molto selettiva. |
| Protezioni | Conservare capitale senza cancellare opportunità. | Filtro costi, trend LONG, veto Claude, Risk/Profit/Credit Guardian e uscite indipendenti risultano protettivi e vanno mantenuti. |
| Copertura tecnica | Timeout configurabile; un dato mancante non invalida il lotto. | Timeout DeepSeek fisso 30 s; circa 7% analisi perse nell'audit. Router/Discovery solo Shadow o parzialmente coperti. |
| Gestione | Attiva ma deterministica e verificabile. | Revisione posizioni e uscite indipendenti implementate; niente DCA da recuperare. |

Conclusione verificata nel diario: il collo di bottiglia principale non è la soglia 0,56, ma come le opportunità arrivano al modello.

## Collaudo PAPER e prima operazione

- Il proprietario aveva deciso di mantenere il collaudo attivo fino al **03/12/2026 15:19:20 UTC**, senza modifiche operative durante il collaudo.
- Audit del 01/12 20:45 Europe/Rome: 10 giri, 67 decisioni (62 `NO_TRADE`, 5 `ai_unavailable`), 1 consulenza Claude, 0 posizioni, equity 2.000; spesa AI 0,239721 USD, residuo interno 2,760279 USD; 4 proposte fermate dai filtri V2 e 1 da Claude. È una fotografia precedente alla prima operazione.
- Conversazione recente accessibile: il proprietario riferisce che il bot ha finalmente aperto una posizione ma l'ha persa. Non sono verificati qui simbolo, lato, importo, PnL, causa o stato residuo della posizione.
- Il diario del 02/12 prepara `ricostruisci_operazioni.py` e `COMANDO-RICOSTRUZIONE.txt`, sola lettura, per estrarre l'intera sequenza dal journal: decisione, snapshot Fusion, filtri, consulto Claude, apertura, leva/margine/stop, spostamenti, riduzioni, chiusura, Ghost e statistiche corrette. **Preparato, non provato eseguito.**
- Un singolo stop pieno nel profilo B può valere circa −4,3% del capitale: una perdita singola non certifica un difetto, ma rende prioritaria la ricostruzione prima di cambiare regole.

## Stato servizi, sicurezza, backup e chiavi (senza segreti)

- Ultima evidenza operativa nel diario: collaudo PAPER attivo; strategia/protezioni dichiarate invariate dalla revisione del 02/12. Questo checkpoint non certifica lo stato live attuale della VPS.
- Pipeline E9: il limite di lettura della tabella contratti aveva reso cieco il runner e degradato la presa parziale; correzione installata tramite stage `85620ed4`, poi soluzione di transizione `610b5979`. Prove dichiarate: primo giro reale 813 s, 7 decisioni DeepSeek; 193/193 test procedurali, mutazioni 13/13, budget ≤3 USD in 13 scenari. La successiva fotografia del collaudo mostra il runner operativo.
- Audit pre-collaudo: 282/283 test leggeri; l'unico fallimento era un test di concorrenza intermittente, superato 5/5 alla ripetizione. Suite E9: 1.376 test superati, con fallimenti residui solo ambientali/temporali secondo la fonte. Queste sono evidenze del diario, non test rieseguiti in questo checkpoint.
- Copia cifrata della chiave **age sul PC**: il controllo PowerShell ha restituito esattamente **`ESITO: VERIFICA OK`** e la chiave pubblica derivata coincide. Questo prova la copia locale cifrata e il confronto pubblico; **non certifica il backup sulla VPS né una copia off-host diversa da quella verificata**. Nessuna chiave privata, passphrase o valore sensibile è stato letto o riportato.
- Il diario documenta inoltre una copia esterna cifrata sul telefono con dimensione/hash coincidenti alla fonte VPS al 30/11; non è stata ricontrollata in questa esecuzione e non sostituisce la limitazione precedente.
- Backup esterno `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato e provato offline, **non installato**. Non inferire timer, esecuzione o backup VPS da quel ramo.
- Chiavi AI: non esporre né leggere valori. La validità/credito era stata verificata nella procedura di avvio secondo il diario; nessuna nuova verifica è stata eseguita qui.

## GitHub, PR e SHA verificati

- Ramo `diario` prima di questo checkpoint: `c28f5b8b45d20b0d097c194488c435ff749f7ba5`; file `STATO.md` blob `a7e22bdd2ea02347d37d6a74955156cd16f17e3b`.
- Revisione strategica: `diario/2026-12-02_0502_revisione-strategica-evx-v3.md`, blob `1fc6ff174a336dbdd3f0f7eaa3d60fcdc4ec3df1`.
- RC84 PR **#80**: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Non è stata modificata.
- Backup esterno: ramo/SHA sopra indicati, non installato.

## Eseguito, preparato, non approvato

**Eseguito e verificato dalle fonti:** V2 installata; correzioni E9/pipeline e transizione runner installate; collaudo PAPER ripartito; audit 10 giri; correzione del doppio conteggio nelle statistiche; inventario residui approvato senza cancellazioni; revisione strategica V3 solo documentale.

**Preparato ma non provato eseguito:** ricostruzione della prima operazione; comando statistiche; pulizia residui a fine collaudo; timeout configurabile, Pacing dinamico/copertura, E8, copertura Router/Discovery, valutazione Forecast e dashboard; scanner/replay V3 e confronto Shadow; backup esterno del ramo dedicato.

**Non approvato/non eseguito:** attivare V3; modificare soglie/rischio/leva; budget AI aggiuntivo; promuovere Shadow; riattivare Falco/Toro/Brain; Demo/LIVE; DCA; merge RC84; installare il backup esterno; cancellare storici/EventJournal o residui prima della procedura concordata.

## Proposta V3 registrata, non attiva

La revisione propone: scanner deterministico sui 27 mercati ogni 15 minuti; candidati espliciti (priorità SHORT ribassista/laterale, breakout con volume, rientro laterale, contrarian funding/long-short, LONG solo con trend); una sola chiamata DeepSeek per ciclo sui migliori candidati; prompt operativo con stop minimo; selettività crescente con l'esposizione; protezioni V2 invariate. Prima replay deterministico sulle stesse candele e costi; poi eventuale Shadow con budget separatamente autorizzato; promozione solo dopo decisione del proprietario. È analisi/proposta, non modifica operativa.

## Blocker e prossime attività

1. Eseguire, solo su autorizzazione del proprietario e senza cambiare servizi, la ricostruzione in sola lettura della prima operazione; salvare output non sensibile e distinguere errore di segnale, filtro, esecuzione, costi o normale perdita entro rischio.
2. Lasciare terminare il collaudo secondo la decisione registrata, salvo una nuova decisione esplicita del proprietario; non cambiare regole durante la finestra.
3. A fine collaudo produrre statistiche corrette per giro/simbolo: proposte OPEN, astensioni native, filtri, Claude, timeout, copertura 27/27, Ghost, operazioni/PnL/R/costi e drawdown.
4. Solo dopo: correggere difetti tecnici già individuati; implementare scanner e replay V3 in laboratorio; confrontare V2/V3 e classici con costi omogenei e senza informazioni future.
5. Richiedere approvazione separata prima di qualsiasi Shadow con spesa, installazione, pulizia, merge, deploy o modifica operativa.

## Istruzioni di ripresa per un'altra AI

1. Rileggere prima `STATO.md` e questa voce sul ramo `diario`; verificare il nuovo head, PR #80 e ramo extbackup senza modificarli.
2. Rileggere il file Library tramite il suo ID stabile e confrontare intestazione/versione con GitHub.
3. Cercare conversazioni recenti solo se accessibili; trattare le affermazioni utente come tali finché non corroborate da journal/commit/test.
4. Non accedere a segreti; non riportare endpoint, credenziali o dettagli d'accesso VPS; non affermare stato live senza controllo reale.
5. Preservare PAPER, storici ed EventJournal. Separare sempre **eseguito**, **preparato** e **non approvato**.
6. Se emergono novità o lacune, fare un nuovo checkpoint append-only in GitHub e una nuova versione dello stesso file Library. Se non cambia nulla, verificare consistenza e non creare duplicati.

---

