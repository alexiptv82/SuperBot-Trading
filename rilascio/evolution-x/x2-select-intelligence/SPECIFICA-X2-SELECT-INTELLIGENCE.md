# SUPERBOT EVOLUTION X 2.0 — SELECT INTELLIGENCE

Specifica tecnica e piano di realizzazione — 02/12/2026 — **PROPOSTA, nulla modificato su repository operativi o VPS.**
Solo PAPER. Ogni numero qui sotto è misurato oggi (fonte indicata) oppure dichiarato come stima.

---

## 0. Verdetto in dieci righe

1. Il limite di Evolution X non è l'intelligenza del modello: è che **nessun componente ha ancora un vantaggio statistico misurato** e che i costi di transazione mangiano il lordo (67 % nello storico Falco/Toro).
2. Un LLM che decide ogni operazione su ogni mercato è lento (fino a 90 s), costoso e, sui dati, non migliore del caso. Lo tolgo dal percorso operativo.
3. Il motore 2.0 è un **nucleo quantitativo deterministico** (stesso codice in backtest, Ghost e PAPER) che apre solo quando il valore atteso netto è positivo; l'AI lavora dove rende: strategia di portafoglio a bassa frequenza e, soprattutto, ricerca e miglioramento.
4. Kronos e Chronos vanno spenti: su ~9.700 previsioni maturate fanno peggio della previsione ingenua.
5. 200–300 USDT/giorno su 2.000 USDT (10–15 % al giorno) **non è un obiettivo raggiungibile senza rischio di rovina**; lo dico ora per non costruire il sistema attorno a un numero che lo spingerebbe a rischiare troppo. L'obiettivo misurabile è dimostrare un valore atteso netto positivo e poi scalare.
6. Posso realizzarlo io in questa sessione di Claude Code (analisi, codice, test, rilascio); non posso installare come root né eseguire backtest pesanti su questa VPS mentre il collaudo gira.

---

## 1. Cosa è realmente operativo oggi (verificato)

Fonte: `superbot-evx-ops stato` delle 16:44 UTC, journal, codice installato (stage `529095dce691e191`).

| Componente | Stato reale | Evidenza |
|---|---|---|
| DeepSeek trader | **Operativo** | 336 decisioni in 24 h: 321 NO_TRADE, 11 respinte, 4 aperture; 0,65 USD oggi |
| Claude consulente | **Configurato ma di fatto assente** | le 3 aperture V3 di oggi hanno codice `claude_missing_v3_half_risk`; tetto autorizzato residuo 0,225 USD contro 0,589 spesi (causa probabile, da confermare) |
| Signal Lab / radar | Operativo | 27/27 mercati per giro |
| Fusion Intelligence | Operativo, **solo consultivo** | `advisory_only_no_execution`, modelli validati: nessuno |
| Kronos, Chronos 2, Chronos Bolt | In esecuzione, **senza abilità** | tabella sotto; 187 s di calcolo per giro su 2 vCPU |
| LightGBM (quantili) | In esecuzione, marginale | punteggio d'intervallo 3 % meglio della base, direzione 49,6 % |
| Market Event Memory | **Archivio, non apprendimento** | 1.729 eventi, 366 decisioni, 2 operazioni; nessun effetto misurato sulle decisioni |
| Ghost Trading | Operativo, semplificato | solo stop/target/24 h, senza trailing; rifiuti: 21 chiusi, 7 vincenti, media −3,4 bp |
| Smart AI Router | **Ombra** (misura, non decide) | 0 giri completi su 185, 33 errori |
| Opportunity Discovery, Adaptive Selectivity | **Ombra** | nessuna proposta; `adaptation: shadow` |
| Risk Manager, Profit Guardian | Operativi | Guardian NORMAL, rischio aperto 83 USDT |
| AI Credit Guardian, Budget Pacing | Operativi | registro di spesa, tetti per fornitore |
| Live Evolution | Operativo | passaggio V2→V3 registrato nel journal |
| Servizio uscite | Operativo e indipendente | un degrado reale di ~2 min oggi, causa non registrata nei log |
| Dashboard, Telegram, journal, contabilità | Operativi | Telegram mostra il TP sbagliato (difetto noto) |
| Remote Ops | Solo `stato` | estensione proposta oggi, in attesa |

**Previsori (orizzonte 15 min, ~9.700 previsioni maturate ciascuno):**

| Modello | Direzione corretta | Errore medio (bp) | Ingenuo (bp) | Punteggio d'intervallo vs base |
|---|---:|---:|---:|---:|
| chronos-2-small | 48,2 % | 25,3 | 23,6 | 1,04 (peggio) |
| chronos-bolt-mini | 47,5 % | 25,8 | 23,6 | 1,06 (peggio) |
| chronos-bolt-tiny | 48,4 % | 25,2 | 23,6 | 1,06 (peggio) |
| kronos-mini | 48,8 % | 62,0 | 23,4 | 2,99 (molto peggio), 6,3 s per mercato |
| lightgbm-quantile | 49,6 % | 23,8 | 23,6 | 0,97 |
| EWMA (base banale) | — | 23,6 | 23,6 | 0,98 |

Una media mobile esponenziale batte tutti i modelli «foundation». Non è un problema di maturazione: il campione c'è.

**Ghost, opportunità «mancate» a 30 min:** 120 long, 122 short, 78 astensioni corrette. La simmetria dice che oggi il Ghost misura rumore: non distingue un'occasione persa da un movimento casuale.

**V3 in collaudo:** equity realizzata 1.894,21 USDT, 4 aperture, 2 chiuse entrambe in perdita. Quattro operazioni non permettono alcun giudizio sulla V3.

**Infrastruttura:** 2 vCPU, 3,8 GB di RAM (1,7 liberi), nessuno swap, **disco all'88 % (4,7 GB liberi)**.

## 2. Cosa dicono i dati storici

Dataset verificato: `positions.csv` al commit `bd3daf1e`, 357 operazioni, 12–26/10/2026 (14 giorni).

| Misura | Valore |
|---|---:|
| Lordo / commissioni / netto | 1.676,80 / 1.123,91 / **518,97 USDT** (confermati) |
| Netto al giorno (due bot) | 37 USDT |
| Profit factor | **1,08** |
| Vincenti | 40,6 % (media +47,15 contro −29,80) |
| Le 5 operazioni migliori | +784,8 USDT: **più dell'intero netto** |
| Giorni con chiusure | 15: mediana **−39 USDT**, 8 negativi, 5 sopra +200 |
| Durata < 4 h | 184 operazioni, **−2.014 USDT** |
| Durata ≥ 4 h | 173 operazioni, **+2.533 USDT** |
| Lato | 342 short, 15 long (i long: −514 USDT) |

Letture oneste:

- **Profit factor 1,08 con il risultato concentrato in 5 operazioni non dimostra un vantaggio.** È compatibile con il caso più un mercato in discesa cavalcato quasi solo in short.
- **Il filtro Select (+1.583 USDT su 163 operazioni) è una selezione a posteriori.** UNI e FIL da sole valgono 825 USDT su 21 operazioni; BTC (+34 su 35), SOL (+34 su 23), XRP (−51 su 18) e DOT (+32 su 17) sono vicini a zero. Scegliere i mercati vincenti dopo averli visti vincere non è una strategia.
- **L'esclusione di ETH poggia su 44 + 5 operazioni**, mentre ETH è il secondo contratto più liquido e più economico di Bitget.
- Le due lezioni solide sono strutturali: **le commissioni decidono** (67 % del lordo) e **le operazioni che rendono durano ore**, non minuti.

## 3. Mercati Select: verifica Bitget (istantanea pubblica delle 16:44 UTC circa)

| Mercato | Spread (bp) | Volume 24 h (M USDT) | Giudizio |
|---|---:|---:|---|
| BTC | 0,02 | 2.416 | principale |
| ETH | 0,06 | 1.024 | escluso dalla proposta, ma è il secondo per qualità |
| SOL | 0,14 | 94 | principale |
| XRP | 1,07 | 63 | principale |
| SUI | 1,49 | 13 | accettabile |
| LINK | 1,12 | 6 | sottile |
| UNI | 2,07 | 5 | sottile |
| LTC | 2,36 | 4 | sottile |
| FIL | 1,89 | 4 | sottile |
| AVAX | 1,54 | 3 | sottile |
| DOT | **15,05** | 1 | **non idoneo ora**: lo spread da solo vale quanto tutte le commissioni |

Commissioni del contratto: maker 0,02 %, taker 0,06 %, funding ogni 8 h. Tutti e undici i contratti esistono e sono attivi.
È una sola istantanea: prima di fissare l'elenco servono 7 giorni di misura di spread e volume.

**Proposta:** l'universo non è un elenco fisso ma una **regola configurabile e reversibile** (spread mediano ≤ 3 bp, volume ≥ soglia, storico completo), ricalcolata ogni settimana e registrata nel journal. Partenza: BTC, SOL, XRP, SUI, LINK, UNI, AVAX, LTC, FIL; DOT fuori finché lo spread non rientra; **ETH in Ghost** e promosso solo dai risultati. Nessuna meme coin. Il radar resta su tutti i 27 mercati come contesto gratuito (ampiezza del mercato, forza relativa, stato di BTC).

## 4. L'obiettivo economico, in numeri

- 200–300 USDT/giorno su 2.000 USDT = 10–15 % al giorno.
- Con l'unità di rischio piena attuale (80 USDT, circa il 4 % del capitale) servono **+2,5–3,7 R netti ogni giorno**. Una strategia sistematica eccellente rende +0,1–0,3 R per operazione: servirebbero 12–30 operazioni al giorno tutte con vantaggio, con un tetto di rischio aperto che ne consente 3 insieme.
- A quel rischio per operazione, una serie di 8 perdite consecutive (normale su centinaia di operazioni con il 40 % di vincenti) costa circa il 30 % del capitale.

Quindi: **non progetto il motore per quel numero**. Traguardi misurabili, in ordine:

| Traguardo | Criterio |
|---|---|
| T1 — vantaggio dimostrato | ≥ +0,10 R netti per operazione su ≥ 150 operazioni PAPER, profit factor ≥ 1,25, perdita massima ≤ 15 % |
| T2 — stabilità | T1 confermato su un secondo periodo e in almeno due regimi di mercato |
| T3 — scala | solo dopo T2 si discute di capitale e rischio; i 200–300 USDT/giorno sono una questione di capitale, non di leva |

Un T1 pieno vale indicativamente 15–60 USDT al giorno su 2.000 USDT (stima, non promessa).

## 5. Architettura: cinque componenti, non quattordici servizi

```
            ┌──────────────────────────── A. DATI E CARATTERISTICHE ───────────────────────────┐
 Bitget     │ candele 1m/15m/1h/4h · funding · open interest · spread/profondità · radar a 27    │
 pubblico ─►│ archivio «punto nel tempo» (mai dati futuri)                                       │
            └───────────────────────────────────────┬──────────────────────────────────────────┘
                                                    ▼
            ┌──────────────────────────── B. NUCLEO ALPHA (deterministico) ─────────────────────┐
            │ regime → strategie (sleeve) → candidati → modello di filtro → valore atteso netto  │
            │ apre solo se VA netto ≥ soglia; ingresso maker-first                               │
            └───────────────────────────────────────┬──────────────────────────────────────────┘
                                                    ▼
            ┌──────────── C. PORTAFOGLIO E RISCHIO ────────────┐      ┌──── E. STRATO AI ─────────┐
            │ Risk Manager · Guardian · blocco profitto         │◄─────│ stratega di portafoglio   │
            │ giornaliero · bilancio di rischio fra strategie   │ solo │ (ogni 4 h + eventi):      │
            └──────────────────────┬───────────────────────────┘ riduce│ può ridurre, mai aumentare│
                                   ▼                                    └───────────┬──────────────┘
     journal · contabilità · servizio uscite · Telegram · dashboard  (ESISTENTI, invariati)        │
                                   │                                                               │
                                   ▼                                                               ▼
            ┌──────────────────────────── D. CICLO DI APPRENDIMENTO ────────────────────────────┐
            │ esiti etichettati → registro esperimenti → backtest → Ghost sfidanti → scheda di   │
            │ promozione → AUTORIZZAZIONE → Live Evolution                                       │
            └────────────────────────────────────────────────────────────────────────────────────┘
```

Corrispondenza con le funzioni richieste: Market + Order Flow Intelligence = A; Regime, Quantitative, Predictive, Entry, Adaptive Strategy = B; Portfolio + Profit Intelligence = C; Trading Memory, Self-Improving, AI Research Lab, Ghost, Live Evolution = D; Smart AI Router = E.

### A. Dati e caratteristiche
- Fonti pubbliche Bitget già usate (candele) più funding, open interest e libro ordini (spread, sbilanciamento). Da verificare nel Blocco 1: profondità dello storico disponibile e presenza dei volumi taker acquisto/vendita.
- Tabella unica delle caratteristiche, calcolata solo su candele chiuse, con l'istante di disponibilità: lo stesso record alimenta decisione, Ghost e addestramento.

### B. Nucleo alpha
**Regime** (deterministico, con isteresi): tendenza (su/giù/assente) × volatilità (alta/bassa), a livello di mercato (BTC + ampiezza sui 27) e di singolo strumento.

**Strategie (ognuna è un'ipotesi pre-registrata, attivabile e disattivabile):**

| Sigla | Idea | Regime | Durata tipica | Nota |
|---|---|---|---|---|
| S1 | Continuazione di tendenza su ritracciamento (4 h/1 h allineati, ingresso su 15 m) | tendenza | 4–24 h | coerente con lo storico: rende ciò che dura |
| S2 | Rottura dopo compressione di volatilità, con conferma di volume | bassa → alta volatilità | 2–12 h | |
| S3 | Forza relativa fra i mercati Select: long il più forte, short il più debole | qualunque | 4–24 h | riduce la dipendenza da BTC, che oggi il Risk Manager non modella |
| S4 | Rientro verso la media ai bordi del range, solo ordini limite | laterale | 1–8 h | la più economica in commissioni |
| S5 | Eventi di flusso: funding estremo, crollo dell'open interest dopo liquidazioni | evento | 1–6 h | parte solo in Ghost |

**Modello di filtro (meta-labeling):** un classificatore LightGBM stima, per ogni candidato, la probabilità di raggiungere l'obiettivo prima dello stop (etichette a tripla barriera, validazione walk-forward con purga ed embargo, calibrazione). Da qui il **valore atteso netto in R**:

`VA = p × obiettivo − (1 − p) × 1 − costi`, con i costi reali del mercato (commissioni + spread misurato + funding atteso).

Si apre solo con VA ≥ soglia (proposta iniziale +0,15 R). Finché il modello non è addestrato vale una stima prudente per strategia e regime, aggiornata con gli esiti.

**Ingresso maker-first:** ordine limite al prezzo favorevole con scadenza; se non eseguito, nessuna rincorsa. Costo di andata e ritorno da ~16 bp a ~10 bp. Con stop a 150 bp: da 0,11 R a 0,07 R per operazione. In PAPER il riempimento è simulato in modo prudente (eseguito solo se il prezzo attraversa il limite), altrimenti il risultato sarebbe gonfiato.

**Uscite:** restano quelle del servizio indipendente (stop, parziale, pareggio, trailing, tempo). I parametri per strategia entrano nella fotografia delle regole come oggi.

### C. Portafoglio e rischio
- **Risk Manager, Guardian, limiti di perdita giornaliera, pavimento: invariati.** Nessun tetto viene alzato.
- **Rischio per operazione proporzionale al VA**, sempre sotto il massimo autorizzato. Propongo una base dell'1,5 % del capitale (oggi fino al 4,3 % pieno): è una riduzione, da decidere tu.
- **Bilancio di rischio fra strategie** (campionamento di Thompson sugli esiti in R): chi rende riceve più spazio, fra 0,25× e 1,0× della quota; mai oltre.
- **Esposizione correlata:** tetto all'esposizione netta nella stessa direzione di BTC.
- **Blocco del profitto giornaliero** (estensione del Profit Guardian, riparte alle 00:00 UTC):

| Risultato del giorno | Azione |
|---|---|
| ≥ +1,5 R | pavimento a +0,5 R: se il giorno ridiscende lì, niente nuove aperture fino a mezzanotte |
| ≥ +3 R | pavimento al 60 % del massimo del giorno; nuove aperture a metà rischio e solo con VA alto |
| ≥ +5 R | pavimento al 75 %; nessuna nuova apertura |
| ≤ −2 R | niente nuove aperture fino a mezzanotte (i limiti di perdita esistenti restano sopra) |

Le posizioni aperte seguono le proprie regole d'uscita: nessuna chiusura forzata. Nessun aumento di rischio per recuperare o per raggiungere un obiettivo. Le soglie sono proposte da verificare in replay.

### D. Ciclo di apprendimento (reale e misurabile)
«Imparare» qui significa una sola cosa: **una modifica che batte la versione in carica su dati che non ha mai visto.**

1. **Ogni decisione diventa un dato etichettato.** Aperture, rifiuti e candidati scartati vengono seguiti dal Ghost con le stesse regole d'uscita reali (oggi sono semplificate) e ricevono un esito in R. È così che operazioni rifiutate e occasioni mancate insegnano qualcosa: entrano nell'addestramento del modello di filtro.
2. **Registro degli esperimenti** (solo in aggiunta, con impronte, come il journal): ipotesi, codice e parametri con impronta, dati usati, risultati, numero di tentativi fatti (per correggere l'illusione da prove multiple).
3. **Percorso obbligato di ogni idea:** ipotesi scritta prima → backtest → replay con il codice di produzione → Ghost come sfidante su dati nuovi → scheda di promozione → **tua autorizzazione** → Live Evolution (con ritorno alla versione precedente).
4. **Criteri di promozione pre-registrati:** ≥ 60 operazioni Ghost fuori campione, differenza in R netti rispetto alla versione in carica con intervallo di confidenza sopra zero, perdita massima non peggiore, Sharpe deflazionato per i tentativi.
5. **Indicatore dell'apprendimento:** quota delle modifiche promosse che battono davvero la precedente nelle 100 operazioni successive. Se resta attorno al 50 %, il sistema non sta imparando e lo si vede.
6. Riaddestramento settimanale del modello di filtro, sempre come sfidante: mai sostituzione automatica.

### E. Strato AI
Vedi sezione 7.

## 6. Tecnologie: cosa integro e cosa scarto

| Tecnologia | Decisione | Motivo |
|---|---|---|
| **LightGBM** | **Integro** (già presente) | modello di filtro; inferenza in millisecondi sulla CPU |
| **Replay con il codice di produzione** | **Integro** (da scrivere) | stesso motore in backtest, Ghost e PAPER: niente divergenze |
| **Tripla barriera, meta-labeling, validazione con purga, Sharpe deflazionato, PBO** | **Integro** | sono il metodo che manca; lo split con purga esiste già nel Dataset Builder |
| **vectorbt** | **Solo ricerca, fuori dalla VPS** | utile per esplorare migliaia di parametri; numba è pesante per 3,8 GB di RAM; licenza da ricontrollare prima dell'uso (Apache 2.0 con Commons Clause, a mia conoscenza adatta all'uso interno) |
| **Graphify** | **Prova di un'ora, poi si decide** | reale e Apache 2.0, ma il «71×» è un test del produttore su 52 file; installa un hook che cambia il comportamento di Claude Code |
| **Router della PR #120** | **Recupero parziale** | tengo tassonomia degli errori, un solo ripiego per ciclo, validazione dell'indirizzo, traccia `llm_route` nel journal; li fondo nello Smart AI Router. Non serve più come trader per simbolo |
| **Qlib** | Scarto come piattaforma | pensato per azioni giornaliere; ne prendo le idee (analisi dell'IC, insiemi di caratteristiche) |
| **FinRL / apprendimento per rinforzo** | Scarto ora | serve molta più storia, è instabile e sovradatta; per l'allocazione basta un bandit, che è misurabile |
| **Backtrader, LEAN** | Scarto | lento e poco mantenuto il primo; motore C# enorme il secondo: duplicherebbero ciò che abbiamo |
| **Kronos, Chronos 2, Chronos Bolt** | **Spengo** | nessuna abilità su ~9.700 previsioni; liberano CPU e RAM |
| **AirLLM** | Scarto | senza GPU, su 2 vCPU un modello grande impiega minuti per parola |
| **Apinex** | Scarto | nessuna fonte indipendente trovata; un intermediario sconosciuto può sostituire il modello e leggere i dati |
| **InfiniBot** | Scarto | documentazione non verificabile; duplicherebbe Claude Code e Remote Ops |
| **Hyperresearch** | Non necessario | strumento reale per ricerche documentali; il nostro collo di bottiglia non è lì |
| **Motori «auto-miglioranti» dei video** | Prendo lo schema, non il codice | i contenuti Instagram richiedono accesso e non li ho aperti; lo schema ricercatore→tester→revisore→risk officer è la sezione D, con in più criteri di promozione verificabili |

## 7. Intelligenze artificiali e ruolo di Fable

| Ruolo | Scelta | Perché |
|---|---|---|
| **Decisione operativa** | **nessun LLM**: nucleo quantitativo | velocità, costo zero, ripetibilità, verificabilità |
| **Stratega di portafoglio** | **Opus 5.5** ogni 4 h e su eventi | una sola chiamata per tutti i mercati; restituisce una postura (1,0 / 0,75 / 0,5), eventuali veti per strategia e la motivazione. **Può solo ridurre.** |
| **Revisione giornaliera** | **Fable 5.2**, una chiamata (in batch: metà prezzo) | lettura critica della giornata, anomalie, proposte per il registro esperimenti |
| **Rapporti e riassunti** | **Haiku 5.5** | centesimi |
| **Ricerca e sviluppo** | **Fable in Claude Code** (abbonamento, non API del bot) | ipotesi, codice, analisi degli esperimenti: qui un modello forte vale di più |
| **DeepSeek** | resta come versione di ritorno (V3) e seconda opinione economica facoltativa | non più trader principale |
| **Modelli locali** | no | l'hardware non lo consente |

**Fable come trader principale: no.** Non perché sia debole, ma perché prevedere il prezzo a 15–60 minuti non è un compito in cui i modelli linguistici abbiano dimostrato abilità, e Fable ragiona sempre in modo esteso: è più lento e costa il doppio di Opus. **Fable come stratega, responsabile dell'apprendimento e della ricerca: sì.** Fable come previsore di regime: solo in ombra, confrontato con il classificatore deterministico.

**Lo stratega deve guadagnarsi il posto:** il Ghost esegue in parallelo la versione «senza AI». Se dopo 100 operazioni la differenza non copre il costo, lo stratega si spegne.

## 8. Costi operativi stimati

Prezzi per milione di token (ingresso/uscita): Fable 5.2 8/40 USD, Opus 5.5 4/20, Sonnet 5.5 2/10, Haiku 5.5 0,10/0,50.
Chiamata «stratega» tipica (8.000 in ingresso, 3.000 in uscita): Opus ≈ 0,09 USD, Fable ≈ 0,18, Haiku ≈ 0,002.

| Budget | Cosa compra | Giudizio |
|---|---|---|
| **1 USD/giorno** | 6 analisi Opus programmate + ~4 su evento + rapporti Haiku (≈ 0,92) | **partenza consigliata** |
| 3 USD/giorno | stratega su Fable + 10 revisioni Opus + revisione giornaliera Fable (≈ 2,55) | solo se il confronto in Ghost mostra valore |
| 5 USD/giorno | in più: revisione Opus di ogni candidato (≈ 4,4) | nessuna evidenza che serva |
| 10 USD/giorno | Fable su ogni candidato (≈ 8,7) | non giustificato |

- Oggi la V3 spende 1,23 USD/giorno per 336 analisi per simbolo. Il 2.0 spende meno e non dipende dall'AI per aprire.
- Il prompt caching aiuta solo le chiamate ravvicinate (entro 5–60 minuti), non quelle ogni 4 ore.
- **Il costo vero sono le commissioni**: nello storico 80 USDT al giorno contro circa 1 USD di AI. È lì che si ottimizza.
- **Claude Max:** le fonti sono in conflitto (una modifica annunciata e sospesa a giugno 2026; una nota del 7 ottobre 2026 parla di crediti API mensili inclusi nei piani Max). **Non l'ho potuto confermare:** va verificato sulla pagina di supporto e nella fatturazione. In ogni caso il bot usa una chiave API a consumo, non l'abbonamento.

## 9. Fusione con Evolution X

| Esistente | Nel 2.0 |
|---|---|
| EventJournal, contabilità, capitale | **invariati**; nessun reset, la run continua |
| Risk Manager, Guardian, perdita giornaliera | invariati; si aggiunge il blocco del profitto |
| Servizio uscite | invariato; in più una riga di log con il motivo di ogni degrado |
| AI Credit Guardian, Budget Pacing | invariati; governano lo stratega |
| Live Evolution | è il **meccanismo di ingresso**: il 2.0 entra come versione di strategia «X2», come la V3; ritorno a V3 con un comando |
| Scanner V3 (`evolution_v3.py`) | resta come versione V3; il nucleo alpha è un modulo nuovo accanto |
| Ghost | esteso: regole d'uscita reali, corsie per le versioni sfidanti |
| Market Event Memory | diventa la tabella etichettata che addestra il filtro |
| Smart AI Router | diventa il pianificatore dello stratega (cadenza + eventi) con la catena di fornitori della PR #120 |
| Signal Lab / radar | invariato, a 27 mercati, come contesto |
| Servizio previsioni | **fermato** al passaggio (con la tua autorizzazione); reversibile |
| Dashboard | quattro riquadri in più, nessun restyling: regime; candidati e motivi di NO_TRADE con VA; risultati per strategia ed esperimenti; postura dello stratega e costi AI |
| Telegram | correzione del TP (lettura dalla fotografia delle regole) |
| Brain originale | non toccato |

Le posizioni aperte al momento del passaggio restano sotto le regole con cui sono nate, come nel passaggio V2→V3.

## 10. Percorso di realizzazione

| Blocco | Contenuto | Risultato verificabile | Stima |
|---|---|---|---|
| **1 — Architettura e recupero** | archivio storico (12 mesi, mercati Select + ETH), tabella delle caratteristiche, replay con uscite e rischio di produzione | il replay riproduce esattamente le operazioni PAPER già avvenute | 1–2 giorni |
| **2 — Nuovo cervello** | regime, S1, S2, S4, valore atteso, maker-first, blocco del profitto | backtest e replay delle tre strategie con costi reali | 2–3 giorni |
| **3 — Quantitativa e apprendimento** | etichette, modello di filtro validato, registro esperimenti, Ghost sfidanti, S3 | scheda di promozione generata da dati reali | 2–3 giorni |
| **4 — Fusione** | versione X2 via Live Evolution, universo configurabile, stratega con Credit Guardian, dashboard, Telegram | prova integrata in laboratorio su un run copiato | 2 giorni |
| **5 — Verifica e collaudo** | controlli indispensabili, comando unico, ritorno a V3 | pacchetto con impronte, pronto per l'autorizzazione | 1–2 giorni |

Totale: **8–12 giorni di lavoro**. Un primo prototipo in PAPER (Blocchi 1, 2 e 4 essenziale, con valore atteso per regola) è possibile in circa 5–6 giorni; il Blocco 3 prosegue in parallelo al collaudo.

**Controlli indispensabili, e solo quelli:** contabilità ricostruibile dal journal; nessuna apertura doppia; apertura conforme alla quotazione del Risk Manager; uscite funzionanti su posizioni X2; tetti di rischio e di budget AI rispettati; ritorno a V3 provato; separazione PAPER/LIVE. Niente regressioni complete ripetute, niente backup ridondanti.

## 11. Cosa posso fare io

| Attività | In questa sessione | Note |
|---|---|---|
| 1. Analizzare il codice | **Sì** | codice installato e repository storico; **non** il repository privato Evolution-X né il diario #1 (non visibili al mio accesso) |
| 2. Progettare il motore | **Sì** | questo documento |
| 3. Scrivere il codice | **Sì** | |
| 4. Integrare le tecnologie | **Sì** | |
| 5. Eseguire i test | **Sì, leggeri** | i backtest pesanti non su questa VPS con il collaudo attivo |
| 6. Correggere gli errori | **Sì** | |
| 7. Fondere con Evolution X | **Sì** | in laboratorio, su copie |
| 8. Preparare il rilascio | **Sì** | pacchetto con impronte |
| 9. Mettere in funzione | **No da solo** | serve root: un tuo comando, oppure un'approvazione via Remote Ops se approvi l'estensione |
| 10. Verificare il funzionamento | **Sì** | con `stato` oggi; in autonomia completa con l'estensione Remote Ops |

**Metodo consigliato:** un'unica sessione di Claude Code su questa VPS. Fable per architettura, ricerca, parti critiche (rischio, contabilità, integrazione delle uscite) e revisione; Opus 5.5 per la scrittura di volume e i test su specifica, scegliendo tu il modello per blocco. Non servono altre piattaforme né agenti aggiuntivi.

## 12. Autonomia operativa
Riutilizzo la proposta Remote Ops di oggi (`rilascio/evolution-x/remote-ops-20261202/`): letture autonome con comandi fissi, modifiche solo con la tua approvazione da Telegram legata all'impronta dell'operazione. Nessuna nuova infrastruttura per il 2.0.

## 13. Cosa manca

1. **Approvazione di questa architettura** e del piano.
2. **Accesso al repository Evolution-X** (lettura e scrittura su un ramo) e al diario #1.
3. **Dove eseguire i backtest pesanti:** propongo GitHub Actions; in alternativa un'altra macchina, oppure lavori notturni a bassa priorità qui, più lenti.
4. **Universo:** conferma della regola di liquidità, di ETH in Ghost e di DOT sospeso.
5. **Rischio base per operazione** nel collaudo X2 (proposta: 1,5 %).
6. **Budget AI** del collaudo X2 (proposta: fino a 1 USD al giorno) e verifica del tetto di Claude.
7. **Autorizzazione a fermare il servizio previsioni** al passaggio.
8. **Estensione Remote Ops** (in attesa).
9. **Journal storico del Brain** sulla VPS, in sola lettura, come dati di addestramento.
10. Verifica tua delle condizioni di Claude Max.
11. Spazio su disco: 4,7 GB liberi sono pochi; serve decidere cosa archiviare (non cancello nulla).

## 14. Raccomandazione definitiva

Costruire il 2.0 come **nucleo quantitativo con valore atteso netto esplicito, AI a bassa frequenza che può solo ridurre il rischio, e ciclo di ricerca con promozioni autorizzate**. Lasciar finire il collaudo V3 (04/12, 13:04 UTC) come termine di confronto, sviluppare nel frattempo i Blocchi 1 e 2 in laboratorio, e portare X2 in PAPER come versione Live Evolution con ritorno immediato a V3.

Non promettere 200–300 USDT al giorno: misurare T1. Se T1 non arriva entro 150 operazioni, il registro degli esperimenti dirà quale strategia tagliare; è un esito utile quanto un successo.
