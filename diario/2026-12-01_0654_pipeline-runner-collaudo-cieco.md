# Collaudo PAPER cieco: causa, correzione della pipeline del runner e ripartenza preparata (01/12/2026 06:54 Europe/Rome)

Autore: Claude Code. Riguarda **Evolution X**. Brain originale e servizio delle uscite non toccati. Nessuna
installazione sulla VPS, nessun riavvio, nessuna chiamata AI a pagamento: tutto in laboratorio (`superbot-lab`).

## Richieste del proprietario
- Prima richiesta (mattina del 01/12): verificare in sola lettura se il collaudo di 48 ore era partito bene.
- Seconda richiesta: autorizzata **solo la preparazione** della correzione in laboratorio, con:
  - limite di 2 MiB solo per la tabella contratti;
  - prove con risposte reali, sovradimensionate, incomplete e non valide;
  - verifica di tutta la catena senza spesa;
  - ricerca di altri limiti bloccanti;
  - una diagnostica esplicita;
  - test di regressione e pacchetto;
  - collaudo da far ripartire con 48 ore effettive dalla verifica, con lo stesso budget complessivo.
- Nessun deploy o merge senza autorizzazione.

## Diagnosi (sola lettura)
- **Stato del collaudo:**
  - avviato regolarmente alle 00:00:03 UTC: pausa tolta, mandato approvato, budget autorizzato
    (1,00 + 0,50 USD al giorno fino al 03/12 00:00 UTC), uscite sane;
  - dopo 8–10 giri: 0 decisioni, 0 chiamate AI, spesa 0. Il journal conteneva solo un evento `guardian_state` per giro.
- **Il giro delle 04:00 UTC visto dal vivo:**
  - circa 0,1 s di CPU, nessuna connessione, memoria invariata;
  - alle 04:30 una sola connessione verso Bitget (la tabella contratti, che viene ricaricata solo se il caricamento
    precedente è fallito).
- **Causa:**
  - la tabella pubblica dei contratti USDT-FUTURES pesa **698.336 byte** (902 contratti);
  - il client pubblico condiviso ne ammette **131.072** (`public_transport.MAX_BYTES`), quindi ogni risposta è rifiutata;
  - senza regole, `ContractRules` lascia ogni mercato a `no_market_rules`: 27 mercati scartati prima di dati e AI.
- **Riproduzione in laboratorio** con il codice installato e dati reali: giro di 0,2 s, 1 richiesta,
  `no_market_rules` 7 e `budget_paced` 20. È lo stesso comportamento della produzione.
- **Perché i test non lo vedevano:** la tabella di prova (`evx_lab_fixtures`) ha 27 contratti, circa 3 KB.

## Altri limiti trovati, misurati con dati reali e AI simulata con 20 s di latenza
| Limite | Prima (prova A) | Dopo (prova B) |
|---|---|---|
| Tabella contratti 128 KiB | 0 mercati con regole | 27 su 27 |
| Budget di rete di 240 s a orologio, consumato dall'attesa AI | giro troncato a 260 s, 13 mercati persi (11 per budget esaurito) | giro completo in 612 s, 0 persi |
| Watchdog di systemd solo a fine giro (300 s) | 260 s senza segnale; un giro reale di 10 minuti verrebbe ucciso, e dopo 3 volte il runner resterebbe fermo | massimo 21 s fra due segnali |
| Bitget risponde 429 alle raffiche, nessun nuovo tentativo | 2 mercati persi | 5 risposte 429 recuperate con un nuovo tentativo |
| Mercati analizzati | 10 | 24 (3 rinviati dalla quota del budget, come previsto) |

Altri limiti controllati, non bloccanti oggi e lasciati invariati:
- **Risposte AI:** fino a 64 KiB, adeguate a 6.000 token.
- **Timeout AI:** DeepSeek 30 s con keep-alive, Claude 90 s; un timeout dà NO_TRADE, registrato.
- **Righe del Credit Guardian:** 20.000 per fornitore, irrilevanti in 48 ore.
- **Fine dello slot di 30 minuti:** i mercati oltre la fine dello slot vengono rifiutati (`instant_out_of_slot`, visibile).
- **Prenotazione AI aperta:** un arresto a metà chiamata blocca il fornitore nel Credit Guardian (comportamento voluto). Ora la
  fine del collaudo aspetta la fine del giro prima di riavviare il runner.

## Correzione (commit `27b906ff`, stage `superbot-evx-stage-27c1c904ae7c66d7`)
Solo file importati dal runner. La verifica statica degli import di ogni servizio conferma che uscite, observer, intel,
forecast e dashboard hanno i loro file identici; `public_transport.py`, `exit_public_feed.py` ed
`evx_lab_fixtures.py` non sono modificati.
- **`evx_market_feed.py`:**
  - tabella contratti fino a 2 MiB, solo per quell'endpoint e solo nel runner, con gli altri controlli invariati
    (un test AST verifica la copia istruzione per istruzione);
  - budget di 240 s calcolato sul tempo di rete;
  - un nuovo tentativo dopo 1 s sulle risposte diverse da 200, al massimo 60 per tick;
  - segnale di avanzamento dopo ogni richiesta.
- **`evx_spend.py`:** segnale di avanzamento dopo ogni chiamata AI. Credit Guardian e contabilità non cambiano.
- **`evx_runner_service.py`:** `WATCHDOG=1` dopo ogni passo completato, al massimo ogni 5 s, più la sorveglianza
  dell'analisi.
- **`analysis_watch.py` (nuovo):**
  - avviso Telegram dopo 2 giri senza mercati analizzati, con il motivo;
  - promemoria ogni 6 giri e messaggio di ripresa;
  - avviso se il runner, pur non in pausa, non completa giri per oltre un'ora;
  - stato salvato in `analysis_health.json`.
- **`evx_pipeline_probe.py` (nuovo):** prova della catena senza spesa (vedi sotto).
- **`superbot-evx-ops`:** nuova sezione `analisi_mercati`. Un runner attivo che non analizza è **CRITICO** (in pausa:
  ATTENZIONE). Riconosce il nuovo stage.
- **Invariati:** capitale, contabilità, memoria, strategie, mandato, rischio, Guardian, budget, uscite.

## Prove
- **53 test nuovi:**
  - 22 sul limite della tabella contratti, con risposte reali (~700 KB), esattamente 2 MiB, oltre 2 MiB (con e senza
    Content-Length), incomplete, JSON non valido o duplicato o NaN, content-type o encoding errati, codice di errore, 429
    seguito da successo, altri endpoint ancora a 128 KiB, allowlist invariata, copia AST identica;
  - 9 su budget di rete, nuovi tentativi e avanzamento;
  - 13 sulla sorveglianza dell'analisi;
  - 3 sul watchdog;
  - 3 di runtime con il runner vero (tabella reale analizzata con contesto Fusion; tabella rifiutata con avviso dopo
    un'ora; segnali al watchdog = richieste + chiamate AI);
  - 3 sulla sonda.
- **Suite Evolution X sul codice corretto:** **1.325 superati, 27 saltati, 6 falliti.** I 6 falliscono identici sul codice installato `5aba2ed` e
  dipendono dall'ambiente:
  - autorizzazione di spesa reale presente sulla VPS;
  - file di root richiesti dal forecast e dal router;
  - copia locale `ops-installato` assente. Fornendola, quei test passano anche con il nuovo `superbot-evx-ops` e il nuovo
    collector (16/16).
  - La suite gira a blocchi per il limite di 30 minuti del laboratorio.
- **`test_transizione.py`: 154/154**, compresa la sorgente vera, che riproduce commit e stage, e i file usati da uscite,
  intel e altri servizi identici allo stage installato.
- **Mutazioni:** runner 20/20, procedura 20/20.
- **Sonda vera con dati reali** (intel reale in laboratorio):
  - `ok`, 27/27 mercati analizzati, 0 regole mancanti, 0 scarti;
  - 27 richieste DeepSeek preparate con Fusion `ok`, 27 proposte Ghost;
  - 603 richieste pubbliche, giro di 158 s, al massimo 1,4 s fra due segnali al watchdog;
  - nessuna chiamata AI reale.
- **Catena intera:**
  - Signal Lab reale: 24–25 su 27 in laboratorio, per i 429 senza nuovo tentativo dell'intel;
  - previsioni: il servizio forecast vero con le baseline; Kronos, Chronos e LightGBM non sono caricabili in laboratorio
    e in produzione girano (27/27 per modello alle 03:30 UTC);
  - Fusion nel prompt;
  - Ghost: proposte registrate;
  - Smart AI Router: in ombra (`router_replay` misurato in produzione, nessun filtro sul runner);
  - preparazione delle richieste DeepSeek: verificata, senza spesa.
- **Lo `stato` con la nuova sezione:** il caso di oggi risulterebbe **CRITICO**, «runner: nessun mercato analizzato da
  2 giri (motivi: no_market_rules 27)».

## Procedura preparata (`transizione.py pipeline`, comando unico)
1. **Controlli:**
   - PAPER, 0 posizioni, uscite sane;
   - spesa AI = 0: il tetto complessivo resta quello autorizzato;
   - preflight ufficiale. Se qualcosa non va, il collaudo resta com'è.
2. **Stop del collaudo cieco:** pausa, budget ritirato e conservato, timer disattivati.
3. **Installazione:**
   - backup EVX verificato due volte;
   - stage nuovo verificato prima di qualunque riavvio;
   - nuovi strumenti `superbot-evx-ops`;
   - riavvio del **solo runner**;
   - 10 campioni.
   - Se fallisce: ritorno allo stage `19e4c4470e00b070` (anche qui solo il runner).
4. **Sonda della catena senza spesa:**
   - eseguita come `superbot-evx-brain` in un sandbox, su una run di laboratorio usa e getta;
   - dati Bitget reali e contesto Fusion reale in sola lettura (Signal Lab, previsioni Kronos/Chronos/LightGBM,
     memoria, Ghost, Router);
   - richieste DeepSeek preparate per tutti i 27 mercati, con il POST sostituito: nessuna spesa possibile;
   - soglia: almeno 25 mercati su 27.
5. **Ripartenza con 48 ore effettive da quel momento:**
   - il runner carica i tetti pieni restando in pausa; poi vale la quota del giorno;
   - quote proporzionali alle ore coperte di ogni giorno UTC: il totale non supera mai 3,00 USD;
   - timer a mezzanotte per la quota, quattro verifiche dal vivo (35–125 minuti: se il runner non analizza, il
     collaudo si ferma) e fine automatica a +48 ore.

## Esito
**Pronto, non installato.** Il comando unico è in `COMANDO-PIPELINE.txt` del pacchetto. Va eseguito solo dopo
l'autorizzazione del proprietario.

## Punti aperti (non toccati)
- **Riduzioni parziali nel servizio delle uscite:** anche le uscite ammettono la tabella contratti fino a 128 KiB, quindi
  una riduzione parziale decisa dall'AI fallirebbe (`partial_rules_unavailable`). La posizione resterebbe intera e
  protetta, con un tick «degradato». Stop, target e chiusure complete non usano la tabella. Correzione da autorizzare
  dopo il collaudo, perché tocca le uscite.
- **429 nel Signal Lab:** l'intel può perdere 1–2 mercati in uno slot se le sue richieste coincidono con il
  riscaldamento del runner (non ritenta). Non bloccante.
- **Processo orfano:** il processo root `transizione.py esporta-storico` del 30/11 (copia esterna via Termux, completata)
  è ancora attivo, ~30 MB. Non toccato.
