# Checkpoint verificabile SuperBot-Trading — 03/12/2026 21:45 Europe/Rome

> **Novità verificata:** la correzione DeepSeek è stata accettata nel candidato X2, la regressione completa è stata dichiarata conclusa sul codice `d62ba4e10c80f673c0db0249567fb92823f07d4d` e la transizione definitiva è stata pubblicata. Il ramo candidato ora termina in `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`, commit soltanto documentale figlio di `d62ba4e…`; `x2/rilasci` è avanzato a `4d19addcdf8fd5fbffe255ab2ea8cc47df3c6040`. Nulla risulta installato, attivato o speso; V3 e `main` restano intatti.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. In questa esecuzione non sono stati modificati codice operativo, servizi, GitHub Actions o VPS; nessun merge su `main`, deploy, reboot, reset, ordine o chiamata API a pagamento.
- **Obiettivo:** un solo portafoglio operativo PAPER, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia; pochi trade selettivi, NO_TRADE valido e uscite/protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Nessun controllo live VPS indipendente in questa esecuzione.
- **Ultima dashboard puntuale disponibile:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e architettura desiderata

- Completare e testare **tutti** gli strumenti prima dell’avvio, senza fretta né punti saltati; Fable è l’ultimo tassello predisposto ma resta spento inizialmente per costo.
- Continuare lo sviluppo principale con Claude Code; Codex resta alternativa già pronta e non deve sostituirlo nel flusso senza decisione esplicita dell’utente.
- Opus resta l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano e gestione; DeepSeek esplora selettivamente; radar, News e Fusion alimentano il quadro. Risk Manager, Guardian, rete D e uscite possono verificare, ridurre o rifiutare.
- Il messaggio utente **“ok procedi”** ha portato all’integrazione documentata, alla regressione e alla rigenerazione del pacchetto. Non viene interpretato come autorizzazione a installare Ghost/X2, avviare il collaudo, usare la VPS o spendere.

## Configurazione e rischi: desiderati, implementati, attivi

- **Desiderato/implementato nel candidato PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta config `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Configurazione candidata:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`. DeepSeek max due schede/giro, dodici/giorno e stessa scheda non prima di due ore; opportunità esterne con le stesse protezioni e uscite.
- **Persistenza DeepSeek implementata:** tentativo scritto nel journal prima della chiamata; limiti ripresi a ogni riavvio, anche oltre mezzanotte UTC; lettura già salvata riusata nello stesso slot; journal illeggibile/non scrivibile = nessuna chiamata.
- **Budget soltanto proposto:** 5 USD/5 giorni, massimo 1 USD/giorno e 24 chiamate/giorno: Opus 0,90, DeepSeek 0,10. Fable potrebbe aumentare il tetto e non è autorizzato.
- **Attivo:** non provato. News richiede Ghost 1.1.0; tempi del giro sui 18 mercati esterni, fonti News, preflight e servizi non sono stati verificati sulla VPS. Fable non è stato provato con chiamata reale.

## Rami, commit, pacchetti e PR verificati

- **Codice definitivo X2:** `d62ba4e10c80f673c0db0249567fb92823f07d4d`, ottenuto aggiungendo quattro commit di persistenza/riavvio al candidato precedente `90475b5…`. Il ramo `x2/select-intelligence` è ora `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`, un solo commit documentale avanti rispetto a `d62ba4e…` (`evolution-x/X2-INTEGRAZIONE.md`).
- **Catena DeepSeek:** `1b799dfc…` persiste il tentativo prima della chiamata; `9140380a…` collega journal/run; `26cf0909…` aggiunge prove di riavvio/durata; `d62ba4e…` riusa la lettura dopo riavvio nello stesso slot. Il ramo audit resta sullo SHA `d62ba4e…`.
- **Base:** `main` invariato @ `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`. Nessun merge su `main`.
- **Rilascio definitivo:** `x2/rilasci` @ `4d19addcdf8fd5fbffe255ab2ea8cc47df3c6040`; stage `superbot-evx-stage-8c0b723511409fdc`; `transizione.py` SHA-256 `f6a02f424dc0309737d1874ade4f7a4c112c628250e4e4a45b48abb1d72b5ca3`.
- **Ghost 1.1.0:** invariato, SHA-256 `a2e323907777203b5eab2973cb7218a79ff7d0660db3f2a01b6806a869d60f66`; preparato, non installato.
- **Remote Ops 1.0.1:** invariato @ `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato e NO-GO finché i blocker operativi non sono chiusi.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. CI fonte: run 42681449471, backend 7.003 passed/9 deselected/3 xfailed e frontend 124/124; browser 71/71 è dichiarato da Claude su ambiente effimero e non rieseguito qui.

## Test: fonti e limiti

- **Verifica correzione DeepSeek, fonte diario/Claude:** cinque mutazioni mirate tutte rilevate; **37/37** su esploratore, runner e radar.
- **Regressione completa, fonte diario/Claude:** su copia pulita del codice `d62ba4e…`, un file alla volta, **3.383 superati**; transizione **249/249**. Due non verdi dichiarati ambientali e uguali alla tornata precedente: `test_evx_intel` per autorizzazione reale presente durante V3 e `test_v3_rc_brain2000` per cartella temporanea nel lotto, dichiarato 5/5 da solo.
- Gli SHA, il documento integrato, il ramo release e le impronte del pacchetto sono verificati direttamente su GitHub. Questo checkpoint ha rieseguito **0 test** e non certifica SQLite/VPS o l’esecuzione della transizione.
- Nessuna prova dimostra edge, sostenibilità economica, tempi del giro, fonti News raggiungibili o funzionamento live.

## Backup, chiavi e servizi

- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma non installato. Non certifica backup off-host o restore VPS.
- **Chiave age sul PC:** output PowerShell esatto **`ESITO: VERIFICA OK`**; confronto della chiave pubblica derivata coincidente. Prova la copia cifrata locale, non presenza, freschezza o ripristinabilità del backup VPS.
- Nessun segreto è stato letto o pubblicato; nessun servizio o stato live VPS è stato controllato.

## Eseguito, preparato, non approvato

- **Eseguito nelle fonti:** fast-forward del candidato fino a `d62ba4e…`, commit documentale `2d4eb0c…`, regressione dichiarata e pubblicazione della transizione definitiva su `x2/rilasci` @ `4d19add…`.
- **Eseguito qui:** sole letture e verifiche documentali; doppio aggiornamento del checkpoint.
- **Preparato, non installato:** X2 definitivo, transizione `8c0b…`, Ghost 1.1.0, radar/DeepSeek/News/Fusion, Profit Guard D, nuova run/restore e Remote Ops 1.0.1.
- **Non approvato/eseguito:** installazione Ghost 1.1.0, `x2`, `collaudo-x2`, spesa, Fable, Remote Ops, extbackup/off-host, merge su `main`, deploy, VPS, ordini.

## Blocker e prossime attività

1. Attendere la fine dichiarata della V3 il 04/12/2026 13:04:52 UTC; verificare realmente zero posizioni, pausa/servizi e risultati per setup, mercato e costi.
2. Ottenere autorizzazioni distinte per installazione Ghost 1.1.0, comando `x2`, avvio `collaudo-x2` e budget. Fable resta spento.
3. Nel preflight autorizzato misurare tempi giro, 18 mercati radar, raggiungibilità fonti News, budget e fail-closed; non dedurre operatività dalla sola regressione offline.
4. Non installare Remote Ops 1.0.1 o extbackup finché i rispettivi blocker non sono chiusi. RC84 #80 resta draft.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, `evolution-x/X2-INTEGRAZIONE.md`, `x2/rilasci` e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Distinguere: codice di rilascio `d62ba4e…`; testa del ramo candidato `2d4eb0c…` solo documentale; artefatti definitivi `4d19add…`; `main` invariato.
3. Trattare 37/37, 3.383 e 249/249 come risultati dichiarati dalla fonte diario/Claude; 0 test rieseguiti qui. Non inferire VPS, installazione o profitto.
4. Falco/Toro/Brain sono storia comparativa; obiettivo corrente è un portafoglio PAPER adattivo, completo e testato prima dell’avvio.
5. Continuare con Claude Code salvo diversa decisione esplicita; Codex resta alternativa, non cambio automatico di flusso.
6. Non inferire backup off-host, crediti, spesa o edge; non esporre segreti.

---
