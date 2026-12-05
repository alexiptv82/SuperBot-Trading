# Checkpoint verificabile SuperBot-Trading — 05/12/2026 14:49 Europe/Rome

> **Novità verificata:** è stato pubblicato su `SuperBot-Evolution-X` il commit `de36022c0b5816f892767b4873f3374b4b42cc3a` del ramo `work/maintenance-102-upgrade-codex`. Il commit aggiunge esclusivamente uno script di **staging** della manutenzione Telegram 1.0.2: verifica gli hash dei materiali già revisionati, prepara una destinazione riservata e dichiara esplicitamente che non installa nulla. Le conversazioni accessibili riportano due test isolati e controlli sintattici superati; la suite precedente non è stata rieseguita. **Staging e installazione non risultano eseguiti**: resta attestata la 1.0.1 e il flood non è dichiarabile risolto.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; storici ed EventJournal da preservare. Nessuna modifica di codice operativo, installazione, deploy, merge, GitHub Actions, VPS, reboot, reset, ordine o API a pagamento è stata eseguita da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Ultimo stato PAPER documentato, non ricertificato in questa esecuzione:** capitale 2.134,47 USDT, zero posizioni, runner/bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel bloccato/failed, Forecast riportato attivo, Fusion dipendente da Intel; X2 resta NO-GO e V3 il riferimento dopo rollback.

## Decisioni utente e configurazione desiderata versus implementata

- L'utente ha incaricato Codex di risolvere il flood Telegram mentre Claude Max è indisponibile fino al 06/12 alle 15:00. L'incarico resta limitato al problema Telegram; non autorizza modifiche generali al bot, X2, strategia o trading.
- Claude Code Max resta il canale principale quando disponibile; Codex/ChatGPT è alternativa di continuità.
- Consenso Auto: configurazione applicata secondo conversazione con riavvio del servizio Claude, poi osservato active/running, enabled e senza riavvii anomali. La policy non è ancora collaudata; privilegi, servizi, deploy, trading e Git sensibile devono restare a consenso esplicito.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente. Multi-AI Fusion Brain V2 resta soltanto fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Telegram 1.0.2: pubblicazione, test e stato operativo

- Manutenzione: `x2/manutenzione` `56cf1f78511ac666a9fbfdf355b64173dec188b2`; rilascio: `x2/rilasci` `d5a80e9994e93bfb8bd8c7f4f8e52ee4274562a6`; SHA-256 pacchetto 1.0.2 verificato in `SHA256SUMS`: `43560e265d6d2c2601804dbc389428129d1717af864d7fcb3b111c351705a823`.
- Nuovo commit verificato: `work/maintenance-102-upgrade-codex` @ `de36022c0b5816f892767b4873f3374b4b42cc3a`, creato il 05/12/2026 13:55:34 Europe/Rome. Aggiunge uno script di staging con `umask 077`, requisito privilegiato, destinazione non preesistente, verifica SHA-256 prima e dopo la copia e permessi restrittivi. Nessun segreto risulta incluso nel diff esaminato.
- Lo script di aggiornamento sottostante è identificato da SHA-256 `d2704c378fc4a2247bd1b3d7e5857d5c3651d403b203444327a1f473474461f7`; la conversazione riferisce corrispondenza tra file locali revisionati e materiali pubblicati.
- Fonte commit manutenzione: 76 test superati e 4/4 mutazioni; tre prove installer non valide sull'ambiente con 1.0.1 attiva. Fonte audit conversazionale precedente: 82 test superati, 1 skipped e riproducibilità separata, senza chiamate Telegram.
- Fonte conversazioni recenti: due test isolati superati — migrazione conserva allarmi critici, eventi recenti e ID già registrati; rollback simulato ripristina unità e registro — più controlli sintattici superati. La suite precedente non è stata rieseguita.
- Limiti residui già noti: possibile replay da registro preesistente, invio lento oltre 40 secondi e duplicato se arresto tra conferma Telegram e scrittura locale. Inoltre, una verifica conversazionale successiva segnala rischi ancora da riesaminare nello staging/protezioni/classificazione/rollback; non attribuisce una correzione operativa.
- **Distinzione obbligatoria:** script e staging sono pubblicati/preparati; lo staging protetto non risulta eseguito; la 1.0.2 non risulta installata. La VPS resta attestata alla 1.0.1 e il flood non è risolto finché manca prova post-installazione.

## Branch, PR e test con fonte

- `SuperBot-Trading/diario` verificato prima di questa scrittura: `c2ee51bf69b673a6ac92384bc508c2c77e070b57`; `STATO.md` blob `1a8eecb91996e29806b2861d075075403489d595`.
- Evolution-X `main`: `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence`: `f949698861759fdc04e3184326ef31307f3fa872` — fix Intel/Forecast preparato, non installato/collaudato live; `x2/remote-ops`: `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- Test X2 precedenti: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è fallito con `EXIT_NAMESPACE`. Nessun test eseguito direttamente da questo checkpoint.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito/verificato:** pacchetto 1.0.2 e hash pubblicati; audit/test riportati dalle fonti; script di staging pubblicato e diff GitHub esaminato.
- **Preparato/pubblicato ma non attivo:** staging e aggiornamento Telegram 1.0.2, fix Intel/Forecast X2, Remote Ops, extbackup e patch V3.
- **Non eseguito/non attestato:** staging privilegiato, installazione 1.0.2, arresto del flood, modifica bot in produzione, nuovo tentativo X2, ricertificazione servizi/PAPER, reboot, merge main, provider/spesa, ordini o LIVE.

## Blocker, prossime attività e istruzioni di ripresa

1. Riesaminare integralmente script di staging e aggiornamento rispetto ai rischi segnalati; non usare il solo commit di staging come prova di sicurezza o completezza.
2. Prima di qualsiasi esecuzione richiedere autorizzazione distinta. Acquisire precheck, backup dello stato notifiche, rollback verificabile e criteri per non cancellare storici/code né silenziare allarmi critici o recenti.
3. Eseguire prima lo staging protetto, verificarne hash/permessi senza installare, poi fermarsi per un secondo consenso. Solo dopo un'eventuale installazione ricertificare versione e comportamento.
4. Collaudare cessazione duplicati, conservazione avvisi nuovi, limite 40 secondi, crash tra invio/salvataggio e assenza di replay. Non dichiarare risolto sulla sola base dei test isolati.
5. Ricertificare SuperBot in sola lettura dopo qualunque intervento: PAPER in pausa, capitale, posizioni, budget, uscite, 8 servizi, Intel/Forecast/Fusion. Fino ad allora X2 resta NO-GO.
6. Non combinare il fix X2 con Telegram. Mantenere extbackup “non installato” e age “solo locale”; nessun LIVE e nessun nuovo run PAPER senza autorizzazione separata.

