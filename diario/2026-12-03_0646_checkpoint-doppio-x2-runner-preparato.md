# Checkpoint verificabile SuperBot-Trading — 03/12/2026 06:46 Europe/Rome

> Novità consolidata: dopo il checkpoint delle 05:52, il ramo ufficiale `x2/select-intelligence` di SuperBot-Evolution-X è avanzato a `ba64d546acf8947970a37727f8376e4fa13c201f`. La fonte append-only delle 06:45 documenta l'integrazione **preparata nel codice** del modo X2 nel runner, la dashboard, i limiti dello stratega Opus, la pulizia del laboratorio locale e una procedura di attivazione Ghost provata a secco. **Nulla di questo risulta installato o attivato**; V3 PAPER è dichiarata invariata, nessuna spesa AI è provata e nessun edge è validato.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** documentazione e laboratorio esclusivamente PAPER; preservare storici ed EventJournal. Obiettivo utente: migliorare e valorizzare il bot massimizzando il rendimento netto sostenibile per unità di rischio. Coprire Claude Max non è un obiettivo di trading.
- **Tre portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **Desiderato dall'utente:** bot più offensivo ma non iperattivo; nessuna quota di trade, martingala o filtri ridondanti; confronto PAPER tra profili; esclusione meme coin e riduzione a circa 10 strumenti soltanto dopo analisi fuori campione riproducibile. Per X2, la fonte delle 06:45 registra: ramo unico; Ghost in parallelo; Opus Hybrid candidato principale; confronto con Fable, quantitativo e DeepSeek; rollback senza reset.
- **Implementato/preparato, non installato:** sul ramo X2 è descritto il modo `brain_unico.evolution.mode="x2"`, con candidati S1–S7, ripristino/apprendimento da EventJournal, quote di rischio del profilo, una chiamata Opus per giro soggetta a tetti e Credit Guardian, dashboard e procedura unica Ghost/raccoglitore. Il runner usa ingressi a mercato. Queste modifiche sono nel repository di laboratorio e non provano configurazione o attività sulla VPS.
- **Profili di rischio testati, non operativi:** la fonte dichiara che un runner con exchange fittizio apre entro Selettivo 1,5% e Offensivo con Opus entro 4,3%. Non risultano valori installati sui tre portafogli, né autorizzazione a un nuovo run.
- **V3 PAPER, ultimo stato disponibile:** stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, finestra dichiarata fino al 04/12/2026 13:04:52 UTC. PEPE chiusa −19,73 USDT; BTC SHORT/HYPE LONG erano riferite aperte ma non riconfermate. Tre aperture con `claude_missing_v3_half_risk`; degrado E8 di circa due minuti recuperato, causa ignota. Nessuna verifica live in questa esecuzione.

## Repository, rami e PR verificati

- **SuperBot-Trading `diario`:** novità sorgente al commit `28d139f4cd4dce1df9adc785dbc7df22db297a99` del 03/12/2026 05:44:25 UTC; aggiunge `diario/2026-12-03_0645_x2-integrazione-runner-pulizia-attivazione.md` (blob `0fa5afea7330cfa0080f3458588169086e934f6e`) e aggiorna `STATO.md` (blob prima di questo checkpoint `3c37d51a040fd9a62f2cac1d84289560f398a6d8`).
- **Evolution-X `main`:** verificato invariato a `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Evolution-X `x2/select-intelligence`:** verificato a `ba64d546acf8947970a37727f8376e4fa13c201f`; commit finale osservato: prova di parità live/ricerca. Il precedente checkpoint era a `5591c00eb35278755aab5995dfc3abe94dbdef10`.
- **Evolution-X PR #2:** verificata open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, 135 commit. La PR non contiene il ramo X2 e non va confusa con esso.
- **RC84 PR #80:** verificata open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; test sintetici dichiarati scritti ma non eseguiti indipendentemente secondo la PR.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` verificato invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`. È preparato/testato offline ma **non installato**; non prova un backup off-host o un restore.

## Test e risultati, con fonte

- Il diario delle 06:45 dichiara **385 test verdi** per X2, motore, V3, runner, dashboard e installatore. Questo checkpoint ha eseguito **0 test**: il numero è riportato come dichiarazione della fonte, non come riesecuzione indipendente.
- Il commit X2 `ba64d546...` contiene la prova M3 su dati veri 15–18/09/2026, 10 mercati e 289 giri: 205/205 candidati identici e 544 esiti conclusi identici tra motore live e pipeline di ricerca; il commit è stato ispezionato, ma la prova non è stata rilanciata qui.
- La precedente prova M2 resta: 934 candidati identici e 2.782 esiti conclusi invariati tra due tagli temporali, secondo la fonte già consolidata.
- E28, leva dinamica, è **esclusa**: R netto per candidato −0,046/−0,016/−0,014 e portafoglio −0,089/−0,088/−0,098 R per operazione nelle tre varianti riportate. Stop più larghi riducono il peso dei costi ma non creano vantaggio.
- Nessun edge X2 è validato. Il precedente adattivo resta negativo (−0,053 R/−1.798 USDT, zero strategie validate); il Ghost prospettico misura in avanti e non cancella tale esito.

## Servizi, Ghost, backup e chiavi

- **Ghost:** regole congelate al commit `5f497abf36162e8a2cbe247e6b74ccbd373eb599`, T0 preregistrato 03/12/2026 06:00 UTC; minimo 60 giorni e 200 candidati; R netto medio ≥ +0,10; t robusto ≥3 per strategia o ≥2,5 per portafoglio; ogni blocco completo di 30 giorni positivo; media ≤0 = esclusione.
- **Attivazione Ghost:** `x2_ghost_install.py` è descritta come procedura unica con blocco esplicito di installazione. La fonte delle 06:45 riferisce una prova a secco sulla VPS e misura 7 s/76 MB, ma questa esecuzione non ha accesso live alla VPS e non certifica quei valori. **Nessun service/timer risulta installato.** La prima esecuzione sui dati successivi al confine è indicata per le 06:20 UTC, ancora futura al momento di questo checkpoint (05:46 UTC); non esiste quindi alcun risultato prospettico verificato qui.
- **VPS e servizi:** nessuna verifica live eseguita; non inferire stato corrente da rapporti precedenti. La fonte dichiara V3 invariata e unità non toccate, ma ciò resta attribuito al resoconto delle 06:45.
- **Pulizia laboratorio:** la fonte documenta la rimozione autorizzata di due riferimenti locali indesiderati e 77 oggetti, repository da 335 a 12 MB, `fsck` pulito. È una pulizia locale del laboratorio, non una modifica dei remoti né della VPS.
- **Deploy key:** dedicata e con scrittura registrata dal proprietario; autenticazione e push su ramo nuovo risultano verificati. Nessun materiale, impronta, passphrase o segreto è registrato qui. La protezione di `main` non è verificata; nessuna scrittura su `main` è stata tentata.
- **Chiave age sul PC:** la verifica PowerShell ha restituito esattamente `ESITO: VERIFICA OK`; la chiave pubblica derivata dalla copia privata cifrata coincide con quella attesa. Prova integrità/decrittabilità della copia locale sul PC; **non certifica** la presenza, cifratura, raggiungibilità o ripristinabilità del backup sulla VPS o off-host.

## Decisioni e autorizzazioni

- Preparato un primo collaudo API indicato da 5 USD e un budget indicativo di 50 USD; **nessuna spesa eseguita o provata** e nessuna autorizzazione di spesa è inferita da questo checkpoint.
- Nessun merge, deploy, installazione, riavvio, reset, ordine, nuovo run PAPER, modifica a GitHub Actions o azione sulla VPS è stato autorizzato o compiuto qui.
- Il comando di rilascio/ritorno X2 e la sonda pre-avvio restano da completare dopo scelta del pilota e tetti; installazione prevista soltanto dopo la fine del collaudo V3 (04/12 13:04 UTC) e con autorizzazione esplicita.
- Conversazioni recenti: non è stata trovata una conversazione integralmente accessibile contenente il testo del recente “prompt di cambio strategico”; non ne sono state dedotte decisioni. Eventuali immagini recenti non sono state aperte per evitare esposizione accidentale di credenziali o dati sensibili.

## Eseguito, preparato, non approvato

- **Eseguito/verificato documentalmente:** nuovo commit `diario` 06:45; avanzamento ramo X2 a `ba64d546...`; commit di parità ispezionato; PR #2 e #80 verificate; extbackup invariato; pulizia locale dichiarata nella fonte.
- **Preparato nel codice/laboratorio:** modo runner X2, stratega Opus con cancelli, dashboard, EventJournal X2, procedura Ghost/raccoglitore, collaudo API da 5 USD, comando di transizione ancora incompleto.
- **Non installato/non approvato:** X2 operativo, Ghost service/timer, backup esterno, nuovo run, spese AI, Fable come secondo fornitore, merge/deploy/VPS/Actions, cambi ai portafogli, ordini.

## Blocker e prossime attività

1. Attendere e verificare una fonte append-only della prima esecuzione Ghost successiva a T0; non assumere che la pianificazione equivalga a esecuzione.
2. Completare comando di rilascio/ritorno e sonda pre-avvio X2; fissare pilota e tetti tramite decisione utente esplicita.
3. Lasciare terminare il collaudo V3 al 04/12 13:04 UTC e valutarne i dati prima di qualsiasi transizione.
4. Rieseguire in ambiente controllato la suite dichiarata da 385 test e la parità M3 sullo SHA esatto prima di review/installazione.
5. Chiudere i gate: protezione `main`, connettore/issue #1, backup off-host con restore test, stato live VPS e proprietà singola dei servizi.
6. Non riaprire E28 senza un segnale con vantaggio lordo misurato su orizzonti 24–72 ore; non confondere parità del motore con redditività.

## Istruzioni di ripresa per un'altra AI

1. Leggere prima questo checkpoint, poi `STATO.md` e la voce sorgente delle 06:45; verificare il nuovo HEAD di `diario` prima di scrivere.
2. Verificare `main`, `x2/select-intelligence`, PR #2, RC84 #80 e ramo extbackup con SHA completi; attribuire i test alla fonte salvo riesecuzione reale.
3. Trattare X2/Ghost/dashboard/Opus come **preparati ma non installati** e V3 come ultimo baseline dichiarato, non come stato live garantito.
4. Non accedere, leggere o pubblicare segreti; non usare la verifica age locale come prova di backup VPS.
5. Conservare storici ed EventJournal; solo PAPER. Nessun merge/deploy/Actions/VPS/reboot/reset/ordine/spesa senza nuova autorizzazione esplicita.

## Fonti verificate in questa esecuzione

- `STATO.md` e `diario/2026-12-03_0645_x2-integrazione-runner-pulizia-attivazione.md` su `diario`.
- Commit SuperBot-Trading `28d139f4cd4dce1df9adc785dbc7df22db297a99`.
- Rami Evolution-X `main` e `x2/select-intelligence`; commit X2 `ba64d546acf8947970a37727f8376e4fa13c201f`; PR #2.
- RC84 PR #80 e ramo `work/extbackup-bot-stopped-20261109`.
- Library `ULTIMO-STATO-SUPERBOT.md`, ID stabile `libfile_754adf32b63881919d64ef3bc26b222a`, versione letta 192.

**Ora di consolidamento:** 03/12/2026 06:46 Europe/Rome.  
**Azioni di questa esecuzione:** sola documentazione; 0 test eseguiti; 0 operazioni sulla VPS; 0 spese; 0 ordini; 0 merge/deploy/reset/reboot.
