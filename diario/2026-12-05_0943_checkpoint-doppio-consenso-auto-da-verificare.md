# Checkpoint verificabile SuperBot-Trading — 05/12/2026 09:43 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** dopo il checkpoint delle 08:48, l'utente ha segnalato un avviso “Cloud”, ha chiesto di evitare richieste ripetute di consenso e ha dato autorizzazione esplicita alla modalità automatica. La conversazione dichiara la configurazione **Auto installata**, mantenendo comunque richieste esplicite per operazioni sensibili; la sua efficacia pratica non è ancora stata verificata. Il servizio permanente Claude risulta ancora active/running, enabled e senza riavvii anomali secondo la stessa fonte. Non risultano modifiche a SuperBot, diagnosi definitiva/fix del flood Telegram o ricertificazione live del PAPER.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun LIVE, ordine, merge, deploy del bot, GitHub Actions, reboot, reset o API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Ultimo stato PAPER documentato, non ricertificato in questa esecuzione:** capitale 2.134,47 USDT, zero posizioni, bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel bloccato, Forecast attivo, Fusion dipendente da Intel; X2 resta NO-GO e V3 il riferimento dopo rollback.

## Decisioni utente, configurazione desiderata e implementazione

- Claude Code Max resta lo sviluppatore principale; Codex/ChatGPT è alternativa. L'autorizzazione “sei autorizzato” riguarda la modalità di consenso automatico degli strumenti e non autorizza modifiche a SuperBot, strategia, deploy, trading o VPS oltre quanto separatamente approvato.
- La conversazione descrive **Auto** come installata, ma non ancora verificata con una prova effettiva. Restano deliberatamente soggetti a consenso: privilegi amministrativi, gestione servizi, deploy, trading, push/merge/reset e modifiche operative. L'avviso “Cloud” è stato visto dall'utente, ma contenuto, causa e conseguenze non sono stati certificati; non usarlo come prova di guasto.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; Opus propone, DeepSeek esplora, Risk Manager/Guardian/uscite possono ridurre o rifiutare. Budget soltanto proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente qui. Multi-AI Fusion Brain V2 resta autorizzata soltanto come fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Servizi, Telegram, backup e chiavi

- Servizio permanente Claude: la conversazione lo riporta active/running, enabled e senza riavvii anomali; nuova sessione Remote Control disponibile, vecchia sessione non recuperata. Nessun test post-reboot e nessun reboot autorizzato/eseguito per verificarne la persistenza.
- Flood Telegram: ultimo dato disponibile circa 403 messaggi quasi identici al minuto, apparentemente riferiti a eventi storici del 04/12; causa, produttore, cursore/coda e componente non certificati. Nessun servizio/timer fermato, coda cancellata o fix applicato.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.

## Branch, PR e test con fonte

- `SuperBot-Trading/diario` verificato prima di questa scrittura: `f0bf30b5db6ec67ca372376fcb4f7f02319ce18e`.
- Evolution-X: `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- Test X2 fonte: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è fallito con `EXIT_NAMESPACE`, quindi i test non certificano la VPS. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni. Questo checkpoint ha rieseguito 0 test.

## Eseguito, preparato, non approvato

- **Eseguito/dichiarato dalla conversazione:** autorizzazione utente alla modalità Auto; configurazione Auto dichiarata installata; servizio Claude ancora riportato attivo e abilitato.
- **Da verificare:** efficacia reale della modalità Auto; significato dell'avviso Cloud; persistenza Claude post-reboot; stato live SuperBot; origine e arresto del flood Telegram.
- **Preparato/non attivo:** X2, Remote Ops, extbackup e patch V3.
- **Non eseguito/non autorizzato da questo checkpoint:** modifiche bot, nuovo tentativo X2, riattivazione Intel, fix Telegram, reboot, deploy, merge/push/reset operativi, provider/spesa, Fable, off-host, ordini o LIVE.

## Blocker, prossime attività e istruzioni di ripresa

1. Verificare la modalità Auto con un'azione innocua e non mutante; confermare che operazioni sensibili continuino a richiedere consenso. Non ampliare implicitamente l'autorizzazione.
2. Diagnosticare il flood Telegram in sola lettura: produttore, timer/frequenza, timestamp evento/invio, cursore/coda e deduplicazione. Non fermare servizi o cancellare code senza nuova autorizzazione.
3. Ricertificare SuperBot separatamente e in sola lettura prima di qualunque intervento: PAPER in pausa, capitale, posizioni, budget, uscite, 8 servizi, Intel/Forecast/Fusion. Finché manca, mantenere l'ultimo stato documentato e X2 NO-GO.
4. Prima di ritentare X2, correggere e provare Intel/Fusion nello stesso ambiente reale, preservando PAPER, storici/EventJournal, budget off e rollback automatico.
5. Mantenere extbackup “non installato” e la verifica age “solo locale” finché non esistono prove ulteriori. Non assumere trascrizioni perse o stato VPS non controllato.

