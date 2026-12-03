# Checkpoint verificabile SuperBot-Trading — 03/12/2026 11:46 Europe/Rome

> Novità consolidata: il diario delle 11:45 documenta sul ramo `x2/select-intelligence` una procedura conservativa per passare dalla run V3 PAPER alla nuova run X2 PAPER da 5.000 USDT, un collaudo integrato con le uscite indipendenti e il pacchetto Ghost 1.0.0. **Nulla è stato installato o eseguito sulla VPS in questo checkpoint**; V3 resta la run dichiarata in collaudo, nessuna spesa AI è stata autorizzata o sostenuta e nessun edge è dimostrato.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** documentazione e laboratorio esclusivamente PAPER; preservare storici ed EventJournal. Un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Obiettivo direzionale: media sostenibile 200–300 USDT netti/giorno dopo costi, mai garanzia, quota obbligatoria di trade o motivo per rincorrere perdite.
- **Regola decisionale utente:** raggiunto l'obiettivo il bot può fermarsi, ridurre le size o continuare selettivamente in base a opportunità e rischio; chiamate AI solo quando utili. Monitoraggio posizioni, uscite e protezioni restano sempre indipendenti dall'AI.
- **Tre portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione; costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Nessuna verifica live VPS in questa esecuzione.
- **Evidenza dashboard puntuale:** schermate utente del 03/12/2026 08:54:17 UTC, sola lettura, mostrano base V2/attiva V3, capitale contabilizzato 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT; sei chiusure, 3 vinte/3 perse. Non certificano continuità dei servizi né redditività futura.

## Desiderato, implementato nel ramo, preparato

- **Desiderato:** Opus può proporre strategia, lato, rischio, margine/leva, numero/durata posizioni, stop, obiettivo e gestione di giornata. Il Risk Manager non amplia: verifica, riduce o rifiuta; tetti, arresti, pavimento, Guardian e uscite sono indipendenti.
- **Intelligence da notizie richiesta, non provata implementata:** usare solo notizie realmente significative come fonte opzionale per opportunità LONG/SHORT, senza farle dominare la logica, senza scansioni massive, rumore o costi non necessari.
- **Configurazione X2 approvata nel ramo, non attiva:** 5.000 USDT PAPER; richiesta stratega fino al 3%, hard cap effettivo 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta configurazione `a58c8887ee46dccceb73d25227f731228f13c9248afe6dc1a976d0a04cc05bec`.
- **Nuova run implementata nel ramo:** `new-run --profile x2-5000` archivia intatta V3 e crea X2 in pausa, mandato non approvato e budget AI assente; collega in sola lettura il journal archiviato. Rifiuta servizi attivi, run non in pausa, budget presente o posizioni aperte; non forza chiusure. `restore-run` rimette V3 senza cancellare la run corrente; su fallimento di preparazione ripristina V3.
- **Transizione preparata:** comandi `x2`, `x2 --attendi` (attesa chiusura naturale fino a 12 ore), `collaudo-x2`, `rollback-x2`. Il percorso dichiarato è Ghost facoltativo → `x2` dopo fine V3 e posizioni chiuse → `collaudo-x2` solo con autorizzazione distinta.
- **Collaudo integrato implementato nel ramo:** exchange finto, capitale 5.000, richiesta rischio 3% ridotta al cap 2%, apertura tramite canale sicuro, parziale a 1R e chiusura a 2R dal servizio indipendente; senza heartbeat uscite il runner si arresta. Non è una prova live né un edge.
- **Spesa predisposta ma non autorizzata:** 5 giorni, 5 USD totali, 1 USD/giorno, 24 chiamate/giorno; per vincolo tecnico 0,99 Claude + 0,01 DeepSeek al giorno. Crediti API non verificati, zero chiamate a pagamento in questo checkpoint.
- **Profit Guardian:** con `activation_fraction` 0,25 si arma solo a +1.250 USDT di sessione. Proposta D, non realizzata: floor adattivo da +6% del capitale, ritenzione 50–70% del massimo assicurato, senza chiusure né AI. Decisione pendente: A nessuna rete nel primo collaudo oppure D da implementare prima di `x2`.

## GitHub, rami, PR e SHA verificati

- **SuperBot-Trading `diario` prima di questo checkpoint:** HEAD `4ff9c59dbbe5db24135ecbc5568d6588cb1fe056`; fonte nuova `diario/2026-12-03_1145_x2-nuova-run-5000-collaudo-integrato.md`, blob `ca30c5445e3bd93f936a18783e0efe2b73241372`. `STATO.md` prima del presente indice: blob `34b66277301177826d50c1b67eef7a73a234cab9`.
- **SuperBot-Trading `main`:** ultimo SHA verificato `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`; non modificato qui.
- **Evolution-X `main`:** `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, invariato.
- **Evolution-X `x2/select-intelligence`:** `211c6818355e7e61732dc383bb374137002b7a30`, pubblicato; sostituisce come riferimento X2 il precedente `fc7ced6…`.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, 135 commit. Non coincide con la PR #2 storica di SuperBot-Trading.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; 36 commit/44 file. La PR dichiara test sintetici scritti, non un CI indipendente verde.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non prova backup off-host o restore VPS.

## Pacchetti e test: fonte e limiti

- **Ghost 1.0.0 preparato, non installato:** `x2-ghost-1.0.0.tar.gz`, 282 file, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`, fissato al commit `c9d3e5f99f943888013116054a98f403227b2f5d`; manifest/prova a secco dichiarati coincidenti. Nessun service/timer installato.
- **Transizione preparata:** stage `477ca650db7f1a24`, commit di rilascio `f630939237d8f3b6108fb35940ba82a181d683c6`, SHA-256 `transizione.py` `d2176c466014993f8fe71377632b3b2515ad57e96a730d972a2f9d51bfecb1fe`.
- **Test dichiarati dalla fonte 11:45:** regressione 113 file Evolution X + 62 backend; primo giro 2.985 verdi, blocco memoria poi 57 verdi file-per-file; 21 fallimenti analizzati e chiusi/ricondotti all'ambiente, con un test dashboard che resta dipendente dall'autorizzazione reale V3 e dovrebbe tornare verde a collaudo concluso. Sul commit finale: 51 verdi per collaudo/nuova run/Ghost/config e 249 verdi per transizione. **Questo checkpoint ha rieseguito 0 test** e non certifica indipendentemente tali risultati.
- **Limiti espliciti:** sonda Bitget reale gira solo dentro `x2`; se fallisce V3 resta al suo posto. Il cambio fermerebbe EVX per decine di secondi. Spazio disco dichiarato portato a 5.495 MiB, ma va ricontrollato prima di qualsiasi comando. Nessun vantaggio statistico validato.

## Evidenza dashboard PAPER del 03/12

- Chiusure visibili: XLMUSDT SHORT +89,07 `take_profit`; BTCUSDT SHORT +1,20 e NEARUSDT SHORT +10,51 `brain_close`; HYPEUSDT LONG −41,12, PEPEUSDT LONG −19,73 e APTUSDT SHORT −86,06 per stop.
- Decisioni visibili: ICPUSDT e SHIBUSDT `NO_TRADE` via `deepseek:analysis` alle 07:30 e 07:16 UTC. È evidenza puntuale dell'interfaccia, non stato live successivo.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Prova leggibilità/coerenza della copia cifrata **locale**; **non certifica** presenza, freschezza o ripristinabilità del backup sulla VPS.
- Nessuna chiave privata, passphrase, token, credenziale o dato personale è stato letto o pubblicato. Nessun controllo live VPS, deploy, merge, GitHub Action, reboot, reset, ordine o modifica operativa in questa esecuzione.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle due copie persistenti e della fonte 11:45; verifica read-only dei riferimenti GitHub/PR/branch; ricostruzione e doppio aggiornamento documentale con successiva rilettura.
- **Implementato/preparato altrove, non eseguito qui:** nuova run/restore X2 5.000, transizione e rollback, collaudo integrato, Ghost 1.0.0, feed pubblico esteso e logica adattiva.
- **Non approvato/non fatto:** installazione Ghost; scelta A/D Guardian; comando `x2`; `collaudo-x2`; spesa 5/1/24; verifica crediti API; run 5.000 attiva; extbackup installato/off-host; deploy, merge, VPS o trading reale.

## Blocker e prossime attività

1. Proprietario: decidere A (nessun floor nel primo collaudo) o D (floor adattivo da implementare prima di `x2`).
2. Autorizzazione separata per installare Ghost 1.0.0; non confondere pacchetto/prova a secco con installazione.
3. Dopo il 04/12 13:04 UTC, verificare fine V3, zero posizioni, servizi/pausa, spazio disco e sonda; solo allora eventuale autorizzazione definitiva a `x2`.
4. Autorizzazione distinta a `collaudo-x2`, tetti 5/1/24 e crediti API; nessuna spesa implicita.
5. Misurare il collaudo senza proclamare edge; preservare integralmente archive, EventJournal e learning source read-only.
6. Lasciare RC84 #80 draft ed extbackup non installato finché non arriva un via libera separato.

## Istruzioni di ripresa per un'altra AI

1. Leggere `STATO.md`, questo checkpoint, la fonte 11:45 e l'ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Considerare Falco/Toro/Brain storia comparativa; l'obiettivo attuale è un solo portafoglio PAPER adattivo con Risk Manager indipendente.
3. Distinguere sempre: desiderato → implementato nel ramo → pacchettizzato → autorizzato → installato → verificato live. Oggi X2 5.000 e Ghost sono preparati, non installati né attivi.
4. Non trasformare 200–300 netti/giorno in quota e non inferire edge dai test o dalla dashboard puntuale.
5. Non dichiarare servizi VPS, backup off-host, crediti, spesa o operatività senza verifica diretta; non esporre segreti.

