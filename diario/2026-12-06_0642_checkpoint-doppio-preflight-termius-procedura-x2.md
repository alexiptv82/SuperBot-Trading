# Checkpoint verificabile SuperBot-Trading — 06/12/2026 05:48 Europe/Rome

> **Novità di continuità, fonte conversazione:** l'utente dichiara che anche Codex dispone di accesso alla VPS. È registrato esclusivamente come **capacità dichiarata dall'utente, non verificata né utilizzata da questo checkpoint**. Non sono stati letti o pubblicati dettagli di accesso, credenziali o segreti; la dichiarazione non autorizza installazioni, modifiche, riavvii, deploy, trading o controlli live. PR, PAPER e gate operativi restano invariati.

## Stato consolidato

- **Perimetro/obiettivo:** esclusivamente PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, da screenshot/diario EX-00 del 05/12 15:23, non controllo VPS indipendente:** 2.134,47326675 USDT, realizzato +134,47326675, zero posizioni, pausa `True`, budget AI `False`, uscite sane; 7/8 servizi e 8 anomalie riportate. La nuova dichiarazione di accesso non aggiorna questi dati.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato ma non ricertificato live: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Preparato/non attivo: PR #3 hardening X2, provisioning Intel/Forecast della base, Remote Ops, extbackup e patch V3. Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.
- Claude Code Max resta principale e Codex/ChatGPT alternativa. Nuova informazione: accesso VPS di Codex dichiarato dall'utente; persistenza, permessi effettivi e stato live non verificati. Ogni lettura VPS richiede il perimetro autorizzato; privilegi, servizi, deploy, trading e Git sensibile richiedono consenso esplicito.

## Branch, PR, SHA e test con fonte

- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dalla fonte Claude.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): verificata aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, head `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`; candidato finale di laboratorio, non operativo.
- Fonte PR #3: fix lock intermedio `62e99fa…` con 24+5 PASS; head finale con 40 PASS installer/new-run e 6/6 casi mirati, `systemd-analyze verify`, install/new-run/restore-run su prefisso isolato e confronto V3 byte-per-byte. Questo checkpoint non ha rieseguito i test. Integrato simulato precedente 1 PASS; Intel/Fusion/Forecast 30 PASS e 2 esclusi con modelli reali; nessun test con API reali o modelli VPS.
- Telegram: 76 passati + 4/4 mutazioni; audit 82 passati/1 skipped; upgrade 5 mirati; 4/4 cicli naturali post-installazione. Maintenance 1.0.2 resta invariata.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito in questa novità:** soltanto registrazione documentale della dichiarazione di accesso. **Non eseguito:** verifica connessione VPS, accesso live, merge, deploy, installazione, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.
- **Non approvato/non attestato:** attivazione X2, spesa provider, inferenza modelli VPS, 8/8 servizi, risoluzione delle 8 anomalie, collaudo PAPER, consegna di un nuovo allarme critico reale, backup off-host/restore.

## Blocker, prossime attività e ripresa

1. Riprendere da PR #3/head `a187f7d…`; mantenerla DRAFT e X2 NO-GO.
2. Se richiesto e autorizzato, usare l'accesso Codex dichiarato dapprima per controlli VPS **in sola lettura**: stato PAPER canonico, timer/percorsi/unità, marcatore swap, lock, modelli, risorse e inferenza reale; non assumere che l'accesso funzioni finché non provato.
3. Qualunque installazione o collaudo PAPER richiede consenso successivo distinto, zero posizioni, uscite sane, backup/rollback verificati e confronto integrale V3.
4. Mantenere Maintenance 1.0.2 invariata; conservare extbackup come “non installato” e age come “verifica solo locale”; storici ed EventJournal intatti, nessun LIVE.

---
