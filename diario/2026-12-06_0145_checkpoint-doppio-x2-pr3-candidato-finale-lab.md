# Checkpoint verificabile SuperBot-Trading — 06/12/2026 01:45 Europe/Rome

> **Novità verificata/documentata:** Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3) è avanzata, restando DRAFT/aperta/non unita, prima al fix lock `62e99fa500b61f094a1e4c943134ac5cbc8cca2c` e poi al candidato finale di laboratorio `a187f7d6fe3357dd5135370d932d4aa81a93ddbe` (base invariata `f949698861759fdc04e3184326ef31307f3fa872`). Il nuovo head aggiunge una barriera sul marcatore di swap pendente e riuso sicuro dei lock di sessione. Le prove sono offline/simulate; nessuna operazione VPS o PAPER reale è stata eseguita e X2 resta **NO-GO operativo**.

## Stato consolidato
- **Perimetro/obiettivo:** esclusivamente PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, da screenshot/diario EX-00 del 05/12 15:23, non controllo VPS indipendente di questa esecuzione:** 2.134,47326675 USDT, realizzato +134,47326675, zero posizioni, pausa `True`, budget AI `False`, uscite sane; 7/8 servizi e 8 anomalie riportate. Nessun dato live più recente è assunto.

## Desiderato versus implementato e decisioni
- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato ma non ricertificato live: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Preparato/non attivo: PR #3 hardening X2, provisioning Intel/Forecast della base, Remote Ops, extbackup e patch V3. Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.
- Claude Code Max resta principale e Codex/ChatGPT alternativa; privilegi, servizi, deploy, trading e Git sensibile richiedono consenso esplicito. La qualificazione di laboratorio consente soltanto futuri controlli VPS separatamente autorizzati, non installazione o collaudo PAPER.

## Branch, PR, SHA e test con fonte
- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dalla fonte Claude.
- Evolution-X PR #3: base `f949698861759fdc04e3184326ef31307f3fa872`, head verificato `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`; commit `fix(x2): fence pending run swaps and reuse held session locks [skip ci]`. Modifica installer, backup, test e unità/timer systemd; strategie, capitale e logica di trading non risultano oggetto della PR.
- Intermedio `62e99fa500b61f094a1e4c943134ac5cbc8cca2c`: il recupero rifiuta `recovery_services_active` quando la run/archivio è sotto lock, conserva il marcatore e permette retry senza perdere le due run. Fonte conversazione/PR: 24 PASS + 12 deselected e 5 PASS + 18 deselected; il difetto era stato riprodotto prima del fix.
- Head `a187f7d…`: barriera `.run-swap-pending.json` su install/start/authorize e condizioni nelle unità/target/timer; lock riusati correttamente dopo rename. Fonte PR: 5 regressioni fallite prima della correzione, poi 40 PASS installer/new-run e 6/6 casi mirati; `systemd-analyze verify` accetta le unità renderizzate; install/new-run/restore-run su prefisso isolato e confronto byte-per-byte V3 riusciti; hash degli artefatti verificati. Questo checkpoint non ha rieseguito i test.
- Prove precedenti ancora valide ma non ripetute nell'ultima revisione: integrato X2 1 PASS con exchange/AI simulati; Intel/Fusion/Forecast 30 PASS e 2 esclusi perché richiedono modelli reali. Nessun test con API reali o modelli VPS.
- Telegram: 76 passati + 4/4 mutazioni; audit 82 passati/1 skipped; upgrade 5 mirati; 4/4 cicli naturali post-installazione. Maintenance 1.0.2 resta invariata.

## Backup, chiavi e stato modifiche
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito/preparato:** commit e aggiornamento PR DRAFT, artefatti offline e prove di laboratorio dichiarate nella PR. **Non eseguito:** merge, deploy, installazione, accesso/modifica VPS, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.
- **Non approvato/non attestato:** attivazione X2, spesa provider, inferenza sui modelli VPS, 8/8 servizi, risoluzione delle 8 anomalie, collaudo PAPER, consegna di un nuovo allarme critico reale, backup off-host/restore.

## Blocker, prossime attività e ripresa
1. Riprendere da PR #3/head `a187f7d…`, non dal precedente `862ec92…` o dall'intermedio `62e99fa…`; mantenere DRAFT e X2 NO-GO.
2. Solo con autorizzazione separata: preflight VPS in sola lettura su stato PAPER canonico, timer/percorsi/unità, marcatore di swap, lock, 16 file modello, risorse e inferenza reale; nessuna API di trading durante la prova.
3. Qualunque installazione o collaudo PAPER richiede un successivo consenso distinto, zero posizioni, uscite sane, backup/rollback verificati e confronto integrale V3.
4. Mantenere Maintenance 1.0.2 invariata; conservare extbackup come “non installato” e age come “verifica solo locale”; storici ed EventJournal intatti, nessun LIVE.
