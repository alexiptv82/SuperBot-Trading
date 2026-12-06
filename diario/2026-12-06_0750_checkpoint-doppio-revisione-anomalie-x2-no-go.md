# Checkpoint verificabile SuperBot-Trading — 06/12/2026 07:50 Europe/Rome

> **Novità verificata/documentata:** nel diario GitHub EX-00 sono ora accessibili la revisione indipendente della procedura X2 e l'elenco delle otto anomalie effettive. La revisione ha letto integralmente script/comando/test al commit `7fa530959a326b8c2af37dc7eeef89cc6c04c9c7` e ricalcolato lo SHA-256 dello script, coincidente; tuttavia la versione corrente è correttamente fail-closed e rifiuterebbe almeno due condizioni reali. Il recupero Intel senza riavvio intermedio è giudicato tecnicamente ammissibile **solo dopo** un preflight reale positivo; installazione, staging privilegiato e spesa restano **NO-GO** e non sono stati eseguiti.

## Stato consolidato

- **Perimetro/obiettivo:** esclusivamente PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, fonte operatore/Termius e non verifica VPS indipendente di questo checkpoint:** 2.134,47326675 USDT; zero posizioni; pausa `True`; budget AI `False`; uscite sane; 7/8 servizi. Stage riportato `c18a3a9a0cb18c27`; backup con timestamp 06/12 02:44:16 riferito verificato dall'operatore, ma non prova off-host/restore indipendente.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per il comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Intel/Forecast: l'operatore ha ricondotto il 226 storico alla directory Intel mancante e riferito entrambe le directory ora presenti con permessi restrittivi. La revisione approva la **scelta progettuale** di evitare un riavvio Intel intermedio, non l'installazione: l'avvio X2 dovrà portare su prima le uscite, poi Intel, e verificare la freschezza reale Intel→Forecast, non solo `ActiveState`.
- Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2. Claude Code Max resta principale e Codex/ChatGPT alternativa; l'accesso VPS di Codex resta dichiarato dall'utente, non verificato né usato da questa esecuzione.

## Otto anomalie effettive e gate

Fonte: ultimo commento EX-00, non controllo VPS indipendente di questo checkpoint.

1. servizio Intel in stato failed;
2. Intel riavviato cinque volte;
3. Forecast riavviato tre volte;
4. Intel presente tra le unità fallite;
5. allarmi eseguiti sia per Forecast sia per Intel;
6. Signal Lab/Intel non aggiornato;
7. Fusion stale;
8. runner senza un giro di analisi completato da oltre un'ora.

- Lo script `7fa5309…` ammette soltanto l'allarme Intel singolo e non la mancata analisi runner: rifiuterebbe almeno la combinazione di due alert e l'inattività del runner. Non allargare genericamente l'allowlist.
- Gli alert potranno essere riconosciuti solo con esito strutturato, timestamp storico, Forecast sano e contatore coerente. L'inattività runner è ammissibile solo se lo stato effettivo è halted/paused e coincidono pausa, zero posizioni/coda, budget assente e uscite sane. Va inoltre spiegato `Fusion stale`.
- Timestamp storico riportato: 04/12/2026 22:30:28 UTC, coincidente con `INTEL_FAILED_AT`; il vero timestamp di avvio del servizio resta da leggere.

## Branch, PR, SHA e test con fonte

- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La descrizione continua a dire che i test sintetici sono scritti ma non eseguiti indipendentemente; non si assume CI verde. Fonte storica separata: backend 7.003 passati/9 esclusi/3 xfailed, frontend 124/124, browser 71/71 dalla fonte Claude.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): verificata aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, head invariato `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`. Fonte PR: 40 PASS installer/new-run e 6/6 casi mirati sul candidato finale, `systemd-analyze verify`, install/new-run/restore-run isolati e confronto V3 byte-per-byte; non rieseguiti qui, nessuna API reale o modello VPS.
- Procedura di revisione: ramo `work/x2-installation-review-codex`, commit verificato [`7fa530959a326b8c2af37dc7eeef89cc6c04c9c7`](https://github.com/alexiptv82/SuperBot-Evolution-X/commit/7fa530959a326b8c2af37dc7eeef89cc6c04c9c7). Revisione indipendente: script/comando/test letti integralmente; SHA-256 ricalcolato sui 19.908 byte GitHub e coincidente con `a25ae7009ec4c17c2dacdcb74819b727e27a0cba3c651975213363cbf4f4cdc9`. I 6 PASS restano test di laboratorio con mock systemd/scambi e non equivalgono a esecuzione privilegiata reale.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** revisione documentale indipendente e ricalcolo hash dello script; classificazione documentale delle anomalie. **Preparato:** script/comando/test X2, PR #3 ed extbackup. **Non eseguito/non approvato:** comando diagnostico privilegiato, `--check` reale, staging privilegiato, installazione X2, restart Intel/V3, merge, deploy, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.

## Blocker, prossime attività e ripresa

1. Riprendere da PR #3/head `a187f7d…` e procedura `7fa5309…`; mantenere PR DRAFT e X2 **NO-GO**.
2. Correggere script/comando con riconoscimento stretto delle anomalie reali, senza allowlist generica; aggiungere regressioni sulla combinazione reale e su anomalie nuove/attuali, quindi pubblicare nuovo SHA.
3. Solo se indispensabile e autorizzato, acquisire in un unico controllo diagnostico aggregato i dati mancanti: timestamp effettivo, prove strutturate degli alert, stato/contatori Forecast, runner halted/paused, coda chiusure assente e causa Fusion stale. Non riavviare V3 per azzerare gli allarmi.
4. Eseguire prima `--check` privilegiato, previa autorizzazione distinta per eventuale staging; qualunque apply/collaudo PAPER richiede un ulteriore consenso, zero posizioni/coda, uscite sane, backup/rollback e confronto V3 verificati. Conservare Maintenance 1.0.2, storici/EventJournal, extbackup “non installato” e age “verifica solo locale”; nessun LIVE.

---
