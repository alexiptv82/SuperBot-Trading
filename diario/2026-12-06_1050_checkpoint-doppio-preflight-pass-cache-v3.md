# Checkpoint verificabile SuperBot-Trading — 06/12/2026 10:50 Europe/Rome

> **Novità verificata/documentata:** il primo `--check` privilegiato si era fermato correttamente con “stage V3 diverso”. La diagnosi read-only ha dimostrato un falso rifiuto causato dal conteggio del bytecode `__pycache__` non tracciato. La correzione è pubblicata al commit `fef44113c707a50d08448870537d4831944091f4`, con 13 test mirati. Il proprietario ha poi eseguito il nuovo `--check` via Termius: **preflight privilegiato PASS**, tutte le otto anomalie classificate e zero anomalie bloccanti. Questo è solo un **GO tecnico condizionato**: `--apply`, installazione X2 e collaudo con API restano non autorizzati e non eseguiti.

## Stato consolidato

- **Perimetro/obiettivo:** solo PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Dati storici, non run da riattivare.
- **Preflight privilegiato 10:21 CET, fonte screenshot Termius del proprietario ispezionato nel diario, non controllo VPS indipendente di questa esecuzione:** capitale iniziale PAPER 2.000 USDT, equity 2.134,47326675, zero posizioni, 2.022 eventi journal; tutte le otto anomalie note classificate, `anomalie_bloccanti []`; recupero Intel previsto all'avvio X2. Il preflight non è l'installazione.
- Evidenze precedenti ancora valide: pausa e budget AI disattivo, uscite sane, 7/8 servizi; richieste pendenti vuote sui quattro percorsi canonici; backup 06/12 02:44:16 riferito verificato; timestamp Intel 04/12/2026 22:30:28 UTC. Sono verifiche proprietario/Termius, non live-check di questa esecuzione.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Intel/Forecast: causa storica confermata come directory Intel mancante. Il preflight ora accetta in modo stretto le evidenze coerenti e pianifica il recupero Intel direttamente all'avvio X2, dopo le uscite. Evitare il riavvio Intel intermedio è quindi **tecnicamente qualificato**, non ancora autorizzato.
- Eventuale installazione: esclusivamente nuova run PAPER 5.000 in pausa, mandato e budget assenti; backup e rollback previsti. Il collaudo PAPER con spesa API richiede autorizzazione distinta. Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Correzione preflight, SHA e test

- Primo `--check` privilegiato delle 10:02: script e archivio SHA-256 OK, poi arresto fail-closed “stage V3 diverso”, prima di apply. Gli artefatti erano stati copiati dal proprietario in area protetta per il controllo; nessuna modifica a run, servizi o trading.
- Diagnosi read-only: il collegamento V3 approvato punta allo stage `c18a3a9a0cb18c27`; tutti i 1.362 file tracciati sono presenti, regolari e con bit eseguibili coerenti. SHA-256 completo dei file tracciati `c18a3a9a0cb18c270c64febf9984a2fc04f4065fa9fc69707285233329459bf6`, coincidente con archivio Git V3 `232cc10`, albero `122d553c30e11f08c83443c775fef335a6472463`.
- Causa del falso rifiuto: il vecchio wrapper enumerava anche bytecode non tracciato quando leggibile. Erano visibili otto directory `__pycache__` private; nel nuovo `--check` sono state riconosciute 35 cache Python ammissibili. Il nuovo controllo separa l'impronta integrale dei sorgenti tracciati e tollera soltanto cache CPython riconosciute, private, regolari e associate a sorgenti presenti; sorgenti alterati, file inattesi, link o cache non sicure bloccano.
- Commit di revisione verificato [`fef44113c707a50d08448870537d4831944091f4`](https://github.com/alexiptv82/SuperBot-Evolution-X/commit/fef44113c707a50d08448870537d4831944091f4); messaggio `fix(x2): verify tracked V3 stage in test_installa_x2_preflight.py [skip ci]`. Script al ref SHA-256 `c6a8b2e8ffe6b6cda57dc9ed4f0391cae98e987f2e04fa26b308423b49467bdf`; comando Termius e test aggiornati allo stesso ref.
- Fonte EX-00/PR: 13 PASS mirati, hash artefatti e sintassi shell verificati, file remoti coincidenti con quelli verificati localmente. Il secondo `--check` ha stampato impronta V3, 35 cache riconosciute, otto anomalie classificate, zero bloccanti e `preflight OK`. Test non rieseguiti da questo checkpoint.

## Modelli, branch e PR

- Preflight read-only precedente: 16 file modello allineati al lock; inferenza sintetica offline sui cinque modelli reali VPS, un thread, 27/27 esiti OK per modello, zero astensioni; Kronos 107,23 s, picco RSS 380,2 MiB. Non prova risultati di produzione né freschezza Intel→Forecast.
- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La PR dichiara test sintetici scritti ma non eseguiti indipendentemente; non assumere CI verde. Fonte storica separata: backend 7.003 passati/9 esclusi/3 xfailed, frontend 124/124, browser 71/71.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, candidato/head invariato `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`. La procedura di revisione è avanzata a `fef4411…`; il candidato X2 non è cambiato.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** due `--check` privilegiati dal proprietario; il primo si è fermato fail-closed, il secondo è PASS. Diagnosi read-only, correzione e 13 test pubblicati. **Preparato:** nuova procedura X2, PR #3 ed extbackup. **Non eseguito/non approvato:** `--apply`, installazione X2, collaudo PAPER/API, riavvio Intel/V3, merge, deploy, reboot, reset, ordini, API a pagamento o LIVE.

## Blocker, prossime attività e ripresa

1. Riprendere da candidato PR #3 `a187f7d…` e procedura `fef4411…`/script `c6a8b2e8…`; non usare `7fa5309…`, `03c…` o hash precedenti.
2. Stato gate: **GO tecnico condizionato**, ma operativo ancora NO-GO. Prima di ogni apply serve autorizzazione esplicita del proprietario e il preflight deve essere rieseguito dentro `--apply`.
3. Dopo un'eventuale installazione autorizzata, verificare stage, archivio V3, capitale, pausa/assenza budget, servizi/timer, freschezza Intel→Forecast, dashboard, Maintenance e Ghost; nessuna API di trading durante la qualificazione iniziale.
4. Conservare Maintenance 1.0.2, storici/EventJournal, extbackup “non installato” e age “verifica solo locale”; nessun LIVE e nessuna spesa senza consenso separato.

---
