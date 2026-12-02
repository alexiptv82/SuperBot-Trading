# Checkpoint verificabile SuperBot-Trading — 02/12/2026 13:45 Europe/Rome

> Novità consolidata e correzione del checkpoint precedente: il proprietario ha autorizzato e lanciato `passa-a-v3` alle 11:56:55 UTC. La fonte GitHub documenta V2 terminata, backup e sonda riusciti, V3 installata e attiva nel journal alle 12:02:51 UTC. Il collaudo PAPER V3 di 48 ore **non è partito**: il controllo finale si è fermato alle 12:04:51 UTC sullo stato sicuro `halted: evx_budget_locked`. La correzione è preparata e testata, ma la ripresa non è provata eseguita.

## Esito e perimetro

Checkpoint di sola documentazione. Questa esecuzione non ha modificato codice operativo, VPS, servizi, strategie, GitHub Actions, ordini o configurazioni e non ha eseguito merge/deploy. Trading esclusivamente PAPER; storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, checkpoint operativo delle 12:07 UTC, ramo V3, RC84 PR #80, extbackup, Library v184 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato; nessun accesso SSH/live indipendente.

## Stato consolidato per la ripresa

- **Obiettivo:** laboratorio PAPER completo e intraprendente che unisce Falco/Toro/Brain in Evolution X, con memoria, adattamento ai regimi, limiti di rischio, rollback e separazione assoluta dal LIVE.
- **Falco/Hawk e Toro/Bull:** le 93 “golden” sono 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge legato al regime, non stabile.
- **Brain/V2:** rapporto finale 01/12 15:19 → 02/12 11:56 UTC: 320 decisioni, 306 analisi, 14 timeout (4,4%), 286 astensioni native, 20 proposte OPEN; 14 fermate a confidenza ~0,55, 2 dai costi, 1 dal trend LONG, 2 da Claude, 1 aperta.
- **Prima e unica operazione V2 ricostruita:** APTUSDT SHORT, aperta 02:01 a 0,378424, stop 0,3819, leva 21×, nozionale ~8.125 USDT; DeepSeek 0,58 `uncertain`, Claude 0,55 con segnale `overextended`; stop alle 02:46, netto circa −86 USDT (−1 R). Esecuzione corretta (slippage 2 bp, commissioni 12 bp, rischio massimo autorizzato); errore strategico: SHORT debole su ribasso esteso vicino a supporto con due AI incerte.
- **Decisione/autorizzazione utente:** chiusura anticipata V2, installazione V3 e collaudo PAPER 48 ore con tetto AI 3 USD autorizzati; comando lanciato dal proprietario. Non autorizza LIVE, ordini reali, merge RC84, extbackup o altre spese.
- **V2 conclusa secondo il registro pubblico:** rapporto scritto 11:56:56 UTC; terminazione 11:57:15; spesa AI 0,94602 USD, equity 1.913,94 USDT, zero posizioni e uscite sane.
- **V3 installata e attiva secondo il registro pubblico:** backup verificato due volte (751 eventi), stage `b94a01eb9ee2e8c8` installato; sonda reale senza spesa superata alle 12:02:48 con 27 mercati, 26 senza setup, 1 candidato, Fusion con 5 modelli, watchdog max 1,4 s e uscite/contratti/parziale OK; passaggio V2→V3 attivo nel journal alle 12:02:51.
- **Collaudo V3 non avviato:** controllo finale fermato alle 12:04:51 perché il runner in pausa senza budget esponeva `halted: evx_budget_locked`, stato sicuro ma non accettato dalla procedura. Nessuna nuova spesa V3 documentata.
- **Correzione preparata, non provata ripresa:** `transizione.py` accetta solo `halted: evx_budget_locked` e rifiuta gli altri `halted`; codice strategico EVX invariato. Ramo `claude/evx-collaudo-riparti-20261201` @ `f6007699409bd1df556872fefb76554b4b917a42`; test 225/225. La ripresa con lo stesso comando deve saltare rapporto/chiusura/installazione, rifare la sonda, riconoscere V3 attiva e avviare le 48 ore; non rilanciare la vecchia procedura né reinstallare.
- **V3 desiderata vs implementata:** implementati nel rilascio scanner 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s, setup continuation/breakout/laterale/contrarian, stop 1,2×ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, BE e trailing da 1,5 R, selettività/rischio per esposizione, Ghost per setup, Forecast consultivi e radar parziale. Limiti dichiarati invariati: rischio 4,3%/operazione, 12% aggregato, 10 slot, leva/margini, Risk Manager, Profit/Credit Guardian, budget e uscite indipendenti; rollback V2 senza reset.
- **Test e fonti:** checkpoint GitHub delle 12:07 UTC: sonda reale superata, `transizione.py` 225/225 dopo la correzione; precedente fonte: EVX 1.392 passati con 6 fallimenti ambientali preesistenti e backend 1.508/1.508. Questo checkpoint non ha rieseguito test e non ha effettuato verifica SSH indipendente.
- **E8/Telegram:** correzioni incluse nel pacchetto V3; la sonda dichiara uscite sane, ma il collaudo non è iniziato e non esiste prova sufficiente che gli avvisi intermittenti siano risolti.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** verifica PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica derivata coincidente. Prova solo la copia cifrata locale PC; non certifica backup VPS/off-host.
- **Library:** la scrittura delle 12:46 fallì; il file persistente è ancora v184. Questo checkpoint deve recuperare sia la sezione delle 12:46 sia la novità corrente, preservando integralmente lo storico.

## Eseguito, preparato, non verificato e non approvato

- **Eseguito/documentato dalla fonte:** autorizzazione PAPER, lancio `passa-a-v3`, rapporto/chiusura V2, zero posizioni, backup, installazione stage, sonda reale, attivazione V3 nel journal, ricostruzione APTUSDT.
- **Preparato/testato ma non provato eseguito:** correzione controllo finale `f6007699...`, ripresa senza reinstallazione, avvio collaudo 48 h; extbackup resta separato e non installato.
- **Non verificato indipendentemente:** SSH/stato live corrente, effettiva ripresa successiva, budget V3 sbloccato, inizio/fine collaudo, risoluzione Telegram, backup VPS/off-host.
- **Non approvato/eseguito:** LIVE, merge RC84, GitHub Actions, deploy ulteriore, reset, ordini reali, chiusure forzate, installazione extbackup, cancellazioni o spese oltre 3 USD.

## Blocker, prossime attività e istruzioni di ripresa

1. Non reinstallare V3 e non rilanciare la vecchia impronta. Verificare che sia disponibile la correzione @ `f6007699409bd1df556872fefb76554b4b917a42`.
2. Riprendere una sola volta con la procedura corretta e verificare: sonda, V3 già attiva, budget/collaudo 48 h avviato, timer, uscite/runner/observer ed EventJournal.
3. Registrare ora esatta, nuova impronta, spesa residua e prova del collaudo; non dichiararlo attivo finché il registro non lo conferma.
4. Monitorare E8/Telegram durante il collaudo e mantenere storico/EventJournal intatti.

Per riprendere: leggere `STATO.md`, `diario/2026-12-02_1207_v3-fermo-controllo-finale-e-rapporto-v2.md`, questo checkpoint e la sezione più recente di `ULTIMO-STATO-SUPERBOT.md`. Lo stato corretto è: V2 conclusa; V3 installata e attiva nel journal; collaudo 48 h non avviato; correzione pronta/testata, ripresa da confermare.
