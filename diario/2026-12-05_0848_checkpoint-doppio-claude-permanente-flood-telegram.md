# Checkpoint verificabile SuperBot-Trading — 05/12/2026 08:48 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** Claude Remote Control si è disconnesso nuovamente senza reboot VPS né OOM dimostrato. L'utente ha autorizzato l'installazione di un servizio permanente Claude, senza reboot; uno screenshot successivo lo riporta active/running, enabled e senza riavvii anomali. Il collegamento è disponibile con una **nuova sessione**, mentre la vecchia risulta scollegata/non recuperata. Separatamente, l'utente segnala **403 messaggi Telegram quasi uguali, ripetuti ogni minuto**: sembrano riproporre eventi storici del 04/12 alle 22:30 UTC, ma origine, componente responsabile e correzione non sono ancora verificati. Nessun arresto o fix del flood risulta eseguito.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun LIVE, ordine, merge, deploy del bot, GitHub Actions, reboot, reset o API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, NO_TRADE valido, uscite/protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Ultimo stato PAPER documentato, non ricertificato dopo l'installazione del servizio Claude:** capitale 2.134,47 USDT, zero posizioni, bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel bloccato, Forecast ripartito, Fusion dipendente da Intel; X2 NO-GO e V3 riferimento ripristinato dal rollback.

## Decisioni utente, configurazione e rischi

- Claude Code Max resta lo sviluppatore principale; Codex/ChatGPT è alternativa. L'utente ha autorizzato soltanto il servizio permanente Claude senza reboot; ciò non autorizza modifiche a SuperBot, X2, strategia o collaudo.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8.
- Candidato: x2_news=on, x2_radar=opus, x2_explorer=deepseek, x2_director=off, Profit Guard D rete; Opus propone, DeepSeek esplora, Risk Manager/Guardian/uscite possono ridurre o rifiutare. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente qui. Multi-AI Fusion Brain V2 resta autorizzata soltanto come fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Servizio Claude permanente e sessioni

- Prima dell'intervento, la conversazione riportava: nessun reboot, memoria disponibile, nessun OOM; servizi permanenti Claude/Codex assenti. La causa della disconnessione era solo ipotizzata come dipendenza dalla sessione terminale precedente; non era dimostrata.
- Dopo autorizzazione, la fonte/screenshot riporta il servizio permanente Claude active/running, enabled e senza riavvii anomali. Non vengono registrati nel checkpoint nomi tecnici sensibili, percorsi, utenti, chiavi o comandi.
- Remote Control è raggiungibile tramite una nuova sessione; la vecchia sessione rimane scollegata. Il risultato prova la persistenza del nuovo servizio al momento dello screenshot, non ancora un test post-reboot.
- Nessun reboot è stato eseguito per questo intervento. La persistenza effettiva attraverso un futuro reboot resta da verificare separatamente e non autorizza un reboot.

## Flood Telegram

- Segnalazione utente: 403 messaggi quasi uguali, con cadenza circa ogni minuto.
- Gli screenshot sembrano contenere eventi datati 04/12 22:30 UTC, quindi il flood potrebbe essere un reinvio di eventi storici anziché 403 guasti nuovi. È un'ipotesi, non una causa certificata.
- Possibili aree da verificare in sola lettura: deduplicazione, cursore degli eventi, coda notifiche, timer/servizio di monitoraggio. Il componente esatto non è stato identificato.
- **Nessun servizio/timer Telegram risulta fermato, nessuna coda ripulita e nessuna correzione risulta applicata.** Il flood resta blocker operativo e non va interpretato come prova di nuovi errori live senza correlazione temporale.

## Riferimenti, PR e test verificati

- SuperBot-Trading/diario prima di questa scrittura: 2d7d0c6880e91dd41d4ec05b310e677b0777f157.
- Evolution-X: main 903aca25ed5706cb653f0db7a5dfe40b7f5fa771; x2/select-intelligence 232cc10ff9d09ca43f9a228a1b58992af5161b23; x2/manutenzione 1d86cde950fb3580f1d7ab8a764995ba40abfa11; x2/rilasci 3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b; x2/remote-ops b601bf8adf2e72a20b4236035df8553aaf5fe285.
- Evolution-X PR #2: open/draft/non merged, head 80e4d784ece611ca6c4104ae49e069778d9a2cfa, base 903aca25ed5706cb653f0db7a5dfe40b7f5fa771.
- RC84 PR #80: open/draft/non merged, head 0e29a73a36f668643da4088178bacb8616a45ac0, base 1e64684b9d813aad1ca1c7d344872333e451fd05. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Test X2 fonte: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; tentativo reale fallito con EXIT_NAMESPACE. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni. Sandbox strumenti precedente: 3/3. Questo checkpoint ha rieseguito 0 test.

## Backup, chiavi e stato modifiche

- Extbackup work/extbackup-bot-stopped-20261109 @ 3dc2116a08058f57fc14b695431f6e3fa1a1ca45: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- La voce conversazionale “backup verificato” non prova backup esterno, freschezza o ripristinabilità.
- Chiave age sul PC: output PowerShell esatto **ESITO: VERIFICA OK** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o restore off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** installazione/attivazione del servizio permanente Claude secondo conversazione e screenshot; nuova sessione Remote Control disponibile. **Preparato/non attivo:** X2, Remote Ops, extbackup, patch V3. **Non eseguito:** recupero vecchia sessione, test post-reboot, fix flood Telegram, nuovo tentativo X2, modifica bot, collaudo, riattivazione Intel, provider/spesa, Fable, off-host, merge main, ordini.

## Blocker, prossime attività e istruzioni di ripresa

1. Usare la nuova sessione Claude come sessione corrente; non assumere recuperabile la vecchia. Claude Code Max resta principale, Codex alternativa.
2. Diagnosticare il flood Telegram in sola lettura: identificare produttore, timer/frequenza, cursore/coda e regola di deduplicazione; confrontare timestamp evento e timestamp invio. Non fermare servizi o cancellare code senza autorizzazione.
3. Solo dopo causa verificata, preparare una correzione fail-closed che impedisca reinvii identici e conservi gli allarmi nuovi; separare approvazione, applicazione e verifica.
4. X2 resta NO-GO: prima di un nuovo tentativo correggere Intel e provare Fusion nel medesimo ambiente, mantenendo PAPER in pausa, zero posizioni, budget off, uscite sane e rollback automatico.
5. Verificare in futuro la persistenza Claude dopo reboot soltanto con autorizzazione separata; nessun reboot implicito.
6. Mantenere extbackup “non installato” e la verifica age “solo locale” finché non esistono prove ulteriori.
