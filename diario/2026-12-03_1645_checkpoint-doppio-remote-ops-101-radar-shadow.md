# Checkpoint verificabile SuperBot-Trading — 03/12/2026 16:45 Europe/Rome

> **Novità verificate:** Remote Ops è avanzato alla versione 1.0.1 sul ramo separato `x2/remote-ops` e X2 contiene un primo radar opportunità in sola osservazione. Entrambi sono **pubblicati ma non installati né attivi**; nessuna modifica VPS, avvio X2, spesa API, merge o ordine è provata. Una revisione accessibile mantiene Remote Ops 1.0.1 in **NO-GO installazione** finché non viene risolta e riprovata la compatibilità fra sandbox e transizione X2.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica di codice operativo, deploy, GitHub Action, reboot, reset, ordine o chiamata API a pagamento eseguita da questo checkpoint.
- **Obiettivo trading:** un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia. Raggiunto il target: pausa, size ridotte o prosecuzione selettiva; uscite e protezioni sempre indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Le fonti nuove dichiarano V3 invariata; nessun controllo live VPS indipendente in questa esecuzione.
- **Dashboard puntuale:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## X2: desiderato, implementato e non eseguito

- **Mandato:** Opus può proporre strategia, lato, rischio, margine/leva, numero/durata posizioni, stop, obiettivo e gestione giornaliera; il Risk Manager può soltanto verificare, ridurre o rifiutare.
- **Configurazione X2 5.000 PAPER:** richiesta stratega fino al 3%, hard cap 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500.
- **Nuova run/restore:** pubblicati sul ramo `x2/select-intelligence`; preparano una run nuova in pausa preservando V3 e rifiutano condizioni non sicure o posizioni aperte. Nessun cambio run eseguito.
- **Profit Guard D:** scelta e pubblicata nel rilascio `6a413742c68047882c148cb995f650057030cd64`, config `7dd5962ff08bd1e860cbd66f664fa89571de1ca2c7b7238998312408734d2d63`. Sotto +6% non interviene; poi limita solo il rischio delle nuove aperture in base al profitto assicurato. Non chiude posizioni né modifica le uscite.
- **News Intelligence:** pubblicata separatamente, ma `x2_news` resta `off`, fuori dal pacchetto di rilascio; manca il servizio previsto per Ghost 1.1.0.
- **Dynamic Opportunity Intelligence:** preferenza utente di conservare le capacità V3 sui mercati esterni e valutare DeepSeek come esploratore selettivo, senza buttare il lavoro V3. Passo 1 pubblicato nel commit `24b21e490c92a48f73ba9c2d20e4311e7cfb45eb`: `x2_radar` predefinito `off`, modalità `shadow`, scanner V3 sui mercati fuori dall’universo X2, ipotesi/esiti netti dei costi nel journal. Nessuna AI, apertura o spesa; errore isolato dal giro X2. Fuori dal rilascio `6a41374`.
- **Fable:** spento come direttore API nel primo collaudo. **Ghost 1.0.0:** approvato ma non installato.
- **Collaudo/budget:** progetto di 5 giorni, 5 USD complessivi, 1 USD/giorno e massimo 24 chiamate/giorno. `x2`, `collaudo-x2` e avvio della spesa richiedono autorizzazioni distinte; crediti non verificati.

## Remote Ops 1.0.1

- **Decisione utente:** opzione B, autorizzazioni Telegram indipendenti dall’assistente, identità separate e revocabili; LIVE resta manuale. Il bot dedicato risulta creato dall’utente e il token è in suo possesso; nessun token è stato letto, copiato o salvato qui.
- **Pubblicato:** ramo `x2/remote-ops` @ `b601bf8adf2e72a20b4236035df8553aaf5fe285`; pacchetto `remote-ops-1.0.1.tar.gz`, SHA-256 `c8a5685b42f0c84a047b4f46a58ea3da4054dc6d28ec52569996aedbea0c8cac`. La 1.0.0 resta archiviata e non va installata.
- **Correzioni dichiarate:** scadenza verificata all’avvio; provenienza dal repository ufficiale tramite identità root di sola lettura; cartella nuova ed esatta per richiesta; rimozione Ghost tramite pacchetto; installatore riuscito solo dopo due prove; revoca fail-closed; blocchi concorrenti, tetto 512 MB e pulizia dei pacchetti conclusi.
- **Artefatti di provenienza:** ramo `x2/rilasci` @ `7e789e5bd3e0ba2f4d82a99172e50d80d079b2ee`, con transizione stage `4b3786ca4b0a90a2` e Ghost 1.0.0 già collaudati; non equivale a installazione.
- **Rischio e blocker:** l’isolamento è dichiarato non assoluto. Una revisione recente accessibile segnala ancora possibile incompatibilità tra `ProtectHome=read-only` e scritture richieste dalla transizione X2, oltre alla necessità di provare provenienza, archivio Ghost, precheck PAPER, rollback e installazione reale. Fino a chiusura con evidenza, Remote Ops 1.0.1 resta **NO-GO installazione**; il percorso manuale X2 rimane disponibile.
- **Indipendenza:** Remote Ops non è prerequisito di X2. Non assumere accesso operativo alla VPS per Claude, ChatGPT o Codex.

## GitHub, PR e SHA verificati

- **SuperBot-Trading `diario`:** dopo il checkpoint 15:49 risultano due commit documentali aggiuntivi; `STATO.md` blob `272c49f1d2391bfd7189c3c17699053cb8834fde`. Fonti: `diario/2026-12-03_1640_remote-ops-1-0-1.md` blob `5ad5cdb4813c6b5d637c3c0f91053586a77bc207`; `diario/2026-12-03_1715_x2-dynamic-opportunity-radar.md` blob `1f414161a1f573f763301869f7a231b8f5167d53`.
- **Incongruenza temporale:** la seconda fonte è etichettata “17:15 Europe/Rome”, futura rispetto a questo checkpoint delle 16:45. Il relativo commit GitHub è verificato alle 15:06:55 UTC (16:06:55 Europe/Rome); il contenuto è acquisito, ma l’ora 17:15 non è trattata come prova cronologica o stato live.
- **Evolution-X `main`:** ultimo riferimento verificato `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, dichiarato non toccato.
- **Evolution-X `x2/select-intelligence`:** `24b21e490c92a48f73ba9c2d20e4311e7cfb45eb`; rilascio iniziale D resta `6a413742c68047882c148cb995f650057030cd64`.
- **Evolution-X `x2/remote-ops`:** `b601bf8adf2e72a20b4236035df8553aaf5fe285`; **`x2/rilasci`:** `7e789e5bd3e0ba2f4d82a99172e50d80d079b2ee`.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`. Nessuna adozione implicita dei cambi fuori scope.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` verificato identico a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non certifica backup off-host o restore VPS.

## Test: fonti e limiti

- **Remote Ops 1.0.1:** commit e diario dichiarano 40 test verdi, inclusi 9 nuovi per le sei correzioni, concorrenza e validazioni statiche. Questo checkpoint ha rieseguito **0 test** e non ha provato la VPS.
- **Radar X2:** fonte dichiara 7 test modulo + 1 runner reale; insieme X2/V3 101 verdi. Zero test rieseguiti qui; non prova edge.
- **X2 release precedente:** fonte: 3.316 verdi su 113 file Evolution X + 62 backend; transizione 249/249; stage `4b3786ca4b0a90a2`, commit ricostruito `fb505dc7c7e92ff9930c695830ba859655f5d26b`, SHA-256 transizione `37e53b898109ca6733e180ae20d11cb2444bfde200c57b0c113f00c833ce18fe`.
- **Ghost:** `x2-ghost-1.0.0`, 282 file, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`; approvato, non installato.
- **News:** conteggi discordanti preservati: commit `08b87fd` dichiara 23+7; diario 14:16 dichiara 18+8 e gruppo 125. Non riconciliare senza log indipendenti.
- Nessun test dimostra profitto o edge; nessuna installazione o attivazione è stata eseguita da questo checkpoint.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Prova la copia cifrata **locale**, non la presenza, freschezza o ripristinabilità del backup sulla VPS.
- Nessuna chiave privata, passphrase, token, credenziale, identificativo Telegram o dettaglio utile all’accesso VPS è stato letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle copie, verifica di fonti/commit/PR/branch, consolidamento delle novità e doppio aggiornamento documentale.
- **Pubblicato, non installato:** Remote Ops 1.0.1; radar X2 spento; release D; News spenta; nuova run/restore; transizione; collaudo integrato; Ghost 1.0.0.
- **Approvato ma non eseguito:** installazione Ghost 1.0.0.
- **Da decidere o riprovare separatamente:** correzione/revisione Remote Ops; installazione Remote Ops; attivazione `x2_radar=shadow`; passi DeepSeek/Opus; `x2`; `collaudo-x2`; spesa; News/Ghost 1.1.0.
- **Non fatto:** Remote Ops attivo; accesso agenti alla VPS; X2 o radar avviati; extbackup installato/off-host; merge, deploy, VPS, ordini o spesa.

## Blocker e prossime attività

1. Non installare Remote Ops 1.0.1 finché la compatibilità sandbox/transizione e gli altri punti NO-GO non sono corretti e provati con evidenze riproducibili.
2. Conservare il percorso manuale per la transizione X2; Remote Ops non deve bloccarla.
3. Tenere `x2_radar=off` nel rilascio iniziale. Prima dell’eventuale shadow definire criteri, dati e confronto; nessuna chiamata DeepSeek/Opus extra senza autorizzazione di budget.
4. Dopo il 04/12 13:04 UTC verificare fine V3, zero posizioni, pausa/servizi e risultati veri per setup/mercato/costi; solo allora eventuale autorizzazione distinta a `x2`.
5. Autorizzazione separata per `collaudo-x2` e spesa 5/1/24; verificare crediti API prima dell’avvio.
6. Tenere News off finché Ghost 1.1.0 e criteri di collaudo non sono pronti; lasciare RC84 #80 draft ed extbackup non installato salvo via libera distinto.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, le fonti 16:40/17:15 e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti e annotare l’incongruenza oraria della fonte radar.
2. X2 remoto è `24b21e4…`, ma il rilascio iniziale resta `6a41374…`; radar, News e Remote Ops sono fuori rilascio e spenti/non installati.
3. Remote Ops 1.0.1 è `b601bf8…`, pacchetto preparato e non installato; mantenerlo NO-GO finché i blocker della revisione non sono chiusi.
4. Distinguere pubblicato da installato/attivo e test dichiarati da test rieseguiti. Non inferire VPS, backup off-host, crediti, spesa o edge.
5. Falco/Toro/Brain sono storia comparativa; architettura corrente: un solo portafoglio PAPER adattivo con Risk Manager indipendente.
6. Non esporre segreti e non trasformare la creazione del bot Telegram in prova di installazione o accesso operativo.
