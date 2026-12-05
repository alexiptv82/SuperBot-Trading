# Checkpoint verificabile SuperBot-Trading — 05/12/2026 16:43 Europe/Rome

> **Novità verificata/documentata:** il diario pubblico EX-00 ha chiuso l'incidente flood Telegram P0 alle 16:09 Europe/Rome. Lo screenshot finale documenta quattro cicli naturali consecutivi della Maintenance 1.0.2 conclusi correttamente, zero timeout osservati e registro stabile a 32 ID; il proprietario ha confermato «niente messaggi» duplicati alle 16:06. Il flood è quindi **risolto per il comportamento osservato**, senza forzare invii o riavvii. Restano non provati la consegna di un futuro allarme critico reale e i limiti residui di ACK/budget/crash già documentati.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; storici ed EventJournal da preservare. Questo checkpoint non ha eseguito codice operativo, installazioni, deploy, merge, GitHub Actions, accessi VPS, reboot, reset, ordini o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono dati storici, non run da riattivare.
- **Ultimo snapshot PAPER da screenshot/diario EX-00, non controllo VPS indipendente di questa esecuzione (15:23 Europe/Rome):** capitale 2.134,47326675 USDT, realizzato +134,47326675, zero posizioni, pausa `True`, budget AI `False`, uscite sane; 7/8 servizi e 8 anomalie riportate. Il backup operativo riportato nello snapshot risulta verificato, ma non sostituisce extbackup/off-host. X2 resta NO-GO.

## Decisioni utente e configurazione desiderata versus implementata

- L'utente ha incaricato Codex di risolvere il flood Telegram mentre Claude Max è indisponibile fino al 06/12 alle 15:00. L'incidente è ora chiuso per il comportamento osservato; l'incarico successivo indicato nel diario è recuperare/verificare il lavoro X2 esistente e preparare correzioni isolate, senza modifiche operative o spesa.
- Claude Code Max resta il canale principale quando disponibile; Codex/ChatGPT è alternativa di continuità.
- Consenso Auto: configurazione applicata secondo conversazione con riavvio del servizio Claude, poi osservato active/running, enabled e senza riavvii anomali. La policy non è ancora collaudata; privilegi, servizi, deploy, trading e Git sensibile devono restare a consenso esplicito.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente. Multi-AI Fusion Brain V2 resta soltanto fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Telegram Maintenance 1.0.2: incidente chiuso con limiti

- Base: `x2/manutenzione` `56cf1f78511ac666a9fbfdf355b64173dec188b2`; release `x2/rilasci` `d5a80e9994e93bfb8bd8c7f4f8e52ee4274562a6`; SHA-256 pacchetto 1.0.2 `43560e265d6d2c2601804dbc389428129d1717af864d7fcb3b111c351705a823`.
- Upgrade correttivo: `work/maintenance-102-upgrade-codex` @ `e4541a9e14028561394ff9c869f18938974d8521`; script SHA-256 `67ecd9ab3f5bbb5473c4c2a875de67a19e8e54687296018774ebbbfa12b9cc06`, blob Git `24465ee163a739aac996ebde1993d1d5b672100f`, riportati nel diario EX-00 come riletti e coincidenti.
- Installazione secondo screenshot/diario: completata alle 15:21 Europe/Rome, integrità e protezioni verificate, backup locale creato, 23 eventi storici informativi marcati; critici, recenti e riavvii anomali conservati. Nessun errore visibile e nessun rollback necessario.
- Collaudo naturale: cicli alle 15:30, 15:40, 15:50 e 16:00 Europe/Rome conclusi `Deactivated successfully / Finished`; 4/4 riusciti, zero timeout osservati, registro stabile a 32 ID e nessuna notifica duplicata ricevuta dal proprietario. Il warning su più sorgenti di attivazione non ha bloccato i cicli osservati.
- **Conclusione:** GO alla chiusura del flood osservato e mantenimento della 1.0.2 senza ulteriori modifiche. Non equivale a verifica live indipendente di questo checkpoint né certifica consegna di un nuovo allarme critico reale.
- Limiti residui: possibile duplicato nell'intervallo tra conferma Telegram e scrittura locale, invio lento oltre budget e semantica ACK in casi non coperti; mantenere monitoraggio ordinario e non forzare test reali.

## Branch, PR e test con fonte

- `SuperBot-Trading/diario` verificato prima di questa scrittura: `06677a118e120dc8bb12b031de08f24bd6847499`; `STATO.md` blob `13302f8d8a0c1adc0de1a389823bad51d4be4e01`.
- Evolution-X issue #1 EX-00: open come diario; ultimo commento verificato chiude il flood P0 alle 16:09 Europe/Rome.
- Evolution-X `main`: `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence`: `f949698861759fdc04e3184326ef31307f3fa872` — fix Intel/Forecast preparato, non installato/collaudato live; `x2/remote-ops`: `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- Test Telegram: 76 passati e 4/4 mutazioni dal commit manutenzione; audit conversazionale 82 passati, 1 skipped e riproducibilità separata; upgrade correttivo 5 test mirati e `bash -n` PASS secondo EX-00; collaudo operativo 4/4 cicli naturali. Nessun test rieseguito da questo checkpoint.
- Test X2 precedenti: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è fallito con `EXIT_NAMESPACE`.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito secondo diario/screenshot:** installazione Telegram 1.0.2, backup locale dell'aggiornamento, migrazione selettiva e quattro cicli post-installazione; flood chiuso per il comportamento osservato.
- **Verificato documentalmente:** pacchetto/hash release, commit/ref correttivo, commenti EX-00, stato PR/branch e indice `diario`.
- **Preparato/non attivo:** fix Intel/Forecast X2, Remote Ops, extbackup e patch V3.
- **Non attestato:** consegna di un nuovo allarme critico reale, risoluzione delle 8 anomalie, 8/8 servizi, collaudo PAPER X2, merge main, provider/spesa, ordini o LIVE.

## Blocker, prossime attività e istruzioni di ripresa

1. Mantenere Maintenance 1.0.2 invariata e monitorare i cicli ordinari; riaprire l'incidente solo con timeout, replay o perdita di nuovi allarmi documentati.
2. Alla prossima occorrenza reale, verificare che un allarme critico nuovo sia consegnato una sola volta; non generare incidenti o invii artificiali.
3. Per X2, riprendere dal ramo `x2/select-intelligence` e dai documenti Master; preparare soltanto la correzione isolata provisioning Intel/Forecast, rollback e start-limit. Nessuna installazione, nuovo run PAPER o spesa senza autorizzazione.
4. Ricertificare in sola lettura servizi e anomalie prima di qualunque collaudo: PAPER in pausa, capitale/posizioni, budget, uscite e dipendenze Intel/Forecast/Fusion. X2 resta NO-GO fino a test/revisione e consenso esplicito.
5. Mantenere extbackup “non installato” e age “solo locale”; storici ed EventJournal intatti, nessun LIVE.

