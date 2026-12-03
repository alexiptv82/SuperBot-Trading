# Checkpoint verificabile SuperBot-Trading — 03/12/2026 22:51 Europe/Rome

> **Novità verificata documentalmente:** il diario GitHub registra che il proprietario ha installato Ghost 1.1.0 e che Claude ha svolto una verifica operativa in sola lettura. I primi giri di posizionamento, notizie e Ghost risultano conclusi con successo; le 14 fonti News sono state raggiunte al primo giro, con un singolo timeout CISA gestito come fonte indisponibile. È inoltre documentato un riavvio automatico precedente dei servizi EVX, causato dagli aggiornamenti Ubuntu alle 06:11 UTC, non attribuito al Ghost. Questo checkpoint non ha avuto accesso alla VPS e non ripete né estende quella verifica.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. In questa esecuzione non sono stati modificati codice operativo, servizi, GitHub Actions o VPS; nessun merge su `main`, deploy, reboot, reset, ordine o chiamata API a pagamento.
- **Obiettivo:** un solo portafoglio operativo PAPER, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia; pochi trade selettivi, NO_TRADE valido e uscite/protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. La fonte diary/Claude riferisce runner, uscite, bridge, intel, forecast e observer attivi senza ulteriori riavvii dalle 06:12 UTC e nessun allarme post-installazione Ghost; non è una verifica VPS eseguita qui.
- **Ultima dashboard puntuale disponibile:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e architettura desiderata

- Completare e testare **tutti** gli strumenti prima dell’avvio, senza fretta né punti saltati; Fable è l’ultimo tassello predisposto ma resta spento inizialmente per costo.
- Continuare lo sviluppo principale con Claude Code; Codex resta alternativa già pronta e non deve sostituirlo nel flusso senza decisione esplicita dell’utente.
- Opus resta l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano e gestione; DeepSeek esplora selettivamente; radar, News e Fusion alimentano il quadro. Risk Manager, Guardian, rete D e uscite possono verificare, ridurre o rifiutare.
- L’installazione Ghost è attribuita al proprietario e risulta completata prima di questa esecuzione. Non autorizza automaticamente avvio X2, collaudo, spesa, modifiche agli aggiornamenti automatici o Remote Ops.

## Configurazione e rischi: desiderati, implementati, attivi

- **Desiderato/implementato nel candidato PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta config `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Configurazione candidata:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`. DeepSeek max due schede/giro, dodici/giorno e stessa scheda non prima di due ore; opportunità esterne con le stesse protezioni e uscite.
- **Persistenza DeepSeek implementata:** tentativo scritto nel journal prima della chiamata; limiti ripresi a ogni riavvio, anche oltre mezzanotte UTC; lettura già salvata riusata nello stesso slot; journal illeggibile/non scrivibile = nessuna chiamata.
- **Budget soltanto proposto:** 5 USD/5 giorni, massimo 1 USD/giorno e 24 chiamate/giorno: Opus 0,90, DeepSeek 0,10. Fable potrebbe aumentare il tetto e non è autorizzato.
- **Attivo secondo la fonte:** Ghost 1.1.0 e i suoi timer/raccoglitori. **Non attivo:** X2 e il collaudo X2. Tempi completi del giro X2 sui 18 mercati esterni, preflight, spesa e Fable restano non provati.

## Ghost 1.1.0: installazione e verifica documentate

- Fonte primaria di questo checkpoint: voce `STATO.md` aggiunta dal commit diario `3480bf12e9dd71cdd3c14f3ca999a02a00b9cf60`, basata sulla verifica read-only di Claude.
- Installazione registrata il 03/12/2026 20:17:53 UTC: 13 passi dichiarati riusciti, 40 file copiati, prime righe di posizionamento prodotte; impronte delle sei unità dichiarate coincidenti con il registro e codice installato dichiarato identico al pacchetto Ghost 1.1.0.
- Primi giri programmati dichiarati riusciti: posizionamento, raccolta notizie e Ghost. Le notizie hanno raggiunto 14 fonti al primo giro e prodotto un file corrente con eventi selezionati; un timeout CISA è stato isolato senza bloccare il resto.
- Risorse riferite dalla fonte: circa 1,5–1,7 GB RAM disponibile e 5,2 GB disco libero; picco memoria per unità non misurato perché la contabilità systemd non era attiva.
- Limite esplicito: stato interno del Ghost e alcuni log non erano leggibili dall’utente agente; l’integrità è attestata dall’installatore e dagli esiti dei servizi, non da una lettura completa indipendente.

## Rami, commit, pacchetti e PR verificati

- **Codice definitivo X2:** `d62ba4e10c80f673c0db0249567fb92823f07d4d`. `x2/select-intelligence` resta `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`, un solo commit documentale avanti.
- **Base:** `main` invariato @ `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`. Nessun merge su `main`.
- **Rilascio definitivo:** `x2/rilasci` invariato @ `4d19addcdf8fd5fbffe255ab2ea8cc47df3c6040`; stage `superbot-evx-stage-8c0b723511409fdc`; `transizione.py` SHA-256 `f6a02f424dc0309737d1874ade4f7a4c112c628250e4e4a45b48abb1d72b5ca3`.
- **Ghost 1.1.0:** SHA-256 pacchetto `a2e323907777203b5eab2973cb7218a79ff7d0660db3f2a01b6806a869d60f66`; ora documentato come installato dal proprietario e operativo nei primi giri.
- **Remote Ops 1.0.1:** invariato @ `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato e NO-GO finché i blocker operativi non sono chiusi.
- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. CI fonte: run 42681449471, backend 7.003 passed/9 deselected/3 xfailed e frontend 124/124; browser 71/71 è dichiarato da Claude su ambiente effimero e non rieseguito qui.

## Test: fonti e limiti

- Correzione DeepSeek, fonte diario/Claude: 5/5 mutazioni e **37/37** mirati su esploratore, runner e radar.
- Regressione completa, fonte diario/Claude: **3.383 superati** sul codice `d62ba4e…`; transizione **249/249**. Due non verdi dichiarati ambientali: `test_evx_intel` e `test_v3_rc_brain2000`, quest’ultimo dichiarato 5/5 isolato.
- Ghost: verifica operativa read-only della fonte con primi timer e 14 fonti News; nessun test o controllo VPS rieseguito da questo checkpoint.
- Questo checkpoint ha rieseguito **0 test**. Nessuna prova dimostra edge, sostenibilità economica, tempi del giro X2 o funzionamento LIVE.

## Anomalia aggiornamenti automatici

- La fonte ha rilevato che il 03/12 alle 06:11 UTC gli aggiornamenti Ubuntu hanno riavviato i servizi EVX durante V3; i servizi sono ripartiti senza errori, ma il riavvio non era documentato.
- È stata proposta, ma **non approvata né applicata**, un’esclusione dei servizi SuperBot dal riavvio automatico o una finestra di manutenzione concordata. Non attribuire l’evento al Ghost e non modificare il sistema senza autorizzazione separata.

## Backup, chiavi e servizi

- **Backup esterno:** `work/extbackup-bot-stopped-20261109` invariato @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma non installato. Non certifica backup off-host o restore VPS.
- **Chiave age sul PC:** output PowerShell esatto **`ESITO: VERIFICA OK`**; confronto della chiave pubblica derivata coincidente. Prova la copia cifrata locale, non presenza, freschezza o ripristinabilità del backup VPS.
- Nessun segreto è stato letto o pubblicato da questo checkpoint.

## Eseguito, preparato, non approvato

- **Eseguito nelle fonti:** installazione Ghost 1.1.0 da parte del proprietario e verifica operativa read-only di Claude; X2 definitivo e transizione restano pubblicati.
- **Eseguito qui:** sole letture e verifiche documentali; doppio aggiornamento del checkpoint.
- **Preparato, non installato/avviato:** X2 definitivo, transizione `8c0b…`, radar/DeepSeek/News/Fusion, Profit Guard D, nuova run/restore e Remote Ops 1.0.1. Il raccoglitore Ghost è l’eccezione ora installata.
- **Non approvato/eseguito:** `x2`, `collaudo-x2`, spesa, Fable, Remote Ops, extbackup/off-host, modifica needrestart/aggiornamenti, merge su `main`, deploy aggiuntivi, ordini.

## Blocker e prossime attività

1. Monitorare senza modifiche i giri Ghost/News e registrare eventuali errori, inclusi timeout di fonti; non confondere disponibilità del raccoglitore con validazione dell’edge.
2. Attendere la fine dichiarata della V3 il 04/12/2026 13:04:52 UTC; verificare realmente zero posizioni, pausa/servizi e risultati per setup, mercato e costi.
3. Decidere separatamente se proteggere i servizi dai riavvii automatici e con quale finestra; nessuna modifica è autorizzata da questo checkpoint.
4. Ottenere autorizzazioni distinte per comando `x2`, avvio `collaudo-x2` e budget. Fable resta spento.
5. Nel preflight autorizzato misurare tempi giro, 18 mercati radar, fonti News, budget e fail-closed. Remote Ops/extbackup restano non installati; RC84 #80 resta draft.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, `evolution-x/X2-INTEGRAZIONE.md`, `x2/rilasci` e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Distinguere: Ghost 1.1.0 documentato come installato e operativo nei primi giri; X2/collaudo non avviati; codice `d62ba4e…`, testa documentale `2d4eb0c…`, artefatti `4d19add…`, `main` invariato.
3. Trattare stato VPS/servizi come risultato della fonte diary/Claude, non come controllo effettuato da questo checkpoint. Non inventare letture o log mancanti.
4. Trattare 37/37, 3.383 e 249/249 secondo le fonti indicate; 0 test rieseguiti qui. Non inferire profitto o funzionamento LIVE.
5. Falco/Toro/Brain sono storia comparativa; obiettivo corrente è un portafoglio PAPER adattivo, completo e testato prima dell’avvio.
6. Non inferire backup off-host, crediti o spesa; non esporre segreti.

---
