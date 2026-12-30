# Checkpoint SuperBot-Trading · 30/12/2026 18:48 Europe/Rome

## Continuità del server domestico · alimentazione di riserva in valutazione

L’utente ha chiesto una soluzione economica per tenere acceso il server domestico per alcune ore in caso di blackout. Il registro EVX-Infinity-Fusion-Stato.md v161 documenta una prima valutazione per server e connettività domestica. La valutazione è documentale. Acquisto, installazione, continuità effettiva, carico reale e autonomia rimangono da attestare. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/2689b1b8a6f4e603e73204430f092ef66e88be7d/diario/2026-12-30_1748_checkpoint-superbot-chrony-lab.md)

- **Preparato:** una stazione con funzione UPS è stata individuata come candidata da verificare. Restano aperti uso continuativo, commutazione sotto carico, funzionamento a basso assorbimento e ripristino automatico al ritorno della rete. Misure e risposte del produttore restano da acquisire.
- **Decisioni aperte:** scelta e acquisto, poi eventuale collaudo reversibile. Preservare le sonde 9A e 9A.1 e i loro dati. Gli eventuali test di blackout appartengono a una fase separata, dopo fine raccolta e conservazione delle evidenze.
- **Priorità operativa:** il confronto NTP resta previsto per il 31/12 alle 14:33 CET. Il GO riguarda il monitoraggio osservativo. La sostituzione di systemd-timesyncd e una nuova Arena H24 restano in NO-GO.

## Fase 9A.1 · Chrony osservativo, sostituzione operativa in NO-GO

Fonte: rapporto Codex della conversazione di progetto, conservato in EVX-Infinity-Fusion-Stato.md v160, ed estratto accessibile della decisione utente. Test e stato dei servizi provengono dal rapporto. Il checkpoint ha verificato le fonti documentali disponibili. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/b257491dcfc369ed055227f9e351820dbbb561be/diario/2026-12-30_1546_checkpoint-superbot-esito-9a-consuntivo-arena.md)

- **Eseguito in LAB secondo Codex:** Chrony 4.5 in modalità osservativa isolata con quattro sorgenti, avviato il 30/12 alle 15:42:29 CET e privo di privilegi per modificare l’orologio. La sincronizzazione operativa resta affidata a systemd-timesyncd.
- **Primo confronto (60 minuti e 40 secondi):** timesyncd, 58 misure da una sorgente, zero oltre soglia, mediana assoluta 0,816 ms, massimo 2,541 ms, età massima del riferimento 64,2 s. Chrony, 228 misure da quattro sorgenti, tre campioni grezzi oltre soglia tutti filtrati, mediana 0,505 ms, massimo 2,139 ms, età massima del riferimento 578,1 s. Le metriche confrontano campioni e stime di natura diversa. L’errore assoluto UTC e il comportamento di Chrony in modalità operativa restano da accertare.
- **Blocco:** 36 risposte da una sorgente escluse dal filtro relativo. Solo 91/365 osservazioni (24,93%) soddisfano insieme i criteri sperimentali di freschezza, consenso e incertezza. Soglia ±10 ms confermata. GO al monitoraggio comparativo e NO-GO alla sostituzione del servizio di sincronizzazione. Una nuova Arena H24 resta in NO-GO.
- **Candidata LAB:** `75a09c8e4e7c`, tag riportato `lab-9a1-shadow`, con diagnostica e quarantena supervisionata nel simulatore offline. Codex riferisce 9/9 nuove prove superate e backup delle evidenze 45/45 file. SHA breve e tag sono quelli riportati dal rapporto.
- **Decisione e scadenze:** mantenere intatte le sonde in attesa del confronto. Fine raccolta prevista il 31/12 intorno alle 14:27 CET e lettura comparativa alle 14:33 CET, subordinata alla disponibilità dell’operatore. Parere finale di Claude Code atteso. Le modifiche proposte per l’alimentazione restano da valutare. Nesso causale di Modern Standby ancora indeterminato.

## Fase 9A · GO diagnostica e LAB, NO-GO nuova Arena H24

Fonti: rapporto finale Codex e revisione indipendente Claude Code nella conversazione di progetto, conservati in EVX-Infinity-Fusion-Stato.md v159. Consultati il registro e gli estratti della conversazione. I test e lo stato delle macchine sono quelli riferiti dagli operatori. Il checkpoint ha verificato le fonti documentali disponibili. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/716edd6c0728944bbaedb33e468ab805920d0025/diario/2026-12-30_1445_checkpoint-superbot-arena-stop-ntp.md)

- **Collaudo NTP riferito:** 60 minuti e 5 secondi, 722 letture, 56 rinnovi, 57 pacchetti distinti e 5 scarti Linux. Due misure grezze oltre ±10 ms (−14,6635 e −76,9505 ms) sono state scartate da Linux. Massimo scarto accettato 3,7965 ms, discontinuità massima fra orologi 4 µs, intervallo massimo 64 s confermato. Il vecchio controllo Arena poteva usare una misura grezza respinta e arrestarsi. Il campione delle 11:25:15 CET manca. La causa esatta dell’arresto storico resta indeterminata e il ruolo di Modern Standby resta un’ipotesi.
- **LAB:** candidata `5ba2910c0f25` (tag riferito `lab-9a-ntp`) con motivi di arresto, registrazione delle misure rifiutate e freschezza dei campioni. Secondo Codex, **16 prove mirate superate**, 12 sulla candidata e 4 sulla quarantena supervisionata al commit separato `6a0fc7220f56`. Il replay sulla traccia reale e il riesame Claude indicano che la quarantena da sola è insufficiente per H24. Soglia ±10 ms confermata. I rapporti non documentano modifiche a Windows Time, Hyper-V o NTP Linux. Backup delle evidenze 42/42 file secondo Codex. SHA brevi e tag sono quelli riportati dagli operatori.
- **Sonda passiva:** avvio riportato il 30/12 alle 14:27 CET, chiusura prevista il 31/12 alle 14:27 CET, campione ogni 5 secondi e zero richieste Bitget previste. Il confronto preliminare è riportato nella fase 9A.1. Restano aperti il confronto e il replay sulla traccia completa in isolamento. I rapporti mantengono l’Arena ferma e PAPER operativo e LIVE spenti. Applicazione operativa e nuova campagna richiedono un GO separato.

## Arena Bitget · consuntivo della campagna interrotta

Il rapporto Codex v159 documenta l’esito parziale definitivo della candidata `67db1d8a64e6`. Arresto al controllo NTP alle 11:25:15 CET secondo la revisione Claude, **115/288 intervalli M5 confermati**, 510 risposte ricevute e nessuna richiesta nel ciclo interrotto. Contabilità riconciliata fino all’arresto secondo i rapporti. Capitale iniziale separato di 5.000 USDT virtuali per strategia. Funding zero e nessuna posizione residua nei conti base e stress.

| Strategia e scenario | Operazioni chiuse | Netto virtuale | Equity virtuale | Commissioni | Drawdown |
| --- | ---: | ---: | ---: | ---: | ---: |
| Canale 40, Trend 1 e Momentum 2 H4, ciascuna in base | 0 | 0 USDT | 5.000 USDT | 0 USDT | 0% |
| Canale 24 M5, base | 5 | −53,88 USDT | 4.946,12 USDT | 13,39 USDT | 1,48% |
| Canale 24 M5, costi ×1,5 | 5 | −56,53 USDT | 4.943,47 USDT | 20,07 USDT | 1,50% |

Campagna incompleta. Nessuna promozione statistica, fusione dei registri o ricostruzione retroattiva di operazioni.

## Telegram e dashboard

Il rapporto Codex conservato in EVX v157 attesta un solo riepilogo Telegram consegnato alle 14:17:12 CET nella chat privata. Visualizzazione sul Fold7 ancora da documentare. Notifiche periodiche e di posizione inattive. Nel riesame v159, Claude segnala che la dashboard non rende visibili i valori parziali nello stato «Interrotta» e che Telegram con la candidata LAB presenterebbe un motivo generico. Correzioni segnalate, rilascio da attestare.

## Arena Bitget 24H · avvio e primo ciclo documentati

Il rapporto operativo Codex conservato in EVX-Infinity-Fusion-Stato.md v147 documenta l’avvio del 30/12/2026 alle **01:36:53 CET** della candidata `67db1d8a64e6`, con dati pubblici Bitget e capitale virtuale. L’evento è anteriore alla stesura del checkpoint delle 01:51. Il rapporto, acquisito dopo quell’aggiornamento documentale, supera lo stato di attesa che vi era riportato. Consultati il registro e gli estratti disponibili della conversazione di progetto. Servizi, log e payload originali non sono stati riletti direttamente. [Checkpoint dell’avvio](https://github.com/alexiptv82/SuperBot-Trading/blob/69a7bc554822148d0dfe3d8b4f321c9d246b50ce/diario/2026-12-30_0944_checkpoint-superbot-arena-bitget-avvio.md)

| Ambito | Ultimo riscontro |
| --- | --- |
| Primo ciclo | Secondo Codex, storico iniziale PASS per BTCUSDT ed ETHUSDT, 14/14 richieste HTTP riuscite, prima candela M5 confermata, EventJournal e dashboard riconciliati. Zero ingressi simulati al primo ciclo, zero ordini reali e costo aggiuntivo 0 €. L’ultimo rapporto documenta l’avvio e il primo ciclo. Il rapporto successivo attesta l’arresto alle 11:25 CET. |
| Configurazione congelata dell’esperimento | Canale 40, Trend 1, Momentum 2 H4 e Canale 24 M5, ciascuna con 5.000 USDT virtuali. Sono previsti quattro scenari paralleli con costi ×1,5. I limiti documentati sono 1.258 GET della campagna, 64 MiB e 24 ore e 12 minuti, con arresto automatico al primo errore o limite. I 13 GET diagnostici pregressi restano contabilizzati a parte. |
| Autorizzazioni | Il rapporto indica GO operativo circoscritto all’Arena di ricerca. Il testo puntuale dell’autorizzazione utente per questa candidata non è accessibile separatamente. La risposta formale di Compliance/Legal resta da attestare. Feed nativo, PAPER operativo con dati di mercato, Demo autenticato e LIVE restano **NO-GO**. |
| Dashboard | Codex riferisce i dati Arena → Campagna disponibili lato server. L’ultima versione installata riferita è `20261229-3`, con backup e rollback a `-2` pronti e biometria conservata. Riscontro fisico sul Fold7, confronto dei costi ×1,5, stato Conclusa e formato chiuso da attestare. Pacchetto `-4` già verificato secondo Codex, installazione da autorizzare e verificare. Stato della riserva Windows oltre la finestra documentata da attestare, con dismissione soggetta a consenso esplicito. |
| OKX | Riserva `4c5f241ab395`, preflight 13/13 secondo Codex. Storico H4 e funding della campagna da qualificare. Avvio della campagna separata e relativo GO da attestare. |

Prima dell’avvio, il recupero H4 aveva portato a **725/725 candele chiuse per mercato**, con 6/6 sovrapposizioni identiche e zero buchi, duplicati o discordanze OHLCV/controvalore. La candidata aveva superato 13/13 verifiche offline, con 32/32 file del pacchetto e del backup verificati secondo Codex (registro EVX v146). L’esito del primo ciclo precede qualsiasi valutazione economica.

## Obiettivi e rischio PAPER

Sviluppare da Evolution X a Infinity Fusion un sistema con memoria, protezioni di rischio e pilota supervisionabile dall’app. Priorità al server domestico e al controllo dal telefono. Codex segue motore, feed e collaudo host. Claude Code segue app e notifiche, con prove simulate per Telegram. Tenere separati il motore legacy, il LAB e il futuro pilota. Budget incrementale di questo lavoro pari a zero.

| Portafoglio | Configurazione desiderata storica | Ultima evidenza disponibile |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot, scalp intraday | 7 posizioni nello snapshot del 12/11. Parametri correnti e copertura stop da verificare. |
| Toro / Bull | 1.000 USDT, 3 slot, ingressi più selettivi nella proposta #85 | 3 posizioni nello snapshot del 12/11. Parametri e posizioni correnti da verificare. |
| Brain | 2.000 USDT, 10 slot, DeepSeek, attesa ammessa, soglia equity proposta 450 USDT | Brain legacy distinto da Infinity Fusion. Limiti, posizioni e responsabilità del worker uscite da verificare. |

Leva storicamente desiderata 20–50×, size 350–400 USDT, TP vicini, SL con margine, cooldown all’avvio 15–30 minuti e nessuna chiusura forzata a mezzanotte. Sono preferenze storiche. L’applicazione effettiva richiede la configurazione in uso e dati di processo verificati. Il [riscontro del 12/11](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819) documenta 3/3 test isolati e controlli SQLite su copie temporanee.

## Servizi, backup e prove storiche

- VPS. Ultima diagnosi del 27/12 documentata nel checkpoint precedente, con saturazione del filesystem e processi legacy osservati. Lo stato attuale e la copertura degli stop restano da attestare. Conservare storici ed EventJournal.
- Backup e chiave. Il rapporto del 19/12 riporta due copie fisiche, 263 archivi cifrati verificati e prova di ripristino di 42/42 database, con EventJournal e memoria AI verificati e un file vuoto assente. PowerShell sul PC ha restituito `ESITO: VERIFICA OK` per la copia cifrata della chiave `age`, con chiave pubblica coincidente. Questo riscontro riguarda il PC. Backup sulla VPS, ripristino applicativo completo e copertura dei dati successivi restano da attestare.
- Backup esterno preparato sul ramo `work/extbackup-bot-stopped-20261109`, head verificata `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, installazione assente secondo l’ultimo stato documentato. [Commit del ramo](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45)
- GitHub verificato prima della scrittura. `diario` a `2689b1b8a6f4e603e73204430f092ef66e88be7d`, `main` a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. RC84 #80 aperta in bozza con head `0e29a73a36f668643da4088178bacb8616a45ac0`. Le PR Brain #118–#123 restano riferimenti alla preparazione offline, con elenco corrente consultato. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80)
- RC84, dal resoconto storico della PR. 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano aperti dispositivo fisico, backend sulla VPS e copertura stop. La fase 8C e i collaudi della dashboard sono nel checkpoint precedente. TIME V3 ha riportato 0/4 entro 250 ms e la qualificazione del feed resta aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)

## Ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e il registro EVX corrente. Preservare EventJournal, storici, rapporti, backup e contabilità della campagna già interrotta. Il consuntivo a 115/288 è disponibile. Tenerlo distinto da qualsiasi nuova campagna.
2. Attendere la traccia passiva completa e il riesame della fase 9A.1. Analizzare età del riferimento, scarti per sorgente, consenso, incertezza e copertura. Mantenere la soglia ±10 ms e le protezioni. La sostituzione del servizio di sincronizzazione e una nuova Arena richiedono evidenze e autorizzazioni separate.
3. Per la dashboard ripartire dalla `-3` e verificare sul Fold7 i casi aperti. Conservare il riscontro Telegram singolo e verificare la ricezione sul dispositivo. Pacchetto `-4`, eventuale installazione e riserva Windows richiedono decisioni distinte. Per il motore operativo ripartire dai prerequisiti 8F e dalla garanzia temporale. Per RC84 o VPS usare le fonti storiche prima di eventuali verifiche operative autorizzate separatamente.
4. Per l’alimentazione di riserva ripartire dalla valutazione nel registro EVX v161 dopo aver salvaguardato le evidenze temporali. Registrare acquisto, installazione e prova di autonomia soltanto con riscontri distinti.
