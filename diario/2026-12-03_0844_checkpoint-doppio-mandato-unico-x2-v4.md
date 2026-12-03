# Checkpoint verificabile SuperBot-Trading — 03/12/2026 08:44 Europe/Rome

> Novità consolidata: il mandato utente è stato rettificato in modo esplicito verso **un solo portafoglio PAPER e un solo cervello adattivo**, senza cinque portafogli/multi-arena né configurazioni rigide a priori. Capitale, leva, margine, numero e durata delle operazioni devono emergere dalla ricerca; 5.000 USDT non implica leva più bassa né un unico trade. X2 è avanzata a `0c857c9afd24cef96a99d9c2022d93998691199d` con Opus trader, market intelligence, Fable nello stesso perimetro di spesa e pacchetti di rilascio/rollback preparati. **Nulla installato o eseguito; nessuna spesa AI; nessun edge validato.**

## Stato consolidato per la ripresa

- **Perimetro:** documentazione e laboratorio esclusivamente PAPER; preservare storici ed EventJournal. Nessun passaggio a denaro reale autorizzato.
- **Tre portafogli storici, non nuova architettura operativa:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **Mandato utente più recente:** un solo portafoglio operativo PAPER, un cervello adattivo e Risk Manager indipendente; capitale iniziale da determinare tramite ricerca (2.000–5.000 USDT o altro). Nessuna quota giornaliera, cinque portafogli, multi-arena, leva/margine/numero/durata dei trade prefissati o profili strategici rigidi.
- **Obiettivo di ricerca:** avvicinarsi quanto più possibile a circa 200 USDT netti medi al giorno, senza garanzia né obbligo giornaliero. L'esempio di un singolo trade da 300–400 USDT con leva elevata illustra una possibile strada, non una configurazione approvata. Il criterio finale resta rendimento netto sostenibile per unità di rischio, non il raggiungimento forzato della quota.
- **Filosofia:** il sistema deve scegliere dinamicamente esposizione, leva, margine, numero/durata delle operazioni, gestione e protezione profitti in base alle opportunità; `NO_TRADE` resta valido. Ricerca e Risk Manager devono trovare il percorso migliore senza allentare arbitrariamente i limiti di sicurezza.

## Configurazione desiderata vs preparata

- **Desiderata:** singolo portafoglio adattivo, nessuna arena, nessuna martingala o quota di trade, selezione opportunistica, protezioni indipendenti e possibilità di cambiare strategia senza reset degli storici.
- **Preparata nel ramo X2:** Opus come trader del pilota: LONG/SHORT/NO_TRADE; può seguire un candidato, rovesciarlo (`ai_contrario`) o proporre un ingresso autonomo (`ai_setup`). Stop, dimensione e leva restano competenza del Risk Manager.
- **Fail-closed del pilota:** se Opus non è disponibile per assenza di autorizzazione, tetto o errore, il pilota AI non apre; il quantitativo continua separatamente nel Ghost. Non confondere questa scelta con il vecchio assetto “DeepSeek principale/Claude consulente”, che non è la configurazione preparata per X2 V4.
- **Ragionamento a evento:** `medium` con un evento, `high` con almeno due; eventi includono candidati, regime, volatilità, movimento ampio, variazioni di posizionamento e ronda ogni quattro ore. `xhigh`/`max` non usati perché non verificati sul percorso.
- **Convinzione non probabilità:** il profilo resta Dinamico finché non esistono almeno 30 decisioni concluse ad alta convinzione con R medio ≥ +0,10. Esiti non maturati sono esclusi dal tabellone, non convertiti in zero o `NO_TRADE`.
- **Market intelligence:** spread, book imbalance, funding, open interest, long/short conti, flusso a mercato, età delle misure, variazioni confrontabili, struttura, correlazione BTC, regime, memoria e occasioni mancate sono passati allo stratega come contesto, non come regole automatiche.
- **Fable:** collegato come modello sperimentale `C_FABLE`/direttore di terzo livello usando lo stesso perimetro Anthropic e lo stesso tetto root-only; non è un secondo fornitore con budget autonomo. La forma reale della richiesta e i crediti disponibili non sono stati verificati con una chiamata.
- **Versione:** X2 destinata al pilota è denominata V4, figlia di V3. V3 resta la baseline dichiarata installata e non risulta modificata.

## Repository, rami e PR verificati

- **SuperBot-Trading `diario`:** HEAD sorgente prima di questo checkpoint `6a39c0060089ebc2d43183f7a7ce724d2d0b5b79`; aggiunge la voce `diario/2026-12-03_0838_x2-opus-trader-fable-rilascio.md` (blob `4e59bc7fadc6df96e8dfea1466a39d37a141733b`) e aggiorna `STATO.md` (blob prima di questo checkpoint `c38b8ae9cc8420c97bb04ab742fda21accded4ee`).
- **Evolution-X `main`:** invariato a `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Evolution-X `x2/select-intelligence`:** avanzata a `0c857c9afd24cef96a99d9c2022d93998691199d`. Il checkpoint Evolution X delle 08:15 osservava ancora `dd331674be7e6ba3dc6b7e36d5e4c275fee4a711`; il nuovo HEAD include i comandi di rilascio `x2` e `rollback-x2` e 239 prove dichiarate.
- **Evolution-X PR #2:** open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, 135 commit. È separata dal ramo X2.
- **RC84 PR #80:** open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; test sintetici dichiarati scritti ma non eseguiti indipendentemente secondo la PR.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non prova backup off-host o restore.

## Pacchetti e transizione: preparati, non eseguiti

- **Ghost/raccoglitore:** pacchetto deterministico `x2-ghost-0c857c9afd24.tar.gz`, 280 file, SHA-256 `6266d64e6d4e5fbdbf5e90ea59941178a1c6493fb22c4c8e423abeaacbf62cc4`; comando unico locale preparato ma **non eseguito**. La fonte riferisce prova a secco sulla VPS; questo checkpoint non l'ha verificata live.
- **Transizione X2:** comandi `x2` e `rollback-x2` preparati; stage `fa7d93ca9489d245`, commit di rilascio `9030c51a`, impronta parziale di `transizione.py` documentata. Previsti installazione codice, sonda senza spesa e attivazione V4 solo dopo fine collaudo V3 e autorizzazione.
- **Manca:** comando `collaudo-x2`, durata del collaudo e autorizzazione definitiva dei tetti. Senza questi elementi non esiste avvio approvato.
- **Tetti incorporati nella proposta, non autorizzati:** 5 USD totale, 1 USD/giorno, 24 chiamate/giorno. Nessuna chiamata a pagamento eseguita; disponibilità crediti non verificata.
- **Rollback:** ritorno strategico a V3 senza reset; storici/EventJournal da preservare.

## Ghost prospettico e test

- Regole Ghost congelate a `5f497abf36162e8a2cbe247e6b74ccbd373eb599`; criteri: minimo 60 giorni e 200 candidati; R netto medio ≥ +0,10; t robusto ≥3 per strategia o ≥2,5 portafoglio; ogni blocco completo di 30 giorni positivo; media ≤0 = esclusione.
- Prima esecuzione manuale alle 06:20 UTC: 13 candidati (S2×5, S6×8), catena integra, zero esiti conclusi. Ghost automatico non installato; nessun verdetto.
- Fonte 08:38: 62 + 204 prove verdi nelle ultime due esecuzioni, parzialmente sovrapposte; transizione 239 verdi, 9 nuove X2. Questo checkpoint ha eseguito **0 test**: numeri attribuiti alla fonte, non sommati come suite unica.
- Difetto dichiarato corretto prima della consegna: con `umask 077` il codice estratto da root non era leggibile dall'utente del servizio.
- Nessun edge X2 validato. M2/M3 provano coerenza/parità del motore, non redditività. E28 sulla leva dinamica resta esclusa.

## Servizi, chiavi e stato operativo

- **V3 PAPER:** ultimo stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, finestra fino al 04/12/2026 13:04:52 UTC. Stato corrente non verificato live in questa esecuzione.
- **VPS:** nessuna operazione o verifica live indipendente; non inferire installazione dai test a secco o dai pacchetti.
- **Deploy key:** autenticazione e push su ramo nuovo risultano verificati; nessun materiale, impronta, passphrase o segreto riportato. Protezione `main` non verificata; nessuna scrittura su `main` tentata.
- **Chiave age sul PC:** output PowerShell esatto `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova la copia privata cifrata locale sul PC; **non certifica** backup, cifratura, raggiungibilità o restore sulla VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/verificato documentalmente:** rettifica del mandato utente; avanzamento X2 a `0c857c9...`; diario 08:38; prima esecuzione manuale Ghost già registrata; SHA/PR/rami.
- **Preparato:** Opus trader, market intelligence, Fable, limiti Guardian, V4, pacchetto Ghost, comandi `x2`/`rollback-x2`, dashboard/EventJournal.
- **Non approvato/non eseguito:** installazione Ghost automatica, rilascio V4, `collaudo-x2`, tetti di spesa, chiamate Fable/Opus reali, extbackup, merge/deploy/Actions/VPS/reboot/reset/ordini o nuova configurazione del capitale.

## Blocker e prossime attività

1. Audit indipendente dei commit da `ba64d546...` a `0c857c9...`: autorità Opus, proposte autonome/opposte, market intelligence, Fable, Guardian e fail-closed.
2. Definire mediante ricerca il capitale iniziale e i limiti del singolo portafoglio; non trasformare 2.000–5.000 in scelta già approvata.
3. Decidere durata e tetti del collaudo X2, poi creare `collaudo-x2`; nessuna spesa prima dell'autorizzazione esplicita.
4. Attendere la fine del collaudo V3 al 04/12 13:04 UTC prima della transizione.
5. Continuare Ghost senza cambiare regole; attendere esiti e criteri minimi. Chiudere backup off-host/restore, protezione `main` e stato live VPS.

## Istruzioni di ripresa per un'altra AI

1. Usare il mandato più recente: **un portafoglio PAPER, un cervello adattivo, Risk Manager indipendente; nessuna multi-arena o configurazione rigida**.
2. Trattare ~200 USDT netti medi/giorno come obiettivo sperimentale ambizioso, non previsione, garanzia o quota da forzare.
3. Verificare `diario`, X2 `0c857c9...`, PR #2, RC84 #80 ed extbackup prima di scrivere; attribuire i test alla fonte salvo riesecuzione.
4. Trattare Opus/Fable/market intelligence/V4/pacchetti come preparati ma non installati; Ghost automatico non installato.
5. Solo PAPER; preservare storici/EventJournal. Nessun segreto, merge, deploy, Actions, VPS, reboot, reset, ordine o spesa senza autorizzazione.

## Fonti verificate

- `STATO.md`, commit diario `6a39c0060089ebc2d43183f7a7ce724d2d0b5b79` e voce 08:38.
- Evolution X checkpoint 03/12/2026 08:15, Library ID `libfile_6a2c51b79df481919770cc7c1789f8d9`.
- Conversazione recente accessibile tramite ricerca contestuale: rettifiche del 03/12/2026 07:09 e 07:15 UTC su portafoglio unico, capitale/leve dinamici e obiettivo non garantito.
- Rami Evolution-X `main`/`x2/select-intelligence`, commit `0c857c9...`, PR #2; RC84 PR #80; extbackup.
- Consolidato Library `ULTIMO-STATO-SUPERBOT.md`, ID stabile `libfile_754adf32b63881919d64ef3bc26b222a`, versione letta 194.

**Ora di consolidamento:** 03/12/2026 08:44 Europe/Rome.  
**Azioni:** sola documentazione; 0 test eseguiti; 0 operazioni VPS; 0 spese; 0 ordini; 0 merge/deploy/reset/reboot.
