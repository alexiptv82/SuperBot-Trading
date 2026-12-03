# Checkpoint verificabile SuperBot-Trading — 03/12/2026 05:52 Europe/Rome

> Novità consolidata: l'accesso SSH al repository privato ufficiale alexiptv82/SuperBot-Evolution-X è stato verificato tramite push su un nuovo ramo, senza toccare main. X2 è ora pubblicata sul ramo ufficiale x2/select-intelligence e include un Ghost prospettico con regole congelate e criteri preregistrati; lo scheduler è soltanto una bozza non installata. Non esiste ancora un vantaggio validato e X2 resta **NO-GO all'installazione operativa**.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** documentazione e laboratorio PAPER esclusivo; storici ed EventJournal da preservare. Obiettivo utente: migliorare e valorizzare il bot massimizzando il rendimento netto sostenibile per unità di rischio. Coprire Claude Max non è un obiettivo di trading.
- **Tre portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **Desiderato vs implementato:** desiderati un bot più offensivo ma non iperattivo, nessuna quota di trade/martingala, confronto dei profili in PAPER, esclusione meme coin e universo ridotto solo dopo validazione fuori campione. Baseline dichiarata installata resta V3 PAPER a 27 mercati; top ten, X2, AI ibrida, Ghost e adattatore runner non risultano installati.
- **V3 PAPER, ultimo stato disponibile:** stage b94a01eb9ee2e8c8, sorgente logica a136309796b47a86241a2bb71ca46dfccd9f03b9, finestra dichiarata fino al 04/12/2026 13:04:52 UTC. PEPE chiusa −19,73 USDT; BTC SHORT/HYPE LONG erano riferite aperte ma non riconfermate. Tre aperture con claude_missing_v3_half_risk; degrado E8 di circa due minuti recuperato, causa ignota. Nessuna verifica live in questa esecuzione.
- **Repository ufficiale Evolution-X:** main verificato invariato @ 903aca25ed5706cb653f0db7a5dfe40b7f5fa771. Nuovo ramo x2/select-intelligence verificato @ 5591c00eb35278755aab5995dfc3abe94dbdef10, 15 commit sopra la base di isolamento secondo fonte. PR #2 verificata open/draft/non merged, head 80e4d784ece611ca6c4104ae49e069778d9a2cfa, base 903aca25ed5706cb653f0db7a5dfe40b7f5fa771.
- **Chiave di distribuzione:** il proprietario ha registrato una deploy key dedicata con accesso in scrittura; la fonte GitHub/diario dichiara autenticazione e scrittura verificate mediante push del nuovo ramo. Nessun materiale della chiave, impronta o segreto è riportato qui. La protezione di main non è stata verificata; nessuna scrittura su main è stata tentata.
- **Connettori separati:** questa esecuzione ha potuto leggere repository, rami, commit e PR tramite il proprio connettore GitHub. La fonte delle 05:20 riferisce invece che il connettore GitHub della sessione Claude continua a ricevere 404; l'accesso SSH della deploy key e i due connettori non vanno confusi.
- **X2/Ghost prospettico:** commit delle regole congelate 5f497abf36162e8a2cbe247e6b74ccbd373eb599; regole congelate il 03/12 alle 04:17:49 UTC, T0 prospettico fissato al 03/12/2026 06:00 UTC. Registro append-only a catena di hash e criteri preregistrati: minimo 60 giorni e 200 candidati; R netto medio ≥ +0,10; t robusto ≥3 per strategia o ≥2,5 per portafoglio; ogni blocco completo di 30 giorni positivo; media ≤0 = esclusione.
- **Test/fonte:** diario/2026-12-03_0520_x2-ghost-prospettico-congelato.md dichiara 56 test X2 verdi, inclusi 11 nuovi. Prova M2 su dati veri: 934 candidati identici e 2.782 esiti conclusi invariati tra due tagli temporali. Questo checkpoint ha eseguito **0 test**: numeri e risultati sono verificati come contenuto delle fonti/commit, non rieseguiti indipendentemente.
- **Riserve:** la riserva recente ha ora un confine finale fisso. Il warm-up legge caratteristiche delle settimane precedenti T0 e registra l'accesso; quindi non va più descritta come “mai letta” in senso assoluto. Gli esiti riservati non risultano aperti.
- **Scheduler Ghost:** bozze di service e timer al commit 5591c00; oneshot PAPER, sola lettura dei dati pubblici e cadenza oraria secondo fonte. **Non installato**, nessuna esecuzione automatica autorizzata.
- **Ricerca X2 precedente:** ramo pubblico SuperBot-Trading congelato @ 3a09acdd5f53d4ac67b44496729a0f4d2536a426; 45 test e 22 esperimenti dichiarati. X2 adattivo −0,053 R/−1.798 USDT su 11 mesi; E27 “folla lunga” esclusa; 0 strategie validate. Il nuovo Ghost misura in avanti, non cancella l'esito negativo precedente.
- **AI e budget:** infrastruttura Quant/Opus/Fable/DeepSeek preparata. Piano circa 35 USD e tetto indicativo 50 USD non autorizzati; nuove spese bot/API dichiarate 0. Budget V3 3,50 USD separato e non provato applicato.
- **Incidente locale laboratorio:** un fetch non limitato ha portato in locale circa 320 MB dal ramo release; remoto dichiarato intatto, spazio libero riferito 3,8 GB/90% utilizzato. Rimozione dei riferimenti locali e git gc non autorizzati e non eseguiti.
- **RC84:** PR #80 verificata open/draft/non merged, head 0e29a73a36f668643da4088178bacb8616a45ac0, base 1e64684b9d813aad1ca1c7d344872333e451fd05; test descritti come scritti ma non eseguiti indipendentemente.
- **Backup esterno:** work/extbackup-bot-stopped-20261109 @ 3dc2116a08058f57fc14b695431f6e3fa1a1ca45, preparato/testato offline ma **non installato**.
- **Chiave age:** verifica PC con output PowerShell esatto ESITO: VERIFICA OK e chiave pubblica derivata coincidente. Prova solo la copia cifrata locale e la corrispondenza della chiave; non certifica backup o restore su VPS/off-host.
- **Servizi/VPS:** nessun controllo SSH/live eseguito qui. Non assumere stato corrente di V3, posizioni, Claude, E8, dashboard, Ghost o disco oltre quanto dichiarato dalle fonti.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** registrazione deploy key dichiarata dal proprietario; autenticazione e scrittura SSH verificate con push su ramo nuovo; pubblicazione X2 sul repository ufficiale; congelamento delle regole Ghost e test dichiarati; main verificato invariato.
- **Preparato/non attivo:** unità/timer Ghost, raccolta dati pubblici, AI ibrida, adattatore runner e correzione Telegram. Nessuna installazione o attivazione.
- **Non provato:** edge prospettico, risultati dopo T0, robustezza economica, integrazione col runner, stato live VPS/V3/servizi, protezione di main, funzionamento del connettore Claude, budget applicati e backup off-host.
- **Non approvato:** installazione Ghost/X2, scheduler, modifica V3 o politica rischio/leva, apertura degli esiti riservati, spese AI, pulizia del repository locale, merge/deploy/Actions, reboot/reset, extbackup, LIVE, ordini reali o cancellazioni di storico/EventJournal.

## Blocker e istruzioni di ripresa

1. Leggere STATO.md, questo checkpoint, le voci delle 05:08/05:20 e il checkpoint doppio delle 23:53.
2. Continuare sul ramo ufficiale x2/select-intelligence; non modificare o fondere main.
3. Verificare la protezione di main e mantenere minimo privilegio: l'accesso in scrittura della deploy key è una scelta dell'utente, non autorizza merge/deploy o operazioni VPS.
4. Non chiamare il Ghost “validato”: prima di T0 non esistono risultati prospettici; poi servono almeno 60 giorni/200 candidati e tutti i criteri preregistrati.
5. Installazione scheduler, raccolta dati, pulizia locale, collaudo PAPER X2 e spesa AI richiedono approvazioni separate.
6. Prima di qualunque decisione operativa, riconfermare in sola lettura V3, posizioni, servizi, Claude/E8, dashboard e SHA.

## Fonti e SHA verificati in questa esecuzione

- SuperBot-Trading diario prima della scrittura: d2d677d6a700a642e4dcdaca58e40316a66c8d63; STATO.md blob 6ff7f38a929bce93f02b8952c7f058af20bcfe41.
- Evolution-X: main 903aca25ed5706cb653f0db7a5dfe40b7f5fa771; X2 5591c00eb35278755aab5995dfc3abe94dbdef10; freeze Ghost 5f497abf36162e8a2cbe247e6b74ccbd373eb599; PR #2 draft/non merged.
- SuperBot-Trading X2 pubblico: 3a09acdd5f53d4ac67b44496729a0f4d2536a426; RC84 PR #80 draft/non merged; extbackup 3dc2116a08058f57fc14b695431f6e3fa1a1ca45.
- Library consultata: ULTIMO-STATO-SUPERBOT.md versione 191; ultimo checkpoint Evolution X disponibile EvolutionX_checkpoint_2026-12-03_0023.md.

