# 30/11/2026 16:15 Europe/Rome (15:15 UTC) — Audit finale prima del collaudo PAPER di 48 ore: GO condizionato alla verifica delle chiavi

Autore: Claude Code.

**Perimetro dell'audit:**
- Fonti: configurazione e codice dello stage installato `19e4c4470e00b070` (commit `5aba2ed6`), stato dal vivo
  (`superbot-evx-ops stato`, 14:32–15:06 UTC), unità systemd, diario e decisioni approvate.
- Prove leggere sul codice installato con `superbot-lab`.
- Nessuna modifica operativa: EVX resta in pausa, PAPER, budget AI zero, 0 posizioni.

**Legenda delle evidenze:** **VIVO** = osservato oggi sulla VPS; **LAB** = provato in laboratorio; **48H** = da dimostrare
durante il collaudo.

## A. Strategia e portafoglio: configurazione installata contro decisioni approvate

La configurazione installata è `runner_config_brain_unico_2000_paper.json`:
- sha256 `91dadf12…`, uguale al `CONFIG_SHA` fissato nel codice;
- il runner la riverifica a ogni avvio;
- versione di strategia attiva `base` = **V2**.

Le decisioni approvate di riferimento sono quelle della V2, installata il 25/11 e documentata in tutti i checkpoint dal
25/11. Il profilo B del 21/11 è superato.

| Parametro | Installato | Approvato (V2) | Esito |
|---|---|---|---|
| Capitale | 2.000 USDT | 2.000 | OK |
| Postazioni | 10 (`max_positions`) | 10 | OK |
| Strumenti | 27: BTC ETH XRP BNB SOL DOGE TRX ADA HYPE LINK SUI AVAX XLM BCH HBAR LTC SHIB DOT UNI AAVE NEAR PEPE APT ICP ETC + **XAU, XAG** | 25 cripto + oro e argento | OK |
| Rischio per operazione | 4,3 % (86 USDT allo stop, costi inclusi) | 4,3 % | OK |
| Rischio aperto totale | 12 % (240 USDT) | 12 % | OK |
| Rischio sullo stesso lato (proxy di correlazione) | 10 % | — | OK, nessun modello di correlazione (P3) |
| Margine per posizione | min 5, max 400 USDT (e ≤ 20 % equity); dinamico = rischio / (stop + costi) / leva | max 400 | OK. Il «350–400 indicativo» dei checkpoint esterni non è un vincolo del codice (P2, solo documentale) |
| Margine totale | 55 % (1.100 USDT) | 55 % | OK |
| Leva | 15–50×, scelta dal codice (`fit`); la leva proposta dall'AI è ignorata | 15–50× | OK. I checkpoint esterni del 28–29/11 scrivono «20–50×» (P2, solo documentale) |
| Pavimento equity | 1.400 USDT | — | OK |
| Perdita giornaliera | avviso 15 % (300), stop delle aperture 25 % (500), latch persistente | 25 % | OK |
| Drawdown (Guardian) | rischio dimezzato al 15 %, blocco al 30 %; perdita di sessione 20 % | — | OK |
| Frequenza | ingressi ogni 30 min; radar e forecast ogni 15 min; uscite continue | 30 min | OK |
| Cooldown | consulto Claude: 120 min per chiave, max 4 per giro. Anti-reingresso in sola osservazione, cooldown dopo perdita spento | — | P2 (vedi C) |
| Apertura LONG | trend favorevole su 1h e 4h, confidenza ≥ 0,56, costi ≤ 30 % di 1R | come V2 | OK |
| Apertura SHORT | confidenza ≥ 0,56, costi ≤ 30 % di 1R (nessun filtro di trend, come approvato) | come V2 | OK |
| Secondo ingresso | `scale_in`: prima entrata al 65 % del rischio, seconda a prezzo migliore (≥ 0,25R), stop mai allargato, **solo con DeepSeek e Claude d'accordo** | ingresso unico + secondo facoltativo | OK |
| Stop / Take Profit | stop dell'AI con guardie (ATR 1h, zona dei costi); TP 3,5R | 3,5R | OK |
| Parziale | 35 % a 2R | 35 % a 2R | OK |
| Break-even, trailing | BE a 2R; trailing da 2,5R a distanza 1R | come V2 | OK |
| Timeout | **nessuno** (`max_hold_hours` nullo) | come V2 | P2: `COLLAUDO-48H.md` cita «timeout», va corretto |
| Protezione profitti | SELETTIVO da +300 (rischio 0,6R, confidenza 0,65), PROTEZIONE da +400 (0,35R, 0,8) | come V2 | OK |
| Salvadanaio | a mezzanotte (Europe/Rome) accantona i profitti sopra 2.000; escluso dal capitale usato, quindi niente reinvestimento automatico | come V2 | OK |

**Compatibilità matematica** (costi andata e ritorno 16 bp = 2 × 6 bp di commissioni + 2 × 2 bp di slittamento,
coerenti con il taker Bitget misurato):
- **Stop minimo effettivo ≈ 53 bp**, imposto dal filtro costi ≤ 30 % di 1R. La guida di DeepSeek suggerisce stop da 20 a
  60 bp: quelli sotto 53 bp vengono rifiutati (`cost_too_high_for_stop`). Incoerenza P2, che costa analisi; non va
  corretta durante il collaudo.
- **Esempio con stop di 60 bp:**
  - nozionale ≈ 86 / 0,76 % ≈ 11.300 USDT;
  - margine a 50× ≈ 226 USDT;
  - perdita / margine ≈ 0,38, sotto il limite di 0,6;
  - stop di 60 bp entro il limite di 80 bp imposto dalla distanza di liquidazione a 50×: OK.
- **Concorrenza reale:** il rischio aperto del 12 % ammette **2 posizioni a pieno rischio più una ridotta**. Il margine del
  55 % ammette circa 4 posizioni da circa 250 USDT. Le altre postazioni si liberano solo quando lo stop va a break-even.
  - I 10 slot quindi **non si riempiono a pieno rischio**. È coerente con «non obbligato a riempire gli slot» e «più
    selettivo con più esposizione».
  - Non è un difetto, ma va saputo leggendo i risultati (P2).
- La liquidazione resta sempre oltre lo stop: rifiuto `stop_near_liquidation` con margine del 40 %.

## B. Intelligenza operativa (componente per componente)

| Componente | Codice / VPS / attivo | Modo | Ingressi → uscite | Influenza sulle decisioni | Prove e limiti |
|---|---|---|---|---|---|
| DeepSeek trader | sì / sì / fermo (budget 0) | **operativo dal collaudo** | mercato 15m–4h, portafoglio, contesto Fusion → OPEN/NO_TRADE con stop, confidenza e motivi | decide le aperture e la revisione delle posizioni | LAB; sullo stesso motore V2 il 26/11 ha prodotto 146 analisi reali. 48H: costo per analisi |
| Claude consulente | sì / sì / fermo | **operativo dal collaudo** | stessi dati → CONFIRM / CONTEST / ALTERNATIVE | **veto** sulle aperture che lo richiedono (confidenza < 0,65, rischio dopo l'ingresso > 8 %, conflitti, Guardian); obbligatorio per il secondo ingresso | VIVO il 26/11: 3 `claude_contested`. Richiesta valida per Opus 5.5 (thinking adattivo, effort, `fallbacks`). Limite: 0,50 USD/giorno, circa 0,2 prenotati per chiamata |
| Signal Lab / radar | sì / sì / **attivo** | operativo (consultivo) | candele chiuse 15m Bitget → punteggi LONG/SHORT, stato, anomalie | punteggi nel prompt e **ordine** di analisi (con il pacing decide quali mercati vedono l'AI) | VIVO: 26–27/27 simboli |
| Forecast Lab | sì / sì / **attivo** | **ricerca** | stessa finestra → bande q10/q50/q90 a 15/30/60 min | **nessuna sui numeri**: all'AI arriva solo lo storico di qualità; i numeri passano solo da «validated» con autorizzazione | VIVO: 4.515 previsioni maturate |
| Chronos (3 modelli) | come sopra | ricerca | | nessuna | VIVO: MAE 23,5–24,3 bp contro 22,2 del naive; direzione 48–49 %: **nessun vantaggio** |
| Kronos-mini | come sopra | ricerca | | nessuna | VIVO: MAE 67,8 contro 22,0 (3× peggio), 26/27 simboli: **inaffidabile** (P3) |
| LightGBM quantile | come sopra | ricerca | | nessuna | VIVO: banda leggermente migliore del riferimento (0,949), direzione 48 % |
| Fusion Intelligence | sì / sì / **attivo** | operativo (consultivo) | radar, banda empirica, memoria, Ghost → contesto ≤ 3,5 KB per simbolo | entra nel prompt di DeepSeek e di Claude | VIVO: integrità OK. Le previsioni risultano «stale» (forecast di 168 s): irrilevante finché sono in ricerca |
| Market Event Memory | sì / sì / **attivo** | operativo (contesto) | eventi di mercato, decisioni ed esiti | nel contesto | VIVO: 827 eventi, 0 decisioni e 0 trade (nascono nel collaudo) |
| Ghost Trading | sì / sì / pronto | ombra, contabilità separata | proposte grezze di DeepSeek, NO_TRADE, rifiuti → esito ipotetico | nessuna diretta; misura le opportunità mancate | LAB. 48H: primi dati. Semplificazione: stop / target / 24 h, senza trailing |
| Smart AI Router | sì / sì / **Shadow** | ombra | storico → selezione dei simboli | nessuna (senza autorizzazione analizza tutti) | VIVO: 86 giri registrati, 0 etichette valide |
| Opportunity Discovery | sì / sì / Shadow | ombra | — | nessuna | VIVO: ferma perché in pausa |
| Adaptive Selectivity | sì / sì / Shadow | ombra | — | nessuna | LAB |
| Risk Manager | sì / sì / collegato | **operativo, deterministico** | proposta + stato → quantità, margine, leva o rifiuto | ultima parola sulle aperture | LAB (test del profilo V2 superati oggi) |
| Profit Guardian | sì / sì / nessuno stato | operativo | P&L di sessione e drawdown → NORMAL / SELECTIVE / PROTECTED / LOCKED | limita rischio e confidenza minima | LAB; 48H |
| Salvadanaio | sì / sì / OK, riserva 0 | operativo | chiusure → accantonamento a mezzanotte | riduce il capitale usato | LAB; 48H solo con profitti |
| AI Credit Guardian | sì / sì / **attivo**, spesa 0 | operativo | prenotazione del caso peggiore → consenso o rifiuto | ferma le chiamate al tetto | LAB oggi: 282/283 (vedi D) |
| Budget Pacing | sì / sì / inattivo a budget 0 | operativo dal collaudo | tetto, spesa e costo appreso → quota del giro | **riduce** le analisi; le revisioni delle posizioni hanno la precedenza | LAB oggi: test superati |
| Live Evolution | sì / sì / versione `base` = V2 | operativo | richiesta del proprietario → nuova versione senza reset | nessun cambio automatico | VIVO: 0 eventi |

**I segnali quantitativi arrivano davvero al cervello?**
- **Sì, per radar, banda empirica, memoria e Ghost.** Vanno nel contesto Fusion del prompt di DeepSeek e Claude
  (`intel_reader.context_of`, `fusion_context.build`), e il radar decide l'ordine di analisi.
- **No, per i valori di Kronos, Chronos e LightGBM.** È voluto: restano in ricerca finché non battono il riferimento e il
  proprietario non li valida. Le misure di oggi confermano che non lo battono.

## C. Filosofia strategica

| Requisito | Esito |
|---|---|
| Più opportunità a portafoglio vuoto, più selettivo con l'esposizione | **Sì.** Rischio residuo che si riduce, consulto obbligatorio oltre l'8 % di rischio aperto, modi del Guardian, slot liberi nel prompt |
| Non obbligato a riempire gli slot; NO_TRADE valido | **Sì**, nella guida e nel codice (26/11: 146 NO_TRADE su 162) |
| Non aprire per recuperare perdite | **In parte.** Ci sono gli stop di perdita giornaliera, di sessione e di drawdown, e l'AI non riceve un obiettivo di recupero. Mancano un cooldown dopo una perdita e un blocco dei reingressi: la regola esiste ma è in sola osservazione (`ReentryPolicy(mode="observe")`). **P2**, misurabile nel collaudo |
| Commissioni, spread, slittamento | **Sì:** 16 bp in sizing, filtro costi e guida |
| Protezione progressiva dei profitti | **Sì:** parziale a 2R, BE 2R, trailing 2,5R, livelli +300/+400, salvadanaio |
| Memoria di operazioni e opportunità mancate | **Sì:** journal, Market Event Memory, Ghost |
| Niente analisi AI inutili | **Sì:** pacing, cooldown e limite per giro del consulto. Il Router che taglierebbe le analisi resta in Shadow |
| Nessuna modifica autonoma dei limiti | **Sì:** configurazione fissata con sha, Live Evolution solo con richiesta del proprietario |
| Capitale, journal e storico conservati negli aggiornamenti | **Sì:** strategie versionate sopra la base, journal solo in aggiunta con catena di hash |

## D. Sicurezza e continuità

| Requisito | Evidenza | Esito |
|---|---|---|
| Isolamento PAPER, nessun ordine reale | VIVO: `mode PAPER`, `execution_authorized false`. Nel percorso EVX (`evolution-x`, `runner`, `brain_f3`, `brain_market`) nessuna funzione d'ordine (`create_order`, endpoint privati, ccxt). Feed Bitget solo GET pubblico. Elenco delle credenziali ammesse: solo DeepSeek, Anthropic e Telegram | OK |
| Vecchi motori | VIVO: nessun runner vecchio caricato; 3 unità d'uscita vecchie `failed` e disabilitate | OK |
| Uscite indipendenti dalle AI, anche a budget esaurito | VIVO: servizio separato, nessuna credenziale AI, heartbeat 3 s, watchdog 1 min. LAB oggi: `test_exit_ai_independence`, `test_zero_budget_runner`, `test_exit_priority` superati | OK |
| API giù, dati vecchi, timeout | LAB: lettura fallita = nessuna apertura; contesto vecchio dichiarato «stale» e ignorato; consulto mancante = NO_TRADE; timeout DeepSeek 30 s, Claude 90 s | OK; 48H |
| Aperture duplicate, recupero dopo riavvio | LAB (suite EVX 583/583 del 29/11): commit seriale delle aperture, uscite prima del runner al riavvio | OK; 48H |
| RAM, CPU, disco | VIVO: 1.904 MiB disponibili, laboratorio a 1 GiB, guardia attiva, MemoryMin per EVX, 6,6 GB liberi | OK |
| Watchdog, dead-man | VIVO: watchdog su tutte le unità, dead-man ogni 2 min con esito `success` | OK |
| Contabilità, journal | VIVO: `verified_internal_chain`, equity 2.000 | OK |
| Backup | VIVO: 7 backup EVX verificati, ultimo notturno OK, copia esterna sul telefono con sha identica | OK |
| Credenziali | VIVO: le AI non vedono le chiavi (systemd-creds solo nel runner); il collector non le legge | OK |
| Dashboard, Telegram, chiusure manuali | VIVO: HTTP 200, chiave del connettore installata, allarmi consegnati. 48H: chiusura manuale con chiave su una posizione reale PAPER | OK |
| Arresto d'emergenza, nessuna chiusura forzata a fine collaudo | codice `termina_collaudo` (pausa e autorizzazione ritirata, nessuna chiusura); LAB `test_transizione` | OK |
| Fallimenti delle suite storiche | 23 d'ambiente (installer, RAM del preflight, umask, modulo `desk`), nessuno nel percorso di esecuzione. Oggi 1 fallimento intermittente in `test_atomic_concurrent_reservation` (corsa sul file `-journal` di SQLite con 8 thread), superato in 5 ripetizioni su 5. In esercizio il guard è di un solo processo, e l'errore porta comunque al **rifiuto** della chiamata | P3 |

## E. Budget AI

**Crediti dichiarati:** DeepSeek 18 USD, Anthropic 16 USD. **Autorizzati:** 1,00 + 0,50 USD al giorno UTC, per 2 giorni
UTC esatti.

**Contabilizzazione** (codice installato: `metering.py`, `evx_spend.py`, `ai_credit_guard.py`):
- **Ingresso.** Prenotato a caratteri/2 token, prudente; dopo la risposta si addebita l'`usage` reale.
- **Token di ragionamento.**
  - DeepSeek: si addebita `completion_tokens`. La documentazione elenca `reasoning_tokens` come dettaglio di
    `completion_tokens`, ma non dice esplicitamente che vi siano compresi.
  - Claude: `output_tokens` comprende il ragionamento ed è limitato da `max_tokens`.
- **Cache Anthropic** contata a prezzo pieno.
- **Retry:** nessun retry automatico; ogni tentativo passa dalla prenotazione.
- **Esiti incerti o falliti** (errore, timeout, 401/402): addebitati per l'intera prenotazione. Una chiave non valida
  consuma quindi budget senza decisioni, da cui la verifica preventiva delle chiavi.
- **Mezzanotte UTC:** una chiamata a cavallo conta su entrambi i giorni.
- **Scadenza:** esatta a `D+2 00:00 UTC`, riletta prima di ogni chiamata.
- **Prezzi** verificati oggi sui listini:
  - DeepSeek: configurato a 0,30 / 1,20, la tariffa di picco; il fuori picco costa la metà.
  - Claude Opus 5.5: 4 / 20, uguale al listino.

**Tetto: non assoluto.** Il tetto vale sul registro interno (prenotazione del caso peggiore). Il costo reale può superarlo
solo in tre casi:
1. un fornitore fattura più token di uscita di `max_tokens` (per DeepSeek non documentato). Il Guardian registra
   l'eccedenza e **blocca quel fornitore fino alla fine** (nessuno sblocco automatico), quindi al massimo una chiamata
   oltre;
2. Claude risponde tramite il modello di riserva `fallbacks` (solo su un rifiuto di sicurezza), che può costare più dei
   4 / 20 configurati. Raro nell'analisi di mercato;
3. le stesse chiavi vengono usate fuori dalla VPS: fuori dal controllo di EVX.

Quindi: **3,00 USD sul registro, costo reale atteso inferiore** (fuori picco a metà prezzo, ingresso sovrastimato). È
possibile un piccolo sforamento solo nei casi 1 e 2, limitato a una chiamata per fornitore.

**Validità delle chiavi** a costo zero: `verifica-chiavi-ai.py` (sha256 `c406b5bb…`):
- DeepSeek `GET /user/balance` (saldo e disponibilità);
- Anthropic `GET /v1/models/claude-opus-5-5`;
- nessun token generato, quindi nulla da contabilizzare;
- le chiavi non vengono mai stampate.

Provato con chiavi finte (401 su entrambi, nessuna chiave nell'output) e con il file mancante. Claude Code non può
eseguirlo: il file è solo di root. Va lanciato **prima** della procedura B, nello stesso comando.

**Copertura attesa.** Il costo di un'analisi DeepSeek è tra 0,002 (ottobre, prompt più corto) e 0,03 USD (stima prudente).
Con 1 USD al giorno il pacing concede quindi circa 35–500 analisi al giorno su 1.296 mercato-giro. Poche aperture attese:
il collaudo è **funzionale**, non statisticamente valido per la redditività (P2, atteso).

## F. Collaudo operativo

**Dopo l'avvio:**
- dati reali Bitget (GET pubblico);
- decisioni effettive di DeepSeek e Claude;
- aperture, revisioni e chiusure **PAPER** con il motore V2.

**Evidenze raccolte (tutte già prodotte dal codice):**

| Evidenza | Fonte |
|---|---|
| Profitto netto, win rate, profit factor, drawdown | journal con catena di hash, contabilità `verified_internal_chain`, dashboard |
| Qualità delle decisioni | decisioni e NO_TRADE con motivi a elenco chiuso; filtri d'ingresso |
| Contributo dei modelli | consulti di Claude con fonte e codice dell'arbitro; radar e Fusion nel contesto; forecast solo come metrica di ricerca |
| Opportunità mancate | Ghost |
| Consumo AI | ledger + Credit Guardian + storico del pacing |
| Protezioni | eventi del Guardian, latch di perdita, uscite (BE, trailing, parziali) |
| Apprendimento | Market Event Memory |

Claude Code legge lo stato ogni ora e scrive il resoconto.

## G. Problemi classificati
- **P0:** nessuno.
- **P1:**
  1. Validità e credito delle chiavi AI non verificati. Mitigazione: `verifica-chiavi-ai.py` nello stesso comando di
     avvio, che si ferma se non è OK.
- **P2:**
  1. Guida DeepSeek con stop da 20 a 60 bp contro un filtro costi che impone circa 53 bp.
  2. Anti-reingresso e cooldown dopo una perdita solo in osservazione.
  3. Con il 12 % di rischio aperto si hanno 2–3 posizioni piene, non 10.
  4. Valori «20–50× / 350–400» nei checkpoint esterni diversi dalla V2.
  5. «Timeout» citato in `COLLAUDO-48H.md` ma assente dalla V2.
  6. Copertura delle analisi limitata dal budget.
  7. Blocco permanente del fornitore dopo un'eccedenza o un'interruzione a metà chiamata: si vede nello stato orario e si
     sblocca solo con un recupero approvato.
- **P3:**
  1. Kronos-mini inaffidabile.
  2. Nessun modello di correlazione oltre il limite per lato.
  3. Test di concorrenza del Credit Guardian intermittente.
  4. Accesso SSH con password per gli utenti non root.

## Verdetto
**GO condizionato:** pronto al collaudo PAPER, a condizione che la verifica delle chiavi risulti OK. Il comando di avvio
la esegue per prima e non procede se fallisce.

Nessuna modifica alla configurazione operativa, nessun LIVE, nessun reset, merge o deploy.

## H. Live Evolution ed espandibilità (aggiunta delle 16:45, su richiesta del proprietario)
Verifica sul codice installato e prove leggere con `superbot-lab`:
- `test_v3_live_evolution.py` 17/17;
- `test_live_evolution_new_version_keeps_open_positions_rules_without_reset` di EVX: superato. Un cambio di versione su
  una run con una posizione aperta avviene senza reset: la posizione conserva le sue regole, journal e capitale
  continuano.

| Capacità | Già disponibile | Manca |
|---|---|---|
| Modificare strategie e parametri autorizzati | **Sì**, Live Evolution (`strategy_versions.py`). Parametri ammessi: frequenza dei giri, TP, BE, trailing, protezione, parziale, consulti di Claude, revisione delle posizioni, filtri d'ingresso (trend, costi, confidenza, guardie sullo stop, secondo ingresso), note per DeepSeek. Rischio, leva, margini, capitale, perdite, Guardian, salvadanaio, budget, mercati e modello sono esclusi di proposito | **Comando operatore per EVX.** `strategia.py` è bloccato in EVX (`EVX_RUNTIME_LOCKED`) e `superbot-strategia` punta ancora alla run del vecchio Brain dismesso. Il runner EVX legge già le richieste: manca solo il comando root che le crea (rilascio piccolo) |
| Richieste in linguaggio naturale | **Sì, per i parametri ammessi.** `proponi "…"` interpreta l'italiano in modo deterministico, senza AI; `approva` consegna. Le richieste fuori elenco vengono rifiutate | Lo stesso comando EVX. Per tutto il resto: richiesta → ramo → test in laboratorio → pacchetto con impronte → comando root del proprietario, la pratica attuale |
| Versionare e tornare indietro | **Sì:** versioni cumulative V2, V3, … nel journal; «torna a Vn» o «rollback» | — |
| Nuove strategie solo per le nuove aperture | **Sì:** ogni apertura registra versione e regole d'uscita; le uscite usano quelle della posizione (`monitor.py`, `exit_snapshot`) | — |
| Capitale, contabilità, memoria, journal, salvadanaio | **Sì:** nessun reset nei cambi di versione; journal solo in aggiunta | — |
| Senza riavvii | **Sì per Live Evolution:** applicata fra un giro e l'altro, il runner si ricostruisce nel processo e le uscite non si fermano. **Sì per gli interruttori ad autorizzazione**, riletti a ogni giro o chiamata: budget AI (`ai-budget.json`), Router operativo (`router-operational.json`), promozione di un modello di previsione da ricerca a validato (autorizzazione del Forecast Lab), pausa | — |
| Nuovi strumenti | **No** senza rilascio. La lista è nella configurazione fissata con sha (`CONFIG_SHA` nel codice) e la run verifica la propria configurazione | Procedura EVX di **emendamento della configurazione senza reset** (esisteva per le vecchie run: marcatore con impronta). Serve anche per rischio, leva e budget massimo |
| Nuovi indicatori, modelli AI, moduli quantitativi | **Sì, con un rilascio.** Struttura modulare: radar (Signal Lab), Forecast Lab con stato ricerca/validato per modello, contesto Fusion di dimensione limitata, Ghost, Shadow. Il rilascio passa dall'installer (stage nuovo, uscite riavviate per prime, rollback allo stage precedente) | Riavvio dei soli servizi toccati, oggi tutti in blocco. Un nuovo modello AI come trader o consulente richiede codice (trasporto, prezzi, Credit Guardian) |
| Attivare o disattivare componenti singolarmente | **In parte.** Router, forecast validati, budget e pausa per autorizzazione; Claude (consulti per giro 0–8) e revisione delle posizioni con Live Evolution | Un interruttore operativo per Opportunity Discovery e Adaptive Selectivity: oggi esistono solo in Shadow |
| Sperimentare in Shadow | **Sì:** Router, Discovery, Selectivity, Ghost, forecast in ricerca, replay del Router, con misure separate dal capitale | Nuovi esperimenti richiedono un rilascio, ma solo dei servizi intel e forecast |
| Evitare reinstallazioni complete | **In parte.** L'installer copia sempre uno stage completo (circa 1.255 file). I dati non si toccano e il rollback è immediato | Rilascio differenziale: miglioramento, non necessario |

**Conclusione:** l'architettura è già pensata per evolvere senza riprogettazione:
- versioni senza reset;
- interruttori ad autorizzazione;
- Shadow prima dell'operatività;
- rilasci con rollback.

**Non blocca il collaudo:** durante le 48 ore la strategia resta V2.

**Mancano tre pezzi, registrati in roadmap (Fase 5):**
1. il comando operatore Live Evolution per EVX;
2. la procedura di emendamento della configurazione senza reset (strumenti, rischio, leva);
3. gli interruttori operativi di Discovery e Selectivity.
