# Checkpoint verificabile SuperBot-Trading — 02/12/2026 15:45 Europe/Rome

> Novità consolidata: durante il collaudo PAPER V3 è comparsa una posizione PEPE/USDT LONG nella dashboard; il proprietario ha segnalato che prezzo corrente, andamento/P&L ed equity non venivano valorizzati e che la perdita V2 restava mescolata ai risultati V3. Una correzione completa e poi revisionata è preparata e testata, ma il comando definitivo non risulta eseguito.

## Esito e perimetro

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, VPS, servizi, strategie, Actions, ordini o configurazioni; nessun merge/deploy. Trading esclusivamente PAPER, storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, i commit/checkpoint dashboard delle 14:34 e 14:42 UTC, RC84 PR #80, extbackup, Library v184 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato e nessun controllo SSH/live indipendente.

## Stato consolidato per la ripresa

- **Obiettivo:** laboratorio PAPER completo e intraprendente che unisce Falco/Toro/Brain in Evolution X, con memoria, adattamento ai regimi, rischio controllato, rollback, dashboard professionale e separazione assoluta dal LIVE.
- **Falco/Hawk e Toro/Bull:** 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore: 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge specifico del regime.
- **Brain/V2 conclusa:** 320 decisioni, 306 analisi, 14 timeout, 286 astensioni native, 20 proposte OPEN, una eseguita; spesa 0,94602 USD, equity 1.913,94, zero posizioni e uscite sane secondo fonte. APTUSDT SHORT circa −86 USD/−1 R, esecuzione corretta ma setup debole.
- **V3:** stage attivo `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`; collaudo PAPER dichiarato attivo 02/12 13:04:52 UTC → 04/12 13:04:52 UTC. Ultima fonte precedente: runner running, uscite sane, sonda 27/27, due setup e un candidato. Questo checkpoint non riconferma live tali servizi.
- **Configurazione V3 implementata:** 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s; continuation/breakout/laterale/contrarian; stop 1,2 ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, pareggio e trailing da 1,5 R; rischio 4,3%/posizione, 12% aggregato, 10 slot; Ghost per setup, Forecast consultivi, radar parziale; leva/margini/Risk Manager/Guardians/uscite e rollback senza reset preservati.
- **Nuova posizione PAPER:** il proprietario riferisce PEPE/USDT LONG visibile nell’app; il checkpoint GitHub delle 14:34 UTC registra 15×, margine 74,37 USD e nozionale stimato circa 1.115,6 USD. È prova della presenza mostrata dalla dashboard, non una lettura indipendente di exchange/VPS né prova del P&L corrente.
- **Difetto dashboard diagnosticato:** la contabilità verificata lascia intenzionalmente `null` la valorizzazione delle posizioni aperte, il publisher era senza rete/prezzi recenti, il riquadro Fusion leggeva l’indicatore della Fusion di ricerca e V2/V3 non erano separati. Risk Manager, uscite e perdita giornaliera sono dichiarati non coinvolti dalla fonte.
- **Correzione dashboard preparata, non installata:** servizio intel pubblica marks freschi; schede posizione con prezzo/P&L netto stimato/rendimento, stop/TP/parziale/pareggio/trailing indicati come stime, separazione V2/V3, equity valorizzata e Fusion operativa. Revisione finale: candela per posizione fresca entro 5 minuti; posizione non valorizzabile rende l’irrealizzato sconosciuto, mai zero; conteggio aperte dal journal.
- **Pacchetto finale dashboard:** stage `529095dce691e191`, commit sorgente `ecc43243`, `transizione.py` `adbb7ea4`; test mirati dashboard 37/37 e transizione 18/18. `COMANDO-DASHBOARD.txt` riavvia soltanto intel e dashboard, non runner/uscite. **Comando non eseguito**; nessuna correzione live provata.
- **Budget:** tetto collaudo documentato 3,00 USD. Aumento a 3,50 USD autorizzato e preparato su ramo V3 @ `d73783726633567085fd3dc0a7fbe5e13bc1c5a9`, test 226/226, ma `budget-v3-oggi` continua a non risultare eseguito.
- **RC84 PR #80:** open/draft/non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Extbackup:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** verifica PC con output esatto `ESITO: VERIFICA OK` e chiave pubblica derivata coincidente; certifica soltanto la copia cifrata locale, non il backup VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** V3 PAPER avviata secondo fonte; posizione PEPE mostrata; difetto dashboard diagnosticato; correzione sviluppata/revisionata/testata; checkpoint sorgente GitHub `74272b33f23863b0c09869ea77fb94e44de5d310`.
- **Preparato/non eseguito:** `dashboard-v3`/`COMANDO-DASHBOARD.txt`, ricostruzione journal della posizione, `budget-v3-oggi`, extbackup.
- **Non verificato live:** P&L/equity/prezzo PEPE, stato corrente runner/uscite/intel/dashboard, esecuzione budget, risoluzione Telegram/E8, installazione correzione.
- **Non approvato:** LIVE, merge RC84, deploy/Actions, reboot/reset, installazione extbackup, ordini reali, cancellazioni di storico/EventJournal o spese ulteriori non autorizzate.

## Blocker, prossime attività e ripresa

1. Non usare la dashboard attuale per affermare P&L/equity della posizione; i dati mancanti non valgono zero.
2. Solo con autorizzazione operativa separata, eseguire il comando dashboard già preparato; poi verificare read-only freschezza marks/candele, separazione V2/V3, P&L/equity/Fusion e invarianti PID runner/uscite.
3. Ricostruire `v3_entry` e `paper_open` in sola lettura; verificare budget 3,50 e E8/Telegram senza assumere esiti.
4. Per riprendere: leggere `STATO.md`, questo checkpoint, i checkpoint sorgente dashboard 14:34/14:42 UTC e il checkpoint V3 attivo 14:43 Europe/Rome. Preservare PAPER, EventJournal, rollback e distinzione tra dato utente, fonte GitHub e controllo live.

## Riscontro copie al momento della preparazione

- GitHub prima della scrittura: `diario` @ `74272b33f23863b0c09869ea77fb94e44de5d310`; i due checkpoint dashboard non erano indicizzati in `STATO.md`.
- Library: file stabile `libfile_754adf32b63881919d64ef3bc26b222a`, ancora v184; mancano le sezioni 12:46, 13:45, 14:43 e questa 15:45 finché il recupero non riesce.

