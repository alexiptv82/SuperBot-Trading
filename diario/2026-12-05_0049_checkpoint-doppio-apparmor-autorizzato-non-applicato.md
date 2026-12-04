# Checkpoint verificabile SuperBot-Trading — 05/12/2026 00:49 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** dopo il rollback X2, la diagnosi ha attribuito `EXIT_NAMESPACE` a restrizioni AppArmor sugli user namespace non privilegiati, con negazioni `net_admin`/`setpcap`. L'utente ha autorizzato l'installazione di pacchetti e l'aggiornamento AppArmor, ma la simulazione ha mostrato 5 pacchetti nuovi, 2 aggiornamenti e nessuna rimozione mentre le anomalie SuperBot risultavano 8; il prompt `Y/n` è stato quindi annullato/sospeso per una verifica preventiva. **Nessuna modifica risulta applicata.** X2 resta NO-GO; il completamento AppArmor/Codex è rinviato.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessun LIVE, ordine, merge, deploy, GitHub Actions, reboot, reset o API a pagamento eseguito da questo checkpoint.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite/protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **Stato PAPER più recente osservato nella conversazione:** capitale 2.134,47 USDT, zero posizioni, bot in pausa, budget AI disattivato e servizio uscite sano. Il precedente rollback riportava V3 ripristinata, X2 inattiva e 7/8 servizi con Fusion Intelligence fermo; il conteggio servizi non è stato ricertificato dopo la nuova diagnosi. Codex non ha accesso SSH diretto alla VPS.

## Configurazione desiderata, implementata e rischi

- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; Opus propone, DeepSeek esplora, Risk Manager/Guardian/uscite possono ridurre o rifiutare. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente qui. Multi-AI Fusion Brain V2 resta autorizzata soltanto come fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.
- **Implementato/preparato non equivale ad attivo:** X2 stage `c18a3a9a0cb18c27` è stato tentato e ritirato; la correzione Android `same-origin` è nel ramo X2 ma la patch V3 non risulta applicata. Il gap reale `EXIT_NAMESPACE` dimostra che i test offline non coprivano l'interazione AppArmor/bubblewrap dell'ambiente VPS.

## Diagnosi successiva al rollback

- La conversazione riporta come confermata la negazione AppArmor di capacità `net_admin`/`setpcap` nel profilo `unprivileged_userns`, coerente con il fallimento bubblewrap nel configurare il loopback e con `EXIT_NAMESPACE` del servizio Fusion Intelligence. Non viene qui esposto alcun dettaglio di accesso VPS.
- L'utente ha autorizzato pacchetti e aggiornamento AppArmor. Prima della conferma finale, la simulazione ha indicato 5 nuovi pacchetti, 2 aggiornamenti AppArmor, 0 rimozioni; contemporaneamente lo stato SuperBot riportava 8 anomalie.
- Per prudenza il prompt di installazione è stato annullato/sospeso. La verifica successiva richiesta è soltanto read-only (`stato` e dettaglio blocchi/anomalie). **Non risultano pacchetti installati, profili AppArmor aggiornati, riavvii o nuovo tentativo X2.**
- Ultimo stato: correzione AppArmor/Codex rinviata; X2 NO-GO; 8 anomalie da classificare prima di procedere. Non assumere che la diagnosi equivalga a una correzione installata o che il servizio Intel sia tornato sano.

## Riferimenti, PR e test verificati

- `SuperBot-Trading/diario` prima di questa scrittura: `c3773ae7e786c247552fa7a24d96d9af00da388f`.
- Evolution-X: `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Test X2 fonte: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è comunque fallito con `EXIT_NAMESPACE`. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni; installata dopo correzione permessi e reboot riuscito con kernel `6.8.0-151` secondo la conversazione. Questo checkpoint ha rieseguito 0 test.

## Servizi, backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- La conversazione mostra la voce “backup verificato”, ma questo checkpoint non la interpreta come prova di backup esterno, freschezza o ripristinabilità.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o restore off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** manutenzione 1.0.1 e reboot secondo la conversazione; tentativo X2 e rollback V3; diagnosi read-only AppArmor; simulazione pacchetti. **Preparato/non attivo:** X2, Remote Ops, extbackup, patch V3. **Autorizzato ma non applicato:** installazione pacchetti/aggiornamento AppArmor. **Non approvato/eseguito:** nuovo tentativo X2, collaudo, provider/spesa, Fable, off-host, merge `main`, ordini.

## Blocker, prossime attività e istruzioni di ripresa

1. Partire da questo checkpoint; non inventare chat perse né stato live VPS. Considerare X2 inattiva e il test X2 NO-GO finché non esiste una verifica finale esplicita.
2. Prima di ogni modifica, completare la lettura delle 8 anomalie e distinguere blocchi attesi da errori reali; conservare l'output senza segreti.
3. Solo dopo esito pulito e nuova conferma coerente con l'autorizzazione: valutare pacchetti/AppArmor; verificare esattamente cosa cambia, poi servizi, uscite, PAPER, pausa, zero posizioni e budget off. Non accorpare un eventuale nuovo tentativo X2.
4. Se si riprova X2, usare soltanto lo stage `c18a3a9a0cb18c27`, preservare EventJournal/storici e richiedere verifica funzionale completa inclusa Fusion Intelligence; rollback automatico obbligatorio al primo fallimento.
5. Acquisire journal/rapporto finale verificabile per V3 e per ogni transizione; controllare SHA completi, PR e stato di installazione. Mantenere extbackup “non installato” e la verifica age “solo locale” finché non esistono prove ulteriori.
