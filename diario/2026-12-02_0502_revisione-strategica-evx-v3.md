# 02/12/2026 — Revisione strategica di Evolution X: confronto con Falco, Toro e Brain, proposta V3 (solo analisi)

Nessuna modifica: VPS, strategia attiva, collaudo e protezioni sono invariati e non c'è stata nessuna spesa AI.

**Fonti:**
- codice installato (`/opt/superbot-evx-current`, rilascio `c7d28192`), in sola lettura;
- codice dei classici (`backend/desk/`);
- misure già registrate in questo diario: 22/10 (Hawk e Bull, R netti) e 25/11 (storici ricostruiti).

**Limiti:**
- gli storici grezzi in `/opt/superbot-desk-data/` e il journal EVX sono leggibili solo da root;
- Falco e Toro restano **semanticamente non certificati** (decisione del 21/11): i loro numeri sono indicativi.

## Fase 1 — La prima operazione
Non ricostruibile da Claude: il journal EVX appartiene a `superbot-evx-brain`. Lo script in sola lettura
`ricostruisci_operazioni.py` e il comando esplicito `COMANDO-RICOSTRUZIONE.txt` sono pronti. L'output contiene tutti gli
eventi del simbolo, da 35 minuti prima dell'apertura alla chiusura: decisione, snapshot v2 con Fusion, filtri,
consulenza Claude, apertura (leva, margine, stop), spostamenti dello stop, riduzioni, chiusura. Aggiunge l'operazione
Ghost corrispondente e le statistiche corrette. L'analisi, compreso il giudizio sull'errore strategico o tecnico, si
completa appena il proprietario esegue il comando.

**Da sapere prima di giudicarla:** il profilo B rischia fino al **4,3 % del capitale per operazione**
(`max_loss_fraction` 0,043, circa 86 USDT su 2.000). Una sola perdita piena allo stop vale quindi circa −4 %, a
prescindere dalla qualità della strategia.

## Fase 2 — Cosa facevano davvero i classici

### Dati misurati
| Bot | Operazioni | Risultato | Fonte |
|---|---|---|---|
| Falco (Hawk) | 335 | netto +334 USDT su 1.000 | non certificato |
| Falco, campione ripulito | 130 | +0,106 R in media, 43,9 % vincenti, IC 95 % [−0,56; +0,71] | 22/10 |
| Toro (Bull) | 151 | netto −304 | non certificato |
| Toro, campione ripulito | 36 | +0,005 R | 22/10 |
| Brain V3 (`paper20261111`) | 98 | netto −199: lordo +658, commissioni 857 | 25/11 |
| Brain libero | 182 | netto −1.030 | 25/11 |

**Correzione (stessa giornata):** le «oltre 90 operazioni» sono le **93 posizioni golden di Hawk #2 e Bull #1**
(12–16/10), non le 98 del Brain V3. Analisi completa nella sezione «Le 93 operazioni golden» qui sotto.

### Cosa ne segue
1. **Nessun bot storico ha un vantaggio stabile dimostrato.** Sull'intera storia tutti gli intervalli di confidenza
   includono lo zero. L'unica eccezione è il periodo golden (+0,59 R in 4 giorni), legato a un regime di mercato:
   vedi sotto.
2. **Il Brain V3 aveva un lordo positivo, distrutto dalle commissioni**: 857 USDT su 98 operazioni. La causa sono stop
   stretti con leva alta: con 16 bp di costi, uno stop allo 0,4 % paga 0,4 R a ogni operazione.
3. **Dove c'era qualcosa di positivo, era SHORT** in regime ribassista o laterale:
   - Hawk: ribassista/short +0,23 R (67 operazioni), laterale/short +0,13 R (47);
   - Bull: ribassista/short +0,17 R (15).
4. **I LONG sono stati sempre negativi:** Hawk −0,86 e −1,07 R, Bull −1,16 R. I campioni sono piccoli ma coerenti.

### Le caratteristiche utili dei classici
1. **Visione trasversale.** Una sola chiamata AI per ciclo riceveva tutti i circa 30 mercati, con punteggio tecnico,
   notizie, rapporto long/short, funding, statistiche per simbolo e appunti di coaching. Il modello sceglieva il
   migliore *confrontando*, non giudicando ogni mercato da solo.
2. **Prompt operativo, non neutro.**
   - Missione dichiarata (scalper H24, oppure posizioni medie per Toro) e setup espliciti: breakout confermato,
     momentum, volume sopra la media, contrarian sul rapporto long/short.
   - Soglie per fascia di mercato: 60 per BTC, ETH, XAU e XAG; 70 per gli altri.
   - Rapporto rischio/rendimento minimo 1:2 e presa parziale del 35 % a 2 R.
3. **Ciclo accelerato con posizioni aperte**: 15 minuti invece di 30.
4. **Gestione attiva**: hold, close, partial_close, DCA (quest'ultimo da non recuperare).

### Cosa non recuperare
Stop allo 0,2–0,6 % con leva 15–45x, DCA su posizioni in perdita, ingressi in due quote, «evita simboli con WR < 40 %»
su campioni minimi. Sono proprio i fattori che hanno trasformato un lordo positivo in perdite.

### Le 93 operazioni golden (aggiunta del 02/12, mattina)
Fonte: `diario/analisi-run-2026-10-27/positions.csv`, l'audit forense del 27/10 con 357 posizioni complete e le
caratteristiche d'ingresso registrate. Script riproducibile: `diario/2026-12-02_analisi-93-golden.py`. R = netto /
(margine × leva × distanza dello stop).

**Cosa facevano.**
- 93 posizioni in 4 giorni, circa 22 al giorno su una ventina di mercati.
- Netto +1.861 USDT: lordo +2.145, commissioni 283.
- 91 su 93 erano SHORT.
- Uscite: 54 a take profit, 34 a stop.
- Risultato medio **+0,59 R**, con intervallo di confidenza al 95 % [+0,31; +0,88] e 62 % di vincenti.
- Non dipendeva da pochi colpi: senza le 5 migliori resta +0,52 R.

**Il setup.**
- Ingresso: trend ribassista su 4h e 1h, rottura dei minimi (62 su 89 ingressi) e volume oltre 1,5 volte la media
  (mediana 2,15×).
- BTC in calo nelle 24 ore precedenti (mediana −1,5 %).
- Geometria: stop a circa 1,2 × ATR, cioè circa l'1,2 % del prezzo; target a 1,8 R; leva circa 23; tenuta mediana
  circa 4 ore.
- Con stop larghi, le commissioni valevano appena **0,12 R** per operazione.

**Cosa è successo dopo il 16/10.** Stesso motore (`signals.py` identico, verificato il 29/10), stessa direzione e
frequenza simile (25 al giorno). Risultato su 251 SHORT: **−0,23 R** [−0,38; −0,07]. Lo stesso setup golden, rottura
più volume, è sceso a **−0,43 R** su 61 operazioni.

Il mercato era cambiato:
- nei 5 giorni golden BTC −2,6 %, con volatilità giornaliera del 2,0 %;
- nella finestra successiva +1,0 %, con volatilità dell'1,4 %.

**Conclusione.** La capacità dei classici era **un buon adattamento a un regime**: continuazione SHORT in un mercato
ribassista impulsivo e volatile. Il difetto non era la soglia. Era che **non si accorgevano che il regime era finito**:
hanno continuato con la stessa frequenza e hanno perso tutto il guadagno, e anche di più.

**Due indizi stabili in entrambi i periodi** (esplorativi: trovati sugli stessi dati, da verificare fuori campione):
- **Volatilità bassa = perdita.** Con ATR 1h sotto lo 0,9 %: −0,39 R dopo il 16/10 (145 operazioni).
- **SHORT in ipervenduto = perdita.** Con RSI 1h sotto 30: +0,25 R nelle golden, −0,96 R dopo (20 operazioni).
- Insieme, ATR ≥ 0,9 % e RSI ≥ 30:
  - golden +0,90 R (27 operazioni);
  - dopo +0,04 R (101), contro −0,41 R del resto (150).
- Il filtro non crea un guadagno nel regime sbagliato, ma **evita la maggior parte della perdita**.

## Fase 3 — Evolution X V2 a confronto

Valori letti dal rilascio installato.

| Aspetto | Classici | EVX V2 | Giudizio |
|---|---|---|---|
| **Prompt DeepSeek** | Ruolo, setup, soglie, rischio/rendimento, gestione | Neutro: «NO_TRADE oppure OPEN», scegli una strategia dalla libreria, nessuno stile operativo, nessuna geometria dello stop | **Restrittivo senza proteggere.** Un modello con ragionamento alto, chiamato su un solo mercato senza termini di paragone, sceglie l'astensione: 5 proposte su 62 analisi. |
| **Unità di analisi** | Tutti i mercati in una chiamata | Una chiamata per mercato | **Causa principale della scarsa reattività.** |
| **Frequenza e copertura** | 30 minuti (15 con posizioni aperte), tutti i mercati | 30 minuti; il Pacing concede 2–11 analisi per giro; rotazione di un mercato per giro (un giro completo in circa 13,5 ore) | **Elimina opportunità.** Un mercato viene visto in media ogni 4 ore e mezza; 5 mercati mai analizzati in 10 giri. |
| **Soglia di confidenza** | 60/70 su 100 | 0,56 minima; consulenza sotto 0,60 per BTC, ETH, XAU, XAG e sotto 0,70 per gli altri | Neutra: ha fermato 2 proposte a 0,55. Abbassarla non serve. |
| **Filtro di trend sui LONG** | Nessuno | LONG solo con trend al rialzo su 1h e 4h | **Protegge**: tutti i LONG storici sono negativi. Da mantenere. |
| **Costi rispetto a R** | Ignorati | Rifiuto se i costi superano 0,3 R (stop minimo circa 53 bp) | **Protegge**: è la lezione del Brain V3. Però DeepSeek non conosce lo stop minimo e propone stop che verranno rifiutati: proposta sprecata (XAU). |
| **Stop e take profit** | TP1 a 2 R con presa parziale del 35 %, TP2 a 3–4 R | Parziale del 35 % a 2 R, pareggio a 2 R, trailing da 2,5 R (distanza 1 R), TP a 3,5 R | Buona protezione dei profitti; da verificare se il pareggio a 2 R arriva troppo tardi. |
| **Veto di Claude** | Nessuno | Sulle proposte incerte o a bassa confidenza | **Protegge**: le contestazioni sono risultate protettive (25/11). |
| **Budget Pacing** | Tetto giornaliero | Quota per giro e rotazione lenta | Limita la copertura **senza scegliere**: spende le chiamate per turno, non per qualità del setup. |
| **Opportunity Discovery e Router** | — | Solo Shadow; invalidati se manca un mercato del radar | Oggi non contano nulla per le decisioni PAPER. |
| **Adaptive Selectivity** | Solo il tetto di slot | Selettività crescente con il **profitto** (300 / 400 USDT), non con l'**esposizione** | **Al contrario di quanto chiede il proprietario**: a portafoglio vuoto è selettiva quanto a portafoglio carico. |
| **Gestione dinamica** | Gestione attiva | Revisione delle posizioni attiva; uscite indipendenti | Adeguata. |
| **Errori AI** | — | Timeout fisso di 30 s: circa il 7 % delle analisi perse | Difetto tecnico. |

### Sintesi della fase 3
- **Proteggono davvero il capitale:**
  - il filtro dei costi rispetto a R;
  - il filtro di trend sui LONG;
  - il veto di Claude;
  - i limiti del Risk Manager e del Profit Guardian;
  - le uscite indipendenti.
- **Eliminano opportunità senza proteggere:**
  - prompt neutro e analisi un mercato alla volta;
  - copertura lenta del Pacing;
  - stop minimo non comunicato al modello;
  - selettività legata al profitto anziché all'esposizione;
  - timeout di 30 s.
- **Conclusione:** il problema non sono le soglie, ma **come le opportunità arrivano al modello**.

## Fase 4 — Strategia candidata V3
Nessun minimo di operazioni. Protezioni non indebolite. Ogni parametro va pre-registrato.

1. **Scanner deterministico su tutti i 27 mercati, ogni 15 minuti, a costo AI zero.**
   - Gira solo su candele chiuse e calcola una scheda di setup intraday espliciti:
     - SHORT di continuazione in regime ribassista o laterale (l'unico segnale storico positivo);
     - breakout con volume sopra la media;
     - rientro da estremi in regime laterale;
     - contrarian su rapporto long/short e funding;
     - LONG solo dove il filtro di trend lo consente.
   - Per ogni candidato produce lato, livello d'invalidazione, **stop minimo ammesso** (il maggiore fra 1 ATR a 1h e
     costi/0,3) e distanza dal prossimo livello. Il radar esistente ne è la base.
2. **Una sola chiamata DeepSeek per ciclo, sui migliori K candidati**, scelti dallo scanner e confrontati fra loro come
   facevano i classici, invece di un mercato alla volta in rotazione.
   - K dipende dal budget. Se nessun candidato supera la soglia dello scanner, non si fa nessuna chiamata.
   - La copertura diventa completa e la spesa va dove c'è un setup.
   - Garanzia di copertura: ogni mercato viene comunque rivalutato dallo scanner ogni 15 minuti.
3. **Prompt V3 operativo.**
   - Missione intraday dichiarata e setup della scheda.
   - Stop minimo per mercato già fornito, così da non proporre stop che verranno rifiutati.
   - Target a 2 R verso un livello reale, altrimenti NO_TRADE.
   - Richiesta di classificare i candidati e motivare l'esclusione degli altri.
   - NO_TRADE resta sempre valido.
4. **Selettività crescente con l'esposizione** (scala pre-registrata, sempre dentro i limiti del Risk Manager).
   - Requisiti in funzione del rischio aperto e del rischio sullo stesso lato:

     | Esposizione | Confidenza minima | Rischio | Claude | Stesso lato |
     |---|---|---|---|---|
     | 0 posizioni | 0,56 | pieno | come oggi | — |
     | Rischio aperto ≥ 1/3 del tetto | 0,62 | 0,75× | — | correlazione con BTC penalizzata |
     | Rischio aperto ≥ 2/3 del tetto | 0,70 | 0,5× | conferma obbligatoria | — |

   - Il Profit Guardian per fasce di profitto resta com'è.
5. **Profitti:** restano la parziale del 35 % a 2 R e il trailing. Le varianti (pareggio a +1,5 R, trailing più
   stretto dopo la parziale, uscita per tempo se non si raggiunge +0,5 R in 4 ore) vanno valutate **solo come
   bracci controfattuali** sulle stesse candele, non applicate a priori.
6. **Eventi:** un'anomalia del radar (breakout o shock di volume) anticipa l'analisi di quel mercato nel ciclo
   successivo, usando una riserva della quota.
7. **Correzioni tecniche:**
   - timeout di DeepSeek preso dalla configurazione;
   - un mercato mancante nel radar non invalida il lotto;
   - E8.
8. **Interruttore di regime per ogni setup** (aggiunta del 02/12, dalle 93 golden).
   - Ogni setup dello scanner ha uno stato *attivo* o *in attesa*, calcolato solo con dati passati:
     - volatilità realizzata del mercato e di BTC;
     - esito in R delle ultime N operazioni Ghost dello stesso setup, con stop e target reali.
   - Se l'esito recente scende sotto una soglia pre-registrata (per esempio −0,2 R sulle ultime 20), il setup va in
     attesa e torna attivo solo quando il Ghost torna positivo.
   - È ciò che è mancato ai classici dopo il 16/10. Il Ghost di EVX esiste già e diventa il termometro del regime.
9. **Condizioni d'ingresso dalle golden**, da pre-registrare e verificare fuori campione prima di adottarle:
   - per i setup di continuazione, ATR 1h almeno allo 0,9 %;
   - nessuno SHORT con RSI 1h sotto 30, cioè niente inseguimento dell'esaurimento;
   - stop a 1–1,2 × ATR 1h, mai allineato alla soglia minima dei costi: con stop all'1,2 % le commissioni valgono circa
     0,12 R invece di 0,3 R;
   - target a 1,8–2 R come braccio controfattuale accanto al 3,5 R attuale. Nelle golden il target a 1,8 R è stato
     raggiunto 54 volte su 93.
10. **La frequenza segue il regime, non un obiettivo.** In regime impulsivo lo scanner produce molti candidati e il
    sistema opera come i classici; in regime piatto i setup vanno in attesa da soli.
11. **Cosa resta invariato:** Risk Manager, Credit Guardian, Profit Guardian, uscite indipendenti, filtro dei costi,
   filtro di trend sui LONG, veto di Claude. Niente DCA, niente stop sotto la soglia dei costi.

## Piano di confronto quantitativo (senza informazioni future)
1. **Dati:** candele Bitget a 15 minuti, chiuse e attestate, dei 27 mercati. Costi di 16 bp andata e ritorno,
   slittamento dello stop di 2 bp, stessi limiti del profilo B e stesso capitale di 2.000.
2. **Livello deterministico, rigiocabile senza AI:**
   - scanner V3, filtri V2 e geometria d'uscita, con varianti come bracci pre-registrati;
   - si misura quanti setup produce, quanti ne elimina ogni filtro e il loro esito netto in R su stop, target e
     tempo;
   - walk-forward con esclusione temporanea di almeno 48 ore fra addestramento e verifica;
   - Deflated Sharpe calcolato sul numero di bracci provati.
   - **Prova di fedeltà sui classici:** lo scanner V3 rigiocato dal 12 al 26/10 deve ritrovare il periodo golden e,
     con l'interruttore di regime, andare in attesa dopo il 16/10. Novembre, mai usato per scegliere le soglie, è la
     verifica fuori campione delle due condizioni (ATR ≥ 0,9 %, niente SHORT con RSI < 30).
3. **Livello AI, solo in avanti.** Le chiamate su dati passati non sono pulite: il modello potrebbe conoscere il
   periodo, e serve spesa. Quindi:
   - V3 in **Shadow accanto a V2 PAPER**, stesse candele e stessa quota AI, con budget da autorizzare;
   - confronto dopo un numero minimo di giorni e di operazioni fissato dal proprietario.
4. **Classici:** le operazioni registrate di Falco, Toro e Brain V3 ricalcolate in R netti con gli stessi 16 bp,
   suddivise per regime e lato, come riferimento e non come obiettivo (non certificate).
5. **Metriche pre-registrate:**
   - R netto per operazione, con IC bootstrap per giorno;
   - drawdown massimo e quota di capitale esposta;
   - operazioni al giorno;
   - costo AI per operazione;
   - opportunità Ghost catturate e mancate, valutate con stop e target reali.
6. **Promozione:** solo su decisione del proprietario, mai automatica.

## Ordine proposto, dopo il collaudo
1. Ricostruzione dell'operazione (comando pronto).
2. Correzioni tecniche: timeout, copertura parziale, E8.
3. Scanner V3 e replay deterministico in laboratorio.
4. Prompt V3 e scala per esposizione, in Shadow.
5. Confronto e decisione del proprietario.
