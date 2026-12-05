# Checkpoint verificabile SuperBot-Trading — 05/12/2026 10:50 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** dopo il checkpoint delle 09:43, la configurazione di consenso **Auto** è stata dichiarata configurata e il servizio permanente Claude è stato riavviato. La fonte conversazionale lo riporta `active/running`, `enabled` e con zero riavvii anomali. Questo prova l'applicazione dichiarata della configurazione e il successivo stato del servizio, **non** il corretto funzionamento della policy Auto: non risulta ancora una prova che le azioni innocue passino automaticamente e che quelle sensibili restino bloccate. Nessuna modifica SuperBot, correzione Telegram o ricertificazione PAPER risulta eseguita.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; storici ed EventJournal da preservare. Nessun LIVE, ordine, merge, deploy del bot, GitHub Actions, reboot, reset o API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Ultimo stato PAPER documentato, non ricertificato in questa esecuzione:** capitale 2.134,47 USDT, zero posizioni, runner/bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel bloccato/failed, Forecast riportato attivo, Fusion dipendente da Intel; X2 resta NO-GO e V3 il riferimento dopo rollback.

## Decisioni utente e configurazione desiderata versus implementata

- Claude Code Max resta lo sviluppatore principale; Codex/ChatGPT è alternativa. L'autorizzazione utente riguardava il consenso automatico degli strumenti e non autorizza modifiche a strategia, bot, deploy, trading o VPS oltre quanto separatamente approvato.
- **Auto desiderata:** evitare richieste ripetute per operazioni innocue. **Applicata secondo la conversazione:** configurazione impostata e servizio Claude riavviato, poi osservato attivo/abilitato. **Non verificata:** comportamento reale della policy.
- Devono restare a consenso esplicito privilegi amministrativi, gestione servizi, deploy, trading, push/merge/reset e modifiche operative. L'avviso “Cloud” visto dall'utente non ha contenuto, causa o conseguenze certificati.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; Opus propone, DeepSeek esplora, Risk Manager/Guardian/uscite possono ridurre o rifiutare. Budget soltanto proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente. Multi-AI Fusion Brain V2 resta soltanto fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Servizi, Telegram, backup e chiavi

- Servizio permanente Claude: dopo il riavvio richiesto dalla configurazione Auto è riportato active/running, enabled e senza riavvii anomali; Remote Control era disponibile tramite nuova sessione, mentre la vecchia non era stata recuperata. Nessun test post-reboot e nessun reboot eseguito.
- Flood Telegram: ultimo dato disponibile circa 403 messaggi quasi identici al minuto, apparentemente relativi a eventi storici del 04/12. Causa, produttore, cursore/coda e componente restano non certificati; nessun servizio/timer fermato, coda cancellata o fix applicato.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.

## Branch, PR e test con fonte

- `SuperBot-Trading/diario` verificato prima di questa scrittura: `dc15bf2f1baa0c7b7d6a97f8dead77c1c02abe89`.
- Evolution-X: `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- Test X2 fonte: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è fallito con `EXIT_NAMESPACE`, quindi i test non certificano la VPS. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni. Questo checkpoint ha rieseguito 0 test.

## Eseguito, preparato, non approvato

- **Eseguito secondo conversazione:** configurazione Auto impostata; servizio Claude riavviato e poi osservato attivo/abilitato senza restart anomali.
- **Da verificare:** efficacia e confini reali della policy Auto; significato dell'avviso Cloud; persistenza Claude post-reboot; stato live SuperBot; origine e arresto del flood Telegram.
- **Preparato/non attivo:** X2, Remote Ops, extbackup e patch V3.
- **Non eseguito/non autorizzato da questo checkpoint:** modifiche bot, nuovo tentativo X2, riattivazione Intel, fix Telegram, reboot, deploy, merge/push/reset operativi, provider/spesa, Fable, off-host, ordini o LIVE.

## Blocker, prossime attività e istruzioni di ripresa

1. Verificare Auto con una lettura innocua e non mutante; confermare separatamente che un'azione sensibile richieda ancora consenso. Non ampliare implicitamente l'autorizzazione.
2. Diagnosticare il flood Telegram in sola lettura: produttore, timer/frequenza, timestamp evento/invio, cursore/coda e deduplicazione. Non fermare servizi o cancellare code senza nuova autorizzazione.
3. Ricertificare SuperBot separatamente e in sola lettura: PAPER in pausa, capitale, posizioni, budget, uscite, 8 servizi, Intel/Forecast/Fusion. Fino ad allora mantenere l'ultimo stato documentato e X2 NO-GO.
4. Prima di ritentare X2, correggere e provare Intel/Fusion nello stesso ambiente reale, preservando PAPER, storici/EventJournal, budget off e rollback automatico.
5. Mantenere extbackup “non installato” e la verifica age “solo locale” finché non esistono prove ulteriori. Non assumere trascrizioni perse o stato VPS non controllato.

