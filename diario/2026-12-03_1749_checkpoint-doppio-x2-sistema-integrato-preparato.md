# Checkpoint verificabile SuperBot-Trading — 03/12/2026 17:49 Europe/Rome

> **Novità verificata:** il sistema integrato X2 è stato pubblicato su Evolution-X: radar/Fusion entrano nel quadro di Opus, DeepSeek è esploratore selettivo, News usa il nuovo Ghost 1.1.0 e Fable resta spento. Configurazione e pacchetti sono **preparati ma non installati né attivi**; nessuna modifica VPS, avvio X2, chiamata AI, spesa, merge o ordine è provata.

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica di codice operativo, deploy, GitHub Action, reboot, reset, ordine o API a pagamento eseguita da questo checkpoint.
- **Obiettivo trading:** un solo portafoglio operativo, cervello adattivo e Risk Manager indipendente. Media direzionale 200–300 USDT netti/giorno dopo costi, mai quota o garanzia. Raggiunto il target: pausa, size ridotte o prosecuzione selettiva; uscite e protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, collaudo dichiarato fino al 04/12/2026 13:04:52 UTC. Nessun controllo live VPS indipendente in questa esecuzione.
- **Dashboard puntuale:** schermate del 03/12 08:54:17 UTC mostravano capitale 1.982,91, equity 1.954,28, realizzato complessivo −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, con sei chiusure 3/3. Non prova stato successivo o edge.

## X2 integrato: desiderato, implementato, non eseguito

- **Decisione utente:** completare il progetto per collaudare tutti gli strumenti collegati, non soltanto Opus; conservare le capacità V3 sui mercati esterni e usare DeepSeek come esploratore selettivo.
- **Mandato:** Opus resta l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano, frequenza e gestione; Risk Manager, Guardian, rete D e uscite possono verificare, ridurre o rifiutare.
- **Configurazione PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (circa 100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Impronta config integrata dichiarata `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Collegamenti pubblicati:** radar → Opus; radar → DeepSeek → Opus; Fusion/Signal Lab/Market Event Memory → quadro Opus; News → raccoglitore Ghost 1.1.0; direttore Fable con tetto massimo di una analisi/giorno se un giorno autorizzato; sonda e transizione aggiornate.
- **Configurazione implementata nel ramo:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`. DeepSeek: massimo due schede per giro, dodici al giorno e stessa scheda non prima di due ore; le opportunità esterne restano soggette alle stesse protezioni e uscite.
- **Componenti non decisionali:** Smart AI Router, Opportunity Discovery e Adaptive Selectivity restano in osservazione; Ghost V3 basato sulle vecchie proposte DeepSeek è inattivo in X2. Il Ghost interno X2 continua a misurare candidati e piani; il Ghost prospettico resta separato.
- **Memoria:** la nuova run parte con memoria intelligence vuota nella propria cartella; la V3 e il suo journal restano archiviati/intatti e consultabili in sola lettura.

## Budget e stato dei servizi

- **Budget invariato proposto:** 5 giorni, 5 USD complessivi, massimo 1 USD/giorno e 24 chiamate/giorno. Ripartizione documentata: Opus 0,90 USD/giorno, DeepSeek esploratore 0,10; radar, News, Fusion e Ghost senza chiamate AI.
- **Fable:** predisposto ma `off`. Una chiamata di terzo livello richiederebbe fino a circa 0,50 USD e potrebbe portare il tetto Claude a circa 1,40 USD/giorno: non autorizzato e non incluso nel collaudo iniziale.
- **News:** codice `on` nella configurazione integrata, ma in pratica richiede installazione e funzionamento del raccoglitore Ghost 1.1.0; senza servizio resta non disponibile e il trading deve rimanere invariato.
- **Nessun servizio verificato:** tempi del giro con 18 mercati esterni, raggiungibilità fonti e prima raccolta News sono ancora da misurare nella sonda/preflight reale. Nessuna installazione o attivazione VPS è provata.

## Pacchetti e release verificati

- **Ramo X2:** `x2/select-intelligence` @ `90475b5af7930b178b710e32cdfa8e450f00aeb1`; commit integrato di rilascio `9db0977a8d9b9a952253e96c4819011dcd1fb579`. `main` resta `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Transizione integrata:** stage `e21a2817eb6fb626`, SHA-256 `02a394792e8e2bcd6a1d43b669904bbb0ad733dbb73bbac8f79f5b3693769418`; preparata, non eseguita.
- **Ghost 1.1.0:** pacchetto con raccoglitori del posizionamento e delle notizie, SHA-256 `a2e323907777203b5eab2973cb7218a79ff7d0660db3f2a01b6806a869d60f66`; sostituisce la 1.0.0 per il sistema integrato, ma non è installato.
- **Ramo artefatti:** `x2/rilasci` @ `89340e99a93b93be9a3a9bb9c7c85ac96c3f12bb`; la vecchia transizione `4b3786ca…` e Ghost 1.0.0 restano solo come riferimenti precedenti.
- **Remote Ops 1.0.1:** invariato a `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato e non necessario all’avvio. Resta **NO-GO installazione** finché compatibilità sandbox/transizione, provenienza, precheck PAPER, rollback e prova reale non sono chiusi con evidenze.

## PR, backup e chiavi

- **Evolution-X PR #2:** open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Nessun merge/deploy.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` verificato identico a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non certifica backup off-host o restore VPS.
- **Chiave age sul PC:** output PowerShell esatto **`ESITO: VERIFICA OK`**; chiave pubblica derivata coincidente. Prova la copia cifrata locale, non presenza, freschezza o ripristinabilità del backup VPS.
- Nessuna chiave privata, passphrase, token, credenziale o dettaglio utile all’accesso VPS è stato letto o pubblicato.

## Test: fonti e limiti

- Conversazione accessibile: 108 test del collegamento dichiarati verdi; sonda pre-avvio e collaudo integrato dichiarati passati; prova a secco Ghost 1.1.0 dichiarata positiva. Il pacchetto e i commit sono ora verificati su GitHub.
- La regressione finale era stata avviata in background nell’ultimo messaggio accessibile, ma non è disponibile un esito conclusivo verificabile. Questo checkpoint ha rieseguito **0 test**.
- Radar precedente: 101 test dichiarati; Remote Ops 1.0.1: 40 dichiarati; X2 release precedente: 3.316 verdi e transizione 249/249. Sono fonti distinte, non somme e non prove di profitto.
- Nessun test dimostra edge, sostenibilità economica, tempi reali del giro, fonti News raggiungibili o corretto funzionamento sulla VPS.

## Eseguito, preparato, non approvato

- **Eseguito qui:** lettura delle copie, verifica di commit, configurazione, pacchetti, PR e branch; doppio aggiornamento documentale.
- **Pubblicato/preparato, non installato:** sistema integrato X2, transizione `e21a…`, Ghost 1.1.0, radar/DeepSeek/News/Fusion, Profit Guard D, nuova run/restore e Remote Ops 1.0.1.
- **Approvato in passato ma superato dal nuovo pacchetto:** Ghost 1.0.0; non installato. L’installazione di Ghost 1.1.0 richiede un via libera distinto.
- **Non approvato/eseguito:** `x2`, `collaudo-x2`, spesa, Fable, installazione Ghost 1.1.0, Remote Ops, extbackup/off-host, merge, deploy, VPS, ordini.

## Blocker e prossime attività

1. Attendere esito verificabile della regressione finale del sistema integrato; non dedurre PASS dal solo pacchetto pubblicato.
2. Dopo il 04/12 13:04 UTC verificare fine V3, zero posizioni, pausa/servizi e risultati veri per setup, mercato e costi.
3. Eseguire preflight reale della transizione integrata solo dopo autorizzazione: tempi giro, 18 mercati radar, fonti News, budget e fail-closed; nessuna chiamata a pagamento prima del via libera.
4. Autorizzazioni separate per installazione Ghost 1.1.0, `x2`, `collaudo-x2` e spesa 5/1/24.
5. Lasciare Fable spento finché non esistono dati e una nuova autorizzazione al possibile aumento di budget.
6. Non installare Remote Ops 1.0.1 finché i blocker NO-GO non sono chiusi. RC84 #80 ed extbackup restano invariati.

## Istruzioni di ripresa per un’altra AI

1. Leggere `STATO.md`, questo checkpoint, `X2-INTEGRAZIONE.md`, il ramo `x2/rilasci` e l’ultima versione di `ULTIMO-STATO-SUPERBOT.md`; verificare gli SHA remoti.
2. Stato corrente X2: head `90475b5…`, release integrata `9db0977…`, stage `e21a…`, Ghost 1.1.0 `a2e323…`; tutto pubblicato ma non installato.
3. Config implementata: Opus trader, DeepSeek esploratore, radar/News/Fusion collegati, Profit Guard D; Fable off. Distinguere desiderato/configurato da attivo sulla VPS.
4. Non dichiarare conclusa la regressione finale senza un esito successivo verificabile; 108 test e dry-run sono dichiarazioni della conversazione, non test rieseguiti qui.
5. Falco/Toro/Brain sono storia comparativa; l’architettura obiettivo è un solo portafoglio PAPER adattivo con Risk Manager indipendente.
6. Non inferire VPS, backup off-host, crediti, spesa o edge; non esporre segreti.
