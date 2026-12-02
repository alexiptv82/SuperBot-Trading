# SuperBot Remote Ops — estensione operativa (proposta del 02/12/2026)

Stato: **PROPOSTA, nulla installato, permessi della VPS invariati.** Si applica solo dopo l'approvazione del proprietario,
con un unico comando iniziale in Termius.

## 1. Situazione attuale

| Oggi | Limite |
|---|---|
| `sudo -n superbot-evx-ops stato` (regola sudo esatta, strumento di root, lettura in sandbox) | unico comando EVX autonomo; nessun log, nessun journal, nessuna diagnosi mirata |
| `superbot-ops` (vecchi bot RC1/Falco/Scalp): elenco chiuso di comandi sudo esatti | non riguarda Evolution X |
| Installazioni, budget, diagnosi profonde: `sudo ... transizione.py <comando>` lanciato dal proprietario | ogni passo richiede Termius, copia/incolla e spesso screenshot |

Il modello di sicurezza già approvato resta la base: **strumenti di root con impronta SHA-256, regole sudo esatte
(senza argomenti liberi), lettura dei dati come `superbot-evx-brain` in sandbox systemd in sola lettura, senza rete**.

## 2. Principi

1. **Nessun root illimitato, nessun sudo generico, nessun codice arbitrario con privilegi.** Claude può invocare solo
   righe sudo esatte; ogni azione è una voce di un catalogo chiuso scritto e firmato (impronta) da root.
2. **Il canale non può modificare se stesso.** Strumenti di Remote Ops, catalogo, regole sudo, unità systemd,
   installer EVX (`evolution-x/install/`), credenziali: modificabili solo dal proprietario in Termius.
3. **Lettura autonoma, scrittura autorizzata.** Diagnosi, log, journal e rapporti: senza approvazione. Riavvii,
   installazioni, rollback, backup e budget: solo con un'**autorizzazione del proprietario verificata dal sistema**,
   legata all'esatto contenuto dell'operazione, monouso e a scadenza.
4. **Il collaudo PAPER non si tocca per caso.** Un solo lavoro alla volta, priorità minima di CPU/IO, tetto di
   memoria, rifiuto se la RAM libera è sotto soglia (incidente del 29/11); runner e uscite mai riavviati da
   un'azione che non lo dichiara esplicitamente nel messaggio di approvazione.

## 3. Architettura

```
 Claude (superbot-agent)                       root                                    proprietario
 ───────────────────────                       ────                                    ────────────
 sudo -n superbot-evx-ops <lettura>  ───►  strumento di root ──► sandbox sola lettura ──► rapporto JSON
 sudo -n superbot-evx-ops richiedi   ───►  legge la richiesta dalla casella di Claude,
                                           copia e congela i file in /var/lib/superbot-evx-ops/
                                           calcola l'impronta del piano, invia Telegram  ─────►  [Approva] [Rifiuta]
                                                                                                     │
                                           superbot-evx-approver (utente dedicato, solo rete) ◄─────┘
                                           scrive il record di approvazione (impronta, id Telegram)
                                           ▼
                                           superbot-evx-ops-esegui (root, avviato da .path)
                                           riverifica tutto, esegue la procedura del catalogo
                                           come unità transitoria, verifica l'esito, Telegram  ─────►  esito
 sudo -n superbot-evx-ops richieste  ◄───  stato ed esito di ogni richiesta + registro di audit
```

### 3.1 Livello 0 — Sola lettura, autonoma (righe sudo esatte)

| Comando | Contenuto |
|---|---|
| `stato` | rapporto operativo esistente (invariato) |
| `salute` | servizi EVX (PID, riavvii, StatusText), battito di uscite e runner, registro avvisi observer, dead-man, RAM/CPU/disco |
| `diagnosi` | posizioni aperte e chiuse del collaudo: regole d'uscita fotografate (versione, TP, parziale, pareggio, trailing), spostamenti dello stop, schede V3, Guardian, budget AI (lo script di oggi, reso permanente) |
| `log <gruppo> <finestra>` | journal di sistema; gruppi fissi (`uscite`, `runner`, `observer`, `intel`, `dashboard`, `forecast`, `deadman`, `allarmi`, `transizioni`, `remote-ops`); finestre fisse (`15m`, `1h`, `6h`, `24h`); righe massime e redazione di token/chiavi |
| `journal <vista>` | viste fisse dell'EventJournal in sola lettura: `eventi-24h`, `decisioni`, `posizioni`, `strategia`, `budget` |
| `esiti` | esito pubblico delle procedure e registro dell'ultima transizione |
| `rapporto` | rapporto operativo giornaliero (Markdown) pronto per diario e proprietario |
| `richieste` | richieste di autorizzazione: stato, approvazione, esito, registro di audit |

Ogni combinazione gruppo/finestra e vista è una **riga sudo esatta** generata dall'installazione (circa 60 righe):
nessun carattere jolly. Le letture del run avvengono come `superbot-evx-brain` in sandbox (filesystem in sola
lettura, niente rete, niente capability, credenziali nascoste), come per `stato`. I log sono letti da root solo per
le unità elencate e filtrati prima di uscire.

### 3.2 Livello 1 — Richiesta di autorizzazione

`sudo -n superbot-evx-ops richiedi` (senza argomenti) legge **un solo file** `~/evx-ops-casella/richiesta.json`
(apertura senza seguire link, proprietario `superbot-agent`, file regolare, ≤ 64 KiB, schema rigido) e gli eventuali
file del pacchetto nella stessa cartella. Root:

1. valida l'azione contro il catalogo (sezione 4) e i parametri contro i loro limiti;
2. **copia e congela** i file in `/var/lib/superbot-evx-ops/richieste/<id>/` (root, 0700): dopo l'approvazione
   Claude non può più cambiarli;
3. calcola l'**impronta del piano** = SHA-256 di (azione, parametri, impronte dei file, effetti dichiarati, scadenza);
4. invia al proprietario un messaggio Telegram generato da root (non da Claude) con: azione, effetti
   (cosa si riavvia e cosa **non** si riavvia), impronte abbreviate, scadenza, nota di Claude (max 200 caratteri,
   etichettata come tale) e i pulsanti **Approva** / **Rifiuta**.

### 3.3 Autorizzazione verificabile

- **Bot Telegram dedicato alle approvazioni** (consigliato): un servizio `superbot-evx-approver` con utente proprio,
  senza accesso al run né a root, solo rete in uscita, token caricato come credenziale systemd leggibile solo da lui.
- Accetta solo `callback_query` del **proprio proprietario** (id utente e id chat registrati all'installazione con un
  codice di abbinamento mostrato in Termius) e solo se il dato del pulsante contiene l'id e l'impronta della richiesta.
- Scrive il record di approvazione (id richiesta, impronta completa, id utente, id aggiornamento Telegram, ora) in una
  cartella dove solo lui può scrivere; modifica il messaggio in «Approvata alle hh:mm».
- L'esecutore accetta il record solo se: proprietario del file = utente approver, impronta identica al piano
  congelato, entro la scadenza (15 minuti), richiesta ancora in attesa, mai usata prima.
- **Claude non può falsificarla**: non legge il token, non scrive nella cartella delle approvazioni né in quella delle
  richieste, non avvia l'esecutore, non modifica il catalogo.
- **Riserva senza Telegram**: `sudo superbot-evx-autorizza <id>` in Termius (sudo del proprietario con password).

### 3.4 Livello 2 — Esecuzione e verifica

L'esecutore (root) parte da solo al momento dell'approvazione (unità `.path`):

- un solo lavoro alla volta (lock), RAM libera ≥ soglia, nessuna procedura di transizione in corso;
- esegue la procedura del catalogo in un'unità systemd transitoria (Nice 10, IO idle, tetto di memoria) usando
  **solo codice di root con impronta** (procedure già collaudate di `transizione.py`, rese generiche);
- verifica l'esito con i controlli già usati (PID di runner e uscite invariati se non dichiarati, salute uscite,
  versione, servizi attivi), con ritorno automatico allo stato precedente se la verifica fallisce;
- scrive l'esito, invia Telegram al proprietario, aggiunge al registro di audit.

**Registro di audit**: `/var/log/superbot-evx-ops/audit.jsonl`, solo in aggiunta, ogni riga con l'impronta della
precedente (catena). Ogni richiesta, approvazione, rifiuto, scadenza, esecuzione ed esito. Leggibile da Claude.

## 4. Catalogo iniziale delle azioni autorizzabili

| Azione | Parametri | Effetti dichiarati | Vincoli |
|---|---|---|---|
| `aggiorna-evx` | patch Git + messaggio del commit | nuovo stage, cambio atomico, riavvio solo dei servizi toccati dai file cambiati (tabella di root) | file ammessi: codice applicativo `evolution-x/*.py`, `backend/v3/**/*.py`, test; **rifiutati** `evolution-x/install/`, unità, ops, sudo, credenziali; applicata solo sulla sorgente installata attuale; runner/uscite solo se dichiarato (vedi sotto) |
| `rollback-evx` | nessuno | ritorno allo stage precedente noto | come il `rollback-evx` collaudato |
| `riavvia` | `intel`, `dashboard`, `forecast`, `observer`, `close-bridge` | riavvio della sola unità | PID di runner e uscite verificati invariati |
| `riavvia-critico` | `runner`, `uscite` | riavvio di runner o uscite | messaggio in rosso, **doppia conferma**; rifiutato se una procedura è in corso |
| `budget-ai` | importo totale e/o giornaliero | variazione del budget del collaudo | mai oltre il **tetto fissato dal proprietario all'installazione**; oltre il tetto solo Termius |
| `backup-ora` | nessuno | backup completo verificato | rifiutato con RAM sotto soglia |
| `prova` | nessuno | nessun effetto | collaudo della catena di autorizzazione |

**Sempre esclusi (solo Termius):** modalità LIVE e chiavi di exchange, credenziali, modifica di Remote Ops stesso
(strumenti, catalogo, sudo, unità, installer), cancellazioni di dati, ripristino di backup sopra il run attivo,
reset del run, avvio/chiusura dei collaudi, qualunque comando libero.

## 5. Comando unico di installazione (da preparare dopo l'approvazione)

Un solo comando in Termius, con impronte verificate come nei comandi precedenti:

1. verifica `SHA256SUMS` del pacchetto; crea l'utente `superbot-evx-approver` e le cartelle di stato (root 0700);
2. installa strumenti e catalogo in `/usr/local/lib/superbot-evx-ops/` (root, 0755/0644, impronte fissate);
3. scrive la regola sudo in un file temporaneo, la valida con `visudo -cf` e solo allora la installa in
   `/etc/sudoers.d/` (sostituisce l'unica riga EVX attuale; le regole `superbot-ops` restano invariate);
4. chiede **in Termius** il token del bot dedicato (lettura nascosta: Claude non lo vede mai) e lo salva come
   credenziale systemd; mostra un codice di abbinamento da inviare al bot dal proprio Telegram;
5. installa e avvia approver ed esecutore (non tocca nessun servizio EVX);
6. collaudo automatico: comandi di lettura come `superbot-agent`, una richiesta `prova` che il proprietario approva
   dal telefono, controllo dell'audit; esito riassunto a schermo e su Telegram.

Revoca completa con un comando (`sudo superbot-evx-remote-ops revoca`): toglie la regola sudo, ferma approver ed
esecutore, conserva il registro di audit.

## 6. Cosa resta in Termius

Solo: questa installazione, eventuali modifiche future di Remote Ops stesso, la riserva di autorizzazione quando
Telegram non è disponibile, e le operazioni escluse dal catalogo.

## 7. Rischi residui e mitigazioni

| Rischio | Mitigazione |
|---|---|
| Account Telegram del proprietario compromesso | verifica in due passaggi su Telegram; tetto di budget; azioni critiche con doppia conferma; LIVE escluso |
| Servizio approver compromesso (rete) | non è root, non esegue nulla; può solo approvare richieste già create da root con impronta esatta |
| Patch applicativa dannosa approvata per errore | il codice gira come utenti EVX in sandbox, solo PAPER; installer ed esecuzione di root esclusi; rollback automatico/autorizzabile; il messaggio mostra i file toccati |
| Carico sul collaudo | un lavoro alla volta, Nice/IO idle, tetto di memoria, soglia di RAM |
| Bot condiviso con altri processi | bot dedicato: nessun conflitto con il vecchio backend che legge gli aggiornamenti del proprio bot |

## 8. Sviluppo e collaudo (dopo l'approvazione)

Codice nel laboratorio isolato, nessun effetto sulla VPS fino al comando di installazione. Test mirati: approvazione
falsa (utente diverso, impronta diversa, scaduta, riutilizzata, file non dell'approver), casella con link simbolici o
file enormi, azioni o parametri fuori catalogo, patch con file vietati, budget oltre il tetto, due lavori in
parallelo, RAM sotto soglia, Telegram simulato, verifica e rollback automatico, catena di audit. Test leggeri via
`superbot-lab`, nessuna regressione pesante con il collaudo in corso.
