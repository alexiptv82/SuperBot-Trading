# Checkpoint verificabile SuperBot-Trading — 04/12/2026 15:45 Europe/Rome

> **Novità verificata dalle conversazioni recenti accessibili:** dopo l'orario previsto di termine V3, una diagnostica/schermata condivisa intorno alle 15:40 mostrava **bot in pausa**, budget AI disattivato, servizi **8/8**, uscite sane, capitale **2.030,29 USDT**, profitto V3 **+116,35 USDT (+6,08%)** e **una posizione ETC ancora aperta**. L'utente ha poi chiarito che il take profit automatico aveva chiuso solo una parte di ETC e che il residuo era rimasto aperto. Questo prova uno stato puntuale mostrato nella conversazione, **non** un rapporto finale, una chiusura completa o una verifica VPS indipendente.

## Stato consolidato

- **Perimetro:** PAPER e sola documentazione; preservare storici ed EventJournal. Nessuna modifica qui a codice operativo, servizi, Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`, fine pianificata 04/12 13:04:52 UTC. Il termine è trascorso; lo stato puntuale successivo è quello sopra. Non dichiarare V3 conclusa definitivamente finché il residuo ETC non è chiuso e non esiste un rapporto finale/documentazione del journal.

## Decisioni, configurazione e rischi

- Completare e testare tutti gli strumenti prima dell'avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza tentativi fail-closed. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario. Non autorizza X2, collaudo X2, manutenzione, reboot o Remote Ops.
- La conversazione interpreta il comportamento ETC come chiusura parziale più gestione automatica del residuo; il checkpoint **non** certifica parametri esatti di 1R/1,5R/2R senza una fonte tecnica aggiuntiva.

## Riferimenti, PR e test verificati alle 15:45

- `SuperBot-Trading/diario` invariato a `a462dce06c5ef249eda6340bf1f799bd94663ac2` prima di questa scrittura.
- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; X2 definitivo `d62ba4e10c80f673c0db0249567fb92823f07d4d`; `x2/select-intelligence` `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`.
- `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `5e9ebce132eb37f1b3c8cf89d5c294b3bdf399e3`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test X2 fonte invariati: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; due non verdi ambientali. Manutenzione 1.0.1: fonte 77 prove e 9/9 mutazioni. Questo checkpoint ha rieseguito **0 test**.
- Nessun commit Evolution-X successivo alle 14:00 UTC trovato dalla ricerca GitHub al momento del controllo; la correzione del connettore inviata a Claude Cloud resta **in lavorazione/non verificata** e non è registrata come eseguita.

## Manutenzione, servizi, backup e chiavi

- Manutenzione Ubuntu 1.0.1: pacchetto `superbot-manutenzione-1.0.1.tar.gz`, SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`; gate PAPER canonico, lock, verifiche funzionali e avvisi/reboot fail-closed. Preparata/pubblicata, **non installata**; nessun reboot certificato.
- La schermata recente mostra 8/8 servizi e uscite sane, ma non sostituisce un controllo live VPS né prova la continuità successiva.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline, non installato; non certifica off-host/restore.
- Chiave age PC: output PowerShell **`ESITO: VERIFICA OK`**, chiave pubblica derivata coincidente. Prova solo la copia cifrata locale, **non il backup VPS**.
- Nessun segreto letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito/provato nelle fonti:** Ghost 1.1.0 installato; manutenzione 1.0.1 sviluppata/testata/pubblicata; V3 ha raggiunto l'orario pianificato e la diagnostica successiva mostra pausa, budget AI off, 8/8 servizi, uscite sane, profitto e una posizione ETC residua dopo chiusura parziale.
- **Eseguito qui:** sole letture e aggiornamento documentale doppio.
- **Preparato/non installato:** X2/transizione, manutenzione 1.0.1, Remote Ops, extbackup; correzione connettore inviata a Claude ma non ancora verificata su commit/test/installazione.
- **Non approvato/eseguito:** installazione manutenzione, reboot kernel, X2/collaudo, spesa, Fable, Remote Ops, off-host, merge `main`, ordini manuali.

## Blocker e istruzioni di ripresa

1. Non dichiarare V3 chiusa o senza posizioni: l'ultima prova puntuale mostra ETC residua aperta dopo take profit parziale.
2. Lasciare bot in pausa e budget AI disattivato; non aprire X2, manutenzione o altre attività operative finché la posizione residua non risulta chiusa e il journal finale non è preservato.
3. Acquisire un rapporto conclusivo verificabile: posizione/equity/capitale, chiusura ETC residua, P&L realizzato, spesa AI, EventJournal e salute uscite/servizi. Non inferire valori successivi dalla schermata delle 15:40.
4. Verificare sempre gli SHA completi di `main`, X2, manutenzione, rilasci, Remote Ops, PR #2, RC84 #80 ed extbackup.
5. Solo con autorizzazione separata: installare/verificare manutenzione 1.0.1 e decidere il reboot; X2/collaudo restano fermi, Fable off, EventJournal e storici preservati.

