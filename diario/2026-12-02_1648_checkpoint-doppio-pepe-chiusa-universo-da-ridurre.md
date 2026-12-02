# Checkpoint verificabile SuperBot-Trading — 02/12/2026 16:48 Europe/Rome

> Novità consolidata: PEPE/USDT PAPER V3 risulta chiusa allo stop alle 15:20 UTC con −19,73 USDT. Il journal documenta tre aperture V3 (PEPE, BTC, HYPE), tutte con rischio dimezzato perché Claude non rispondeva. Il proprietario chiede ora di escludere meme coin come PEPE e ridurre i 27 strumenti a circa dieci mercati scelti dai profitti storici di Falco/Toro/Brain; è una decisione di indirizzo da analizzare, non una modifica già implementata.

## Esito e perimetro

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, VPS, servizi, strategie, GitHub Actions, ordini o configurazioni; nessun merge/deploy. Trading esclusivamente PAPER, storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, commit sorgente delle 15:31 UTC, RC84 PR #80, extbackup, Library v185 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato e nessun controllo SSH/live indipendente.

## Stato consolidato per la ripresa

- **Obiettivo:** laboratorio PAPER completo e intraprendente che unisce Falco/Toro/Brain in Evolution X, con memoria, adattamento ai regimi, rischio controllato, rollback, telemetria professionale e separazione assoluta dal LIVE.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot, Toro/Bull 1.000 USDT/3 slot, Brain 2.000 USDT/10 slot. Oggi Evolution X opera come laboratorio unificato PAPER; non confondere i risultati storici separati con il capitale corrente.
- **Falco/Hawk + Toro/Bull:** 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore: 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge specifico del regime.
- **Brain/V2 conclusa:** 320 decisioni, 306 analisi, 14 timeout, 286 astensioni native, 20 proposte OPEN, una eseguita; spesa 0,94602 USD, equity 1.913,94, zero posizioni e uscite sane secondo fonte. APTUSDT SHORT circa −86 USD/−1 R.
- **V3 installata/attiva secondo fonte:** stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`; collaudo PAPER dichiarato 02/12 13:04:52 UTC → 04/12 13:04:52 UTC. Questo checkpoint non riconferma live runner/uscite.
- **Configurazione implementata prima della nuova decisione:** 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s; continuation/breakout/laterale/contrarian; stop 1,2 ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, pareggio a 1 R, trailing da 1,5 R/0,8 R; rischio 4,3%/posizione, 12% aggregato, 10 slot; Ghost per setup, Forecast consultivi e radar parziale.
- **Tre aperture V3:** PEPE, BTC e HYPE risultano nel journal con regole V3. Il valore 3,5 R apparso su Telegram è diagnosticato come errore di notifica che legge il TP base della run; la regola V3 documentata è TP 2 R.
- **PEPE chiusa:** stop alle 15:20 UTC, P&L −19,73 USDT. È fonte GitHub derivata dal journal, non lettura indipendente di exchange/VPS. Stato successivo di BTC/HYPE non verificato qui.
- **Claude consulente non disponibile:** tutte e tre le aperture riportano `claude_missing_v3_half_risk`; il dimezzamento del rischio ha funzionato secondo fonte, ma la mancata risposta Claude è un blocker da verificare.
- **E8/uscite:** degrado reale di circa due minuti: runner `halted` 15:06:09 UTC, dead-man `exit_unhealthy` 15:06:10, ripresa entro 15:08:07. Nessuna apertura bloccata. La fonte lo separa dal riavvio intel/dashboard delle 14:44, ma non può ricostruire la causa perché il servizio uscite non registra il motivo del degrado.
- **Dashboard:** il checkpoint precedente documentava pacchetto finale stage `529095dce691e191`, sorgente `ecc43243`, test dashboard 37/37 e transizione 18/18, con comando ancora non eseguito alle 14:42 UTC. La fonte nuova cita un riavvio intel/dashboard alle 14:44, ma non fornisce prova completa di installazione/readback: non dichiarare la correzione installata o verificata.
- **Nuova decisione utente, non implementata:** ridurre le 27 coppie a circa dieci strumenti selezionati dai migliori risultati storici reali di Falco/Toro/Brain; escludere meme coin come PEPE e rivalutare strumenti storicamente perdenti, con ETH indicata dall’utente come esempio negativo; richiedere anche un’analisi indipendente a Faber. Nessun elenco definitivo, commit, test, installazione o autorizzazione operativa risulta ancora.
- **Budget:** tetto documentato 3,00 USD. Aumento a 3,50 USD e `budget-v3-oggi` erano autorizzati/preparati su ramo @ `d73783726633567085fd3dc0a7fbe5e13bc1c5a9`, test 226/226; esecuzione non provata.
- **Remote Ops:** proposta soltanto documentata: letture autonome e azioni con approvazione Telegram verificabile/monouso. Nessun cambio permessi; non approvata.
- **RC84 PR #80:** open/draft/non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Extbackup:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** verifica PC con output esatto `ESITO: VERIFICA OK` e chiave pubblica derivata coincidente; certifica soltanto la copia cifrata locale, non il backup VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** PEPE chiusa PAPER −19,73; tre aperture journal con regole V3 e fallback half-risk; degrado E8 breve e recupero; commit sorgente `8ead655b0bf44f2ca6b2297f564b24b6c8153d7b`.
- **Richiesto/da progettare:** universo di circa dieci strumenti storicamente migliori, esclusione meme coin, analisi Faber.
- **Preparato/non provato eseguito:** dashboard, `budget-v3-oggi`, ricostruzioni journal aggiuntive, extbackup.
- **Non verificato live:** BTC/HYPE, servizi correnti, motivo E8, risposte Claude, budget 3,50, dashboard installata, Telegram corretto.
- **Non approvato:** Remote Ops, LIVE, merge RC84, deploy/Actions, reboot/reset, extbackup, ordini reali, cancellazioni di storico/EventJournal o ulteriori spese.

## Blocker, roadmap e istruzioni di ripresa

1. Prima di cambiare l’universo, ricostruire in sola lettura per simbolo P&L netto, R, regime, numero operazioni e costi di Falco/Toro/Brain; evitare selezione basata solo su uno screenshot o su pochi trade.
2. Proporre la top ten con criteri riproducibili e confronto fuori campione; PEPE/meme coin restano escluse per decisione utente. Non applicare finché elenco, rischio e test non sono approvati.
3. Verificare Claude consulente, E8 e stato BTC/HYPE; la causa del degrado uscite resta aperta.
4. Chiarire con prova di readback se dashboard e budget sono stati realmente applicati.
5. Per riprendere: leggere `STATO.md`, questo checkpoint, `diario/2026-12-02_1531_remote-ops-proposta.md` e il checkpoint 15:45. Distinguere decisione utente, fonte journal, preparazione e stato live.

---

