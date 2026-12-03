# Checkpoint verificabile SuperBot-Trading — 03/12/2026 14:50 Europe/Rome

> **Novità verificata sul remoto:** il ramo Evolution-X `x2/select-intelligence` è ora a `08b87fdcf052b0227215f2ec2c815f473ab99840`. La rete profitti D è inclusa nel commit di rilascio `6a413742c68047882c148cb995f650057030cd64`; News & Event Opportunity Intelligence è pubblicata nel commit successivo `08b87fd…`, ma resta predefinita `off` e fuori dal pacchetto di rilascio. **Nulla risulta installato o avviato sulla VPS, nessuna spesa AI e nessun edge validato.**

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun merge, deploy, GitHub Action, reboot, reset, ordine o chiamata API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia. Raggiunto il target: pausa, size ridotte o prosecuzione selettiva; uscite e protezioni sempre indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono dati comparativi, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. La fonte 14:16 dichiara V3 invariata; nessun controllo live VPS indipendente in questa esecuzione.
- **Dashboard puntuale:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e stato desiderato/implementato

- **Mandato:** Opus può proporre strategia, lato, rischio, margine/leva, numero/durata posizioni, stop, obiettivo e gestione giornaliera; il Risk Manager può soltanto verificare, ridurre o rifiutare.
- **Configurazione X2 5.000 PAPER:** richiesta stratega fino al 3%, hard cap 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500.
- **Nuova run/restore:** implementati sul ramo; `new-run --profile x2-5000` archivia V3 intatta e crea X2 in pausa, senza budget o mandato, rifiutando servizi attivi, run non in pausa, budget o posizioni aperte. `restore-run` ripristina V3 senza cancellare la run corrente.
- **Opzione D scelta e pubblicata:** chiave `x2_profit_guard` in modalità `rete`, attiva nella configurazione X2 con nuova impronta `7dd5962ff08bd1e860cbd66f664fa89571de1ca2c7b7238998312408734d2d63`. Sotto +6% non interviene; poi trattiene 50–70% del massimo del profitto assicurato. Limita soltanto il rischio delle nuove aperture, non chiude posizioni e non modifica le uscite. Stato aggiornato a ogni giro, journalizzato e ripreso al riavvio.
- **Ghost 1.0.0 approvato dall’utente, non installato:** conversazione accessibile e diario concordano che l’utente del servizio non esiste ancora. Il comando resta da eseguire; l’approvazione non prova installazione.
- **Fable:** decisione utente di tenerlo spento come direttore API nel primo collaudo; potrà essere attivato con nuova versione di strategia, senza cambiare run.
- **News Intelligence:** capacità permanente richiesta e pubblicata separatamente, ma `x2_news` resta predefinita `off`, fuori dal pacchetto. Nessuna dipendenza: file assente/vecchio/rotto = trading invariato.
- **Collaudo/budget confermato come progetto:** 5 giorni, 5 USD complessivi, 1 USD/giorno, massimo 24 chiamate/giorno; installazione X2 e avvio della spesa richiedono autorizzazioni separate. Crediti API non verificati e nessuna spesa in questa esecuzione.

## News & Event Opportunity Intelligence

- Fonti gratuite dichiarate/verificate dalla fonte: Fed, BCE, BIS, SEC, CFTC, NIST, CISA, Bitget, CoinDesk, Cointelegraph, The Block, Decrypt, Hacker News e calendario BLS; selezione deterministica senza AI con deduplica, credibilità, conferme/smentite e importanza.
- Un evento nuovo, alto e recente può giustificare una sola analisi, mai un’apertura obbligata; minimo 30 minuti fra analisi, massimo quattro al giorno e sempre dentro Credit Guardian e tetti X2.
- Memoria prevista nel journal: `x2_news`, `x2_news_reaction` a 1/4/24 ore e collegamento fra lettura, decisione e aperture.
- Raccolta laboratorio riferita: 14/14 fonti, 285 voci → 86 eventi → 2 pubblicati, file 1,9 KB; nessuna spesa. Non equivale a servizio installato.
- **Non completato:** servizio/timer del raccoglitore, previsto per Ghost 1.1.0; risultato economico collegato a ogni riga; confronto appaiato col Ghost. `x2_news` resta spento.

## GitHub, PR e SHA verificati

- **SuperBot-Trading `diario` prima di questo checkpoint:** HEAD `510f9b4b22f4053eebd0a73c9a023317a67cc3bc`; fonte `diario/2026-12-03_1416_x2-rete-profitti-d-news-intelligence.md`, blob `019590e9b61d0a3aafec68ad25f0f1b3b2413ae3`; `STATO.md` blob `9ad2d28dead77d9aa2477f1602be01b3cdffe078`.
- **Evolution-X `main`:** ultimo riferimento verificato `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, dichiarato non toccato.
- **Evolution-X `x2/select-intelligence`:** `08b87fdcf052b0227215f2ec2c815f473ab99840`; commit D `6a413742c68047882c148cb995f650057030cd64`.
- **Evolution-X PR #2:** open, draft, non merged; head `work/ex02-isolation-shield`, base `main`, 135 commit/574 file; invariata.
- **RC84 PR #80:** open, draft, non merged; head verificato `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; 36 commit/44 file. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non certifica backup off-host o restore VPS.

## Pacchetti e test: fonti e limiti

- **Pacchetto transizione:** stage `4b3786ca4b0a90a2`, commit ricostruito `fb505dc7c7e92ff9930c695830ba859655f5d26b`, SHA-256 `transizione.py` `37e53b898109ca6733e180ae20d11cb2444bfde200c57b0c113f00c833ce18fe`.
- **Ghost invariato:** `x2-ghost-1.0.0`, 282 file, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`, fissato a `c9d3e5f99f943888013116054a98f403227b2f5d`; approvato, non installato.
- **Regressione rilascio riferita dalla fonte 14:16:** 3.316 verdi su 113 file Evolution X + 62 backend; transizione 249/249. Restano due rossi dichiarati non attribuiti a X2: dashboard dipendente dall’autorizzazione V3 e un test supervisor temporale intermittente (verde in due esecuzioni su tre); quattro errori pytest temporanei spariti al rerun. Questo checkpoint ha rieseguito **0 test** e non certifica i log.
- **Discrepanza test News da preservare:** il messaggio del commit `08b87fd` dichiara 23 modulo/raccoglitore + 7 integrazione; il diario 14:16 dichiara 18 + 8 e 125 verdi nel gruppo X2/strategia/collaudo. Non sommare né scegliere un conteggio senza log indipendenti.
- Nessun dato di test dimostra profitto o edge; la disponibilità tempestiva di una notizia non dimostra che sarebbe nato un trade profittevole.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Prova la copia cifrata **locale**, non la presenza, freschezza o ripristinabilità del backup sulla VPS.
- Nessuna chiave privata, passphrase, token, credenziale o dato d’accesso è stato letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle copie, verifica di branch/commit/PR, consolidamento della fonte 14:16 e doppio aggiornamento documentale.
- **Pubblicato, non installato:** release D, News Intelligence spenta, nuova run/restore, transizione, collaudo integrato e Ghost 1.0.0.
- **Approvato ma non eseguito:** installazione Ghost 1.0.0.
- **Non approvato/non fatto:** comando `x2`; `collaudo-x2`; avvio spesa; attivazione `x2_news`; Ghost 1.1.0; run X2 attiva; extbackup installato/off-host; merge/deploy/VPS/ordini.

## Blocker e prossime attività

1. Eseguire Ghost 1.0.0 soltanto tramite la procedura approvata; verificarne installazione e servizio senza assumere esito dal comando.
2. Dopo il 04/12 13:04 UTC: verificare fine V3, zero posizioni, pausa/servizi e preflight; solo allora eventuale autorizzazione distinta a `x2`.
3. Autorizzazione separata per `collaudo-x2` e spesa 5/1/24; verificare crediti API prima dell’avvio.
4. Tenere `x2_news=off` finché Ghost 1.1.0, servizio raccoglitore e criteri di collaudo non sono pronti; riconciliare i conteggi test con i log.
5. Misurare senza proclamare edge; preservare archive, EventJournal e learning source read-only.
6. Lasciare RC84 #80 draft ed extbackup non installato salvo via libera distinto.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, la fonte 14:16 e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Usare `08b87fdcf052…` come ultimo X2 remoto; release operativa candidata `6a413742c680…`, con News successiva ma spenta/fuori pacchetto.
3. Distinguere pubblicato da installato: D è pubblicata; Ghost è approvato ma non installato; X2 non è avviato; News è pubblicata ma spenta.
4. Falco/Toro/Brain sono storia comparativa; l’architettura attuale è un solo portafoglio PAPER adattivo con Risk Manager indipendente.
5. Non inferire stato VPS, backup off-host, crediti, spesa o edge da diario, test o schermate; non esporre segreti.

