# Checkpoint verificabile SuperBot-Trading — 03/12/2026 13:47 Europe/Rome

> **Novità con livello di prova esplicito:** una conversazione recente effettivamente accessibile riferisce che la protezione profitti D è stata implementata **solo nella copia di lavoro locale** con chiave `x2_profit_guard` e commit corto dichiarato `6a41374`. Il commit non è risolvibile su GitHub e il ramo remoto `x2/select-intelligence` resta a `211c6818355e7e61732dc383bb374137002b7a30`. Quindi D è **preparata localmente, non pubblicata, non approvata per installazione e non attiva**. Ghost 1.0.0 ha una nuova prova a secco riferita, ma non è stato installato. Nessuna spesa API e V3 dichiarata intatta; nessuna verifica live VPS eseguita da questo checkpoint.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; storici ed EventJournal da preservare. Nessun merge, deploy, Action, VPS, reboot, reset, ordine o API a pagamento in questa esecuzione.
- **Obiettivo attuale:** un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia. Dopo il target sono ammesse pausa, size ridotte o prosecuzione selettiva; monitoraggio, uscite e protezioni restano indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono dati comparativi, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. La conversazione recente riferisce V3 intatta; questo checkpoint non ne verifica direttamente servizi o VPS.
- **Dashboard, sola evidenza puntuale:** schermate utente del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova continuità, stato attuale o edge.

## Desiderato, remoto verificato, locale dichiarato

- **Desiderato:** Opus propone strategia, lato, rischio, margine/leva, numero/durata posizioni, stop, obiettivo e gestione di giornata; il Risk Manager può soltanto verificare, ridurre o rifiutare.
- **Configurazione X2 remota verificata, non attiva:** 5.000 USDT PAPER; richiesta stratega fino al 3%, hard cap 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500; impronta `a58c8887ee46dccceb73d25227f731228f13c9248afe6dc1a976d0a04cc05bec`.
- **Nuova run remota verificata:** `new-run --profile x2-5000` archivia V3 e crea X2 in pausa, senza budget o mandato; rifiuta servizi attivi, run non in pausa, budget o posizioni aperte e non forza chiusure. `restore-run` ripristina V3 senza cancellare la run corrente.
- **Transizione remota preparata:** `x2`, `x2 --attendi`, `collaudo-x2`, `rollback-x2`; nessun comando eseguito. Il collaudo integrato con exchange finto verifica apertura al cap 2%, parziale a 1R e chiusura a 2R dal servizio uscite; non è prova live o di redditività.
- **Profit Guard D locale, non pubblicato:** la fonte conversazione riferisce chiave `x2_profit_guard`, floor aggiornato a ogni giro anche senza AI e limitazione delle sole nuove aperture, senza chiudere posizioni. Commit corto locale dichiarato `6a41374`; GitHub restituisce “No commit found”, quindi codice, diff e SHA completo non sono verificati da questo checkpoint.
- **News Intelligence e Fable:** la stessa fonte riferisce News Intelligence scritta ma spenta, fuori dal rilascio e non ancora testata; Fable predisposto ma spento. Non considerarli implementati nel ramo remoto né attivi.
- **Spesa predisposta, non autorizzata:** 5 giorni, 5 USD totali, 1 USD/giorno, 24 chiamate/giorno; ripartizione tecnica prevista 0,99 Claude + 0,01 DeepSeek. Crediti API non verificati e nessuna spesa riferita.

## GitHub, PR e SHA verificati

- **SuperBot-Trading `diario` prima di questo checkpoint:** HEAD `2db71a6449aa2cda08122530f766ee0fcba532a5`; ultimo checkpoint doppio 11:46, blob `3ad8c693751d25e3fc63cdf486353d6c4651b539`; `STATO.md` blob `245a4ba14da026270654df8c05c54e2482f9472f`.
- **Evolution-X `main`:** ultimo riferimento verificato `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Evolution-X `x2/select-intelligence`:** remoto verificato `211c6818355e7e61732dc383bb374137002b7a30`; il locale `6a41374` non è pubblicato/verificabile.
- **Evolution-X PR #2:** open, draft, non merged; head `work/ex02-isolation-shield`, base `main`, 135 commit/574 file; nessun cambiamento recente verificato.
- **RC84 PR #80:** open, draft, non merged; head `cursor/rc84-running-stop-health-telegram-20261108`, base `cursor/rc82-active-paper-stops-31c4`, 36 commit/44 file. Restano gli ultimi dati verificati: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non certifica backup off-host o restore VPS.

## Pacchetti, test e livello della fonte

- **Ghost remoto:** `x2-ghost-1.0.0.tar.gz`, 282 file, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`, fissato a `c9d3e5f99f943888013116054a98f403227b2f5d`. La conversazione riferisce una nuova prova a secco positiva con spazio/carico in regola; **installazione non eseguita**.
- **Transizione remota precedente:** stage `477ca650db7f1a24`, release `f630939237d8f3b6108fb35940ba82a181d683c6`, SHA-256 `transizione.py` `d2176c466014993f8fe71377632b3b2515ad57e96a730d972a2f9d51bfecb1fe`.
- **Nuovo pacchetto locale dichiarato:** stage `4b3786ca4b0a90a2`, non ancora riprovato. Non sostituisce il pacchetto remoto verificato finché non viene pubblicato e controllato.
- **Test D dichiarati dalla conversazione:** 41 mirati e 97 collegati verdi. Regressione sul pacchetto ancora in corso, con un fallimento dashboard già noto; News Intelligence non testata. Questo checkpoint ha rieseguito **0 test**, non dispone dei log e non attribuisce CI verde.
- **Baseline remota precedente:** fonte 11:45 dichiarava 2.985 verdi, 57 verdi file-per-file dopo blocco memoria, 51 finali nuova run/Ghost/config e 249 transizione. Sono risultati della fonte, non esecuzioni indipendenti di questo checkpoint.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Prova la copia cifrata **locale**, non la presenza, freschezza o ripristinabilità del backup sulla VPS.
- Nessuna chiave privata, passphrase, token, credenziale o dato d’accesso è stato letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito in questo checkpoint:** lettura GitHub/Library, verifica PR/branch/SHA, consultazione di conversazioni recenti accessibili, registrazione documentale della divergenza locale/remota e doppio salvataggio.
- **Preparato localmente secondo fonte, non remoto:** Profit Guard D; pacchetto stage `4b3786ca4b0a90a2`; News Intelligence spenta/non testata; Fable spenta.
- **Preparato sul remoto, non installato:** X2 5.000, nuova run/restore, transizione, collaudo integrato e Ghost 1.0.0.
- **Non approvato/non fatto:** installazione Ghost, pubblicazione D, `x2`, `collaudo-x2`, spesa 5/1/24, verifica crediti, run X2 attiva, extbackup installato/off-host, merge/deploy/VPS/ordini.

## Blocker e prossime attività

1. Attendere completamento regressione locale; chiarire il fallimento dashboard e riprovare lo stage `4b3786ca4b0a90a2`.
2. Pubblicare D solo dopo review e autorizzazione; poi verificare SHA completo, diff, test e pacchetto. Fino ad allora il riferimento remoto resta `211c681…`.
3. Tenere News Intelligence e Fable fuori rilascio finché spenti/non testati.
4. Autorizzazioni separate per Ghost, `x2` dopo il 04/12 13:04 UTC e `collaudo-x2` con spesa; nessuna autorizzazione implicita.
5. Misurare il collaudo senza proclamare edge; preservare archive, EventJournal e learning source read-only.
6. Lasciare RC84 #80 draft ed extbackup non installato salvo via libera distinto.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare i remoti prima di promuovere qualunque fatto locale.
2. Considerare `211c681…` ultimo X2 remoto verificato; `6a41374` e stage `4b3786ca4b0a90a2` sono dichiarazioni locali non ancora pubblicate.
3. Distinguere sempre desiderato → locale preparato → remoto pubblicato → pacchettizzato → autorizzato → installato → verificato live.
4. Falco/Toro/Brain sono storia comparativa; l’architettura attuale è un solo portafoglio PAPER adattivo con Risk Manager indipendente.
5. Non inferire edge, stato VPS, backup off-host, crediti o spesa da test, conversazioni o schermate; non esporre segreti.

