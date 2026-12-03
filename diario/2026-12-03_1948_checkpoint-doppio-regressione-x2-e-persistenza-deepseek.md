# Checkpoint verificabile SuperBot-Trading — 03/12/2026 19:48 Europe/Rome

> **Novità verificate:** è ora disponibile l’esito dichiarato della regressione del candidato X2 integrato; inoltre una correzione separata rende persistenti tentativi/cooldown dell’esploratore DeepSeek e riusa la lettura dopo un riavvio nello stesso slot. La correzione è su un ramo di lavoro, **non** nel candidato `x2/select-intelligence`, non nei pacchetti di rilascio e non sulla VPS. Nulla è stato installato, attivato, unito o speso.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica operativa, merge, deploy, GitHub Action, VPS, reboot, reset, ordine o API a pagamento è stata eseguita da questo checkpoint.
- **Obiettivo:** un solo portafoglio operativo PAPER, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia; pochi trade selettivi, con NO_TRADE valido e uscite/protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Nessun controllo live VPS indipendente in questa esecuzione.
- **Dashboard puntuale:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e architettura desiderata

- Completare e testare **tutti** gli strumenti prima dell’avvio, senza fretta né punti saltati; Fable è l’ultimo tassello predisposto ma resta spento inizialmente per costo.
- Continuare lo sviluppo principale con Claude Code; Codex resta alternativa già pronta e non deve sostituirlo nel flusso senza una decisione esplicita dell’utente, per evitare di stravolgere il progetto.
- Opus resta l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano e gestione; DeepSeek esplora selettivamente; radar, News e Fusion alimentano il quadro. Risk Manager, Guardian, rete D e uscite possono verificare, ridurre o rifiutare.

## Configurazione X2: implementata ma non attiva

- **PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta config `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Configurazione candidata:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`. DeepSeek max due schede/giro, dodici/giorno, stessa scheda non prima di due ore; opportunità esterne con le stesse protezioni e uscite.
- **Budget proposto invariato:** 5 USD/5 giorni, massimo 1 USD/giorno e 24 chiamate/giorno: Opus 0,90, DeepSeek 0,10; radar/News/Fusion/Ghost zero AI. Fable potrebbe richiedere fino a circa 0,50 USD e un tetto Claude di circa 1,40 USD/giorno: aumento non autorizzato.
- **Servizi:** News richiede Ghost 1.1.0; tempi del giro sui 18 mercati esterni, fonti News e preflight reale non sono stati verificati sulla VPS. Fable non è stato provato con chiamata reale.

## Rami, commit e pacchetti verificati

- **Candidato X2 invariato:** `x2/select-intelligence` @ `90475b5af7930b178b710e32cdfa8e450f00aeb1`; release integrata `9db0977a8d9b9a952253e96c4819011dcd1fb579`; `main` resta `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Correzione DeepSeek separata:** `work/x2-explorer-restart-audit-20261203` @ `d62ba4e10c80f673c0db0249567fb92823f07d4d`, quattro commit avanti rispetto a `90475b5…`. Catena verificata: persistenza del tentativo prima della chiamata (`1b799dfc…`), collegamento journal/run (`9140380a…`), test riavvio/durata (`26cf0909…`), riuso della lettura dopo riavvio nello stesso slot (`d62ba4e…`). **Non unita** nel candidato X2 e non inclusa nei pacchetti.
- **Transizione candidata:** stage `e21a2817eb6fb626`, SHA-256 `02a394792e8e2bcd6a1d43b669904bbb0ad733dbb73bbac8f79f5b3693769418`; preparata, non eseguita.
- **Ghost 1.1.0:** SHA-256 `a2e323907777203b5eab2973cb7218a79ff7d0660db3f2a01b6806a869d60f66`; ramo `x2/rilasci` invariato @ `89340e99a93b93be9a3a9bb9c7c85ac96c3f12bb`; non installato.
- **Remote Ops 1.0.1:** invariato @ `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato e non necessario all’avvio; resta NO-GO finché sandbox/transizione, provenienza, precheck, rollback e prova reale non sono chiusi.

## Test: fonti e limiti

- Diario GitHub, commit `83d5f4ccf0a23e5f74364e033810363713c81dcc`: regressione dichiarata su copia pulita di `9db0977…`, **3.377 superati** e transizione **249/249**. Due non verdi dichiarati ambientali: `test_evx_intel` per autorizzazione reale presente durante V3 e `test_v3_rc_brain2000` per cartella temporanea condivisa; quest’ultimo dichiarato 5/5 da solo.
- La voce è etichettata “03/12/2026 21:30 Europe/Rome”, ma il commit remoto è delle 17:40:05 UTC, cioè 18:40:05 Europe/Rome, anteriore a questo checkpoint. L’etichetta 21:30 è quindi incongruente e non viene usata come ora probatoria.
- Conversazione accessibile: primi test di persistenza DeepSeek 9/11, poi correzione e 11/11 mirati dichiarati; il commit `d62ba4e…` aggiunge il caso di riavvio nello stesso slot. I file e gli SHA sono verificati su GitHub, ma questo checkpoint ha rieseguito **0 test** e non certifica SQLite reale o VPS.
- Nessuna prova dimostra edge, sostenibilità economica, tempi del giro, fonti News raggiungibili o funzionamento live.

## PR, backup e chiavi

- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` identico a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma non installato. Non certifica backup off-host o restore VPS.
- **Chiave age sul PC:** output PowerShell esatto **`ESITO: VERIFICA OK`**; chiave pubblica derivata coincidente. Prova la copia cifrata locale, non presenza, freschezza o ripristinabilità del backup VPS.
- Nessuna chiave privata, passphrase, token, credenziale o dettaglio utile all’accesso VPS è stato letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito qui:** sole letture e verifiche documentali; doppio aggiornamento del checkpoint.
- **Pubblicato/preparato, non installato:** candidato X2, transizione, Ghost 1.1.0, radar/DeepSeek/News/Fusion, Profit Guard D, nuova run/restore e Remote Ops 1.0.1.
- **Preparato su ramo di lavoro, non integrato:** persistenza e ripresa DeepSeek @ `d62ba4e…`.
- **Non approvato/eseguito:** integrazione del ramo DeepSeek nel candidato, installazione Ghost 1.1.0, `x2`, `collaudo-x2`, spesa, Fable, Remote Ops, extbackup/off-host, merge, deploy, VPS, ordini.

## Blocker e prossime attività

1. Far revisionare e integrare in modo esplicito il ramo `work/x2-explorer-restart-audit-20261203` nel candidato X2; rieseguire regressione e prova SQLite reale dopo l’integrazione.
2. Dopo il 04/12 13:04:52 UTC verificare fine V3, zero posizioni, pausa/servizi e risultati veri per setup, mercato e costi.
3. Solo dopo autorizzazione: preflight reale della transizione, tempi giro, 18 mercati radar, fonti News, budget e fail-closed; nessuna chiamata a pagamento prima del via libera.
4. Autorizzazioni separate per Ghost 1.1.0, `x2`, `collaudo-x2` e spesa; Fable resta spento.
5. Non installare Remote Ops 1.0.1 finché i blocker NO-GO non sono chiusi. RC84 #80 ed extbackup restano invariati.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, `X2-INTEGRAZIONE.md`, `x2/rilasci`, il ramo DeepSeek `work/x2-explorer-restart-audit-20261203` e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Distinguere il candidato X2 (`90475b5…` / `9db0977…`) dalla correzione DeepSeek (`d62ba4e…`): la seconda non è integrata né pacchettizzata.
3. Trattare 3.377/249 e 11/11 come risultati dichiarati dalle rispettive fonti; 0 test rieseguiti qui. Non usare la datazione futura 21:30 come prova temporale.
4. Falco/Toro/Brain sono storia comparativa; obiettivo corrente è un portafoglio PAPER adattivo, completo e testato prima dell’avvio.
5. Continuare con Claude Code salvo diversa decisione esplicita dell’utente; Codex resta alternativa, non cambio automatico di flusso.
6. Non inferire VPS, backup off-host, crediti, spesa o edge; non esporre segreti.
