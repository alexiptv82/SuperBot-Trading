# 01/12/2026 09:49 Europe/Rome (08:49 UTC) — E9: che cosa fallisce davvero nelle uscite con la tabella reale

## Domanda del proprietario
Prima di autorizzare il comando della pipeline: con una posizione PAPER simulata e la tabella reale Bitget, il
servizio uscite garantisce stop loss, take profit, chiusure parziali strategiche, break-even, trailing e chiusura
d'emergenza? Quali riduzioni AI falliscono? Se E9 riguarda solo riduzioni facoltative dell'AI, la correzione si rinvia.

## Correzione di quanto scritto prima
- Nelle voci precedenti di oggi avevo scritto che E9 tocca solo le riduzioni parziali decise dall'AI, con un tick
  degradato una volta.
- **Era sbagliato.** Anche la **presa parziale strategica automatica** usa le regole dei contratti per il passo di
  quantità.
  - Strategia V2: 35 % a 2 R (`partial_take_profit` della configurazione, copiato nella fotografia di ogni posizione).
  - Codice: `monitor.run_exit_monitor` chiama `reduce_paper(... quantity_step=step_of(symbol))`.
  - Con la tabella rifiutata, `step_of` solleva `partial_rules_unavailable`.

## Prova (laboratorio, nessuna rete verso Bitget durante la prova, nessuna AI, nessuna spesa)
- Tabella contratti **reale** scaricata con un solo GET pubblico: 698.312 byte, 902 contratti, `Content-Length`
  dichiarato. Il client delle uscite (limite 131.072 byte) la rifiuta già dall'intestazione.
- Servizio uscite **vero** (`evx_exit_service.ExitRuntime`): stessi file dello stage installato e del rilascio
  383ca942.
- Posizione: BTCUSDT long, ingresso 30.000, stop 29.000 (1 R = 1.000), quantità 0,01.
- Politica della run:
  - take profit 3,5 R;
  - break-even a 2 R;
  - trailing da 2,5 R a 1 R di distanza;
  - parziale 35 % a 2 R.
- Controprova: lo stesso percorso con il limite del client portato a 2 MiB nel **solo processo di prova**, senza
  modificare il codice.

| Scenario | Limite attuale (128 KiB) | Con 2 MiB (controprova) |
|---|---|---|
| Stop loss iniziale | chiusa a 28.994,2 (stop) | uguale |
| Presa parziale strategica 35 % a 2 R | **non eseguita**: `partial_rules_unavailable` a ogni minuto, posizione intera | ridotta di 0,0035 a 32.000 |
| Break-even dopo 2 R | chiusa a 30.035,99 (`break_even`) su tutta la quantità | parziale, poi break-even sul 65 % |
| Trailing dopo 2,5 R | chiusa a 31.593,68 (`trailing`) su tutta la quantità | parziale, poi trailing sul 65 % |
| Take profit 3,5 R | chiusa a 33.500 su tutta la quantità | parziale, poi take profit sul 65 % |
| Chiusura d'emergenza dell'operatore (`close_request.json`) | chiusa | uguale |
| AI `CLOSE` (chiusura totale) | chiusa | uguale |
| AI `MODIFY_STOP` (stop a 30.500) | chiusa a 30.493,9 (`brain`) | uguale |
| AI `PARTIAL_CLOSE` (riduzione 35 %) | **rifiutata** (`partial_rules_unavailable`), un tick degradato | ridotta di 0,0035 |

- Gli stop sono valutati nello stesso tick anche quando la parziale fallisce: nessuna protezione salta.
- La perdita massima resta quella dello stop iniziale.

### Effetto sugli avvisi e sulle aperture (25 minuti a ritmo reale)
Per la prova ho usato i componenti veri:
- servizio uscite con un tick ogni 5 s;
- observer operativo vero (`observe_sidecar` con lo scope della run);
- avvisi veri (`PersistentAlerts` con i parametri di `evx_observer_service`).

Il messaggio Telegram era sostituito da una lista. Percorso del prezzo: 2 R toccato al minuto 1, prezzo fermo, poi
ritorno al break-even al minuto 21.

- **Limite attuale:**
  - dal minuto 2 ogni tick è **degradato**, `exit_service_healthy` è falso e le **nuove aperture sono bloccate su tutti
    i mercati** finché la posizione resta aperta;
  - avvisi:
    - dopo 5 s, «EVX PAPER: salute uscite non verificata. Aperture disabilitate.»;
    - dopo 15 minuti, il promemoria;
    - alla chiusura della posizione, il messaggio di ripresa.
- **Con 2 MiB:** sempre sano, nessun avviso, parziale e break-even eseguiti.

## Conclusione
- Restano pienamente operativi:
  - stop loss;
  - break-even;
  - trailing;
  - take profit;
  - chiusura d'emergenza dell'operatore;
  - chiusura totale dell'AI;
  - stop stretto dall'AI.
- Fallisce la riduzione parziale facoltativa dell'AI (`PARTIAL_CLOSE`).
- Fallisce **anche la presa parziale strategica** a 2 R, che non è facoltativa: fa parte della strategia V2.
- **Conseguenze nel collaudo:**
  - ogni posizione che arriva a 2 R resta intera (risultato diverso da quello della strategia);
  - finché resta aperta, blocca tutte le nuove aperture e fa partire un avviso CRITICO, che è un falso allarme.
- La condizione del proprietario per rinviare E9 («solo riduzioni facoltative dell'AI») **non è soddisfatta**.
- Raccomandazione: correggere E9 prima di far partire le 48 ore.
  - La correzione tocca il servizio delle uscite, quindi serve un'autorizzazione esplicita.
  - Il momento è favorevole: 0 posizioni aperte.
- Il pacchetto della pipeline (383ca942) resta valido, ma non è stato installato nulla.

## Riferimenti
- Script di prova (cartella di lavoro di Claude, non pubblicati): `diag_e9_uscite.py`, `diag_e9_avvisi.py`.
- Impronta della tabella contratti salvata: sha256 `4e01c8a8…256a`.

## Aggiunta 10:10 Europe/Rome — stessa prova su una posizione SHORT
- Posizione: BTCUSDT short, ingresso 30.000, stop 31.000; stessa tabella reale (sha256 `4e01c8a8…`) e controprova a
  2 MiB.
- **Esito identico alla long:**
  - operativi:
    - stop (31.006,2);
    - break-even (29.963,99);
    - trailing (28.405,68);
    - take profit 3,5 R (26.500);
    - chiusura dell'operatore;
    - AI `CLOSE`;
  - falliscono la presa parziale strategica a 2 R e AI `PARTIAL_CLOSE`, con tick degradati e aperture bloccate dopo
    2 R;
  - con 2 MiB tutto è eseguito e sano: parziale di 0,0035 a 28.000.
- Script `diag_e9_short.py`. Conclusione invariata: **NO-GO alle 48 ore senza E9**.
