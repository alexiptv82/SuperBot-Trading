# Checkpoint verificabile SuperBot-Trading — 06/12/2026 00:50 Europe/Rome

> **Novità verificata/documentata:** Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3) è pubblicata come DRAFT, aperta e non unita, base `x2/select-intelligence` @ `f949698861759fdc04e3184326ef31307f3fa872`, head `work/x2-new-run-hardening-codex` @ `862ec92f610fc0ec06db8745f404cf13b14851c5`. Corregge accessibilità dell'archivio della nuova run con umask 077, collisioni con archivi incompleti e rollback verificato del ripristino; provisioning Intel/Forecast e `reset-failed` erano già nella base e non sono duplicati. È lavoro **preparato/offline**, non installato né collaudato sulla VPS: X2 resta **NO-GO**.

## Stato consolidato
- **Perimetro e obiettivo:** soltanto PAPER e documentazione; storici ed EventJournal intatti. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, da screenshot/diario EX-00 del 05/12 15:23, non controllo VPS indipendente di questa esecuzione:** 2.134,47326675 USDT, realizzato +134,47326675, zero posizioni, pausa `True`, budget AI `False`, uscite sane; 7/8 servizi e 8 anomalie riportate. Nessun dato live più recente è assunto.

## Configurazione e decisioni: desiderato versus implementato
- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato ma non ricertificato live: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Preparato ma non attivo: PR #3 hardening X2; fix Intel/Forecast della base; Remote Ops; extbackup; patch V3. Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.
- Decisioni: Claude Code Max resta principale e Codex/ChatGPT alternativa; privilegi, servizi, deploy, trading e Git sensibile richiedono consenso esplicito. Questa novità non estende alcuna autorizzazione operativa.

## Branch, PR, SHA e test con fonte
- SuperBot-Trading RC84 PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dalla fonte Claude.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): aperta/DRAFT/non unita; base `f949698861759fdc04e3184326ef31307f3fa872`, head `862ec92f610fc0ec06db8745f404cf13b14851c5`. Commit verificato: `fix(x2): preserve new-run archive access and verify restore rollback [skip ci]`; modifica `evolution-x/install/evx_install.py` e `evolution-x/test_evx_new_run.py`.
- Fonte PR #3: 26 PASS su `test_evx_new_run.py` + `test_evx_install.py`; 5/5 test modificati/aggiunti; 30 PASS e 2 deselected sui test Intel/Fusion/Forecast senza modelli reali; integrato X2 1 PASS fuori sandbox con exchange/AI simulati, perché il sandbox blocca il socket Unix del servizio uscite. Le unità renderizzate erano state descritte nella conversazione come verificate con `systemd-analyze`; questo checkpoint non ha rieseguito i test né verificato modelli/VPS reali.
- Test X2 storici: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il precedente tentativo reale fallì con `EXIT_NAMESPACE`. I nuovi test offline non trasformano il gate operativo in GO.
- Telegram: 76 passati + 4/4 mutazioni; audit 82 passati/1 skipped; upgrade 5 mirati; 4/4 cicli naturali post-installazione. Maintenance 1.0.2 resta invariata.

## Backup, chiavi e stato delle modifiche
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito in questa novità:** pubblicazione Git di commit/PR DRAFT e test offline dichiarati nella PR. **Non eseguito:** merge, deploy, installazione, accesso/modifica VPS, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.
- **Non approvato/non attestato:** attivazione X2, spesa provider, collaudo con modelli reali, 8/8 servizi, risoluzione delle 8 anomalie, consegna di un nuovo allarme critico reale, backup off-host/restore.

## Blocker, prossime attività e ripresa
1. Riprendere da PR #3/head `862ec92…`; revisionare la diff contro base `f949698…` e mantenere la PR DRAFT. Non duplicare provisioning Intel/Forecast o `reset-failed` già presenti nella base.
2. Prima di ogni installazione: revisione separata dei risultati, ricertificazione in sola lettura di PAPER/servizi/anomalie e piano rollback/start-limit; X2 resta NO-GO fino a consenso esplicito.
3. Mantenere Maintenance 1.0.2 invariata; verificare un futuro allarme critico reale solo quando si presenta naturalmente, senza generare incidenti.
4. Conservare extbackup come “non installato” e age come “verifica solo locale”; storici ed EventJournal intatti, nessun LIVE.
