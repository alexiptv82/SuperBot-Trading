# Checkpoint verificabile SuperBot-Trading — 03/12/2026 15:49 Europe/Rome

> **Novità verificata:** pubblicato il ramo separato Evolution-X `x2/remote-ops` a `39d5e36ff56b1539a31b1a4b400de6528432cec8` con SuperBot Remote Ops 1.0.0, infrastruttura proposta per letture automatiche e modifiche soltanto dopo approvazione Telegram del proprietario. **È un pacchetto preparato: nulla installato, permessi VPS dichiarati invariati, V3/EVX non toccati e nessuna spesa API. X2 non dipende da Remote Ops.**

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun merge, deploy, GitHub Action, reboot, reset, ordine o chiamata API a pagamento eseguito da questo checkpoint.
- **Obiettivo trading:** un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia. Raggiunto il target: pausa, size ridotte o prosecuzione selettiva; uscite e protezioni sempre indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. La fonte Remote Ops dichiara V3/EVX non toccati; nessun controllo live VPS indipendente in questa esecuzione.
- **Dashboard puntuale:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## X2: decisioni, implementato e non eseguito

- **Mandato:** Opus può proporre strategia, lato, rischio, margine/leva, numero/durata posizioni, stop, obiettivo e gestione giornaliera; il Risk Manager può soltanto verificare, ridurre o rifiutare.
- **Configurazione X2 5.000 PAPER:** richiesta stratega fino al 3%, hard cap 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500.
- **Nuova run/restore:** pubblicati sul ramo `x2/select-intelligence`; preparano una run nuova in pausa preservando V3 e rifiutano condizioni non sicure/posizioni aperte. Nessun cambio run eseguito.
- **Profit Guard D:** scelta e pubblicata nel commit di rilascio `6a413742c68047882c148cb995f650057030cd64`, config `7dd5962ff08bd1e860cbd66f664fa89571de1ca2c7b7238998312408734d2d63`. Sotto +6% non interviene; poi limita solo il rischio delle nuove aperture in base al profitto assicurato. Non chiude posizioni né modifica le uscite.
- **News Intelligence:** pubblicata separatamente nel commit `08b87fdcf052b0227215f2ec2c815f473ab99840`, ma `x2_news` resta `off`, fuori dal pacchetto di rilascio; manca il servizio previsto per Ghost 1.1.0.
- **Fable:** spento come direttore API nel primo collaudo.
- **Ghost 1.0.0:** approvato dall’utente ma non installato. X2 e Ghost restano separati da Remote Ops.
- **Collaudo/budget:** progetto di 5 giorni, 5 USD complessivi, 1 USD/giorno e massimo 24 chiamate/giorno. `x2`, `collaudo-x2` e avvio della spesa richiedono autorizzazioni distinte; crediti non verificati.

## Remote Ops 1.0.0

- **Decisione utente:** opzione B, autorizzazioni tramite Telegram con infrastruttura indipendente dall’assistente; identità separate e revocabili per agenti futuri. LIVE resta esclusivamente manuale.
- **Modello pubblicato:** letture fisse e senza segreti; catalogo chiuso di operazioni; richiesta congelata con impronta esatta; approvazione monouso e a scadenza; doppia conferma per spesa e ritorni; controlli preventivi; sospensione/revoca; audit a catena; esecuzione isolata. Nessun comando arbitrario.
- **Esclusioni dichiarate:** niente trading LIVE, chiavi exchange, credenziali, modifiche al sistema Remote Ops, comandi liberi o cancellazioni. Non riportare nel checkpoint dettagli utili all’accesso VPS.
- **Pacchetto preparato, non installato:** `remote-ops-1.0.0.tar.gz`, SHA-256 `662e788a62919217223e7eb974b1974eae9e5d6927e4069c95a42dbfefef77cb`. Richiede ancora creazione del bot dedicato e un intervento manuale del proprietario; nessun token è stato letto o salvato qui.
- **Indipendenza:** la transizione X2 può essere eseguita manualmente se Remote Ops non è pronto; Remote Ops non è prerequisito di X2.
- **Rischio residuo dichiarato:** approvare un pacchetto significa autorizzare codice con privilegi elevati; impronta, catalogo, doppia conferma e sandbox riducono ma non eliminano il rischio. Nessuna installazione è autorizzata implicitamente da questo checkpoint.

## GitHub, PR e SHA verificati

- **SuperBot-Trading `diario` prima di questo checkpoint:** HEAD `041353153e1eb0388bc10bb6cb79ed994746f238`; fonte `diario/2026-12-03_1525_remote-ops-telegram.md`, blob `dde7490a1ffeba34861893103d766ee280eb50f3`; `STATO.md` blob `49de29f54e6336bdacf821885fa9044220e89f11`.
- **Evolution-X `main`:** `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, base dichiarata e invariata.
- **Evolution-X `x2/select-intelligence`:** `08b87fdcf052b0227215f2ec2c815f473ab99840`; release D `6a413742c68047882c148cb995f650057030cd64`.
- **Evolution-X `x2/remote-ops`:** `39d5e36ff56b1539a31b1a4b400de6528432cec8`; ramo separato da X2 operativo.
- **Evolution-X PR #2:** open, draft, non merged; head `work/ex02-isolation-shield`, base `main`, 135 commit/574 file; invariata.
- **RC84 PR #80:** open, draft, non merged; head verificato `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; 36 commit/44 file. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non certifica backup off-host o restore VPS.

## Pacchetti e test: fonti e limiti

- **Remote Ops:** 31 test dichiarati verdi, inclusa catena Telegram simulata, rifiuto di decisioni non abbinate/scadute/riusate o alterate, doppia conferma, catalogo, caselle ostili, sospensione/revoca, controlli preventivi, isolamento, segreti nei log e audit. Validazioni statiche del sistema dichiarate superate. Questo checkpoint ha rieseguito **0 test**.
- **X2 release:** fonte precedente: 3.316 verdi su 113 file Evolution X + 62 backend; transizione 249/249; stage `4b3786ca4b0a90a2`, commit ricostruito `fb505dc7c7e92ff9930c695830ba859655f5d26b`, SHA-256 transizione `37e53b898109ca6733e180ae20d11cb2444bfde200c57b0c113f00c833ce18fe`.
- **Ghost:** `x2-ghost-1.0.0`, 282 file, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`; approvato, non installato.
- **News:** conteggi discordanti preservati: commit `08b87fd` dichiara 23+7; diario 14:16 dichiara 18+8 e gruppo 125. Non riconciliare senza log indipendenti.
- Nessun test dimostra profitto o edge; nessun test o installazione è stato eseguito da questo checkpoint.

## Sicurezza, chiavi e backup

- Sul PC è stata verificata la copia cifrata della chiave age: output PowerShell esatto **`ESITO: VERIFICA OK`**; la chiave pubblica derivata coincide con quella attesa. Prova la copia cifrata **locale**, non la presenza, freschezza o ripristinabilità del backup sulla VPS.
- Nessuna chiave privata, passphrase, token, credenziale, identificativo Telegram o dato d’accesso è stato letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle copie, verifica di branch/commit/PR, consolidamento della fonte 15:25 e doppio aggiornamento documentale.
- **Pubblicato, non installato:** Remote Ops 1.0.0; release D; News Intelligence spenta; nuova run/restore; transizione; collaudo integrato; Ghost 1.0.0.
- **Approvato ma non eseguito:** installazione Ghost 1.0.0.
- **Da decidere/eseguire separatamente:** creazione bot dedicato e installazione Remote Ops; `x2`; `collaudo-x2`; spesa; attivazione News/Ghost 1.1.0.
- **Non fatto:** Remote Ops attivo; accesso ChatGPT/Codex alla VPS; X2 avviato; extbackup installato/off-host; merge/deploy/VPS/ordini.

## Blocker e prossime attività

1. Review indipendente del ramo `x2/remote-ops`, delle esclusioni e del rischio root prima di qualsiasi installazione.
2. Se approvato: creare il bot dedicato e completare manualmente l’installazione/prova senza esporre token; verificare letture, approvazione, revoca e audit.
3. Non aspettare Remote Ops se ostacola la tempistica X2: mantenere disponibile la procedura manuale.
4. Dopo il 04/12 13:04 UTC: verificare fine V3, zero posizioni, pausa/servizi e preflight; solo allora eventuale autorizzazione distinta a `x2`.
5. Autorizzazione separata per `collaudo-x2` e spesa 5/1/24; verificare crediti API prima dell’avvio.
6. Tenere News off finché Ghost 1.1.0 e criteri di collaudo non sono pronti; lasciare RC84 #80 draft ed extbackup non installato salvo via libera distinto.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, le fonti 15:25/14:16 e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. X2 remoto resta `08b87fd…`; release candidata `6a413742…`; Remote Ops è un ramo distinto `39d5e36…`, non installato e non prerequisito.
3. Distinguere pubblicato da installato: D/News/Remote Ops/Ghost sono codice o pacchetti pubblicati; nessuno di questi risulta installato/attivo.
4. Non assumere che Claude, ChatGPT o Codex abbiano accesso operativo alla VPS. L’accesso futuro richiede identità e autorizzazioni separate, non presenti qui.
5. Falco/Toro/Brain sono storia comparativa; architettura corrente: un solo portafoglio PAPER adattivo con Risk Manager indipendente.
6. Non inferire stato VPS, backup off-host, crediti, spesa o edge da diario/test; non esporre segreti.

