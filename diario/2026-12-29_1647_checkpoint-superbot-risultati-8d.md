# Checkpoint SuperBot-Trading · 29/12/2026 16:47 Europe/Rome

## Fase 8D conclusa in LAB offline

Il rapporto Codex della fase 8D, condiviso dall’utente nella conversazione di progetto e riepilogato nel registro privato `EVX-Infinity-Fusion-Stato.md` v119, documenta **GO LAB offline e NO-GO per il feed nativo Bitget e il pilota PAPER con dati di mercato**. Sostituisce lo stato di sola preparazione del checkpoint precedente. Il checkpoint ha riscontrato rapporto e decisioni nelle fonti accessibili. Commit e tag LAB sono riportati dall’operatore. Test, host, log e archivi originali non sono stati riesaminati direttamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/2a102713d7fd83eb0d723495f417110afb5eeda6/diario/2026-12-29_1551_checkpoint-superbot-fold7-8d.md)

| Ambito | Esito riportato |
| --- | --- |
| Candidata e prove | `8db7156b09c6`, tag `lab-8d-offline`, 16 test mirati superati cumulativamente dopo la correzione di nove errori nel banco di prova. Coperti WebSocket persistente sintetico, gap, disconnessione e riconnessione, quarantena, recupero supervisionato, stop loss con posizione virtuale e contratto dashboard in sola lettura. Copia sorgente 336/336 file, evidenze 54/54 verificate. |
| Pilota sintetico | Arresto automatico dopo 420 s virtuali, 144 letture sintetiche, 10.000 USDT simulati e zero operazioni forzate. Questi parametri riguardano il test e non fissano il capitale del futuro PAPER. |
| Tempo e feed | Ultimo NTP Linux +1,056 ms entro ±10 ms. REST: incertezza minima totale osservata 272 ms e intersezione ottimistica 263 ms rispetto a 250 ms. Il precedente 270 ms era una misura grezza, prima dei 2 ms aggiuntivi. WebSocket persistente migliora la ricezione, con garanzie di sincronizzazione interservizio ancora da dimostrare. Metodo alternativo condizionato predisposto, con applicabilità da dimostrare. Soglie invariate. |
| Decisione Bitget | L’utente conferma che l’assistenza ha già risposto la sera precedente e chiede di evitare richieste duplicate. La risposta riportata raccomanda REST V3 per calibrare l’orologio e WebSocket per i dati. Il testo accessibile non attesta un limite numerico garantito per lo scarto fra timestamp di REST, WebSocket e mark. Confrontare il quesito 8D con la risposta già disponibile. Evitare nuove richieste e prove REST identiche. |

**Profitability Lab esplorativo**, secondo il rapporto Codex. Campione storico già noto, 125 ingressi, 118 chiuse, 7 posizioni residue. Saldi simulati separati di 5.000 USDT ciascuno. I valori riportati sono al netto degli oneri simulati e includono le residue. Trend 1 è indicata per ulteriore osservazione. L’assenza di un holdout indipendente documentato mantiene aperta la validazione fuori campione. Nessuna strategia promossa.

| Strategia | Netto simulato (USDT) | Profit factor | Drawdown |
| --- | ---: | ---: | ---: |
| Canale 40 | +416,74 | 3,72 | 2,73% |
| Trend 1 | +320,38 | 3,22 | 3,02% |
| Momentum 2 | +227,66 | 1,33 | 2,96% |
| Rotation 2 | +123,78 | 1,31 | 1,46% |
| Pullback 1 | −22,04 | 0,89 | 2,89% |

## Dashboard Linux e Fold7

La dashboard `20261229-2` ha il **GO per l’uso sul Fold7**. Il rapporto finale e la rettifica di Claude Code, condivisi nella conversazione di progetto e riportati nel registro privato `EVX-Infinity-Fusion-Stato.md` v119, che conserva il rapporto originale, attestano impronta, Dimostrazione e riconnessione. Le fonti documentali sono state consultate durante il checkpoint. I test su Fold7 e sulla VM non sono stati rieseguiti.

- **Diagnostica chiusa.** Codex ha disattivato la registrazione temporanea alle 14:43:20 CET secondo il rapporto. Il controllo successivo su pagine, accesso, servizi, avvio automatico e privilegi è riportato come riuscito.
- **Copertura del collaudo.** Claude vedeva un elenco di pagine note. L’assenza di errori osservati si riferisce a quell’elenco, che comprende i percorsi chiave del GO. Il rapporto non documenta la rete effettiva 5G né tutti i viewport e filtri. Il timeout HTTPS del precedente controllo da PC resta senza causa accertata. Non serve ripetere il collaudo già superato.
- **Installazione e rollback.** I rapporti Codex e Claude attestano lo stesso ciclo `-2 → -1 → -2`, con backup SQLite verificato e registrazione biometrica conservata. Le prove su PC precedenti sono 54/54 interfaccia, 109/109 Chrome su viewport simulate e 122/122 server, secondo Claude. [Checkpoint del rollback](https://github.com/alexiptv82/SuperBot-Trading/blob/e32180907a0f0f8b933de38782b3e92488cc1bbf/diario/2026-12-29_1450_checkpoint-superbot-dashboard-rollback.md)
- **Servizi e vincoli.** Windows resta attiva come riserva fino al 30/12/2026 01:15:06 CET e fino al consenso esplicito alla dismissione. Clean invariato secondo i rapporti, motore scollegato dalla dashboard e Telegram simulato. Feed Bitget e pilota PAPER con dati di mercato restano **NO-GO**. La Dimostrazione verifica l’app.

## Riscontri storici della fase 8C

Il rapporto Codex della fase 8C, condiviso dall’utente nella conversazione di progetto e registrato in `EVX-Infinity-Fusion-Stato.md` v111, riporta GO per il LAB offline e per la dashboard Linux `20261229-1` installata. Feed operativo Bitget e pilota PAPER con dati di mercato restano **NO-GO**. I risultati qui sotto provengono dai rapporti degli operatori. Il checkpoint ha verificato le fonti documentali disponibili senza rieseguire i test, leggere registri grezzi o risolvere la candidata LAB su GitHub.

| Ambito | Esito documentato |
| --- | --- |
| NTP Linux | Dopo un nuovo scarto di +48,001 ms, Codex riferisce di aver ridotto l’intervallo massimo degli aggiornamenti da 2.048 a 64 s, con modifica reversibile. Soglia ±10 ms, Windows Time e Hyper-V invariati. Su 10 campioni, i primi due erano fuori soglia e otto rinnovi automatici consecutivi sono rientrati. Massimo assoluto degli ultimi cinque 2,184 ms, ultimo −0,308 ms. PASS nella finestra osservata, stabilità H24 da monitorare. |
| Candidata motore | `b69391f98594`, tag riportato `lab-8c-offline`, 14/14 regressioni PASS. Corrette due ammissioni temporali nella verifica della risposta di mercato e del mark indipendente. I tempi sono controllati singolarmente anche nel recupero dal journal. Guardian, stop loss e recupero verificati con posizione virtuale aperta, inclusa chiusura SL simulata dopo disconnessione. Copia sorgente 333/333 ed evidenze 49/49 verificate secondo il rapporto. |
| Dashboard nella 8C | La `20261229-1` fu installata nella VM e il rollback a `20261228-6` documentato. Contratto in sola lettura con 10 indicatori e 4/4 JSON PASS. Il ciclo successivo `-2 → -1 → -2` è documentato sopra. |
| Avvio host | Il 29/12 l’utente ha autorizzato l’anticipo del singolo collaudo e ha confermato l’accensione manuale. Codex e Claude riferiscono lo stesso ciclo. VM, Clean e app Linux sono ripartiti, con accesso Fold7 via Wi-Fi prima dello sblocco manuale di Windows, 13 HTTP 200, biometria 2/2 ed evidenze 16/16 secondo Codex. L’apertura automatica di una sessione Windows rende inconclusivo l’avvio senza alcuna sessione. Ripristino dopo perdita di alimentazione da verificare. La precedente proposta del 30/12 non vale come autorizzazione per un altro ciclo. |
| Feed Bitget | Intersezione TIME V3 riportata di 263 ms rispetto al limite remoto di 250 ms, distinto dalla soglia NTP locale. Servono garanzie temporali verificabili tra REST, WebSocket e mark. Quesito tecnico al provider e protocollo condizionato predisposti secondo Codex. Invio del quesito e nuove prove da attestare. Nessuna nuova connessione Bitget o ordine riportati per 8C. |

Prove storiche distinte. La fase 8B aveva GO LAB offline per `6179161bf4e0`, 21 test e 49.149 combinazioni sintetiche con zero ammissioni insicure nel modello verificato. Il risultato resta riferito a quella candidata e a quel modello. [Checkpoint 8B](https://github.com/alexiptv82/SuperBot-Trading/blob/fcfa7816410c6450a6c64eb6072721768727959d/diario/2026-12-29_1050_checkpoint-superbot-risultati-8b.md)

## Obiettivi e rischio PAPER

Sviluppare da Evolution X a Infinity Fusion un sistema con memoria, protezioni di rischio e pilota supervisionabile dall’app. Priorità al server domestico e al controllo dal telefono. Codex segue motore, feed e collaudo host. Claude Code segue app e notifiche, con prove simulate per Telegram. Tenere separati il motore legacy, il LAB e il futuro pilota. Budget incrementale di questo lavoro pari a zero.

| Portafoglio | Configurazione desiderata storica | Ultima evidenza disponibile |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot, scalp intraday | 7 posizioni nello snapshot del 12/11. Parametri correnti e copertura stop da verificare. |
| Toro / Bull | 1.000 USDT, 3 slot, ingressi più selettivi nella proposta #85 | 3 posizioni nello snapshot del 12/11. Parametri e posizioni correnti da verificare. |
| Brain | 2.000 USDT, 10 slot, DeepSeek, attesa ammessa, soglia equity proposta 450 USDT | Brain legacy distinto da Infinity Fusion. Limiti, posizioni e responsabilità del worker uscite da verificare. |

Leva storicamente desiderata 20–50×, size 350–400 USDT, TP vicini, SL con margine, cooldown all’avvio 15–30 minuti e nessuna chiusura forzata a mezzanotte. Sono preferenze storiche. L’applicazione effettiva richiede la configurazione in uso e dati di processo verificati. Il [riscontro del 12/11](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819) documenta 3/3 test isolati e controlli SQLite su copie temporanee.

## Servizi, backup e ripristino

- La precedente app Linux `20261228-6` era stata installata e collaudata secondo l’operatore. È la versione di rollback per la dashboard 8C. Il rapporto 8A documenta 41 risposte HTTP 200 da Fold7, autenticazione e nuova biometria, riapertura dopo riavvio VM, recupero processo, SuperBot Clean sulla stessa release, backup protetto e zero invii Telegram reali. 21 prove sintetiche 8A al commit LAB `805866a2c2a5`, distinte dalle 21 prove 8B. [Checkpoint fase 8A](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-29_0244_checkpoint-superbot-app-linux-fase-8a.md)
- Ultima diagnosi VPS documentata il 27/12. Filesystem di sistema al 100%, processi legacy Brain EVX e dashboard osservati, errori di pubblicazione e altre automazioni, Infinity Fusion PAPER inattivo. Stato attuale dei servizi VPS e delle posizioni aperte da verificare separatamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-29_0346_checkpoint-superbot-piano-8b.md)
- Backup del 19/12 secondo rapporto conservato in Libreria v422 e riscontro utente. Due copie fisiche, 263 archivi cifrati verificati, prova di ripristino di 42/42 database, EventJournal e memoria AI verificati, un file vuoto assente. Sul PC PowerShell ha restituito `ESITO: VERIFICA OK` per la copia cifrata della chiave age e il confronto della chiave pubblica è coincidente. Questo riscontro riguarda la copia sul PC. Il backup sulla VPS, la decifratura dell’archivio originale PL-01B, il ripristino applicativo completo e la copertura dei dati successivi restano da attestare. Preservare storici e EventJournal.
- Il backup esterno è preparato su `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45` e risulta non installato. Lo ZIP LAB del 22/12 risulta presente in Libreria con 240/240 impronte del manifest verificate da rapporto. La copia fisica indipendente dello ZIP resta da attestare. [Commit del ramo backup](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45)

## GitHub e prove storiche

- Prima di questo checkpoint, `diario` era a `2a102713d7fd83eb0d723495f417110afb5eeda6` e i tre checkpoint più recenti di `STATO.md` coincidevano con la Libreria SuperBot v458. `main` verificato a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. [Commit diario precedente](https://github.com/alexiptv82/SuperBot-Trading/commit/2a102713d7fd83eb0d723495f417110afb5eeda6) · [Main](https://github.com/alexiptv82/SuperBot-Trading/commit/a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e)
- RC84 #80 è aperta in bozza, head `0e29a73a36f668643da4088178bacb8616a45ac0`. #85 Classici/Brain è aperta in bozza, head `ab7e0b7d991b8f4bd714fccfec23b09a936e6717`. Le PR Brain #118–#123 consultate sono aperte in bozza. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80) · [PR #85](https://github.com/alexiptv82/SuperBot-Trading/pull/85)
- Il resoconto RC84 documenta 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano da verificare dispositivo fisico, backend sulla VPS e copertura stop. TIME V3 ha riportato 0/4 misure entro 250 ms. Il precedente mark BTCUSDT PASS vale per il campione documentato, con qualifica del feed ancora aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512) · [Storico TIME V3](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-28_2346_checkpoint-superbot-time-v3-provider.md)

## Decisioni e ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e, per il rapporto 8D e il chiarimento sul supporto, il registro EVX v119. Ripartire dalla candidata riportata `8db7156b09c6` con i relativi backup e test. Le conversazioni accessibili forniscono estratti e rapporti. Preservare baseline, storici, EventJournal e backup.
2. Confrontare la risposta Bitget già ricevuta con il quesito in archivio. Analizzare offline un’alternativa se le garanzie restano insufficienti. Tenere distinti ±10 ms NTP locali e 250 ms remoti. Eventuali modifiche al criterio richiedono motivazione, revisione indipendente e consenso esplicito. Prove sul trasporto nativo solo dopo prerequisiti e nuova autorizzazione. Pilota supervisionato esclusivamente PAPER solo dopo qualificazione e consenso distinto.
3. Per il Profitability Lab, congelare regole e metriche e dimostrare indipendenza dei dati prima di un nuovo confronto. Per la dashboard, usare la `20261229-2` con GO sul Fold7 entro la copertura documentata. Traccia chiusa. Conservare la riserva Windows fino al termine concordato e al consenso esplicito.
4. Per RC84 o backup VPS rileggere i riscontri storici prima di qualsiasi verifica operativa separatamente autorizzata. Questo checkpoint aggiunge solo documentazione.
