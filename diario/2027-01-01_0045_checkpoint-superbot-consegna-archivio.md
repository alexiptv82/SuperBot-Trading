# Checkpoint SuperBot-Trading · 01/01/2027 00:45 Europe/Rome

## Continuità del progetto · Archivio Master e subentro

Fonte: rapporto di consegna del Project Memory Hub nella conversazione «Gestione memoria progetti», comunicato fra il 31/12/2026 e il 01/01/2027. Consultati gli estratti accessibili. Il disco, il manifest e i file originali delle sessioni non sono stati riletti direttamente in questo checkpoint. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/f1123d082cb7ea32ea2884b10e0d9866547cda80/diario/2026-12-31_2248_checkpoint-superbot-opzioni-vps-okx.md)

- **Archiviazione riferita:** nell’Archivio Master privato è stata completata la copia testuale di tutte le 25 sessioni cloud individuate, senza immagini. La consegna identifica esplicitamente le sessioni SuperBot Brain Unico e SuperBot Autonomous Brain come complete nel formato testuale. Il rapporto riferisce verifica di corrispondenza delle copie alle fonti disponibili, aggiornamento del documento di subentro Claude-Codex e GO con riserve.
- **Copertura e riserve:** il conteggio riguarda le sessioni individuate. Restano da attestare eventuali chat non disponibili, allegati e immagini esclusi, backup SuperBot del server domestico e prova indipendente di recuperabilità. L’archiviazione delle conversazioni e il ripristino di servizi, database ed EventJournal richiedono riscontri distinti. Lo stato e il backup della VPS restano da verificare.
- **Preparato, da verificare:** richiesta la consultazione automatica dell’Archivio Master nelle nuove sessioni e la predisposizione di backup e sincronizzazione sul PC di sviluppo. L’esecuzione, l’accesso effettivo da una sessione nuova e la riuscita della sincronizzazione restano da attestare. Per un recupero locale autorizzato usare Codex sul PC di sviluppo per accedere all’Archivio Master. Per la ripresa documentale usare GitHub, Libreria e registro EVX anche quando il disco locale è indisponibile. Mantenere privati archivio e fonti di consegna.

## Dopo T1 · VPS italiana e OKX Europe in valutazione

Fonte: richieste utente e analisi documentali della chat EVX del 31/12/2026, confermate nel registro EVX v170. L’utente ha chiesto se OKX possa funzionare da casa e ha richiesto una ricerca di VPS italiane economiche. Le fonti documentano una valutazione e una shortlist. Mancano misure su VPS o su OKX e una decisione sulla migrazione. [Consuntivo T1](https://github.com/alexiptv82/SuperBot-Trading/blob/5b95eb09c1d111a240b60fcd52dd04cb47bceab2/diario/2026-12-31_2142_checkpoint-superbot-esito-t1.md)

- **Bitget:** l’utente riferisce il consenso a operare in Italia. Il testo della risposta e la copertura di VPS, IP datacenter e uso specifico dei dati pubblici non sono disponibili nelle fonti consultate. Prima di richieste da un nodo candidato verificare il perimetro scritto del consenso e chiarire soltanto gli eventuali punti mancanti.
- **VPS:** shortlist documentale con Aruba Cloud Linux H.2-4 (2 vCPU/4 GB) come candidata, ServerEasy BL1 e opzione oraria Aruba tra le alternative. Listini e specifiche sono riferiti alla ricerca del 31/12. Disponibilità, sede fisica, prezzo complessivo e condizioni di cessazione restano da accertare. Nessun acquisto, attivazione o collaudo attestato. [Aruba Cloud VPS](https://www.cloud.it/vps/) · [ServerEasy](https://www.servereasy.it/cloud-vps/)
- **OKX Europe:** alternativa documentale. API regionali, servizi demo e X-Perps documentati, con compatibilità degli strumenti, profilo, condizioni di accesso, latenza e continuità del feed da verificare. Non risulta alcun test o collegamento. Eventuali richieste di prova richiedono un’autorizzazione distinta. [Documentazione OKX](https://my.okx.com/docs-v5/en/)
- **Blocco operativo:** il risultato T1 riguarda la configurazione domestica provata. Un’altra sede o un altro mercato richiedono la propria qualifica. Conservare ±10 ms per il controllo UTC locale e 250 ms per la calibrazione remota Bitget. Dopo correzioni LAB e autorizzazioni specifiche, valutare un preflight separato di due ore e solo in seguito l’eventuale qualifica di 24 ore con 288 finestre consecutive sul nodo effettivo. Chrony operativo, nuova Arena H24, PAPER operativo con feed e LIVE restano in NO-GO.

## Fase 9A.3 · T1 conclusa con esito C preregistrato

Fonte: rapporto conclusivo Claude Code riportato nella chat EVX alle 21:11 CET e registrato in EVX-Infinity-Fusion-Stato.md v168. Il revisore riferisce verifica degli artefatti Codex e rianalisi indipendente con gli strumenti originali. Pacchetti, log grezzi e host non verificati direttamente in questo checkpoint. [Checkpoint di avvio](https://github.com/alexiptv82/SuperBot-Trading/blob/0f5ec4092464a6d3b969007458f23ad57f5a72f6/diario/2026-12-31_1846_checkpoint-superbot-avvio-t1.md)

- **Eseguito:** la singola prova osservativa avviata alle 18:13 CET si è conclusa anticipatamente. Ora effettiva di termine non riportata. Integrità e rispetto dei limiti di interrogazione attestati dal rapporto. Chrony non ha regolato l’orologio. Nessuna delle 16 porte verso INRiM è rimasta sempre veloce. Solo una sorgente vicina ha soddisfatto i criteri di precisione. La fase B non è stata eseguita, come previsto in caso di esito C.
- **Analisi supplementare:** Meta, RTT di circa 9 ms, ha dato un’indicazione favorevole sulla precisione. Il replay su una sola traccia giornaliera già disponibile ha ottenuto **251/288 finestre**. La continuità H24 resta da dimostrare. L’analisi era fuori preregistrazione e non costituisce una validazione indipendente della continuità.
- **Correzione LAB:** Claude riferisce convalida su traccia nuova T1 del caso temporale già rilevato in 9A.2, con scarto massimo modello/misura **0,4 ms** rispetto a **1 ms** ammesso. Il rapporto precedente in EVX v167 documenta 9 regressioni nuove, 37 test esistenti superati e 10/10 mutazioni intercettate. Integrazione e regressioni di Codex con rollback restano da attestare. La qualifica dell’errore assoluto UTC resta aperta.
- **Nuovo rilievo:** il cambio di sorgente timesyncd non è stato segnalato adeguatamente. RTT di circa 96 ms, con incertezza da asimmetria potenzialmente fino a circa 48 ms nel modello elementare NTP. Il dato non è una misura dell’errore UTC. Correggere in LAB il controllo di qualità al cambio sorgente e verificare il blocco prudenziale su tracce indipendenti.
- **NO-GO:** nessuna nuova Arena H24 sul server domestico, nessuna promozione di Chrony, nessun PAPER operativo con feed né LIVE. Conservare tracce e riscontri negativi, senza ripetere T1 o avviare altre sonde identiche. Il server domestico resta l’ambiente per app, dashboard, simulazioni e lavoro LAB. Conservare le soglie NTP locale ±10 ms e calibrazione remota Bitget 250 ms, con verifiche distinte.
- **Opzioni da valutare:** VPS italiana o ricevitore orario locale. Nessun acquisto e nessuna attivazione risultano approvati. Verificare il perimetro del consenso Bitget riferito dall’utente come indicato sopra. Costo massimo, autorizzazione esplicita e preflight separato restano prerequisiti. La VPS non risolve automaticamente il requisito di calibrazione remota.

## Fase 9A.2 · Revisione indipendente consegnata, NO-GO operativo

Fonte: rapporto di Claude Code riportato dall’utente nella chat EVX alle 16:27 CET del 31/12/2026 e registrato in EVX-Infinity-Fusion-Stato.md v165. Il revisore riferisce consegna a Codex del rapporto, del riesame 9A.1 e delle prove riproducibili, con impronte e conteggi verificati. Il checkpoint ha confrontato le fonti documentali disponibili. I pacchetti, la traccia grezza e l’host non sono stati verificati direttamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/11d78d11ba6d970767b78f0b51f47e195c675871/diario/2026-12-31_1543_checkpoint-superbot-piano-9a2-pl06a.md)

- **Test del revisore:** 28/31 controesempi conformi e un caso confermato in cui il controllo temporale non ha rilevato un errore effettivo di circa −11 ms. Il quorum mancante ha impedito l’ammissione in quel caso. Delle 40 stime Chrony accettate oltre soglia, 29 risultano confermate da una seconda fonte. L’assenza di errori nei log di timesyncd in quel caso non è prova di sincronizzazione entro soglia.
- **Disponibilità insufficiente:** la migliore configurazione valutata ha 115/273 finestre ammissibili e al massimo 6 consecutive, a fronte di 288 consecutive richieste. La sorgente alternativa recupera 1/226 finestre. Il recupero supervisionato ne libera 0/226, con zero violazioni riportate su 200.000 sequenze sintetiche. La validazione sulle medesime tracce non è indipendente.
- **Decisione e limiti:** nessun GO operativo. Chrony operativo, nuova Arena H24, PAPER operativo con feed e LIVE restano in NO-GO. Modern Standby da solo non spiega il fenomeno osservato. Rimandata la prova lunga. Restano distinti i limiti di ±10 ms per NTP locale e 250 ms per la calibrazione remota Bitget.
- **Seguito:** la consegna LAB di Claude e l’esito della singola prova osservativa sono descritti in 9A.3. Resta aperta la candidata Codex.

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
- **Eseguito secondo Codex:** sonde e rapporto finale completati, misurazioni archiviate, backup delle evidenze verificato 27/27 file. Impronte trasmesse per il riesame indipendente di Claude Code. La consegna successiva del riesame è descritta nella fase 9A.2.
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
- GitHub verificato prima della scrittura. `diario` a `f1123d082cb7ea32ea2884b10e0d9866547cda80`, `main` a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. RC84 #80 aperta in bozza con head `0e29a73a36f668643da4088178bacb8616a45ac0`. Le PR Brain #118–#123 restano riferimenti alla preparazione offline, con elenco corrente consultato. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80)
- RC84, dal resoconto storico della PR. 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano aperti dispositivo fisico, backend sulla VPS e copertura stop. Per la fase 8C e i collaudi della dashboard consultare lo storico del diario. TIME V3 ha riportato 0/4 entro 250 ms e la qualificazione del feed resta aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)

## Ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e il registro EVX corrente. Preservare EventJournal, storici, rapporti, backup e contabilità della campagna interrotta a 115/288 intervalli M5. Ogni nuova campagna richiede un GO separato e un proprio registro.
2. Ripartire dall’esito C di T1 e dalle evidenze archiviate. Usare il server domestico per le correzioni LAB e una sessione separata per il riesame delle prove. Attestare integrazione, regressioni e rollback prima di riesaminare i blocchi. Nessuna nuova prova di rete o acquisizione su VPS autorizzata.
3. Per la dashboard ripartire dalla versione `20261229-3` e dai casi aperti sul dispositivo. Verificare separatamente la ricezione del riepilogo Telegram già consegnato secondo il rapporto. Il pacchetto `-4`, l’installazione e la riserva Windows richiedono decisioni distinte. Per il motore ripartire dai prerequisiti 8F e dalla garanzia temporale.
4. Per RC84, backup esterno e VPS partire dalle evidenze storiche e mantenere aperte le verifiche di installazione, ripristino e copertura degli stop. Nessun intervento operativo autorizzato da questo checkpoint.
5. Per PL-06A ripartire dal verbale giorno 7 e dal calendario congelato. L’acquisizione resta sospesa finché copertura e perimetro dei contenitori non sono documentati.
6. Per il subentro, confrontare manifest e documento di consegna con i riferimenti SuperBot da una sessione indipendente autorizzata. Registrare separatamente il backup del server domestico e l’esito di recupero. Conservare tutte le fonti originali disponibili.
