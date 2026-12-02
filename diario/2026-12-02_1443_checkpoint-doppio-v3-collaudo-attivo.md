# Checkpoint verificabile SuperBot-Trading — 02/12/2026 14:43 Europe/Rome

> Novità consolidata: la ripresa corretta di `passa-a-v3` si è conclusa con esito OK alle 13:07:11 UTC. Il collaudo PAPER V3 risulta attivo dalle 13:04:52 UTC del 02/12 fino alle 13:04:52 UTC del 04/12. È inoltre autorizzato e preparato un aumento del tetto a 3,50 USD per rendere disponibile oggi il residuo DeepSeek, ma il comando `budget-v3-oggi` non risulta eseguito.

## Esito e perimetro

Checkpoint di sola documentazione. Questa esecuzione non ha modificato codice operativo, VPS, servizi, strategie, GitHub Actions, ordini o configurazioni e non ha eseguito merge/deploy. Trading esclusivamente PAPER; storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, commit/checkpoint delle 13:19 UTC, ramo V3, RC84 PR #80, extbackup, Library v184 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato; nessun accesso SSH/live indipendente.

## Stato consolidato per la ripresa

- **Obiettivo:** laboratorio PAPER completo e intraprendente che unisce Falco/Toro/Brain in Evolution X, con memoria, adattamento ai regimi, rischio controllato, rollback e separazione assoluta dal LIVE.
- **Falco/Hawk e Toro/Bull:** le 93 “golden” sono 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume −0,43 R. Edge legato al regime, non stabile.
- **Brain/V2 conclusa:** rapporto finale 01/12 15:19 → 02/12 11:56 UTC: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni native, 20 proposte OPEN, una eseguita. Spesa totale V2 0,94602 USD, equity 1.913,94 USDT, zero posizioni e uscite sane.
- **Prima e unica operazione V2:** APTUSDT SHORT, circa −86 USDT/−1 R; esecuzione corretta ma setup strategicamente debole su ribasso esteso vicino a supporto, con DeepSeek e Claude entrambi incerti.
- **V3 installata/attiva:** stage `b94a01eb9ee2e8c8`, strategia V3 già attiva nel journal. La ripresa non ha reinstallato, non ha creato una nuova richiesta di strategia e non ha riavviato le uscite.
- **Sonda reale di ripresa:** 27/27 mercati senza errori dati, due schede (CONT_LONG e CONT_SHORT), un candidato analizzato; prompt V3 e attesa 90 s confermati.
- **Collaudo PAPER V3 attivo:** procedura OK alle 13:07:11 UTC; finestra 02/12 13:04:52 UTC → 04/12 13:04:52 UTC; runner `running`, uscite sane. Timer dichiarati: verifica dal vivo 13:39 UTC, quota a mezzanotte e fine. Non è disponibile qui il riscontro successivo della verifica 13:39.
- **Budget operativo attuale documentato:** il collaudo è partito con tetto 3,00 USD. La spesa V2 di oggi è conservata nel conto: DeepSeek 0,498 USD e Claude 0,064 USD. La quota proporzionale DeepSeek di oggi (0,455 USD) risultava già esaurita, quindi fino a mezzanotte lo scanner continua ma DeepSeek non viene chiamato.
- **Nuova decisione utente, preparata ma non eseguita:** tetto complessivo 3,50 USD e residuo DeepSeek di oggi disponibile subito. Comando `budget-v3-oggi`; ramo `claude/evx-collaudo-riparti-20261201` @ `d73783726633567085fd3dc0a7fbe5e13bc1c5a9`; `transizione.py` sha abbreviata `a2e5bf80`; test 226/226. Porta DeepSeek oggi al tetto giornaliero 1,00 USD (residuo ~0,50); quote giorni successivi invariate; Claude oggi ridotto di 0,002115 per restare entro 3,50. Nessun riavvio richiesto; Credit Guardian, contabilità, mezzanotte, timer e durata invariati. **In attesa dell’esecuzione del proprietario.**
- **V3 desiderata vs implementata:** implementati scanner 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s, setup continuation/breakout/laterale/contrarian, stop 1,2×ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, BE e trailing da 1,5 R, selettività/rischio per esposizione, Ghost per setup, Forecast consultivi e radar parziale. Limiti dichiarati invariati: rischio 4,3%/operazione, 12% aggregato, 10 slot, leva/margini, Risk Manager, Profit/Credit Guardian e uscite indipendenti; rollback V2 senza reset.
- **Test e fonti:** checkpoint GitHub `diario/2026-12-02_1319_v3-collaudo-avviato-budget-350.md`; procedura precedente 225/225, nuova modifica budget 226/226; EVX precedente 1.392 passati con 6 fallimenti ambientali preesistenti e backend 1.508/1.508. Questo checkpoint non ha rieseguito test né effettuato verifica SSH indipendente.
- **E8/Telegram:** uscite dichiarate sane all’avvio; non esiste ancora prova sufficiente che gli avvisi intermittenti siano definitivamente risolti. Monitorare durante le 48 ore.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** verifica PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica derivata coincidente. Prova solo la copia cifrata locale PC; non certifica backup VPS/off-host.
- **Lacune di continuità:** il commit sorgente delle 13:19 UTC non ha aggiornato `STATO.md`; questo checkpoint ne ripristina l’indice. Library resta v184 dopo due scritture fallite e deve recuperare le sezioni 12:46, 13:45 e 14:43 preservando tutto lo storico.

## Eseguito, preparato, non verificato e non approvato

- **Eseguito/documentato dalla fonte:** chiusura V2, backup, installazione/attivazione V3, ripresa senza reinstallazione, sonda reale, avvio collaudo PAPER 48 h, runner operativo e uscite sane.
- **Preparato/autorizzato ma non provato eseguito:** `budget-v3-oggi`, tetto 3,50 USD e residuo DeepSeek immediato; extbackup resta separato e non installato.
- **Non verificato indipendentemente:** SSH/stato live corrente, esito timer 13:39, spesa successiva, posizioni successive, esecuzione del nuovo budget, risoluzione Telegram, backup VPS/off-host.
- **Non approvato/eseguito:** LIVE, merge RC84, GitHub Actions, reset, ordini reali, chiusure forzate, installazione extbackup, cancellazioni o spese oltre 3,50 USD.

## Blocker, prossime attività e istruzioni di ripresa

1. Verificare nel registro l’esito del timer 13:39, runner/uscite/observer, EventJournal, posizioni e spesa; nessuna inferenza dallo stato iniziale.
2. Se il proprietario esegue `budget-v3-oggi`, registrare ora, nuova autorizzazione effettiva, tetto 3,50 e residuo; non dichiararlo applicato prima della prova.
3. Lasciare proseguire il collaudo fino al 04/12 13:04:52 UTC salvo gate di sicurezza; preservare storico/EventJournal e non forzare posizioni.
4. Monitorare E8/Telegram e produrre rapporto finale con P&L, costi AI, proposte, Ghost, setup e regressioni.

Per riprendere: leggere `STATO.md`, `diario/2026-12-02_1319_v3-collaudo-avviato-budget-350.md`, questo checkpoint e la sezione più recente di `ULTIMO-STATO-SUPERBOT.md`. Stato corretto: V3 PAPER attiva in collaudo 48 h; tetto operativo documentato 3,00 USD; aumento a 3,50 USD autorizzato/preparato ma non provato applicato.
