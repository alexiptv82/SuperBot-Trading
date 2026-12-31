# Checkpoint SuperBot-Trading · 31/12/2026 15:43 Europe/Rome

## Fase 9A.2 · Mandati paralleli preparati

Il 31/12 l’utente ha chiesto i prompt per proseguire in parallelo senza ripetere le sonde concluse. I due prompt sono stati consegnati nella chat di progetto, come documentato nel registro EVX v163. Inoltro, avvio, candidata, risultati 9A.2 e parere indipendente finale 9A.1 restano da attestare. [Consuntivo precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/49ecac2838092e41c982bcd0c2f7cce1fb07dede/diario/2026-12-31_1445_checkpoint-superbot-consuntivo-9a1.md)

- **Codex sul server domestico:** preparare la candidata LAB e confrontare offline, sulle tracce esistenti, Chrony riconfigurato, timesyncd migliorato e alternative motivate. Congelare prima i criteri. Verificare freschezza, consenso, incertezza, scadenze, monotonicità, cambi di sorgente e recupero dopo quarantena. Misurare copertura M5, motivi di rifiuto, arresti evitabili e ammissioni insicure. Vietati uso di dati futuri e uso delle tracce di calibrazione come prova indipendente.
- **Claude Code in sessione indipendente:** chiudere il riesame 9A.1, proporre controesempi e verificare regressioni mirate sulle evidenze condivise. Consegne attese per 9A.2: commit LAB, manifest, replay comparativo, prove, backup, rollback e revisione indipendente.
- **Limiti confermati:** ±10 ms per NTP locale e 250 ms per la calibrazione remota Bitget sono vincoli distinti. Modern Standby rimane un’ipotesi da discriminare. Un collaudo operativo, un cambio di infrastruttura e una nuova Arena richiedono ciascuno evidenze e autorizzazione appropriata. Chrony operativo, nuova Arena H24, PAPER operativo con feed e LIVE restano in NO-GO.

## Profitability Lab · PL-06A, controllo del giorno 7

Il verbale privato `PL-06A-controllo-giorno-7-20261231.md` del 31/12 documenta il controllo dopo le 15:15 CET. **Preflight documentale PASS, acquisizione e rendiconto economico NO-GO, replay A/B 0/2.** Il verbale attesta corrispondenza tra registro e calendario, 240/240 impronte del manifest e 49/49 file del motore. Metriche di redditività non misurate. Nessuna promozione o variazione delle configurazioni.

Gli indici ufficiali consultati non hanno consentito di attestare la disponibilità dei singoli file. La granularità documentata degli archivi può includere periodi fuori dai limiti autorizzati, anche per il funding effettivo. Zero nuovi archivi acquisiti. Per riprendere servono metadati su contenitori interamente compatibili oppure autorizzazione specifica del custode e prova di separazione prima di acquisire contenitori indivisibili. Il giorno 14 ha confine preregistrato il 07/01/2027 alle 15:15 CET. Non esiste un prefisso giorno 7 validato da riusare. PL-03B resta sospeso con protocollo separato.

## Fase 9A.1 conclusa · GO diagnostica LAB, NO-GO Chrony operativo e nuova Arena H24

Fonte: rapporto finale Codex del 31/12/2026, riportato dall’utente nella conversazione di progetto e registrato in EVX-Infinity-Fusion-Stato.md v162. I risultati e l’integrità delle evidenze sono attestati nel rapporto. Questa verifica ha consultato le fonti documentali e gli estratti della chat. Le tracce grezze e lo stato live dell’host restano da verificare direttamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/d60375642e021512f6a05e39821d50b34bf0930f/diario/2026-12-30_1848_checkpoint-superbot-alimentazione-riserva.md)

Entrambe le sonde si sono arrestate regolarmente alle 14:27 CET secondo Codex. L’integrità e la continuità delle registrazioni sono state verificate nel collaudo.

| Misura | systemd-timesyncd | Chrony osservativo |
| --- | ---: | ---: |
| Durata | 24 h | 22 h 44 min |
| Letture | 17.281 | 8.189 |
| Campioni grezzi oltre ±10 ms | 40 | 142 |
| Campioni oltre soglia non esclusi dai filtri | 18 | 40 |
| Età massima del riferimento | 79,2 s | 43 min 3 s |

- Il filtro relativo sul ritardo ha escluso 1.066 delle 1.267 risposte INRiM, riducendo la freschezza della sorgente selezionata. Solo 47/273 finestre M5 risultano inizialmente ammissibili congiuntamente per freschezza, consenso e incertezza. I conteggi derivano da durate e sorgenti diverse. Il limite dell’errore assoluto UTC resta da dimostrare. Modern Standby è segnalato per il 93,66% dell’intervallo comune, con causalità ancora indeterminata.
- **Eseguito secondo Codex:** sonde e rapporto finale completati, misurazioni archiviate, backup delle evidenze verificato 27/27 file. Impronte trasmesse per il riesame indipendente di Claude Code, il cui esito finale resta atteso.
- **Decisioni:** GO alla diagnostica in LAB. Chrony ha operato in osservazione e systemd-timesyncd è rimasto il servizio operativo secondo il rapporto. Sostituzione della sincronizzazione, nuova Arena H24, PAPER operativo con feed e LIVE restano in NO-GO. Il rapporto non documenta nuovi ordini, richieste al mercato o costi aggiuntivi.
- **Preparato per la ripresa:** usare copie delle tracce archiviate per qualificare offline la selezione o sostituzione di sorgenti fresche e concordi, senza anticipare dati futuri. Misurare finestre ammissibili, margine temporale e cause degli scarti. Mantenere soglia ±10 ms, freschezza, consenso e incertezza. Registrare anche gli esiti negativi. Un eventuale collaudo isolato dell’ipotesi energetica segue l’analisi offline. Cambi operativi e nuova campagna richiedono autorizzazioni distinte.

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

## Alimentazione di riserva del server domestico

Valutazione preliminare documentata nel registro EVX v161. Acquisto, installazione, carico reale, commutazione e autonomia restano da attestare. Un eventuale collaudo reversibile segue la conservazione delle evidenze delle sonde e una decisione separata. [Valutazione precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/d60375642e021512f6a05e39821d50b34bf0930f/diario/2026-12-30_1848_checkpoint-superbot-alimentazione-riserva.md)

## Obiettivi e rischio PAPER

Sviluppare da Evolution X a Infinity Fusion un sistema con memoria, protezioni di rischio e pilota supervisionabile dall’app. Priorità al server domestico e al controllo dal telefono. Codex segue motore, feed e collaudo host. Claude Code segue app e notifiche, con prove simulate per Telegram. Tenere separati il motore legacy, il LAB e il futuro pilota. Budget incrementale di questo lavoro pari a zero.

| Portafoglio | Configurazione desiderata storica | Ultima evidenza disponibile |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot, scalp intraday | 7 posizioni nello snapshot del 12/11. Parametri correnti e copertura stop da verificare. |
| Toro / Bull | 1.000 USDT, 3 slot, ingressi più selettivi nella proposta #85 | 3 posizioni nello snapshot del 12/11. Parametri e posizioni correnti da verificare. |
| Brain | 2.000 USDT, 10 slot, DeepSeek, attesa ammessa, soglia equity proposta 450 USDT | Brain legacy distinto da Infinity Fusion. Limiti, posizioni e responsabilità del worker uscite da verificare. |

Leva storicamente desiderata 20–50×, size 350–400 USDT, TP vicini, SL con margine, cooldown all’avvio 15–30 minuti e nessuna chiusura forzata a mezzanotte. Sono preferenze storiche. L’applicazione effettiva richiede la configurazione in uso e dati di processo verificati. Il [riscontro del 12/11](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819) documenta 3/3 test isolati e controlli SQLite su copie temporanee.

## Servizi, backup e prove storiche

- VPS. Ultima diagnosi del 27/12 richiamata nel checkpoint precedente, con saturazione del filesystem e processi legacy osservati. Lo stato attuale e la copertura degli stop restano da attestare. Conservare storici ed EventJournal.
- Backup e chiave. Il rapporto del 19/12 riporta due copie fisiche, 263 archivi cifrati verificati e prova di ripristino di 42/42 database, con EventJournal e memoria AI verificati e un file vuoto assente. PowerShell sul PC ha restituito `ESITO: VERIFICA OK` per la copia cifrata della chiave `age`, con chiave pubblica coincidente. Questo riscontro riguarda il PC. Backup sulla VPS, ripristino applicativo completo e copertura dei dati successivi restano da attestare.
- Backup esterno preparato sul ramo `work/extbackup-bot-stopped-20261109`, head verificata `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, installazione assente secondo l’ultimo stato documentato. [Commit del ramo](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45)
- GitHub verificato prima della scrittura. `diario` a `49ecac2838092e41c982bcd0c2f7cce1fb07dede`, `main` a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. RC84 #80 aperta in bozza con head `0e29a73a36f668643da4088178bacb8616a45ac0`. Le PR Brain #118–#123 restano riferimenti alla preparazione offline, con elenco corrente consultato. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80)
- RC84, dal resoconto storico della PR. 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano aperti dispositivo fisico, backend sulla VPS e copertura stop. Per la fase 8C e i collaudi della dashboard consultare lo storico del diario. TIME V3 ha riportato 0/4 entro 250 ms e la qualificazione del feed resta aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)

## Ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e il registro EVX corrente. Preservare EventJournal, storici, rapporti, backup e contabilità della campagna interrotta a 115/288 intervalli M5. Ogni nuova campagna richiede un GO separato e un proprio registro.
2. Ripartire dai mandati 9A.2 e dalle tracce archiviate della fase 9A.1. Registrare separatamente inoltro, esecuzione e revisione indipendente. Il GO riguarda la diagnostica LAB offline. Conservare le soglie e documentare copertura e limiti UTC prima di riesaminare i blocchi operativi.
3. Per la dashboard ripartire dalla versione `20261229-3` e dai casi aperti sul dispositivo. Verificare separatamente la ricezione del riepilogo Telegram già consegnato secondo il rapporto. Il pacchetto `-4`, l’installazione e la riserva Windows richiedono decisioni distinte. Per il motore ripartire dai prerequisiti 8F e dalla garanzia temporale.
4. Per RC84, backup esterno e VPS partire dalle evidenze storiche e mantenere aperte le verifiche di installazione, ripristino e copertura degli stop. Nessun intervento operativo autorizzato da questo checkpoint.
5. Per PL-06A ripartire dal verbale giorno 7 e dal calendario congelato. L’acquisizione resta sospesa finché copertura e perimetro dei contenitori non sono documentati.
