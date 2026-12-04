# Checkpoint verificabile SuperBot-Trading — 04/12/2026 16:42 Europe/Rome

> **Novità verificata:** la causa del 403 nella chiusura manuale PAPER da Android è stata confermata con Chromium 159 reale attraverso il connettore vero. La correzione di una riga è salvata in X2, la transizione è stata ricostruita e gli artefatti di prova sono pubblicati nel ramo di rilascio. **Nulla è stato installato sulla VPS, nessun servizio è stato riavviato e il test manuale dell'utente non risulta eseguito.** ETC resta parzialmente aperta secondo l'ultima schermata disponibile.

## Stato consolidato

- **Perimetro:** PAPER e sola documentazione; preservare storici ed EventJournal. Nessuna modifica qui a codice operativo, servizi, Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`, fine pianificata 04/12 13:04:52 UTC. Ultima diagnostica visibile: bot in pausa, budget AI off, servizi 8/8, uscite sane, capitale 2.030,29 USDT, profitto V3 +116,35 USDT (+6,08%) e una posizione ETC residua dopo chiusura parziale automatica. È uno stato puntuale da conversazione/schermata, non un rapporto finale né una verifica VPS indipendente.

## Decisioni, configurazione e rischi

- Completare e testare tutti gli strumenti prima dell'avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza tentativi fail-closed. Budget solo proposto: 5 USD/5 giorni, max 1 USD/giorno; nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario. Non autorizza X2, collaudo X2, manutenzione, reboot o Remote Ops.

## Novità: 403 Android e correzione verificata

- **Causa:** la dashboard rispondeva `Referrer-Policy: no-referrer`; Chromium serializzava `Origin: null` anche per il modulo della stessa pagina. Il connettore V2.1 rifiutava con 403 e la dashboard diretta avrebbe rifiutato come `cross_origin`. I test precedenti usavano una dashboard finta senza questa intestazione.
- **Correzione:** `Referrer-Policy: same-origin` in `evolution-x/evx_dashboard_page.py`; una riga. Restano invariati controllo origine, chiave di chiusura, token monouso, abbinamento, CSP, connettore sul telefono e motore.
- **Browser reale:** Chromium 159, connettore vero e dashboard vera con snapshot/bridge finti. V3 installata stage `529095dc`: prima `Origin: null` -> HTTP 403 e bridge non chiamato; dopo patch -> HTTP 200 e richiesta accodata. Accesso diretto senza chiave e pagine di altra origine con cookie valido restano rifiutati.
- **Test fonte:** 8 nuove prove simulate; 97 prove dashboard/chiusura; transizione 249/249. `null` e origini estranee sono rifiutate prima del token, che non viene consumato. Regressione completa non ripetuta; questo checkpoint ha rieseguito 0 test.
- **V3:** patch di una riga `dashboard-referrer/v3-dashboard-referrer.patch`, SHA-256 `38d211dda0caf772622bbe5e7546f3d90b7276e1fdb9ea7b2f9e3d402634988d`, verificata ma **non applicata**. Nessun comando di aggiornamento a caldo della sola dashboard V3 risulta preparato.
- **X2:** `x2/select-intelligence` @ `232cc10ff9d09ca43f9a228a1b58992af5161b23` (= `d62ba4e` più la correzione). Nuovo stage di transizione `superbot-evx-stage-c18a3a9a0cb18c27`; `transizione.py` SHA-256 `492fc275c3c108ae927a6ce32644875d4508aed1c89dced6a428d2e1c7662d77`; `COMANDO-X2.txt` rigenerato. Il precedente stage `8c0b723511409fdc` è superato e non va usato.
- **Rilascio:** `x2/rilasci` @ `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; contiene il nuovo pacchetto di transizione, prove browser e patch V3. Preparato/pubblicato, non installato.

## Riferimenti, PR e test

- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; X2 aggiornato `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`.
- `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato/NO-GO.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test X2 precedenti: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione ora riconfermata 249/249; due non verdi ambientali. Manutenzione 1.0.1: fonte 77 prove e 9/9 mutazioni.

## Servizi, manutenzione, backup e chiavi

- Manutenzione Ubuntu 1.0.1: pacchetto SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`; gate PAPER canonico, lock, verifiche funzionali e avvisi/reboot fail-closed. Preparata/pubblicata, **non installata**; nessun reboot certificato.
- Ultima schermata: 8/8 servizi e uscite sane, ma non sostituisce un controllo live VPS né prova la continuità successiva.
- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline, non installato; non certifica off-host/restore.
- Chiave age PC: output PowerShell **`ESITO: VERIFICA OK`**, chiave pubblica derivata coincidente. Prova solo la copia cifrata locale, **non il backup VPS**.
- Nessun segreto letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito/provato nelle fonti:** causa 403 riprodotta con browser reale; correzione X2 salvata; test browser/simulati e transizione eseguiti offline; pacchetto di transizione ricostruito e pubblicato.
- **Eseguito qui:** sole letture e aggiornamento documentale doppio.
- **Preparato/non installato:** X2/transizione stage `c18a3a9a0cb18c27`, patch V3, manutenzione 1.0.1, Remote Ops, extbackup.
- **Non eseguito/approvato:** patch V3 sulla VPS, test manuale di chiusura dell'utente, installazione X2/manutenzione, reboot, collaudo X2, spesa, Fable, Remote Ops, off-host, merge `main`, ordini.

## Blocker e istruzioni di ripresa

1. ETC risulta ancora parzialmente aperta: non dichiarare V3 definitivamente chiusa e non avviare manutenzione, reboot o transizione X2.
2. Preservare EventJournal e ottenere un rapporto conclusivo verificabile: chiusura residuo, capitale/equity, P&L realizzato, spesa AI e salute uscite/servizi.
3. Per la chiusura manuale Android distinguere: fix verificato offline e incluso in X2; patch V3 pronta ma non installata; test manuale non eseguito. Non chiedere un test finché la patch non è effettivamente applicata con autorizzazione.
4. Per una futura transizione usare solo stage `c18a3a9a0cb18c27` e verificare SHA completi; lo stage `8c0b723511409fdc` è superato.
5. X2/collaudo restano fermi; Fable off; manutenzione e reboot richiedono autorizzazione separata; nessun LIVE.

