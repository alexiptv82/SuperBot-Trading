# Checkpoint verificabile SuperBot-Trading — 04/12/2026 20:50 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** V3 è ora riportata conclusa con capitale finale **2.134,47 USDT** e **zero posizioni**. È inoltre stata proposta Multi-AI Fusion Brain V2, ma l'utente ha autorizzato **soltanto audit in sola lettura e progetto di fattibilità, costo 0 USD**. Nessuna integrazione in X2, installazione, collaudo, provider o spesa è autorizzata. Queste informazioni provengono dalla conversazione recente; questo checkpoint non ha effettuato accesso alla VPS e non le presenta come verifica live indipendente.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica qui a codice operativo, servizi, Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`. La conversazione recente riporta ora la run conclusa, capitale finale 2.134,47 USDT e zero posizioni. Prima di questa novità, l'ultima schermata documentava bot in pausa, budget AI off, servizi 8/8, uscite sane, capitale 2.030,29 USDT, profitto V3 +116,35 USDT (+6,08%) e residuo ETC dopo take profit parziale. Il dato finale supera quel punto intermedio, ma non include qui journal finale o controllo VPS indipendente.

## Decisioni utente e nuova proposta SHADOW

- Completare e testare tutti gli strumenti prima dell'avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- **Multi-AI Fusion Brain V2:** autorizzati soltanto audit read-only e fattibilità, costo 0 USD. La valutazione disponibile propone, con GO condizionato, un laboratorio esterno `SHADOW` separato da X2 per due AI gratuite, doppio backtest e ricerca storica.
- **Esplicitamente non autorizzato:** modificare o rallentare X2, attivare provider/API, scaricare massivamente dati, eseguire backtest operativi, usare 128 voti AI, adottare APInex, sostenere spese, modificare repository/strategia/VPS, avviare PAPER o LIVE. Serve futura autorizzazione esplicita.
- Nessun risultato del laboratorio deve essere trattato come edge o promosso in X2 prima di dati, criteri e revisione separata.

## Configurazione e rischi: desiderato versus implementato

- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato X2: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza dei tentativi fail-closed. Budget soltanto proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario; non è stato verificato live qui. Non autorizza X2, collaudo X2, manutenzione, reboot o Remote Ops.
- Correzione chiusura Android: `Referrer-Policy: same-origin` in `evolution-x/evx_dashboard_page.py`; controlli di origine, chiave di chiusura, token monouso, abbinamento, CSP, connettore sul telefono e motore invariati. La prova reale sul telefono dell'utente non risulta documentata.

## Riferimenti, PR e test verificati alle 20:50 Europe/Rome

- SuperBot-Trading `diario` head `662452e14e20ea1dc7494f0e17f5516020d2f9bb`; `STATO.md` blob `55a9f689e5e1ca7aca4efb7b0ee11fa5d18ecd7f`; checkpoint precedente blob `f7ef72bcef5ca3631e614c18faf1dc16201fc89e`.
- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- X2: stage valido `superbot-evx-stage-c18a3a9a0cb18c27`; `transizione.py` SHA-256 `492fc275c3c108ae927a6ce32644875d4508aed1c89dced6a428d2e1c7662d77`. Il precedente stage `8c0b723511409fdc` è superato e non va usato.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test fonte X2: 5/5 mutazioni, 37/37 mirati, regressione 3.383; per la correzione dashboard 8 nuove prove simulate, 97 dashboard/chiusura e transizione 249/249. Questo checkpoint ha rieseguito 0 test; la regressione completa non è stata ripetuta dopo la singola riga dashboard.

## Servizi, backup, chiavi e stato delle modifiche

- Stato servizi più recente disponibile prima della conclusione V3: runner in pausa, budget AI disarmato, uscite sane e 8/8 servizi; era una schermata, non una lettura live di questo checkpoint. Lo stato successivo dei servizi non è certificato qui.
- Manutenzione Ubuntu 1.0.1: preparata/pubblicata, non installata; pacchetto SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`; fonte 77 prove e 9/9 mutazioni. Nessun reboot autorizzato o eseguito qui.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host.
- Patch V3 dashboard SHA-256 `38d211dda0caf772622bbe5e7546f3d90b7276e1fdb9ea7b2f9e3d402634988d`: verificata ma non applicata; nessun hot-update preparato o autorizzato.
- **Eseguito nelle fonti:** V3 riportata conclusa e Ghost installato dal proprietario. **Preparato/non installato:** X2/transizione, manutenzione 1.0.1, Remote Ops, extbackup, patch V3. **Solo proposto/audit:** laboratorio Multi-AI SHADOW. **Non approvato/eseguito:** installazioni, reboot, X2/collaudo, spesa, provider, Fable, Remote Ops, off-host, merge `main`, ordini.
- Nessun segreto letto o pubblicato.

## Blocker, prossime attività e istruzioni di ripresa

1. Partire da questo checkpoint e dalle voci append-only; non inventare chat perse o stato VPS.
2. Acquisire, prima di dichiarare la V3 chiusa in modo indipendente, journal/rapporto finale verificabile che confermi zero posizioni, capitale finale e assenza di richieste pendenti.
3. Tenere il laboratorio Multi-AI completamente separato da X2: solo audit/fattibilità read-only a costo zero finché non arriva nuova autorizzazione.
4. Solo con autorizzazioni distinte: installare/verificare manutenzione 1.0.1, decidere il reboot kernel, quindi eventualmente installare/collaudare X2 con stage `c18a3a9a0cb18c27`. Non accorpare le autorizzazioni.
5. Prima di qualsiasi transizione verificare zero posizioni, zero richieste di chiusura, PAPER, budget non autorizzato, uscite sane, rollback e allarmi. Preservare EventJournal e storici.
6. Verificare sempre SHA completi di `main`, X2, manutenzione, rilasci, Remote Ops, PR #2, RC84 #80 ed extbackup; distinguere desiderato, implementato, preparato, installato e attivo.
