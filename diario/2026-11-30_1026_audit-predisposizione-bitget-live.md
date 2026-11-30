# 30/11/2026 10:26 Europe/Rome (09:26 UTC) — Audit in sola lettura: predisposizione di Evolution X a Bitget (demo e LIVE)

Autore: Claude Code (responsabile sviluppo). Solo letture di codice e metadati sulla VPS. Nessun ordine, nessuna
chiamata autenticata a Bitget, nessun valore di credenziale letto o mostrato, nessun servizio toccato. Toro e Falco
restano fermi. Il collaudo PAPER non è stato rallentato.

## 1. Le integrazioni Bitget precedenti (Toro = bull, Falco = hawk)
- **Codice maturo, fuori da Evolution X.** Il connettore LIVE del desk ha 831 righe (rami di ottobre, ultimo `a0fa0526`
  del 20/10). Funzioni:
  - margine isolato impostato e riletto, leva riletta, modalità one-way o hedge rispettata;
  - quantità arrotondata a precisione e minimi del contratto;
  - stop loss e take profit nello stesso ordine d'ingresso;
  - aggiunta, riduzione parziale, chiusura reduce-only sulla quantità reale, spostamento di stop/TP;
  - lettura di prezzo, quantità e commissione reali;
  - blocco delle nuove aperture (`interlock`) se l'exchange non coincide col motore;
  - «una lettura fallita non è nessuna posizione»; registro `live_orders.jsonl`; `live_sync.py`.
- **Evolution X contiene solo la versione iniziale (315 righe, 14/10)**, perché la base importata (`6e305ed0`) non
  include quei rami. Quella versione ha difetti seri per un uso reale:
  - la chiusura parziale LIVE non manda nessun ordine a Bitget;
  - la riconciliazione confronta simboli in formati diversi e segnala sempre tutto;
  - una lettura fallita delle posizioni viene trattata come «nessuna posizione»;
  - la quantità è arrotondata a 3 decimali.
  **Non va riusata.**
- **Prova reale già eseguita (metà ottobre 2026), con importo minimo** (margine di circa 3 USD, XRP, leva 5x), su
  entrambi i sub-account. Superati: apertura con SL/TP sull'exchange, margine isolato, spostamento di SL/TP, aggiunta,
  riduzione al 50%, chiusura completa, nessuno stop rimasto, costo di qualche centesimo. Unico KO: MATIC non più
  quotato (oggi POL). I bot non sono mai andati in LIVE.
- **Credenziali** (nessun valore letto):
  - il deploy usava segreti GitHub per sub-account, `BITGET_HAWK_*` e `BITGET_BULL_*` (più una vecchia chiave
    condivisa `BITGET_API_KEY`), passati ai container all'avvio;
  - sulla VPS nessun file leggibile le contiene; i container sono fermi e solo root può ispezionarli;
  - Evolution X non ha **nessuna** credenziale Bitget: nel credstore ci sono solo `EVX_TELEGRAM_*`.

## 2. Evolution X oggi: cosa c'è e cosa manca per eseguire ordini veri
**Pronto e riutilizzabile così com'è:**
- dati di mercato pubblici Bitget;
- calcolo del rischio (`quote_paper_risk`: perdita allo stop, costi, margine, leva, buffer dalla liquidazione);
- Risk Manager, mandato, limite di perdita giornaliera con latch, pausa;
- politica d'uscita (SL, TP, trailing, riduzioni, recupero dopo un'interruzione sulle barre al minuto);
- un'unica autorità delle uscite, con lease e heartbeat;
- journal append-only con catena di hash;
- ponte delle chiusure manuali con chiave.

Il modello dei costi PAPER (6 bp) coincide con la commissione taker reale misurata nella prova (0,06%).

**Manca. Oggi EVX è PAPER per costruzione** (`mode == 'PAPER'` imposto, `execution_authorized` sempre falso, executor
solo PAPER):

| Area | Stato | Lavoro necessario |
|---|---|---|
| Esecutore exchange (apertura, aggiunta, riduzione, chiusura, SL/TP) | assente in EVX | adattare il connettore maturo del desk dietro un'interfaccia unica PAPER/DEMO/LIVE |
| SL/TP sull'exchange | assente (gli stop EVX sono software, su barre pubbliche) | SL/TP «preset» nell'ordine d'ingresso, risincronizzati dopo riduzioni e aggiunte: protezione anche con la VPS spenta |
| Uscite su posizioni reali | il servizio delle uscite scrive solo il journal PAPER | il servizio decide e invia ordini reduce-only; l'esito si registra solo dopo la conferma dell'exchange |
| Riconciliazione e ripresa dopo il riavvio | solo PAPER | l'exchange come verità; differenze → blocco delle aperture, mai «sistemare» da soli |
| Funding, fee e slippage reali | stimati | registrazione dei valori reali per ogni esecuzione |
| Arresto d'emergenza LIVE | esiste solo la pausa (ferma le aperture) | comando unico: blocca le aperture, annulla gli ordini, chiude reduce-only, conferma piatto |

## 3. Bitget Demo Trading
Possibile e raccomandato come passo intermedio. Bitget richiede una **chiave API Demo** dedicata, creata in modalità
Demo, e l'intestazione `paptrading: 1` su ogni richiesta (documentazione ufficiale). La libreria installata (ccxt
4.2.95) ha una modalità «sandbox» che usa i vecchi prodotti simulati (`SUSDT-FUTURES`) e non aggiunge
quell'intestazione: va verificata con una chiave demo, ed eventualmente adeguata. Nessuna chiave demo esiste oggi.

## 4. Separazione PAPER / LIVE
Il journal ammette solo i portafogli `hawk`, `bull` e `brain`, e il run EVX è `evx-brain-paper-p1`. LIVE (e DEMO)
richiede quindi un portafoglio, un run, un database e una contabilità propri. Ogni evento avrà l'origine
dell'esecuzione (`paper`, `demo` o `live`) e niente sarà sommato tra ambienti. La credenziale LIVE sarà solo nel
credstore cifrato del servizio di esecuzione; i modelli AI non vi hanno accesso.

## 5. Raccomandazione per una chiave API dedicata a Evolution X (da creare solo quando lo decide il proprietario)
- Un **sub-account Bitget nuovo e dedicato**, non quelli di Toro e Falco, con solo il capitale che si accetta di
  rischiare.
- Permessi: lettura + trading dei futures. **Mai prelievi, mai trasferimenti.** Accesso limitato all'IP della VPS e
  passphrase propria.
- Vecchie chiavi di Toro e Falco: revocarle su Bitget quando il proprietario conferma che non servono più. Non
  vanno riusate.

## 6. Percorso proposto (nessun passo è autorizzato da questa voce)
1. **L0 (subito, nessun accesso a Bitget):** interfaccia unica di esecuzione in EVX con esecutore PAPER (identico a
   oggi) ed esecutore exchange portato dal connettore maturo. Test con exchange finto e mutazioni, nel laboratorio,
   senza toccare il run PAPER.
2. **L1 Demo:** chiave Demo dedicata, nel credstore cifrato del servizio. Collaudo di apertura, chiusura, chiusure
   parziali, SL/TP, leva, margine, commissioni, riconciliazione, riavvio a metà operazione e arresto d'emergenza.
   Run e journal propri.
3. **L2 LIVE minimo:** solo con autorizzazione scritta del proprietario, sub-account dedicato, limiti LIVE propri
   (capitale, rischio per trade, perdita giornaliera, numero di posizioni) e arresto d'emergenza provato.
4. **L3:** crescita solo su decisione del proprietario, dopo la valutazione fuori campione del PAPER.

Stato EVX invariato: stage 19e4, pausa, PAPER, budget AI zero.
