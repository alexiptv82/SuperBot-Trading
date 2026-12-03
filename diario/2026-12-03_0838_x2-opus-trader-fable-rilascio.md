# X2 — Opus trader, market intelligence, Fable, installatore a pacchetto, comandi di rilascio — 03/12/2026 08:38 Europe/Rome (Claude)

> Solo laboratorio e documentazione. Nulla installato, V3 PAPER invariata, nessuna chiamata AI a pagamento, nessun merge/force; `main` di Evolution-X mai toccato. Ramo `x2/select-intelligence` @ `0c857c9`.

## Mandato applicato («Completamento e attivazione sperimentale»)
- **Opus è il trader**: decide LONG/SHORT/NO_TRADE, può seguire un candidato, rovesciarlo (`ai_contrario`) o proporre un ingresso autonomo (`ai_setup`); stop, dimensione e leva restano del RiskManager. Nel pilota AI, senza lo stratega (spesa non autorizzata, tetto, errore) **non si apre nulla**: il motore quantitativo resta misurato nel Ghost, configurazioni separate.
- **Qualità del ragionamento**: non più `low`. Chiamate a evento (candidati, cambio di regime, esplosione di volatilità, movimento ampio, variazioni di posizionamento, ronda ogni 4 ore); un evento = `medium`, due = `high`, tre o più = `high` con tetto d'uscita più largo o Fable se direttore. `xhigh`/`max` non usati perché non verificati su questo percorso.
- **Convinzione ≠ probabilità**: il profilo si ferma a Dinamico finché gli esiti MISURATI delle decisioni ad alta convinzione non lo giustificano (≥ 30 concluse, R ≥ +0,10); calibrazione per fasce nel quadro e nello stato.
- **Market intelligence** (`x2/intel.py`, endpoint pubblici verificati oggi): spread, sbilancio del book, funding, open interest, long/short dei conti, flusso a mercato, con età della misura, variazioni a 1 e 24 ore solo se confrontabili e campi mancanti dichiarati; più struttura (posizione nel canale), correlazione con BTC, cambio di regime, memoria operativa e occasioni mancate. Sono nel quadro dello stratega, non regole automatiche.
- **Tabellone**: esiti non maturati esclusi dal confronto (mai zero, mai NO_TRADE).
- **Fable**: listino per modello nel trasporto del Credit Guardian (stessa chiave e stesso tetto root-only `claude`; modello ignoto = prezzo più alto); pilota sperimentale `C_FABLE` e direttore di terzo livello; contabilità per modello nel journal X2. Non è un secondo fornitore con tetto proprio: il tetto root-only resta unico per l'account Anthropic.
- **Spesa**: prenotazione X2 allineata a quella del Credit Guardian (2 caratteri per token + tutto il tetto d'uscita): se il costo vero superasse la prenotazione il Guardian bloccherebbe il fornitore in modo permanente. Chiamata partita con costo ignoto = prenotazione intera. Revisione AI delle posizioni spenta nella versione X2: tutta la spesa AI sta sotto i tetti X2 (5 USD / 1 USD al giorno / 24 chiamate).
- **Versione**: le versioni di Live Evolution si chiamano V<n>: X2 in produzione è la **V4** (genitore V3). Sonda pre-avvio e sorveglianza dell'analisi adattate (un giro X2 senza candidati non è un guasto).

## Installatore del Ghost e del raccoglitore
- A pacchetto: `x2_ghost_package.py` costruisce un tar deterministico dal commit; il proprietario ne verifica l'impronta su una copia in `/root` e lancia l'installatore da lì (root non esegue nulla dalle cartelle dell'agente; rifiuto se il file non è di root). Verifica di manifesto, risorse e congelamento; codice in sola lettura separato dallo stato; impronte delle unità; prova di entrambi i servizi PRIMA dei timer; ritorno automatico a ogni errore; blocco condiviso fra i due servizi; serie del laboratorio marcata come spostata; `--rimuovi` conserva dati e registri.
- Pacchetto `x2-ghost-0c857c9afd24.tar.gz`, SHA-256 `6266d64e6d4e5fbdbf5e90ea59941178a1c6493fb22c4c8e423abeaacbf62cc4` (280 file). Prova a secco dal pacchetto estratto sulla VPS vera: memoria disponibile 1.637 MB, disco libero 3,5 GB, nessun problema, codice coincidente con il congelamento della serie `74863d3c65ca`. Comando unico in `rilascio-x2/COMANDO-GHOST.txt` (locale): **non eseguito, in attesa dell'autorizzazione definitiva**.

## Comandi di rilascio del motore X2 (strumento di transizione)
- Nuovi comandi `x2` (installa il codice, sonda senza spesa, attiva la versione V4 con Opus pilota 5/1/24; EVX resta in pausa con budget zero) e `rollback-x2` (strategia V3, nessun reset); `rollback-evx` dallo stage X2 torna alla dashboard solo dopo `rollback-x2`. Costruzione riproducibile: il commit installato (ecc4324, stage 529095dc) viene ricostruito, la differenza applicata, l'albero confrontato con il ramo. Stage X2 `fa7d93ca9489d245`, commit di rilascio `9030c51a`, `transizione.py` SHA-256 `0d61fd1dda6fb769…`. Comando in `COMANDO-X2.txt` (locale): da eseguire solo dopo la fine del collaudo V3 (04/12 13:04 UTC) e su autorizzazione.
- **Manca** `collaudo-x2` (avvio con autorizzazione di spesa e durata): si scrive quando il proprietario fissa durata e conferma i tetti. Modello, script e prove nel ramo (`evolution-x/rilascio-x2/`).

## Non verificabile da qui
- Crediti disponibili nell'organizzazione API (Console): solo il proprietario. Forma della richiesta a Fable: verificabile solo con una chiamata vera.

## Prove
- Motore, V3, runner, sonda, dashboard, Credit Guardian, installatore: 62 + 204 prove verdi nelle ultime due esecuzioni (sovrapposte in parte); strumento di transizione: 239 verdi (9 nuove per X2). Nessuna chiamata di rete a pagamento. Un difetto trovato e corretto prima della consegna: con `umask 077` il codice estratto da root non era leggibile dall'utente del servizio.
