# Checkpoint verificabile SuperBot-Trading — 04/12/2026 22:52 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** l'utente ha approvato la nuova roadmap del laboratorio Multi-AI SHADOW e, separatamente, ha autorizzato **soltanto l'installazione della manutenzione Ubuntu 1.0.1**. Il tentativo di manutenzione ha superato i precheck, ma il test Telegram è fallito per un errore di permessi locali; l'installatore ha eseguito il rollback automatico. **Stato finale dichiarato: manutenzione non installata, nessun reboot, X2 non installato né avviato.** Questo checkpoint non ha effettuato accesso diretto alla VPS.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica qui a codice operativo, servizi, Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`. La conversazione recente riporta run conclusa, capitale finale 2.134,47 USDT e zero posizioni. Il precheck manutenzione ha nuovamente riportato zero posizioni, pausa, budget AI disattivato, 8/8 servizi e uscite sane; sono esiti della sequenza conversazionale, non letture live indipendenti di questo checkpoint.

## Decisioni utente e roadmap

- Completare e testare tutti gli strumenti prima dell'avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- **Roadmap Multi-AI SHADOW approvata:** laboratorio esterno e separato da X2 per audit/fattibilità, due AI gratuite, doppio backtest e ricerca storica. L'approvazione della roadmap non autorizza modifiche operative implicite.
- Restano fuori autorizzazione: integrazione in X2, provider/API a pagamento, 128 voti AI, APInex, download massivi, backtest operativo sulla VPS, nuove spese, PAPER/LIVE del laboratorio o modifica della strategia attiva.
- **Autorizzazione manutenzione:** limitata alla sola 1.0.1. Reboot kernel e installazione/avvio X2 restano decisioni separate e non autorizzate da quel messaggio.

## Tentativo manutenzione Ubuntu 1.0.1

- Pacchetto verificato prima del tentativo: `superbot-manutenzione-1.0.1.tar.gz`, SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`.
- Precheck riportato dalla conversazione: PAPER, zero posizioni, bot in pausa, budget AI disattivato, 8/8 servizi, uscite sane e backup verificato. Non è una verifica VPS ripetuta da questo checkpoint.
- Il test Telegram dell'installatore è fallito con `[Errno 13] Permission denied`. Causa riportata: `umask 077` ha lasciato directory del programma/versione con permessi `0700`, non attraversabili dall'utente non-root del servizio. Non è stato attribuito a Telegram o alle credenziali.
- L'installatore ha ritirato automaticamente l'installazione: timer e nuovi file risultano rimossi dal rollback. Stato dichiarato: **non installata**.
- Le eventuali modifiche residue dopo il rollback devono ancora essere confermate con una verifica read-only dedicata; non assumere pulizia perfetta oltre quanto riportato.
- Nessun reboot eseguito; X2, collaudo PAPER e servizi operativi non sono stati avviati o modificati dalla sequenza. Non confondere “tentata e ritirata” con “installata”.

## Configurazione e rischi: desiderato versus implementato

- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato X2: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza tentativi fail-closed. Budget soltanto proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario; non è stato verificato live qui. Non autorizza X2, collaudo X2, reboot o Remote Ops.
- Correzione chiusura Android: `Referrer-Policy: same-origin` in `evolution-x/evx_dashboard_page.py`; prova reale sul telefono dell'utente non ancora documentata.

## Riferimenti, PR e test verificati alle 22:52 Europe/Rome

- SuperBot-Trading `diario` prima di questo checkpoint: `e7ee10f2b6e2811fc52cb9646d937713eab3365f`; `STATO.md` blob `8c24d3d49061d25e546916d07ab72b47b910d484`; checkpoint precedente blob `cdd5dde64590a2974ba91c852db12f9d1af86c72`.
- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- Stage X2 valido `superbot-evx-stage-c18a3a9a0cb18c27`; `transizione.py` SHA-256 `492fc275c3c108ae927a6ce32644875d4508aed1c89dced6a428d2e1c7662d77`. Non usare il precedente stage `8c0b723511409fdc`.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test fonte X2: 5/5 mutazioni, 37/37 mirati, regressione 3.383; dashboard/chiusura 97 e transizione 249/249. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni dichiarate dalla fonte; il tentativo reale ha aggiunto un esito negativo non coperto: errore di attraversamento directory per l'utente servizio. Questo checkpoint ha rieseguito 0 test.

## Backup, chiavi e stato delle modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host.
- Patch V3 dashboard SHA-256 `38d211dda0caf772622bbe5e7546f3d90b7276e1fdb9ea7b2f9e3d402634988d`: verificata ma non applicata.
- **Eseguito nelle fonti:** V3 riportata conclusa; roadmap SHADOW approvata; tentativo manutenzione 1.0.1 seguito da rollback. **Preparato/non installato:** X2/transizione, manutenzione 1.0.1 dopo il ritiro, Remote Ops, extbackup, patch V3. **Non approvato/eseguito:** reboot, X2/collaudo, spesa, provider, Fable, Remote Ops, off-host, merge `main`, ordini.
- Nessun segreto letto o pubblicato.

## Blocker, prossime attività e istruzioni di ripresa

1. Partire da questo checkpoint e dalle voci append-only; non inventare chat perse o stato VPS.
2. Verificare in sola lettura che il rollback manutenzione abbia rimosso ogni file/unità/timer nuovo e che configurazioni originali e servizi siano invariati.
3. Correggere e testare offline il problema di permessi della manutenzione; non ritentare l'installazione senza nuova autorizzazione esplicita.
4. Acquisire il journal finale V3 per confermare indipendentemente capitale finale, zero posizioni e zero richieste pendenti.
5. Tenere il laboratorio Multi-AI separato da X2 e a costo zero; roadmap approvata non significa deploy o integrazione.
6. Reboot e installazione/avvio X2 richiedono autorizzazioni separate. Prima di ogni transizione verificare zero posizioni, zero richieste di chiusura, PAPER, budget non autorizzato, uscite sane, rollback e allarmi.
7. Preservare EventJournal e storici; distinguere sempre desiderato, implementato, preparato, tentato/ritirato, installato e attivo.
