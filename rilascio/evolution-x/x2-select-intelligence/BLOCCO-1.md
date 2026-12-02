# Evolution X 2.0 — Select Intelligence · Blocco 1 (02/12/2026)

> **Aggiornamento del 02/12 sera:** i numeri di questo blocco sono superati da `BLOCCO-2-3.md` (replay corretto, 11 mesi di
> ricerca, nuova ripartizione dei periodi: l'«ultimo terzo» qui citato non è più la riserva).

Stato: **laboratorio**. Nulla installato, collaudo V3 invariato, nessuna spesa AI. Sorgente di sviluppo: copia locale
`wt-x2`, ramo `x2/select-intelligence` (base = stage installato `529095dce691e191`), commit `8b47412`.
Qui: `src/` (file nuovi, leggibili), `evx-x2-blocco1.patch` (differenza completa rispetto alla base), `risultati/`.

## Che cosa esiste
| Modulo (`backend/v3/x2/`) | Funzione |
|---|---|
| `data.py`, `features.py` | candele chiuse, aggregazione causale 15m/1h/4h, caratteristiche, regime (6 stati), tendenza di fondo a 14 giorni |
| `strategies.py` | S1 ritracciamento · S2 compressione · S3 forza relativa · S4 laterale · S5 funding · S6 momentum (regole V3) · S7 ritracciamento profondo |
| `sim.py` | ingresso a mercato / limite / limite su ritracciamento; uscite con le regole di produzione (parziale, pareggio, trailing, target, durata) |
| `engine.py` | valore atteso netto (libro degli esiti), scelta dell'ingresso, tre profili di rischio (1,5 / 2,5 / 4,3 %), protezione dinamica dei profitti |
| `replay.py`, `metrics.py` | Ghost storico di ogni candidato, portafoglio in ordine di tempo, misure |
| `lab/` | storico pubblico Bitget, replay con varianti, ricerca |

Solo libreria standard (il runner EVX non ha numpy). Lo stesso `X2Engine.decide` servira' replay, Ghost e PAPER.
Correzione inclusa: il messaggio Telegram d'apertura legge il take profit dalla fotografia della posizione.

## Ipotesi prudenti del simulatore (coperte da test)
- un ordine limite conta come eseguito solo se il prezzo lo attraversa di 1 bp; nella candela dell'esecuzione valgono
  solo i movimenti contrari; non eseguito entro la scadenza = occasione mancata, mai rincorsa;
- stop e target nella stessa candela: vince lo stop; salto oltre lo stop: uscita all'apertura; stop a mercato con
  commissione taker (6 bp) e slippage (2 bp); ingresso limite maker (2 bp);
- il libro degli esiti riceve un esito solo dopo la sua conclusione (provato a mutazioni, come l'assenza di lookahead).

## Dati
Candele Bitget USDT-M da 5 minuti, 180 giorni (05/06–02/12/2026), 11 mercati, 51.840 candele ciascuno, nessun buco.
Funding: la fonte pubblica restituisce solo gli ultimi 90 giorni. Open interest e flussi: nessuno storico.
**Sviluppo = primi due terzi (05/06–03/10). L'ultimo terzo non e' mai stato letto** e resta per la verifica finale.

## Risultati sul periodo di sviluppo (in campione, non una previsione)
Ghost storico, tutti i candidati (R netti per operazione eseguita):

| Strategia · ingresso | Candidati | Eseguiti | R netti | Vincenti | Profit factor |
|---|---|---|---|---|---|
| S1 ritracciamento · limite | 2667 | 92 % | −0,062 | 39 % | 0,89 |
| S1 ritracciamento · mercato | 2667 | 100 % | −0,093 | 39 % | 0,84 |
| S2 compressione · limite | 1204 | 94 % | −0,092 | 38 % | 0,85 |
| S2 compressione · mercato | 1204 | 100 % | −0,136 | 38 % | 0,78 |
| S3 forza relativa · limite | 1011 | 94 % | −0,074 | 39 % | 0,88 |
| S4 laterale · limite | 104 | 90 % | −0,097 | 36 % | 0,80 |
| S6 momentum (regole V3) · mercato | 1638 | 100 % | −0,113 | 48 % | 0,78 |
| S6 momentum · limite | 1638 | 94 % | −0,092 | 48 % | 0,82 |
| S7 ritracciamento profondo · mercato | 248 | 100 % | +0,043 | 46 % | 1,08 |

S5 (funding): nessun evento, il funding non ha mai superato 3 bp nei 90 giorni disponibili.

Portafoglio (2.000 USDT, 21 giorni iniziali di solo Ghost, pavimento del capitale ignorato per misurare tutto il periodo):

| Variante | Operazioni | Al giorno | R netti | Profit factor | Netto USDT | Drawdown |
|---|---|---|---|---|---|---|
| X2 adattivo | 407 | 4,6 | −0,008 | 0,82 | −895 | 67 % |
| X2 soglia +0,15 R | 248 | 2,8 | −0,002 | 0,87 | −631 | 49 % |
| profilo fisso Selettivo | 438 | 4,9 | −0,016 | 0,86 | −587 | 61 % |
| profilo fisso Dinamico | 394 | 4,4 | +0,003 | 0,85 | −785 | 73 % |
| profilo fisso Offensivo | 306 | 3,4 | −0,040 | 0,75 | −1.275 | 76 % |
| solo ingressi a mercato | 360 | 4,1 | −0,041 | 0,77 | −945 | 70 % |
| senza protezione dei profitti | 426 | 4,8 | −0,005 | 0,83 | −884 | 68 % |
| senza filtro (tutto, 2,5 %) | 771 | 8,7 | −0,085 | 0,61 | −1.759 | 95 % |
| solo S6 con regole V3, senza AI | 587 | 6,6 | −0,115 | 0,63 | −1.721 | 89 % |

Con il pavimento del capitale a 1.400 USDT (regola del RiskManager) ogni variante si ferma dopo poche settimane con
circa −600/−700 USDT: vedi `risultati/replay-sviluppo-pavimento-1400.json`.

## Lettura
1. Nessuna delle strategie di base ha un valore atteso netto positivo sul periodo di sviluppo. Prima dei costi sono
   vicine allo zero; i costi (8–16 bp su stop mediani di 134 bp) le portano in negativo.
2. Il filtro del motore migliora il risultato per operazione da −0,085 R (senza filtro) a circa zero, e gli ingressi
   limite valgono +0,02/+0,04 R rispetto al mercato. Non basta: il risultato in USDT resta negativo.
3. Gli short hanno perso in ogni quindicina, anche in quelle di ribasso; i long guadagnano solo nelle quindicine di
   forte rialzo (esposizione al mercato, non vantaggio proprio). La tendenza di fondo a 14 giorni non aiuta.
4. Il profilo Offensivo, applicato a segnali senza vantaggio misurato, e' quello che perde di piu'.
5. La protezione dinamica dei profitti conserva il 72 % del massimo giornaliero realizzato contro il 63 % senza.

## Prossimo passo (Blocco 2–3, in corso)
Ricerca del vantaggio sul registro dei candidati (16 caratteristiche + esito per 6.872 candidati): filtro LightGBM
con validazione walk-forward, strategie nuove da ipotesi verificabili, poi una sola verifica sull'ultimo terzo.

## Come rieseguire
```
python3 -m backend.v3.lab_tools.fetch_candles --symbols BTCUSDT,... --days 180 --candle-ms 300000 --out-dir DATI/c5m
python3 -m backend.v3.x2.lab.fetch_funding --symbols BTCUSDT,... --days 181 --out DATI/funding.json
python3 -m backend.v3.x2.lab.run_replay --data DATI/c5m --funding DATI/funding.json --out rapporto.json [--no-floor]
pytest backend/tests/test_x2_engine.py backend/tests/test_x2_telegram_snapshot.py     # 23 test
```
