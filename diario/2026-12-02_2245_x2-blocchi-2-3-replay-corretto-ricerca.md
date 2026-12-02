# X2 Select Intelligence — Blocchi 2 e 3: replay corretto, ricerca del vantaggio, strato AI (Claude) — 02/12/2026 22:45 Europe/Rome

> Laboratorio. Nulla installato, collaudo V3 PAPER invariato, nessuna chiamata AI a pagamento, nessuna modifica alla VPS.
> Esito: **nessun vantaggio validato** su 11 mesi di storico; replay corretto e rivisto; riserve intatte.

## Riferimenti verificabili
- Ramo pubblico `claude/x2-select-intelligence-20261202` @ `5b11fcd8` — `rilascio/evolution-x/x2-select-intelligence/BLOCCO-2-3.md`
  (rapporto), `src/`, `evx-x2-blocchi-1-3.patch`, `risultati/ricerca/` (output di ogni esperimento).
- Sviluppo locale `wt-x2`, ramo `x2/select-intelligence` @ `098cd81` (base = stage installato `529095dce691e191`).
- Test: 45 verdi via `superbot-lab` (`test_x2_engine`, `test_x2_replay_fixes`, `test_x2_hybrid`, `test_x2_registry`,
  `test_x2_telegram_snapshot`). Rieseguiti dopo ogni correzione.
- Mandato del proprietario del 02/12 sera: cercare un vantaggio concreto, correggere il replay, studiare Golden e short,
  misurare LightGBM, preparare Quant / Opus Hybrid / Fable Hybrid; tetto indicativo 50 USD, **spesa non autorizzata**.

## Rilievi della revisione (checkpoint 21:49) — stato
| Rilievo | Stato |
|---|---|
| Uso del futuro nel fill degli ordini limite | corretto: ordine in attesa, posizione solo all'esecuzione (test) |
| Holdout non sigillato | verificato: contaminazione lieve (rendimento BTC 1–15/10 stampato, esiti a cavallo, registro con righe riservate). Nuova ripartizione applicata dal codice: ricerca 01/12/2025–31/10/2026; riserva recente 01/11–02/12/2026; riserva storica 05/06–30/11/2025. Riserve mai aperte |
| Drawdown non sul picco, niente valorizzazione | corretto: % del picco; equity realizzata e valorizzata ogni 15 minuti al prezzo peggiore |
| Margine aggregato, leva, liquidazione | preventivo chiesto al RiskManager effettivo (`backend/v3/risk.py`) con la politica PAPER e la leva «fit» |
| Funding incompleto | dichiarato per data (Bitget: solo dal 04/09/2026); costo misurato con lo storico Binance: +0,2 bp medio a regolamento |
| Validare S7 | non validata: su 11 mesi +0,02/−0,03 R (zero) |

Revisione indipendente del codice affidata a Opus (collaboratore): nessun uso del futuro e nessuna differenza dal codice
di rischio di produzione che cambi un numero; undici rilievi minori, corretti quelli che toccano i risultati (pareggio
come `exits.py`, ordini limite troncati, commissione sui troncati, quota di rischio per il runner). Il rilievo più
importante riguarda la ricerca: vedi sotto.

## Risultati (periodo di ricerca, 11 mesi, 9 mercati Select)
- **S1–S7, replay corretto:** lordo ≈ 0 (LONG −0,011 R, SHORT +0,040 R), costi 0,056 R con ordine limite. Portafoglio senza
  pavimento: X2 adattivo 1.473 operazioni, −0,053 R, −1.798 USDT; Offensivo −0,106 R; senza filtro −0,080 R; momentum con
  regole V3 senza AI −0,083 R. Con il pavimento a 1.400 ogni variante si ferma a −600.
- **Short:** nessun difetto. Simulatore simmetrico (test a specchio) e conforme allo storico reale di Falco/Toro (171 esiti
  su 176). Su 11 mesi gli short non sono peggiori dei long; il risultato segue la direzione del mese.
- **Golden:** due giornate di ribasso generale (12/10 +1.219 USDT, 14/10 +974) con fino a 13 short insieme (rischio
  aggregato ≈ 20 %); 13 e 15/10 in perdita. Nessuna caratteristica riconoscibile prima dell'ingresso.
- **LightGBM:** fuori campione sceglie peggio della media (20 % migliore −0,165 R contro −0,093 di tutti); sulla direzione
  correlazione +0,001. Nessun vantaggio.
- **Esclusi:** momentum 1h–14g, forza relativa, anticipo di BTC, stagionalità, momentum di mezza giornata, tendenza a 28
  giorni (il +0,20 R iniziale era l'artefatto di una sola fase di partenza: +0,02 R su tutte — rilievo di Opus,
  riprodotto), flusso degli ordini, open interest e funding come operazioni.
- **Indizi deboli, non validati:** folla lunga all'estremo dopo un calo (+0,25 R, 44 episodi, t 1,1); capitolazione ampia +
  ritorno dei compratori (+0,10 R, t 0,9); inversione del residuo rispetto a BTC agli estremi (t ≈ 1).
- **Regola negativa sostenuta:** niente short dopo un'esplosione di volatilità (−0,23 R, t −3,2).
- **Limite strutturale:** leva minima 15× = stop ≤ 3,6 %, sotto l'ATR giornaliero mediano (4,9 %).
- Registro: 22 voci in `backend/v3/x2/lab/esperimenti.jsonl` (11 escluso, 7 debole, 3 da verificare, 0 validato).

## Preparato, non attivo
- `hybrid.py`: quadro compatto, verdetto validato, tabellone ombra appaiato, budget cumulativo (50 USD totale, per modello,
  per giorno) che rifiuta ogni chiamata finché la spesa non è autorizzata. Piano: circa 35 USD per 14 giorni prospettici
  più una prova storica anonima.
- `lab/collect_positioning.py`: raccolta prospettica di open interest, funding, long/short (endpoint pubblici verificati).
  Non pianificata.

## Dati di laboratorio aggiunti sulla VPS (solo pubblici, nessuna chiave)
Candele 5m Bitget 06/2025–06/2026 (35 MB), candele 4h 2021–06/2025 (4 MB), flusso ordini e metriche Binance del solo
periodo di ricerca (36 + 92 MB), ambiente Python di ricerca con numpy e LightGBM (236 MB). Disco all'89 % (4,5 GB liberi).

## Incidente di laboratorio
Alle 21:25 UTC la guardia ha interrotto uno scarico di dati per pressione di memoria (più lavori di laboratorio insieme).
Servizi `superbot-evx-*` rimasti attivi (verificato con `systemctl`); da allora un solo lavoro alla volta.

## Non fatto
Adattatore verso il runner, Ghost prospettico, dashboard, diagnostica delle uscite; correzione Telegram del TP pronta ma
non installata; repository privato Evolution-X ancora non raggiungibile; riserve non aperte.

## Decisioni che servono dal proprietario
1. Quale configurazione apre le posizioni PAPER nel collaudo X2 (o X2 solo in ombra accanto a V3).
2. Autorizzazione della spesa AI (piano 35 USD, tetto 50).
3. Raccolta dei dati di posizionamento sulla VPS (lettura pubblica leggera).
4. Accesso in lettura al repository Evolution-X.
