# Checkpoint verificabile SuperBot-Trading — 02/12/2026 11:46 Europe/Rome

## Esito e perimetro

Checkpoint di sola documentazione. È emersa una novità verificata su GitHub: Evolution X V3 non è più soltanto una proposta; esiste un rilascio unico preparato e provato in laboratorio, con comandi di installazione, collaudo e rollback. **Non risulta installato o attivato sulla VPS.**

Nelle conversazioni recenti accessibili il proprietario chiede inoltre di abbreviare il percorso e, se tecnicamente possibile, avviare le 48 ore V3 PAPER già in giornata. Riferisce che non ci sono posizioni aperte. Questa è una priorità/affermazione utente: non equivale ad autorizzazione operativa né a verifica live di posizioni, servizi o VPS.

Nessuna modifica a codice operativo, VPS, servizi, strategie installate, Actions, ordini o configurazioni è stata eseguita da questo checkpoint; nessun merge/deploy. PAPER esclusivo, storici ed EventJournal preservati. Nessun segreto letto o pubblicato.

## Obiettivo e portafogli PAPER

- Obiettivo: laboratorio PAPER completo, intraprendente, verificabile e capace di imparare, combinando mentalità Falco/Toro/Brain con gli strumenti Evolution X, senza passaggio implicito al LIVE.
- **Falco/Hawk + Toro/Bull:** le 93 golden sono 93 posizioni, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge specifico del regime, non stabile.
- **Brain:** Brain V3 storico 98 operazioni, lordo +658 USDT, commissioni 857, netto −199; non coincide con le 93 golden. Audit V2 corretto: 67 decisioni = 57 astensioni native + 5 OPEN rifiutate + 5 `ai_unavailable`.
- Prima posizione riferita in perdita: simbolo/PnL/causa e sequenza EventJournal ancora da ricostruire.

## V3 desiderata, implementata nel rilascio e non installata

### Decisione/desiderato

- PAPER completo e meno frenato; perdite virtuali e costi AI ragionevoli/giustificati accettabili.
- Priorità nuova: valutare un avvio V3 in giornata invece di attendere automaticamente la fine V2, ma solo se i gate tecnici sono verificati.
- Nessuna autorizzazione LIVE; rischio massimo invariato.

### Implementato e preparato su GitHub

- Ramo `claude/evx-collaudo-riparti-20261201` @ `295e37811b98e4d1e38323c1a5db80cf7b0a4fe1`.
- Rilascio logico `00d4e6ccffb5fd0263c943161f5fc253fa045f1e`; stage preparato `519391a8a4aca979`; `transizione.py` sha256 `8bcd2ea2def749585af0fbf5491ee8421dcecf886f8a1d76d53afea4138722f8`.
- Pacchetto documentato in `rilascio/evolution-x/transizione-fusion-20261129/`, con `v3/`, `V3-20261202.md` e `COMANDO-V3.txt`.
- Strategia V3 registrata come versione Live Evolution figlia di V2; rollback a V2 senza reset e senza cancellare journal/storico.
- Scanner deterministico 27 mercati/15 min: continuazione SHORT/LONG, breakout con volume, rientro laterale, contrarian funding.
- DeepSeek sui migliori candidati, massimo 6 per giro, scheda/classifica, timeout 90 s; recupero pacing a portafoglio vuoto.
- Stop 1,2×ATR 1h oltre struttura e mai sotto i costi; target 1,8–2 R; parziale 35% a 1 R, pareggio e trailing da 1,5 R.
- Selettività per esposizione: soglie 0,55/0,62/0,70 e rischio 1/0,75/0,5; Claude obbligatorio oltre 2/3 del tetto. Se Claude non è raggiungibile, rischio dimezzato salvo veto obbligatorio ad alta esposizione.
- LONG contro trend solo come inversione/contrarian a rischio dimezzato; RSI/volatilità correggono il punteggio ma non sono divieti.
- Ghost per setup, Forecast consultivi, radar parziale ammesso nel lotto Shadow.
- Rischio, leva, margini, capitale, Risk Manager, Profit/Credit Guardian, budget AI, mercati e uscite indipendenti dichiarati invariati rispetto al V2.

### Non eseguito

- Nessuna installazione V3, attivazione, collaudo-v3, spesa AI, riavvio o modifica VPS provata in questo checkpoint.
- Il checkpoint sorgente dichiara il V2 invariato fino al 03/12 15:19:20 UTC; lo stato live non è stato ricontrollato qui.
- L’assenza di posizioni è riferita dall’utente, non certificata tecnicamente.

## E8 / Telegram: diagnosi e correzione preparata

- Lettura systemd documentata nel checkpoint sorgente: observer `NRestarts=2`, ultimo avvio 01/12 20:57 UTC; uscite e runner non risultavano riavviati; nessun nuovo riavvio observer quella mattina.
- Cause individuate: buco observer/poll lento trattato subito come CRITICO; Telegram nel poll potenzialmente oltre watchdog 30 s; heartbeat uscite datato a inizio lavoro lungo 8–12 s, capace di superare 15 s mentre il servizio lavorava; monitor di rete fallito degradato fino al minuto successivo.
- Correzione preparata nella V3: heartbeat/comandi a fine lavoro, buco observer non interpretato come guasto, timeout Telegram, tolleranza 25 s con proprietario vivo in ripresa (5 s se assente), retry monitor nello stesso minuto. Dead-man indipendente e regole aperture non allentate.
- Queste correzioni sono provate in laboratorio ma non installate; non dichiarare risolti gli avvisi correnti finché non viene verificato il comportamento dopo installazione autorizzata.

## Prove con fonte

Fonte: checkpoint GitHub `diario/2026-12-02_1007_evolution-x-v3-rilascio-preparato.md` e ramo V3 sopra indicato.

- `transizione.py`: 205/205; 12 test nuovi per installazione/sonda/attivazione V3, rifiuti fail-safe, collaudo, rollback e finestra 15 minuti.
- Suite EVX: 1.392 test passati; runtime PAPER V2 28/28, runtime V3 2/2, sonda pre-avvio 8/8, installazione 14/14.
- Restano 6 fallimenti dichiarati preesistenti e ambientali, legati a file root, strumenti installati e presenza/assenza dell’autorizzazione V2 sulla macchina di test.
- Backend moduli toccati: 1.508/1.508.
- Laboratorio senza rete e senza spesa.

## Branch, PR, backup e chiavi

- `diario` prima di questo checkpoint: `75fb41706b97d0bc0aa12dd2a764c00c691aa676`, tree `5c076a274c5f33cf7be4518bc03e8b531174c1fa`; `STATO.md` blob `bcda289c629ce0b8a96987856ddf9e3325c77750`.
- RC84 PR #80: open/draft/non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Extbackup: `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- Verifica `age` sul PC: output esatto `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova solo la copia cifrata locale PC, non certifica backup VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** codice e pacchetto V3 su GitHub, test di laboratorio, diagnosi E8, decisione di cercare un avvio più rapido.
- **Preparato/non installato:** comandi `v3`, `collaudo-v3`, rollback/riattivazione, correzioni E8, stage V3, extbackup.
- **Non verificato:** zero posizioni live, stato VPS/servizi corrente, avvio V3, spesa, risoluzione Telegram.
- **Non approvato/fuori perimetro:** LIVE, merge RC84, deploy/Actions, installazione extbackup, ordini reali, reset/cancellazione storico o spese non autorizzate.

## Blocker e prossime attività

1. Per anticipare in sicurezza: controllo read-only di posizioni aperte, salute uscite/runner/observer, V2 in corso, budget e journal; senza questi dati non trasformare la richiesta in avvio.
2. Se i gate sono verdi e arriva autorizzazione operativa separata: `v3` installa/sonda/attiva restando in pausa; poi autorizzazione spesa e `collaudo-v3`, tetto V2 documentato 3,00 USD/48 h.
3. Verificare dopo installazione autorizzata che gli avvisi Telegram siano realmente risolti, senza silenziarli.
4. Ricostruire la prima operazione con `COMANDO-RICOSTRUZIONE.txt` in sola lettura.
5. Preservare storico/EventJournal e rollback V2; nessun LIVE.

## Istruzioni di ripresa

Leggere `STATO.md`, il checkpoint sorgente delle 10:07 UTC, questo checkpoint e Library v184 o successiva. V3 è **preparata e testata**, non installata. La richiesta di accelerare non è un via libera operativo; “zero posizioni” è un’affermazione utente finché non verificata. Prima di ogni avvio controllare gate read-only e richiedere autorizzazione specifica. Non confondere diagnosi E8/correzione in pacchetto con risoluzione in produzione.

