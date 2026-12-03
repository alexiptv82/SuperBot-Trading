# X2 — Ghost prospettico congelato; sviluppo sul repository ufficiale — 03/12/2026 05:40 Europe/Rome (Claude)

> Solo laboratorio. Nulla installato, collaudo V3 invariato, nessuna spesa AI, nessun merge/force/deploy; `main` di Evolution-X mai toccato (903aca2 prima e dopo ogni push).

## Accesso e repository ufficiale
- SSH con la chiave deploy dedicata: autenticazione e **scrittura verificate** con la creazione di un ramo nuovo. Lo sviluppo X2 è ora su `x2/select-intelligence` di `alexiptv82/SuperBot-Evolution-X` (HEAD `5591c00`, 15 commit sopra `work/ex02-isolation-shield`). Il pacchetto pubblico in SuperBot-Trading (BLOCCO-2-3, `3a09acdd`) resta una copia congelata.
- Protezione di `main`: **non verificabile** da SSH né dal connettore; nessuna scrittura su `main` tentata. Da controllare in Settings → Branches/Rules.
- Connettore GitHub di claude.ai: autenticato ma ancora 404 sul repository, sull'issue #1 e sui rami. Accesso separato da SSH; non risolto.

## Ghost prospettico (`backend/v3/x2/lab/shadow.py`)
- Periodo `prospettico` dal 03/12/2026 06:00 UTC. La riserva recente ha ora un confine finale fisso (prima era «fine dei dati» e ogni candela scaricata dopo l'avrebbe allungata).
- **Regole congelate il 03/12 04:17:49 UTC** (commit `5f497ab`, impronta del codice `74863d3c…`): ogni modifica alle regole fa rifiutare l'esecuzione (`--ricongela` apre una nuova serie e archivia la vecchia). **Criteri di successo scritti prima dei dati**: dopo almeno 60 giorni e 200 candidati, R netto medio ≥ +0,10, t robusto a blocchi ≥ 3 (strategia, sette in prova) o ≥ 2,5 (portafoglio), ogni blocco di 30 giorni positivo; R medio ≤ 0 = esclusa.
- Registro dei candidati a sola aggiunta con **catena di hash** e ora di registrazione; a ogni esecuzione i candidati già registrati devono ricomparire identici, altrimenti scatta un allarme.
- Prova su dati veri (M2): con dati fino al 15/09 e poi fino al 02/10, 934 candidati identici e 2.782 esiti conclusi invariati. 56 test X2 verdi (11 nuovi).
- Il riscaldamento degli indicatori legge le settimane che precedono T0, cioè la riserva recente: solo caratteristiche, mai esiti; l'accesso è registrato in `ACCESSI-RISERVA.jsonl`. Dichiarato qui perché la riserva non è più «mai letta» in senso stretto.
- Scheduler **non installato**: bozze `evolution-x/superbot-x2-shadow.{service,timer}.in` (cadenza oraria, sola lettura, a bassa priorità). Fino all'autorizzazione si esegue a mano in laboratorio; le candele pubbliche si recuperano comunque, ma più lunga è la pausa più tardi sono registrati i candidati (colonna `ritardo_min`).

## Incidente
- Un `git fetch evx` senza rami (04:06 UTC) ha scaricato anche `release/ex10-80e4d78`: ~320 MB di modelli ONNX e wheel nel repository locale `wt-x2`. Il remoto è intatto; lo spazio libero è sceso a 3,8 GB (90 %). Il fetch è ora limitato ai soli rami necessari. I due riferimenti locali non voluti restano: la rimozione e un `git gc` recupererebbero lo spazio ma vanno autorizzati.

## Aperti
Configurazione che apre le posizioni nel collaudo X2; autorizzazione della spesa AI; installazione dello scheduler del Ghost e del raccoglitore di posizionamento; protezione di `main`; connettore/issue #1; rimozione dei riferimenti locali non voluti.
