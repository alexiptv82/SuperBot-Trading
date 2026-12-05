# Checkpoint verificabile SuperBot-Trading — 05/12/2026 01:44 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** dopo il checkpoint delle 00:49, la configurazione alternativa Codex/ChatGPT con la VPS e GitHub risulta completata e collaudata; Claude Code Max e lo storico risultano recuperati, con Remote Control verificato. L'utente ha confermato «perfetto collegamento fatto✅» e ha deciso che **Claude Code resta lo sviluppatore principale finché è attivo Max; Codex/ChatGPT è soltanto l'alternativa**. Questa novità riguarda gli strumenti di lavoro: **SuperBot non è stato modificato né ritentato**; X2 resta NO-GO con Intel bloccato.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun LIVE, ordine, merge, deploy del bot, GitHub Actions, reboot, reset o API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, NO_TRADE valido, uscite/protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Stato PAPER riportato:** capitale 2.134,47 USDT, zero posizioni, bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel resta bloccato, Forecast risulta ripartito e Fusion dipende da Intel. X2 è NO-GO; V3 resta il riferimento ripristinato dal rollback. Lo stato proviene dalla conversazione esecutrice, non da una verifica live autonoma di questo checkpoint.

## Decisioni utente, configurazione e rischi

- Flusso di lavoro deciso: Claude Code Max principale; Codex/ChatGPT alternativa per continuità e futura eventuale migrazione. Non usare il completamento del collegamento come autorizzazione a cambiare app, bot o strategia.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8.
- Candidato: x2_news=on, x2_radar=opus, x2_explorer=deepseek, x2_director=off, Profit Guard D rete; Opus propone, DeepSeek esplora, Risk Manager/Guardian/uscite possono ridurre o rifiutare. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente qui. Multi-AI Fusion Brain V2 resta autorizzata soltanto come fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Configurazione strumenti completata

- La conversazione riporta Bubblewrap 0.9.0, profilo AppArmor caricato e restrizione user namespace attiva; sandbox workspace-write verificata con 3/3 prove positive. Questo certifica il percorso di lavoro alternativo riportato, non la salute di Fusion Intelligence.
- È stata configurata una chiave dedicata per l'accesso GitHub e il collegamento è stato verificato. La fonte segnala **scrittura abilitata**: funzionale, ma da mantenere sotto revisione di minimo privilegio. Nessun valore, fingerprint, token, percorso o dettaglio di accesso viene conservato nel checkpoint pubblico.
- Codex risulta operativo verso VPS/GitHub secondo la conversazione. Claude Code e lo storico risultano recuperati; Remote Control verificato. Resta da configurare la riconnessione automatica dopo reboot.
- Il precedente stato “installazione AppArmor sospesa” è quindi superato per la configurazione strumenti. Non va però reinterpretato come fix X2: nessun nuovo tentativo X2, nessuna modifica al bot, nessun collaudo operativo e nessuna riattivazione Intel risultano eseguiti.

## Riferimenti, PR e test verificati

- SuperBot-Trading/diario prima di questa scrittura: b1bc46d65beefc80c70bdf7034c50034c43999fb.
- Evolution-X: main 903aca25ed5706cb653f0db7a5dfe40b7f5fa771; x2/select-intelligence 232cc10ff9d09ca43f9a228a1b58992af5161b23; x2/manutenzione 1d86cde950fb3580f1d7ab8a764995ba40abfa11; x2/rilasci 3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b; x2/remote-ops b601bf8adf2e72a20b4236035df8553aaf5fe285.
- Evolution-X PR #2: open/draft/non merged, head 80e4d784ece611ca6c4104ae49e069778d9a2cfa, base 903aca25ed5706cb653f0db7a5dfe40b7f5fa771.
- RC84 PR #80: open/draft/non merged, head 0e29a73a36f668643da4088178bacb8616a45ac0, base 1e64684b9d813aad1ca1c7d344872333e451fd05. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Test X2 fonte: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è comunque fallito con EXIT_NAMESPACE. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni. Nuova sandbox strumenti: 3/3 secondo la conversazione. Questo checkpoint ha rieseguito 0 test.

## Servizi, backup, chiavi e stato modifiche

- Stato servizi più recente riportato: 7/8, uscite sane, Intel bloccato, Forecast ripartito; Fusion non sana perché dipende da Intel. Non dichiarare 8/8 né X2 pronta.
- Extbackup work/extbackup-bot-stopped-20261109 @ 3dc2116a08058f57fc14b695431f6e3fa1a1ca45: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- La voce conversazionale “backup verificato” non prova backup esterno, freschezza o ripristinabilità.
- Chiave age sul PC: output PowerShell esatto **ESITO: VERIFICA OK** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o restore off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** configurazione sandbox/AppArmor per gli strumenti, chiave GitHub dedicata, verifica Codex VPS/GitHub, recupero Claude Code/storico e Remote Control secondo la conversazione. **Preparato/non attivo:** X2, Remote Ops, extbackup, patch V3. **Non eseguito:** nuovo tentativo X2, modifica bot, collaudo, riattivazione Intel, riconnessione automatica post-reboot, provider/spesa, Fable, off-host, merge main, ordini.

## Blocker, prossime attività e istruzioni di ripresa

1. Riprendere lo sviluppo con Claude Code Max come canale principale; usare Codex soltanto come alternativa. Non confondere infrastruttura pronta con bot pronto.
2. X2 resta NO-GO: prima di un nuovo tentativo occorre diagnosticare/correggere Intel e provare Fusion nel medesimo ambiente, mantenendo PAPER in pausa, zero posizioni, budget off, uscite sane e rollback automatico.
3. Configurare e verificare separatamente la riconnessione automatica dopo reboot, senza riavviare o modificare il bot in assenza di autorizzazione.
4. Riesaminare il privilegio di scrittura della chiave GitHub dedicata e limitarlo al minimo necessario, senza registrare segreti nel repository o nel diario.
5. Se si riprova X2, usare soltanto stage c18a3a9a0cb18c27, preservare EventJournal/storici e acquisire un rapporto finale con servizi, Intel/Fusion, capitale, posizioni, budget e rollback.
6. Mantenere extbackup “non installato” e la verifica age “solo locale” finché non esistono prove ulteriori.
