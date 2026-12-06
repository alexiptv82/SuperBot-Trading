# Checkpoint verificabile SuperBot-Trading — 06/12/2026 09:48 Europe/Rome

> **Novità verificata/documentata:** EX-00 contiene un preflight VPS read-only del 06/12 non ancora riportato nel consolidato: stage e artefatti ricalcolati, servizi/timer osservati, 16 file modello verificati e inferenza sintetica offline eseguita sui cinque modelli reali presenti sulla VPS. Questa esecuzione non ha ripetuto l'accesso VPS o i test; la fonte è il diario GitHub. I dati correnti PAPER privilegiati non furono leggibili da Codex in quel preflight e furono poi forniti dal proprietario tramite Termius. La pipeline di produzione Intel→Forecast resta da convalidare; X2 rimane **NO-GO**.

## Stato consolidato

- **Perimetro/obiettivo:** solo PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, fonte proprietario/Termius e non controllo VPS indipendente di questa esecuzione:** 2.134,47326675 USDT; zero posizioni; pausa `True`; budget AI `False`; uscite sane; 7/8 servizi. Stage `c18a3a9a0cb18c27`; backup 06/12 02:44:16 riferito verificato. Richieste pendenti vuote sui quattro percorsi canonici e timestamp Intel 04/12/2026 22:30:28 UTC risultano da schermata proprietario.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Intel/Forecast: causa storica confermata dall'operatore come directory Intel mancante; directory ora presenti con permessi restrittivi. Il recupero Intel senza riavvio intermedio resta scelta progettuale condizionata: uscite prima, poi Intel e verifica della freschezza Intel→Forecast, non solo `ActiveState`. Non autorizza installazione.
- Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2. Claude Code Max resta principale e Codex/ChatGPT alternativa.

## Preflight read-only e test con fonte

- Fonte EX-00: link stage corrente `c18a3a9a0cb18c27` ricalcolato su 1.362 file e coincidente; candidato `dbfdaba976bf77d0` ricalcolato e non presente operativamente. Archivio sorgente e patch verificati con manifest SHA-256. Confronto unità: 11 differenze, limitate alla condizione sul marcatore; marcatore assente nel percorso osservato; drop-in protettivi presenti.
- Uscite e runner osservati active/running, uscite sane, runner halted e senza riavvii. Intel failed con stato 226 e cinque riavvii; Forecast active/running con tre riavvii storici. Timer Deadman, Maintenance, Ghost e raccolte X2 letti; quattro timer di collaudo inattivi/disabilitati; servizi news/shadow/positioning con ultimo esito 0. Timer backup attivo e servizio backup delle 02:44 con esito 0.
- Limite della lettura Codex: run privata 0700 e comando operativo privilegiato richiedevano password; non furono letti posizioni, saldo, ledger, memoria, journal e backup correnti. L'archivio 04/12 mostrava solo lo snapshot storico 2.000 PAPER, zero posizioni e 2.022 eventi; non attestava lo stato odierno. Le evidenze proprietario successive colmano parte di questo limite, ma questa esecuzione non le ha ricontrollate live.
- Modelli: 16 file con SHA-256 coincidenti al lock; lock allineato a stage/candidato e ambiente con marker requisiti coincidente. Inferenza sintetica offline, un thread, sui cinque modelli reali VPS: 27/27 esiti OK per ciascun modello, zero astensioni. Kronos 107,23 s; picco RSS processo 380,2 MiB. Risorse osservate: RAM disponibile 2.670 MiB, disco libero 6,4 GiB, 2 CPU. Non prova risultati di produzione freschi né pipeline Intel→Forecast.
- La procedura preliminare con SHA `03c73a8e…` è storica e superata. Riferimento corrente per revisione: ramo `work/x2-installation-review-codex`, commit [`7fa530959a326b8c2af37dc7eeef89cc6c04c9c7`](https://github.com/alexiptv82/SuperBot-Evolution-X/commit/7fa530959a326b8c2af37dc7eeef89cc6c04c9c7), script SHA-256 `a25ae7009ec4c17c2dacdcb74819b727e27a0cba3c651975213363cbf4f4cdc9`. Sei regressioni di laboratorio, non esecuzione privilegiata.

## Anomalie, branch e gate

- Otto anomalie riportate: Intel failed; cinque riavvii Intel; tre Forecast; Intel tra unità fallite; alert Intel+Forecast; Signal Lab/Intel non aggiornato; Fusion stale; runner senza analisi da oltre un'ora. Coda vuota e timestamp Intel ora hanno evidenza proprietario.
- Lo script `7fa5309…` rifiuterebbe almeno doppio alert e inattività runner. Vietato allargare genericamente l'allowlist: servono prove strutturate Forecast/runner e spiegazione Fusion stale, correzione e nuove regressioni.
- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La PR dichiara test sintetici scritti ma non eseguiti indipendentemente; non assumere CI verde. Fonte storica separata: backend 7.003 passati/9 esclusi/3 xfailed, frontend 124/124, browser 71/71.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, head `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`. Fonte PR: 40 PASS installer/new-run e 6/6 mirati, `systemd-analyze verify`, install/new-run/restore-run isolati e confronto V3 byte-per-byte; nessuna API reale.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito/documentato:** preflight read-only e test sintetici offline sui modelli reali, secondo EX-00; evidenze Termius proprietario su PAPER/coda/timestamp. **Preparato:** script/comando/test X2, PR #3 ed extbackup. **Non eseguito/non approvato:** `--check` privilegiato, staging, installazione X2, riavvio Intel/V3, merge, deploy, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.

## Blocker, prossime attività e ripresa

1. Riprendere da PR #3/head `a187f7d…` e procedura `7fa5309…`; mantenere DRAFT e X2 **NO-GO**.
2. Correggere script/comando con riconoscimento stretto della combinazione reale; aggiungere regressioni su doppio alert, runner paused/halted, Fusion stale e anomalie sconosciute; pubblicare nuovo commit/SHA.
3. Solo se indispensabile e autorizzato, acquisire in un unico controllo diagnostico aggregato le prove strutturate ancora mancanti. Non riavviare V3 per azzerare gli allarmi.
4. Eseguire prima `--check` privilegiato con autorizzazione distinta per staging; qualunque apply/collaudo PAPER richiede consenso successivo, zero posizioni/coda, uscite sane, backup/rollback e confronto V3 verificati. Conservare Maintenance 1.0.2, storici/EventJournal, extbackup “non installato” e age “verifica solo locale”; nessun LIVE.

---
