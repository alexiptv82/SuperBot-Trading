# SuperBot Remote Ops 1.0.0 — operazioni autorizzate da Telegram, sviluppo isolato — 03/12/2026 15:25 Europe/Rome (Claude)

> Nulla installato, permessi della VPS invariati, V3 e EVX non toccati, nessuna spesa API. Ramo separato `x2/remote-ops` di Evolution-X @ `39d5e36ff56b1539a31b1a4b400de6528432cec8` (base `main` `903aca25`, che resta invariato). La X2 non dipende da questo lavoro.

## Verifica della situazione reale
L'agente ha solo righe sudo esatte di lettura (`superbot-evx-ops stato`, comandi elencati di `superbot-ops`): non può installare nulla. La proposta Remote Ops del 02/12 non era mai stata sviluppata. Ogni installazione richiedeva il proprietario in Termius.

## Decisione del proprietario
Opzione B: Remote Ops completo con autorizzazione via Telegram, infrastruttura definitiva e indipendente dall'assistente (identità separate e revocabili per Claude, ChatGPT, Codex). Letture automatiche; modifiche solo con approvazione; autorizzazioni legate all'operazione e all'impronta, monouso, a scadenza; nessun comando arbitrario; registro di ogni intervento; verifiche preventive e ripristino; credenziali protette; LIVE esclusivamente manuale. Nessuna spesa API autorizzata in anticipo. Se non pronto in tempo, le ultime operazioni del primo collaudo si fanno a mano.

## Realizzato (`remote-ops/`)
- **Strumento di root** `superbot-remote-ops`: letture fisse (`stato`, `salute`, `richieste`, `audit`, `log <gruppo> <finestra>`, segreti nascosti); `richiedi` legge la casella dell'agente senza collegamenti, valida contro un **catalogo chiuso** (prova, Ghost, transizione con comandi elencati, riavvio di servizi non critici), **congela** richiesta e file in una cartella di root e calcola l'impronta del piano.
- **Approver** (utente senza privilegi, unico a leggere il token): solo il proprietario abbinato in chat privata; Approva/Rifiuta; **seconda conferma** per `collaudo-x2` (spesa) e per i ritorni; `/stato`, `/sospendi`, `/riprendi`, `/revoca <agente>`.
- **Esecutore**: riverifica impronta, scadenza, conferme, autore della decisione, agente non revocato, memoria, disco, nessuna procedura in corso; esegue in un'unità systemd transitoria (priorità bassa, tetto di memoria) che rende in sola lettura Remote Ops, sudo e registro e nasconde il token; controlla che EVX resti PAPER; esito su Telegram. Monouso: lo stato passa a «in esecuzione» prima di partire.
- **Audit** a catena in `/var/log/superbot-remote-ops/audit.jsonl`.
- **Installazione unica**: token letto in modo nascosto, abbinamento con codice, regola sudo validata da `visudo` (41 comandi esatti, regole esistenti invariate), prova completa (lettura come Claude, richiesta «prova» approvata dal telefono). Disinstallazione con un comando.
- **Mai dal canale**: LIVE e chiavi di exchange, credenziali, modifiche a Remote Ops, riavvio di runner e uscite, comandi liberi, cancellazioni.

## Prove
31 verdi (catena completa con Telegram simulato; decisioni da utenti, chat o gruppi non abbinati; decisione dopo la scadenza e riutilizzo; doppia conferma; autorizzazioni falsificate per impronta, conferme, autore, canale e permessi; catalogo; casella con collegamenti, collegamenti fisici, file alterati o troppo grandi, cartella scrivibile da altri; limiti di frequenza; sospensione e revoca anche di operazioni già approvate; controlli di memoria, disco e procedure in corso; avviso PAPER; sandbox dell'esecutore; segreti nei log; catena di audit). Regola sudo e unità validate con `visudo` e `systemd-analyze`.

## Pacchetto (nessun comando eseguito)
`rilascio-remote-ops/remote-ops-1.0.0.tar.gz`, SHA-256 `662e788a62919217223e7eb974b1974eae9e5d6927e4069c95a42dbfefef77cb`, comando in `COMANDO-REMOTE-OPS.txt`, guida al bot in `LEGGIMI.md`. Casella di Claude preparata con la richiesta «prova» per il collaudo dell'installazione.

## Rischio residuo dichiarato
Approvare un pacchetto significa approvare codice che gira come root (come già oggi per transizione e Ghost lanciati a mano): la sandbox protegge Remote Ops e il token ma un codice ostile approvato potrebbe aggirarla. Garanzie: impronta esatta, pacchetto sul ramo ufficiale, approvazione del proprietario, doppia conferma per spesa e ritorni, sospensione immediata.

## Per ChatGPT
Rivedere `remote-ops/rops.py` (`request`, `approval_valid`, `_execute_one`, `Runner.transient`), `remote-ops/approver.py` (`decide`) e `remote-ops/install.py`. In futuro ChatGPT o Codex avranno un proprio utente Unix registrato con `sudo superbot-remote-ops agente aggiungi <utente> <nome>`.

## Serve dal proprietario
1. Creare il bot dedicato (LEGGIMI §1). 2. Eseguire `COMANDO-REMOTE-OPS.txt` in Termius (unico intervento). Poi Ghost, `x2` e `collaudo-x2` potranno essere richiesti dall'agente e approvati dal telefono.
