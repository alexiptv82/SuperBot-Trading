# X2 — integrazione nel runner, pulizia, procedura di attivazione — 03/12/2026 06:45 Europe/Rome (Claude)

> Solo laboratorio e documentazione. Nulla installato, V3 PAPER invariata (unità attive e non toccate), nessuna spesa AI, nessun merge/force/deploy; `main` di Evolution-X invariato (903aca2). Sviluppo esclusivamente sul ramo `x2/select-intelligence`.

## Decisioni del proprietario applicate
- Ramo X2 unico; Ghost prospettico in parallelo allo sviluppo (i 60 giorni sono una finestra di valutazione, non una condizione per il collaudo PAPER); candidato principale **Opus Hybrid**; Fable, motore quantitativo e DeepSeek confrontati via Ghost; ricerca sulla leva dinamica mantenuta; primo collaudo API da 5 USD preparato (nessuna spesa), budget indicativo 50 USD.

## Pulizia dei 320 MB (autorizzata)
- Verificato prima: remoto con gli stessi due commit (ripristino possibile con un fetch), 5 commit e 77 oggetti esclusivi dei due riferimenti, nessun altro riferimento, worktree, tag o stash che li usi.
- Rimossi SOLO i due riferimenti non voluti (`release/ex10-80e4d78`, `claude/superbot-watchdog-exit-review-1rzeo2`) e gli oggetti diventati irraggiungibili: erano esattamente i 77 attesi. Repository da 335 a 12 MB, `fsck` pulito, riferimenti tenuti identici, albero pulito. Il fetch è limitato ai rami necessari.
- Ripristino: `git fetch evx +refs/heads/release/ex10-80e4d78:refs/remotes/evx/release/ex10-80e4d78` (sconsigliato: 320 MB di modelli).

## Integrazione di X2 nel runner (Blocco 4)
- Modo `brain_unico.evolution.mode = "x2"` (versione di strategia approvata dal proprietario, con rollback senza reset): `x2/live.py` — candidati S1-S7 dalle candele pubbliche con la storia degli indicatori, apprendimento dagli esiti, ripristino dal journal (eventi `x2_slot`, `x2_outcome`, `x2_ai_call`, `x2_shadow`, `x2_entry`), decisione per mercato con i fatti del portafoglio dal journal, `risk_scale` della quota del profilo, fotografia d'uscita per posizione. Ingresso solo a mercato (il runner non ha ordini limite).
- Stratega Opus (`x2/ai.py`): stessa richiesta e stesso cancello di spesa del consulente Claude del Brain unico; una chiamata per giro, tetti cumulativo/giornaliero/chiamate al giorno controllati sul caso peggiore prima di ogni chiamata, più l'autorizzazione root-only del Credit Guardian. Senza di essa nessuna richiesta parte e il motore quantitativo decide da solo.
- Modifiche al nucleo, tutte additive: liste chiuse del motore (origini, motivi, sorgenti `x2:*`), codice di salto del ciclo, chiavi facoltative di `evolution`. V3 invariata.
- **Verifica:** parità dal vivo/ricerca su dati veri (15–18/09, 10 mercati, 289 giri): 205/205 candidati e 544 esiti identici. Runner vero con falso exchange: apre entro il rischio autorizzato (Selettivo 1,5 %, Offensivo con Opus entro il 4,3 %), DeepSeek mai chiamato, spesa Claude misurata nel registro di sempre, cancello chiuso = nessuna chiamata. 385 test verdi (X2, motore, V3, runner, dashboard, installatore).

## Dashboard e attivazione (Blocco 5, parte)
- Stato in `x2/status.json` → sezione `x2` degli insights e pannello (assente se X2 non è attivo). 
- `evolution-x/x2_ghost_install.py`: procedura unica per Ghost prospettico e raccoglitore del posizionamento. Prova a secco sulla VPS vera: memoria disponibile 1.639 MB, pressione 0, carico 0,7, disco libero 3,78 GB (servono 0,12), unità di V3 attive e non toccate, codice coincidente con il congelamento. Misura del Ghost: 7 s e 76 MB; limiti dell'unità 300 MB / 30 % CPU. Installazione solo con `--installa --autorizzato-da`.

## Ricerca (E28, leva dinamica)
- Stop più larghi a pari rischio (leva minima abbassata solo nell'esperimento): R lordo per candidato ≈ +0,02 in ogni caso; il costo in R scende da 0,084 a 0,043 ma il R netto resta nullo o negativo (−0,046 → −0,014) e il portafoglio non migliora (−0,089/−0,088/−0,098 R per operazione). Escluso; il limite strutturale è reale (fino a 2.096 candidati respinti per «stop vicino alla liquidazione» con stop ×3) ma non è ciò che manca ai segnali.

## Incidenti e correzioni
- Un `git fetch` senza rami (già riportato) e una seconda attesa in background rimasta attiva dopo averla creduta fermata: scoperta alle 05:34 UTC, prima dell'esecuzione delle 06:20, e fermata; nessuna doppia scrittura sulla serie prospettica.

## Aperti
Comando di rilascio e ritorno X2 nello strumento di transizione root (e sonda pre-avvio per X2): da estendere dopo la scelta del pilota e dei tetti; installazione solo dopo la fine del collaudo V3 (04/12 13:04 UTC) e su autorizzazione. Fable richiede un secondo fornitore nel Credit Guardian (prezzi propri). Protezione di `main` e connettore/issue #1 ancora da verificare dal proprietario.

**Prima esecuzione del Ghost sui dati reali (03/12 06:20 UTC):** riuscita, una sola esecuzione. 25 candele nuove per mercato senza buchi, 13 candidati dal confine delle 06:00 (S2 ×5, S6 ×8) registrati nella catena (13 righe, integra), nessun incoerente, nessun allarme, 0 esiti conclusi (0,01 giorni: tutti «in corso»). V3 e servizi EVX attivi, pressione di memoria 0. L'accesso alla riserva recente per il riscaldamento è registrato in ACCESSI-RISERVA.jsonl.
