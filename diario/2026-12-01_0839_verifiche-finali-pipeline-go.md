# Verifiche finali della correzione della pipeline: esito GO all'installazione (01/12/2026 08:39 Europe/Rome)

Autore: Claude Code. Riguarda **Evolution X**. Niente installato sulla VPS, nessun riavvio, nessuna chiamata AI
a pagamento. Brain originale e servizio delle uscite non toccati.

## Richiesta
Prima dell'autorizzazione il proprietario ha chiesto evidenze concrete su 7 punti: completare solo le prove mancanti,
senza ripetere quelle già superate e documentate in
[2026-12-01_0654](2026-12-01_0654_pipeline-runner-collaudo-cieco.md). Poi aggiornare il diario e dare un esito GO/NO-GO.

## Rilascio finale
- Commit `383ca942ebc0ac81e6de84c2f5099413f0770c5c`, albero `5fa25c62`, stage `superbot-evx-stage-2068568fe12c8b6c`.
- Base: `5aba2ed6`, lo stage `19e4…` installato.
- Rispetto alla voce delle 06:54:
  - controllo pre-avvio per Live Evolution;
  - 2 file di test;
  - scadenze giornaliere dell'autorizzazione.
- Il commit `27b906ff` è superato.

## 1. Correzione della tabella contratti: risultati (già documentati, non ripetuti)
- 22 test con risposte reali, sovradimensionate, incomplete e non valide.
- Copia del client verificata da un test AST. Mutazioni 20/20.
- In laboratorio con il codice installato: `no_market_rules` (il guasto). Con la correzione: regole 27/27.

## 2. Catena intera con dati reali e AI simulate (già documentata, non ripetuta)
- Prova B: 612 s per il giro, 0 mercati persi, al massimo 21 s fra due segnali al watchdog.
- Sonda vera: `ok` 27/27, Fusion `ok` in 27 richieste, 27 proposte Ghost.

## 3. Altri blocchi silenziosi: inventario completo
| Limite (valore reale) | Effetto | Stato |
|---|---|---|
| Tabella contratti, 128 KiB | 0 analisi | **corretto** (2 MiB, solo runner) |
| Watchdog di 300 s solo a fine giro | runner ucciso a metà giro; dopo 3 volte in 10 minuti, fermo | **corretto** (segnale a ogni passo) |
| 240 s di rete per giro, contando anche l'attesa AI | candele e prezzi falliti dopo 4 minuti | **corretto** (si conta solo il tempo di rete) |
| HTTP 429 di Bitget senza nuovo tentativo | mercati persi | **corretto** nel runner; intel: E10 |
| Autorizzazione giornaliera senza scadenza intermedia | con un timer mancato, fino a circa 3,57 USD | **corretto** (scadenza a ogni mezzanotte, punto 7) |
| Contratti nel canale delle uscite, 128 KiB | riduzione parziale AI fallita; posizione protetta | aperto, **E9** (tocca le uscite) |
| Risposta AI fino a 64 KiB; timeout DeepSeek 30 s (keep-alive) e Claude 90 s | NO_TRADE registrato, non silenzioso | invariato |
| Contesto Fusion valido 2 slot (30 minuti) | «stale» dichiarato nella richiesta | invariato |
| Età della decisione 5 minuti; fine dello slot di 30 minuti | rifiuti registrati (`instant_out_of_slot`) | invariato |
| Righe del Credit Guardian, 20.000 per fornitore | oltre: AI negata; ora con avviso | invariato (molto oltre le 48 ore) |
| Arresto durante una chiamata AI | prenotazione aperta, fornitore bloccato (voluto) | ora con avviso; la fine del collaudo attende la fine del giro |
| Runner: MemoryMax 1 GiB, 64 task, stop 60 s, riavvii 3 in 10 minuti | nessun effetto alle misure di laboratorio | invariato |

Ogni blocco residuo che lascia il runner senza analisi produce ora un avviso dopo un'ora, perché la sorveglianza non
dipende dalla causa.

## 4. Controllo pre-avvio permanente, riutilizzabile per Live Evolution (NUOVO)
- **Comando** `transizione.py prova-pipeline [--proposta ID]`:
  - sola lettura sulla produzione, nessuna spesa;
  - usa la sonda dello stage **corrente**, quindi vale anche per i rilasci futuri.
- **Con `--proposta`:**
  - la versione candidata di Live Evolution è applicata a una run di laboratorio con il vero
    `strategy_versions.apply_request`;
  - il giro completo usa quella versione.
- **Prove:**
  - versione «Take profit finale a 2 R»: `ok`, 27/27, e la posizione di prova nasce con la versione candidata
    (`opened_strategy_versions`);
  - proposta salvata da un'altra versione genitore: `ok`;
  - modifica vietata («leva massima 100»): rifiutata prima di ogni giro;
  - comando: con e senza proposta, id non valido o inesistente, sonda fallita, nessun riavvio.
- Il futuro comando operatore di Live Evolution (E1) deve richiamarlo prima di `approve`.

## 5. Diagnostica operativa e Telegram (NUOVO: servizio vero)
- **Test d'integrazione del servizio `serve`**, cioè il processo del runner:
  - tabella rifiutata: **un** avviso Telegram dopo 2 giri, con il motivo `no_market_rules`;
  - tabella di nuovo leggibile: messaggio di ripresa, poi i mercati vanno a DeepSeek;
  - l'invio passa dal mittente Telegram **vero** di EVX, con la sola rete sostituita (host, POST, timeout 8 s,
    `chat_id`, testo sotto i 1.000 caratteri, conferma `ok` e `message_id`);
  - `analysis_health.json`: `ok`, 2 invii, 0 errori;
  - segnali al watchdog anche durante i tick.
- `superbot-evx-ops stato`: nessuna analisi con il trading attivo = **CRITICO** (già documentato).

## 6. Integrità, rollback e indipendenza delle uscite
- **Integrità:**
  - `SHA256SUMS` del pacchetto: 0 discrepanze;
  - il comando verifica 5 impronte prima di eseguire;
  - la sorgente vera riproduce commit e stage (test).
- **Rollback** (già provato con l'installer EVX vero):
  - installazione fallita: ritorno allo stage `19e4`, con i suoi `superbot-evx-ops` e collector, riavviando solo il
    runner;
  - `rollback-evx` manuale: stesso esito.
- **Indipendenza (NUOVO, confronto completo):**
  - nessuno dei 152 file importati da uscite, observer, dead-man, close-bridge, intel, forecast, dashboard e allarmi
    cambia;
  - l'installer importa `evx_spend.py` solo per `parse_authorization`, che è identica;
  - le uscite non vengono riavviate.

## 7. Ripartenza con 48 ore effettive e tetto di 3 USD (NUOVO: simulazione nel caso peggiore)
- **Simulazione:**
  - Credit Guardian vero e autorizzazione vera, riscritta come fa la procedura;
  - a ogni giro DeepSeek e Claude chiamati al costo massimo prenotabile finché il Guardian rifiuta.
- **Difetto trovato e corretto:** con il solo timer della seconda mezzanotte mancato, il giorno 3 avrebbe avuto il
  tetto pieno, fino a circa 3,57 USD in totale.
- **Correzione:** ogni autorizzazione giornaliera **scade alla mezzanotte successiva**, l'ultima a +48 ore. Un timer
  mancato ferma la spesa invece di sforare, e la sorveglianza lo segnala dopo un'ora.
- **Risultati:**

| Scenario | Spesa massima |
|---|---|
| partenza 07:26:40 | 2,53 USD |
| partenza 23:50 | 2,70 USD |
| partenza 00:00:00 | 2,71 USD |
| riavvio del runner a metà del giorno 1 | 2,04 USD |
| entrambi i timer mancati | 0,87 USD |
| solo il primo timer mancato | 1,17 USD |
| solo il secondo timer mancato | 2,22 USD |
| partenza 00:05 e primo timer mancato | 1,35 USD |

- In ogni scenario nessuna chiamata è ammessa dopo la scadenza, e il Guardian resta `ready`.

## Prove eseguite in questa fase (solo quelle mancanti)
- **Nuovi test:**
  - 3 per Live Evolution nella sonda;
  - 1 servizio `serve` con Telegram;
  - 1 per il comando pre-avvio;
  - 1 per le scadenze.
- Rieseguiti solo i test toccati: sonda 6/6, servizio 1/1, procedura 156/156.
- **Mutazioni del codice nuovo: 9/9.** Le 2 sopravvissute al primo giro (versione non passata al runner; segnale di
  avanzamento non collegato) hanno reso necessari test più forti, ora le scoprono.
- **Suite intera:** non rieseguita. Le modifiche dopo la suite riguardano solo la sonda e i file di test nuovi.

## Stato del bot (07:38 UTC, sola lettura)
- Runner attivo ma ancora cieco (stage `19e4`): 0 decisioni, spesa 0.
- Capitale 2.000 USDT, 0 posizioni, uscite sane.
- Tutti i servizi EVX risultano riavviati alle 06:16 UTC, durante la sessione root del proprietario: non da Claude Code.

## Esito: GO all'installazione
- Nessun punto bloccante.
- **Limiti noti accettati per il collaudo:**
  - E9: riduzioni parziali AI nelle uscite; la posizione resta protetta;
  - E10: 429 nel Signal Lab;
  - 6 test ambientali, identici sulla base.
- Il comando unico è in `COMANDO-PIPELINE.txt`. **Non eseguito: serve l'autorizzazione del proprietario.**
