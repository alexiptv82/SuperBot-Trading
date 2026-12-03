# Checkpoint verificabile SuperBot-Trading — 03/12/2026 07:51 Europe/Rome

> Novità consolidata: la prima esecuzione **manuale** del Ghost prospettico sui dati reali successivi a T0 è documentata come riuscita una sola volta alle 06:20 UTC. Ha registrato 13 candidati in una catena integra, ma zero esiti conclusi: è una verifica iniziale di raccolta/coerenza, **non** evidenza di redditività. Il Ghost non risulta automatico o installato come service/timer; nessun edge X2 è validato.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** documentazione e laboratorio esclusivamente PAPER; preservare storici ed EventJournal. Obiettivo utente: migliorare e valorizzare il bot massimizzando il rendimento netto sostenibile per unità di rischio. Coprire Claude Max non è un obiettivo di trading.
- **Tre portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **Desiderato dall'utente:** bot più offensivo ma non iperattivo; nessuna quota di trade, martingala o filtri ridondanti; confronto PAPER tra profili; esclusione meme coin e riduzione a circa 10 strumenti soltanto dopo analisi fuori campione riproducibile. X2: ramo unico, Ghost in parallelo, Opus Hybrid candidato principale, confronto con Fable/quantitativo/DeepSeek, rollback senza reset.
- **Implementato/preparato, non installato:** sul ramo X2 è descritto il modo `brain_unico.evolution.mode="x2"`, candidati S1–S7, apprendimento/ripristino da EventJournal, quote di rischio del profilo, una chiamata Opus per giro soggetta a tetti e Credit Guardian, dashboard e procedura Ghost/raccoglitore. Il runner usa ingressi a mercato. Queste modifiche sono nel repository di laboratorio e non risultano installate.
- **Profili di rischio testati, non operativi:** exchange fittizio con Selettivo entro 1,5% e Offensivo con Opus entro 4,3%, secondo la fonte. Non risultano valori installati sui portafogli né autorizzazione a un nuovo run.
- **V3 PAPER, ultimo stato disponibile:** stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, finestra dichiarata fino al 04/12/2026 13:04:52 UTC. PEPE chiusa −19,73 USDT; BTC SHORT/HYPE LONG erano riferite aperte ma non riconfermate. Tre aperture con `claude_missing_v3_half_risk`; degrado E8 recuperato, causa ignota. Il diario Ghost afferma V3 e servizi EVX attivi alle 06:20 UTC, ma questa esecuzione non ha effettuato un controllo live indipendente.

## Prima esecuzione Ghost verificata documentalmente

- **Fonte primaria:** commit `4a7b2ac37cbe0529f2bd5760c98f9631c4d49e87` sul ramo `diario`, timestamp 03/12/2026 06:20:33 UTC; modifica append-only della voce `diario/2026-12-03_0645_x2-integrazione-runner-pulizia-attivazione.md`.
- **Esecuzione:** riuscita una sola volta alle 06:20 UTC, dopo T0 delle 06:00 UTC; 25 candele nuove per ciascuno dei 10 mercati, senza buchi secondo la fonte.
- **Dati:** 13 candidati dal confine: S2 ×5 e S6 ×8; 13 righe nella catena append-only, catena dichiarata integra; nessun candidato incoerente e nessun allarme.
- **Esiti:** 0 conclusi dopo 0,01 giorni; tutti “in corso”. Non è possibile stimare R medio, t robusto, stabilità per blocco o raggiungimento dei criteri preregistrati.
- **Riserva:** l'accesso alle caratteristiche recenti per il warm-up è registrato in `ACCESSI-RISERVA.jsonl`; non descrivere la riserva come “mai letta”. Non risulta apertura degli esiti riservati.
- **Automazione:** il Ghost è stato lanciato manualmente; service/timer non risultano installati. Una singola esecuzione riuscita non prova continuità, recupero dopo errore o raccolta automatica futura.
- **Stato sistema attribuito alla fonte:** V3 e servizi EVX attivi e pressione memoria 0 durante il lancio. Nessun accesso live alla VPS in questo checkpoint; non estendere questa osservazione oltre l'istante dichiarato.

## Repository, rami e PR verificati

- **SuperBot-Trading `diario`:** HEAD osservato prima di questo checkpoint `4a7b2ac37cbe0529f2bd5760c98f9631c4d49e87`; `STATO.md` era ancora indicizzato al checkpoint delle 06:46, quindi la prima esecuzione Ghost costituiva una lacuna materiale nel consolidato doppio.
- **Evolution-X `main`:** invariato a `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- **Evolution-X `x2/select-intelligence`:** invariato a `ba64d546acf8947970a37727f8376e4fa13c201f`; rispetto a `5591c00eb35278755aab5995dfc3abe94dbdef10`, il checkpoint Evolution X delle 07:18 registra +3 commit, 23 file e zero commit behind.
- **Evolution-X PR #2:** open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, 135 commit. Non contiene il ramo X2.
- **RC84 PR #80:** open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; test sintetici dichiarati scritti ma non eseguiti indipendentemente secondo la PR.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` invariato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`; preparato/testato offline ma **non installato**. Non prova backup off-host o restore.

## Test e risultati, con fonte

- Fonte generale delle 06:45: 385 test verdi dichiarati per X2, motore, V3, runner, dashboard e installatore.
- Checkpoint Evolution X delle 07:18: 27 nuovi test e 202 esistenti dichiarati verdi, più parità M3 205/205 candidati e 544 esiti. I conteggi hanno perimetri non esplicitamente riconciliati; non sommarli né considerarli una nuova suite unica.
- Questo checkpoint ha eseguito **0 test**: numeri e risultati sono attribuiti alle fonti/commit.
- M2 resta: 934 candidati identici e 2.782 esiti conclusi invariati tra tagli temporali, secondo la fonte precedente.
- E28 resta esclusa: gli stop più larghi riducono il costo in R ma non producono vantaggio; portafoglio ancora negativo. Nessun edge X2 validato.

## Servizi, backup, chiavi e sicurezza

- **Ghost:** regole congelate a `5f497abf36162e8a2cbe247e6b74ccbd373eb599`; criteri preregistrati: minimo 60 giorni e 200 candidati; R netto medio ≥ +0,10; t robusto ≥3 per strategia o ≥2,5 per portafoglio; ogni blocco completo di 30 giorni positivo; media ≤0 = esclusione. Stato attuale: 13/200 candidati minimi e 0 esiti, quindi nessun verdetto.
- **VPS:** nessuna verifica live indipendente; nessuna installazione o modifica eseguita qui.
- **Deploy key:** autenticazione e push su ramo nuovo risultano verificati; nessun materiale, impronta, passphrase o segreto registrato. Protezione di `main` non verificata; nessuna scrittura su `main` tentata.
- **Chiave age sul PC:** output PowerShell esatto `ESITO: VERIFICA OK`; la chiave pubblica derivata dalla copia privata cifrata coincide con quella attesa. Prova la copia locale sul PC; **non certifica** backup, cifratura, raggiungibilità o restore sulla VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/verificato documentalmente:** prima esecuzione manuale Ghost; 13 candidati in catena; SHA/PR/rami; nuovo checkpoint Evolution X delle 07:18.
- **Preparato:** runner X2, Opus con cancelli, dashboard, EventJournal X2, procedura Ghost/raccoglitore, collaudo API da 5 USD non eseguito, comando di transizione ancora incompleto.
- **Non installato/non approvato:** Ghost automatico, X2 operativo, extbackup, nuovo run PAPER, spese AI, Fable come secondo fornitore, merge/deploy/Actions/VPS/reboot/reset/ordini o modifiche ai portafogli.

## Blocker e prossime attività

1. Raccogliere esiti conclusi senza modificare regole o criteri; 13 candidati e 0 esiti sono insufficienti.
2. Se autorizzato in futuro, installare Ghost/raccoglitore solo con procedura esplicita e verificare service/timer, single-run, risorse, catena e recupero; fino ad allora restano manuali.
3. Audit indipendente dell'integrazione X2, limiti di spesa e isolamento sullo SHA esatto `ba64d546...`.
4. Attendere la fine del collaudo V3 al 04/12 13:04 UTC prima di qualsiasi transizione; completare comando di rilascio/ritorno e sonda pre-avvio.
5. Chiudere gate: protezione `main`, backup off-host con restore test, stato live VPS e proprietà singola dei servizi.

## Istruzioni di ripresa per un'altra AI

1. Leggere questo checkpoint, `STATO.md`, la voce delle 06:45 aggiornata e il checkpoint Evolution X delle 07:18; verificare HEAD prima di scrivere.
2. Trattare il Ghost come **avviato manualmente una volta, non automatico**; non interpretare 13 candidati senza esiti come edge.
3. Verificare SHA completi di `main`, X2, PR #2, RC84 #80 ed extbackup; attribuire i test alle fonti salvo riesecuzione reale.
4. Trattare X2/Opus/dashboard come preparati ma non installati; non assumere stato live VPS dalle sole note.
5. Solo PAPER; preservare storici/EventJournal. Nessun segreto, merge, deploy, Actions, VPS, reboot, reset, ordine o spesa senza autorizzazione esplicita.

## Fonti verificate

- Commit Ghost `4a7b2ac37cbe0529f2bd5760c98f9631c4d49e87` e file diario aggiornato.
- Evolution X checkpoint 03/12/2026 07:18, Library ID `libfile_4201042fbb3c81919a1647fc29c087d7`.
- Rami Evolution-X `main` e `x2/select-intelligence`; PR #2; RC84 PR #80; ramo extbackup.
- Consolidato Library `ULTIMO-STATO-SUPERBOT.md`, ID stabile `libfile_754adf32b63881919d64ef3bc26b222a`, versione letta 193.

**Ora di consolidamento:** 03/12/2026 07:51 Europe/Rome.  
**Azioni di questa esecuzione:** sola documentazione; 0 test eseguiti; 0 operazioni sulla VPS; 0 spese; 0 ordini; 0 merge/deploy/reset/reboot.
