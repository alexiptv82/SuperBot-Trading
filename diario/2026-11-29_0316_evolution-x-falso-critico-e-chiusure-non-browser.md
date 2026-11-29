# Evolution X: falso CRITICO corretto alla radice, chiusure protette da client non browser (29/11/2026 03:16 Europe/Rome)

Autore: Claude Code. Riguarda **Evolution X**, il progetto separato. Il Brain originale non è stato toccato.

## Autorizzazioni del proprietario (29/11)

**Autorizzati:**
- push del ramo `claude/evx-connettore-app-20261129`, senza merge;
- correzione del falso CRITICO;
- verifica e rafforzamento contro chiusure da app o processi non browser;
- comandi Termux per passare dalla V1 alla V2;
- test di regressione e diario.

**NON autorizzati:** deploy dell'interfaccia, merge, modifiche operative sulla VPS, trading.

## Eseguito

- **Push del ramo** `claude/evx-connettore-app-20261129` @ `9bccad68034b3397b5e32d9267e976b8701fd4d9`: nuovo ramo, nessun merge, nessun deploy.
- **Stato EVX** alle 02:16 UTC:
  - ATTENZIONE, per il solo allarme di prova Telegram, previsto;
  - pausa True, budget AI non autorizzato, spesa 0;
  - PAPER, 0 posizioni.

## 1. Falso CRITICO «uscite indipendenti NON sane»: causa e correzione

**Causa.** `exit_service_health` rifiuta giustamente un heartbeat «dal futuro» (`ts_ms > now_ms`). I chiamanti però passavano un `now_ms` preso **prima** di leggere l'heartbeat: il collector di `stato` prende l'ora, poi verifica il journal, e solo dopo legge l'heartbeat. Così un heartbeat appena scritto dal servizio sano risultava «dal futuro» di circa 1 s. È una condizione di gara, non un guasto.

**Correzione.** È in una patch per lo stage EVX installato, non ancora installata.
- `clock_ms` facoltativo: il riferimento è `max(now_ms, orologio letto dopo l'heartbeat)`.
- **Nessuna tolleranza allargata:**
  - un heartbeat davvero dal futuro resta UNHEALTHY;
  - le età si misurano da un istante più tardo, quindi il controllo è più severo;
  - un orologio guasto dà UNVERIFIABLE.
- Senza `clock_ms` il comportamento è identico a prima, compresi i runner.
- **Chiamanti aggiornati:** snapshot (`stato` e dashboard), publisher, observer, dead-man e collector. Il collector resta compatibile con lo stage di oggi; ne va aggiornata l'impronta fissata in `superbot-evx-ops`.

**Prove con il vero `ExitService`** (14 test):
- la gara è riprodotta, e con la correzione la salute è HEALTHY;
- con il servizio **fermo**, `stato` dà ancora **CRITICO**;
- con heartbeat scaduto o davvero dal futuro, ancora rifiutato;
- il dead-man fa ancora scattare l'allarme dopo 2 controlli negativi;
- sul codice originale i 14 test falliscono tutti.

## 2. Chiusure da app Android o processi non browser

**Verifica.** Origin e Sec-Fetch-Site si falsificano fuori dal browser. Le strade d'attacco erano due:
- **A. App → connettore locale.** La lettura della pagina e la chiusura erano possibili con header inventati.
- **B. App → dashboard, direttamente attraverso la VPN Tailscale del telefono.** La dashboard accettava una POST senza Origin con un token valido.

**Connettore V2.1** (versione `2026-11-29.4`, ZIP privato, sha256 `ef77c375c6bcfff70cbf8ab4700acf917187c1393d57ce2ee0c4b5ed19b7e07b`):
- **Abbinamento del browser.** Un codice monouso da 128 bit, valido 120 s, porta a un cookie HttpOnly e SameSite=Lax. Senza cookie il connettore risponde 401 e non mostra né chiude nulla: la **strada A è chiusa**.
- **Chiave di chiusura.** Viene inviata solo con la POST /close autorizzata.
- I segreti sono nella memoria privata di Termux, con permessi 0600.
- Prove:

| Prova | Esito |
|---|---|
| Test automatici | 27/27 |
| Mutazioni colte | 10/10 |
| Supervisore, abbinamento reale verso la dashboard vera e cookie ancora valido dopo il riavvio simulato | 10/10 |
| Aggiornamento V1 → V2 | 3/3 |

**Patch della dashboard**, non installata:
- con l'impronta della chiave configurata, `/close` senza la chiave giusta è rifiutata **prima** del token, che non viene consumato;
- un file di configurazione non valido rifiuta ogni chiusura;
- restano token monouso, conferma, posizione aperta e origine;
- test 11/11, mutazioni 2/2.
- **La strada B si chiude solo installando questa patch sulla VPS.** Serve un'autorizzazione separata.

## Regressione

**Suite completa:** stage EVX più test V3 del backend, 5462 test.

| Esito | Numero |
|---|---|
| Passati | 5422 |
| Saltati | 28 |
| Falliti | 23 |

- I 23 fallimenti sono **identici sul codice originale**: dipendono dall'ambiente di prova (percorsi temporanei, file che devono appartenere a root, modulo `desk` presente solo in produzione).
- Test nuovi eseguiti a parte: 27/27.
- Patch: 14 file, sha256 `0408b8f6806b5b934f6a7a83e402587033110078e51e2747fc187193c4783c1c`. È conservata fuori dal repository pubblico perché riguarda il repository privato EVX.

## Termux:Boot

Termux e Termux:Boot devono venire dalla stessa fonte; la fonte si vede con `echo $TERMUX_APK_RELEASE`.

| Fonte | Termux:Boot |
|---|---|
| F-Droid | add-on F-Droid `com.termux.boot` |
| Google Play | integrato nell'app da ottobre 2024 |
| GitHub | progetto ufficiale `termux/termux-boot` |

## Prossimi passi, in ordine voluto dal proprietario

1. Sul telefono: installare la V2.1, impostare l'avvio automatico, **riavviare** e aprire `127.0.0.1:8765` direttamente.
2. Poi, previa autorizzazione: pubblicare l'interfaccia (`web-evx-menu-9bccad68`) e collaudare la voce Evolution X del menu.
3. Da autorizzare e pianificare: installare la patch EVX. **Ostacolo:** `evx_install.py` chiede 1500 MiB liberi, oggi ce ne sono circa 1300. Bisogna aggiornare anche `superbot-evx-ops` e `KNOWN_STAGES` e scrivere l'impronta della chiave di chiusura.

Nessuna modifica a VPS, nginx, Funnel, Brain originale, credenziali, pausa o budget AI.
