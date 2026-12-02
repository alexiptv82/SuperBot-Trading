# 02/12/2026 19:16 Europe/Rome — X2 Select Intelligence, Blocco 1: motore di laboratorio e primo replay (Claude)

Mandato di sviluppo del proprietario ricevuto il 02/12 (architettura approvata, filosofia offensiva, tre profili di
rischio 1,5 / 2,5 / 4,3 %, universo Select, sviluppo in laboratorio su ramo separato; NON autorizzati installazione,
modifiche al collaudo V3, risorse a pagamento).

## Fatto
- Ramo pubblico `claude/x2-select-intelligence-20261202` @ `60f9e7de`: `rilascio/evolution-x/x2-select-intelligence/`
  con `BLOCCO-1.md`, `src/` (file nuovi), `evx-x2-blocco1.patch` (differenza completa dalla base), `risultati/`.
- Sorgente di sviluppo: copia locale `~/brain-unico-lab/wt-x2`, ramo `x2/select-intelligence` @ `8b47412`
  (base = stage installato `529095dce691e191`). Il repository privato Evolution-X resta non raggiungibile (404).
- Pacchetto `backend/v3/x2/` (solo libreria standard: il runner EVX non ha numpy): dati, caratteristiche, regime,
  strategie S1–S7, simulatore prudente di ingressi/uscite, libro degli esiti (valore atteso netto), rischio adattivo
  a tre profili dentro i tetti autorizzati, protezione dinamica dei profitti, replay di portafoglio, misure.
- Correzione Telegram: il take profit dell'apertura viene dalla fotografia della posizione (non installata).
- Test: 25 (motore 21 + Telegram 2 + 2 esistenti del feed), tutti verdi via `superbot-lab`; 8 mutazioni mirate,
  7 rilevate, 1 equivalente. Dati: Bitget pubblico, candele 5 minuti, 180 giorni, 11 mercati, nessun buco
  (`~/brain-unico-lab/data/x2`, 26 MB); funding solo ultimi 90 giorni.

## Risultati (periodo di sviluppo 05/06–03/10; l'ultimo terzo NON e' stato letto)
- Ghost storico, 6.872 candidati: S1–S6 fra −0,06 e −0,14 R netti per operazione; S7 +0,04 R (non significativo).
  S5 senza eventi (funding mai oltre 3 bp).
- Portafoglio senza pavimento del capitale: X2 adattivo 407 operazioni, −0,008 R, −895 USDT; senza filtro −0,085 R,
  −1.759 USDT; solo S6 con regole V3 senza AI −0,115 R, −1.721 USDT. Con il pavimento a 1.400 USDT ogni variante si
  ferma in poche settimane a circa −600/−700 USDT.
- Short in perdita in ogni quindicina; long positivi solo nelle quindicine di forte rialzo. Profilo Offensivo su
  segnali senza vantaggio misurato = perdita maggiore. Ingressi limite +0,02/+0,04 R rispetto al mercato.

## Stato operativo
Nessuna modifica alla VPS, nessuna spesa AI, collaudo V3 PAPER invariato (termina il 04/12 13:04:52 UTC).

## Prossimo
Blocco 2–3: ricerca del vantaggio sul registro dei candidati (filtro LightGBM walk-forward, strategie da ipotesi
verificabili), integrazione come analista X2 (`brain_unico.evolution.mode = "x2"`), una sola verifica finale
sull'ultimo terzo. Aperti: accesso al repository Evolution-X, ambiente per elaborazioni pesanti, budget AI.
