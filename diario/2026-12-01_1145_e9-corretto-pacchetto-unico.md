# 01/12/2026 11:45 Europe/Rome (10:45 UTC) — E9 corretto in laboratorio e integrato nel pacchetto unico (NON installato)

## Autorizzazione
- Il proprietario ha autorizzato la modifica del servizio uscite **solo per E9 e solo in laboratorio**.
- Vincoli: 2 MiB solo per la tabella contratti Bitget, riuso della soluzione del runner, nessuna modifica a strategia
  V2, capitale, rischio o budget, un solo pacchetto e un solo comando. Nessuna installazione.

## Correzione
- **Un solo lettore:**
  - il lettore della tabella contratti fino a 2 MiB, già collaudato nel runner, si sposta in
    `exit_public_feed.ExitPublicTransport`;
  - il trasporto del runner (`RunnerPublicTransport`) eredita già da quella classe e quindi usa lo stesso lettore,
    senza una seconda copia.
- **Controlli invariati:**
  - host fisso, GET, identity, JSON, Content-Length, lettura limitata, corpo completo, JSON stretto;
  - budget di 12 s per tick delle uscite;
  - una richiesta alla volta, `code 00000`;
  - nessun nuovo tentativo nelle uscite (come prima).
  - Il test AST verifica che il lettore resti identico, istruzione per istruzione, al client condiviso.
- **Perimetro:**
  - delle uscite cambia **solo** `exit_public_feed.py` (chiusura statica degli import);
  - restano identici:
    - client condiviso (128 KiB);
    - servizio, monitor, politica d'uscita, `manual_close`;
    - contabilità (`paper_scale`, `paper_close`);
    - regole dei contratti, configurazione della run, `strategy_versions`.
  - Observer, close-bridge, intel, forecast, dashboard e dead-man: nessun file cambiato.

## Pacchetto unico
- Commit `c7d28192855df6d846e9d33fce98e7c656290db7`, albero `76b07ddd`, stage `superbot-evx-stage-85620ed4036602f6`.
- Sostituisce `383ca942` / `2068568f`, che era senza E9.
- **Procedura `transizione.py pipeline`:**
  - riavvia **prima le uscite** e attende che risultino sane (fino a 120 s);
  - **poi il runner**, in pausa;
  - se le uscite non tornano sane, il runner non viene riavviato e si fa il rollback allo stage 19e4, di nuovo uscite
    per prime;
  - observer e altri servizi non vengono toccati.
- **Controllo pre-avvio permanente** (`prova-pipeline`), esteso alle uscite e usato anche dal comando `pipeline`:
  - tabella reale letta dal canale delle uscite, con regole per i 27 mercati;
  - posizione PAPER di prova in una run usa e getta;
  - presa parziale eseguita, poi servizio riavviato: la parziale non si ripete e il residuo si chiude a take profit;
  - contabilità e catena verificate.

## Prove
- **Test nuovi** `test_exit_e9_contracts.py` (24): servizio delle uscite vero, tabella di dimensione reale, posizioni
  LONG e SHORT.
  - Funzioni coperte:
    - stop loss;
    - presa parziale 35 % a 2 R;
    - break-even e trailing dopo la parziale;
    - take profit 3,5 R;
    - chiusura d'emergenza dell'operatore;
    - AI `CLOSE`, `PARTIAL_CLOSE` e `MODIFY_STOP`;
    - oltre 2 MiB, degrado onesto con le protezioni attive.
  - **Una sola volta:** la parziale non si ripete dopo il riavvio nello stesso processo né dopo l'uccisione del
    processo (`os._exit`) e la ripartenza in un processo nuovo.
  - **Contabilità** verificata a ogni evento: lordo, commissioni 6 bp andata e ritorno, realizzato, quantità residua,
    margine liberato (totale = margine dell'apertura), P&L del portafoglio, `verify_chain`.
- **`test_evx_contracts_limit.py`:** esteso a uscite e runner (risposte reali, sovradimensionate, incomplete, non
  valide; budget di 12 s; nessun nuovo tentativo nelle uscite; un solo lettore; AST).
- **Procedura** (`test_transizione.py` 158/158):
  - ordine dei riavvii: fine collaudo (runner), uscite, runner, ripartenza (runner);
  - uscite non sane dopo il riavvio: runner non riavviato, rollback allo stage 19e4 con uscite per prime;
  - rollback manuale e dopo un'installazione fallita, con le funzioni vere `_stage` e `rollback` dell'installer EVX;
  - esito della sonda delle uscite registrato.
- **Mutazioni E9: 16/16 scoperte.**
  - Una prima esecuzione aveva trovato un difetto non scoperto (ordine invertito dei riavvii durante l'installazione):
    test rafforzato.
  - Una mutazione era stata contata per un errore di sintassi: corretta e scoperta davvero.
- **Tabella reale Bitget** (698.312 byte, 902 contratti), servizio vero, client condiviso ancora a 128 KiB:
  - 9 scenari LONG e 8 SHORT tutti sani;
  - parziale 0,0035 a 32.000 (28.000 short);
  - residuo 0,0065: break-even a 30.035,99, trailing a 31.593,68, take profit a 33.500;
  - 25 minuti a ritmo reale con observer e avvisi veri: nessun degrado, nessun avviso (prima: CRITICO dopo 5 s,
    promemoria, aperture bloccate).
- **Sonda completa con dati reali** (laboratorio):
  - runner: 27/27, 599 GET, 104 s di rete;
  - uscite: regole per 27 mercati, tabella in 0,47 s, parziale 0,0011 su 0,0034 BTC (passo reale), dopo il riavvio
    nessuna ripetizione e residuo a take profit;
  - 2 min 49 s, 140 MiB.
- **Memoria della tabella nel servizio uscite:** +4 MiB di picco (27 → 31 MiB, tetto 512 MiB), parsing 0,08 s.
- **Suite completa `evolution-x/`** (105 file, 4 blocchi):
  - 1.376 superati, 27 saltati;
  - 6 fallimenti ambientali identici allo stage base;
  - con `superbot-evx-ops` e collector nuovi forniti, i test che li cercano passano 16/16;
  - 1 test di temporizzazione del supervisore di laboratorio delle uscite fallito sotto carico (scadenza di 2 s):
    da solo 16/16 per 3 volte, e non tocca la tabella contratti.
  - Il supervisore Fusion fallisce se i blocchi vengono uniti in un solo processo (rifiuta i processi con più thread):
    nei blocchi originali e da solo passa.

## Note
- **Arrotondamento a 8 decimali** (preesistente, non cambiato): la riduzione tronca, la chiusura arrotonda al pari più
  vicino. Differenza massima: 0,00000001 USDT per evento.
- **Regola esistente, non cambiata:** dopo un `PARTIAL_CLOSE` dell'AI la presa parziale strategica non si aggiunge sulla
  stessa posizione.
- **Durante il riavvio delle uscite** l'observer può inviare «salute uscite non verificata» seguito dal messaggio di
  ripresa: è atteso, con 0 posizioni aperte.
