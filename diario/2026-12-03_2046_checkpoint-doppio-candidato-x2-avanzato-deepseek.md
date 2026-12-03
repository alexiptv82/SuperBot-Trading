# Checkpoint verificabile SuperBot-Trading — 03/12/2026 20:46 Europe/Rome

> **Novità verificata:** il ramo candidato `x2/select-intelligence` ora punta a `d62ba4e10c80f673c0db0249567fb92823f07d4d`, lo stesso SHA del ramo di audit DeepSeek. Rispetto al candidato precedente `90475b5…` è avanti di quattro commit e incorpora persistenza di tentativi/cooldown e riuso della lettura dopo riavvio nello stesso slot. Non esiste un nuovo commit di merge: è verificato l’avanzamento del riferimento remoto, non il momento o l’autore dello spostamento. I pacchetti `x2/rilasci` non sono stati rigenerati; nulla risulta installato o attivo.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. In questa esecuzione non sono stati modificati codice operativo, servizi, GitHub Actions o VPS; nessun merge, deploy, reboot, reset, ordine o chiamata API a pagamento.
- **Obiettivo:** un solo portafoglio operativo PAPER, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia; pochi trade selettivi, NO_TRADE valido e uscite/protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Nessun controllo live VPS indipendente in questa esecuzione.
- **Ultima dashboard puntuale disponibile:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e architettura desiderata

- Completare e testare **tutti** gli strumenti prima dell’avvio, senza fretta né punti saltati; Fable è l’ultimo tassello predisposto ma resta spento inizialmente per costo.
- Continuare lo sviluppo principale con Claude Code; Codex resta alternativa già pronta e non deve sostituirlo nel flusso senza decisione esplicita dell’utente.
- Opus resta l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano e gestione; DeepSeek esplora selettivamente; radar, News e Fusion alimentano il quadro. Risk Manager, Guardian, rete D e uscite possono verificare, ridurre o rifiutare.

## Configurazione e rischi: desiderati, implementati, attivi

- **Desiderato/implementato nel candidato PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta config `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Configurazione candidata:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`. DeepSeek max due schede/giro, dodici/giorno e stessa scheda non prima di due ore; opportunità esterne con le stesse protezioni e uscite.
- **Budget soltanto proposto:** 5 USD/5 giorni, massimo 1 USD/giorno e 24 chiamate/giorno: Opus 0,90, DeepSeek 0,10. Fable potrebbe aumentare il tetto e non è autorizzato.
- **Attivo:** non provato. News richiede Ghost 1.1.0; tempi del giro sui mercati esterni, fonti News, SQLite reale, preflight e servizi non sono stati verificati sulla VPS. Fable non è stato provato con chiamata reale.

## Rami, commit, pacchetti e PR verificati

- **Candidato X2 avanzato:** `x2/select-intelligence` @ `d62ba4e10c80f673c0db0249567fb92823f07d4d`; confronto GitHub: quattro commit avanti e zero indietro rispetto a `90475b5af7930b178b710e32cdfa8e450f00aeb1`. File modificati: `explorer.py`, `wiring.py` e relativi test. Il ramo di audit `work/x2-explorer-restart-audit-20261203` punta allo stesso SHA.
- **Catena DeepSeek:** `1b799dfc…` persiste il tentativo prima della chiamata; `9140380a…` collega journal/run; `26cf0909…` aggiunge prove di riavvio/durata; `d62ba4e…` riusa la lettura dopo riavvio nello stesso slot.
- **Base e release:** `main` resta `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; release integrata precedente `9db0977a8d9b9a952253e96c4819011dcd1fb579` resta riferimento documentale. `x2/rilasci` è invariato @ `89340e99a93b93be9a3a9bb9c7c85ac96c3f12bb` e non contiene un nuovo pacchetto per `d62ba4e…`.
- **Pacchetti preparati, non installati:** transizione stage `e21a2817eb6fb626`, SHA-256 `02a394792e8e2bcd6a1d43b669904bbb0ad733dbb73bbac8f79f5b3693769418`; Ghost 1.1.0 SHA-256 `a2e323907777203b5eab2973cb7218a79ff7d0660db3f2a01b6806a869d60f66`.
- **Remote Ops 1.0.1:** invariato @ `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato e NO-GO finché i blocker operativi non sono chiusi.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. CI fonte: run 42681449471, backend 7.003 passed/9 deselected/3 xfailed e frontend 124/124; browser 71/71 è dichiarato da Claude su ambiente effimero e non rieseguito qui.

## Test: fonti e limiti

- Diario GitHub commit `83d5f4ccf0a23e5f74364e033810363713c81dcc`: regressione dichiarata sul candidato precedente, **3.377 superati** e transizione **249/249**; due non verdi ambientali descritti dalla fonte. L’etichetta “21:30 Europe/Rome” è incongruente con il commit remoto delle 18:40:05 Europe/Rome.
- Conversazione accessibile precedente: 9/11 iniziali e 11/11 mirati dopo la correzione DeepSeek. Il checkpoint ha rieseguito **0 test**: non estende automaticamente la regressione 3.377/249 al nuovo head `d62ba4e…` e non certifica SQLite reale o VPS.
- Nessuna conversazione successiva al checkpoint delle 19:48 aggiunge fatti certificabili; la novità deriva dal riferimento GitHub remoto verificato.
- Nessuna prova dimostra edge, sostenibilità economica, tempi del giro, fonti News raggiungibili o funzionamento live.

## Backup, chiavi e servizi

- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma non installato. Non certifica backup off-host o restore VPS.
- **Chiave age sul PC:** output PowerShell esatto **`ESITO: VERIFICA OK`**; confronto della chiave pubblica derivata coincidente. Prova la copia cifrata locale, non presenza, freschezza o ripristinabilità del backup VPS.
- Nessun segreto è stato letto o pubblicato; nessun servizio o stato live VPS è stato controllato.

## Eseguito, preparato, non approvato

- **Eseguito qui:** sole letture e verifiche documentali; doppio aggiornamento del checkpoint.
- **Avanzato nel candidato, non pacchettizzato/installato:** persistenza e ripresa DeepSeek @ `d62ba4e…`.
- **Preparato, non installato:** X2 precedente, transizione, Ghost 1.1.0, radar/DeepSeek/News/Fusion, Profit Guard D, nuova run/restore e Remote Ops 1.0.1.
- **Non approvato/eseguito:** rigenerazione pacchetti, installazione Ghost 1.1.0, `x2`, `collaudo-x2`, spesa, Fable, Remote Ops, extbackup/off-host, merge, deploy, VPS, ordini.

## Blocker e prossime attività

1. Rieseguire test mirati, regressione completa e prova SQLite reale sul nuovo head candidato `d62ba4e…`; non riusare automaticamente i 3.377/249 del candidato precedente.
2. Far revisionare esplicitamente l’avanzamento del candidato e rigenerare transizione/Ghost solo dopo esito verde e approvazione; il pacchetto corrente resta precedente.
3. Dopo il 04/12 13:04:52 UTC verificare fine V3, zero posizioni, pausa/servizi e risultati veri per setup, mercato e costi.
4. Solo dopo autorizzazione: preflight reale, tempi giro, mercati radar, fonti News, budget e fail-closed. Autorizzazioni separate per Ghost 1.1.0, `x2`, `collaudo-x2` e spesa; Fable resta spento.
5. Non installare Remote Ops 1.0.1 o extbackup finché i rispettivi blocker non sono chiusi. RC84 #80 resta draft.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, `X2-INTEGRAZIONE.md`, `x2/rilasci` e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Usare `d62ba4e…` come head corrente del candidato e del ramo audit, ma distinguere sorgente candidata da pacchetto: `x2/rilasci` @ `89340e9…` è precedente e nulla è installato.
3. Trattare 3.377/249, 11/11 e i conteggi RC84 secondo le fonti indicate; 0 test rieseguiti qui. Non inferire PASS completo del nuovo head.
4. Falco/Toro/Brain sono storia comparativa; obiettivo corrente è un portafoglio PAPER adattivo, completo e testato prima dell’avvio.
5. Continuare con Claude Code salvo diversa decisione esplicita; Codex resta alternativa, non cambio automatico di flusso.
6. Non inferire stato VPS, backup off-host, crediti, spesa o edge; non esporre segreti.

---
