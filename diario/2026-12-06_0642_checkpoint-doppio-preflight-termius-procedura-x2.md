# Checkpoint verificabile SuperBot-Trading — 06/12/2026 06:42 Europe/Rome

> **Novità verificata/documentata:** dalla conversazione accessibile l'operatore riferisce di avere completato via Termius i controlli privilegiati: la causa storica del fermo Intel era una directory di run mancante il 04/12; Intel e Forecast ora risultano presenti con permessi restrittivi e proprietario di servizio atteso. Lo snapshot PAPER è stato ricertificato dall'operatore. Questa esecuzione **non ha effettuato un controllo VPS indipendente**. In parallelo GitHub documenta ora la procedura di revisione X2 sul ramo dedicato al commit `7fa530959a326b8c2af37dc7eeef89cc6c04c9c7`; è materiale preparato, non installato né autorizzato.

## Stato consolidato

- **Perimetro/obiettivo:** esclusivamente PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono dati storici, non run da riattivare.
- **Snapshot PAPER più recente, fonte operatore/Termius e non verifica VPS indipendente di questo checkpoint:** capitale 2.134,47326675 USDT; zero posizioni; pausa `True`; budget AI `False`; uscite sane; 7/8 servizi attivi. Stage riportato `c18a3a9a0cb18c27`. Un backup con timestamp 06/12 02:44:16 è riferito verificato dall'operatore; non equivale a prova di copia off-host o restore indipendente. Restano **otto anomalie da classificare**.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per il comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Intel/Forecast: la causa del 226 storico è ora ricondotta dall'operatore alla directory Intel mancante; le due directory risultano create con permessi `0700` e identità di servizio attesa. Il ripristino diretto di Intel durante l'installazione X2 è descritto come possibile dalla procedura, ma deve ancora superare preflight, revisione e autorizzazione: nessun riavvio intermedio è stato approvato o eseguito.
- Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2. Claude Code Max resta principale e Codex/ChatGPT alternativa; l'accesso VPS di Codex resta dichiarato dall'utente, non verificato né usato da questa esecuzione.

## Branch, PR, SHA e test con fonte

- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La descrizione PR continua a dire che i test sintetici sono scritti ma non eseguiti indipendentemente; non si assume CI verde. Restano come fonte storica separata backend 7.003 passati/9 esclusi/3 xfailed, frontend 124/124 e browser 71/71 dalla fonte Claude.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): verificata aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, head invariato `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`. Fonte PR: 40 PASS installer/new-run e 6/6 casi mirati sul candidato finale, `systemd-analyze verify`, install/new-run/restore-run isolati e confronto V3 byte-per-byte; prove non rieseguite qui, nessuna API reale o modello VPS.
- Procedura di revisione X2: ramo `work/x2-installation-review-codex`, commit verificato [`7fa530959a326b8c2af37dc7eeef89cc6c04c9c7`](https://github.com/alexiptv82/SuperBot-Evolution-X/commit/7fa530959a326b8c2af37dc7eeef89cc6c04c9c7). La PR collega script di installazione, comando Termius/controlli e regressioni preflight/rollback; riporta 6 PASS di laboratorio, inclusi due percorsi con archivio simulato. Lo script ha SHA-256 dichiarato `a25ae7009ec4c17c2dacdcb74819b727e27a0cba3c651975213363cbf4f4cdc9`; hash non ricalcolato e test non rieseguiti da questo checkpoint.

## Backup, chiavi e stato delle modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** controlli Termius riferiti dall'operatore e pubblicazione documentale della procedura di revisione GitHub. **Preparato:** script/comando/retest X2, PR #3 e backup esterno. **Non eseguito/non approvato:** merge, deploy, installazione X2, riavvio intermedio Intel, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.

## Blocker, prossime attività e ripresa

1. Riprendere da PR #3/head `a187f7d…` e dalla procedura `7fa5309…`; mantenere PR DRAFT e X2 **NO-GO**.
2. Acquisire e classificare con evidenza le otto anomalie effettive e verificare la coda delle chiusure; il riepilogo Termius non ne contiene l'elenco completo.
3. Revisionare indipendentemente script e comando Termius; nel preflight verificare sorgente/stage/hash, stato canonico PAPER, backup/rollback, unità/timer, assenza di swap pendente, journal/contabilità/memoria V3, Intel/Forecast e inferenza reale senza API di trading.
4. Solo con autorizzazione distinta valutare installazione/collaudo PAPER; il recupero diretto Intel può evitare un riavvio intermedio soltanto se tutti i gate sono superati. Conservare Maintenance 1.0.2, storici/EventJournal, extbackup “non installato” e age “verifica solo locale”; nessun LIVE.

---
