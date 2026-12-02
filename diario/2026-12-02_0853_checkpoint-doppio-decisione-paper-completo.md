# Checkpoint verificabile SuperBot-Trading — 02/12/2026 08:53 Europe/Rome

## Esito e perimetro

Checkpoint di sola documentazione. È emersa una decisione utente materiale: il collaudo PAPER deve essere completo, produrre operazioni utili all'apprendimento ed essere meno frenato; perdite virtuali e costi AI ragionevoli e giustificati sono accettabili. Questa decisione autorizza la direzione di progettazione e test PAPER descritta sotto, ma **non prova né autorizza implicitamente installazione, attivazione, deploy, modifica VPS, ordini LIVE o spesa già sostenuta**.

Nessuna modifica a codice operativo, VPS, servizi, strategie installate, GitHub Actions, ordini o configurazioni è stata eseguita in questo checkpoint. Nessun merge/deploy. Trading esclusivamente PAPER; storici ed EventJournal da preservare. Nessun segreto letto o pubblicato.

Fonti effettivamente consultate: ramo GitHub `diario`, `STATO.md`, ultimo commit e PR #80; Library `ULTIMO-STATO-SUPERBOT.md` v181; conversazioni recenti accessibili. Nessun controllo live VPS/exchange.

## Obiettivo e portafogli PAPER

- Obiettivo: un laboratorio PAPER verificabile che confronti strategie e agenti, impari dagli esiti senza cancellare lo storico, protegga capitale virtuale e costi, e separi nettamente PAPER da qualsiasi futura modalità LIVE.
- **Falco/Hawk:** ricerca di opportunità rapide e selettive; le 93 “golden” appartengono a Hawk #2 insieme a Bull #1, non al Brain V3.
- **Toro/Bull:** componente di trend/impulso; con Hawk ha mostrato un edge soltanto nel regime ribassista impulsivo del 12–16/10, non stabile dopo il cambio di regime.
- **Brain:** arbitro AI/portfolio; V2 oggi privilegia l’astensione e i filtri. Brain V3 storico: 98 operazioni, lordo +658 USDT, commissioni 857, netto −199; non è il campione delle 93 golden.

## Evidenze e test verificati

- Analisi riproducibile delle **93 golden** (Hawk #2/Bull #1): 93 posizioni, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Fonte: CSV forense del 27/10 e script nel diario.
- Fuori da quel regime, lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume a −0,43 R. Conclusione: edge specifico del regime, non vantaggio stabile.
- Audit V2 corretto: 67 decisioni = 57 astensioni native + 5 proposte OPEN rifiutate + 5 `ai_unavailable`. La precedente lettura con doppio conteggio è superata.
- Indizi ATR/RSI e interruttore di regime restano ipotesi da validare fuori campione, non parametri già dimostrati.
- La prima operazione riferita in perdita non è ancora ricostruita nei dettagli: simbolo, PnL, causa e sequenza EventJournal restano non verificati.

## Decisioni utente consolidate: desiderato vs implementato

### Approvato come direzione di progettazione e test PAPER

- PAPER completo e realmente operativo, con possibilità di aperture, perdite virtuali e costi AI ragionevoli quando servono a imparare.
- Test più aperto/aggressivo, includendo strumenti e parametri rilevanti senza restrizioni eccessive.
- Direzione V3 da preparare e validare: scanner su 27 mercati ogni 15 minuti, confronto fra candidati, fino a 10 slot, leva PAPER 15–50× entro i limiti di margine, DeepSeek High con timeout proposto di 90 s, stop dinamico circa 1,2×ATR, target controfattuale 1,8–2 R, RSI contestuale, strategie contrarian, selettività dinamica per esposizione e rischio massimo già autorizzato del 4,3%.
- Interruttore di regime guidato dai risultati Ghost recenti per evitare di prolungare un edge dopo la fine del regime.

Questi valori sono **una direzione approvata per progettazione/test PAPER**, non una prova che siano integrati, installati o attivi. Prima dell’esecuzione servono confronto con configurazione effettiva, piano test/rollback e autorizzazione separata per ogni modifica operativa.

### Implementato/provato prima di questo checkpoint

- Configurazione V2 documentata: capitale virtuale 2.000 USDT, 27 strumenti, 10 slot, rischio 4,3% per posizione e 12% aggregato, leva 15–50×, margine ≤400/55%, uscite indipendenti e Guardians/Risk Manager.
- Protezioni da mantenere: no DCA, nessuno stop sotto i costi minimi, limiti leva/margine, uscite indipendenti, rollback, nessun reset o cancellazione di storico/EventJournal.
- Audit e statistiche sopra sono documentati; non equivalgono a stato live attuale della VPS.

### Preparato ma non eseguito/installato

- Proposta V3 e relativi parametri: autorizzati come direzione PAPER, non verificati nel codice installato né attivati.
- Ricostruzione sola lettura della prima operazione: comando pronto, esecuzione non provata.
- Backup esterno: ramo `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, **non installato**.
- RC84 PR #80: aperta, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.

### Non approvato / fuori perimetro

- LIVE, ordini reali, merge della PR #80, deploy, GitHub Actions, installazione extbackup, modifiche VPS/servizi, reboot/reset, cancellazione storici/EventJournal o spese non giustificate.
- Nessuna decisione PAPER va interpretata come autorizzazione LIVE.

## Servizi, backup e chiavi (senza dati sensibili)

- Stato live dei servizi/VPS **non verificato in questa esecuzione**; valgono solo gli ultimi controlli documentati, con la loro data.
- Copia cifrata locale della chiave `age`: la recente verifica PowerShell sul PC ha prodotto esattamente **`ESITO: VERIFICA OK`** e la chiave pubblica derivata coincide. Questo prova la leggibilità/coerenza della copia cifrata locale sul PC; **non certifica** il backup su VPS né un backup off-host.
- Non sono stati letti o esposti chiavi private, passphrase, token o credenziali.

## Branch, PR e SHA verificati

- `diario` prima di questo checkpoint: `b3b74852887b679769b71f74ffcf80d35f3f9062`, tree `75edfee83063abf2b1e3e17c7a59f946a1ee8a52`.
- RC84 PR #80: open/draft/non merged, head/base come sopra.
- Extbackup: `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, non installato.

## Blocker e prossime attività

1. Ricostruire in sola lettura la prima operazione dall’EventJournal, senza modificare o cancellare dati.
2. Tradurre la direzione V3 approvata in una specifica PAPER verificabile: matrice desiderato/implementato, costi, limiti, stop/target, regime, contrarian, fallback AI, test e rollback.
3. Eseguire replay deterministico e Shadow, separando training, validazione e fuori campione; confrontare V2, V3 e bracci controfattuali con commissioni e slippage.
4. Solo dopo prove e autorizzazione operativa separata, valutare modifiche al codice/installazione. Nessun LIVE.
5. Installare il backup esterno solo con autorizzazione esplicita e verifica reale; fino ad allora resta preparato, non attivo.

## Istruzioni di ripresa per un’altra AI

1. Leggere prima `STATO.md`, questo checkpoint e l’ultima versione Library; verificare SHA/PR invece di fidarsi di riassunti.
2. Trattare la decisione delle 07:26 UTC come approvazione della **direzione di test PAPER**, non come evidenza di implementazione.
3. Non affermare stato live di VPS, servizi, posizioni, spesa o backup senza controllo reale e fonte datata.
4. Preservare storici/EventJournal; nessun reset, merge, deploy, ordine o modifica operativa senza nuova autorizzazione specifica.
5. Se si propone V3, distinguere sempre `desiderato/approvato`, `implementato`, `preparato` e `non approvato`.

