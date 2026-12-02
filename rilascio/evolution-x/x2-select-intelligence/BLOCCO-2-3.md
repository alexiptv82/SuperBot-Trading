# Evolution X 2.0 — Select Intelligence · Blocchi 2 e 3 (02/12/2026)

Stato: **laboratorio**. Nulla installato, collaudo V3 invariato, nessuna chiamata AI a pagamento.
Sorgente: copia locale `wt-x2`, ramo `x2/select-intelligence`, commit `10f8b3b` (base = stage installato
`529095dce691e191`). Qui: `src/` (file leggibili), `evx-x2-blocchi-1-3.patch` (differenza completa rispetto alla
base; sostituisce `evx-x2-blocco1.patch`), `risultati/ricerca/` (output di ogni esperimento, così come è uscito).

**In una riga:** il replay è stato corretto e verificato anche da una revisione indipendente (Opus); su 11 mesi di
storico e oltre venti esperimenti **non esiste oggi un vantaggio validato**, né nelle strategie del blocco 1 né nelle nuove
ipotesi; restano due indizi deboli da seguire in Ghost (il terzo, la «folla lunga», è stato provato sul campione lungo e non ha retto: E27). L'infrastruttura per confrontare Quant, Opus, Fable e
DeepSeek sugli stessi punti di decisione è pronta e non ha ancora speso nulla.

R = perdita allo stop, costi inclusi, come la calcola il RiskManager. «t» = media divisa per il suo errore; dopo
decine di prove, sotto 3 non è un'evidenza.

## 1. Difetti del simulatore corretti

| Difetto | Correzione | Prova |
|---|---|---|
| Un ordine limite diventava posizione alla decisione, con prezzo, esito e stop futuri | La decisione crea un **ordine** che riserva rischio e margine con i soli fatti noti; diventa posizione all'evento di esecuzione, altrimenti scade e libera la riserva | 3 test |
| Dimensione calcolata sul prezzo di esecuzione futuro | Quantità fissata sul prezzo noto alla decisione (chiusura o limite dichiarato) | test |
| Margine, leva e liquidazione approssimati | Preventivo chiesto al **RiskManager effettivo** (`backend/v3/risk.py`) con la politica della run PAPER e la leva «fit» del motore: rischio per operazione, aperto 12 %, stesso lato 10 %, margine 20 %/400 USDT e 55 % totale, pavimento, stop entro il 60 % della distanza di liquidazione, perdita/margine 60 % | 2 test |
| Registro costruito e salvato anche sul periodo riservato; esiti a cavallo del confine | Periodi separati **alla fonte**: le candele fuori periodo non entrano in memoria; un esito che attraversa il confine resta «troncato» e non conta né insegna | 2 test |
| Calo massimo in % del capitale iniziale | In % **del picco**; equity realizzata e **valorizzata** (ogni 15 minuti, al prezzo peggiore del quarto d'ora) | 2 test |
| Funding dichiarato in modo generico | Dichiarato per data: la fonte Bitget dà solo 90 giorni (dal 04/09/2026): 16.256 candidati su 19.975 senza funding addebitato. Costo misurato con lo storico Binance: in media +0,2 bp a regolamento | rapporto |
| (revisione Opus) pareggio diverso dalla produzione per gli ingressi limite | Stesso livello di `exits.py`: due commissioni piene + slippage | test |
| (revisione Opus) ordine limite tagliato dalla fine dei dati contato come «non eseguito» | Troncato: non conta | test |
| (revisione Opus) posizioni troncate chiuse senza commissione | Commissione addebitata, risultato riportato a parte | — |
| (revisione Opus) rischio d'integrazione: la quota di rischio del runner è una frazione del massimo, non dell'equity | `risk_scale_for` + test di parità con `_scale_in_cap` | test |

**Il periodo riservato era contaminato? Sì, in modo lieve.** Un'analisi per quindicine aveva stampato il rendimento
di BTC del 1–15 ottobre e incluso i candidati del 3 ottobre; gli esiti di fine settembre usavano prezzi successivi
al confine; il registro esportato conteneva le righe riservate (mai analizzate). Inoltre le operazioni Golden
(12–16/10) stanno in quel periodo. **Nuova ripartizione**, applicata dal codice (`lab/periods.py`):

| Periodo | Date | Uso |
|---|---|---|
| ricerca | 01/12/2025 → 31/10/2026 (11 mesi) | tutto il lavoro di questo blocco |
| riserva recente | 01/11/2026 → 02/12/2026 | mai letta |
| riserva storica | 05/06/2025 → 30/11/2025 | scaricata il 02/12, mai analizzata |

Le riserve si aprono una volta sola, a regole ferme, e ogni apertura lascia traccia. **Non sono state aperte:**
nessuna regola ha meritato la verifica finale.

**Controlli indipendenti del simulatore.** (a) Le 205 operazioni storiche reali di Falco/Toro con candele disponibili,
rilette sul simulatore: stesso esito stop/bersaglio in 171 casi su 176; R reale +0,652 contro simulato +0,643 sulle
Golden. (b) Specchiando i prezzi, un LONG diventa uno SHORT con lo stesso esito (test). (c) Revisione del codice da
parte di Opus: nessun uso del futuro, nessuna differenza dal codice di rischio di produzione che cambi un numero.

Resta un limite dichiarato: 1 operazione su 1.473 ha avuto un'escursione oltre la distanza di liquidazione (salto di
prezzo); passo quantità e nozionale minimo sono uguali per tutti i mercati.

## 2. Strategie ed esperimenti eseguiti

Dati: 9 mercati Select + ETH, candele a 5 minuti (Bitget pubblico) per 18 mesi senza buchi; candele a 4 ore dal 2021
a metà 2025; flusso degli ordini a mercato, open interest, rapporto long/short e funding dagli archivi pubblici
Binance (solo periodo di ricerca). Registro completo: `src/backend/v3/x2/lab/esperimenti.jsonl` (23 voci).

| Famiglia | Esito | Numero chiave |
|---|---|---|
| S1–S7 del blocco 1, replay corretto, 11 mesi | escluso | lordo ≈ 0; netto da −0,01 a −0,21 R |
| Momentum 1 ora – 14 giorni (serie storica) | escluso | nessuna cella con \|t\| > 2,1 |
| Forza relativa fra i mercati | escluso | inversione di 0,3–6,7 bp, sotto i costi |
| BTC che anticipa le alt | escluso | 0,5–1,9 bp |
| Ora del giorno, giorno della settimana | escluso | \|t\| ≤ 2,0 su 31 prove |
| Giornate di movimento ampio (tipo Golden) | debole | la mattina +28/+72 bp (t ≤ 2,2), il pomeriggio nulla |
| Momentum di mezza giornata | escluso | −0,1/−0,3 R come operazione |
| Rimbalzo dopo capitolazione | debole | deriva +68 bp a 24 ore; come operazione +0,06/+0,10 R (t < 1) |
| LightGBM come filtro dei candidati | escluso | sceglie peggio della media (sotto) |
| LightGBM sulla direzione a 12 ore | escluso | correlazione fuori campione +0,001 |
| Tendenza a 28 giorni (2021–2025) | escluso | +0,20 R su una fase di partenza, +0,02 R (t 0,7) su tutte |
| Flusso degli ordini a mercato | debole | 1–2 bp; migliora di poco l'ingresso sul rimbalzo |
| Open interest, folla, funding (11 mesi) | debole | folla lunga all'estremo: +0,25 R su 44 episodi (t 1,1) |
| Folla lunga sul campione lungo 2021–2025 (E27) | escluso | 40 episodi, −0,12 R a 24 ore; con il segnale a ogni ora 61 episodi, 0,00 R |
| SHORT con open interest in crescita, 2021–2025 (E27) | escluso | −0,095 R su 1.123 operazioni (t −2,7) |
| Esplosione di volatilità | debole | LONG +0,04 R; **SHORT −0,23 R (t −3,2)** |
| Inversione del residuo rispetto a BTC, estremi | da verificare | +79/+148 bp netti (t ≈ 1) |

Tre risultati apparentemente positivi sono stati smontati dalle verifiche, non pubblicati come successi: una mappa
campionata su una sola fase oraria, una media «per grappolo» distorta, e la tendenza a 28 giorni provata su un solo
giorno di partenza (rilievo della revisione Opus, poi riprodotto).

## 3. Perché le strategie precedenti non funzionavano

Sul Ghost di 11 mesi (18.587 candidati eseguiti con ordine limite):

| | Netto | Lordo | Costi | Stop iniziale colpito | Massimo favorevole mediano |
|---|---|---|---|---|---|
| LONG | −0,066 R | −0,011 R | 0,056 R | 58 % | 0,94 R |
| SHORT | −0,015 R | +0,040 R | 0,056 R | 56 % | 1,01 R |

- **Il vantaggio lordo è circa zero**: le regole d'ingresso non prevedono la direzione meglio di una moneta. Quello
  che resta è il costo (0,06 R con ordine limite, 0,10–0,12 R a mercato).
- **Il risultato dipende dalla direzione del mese, non dal segnale.** Short nei mesi in cui BTC scende +0,08 R, nei
  mesi in cui sale −0,22 R; i long al contrario. Perfino conoscendo in anticipo il verso del mese si otterrebbe +0,08 R.
- **Gli short non sono difettosi.** Su 11 mesi con mercati misti rendono quanto i long; «perdono in ogni quindicina»
  valeva per il solo periodo rialzista giugno–ottobre del blocco 1. Simulatore simmetrico e conforme allo storico reale.
- **Il filtro adattivo insegue il passato.** Il libro degli esiti e LightGBM imparano ciò che ha funzionato il mese
  prima, che il mese dopo non funziona.
- **Portafoglio (ricerca, senza pavimento del capitale per misurare tutto il periodo):**

| Variante | Operazioni | R per operazione | Netto USDT |
|---|---|---|---|
| X2 adattivo | 1.473 | −0,053 | −1.798 |
| X2 con soglia +0,10 R | 885 | −0,038 | −1.377 |
| Profilo fisso Selettivo / Dinamico / Offensivo | 1.697 / 1.306 / 961 | −0,067 / −0,055 / −0,106 | −1.828 / −1.905 / −1.976 |
| Solo ingressi a mercato | 1.207 | −0,110 | −1.927 |
| Senza filtro, tutto Dinamico | 1.675 | −0,080 | −1.975 |
| Solo momentum con regole V3, senza AI | 1.618 | −0,083 | −1.962 |

  Con il pavimento a 1.400 USDT ogni variante si ferma a −600. Commissioni: 1.511 USDT su 1.473 operazioni.

## 4. Le operazioni Golden

- 93 operazioni in quattro giorni: **12/10 +1.219 USDT (93 % vincenti) e 14/10 +974 (82 %)**; 13/10 −148 e 15/10 −184.
  Il 12 e il 14 ottobre il paniere è sceso del 6,7 % e del 3,1 % con 9 mercati su 9 in calo; il 13 e il 15 è risalito.
- Erano fino a 13 short contemporanei, circa il 3 % di rischio ciascuno: **rischio aggregato intorno al 20 % del
  capitale**, oltre il tetto attuale del 12 %. Due scommesse sulla direzione del mercato, non 93 segnali indipendenti.
- Ore 12–24 UTC +1,35 R, ore 0–12 UTC −0,52 R. Il volume ≥ 2× **non** distingue le vincenti (+0,60 contro +0,66 R).
- Dopo il 16/10 lo stesso motore: −0,26 R, 33 % di vincenti, commissioni 841 USDT su −1.342 netti, 2 liquidazioni.
- Uscite: stop a 1,2 ATR e bersaglio a 1,8 R, come il piano già in X2; la spinta favorevole durava poco (in media
  +0,30 R dopo un'ora, già negativa dopo quattro): il bersaglio vicino incassava prima del rimbalzo.
- **Caratteristica riconoscibile prima dell'ingresso: non trovata.** Le giornate di ribasso ampio non proseguono in
  modo affidabile da quando diventano evidenti (ore 14 UTC: +15 bp, t 0,8; ore 16–18: negativo).
- Regola recuperata (negativa, ben sostenuta sugli 11 mesi): **non aprire short dopo un'esplosione di volatilità**
  (−0,23 R, t −3,2). Le Golden entravano proprio lì (volume mediano 2,15×, RSI 31) e hanno vinto solo nelle due
  giornate in cui il ribasso è proseguito.

## 5. LightGBM

Walk-forward mensile a finestra crescente, purga ed embargo di 2 giorni, 8 mesi fuori campione, 19.936 candidati.

| Selezione | R netto per operazione |
|---|---|
| Tutti i candidati | −0,093 |
| Base semplice (gruppi strategia/lato/regime con media storica > 0) | −0,126 |
| LightGBM, previsione > 0 | −0,184 (t −2,6) |
| LightGBM, 20 % migliore | −0,165 |
| LightGBM, 20 % peggiore | −0,021 |

Non apporta vantaggio: né come filtro, né come classifica, né sulla direzione (campione denso di 68.652 righe:
correlazione fuori campione +0,001). Le caratteristiche che usa di più (rendimento a 7 e 14 giorni) cambiano segno da
un mese all'altro. Nessun altro algoritmo provato fa meglio (regressione lineare: peggio).

## 6. Nuove ipotesi con più potenziale

Nessuna è validata. In ordine di interesse, da seguire in Ghost e da provare su un campione più lungo:

1. **Capitolazione ampia + ritorno dei compratori a mercato** → LONG: deriva +90 bp a 24 ore (t 3,9), come operazione
   +0,10 R (t 0,9). Mai su un crollo isolato di un solo mercato (−0,21 R, t −2,3).
2. **Inversione del residuo rispetto a BTC agli estremi** (neutrale al mercato): +79/+148 bp netti, t ≈ 1.

**Provata e caduta: la «folla lunga all'estremo»** (rapporto long/short dei conti, z a 30 giorni ≥ 3 → LONG). Sugli 11
mesi dava +0,25 R su 44 episodi (t 1,1). Prova sul campione lungo, dicembre 2021 – maggio 2025, con regola e criterio
scritti prima di leggere i dati (R ≥ +0,10, t ≥ 2,5, almeno tre anni positivi, eccesso sul controllo):

| Regola (stop 3,4 %, costi e funding reali) | Episodi | R a 24 ore | R a 72 ore |
|---|---|---|---|
| Dichiarata: segnale alla chiusura delle candele a 4 ore | 40 | −0,124 | −0,033 |
| Soglia 2,5 | 163 | −0,063 | −0,112 |
| Robustezza (aggiunta dopo): segnale in una qualsiasi ora | 61 | +0,005 | −0,008 |
| Controllo: LONG senza condizione, tutte le fasi | 64.529 | −0,050 | −0,040 |

Criterio non raggiunto: esclusa come regola. Un dato resta utile: **senza stop** il prezzo dopo il segnale sale di
121 bp in 24 ore e di 218 bp in 72 ore (61 episodi, t 1,4; controllo −7 / +12 bp), stessa direzione e stessa grandezza
degli 11 mesi di ricerca. Il movimento però arriva dentro una volatilità che colpisce lo stop consentito nel 46 % dei
casi a 24 ore e nel 70 % a 72 ore. Inoltre il segnale è raro (15–45 episodi l'anno su nove mercati): anche se
reggesse non cambierebbe il risultato del bot. Output: `risultati/ricerca/E27-folla-storico.txt`.

Limite strutturale emerso (confermato da E27): la leva minima autorizzata (15×) impone stop entro il 3,6 %, mentre l'ATR giornaliero
mediano è 4,9 %. Gli effetti misurati maturano in 12–72 ore e con questo stop una parte consistente del movimento viene persa per strada.

## 7. Confronto Quant / Opus Hybrid / Fable Hybrid

Pronto in `hybrid.py`, senza rete e senza spesa:

- **Stessa infrastruttura.** Cambia solo lo stratega: A nessuno · B Opus · C Fable · riferimento DeepSeek.
- **Che cosa decide l'AI:** LONG, SHORT o NO_TRADE su ogni mercato; può contestare un candidato o proporne uno; indica
  ingresso e convinzione, che orienta il profilo (Selettivo < 0,5 · Dinamico · Offensivo ≥ 0,75). Stop, dimensione,
  leva e tetti restano del motore e del RiskManager. Senza risposta valida il motore prosegue da solo, a rischio pieno.
- **Confronto appaiato sugli stessi punti** (tabellone ombra): ogni decisione di ogni configurazione riceve l'esito
  del simulatore con regole e costi veri, senza aprire nulla. NO_TRADE vale 0 R.
- **Niente contaminazione temporale:** prove storiche con quadro anonimo (mercati rinominati, nessuna data, nessun
  prezzo assoluto) e soprattutto confronto prospettico sul mercato corrente.
- **Budget cumulativo** dentro il motore: tetto totale 50 USD, per modello, per giorno; finché la spesa non è
  autorizzata ogni chiamata è rifiutata.

Piano economico (listino del 02/12/2026, da riverificare in Console):

| Voce | Chiamate | Costo unitario | Totale |
|---|---|---|---|
| Opus, prospettico 14 giorni, ~24 decisioni al giorno | 336 | 0,025 USD | 8,4 |
| Fable, prospettico 14 giorni, 10 decisioni al giorno (gli stessi punti) | 140 | 0,070 USD | 9,8 |
| DeepSeek, riferimento | 336 | 0,002 USD | 0,7 |
| Prova storica anonima, 150 punti, modalità batch (−50 %) | 150 × 3 | 0,015 / 0,040 / 0,002 | 8,5 |
| Margine (istruzioni non in cache, messa a punto, tentativi falliti) | | | 7,6 |
| **Previsto** | | | **35** (tetto 50) |

Una chiamata = un quadro collettivo di tutti i mercati (circa 2.500 token in ingresso, di cui 1.300 di istruzioni in
cache; 1.000–1.500 in uscita, ragionamento compreso). Con 140 punti appaiati si distingue solo una differenza di
almeno 0,25 R per operazione; per differenze più piccole il confronto prosegue con il solo Opus a circa 0,6 USD/giorno.

Onestà sul valore atteso: con le sole candele l'AI vede gli stessi numeri in cui la ricerca non ha trovato
informazione. Il quadro deve quindi includere ciò che le candele non hanno (posizionamento, funding, flusso), che è
gratuito.

## 8. Risultati economici

- **Ricerca (11 mesi):** tutte le varianti perdono; la migliore −0,038 R per operazione. Tabella al punto 3.
- **Verifica indipendente:** non eseguita. Le due riserve sono intatte e restano per la prima regola che lo meriterà.
- **Obiettivo 200–300 USDT al giorno:** nessun effetto misurato lo sostiene. Le giornate Golden da +1.000 USDT
  erano esposizione direzionale al 20 % di rischio aggregato, che nelle giornate opposte perde altrettanto.

## 9. Componenti pronti

| Pronto e testato (45 test) | Non pronto |
|---|---|
| Motore decisionale, profili di rischio, protezione dei profitti | Adattatore verso il runner (versione X2 in Live Evolution) |
| Simulatore conforme alle uscite di produzione | Ghost prospettico nel journal |
| Replay con RiskManager effettivo e ordini in attesa | Chiamate reali ai modelli e collegamento al Credit Guardian |
| Periodi di ricerca e riserve applicati dal codice | Aggiunte alla dashboard |
| Strato AI condiviso, tabellone ombra, budget cumulativo | Diagnostica delle uscite |
| Memoria degli esperimenti (23 voci) | Ordini limite nel runner (oggi apre solo a mercato) |
| Raccolta dei dati di posizionamento (preparata, non pianificata) | |
| Correzione Telegram del take profit (blocco 1, non installata) | |

## 10. Percorso più rapido verso il collaudo PAPER integrato

1. **Adattatore** `X2Analyst` come modalità di Live Evolution con ritorno a V3, ingressi a mercato, fotografia delle
   regole per posizione, quota di rischio corretta; Ghost di ogni candidato nel journal.
2. **Tabellone ombra prospettico** per A, B, C e DeepSeek con il budget collegato al Credit Guardian; raccolta dei dati
   di posizionamento; aggiunte minime alla dashboard; correzione Telegram e diagnostica delle uscite.
3. **Verifica integrata, comando di rilascio e procedura di ritorno a V3**; installazione solo dopo la fine del
   collaudo V3 (04/12, 13:04 UTC) e su autorizzazione.

Decisioni che servono dal proprietario: quale configurazione apre le posizioni PAPER durante il collaudo; il budget
AI; la raccolta dei dati di posizionamento sulla VPS; l'accesso al repository Evolution-X.

## Come rifare i conti

```
# dal sorgente, sempre attraverso superbot-lab (un lavoro alla volta)
python -m backend.v3.x2.lab.ledger_tool --data c5m-pre --data c5m --period ricerca --funding funding.json --out registro.pkl.gz
python -m backend.v3.x2.lab.run_replay --ledger registro.pkl.gz --data c5m-pre --data c5m --funding funding.json --no-floor --out rapporto.json
X2_DATA=c5m-pre:c5m python -m backend.v3.x2.lab.exp_map2          # e gli altri exp_*.py
python -m backend.v3.x2.lab.registry cerca <parola>                # prima di ogni nuova prova
```

Incidente di laboratorio: alle 21:25 UTC la guardia ha interrotto uno scarico di dati per pressione di memoria (più
lavori di laboratorio insieme). I servizi di Evolution X sono rimasti attivi; da quel momento un solo lavoro alla volta.
