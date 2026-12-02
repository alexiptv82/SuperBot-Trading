# Checkpoint verificabile SuperBot-Trading — 02/12/2026 09:47 Europe/Rome

## Esito e perimetro

Checkpoint di sola documentazione. Novità materiale: alle 09:19 circa Europe/Rome il proprietario ha segnalato di ricevere ancora messaggi Telegram intermittenti e ha chiesto se integrarli nel lavoro V3. È una **segnalazione utente verificata come messaggio**, non una diagnosi tecnica: contenuto esatto, timestamp dei singoli avvisi, origine e correlazione con servizi/eventi non sono disponibili in questa esecuzione.

Nessuna modifica a codice operativo, VPS, servizi, strategie installate, GitHub Actions, ordini o configurazioni; nessun merge/deploy. PAPER esclusivo, storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, ramo extbackup, PR #80, Library v182 e conversazioni recenti effettivamente accessibili. Nessun controllo live VPS/exchange; nessun segreto letto o pubblicato.

## Stato consolidato

### Obiettivo e portafogli PAPER

- Obiettivo: laboratorio PAPER completo, verificabile e capace di generare apprendimento reale, senza confondere il PAPER con autorizzazioni LIVE e senza cancellare storico/EventJournal.
- **Falco/Hawk + Toro/Bull:** le 93 golden sono 93 posizioni, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge specifico del regime, non stabile.
- **Brain:** Brain V3 storico: 98 operazioni, lordo +658 USDT, commissioni 857, netto −199; non coincide con le 93 golden. Audit V2 corretto: 67 decisioni = 57 astensioni native + 5 OPEN rifiutate + 5 `ai_unavailable`.
- Prima operazione riferita in perdita: simbolo/PnL/causa e sequenza EventJournal ancora non ricostruiti.

### Desiderato/approvato vs implementato

- Il proprietario approva una direzione di test PAPER completa e meno frenata, con perdite virtuali e costi AI ragionevoli/giustificati accettabili.
- Direzione V3 approvata per progettazione e test PAPER: 27 mercati, scanner 15 min, 10 slot, leva PAPER 15–50× nei limiti di margine, DeepSeek High con timeout proposto di 90 s, stop circa 1,2×ATR, target 1,8–2 R, RSI contestuale, contrarian, selettività per esposizione, interruttore di regime/Ghost e rischio massimo già autorizzato 4,3%.
- Questi parametri **non risultano implementati, installati o attivati**. Prima di ogni modifica operativa servono specifica, test/rollback e autorizzazione separata.
- Configurazione V2 documentata: capitale virtuale 2.000 USDT, 27 strumenti, 10 slot, rischio 4,3% per posizione/12% aggregato, leva 15–50×, margine ≤400/55%, Risk Manager/Guardians e uscite indipendenti.
- Protezioni da preservare: PAPER-only, no DCA, nessuno stop sotto i costi minimi, limiti leva/margine, rollback, nessun reset/cancellazione di storico o EventJournal.

## Avvisi Telegram: stato della prova

- **Nuovo fatto:** l’utente riferisce che gli avvisi intermittenti continuano.
- **Storico verificato:** E8/Observer aveva prodotto falsi allarmi durante letture concorrenti; nel periodo allora analizzato gli avvisi non avevano impedito le aperture. Questo non prova che i messaggi attuali abbiano la stessa causa.
- **Non verificato ora:** testo/codice degli avvisi, frequenza, servizio emittente, eventuale stato degradato, riavvio, perdita di heartbeat o impatto sulle aperture.
- **Decisione prudente:** non ignorare e non dichiarare guasto. Inserire la diagnosi nella specifica V3; prossimo controllo solo lettura con timestamp/testo del messaggio e correlazione con Observer, uscite, runner ed EventJournal.

## Branch, PR, backup e chiavi

- `diario` prima di questo checkpoint: `884fa4145825943efd2e4afe196efa4ff2ec7290`, tree `d5f119df409ebf5860b2fcb746e69253fc6bb1f4`; `STATO.md` blob `cc520aa374340514e2b1726e8f11dfc6186d6cf8`.
- RC84 PR #80: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Il testo PR stesso dichiara test sintetici scritti ma non eseguiti indipendentemente; non attribuire PASS non provati.
- Extbackup: `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- Chiave `age`: verifica PowerShell sul PC con output esatto `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova solo la copia cifrata locale sul PC, non certifica backup VPS/off-host.
- Stato live dei servizi/VPS non verificato in questa esecuzione.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** analisi delle 93 golden, correzione audit, direzione PAPER completa, nuova segnalazione Telegram.
- **Preparato/non eseguito:** proposta V3, ricostruzione sola lettura della prima operazione, extbackup.
- **Non approvato/fuori perimetro:** LIVE, merge RC84, deploy, Actions, VPS/reboot/reset, installazione extbackup, ordini, cancellazioni o spese non giustificate.

## Blocker e prossime attività

1. Raccogliere in sola lettura testo e timestamp dei nuovi Telegram e correlarli con Observer/uscite/runner/EventJournal; non assumere E8.
2. Ricostruire la prima operazione dall’EventJournal.
3. Produrre matrice V3 desiderato/implementato e specifica PAPER con costi, fallback AI, regime, stop/target, contrarian, test e rollback.
4. Replay deterministico + Shadow con commissioni/slippage e validazione fuori campione.
5. Nessuna installazione/modifica operativa senza autorizzazione separata; nessun LIVE.

## Istruzioni di ripresa

Leggere `STATO.md`, questo checkpoint e Library v183 o successiva. Distinguere sempre segnalazione utente, prova tecnica e stato live. Non dire che gli avvisi sono innocui o bloccanti finché non sono correlati. Verificare SHA/PR; preservare storico/EventJournal; non eseguire merge, deploy, VPS, ordini o reset senza autorizzazione specifica.

