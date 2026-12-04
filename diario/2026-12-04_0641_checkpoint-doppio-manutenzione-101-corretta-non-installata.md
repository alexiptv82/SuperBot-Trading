# Checkpoint verificabile SuperBot-Trading — 04/12/2026 06:41 Europe/Rome

> **Novità verificata:** la manutenzione Ubuntu 1.0.0, mai installata, è stata sostituita dalla **1.0.1** dopo una revisione ChatGPT. Il nuovo pacchetto aggiunge blocco sullo stato canonico PAPER, mutua esclusione, verifiche funzionali e gestione fail-closed degli avvisi/reboot. Riferimenti: `x2/manutenzione` @ `1d86cde950fb3580f1d7ab8a764995ba40abfa11`, `x2/rilasci` @ `5e9ebce132eb37f1b3c8cf89d5c294b3bdf399e3`. **Nulla installato; nessun reboot; nessun accesso VPS da questo checkpoint.**

## Stato consolidato

- **Perimetro:** PAPER e sola documentazione; storici ed EventJournal da preservare. Nessuna modifica qui a codice operativo, servizi, Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite/protezioni indipendenti dall’AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma poi 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT ~−86 USD/−1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`, fine collaudo dichiarata 04/12 13:04:52 UTC. Stato servizi/Ghost proviene dal diario/Claude, non da una verifica live qui.
- **Ultima dashboard disponibile:** 03/12 08:54:17 UTC: capitale 1.982,91, equity 1.954,28, realizzato −17,09, aperto stimato −28,63, P&L giornaliero +112,99 USDT, sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni, configurazione e rischi

- Completare/testare tutti gli strumenti prima dell’avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza tentativi fail-closed. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario. Non autorizza X2, collaudo X2, manutenzione, reboot o Remote Ops.

## Manutenzione Ubuntu 1.0.1: preparata, non installata

- La revisione della 1.0.0 ha richiesto quattro correzioni prima dell’installazione; la 1.0.0 non è mai stata installata.
- **Gate canonico:** manutenzione/reboot solo con PAPER verificato, bot in pausa, zero posizioni, zero chiusure in coda, budget AI non autorizzato/assente e stato non critico; non verificabile = stop.
- **Mutua esclusione:** lock persistente; una manutenzione alla volta e controllo periodico che non sovrascrive lo stato.
- **Verifica funzionale:** stati attesi per runner/uscite/bridge, watchdog e heartbeat dopo riavvio, controllo finale canonico con uscite sane e bot ancora fermo.
- **Avvisi e reboot fail-closed:** senza avviso iniziale consegnato non si tocca nulla; esiti distinti se manca l’avviso finale; reboot solo dopo avviso consegnato e con esito del comando controllato.
- Fonte diario/Claude: **77 prove** (26 nuove, incluse condizioni negative) e **9/9 mutazioni** rilevate; nessun file del motore X2 modificato fuori `manutenzione/`. Questo checkpoint ha rieseguito **0 test**.
- Pacchetto `superbot-manutenzione-1.0.1.tar.gz` SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`; `x2/rilasci` @ `5e9ebce132eb37f1b3c8cf89d5c294b3bdf399e3`.
- Stato provato: preparato/pubblicato, non installato. Applicazione e possibile reboot kernel richiedono autorizzazione separata dopo V3 e prima di X2.

## Riferimenti, PR e test

- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; X2 definitivo `d62ba4e10c80f673c0db0249567fb92823f07d4d`; `x2/select-intelligence` `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`.
- Transizione X2 precedente invariata: stage `8c0b723511409fdc`, SHA-256 `f6a02f424dc0309737d1874ade4f7a4c112c628250e4e4a45b48abb1d72b5ca3`.
- `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato/NO-GO.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test X2 fonte invariati: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; due non verdi ambientali. Nessun edge dimostrato.

## Servizi, backup, chiavi e stato delle modifiche

- Ghost 1.1.0: fonte precedente con primi giri riusciti, 14 fonti News e timeout CISA gestito; nessun controllo VPS indipendente qui.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline, non installato; non certifica off-host/restore.
- Chiave age PC: output PowerShell **`ESITO: VERIFICA OK`**, chiave pubblica derivata coincidente. Prova solo la copia cifrata locale, **non il backup VPS**.
- **Eseguito nelle fonti:** Ghost installato/verificato; manutenzione 1.0.1 sviluppata, testata e pubblicata. **Qui:** sole letture e doppio checkpoint.
- **Preparato/non installato:** X2/transizione, manutenzione 1.0.1, Remote Ops, extbackup. **Non approvato/eseguito:** installazione manutenzione, reboot kernel, X2/collaudo, spesa, Fable, Remote Ops, off-host, merge `main`, ordini.
- Nessun segreto letto o pubblicato.

## Blocker e ripresa

1. Usare questo checkpoint e le fonti append-only; non inventare chat o stato VPS.
2. Verificare sempre SHA completi di `main`, X2, manutenzione, rilasci, Remote Ops, PR #2, RC84 #80 ed extbackup.
3. Attendere il termine V3 e una verifica conclusiva documentata.
4. Solo con autorizzazione separata: installare/verificare manutenzione 1.0.1 e decidere il reboot kernel; controllare rollback, servizi e allarmi.
5. X2/collaudo restano fermi; Fable off; preservare EventJournal e storici. Distinguere desiderato, implementato, preparato e attivo.

