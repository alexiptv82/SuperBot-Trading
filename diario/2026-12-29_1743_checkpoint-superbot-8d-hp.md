# Checkpoint SuperBot-Trading · 29/12/2026 17:43 Europe/Rome

## Fase 8D HP — GO LAB offline, feed e PAPER di mercato NO-GO

Il rapporto Codex della fase 8D HP, condiviso dall’utente nella conversazione di progetto il 29/12 e riscontrato in `EVX-Infinity-Fusion-Stato.md` v120, documenta una nuova candidata `d4051ee3dfe8`, tag locale `lab-8d-hp-offline`, derivata dalla `8db7156b09c6`. SHA e tag LAB sono riportati dall’operatore. Questo checkpoint ha verificato le fonti documentali e le due copie di continuità. Prove, dimostrazione, host e backup originali non sono stati riesaminati direttamente.

| Ambito | Esito riferito nel rapporto Codex |
| --- | --- |
| LAB e candidata | 23/23 test mirati superati, 630 combinazioni temporali, 17 payload decodificati e un rifiuto corretto su 18 payload di archivio. Decoder REST su archivio GO. Recupero supervisionato, sequenza e trasporto sintetici, funding simulato a mezzanotte e blocco in caso di funding mancante verificati. Decoder WebSocket UTA nativo ancora da qualificare. |
| Architettura HP | Infrastruttura primaria a costo incrementale zero. NTP Linux indipendente, WebSocket persistente, calibrazione REST V3 asincrona, controllo dell’età delle quotazioni alla ricezione e alla decisione, quarantena e recupero supervisionato. Architettura documentata e implementazione provata in LAB entro i limiti indicati sopra. Installazione operativa e collegamento al mercato fuori dal perimetro del rapporto. |
| Criterio temporale | La dimostrazione riferita da Codex è condizionata alla validità della decisione su candela chiusa per tutti gli offset compatibili e a un limite garantito dello scarto tra servizi Bitget. Tale garanzia quantitativa manca nelle risposte accessibili. Criterio alternativo solo diagnostico, soglia operativa di 250 ms invariata. Storico 8D: incertezza REST minima totale 272 ms e intersezione ottimistica 263 ms. Il limite remoto è distinto dalla soglia NTP locale di ±10 ms. |
| Integrità e vincoli | Backup sorgenti 344/344 e archivio evidenze 50/50 con manifest verificati secondo l’operatore, sullo stesso host. Copia fisicamente indipendente da attestare. Clean, dashboard e riserva Windows preservati secondo il rapporto. GO LAB e PAPER sintetico supervisionato. Feed operativo, PAPER con dati di mercato e promozione strategica NO-GO. |

## Profitability Lab — riconciliazione su campione noto

Secondo simulatore indipendente dal codice di replay con 100/100 righe d’ordine riconciliate, secondo Codex. Periodo gennaio–novembre 2026, 5.000 USDT virtuali per strategia ed esecuzione simulata a cinque minuti dalla decisione giornaliera. Commissioni, spread, slippage e funding inclusi.

| Strategia | Ingressi / chiuse | Netto realizzato (USDT) | Totale incluse aperte (USDT) | Profit factor | Drawdown max | Sotto stress (USDT) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Canale 40 | 12 / 10 | +236,03 | +418,44 | 3,81 | 2,73% | +413,22 |
| Trend 1 | 15 / 13 | +171,39 | +321,49 | 3,21 | 3,05% | +315,92 |

Canale 40 è il benchmark prioritario indicato nel rapporto. Trend 1 resta da osservare. La riconciliazione riguarda il calcolo su dati già esaminati. Validazione statistica indipendente, frequenza adatta all’intraday e redditività H24 restano da dimostrare. Le precedenti prove 8D appartengono alla rispettiva candidata e sono conservate nel diario. [Checkpoint 8D precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/52f8689e4b434ed134a8d6bb4eec6d96e849956c/diario/2026-12-29_1647_checkpoint-superbot-risultati-8d.md)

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

- Prima di questo checkpoint, `diario` era a `52f8689e4b434ed134a8d6bb4eec6d96e849956c` e i tre checkpoint più recenti di `STATO.md` coincidevano con la Libreria SuperBot v459. `main` verificato a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. [Commit diario precedente](https://github.com/alexiptv82/SuperBot-Trading/commit/52f8689e4b434ed134a8d6bb4eec6d96e849956c) · [Main](https://github.com/alexiptv82/SuperBot-Trading/commit/a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e)
- RC84 #80 è aperta in bozza, head `0e29a73a36f668643da4088178bacb8616a45ac0`. #85 Classici/Brain è aperta in bozza, head `ab7e0b7d991b8f4bd714fccfec23b09a936e6717`. Le PR Brain #118–#123 consultate sono aperte in bozza. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80) · [PR #85](https://github.com/alexiptv82/SuperBot-Trading/pull/85)
- Il resoconto RC84 documenta 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano da verificare dispositivo fisico, backend sulla VPS e copertura stop. TIME V3 ha riportato 0/4 misure entro 250 ms. Il precedente mark BTCUSDT PASS vale per il campione documentato, con qualifica del feed ancora aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512) · [Storico TIME V3](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-28_2346_checkpoint-superbot-time-v3-provider.md)

## Decisioni e ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e il registro EVX v120 per i rapporti 8D HP. Ripartire da `d4051ee3dfe8` e dalle evidenze attribuite alla candidata. Le conversazioni accessibili forniscono estratti e rapporti. Preservare baseline, storici, EventJournal e backup.
2. Riusare la risposta Bitget già ricevuta, come richiesto dall’utente. Evitare ticket duplicati e sonde REST identiche. Cercare offline schema e messaggi WS UTA rappresentativi. La singola cattura pubblica passiva proposta è preparata e subordinata a nuova autorizzazione. Anche il PASS del decoder lascerebbe aperta la garanzia temporale interservizio. Qualificazione e consenso distinti precedono qualsiasi pilota supervisionato con dati di mercato, esclusivamente PAPER.
3. Congelare regole e metriche e dimostrare indipendenza dei dati prima del confronto statistico. Usare la dashboard `20261229-2` entro la copertura Fold7 documentata, con traccia chiusa. Conservare la riserva Windows fino al termine concordato e al consenso esplicito.
4. Per RC84 o backup VPS rileggere i riscontri storici prima di qualsiasi verifica operativa separatamente autorizzata. Questo checkpoint aggiunge solo documentazione.
