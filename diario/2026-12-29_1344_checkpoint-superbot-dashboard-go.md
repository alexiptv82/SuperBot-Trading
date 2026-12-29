# Checkpoint SuperBot-Trading · 29/12/2026 13:44 Europe/Rome

## Dashboard 20261229-2: autorizzazione inoltrata, esecuzione in attesa

Il 29/12 Claude Code ha riferito il collaudo su PC della dashboard `20261229-2`. La conversazione di progetto accessibile riporta l’autorizzazione dell’utente intorno alle 13:35 CET e il successivo inoltro a Codex. Il registro privato `EVX-Infinity-Fusion-Stato.md` v113 distingue il GO dalla messa in servizio. Ultima versione in VM attestata dai rapporti: **`20261229-1`**. Installazione `-2`, rollback effettivo e collaudo Fold7 attendono il rapporto di Codex.

| Stato | Dettaglio |
| --- | --- |
| Collaudato su PC secondo Claude | `-2`: 54/54 prove interfaccia, 109/109 Chrome con viewport Fold simulate e 122/122 server. Il conteggio Chrome riguarda una serie di casi rieseguita dopo le correzioni. Nessuna prova diretta eseguita durante questo checkpoint. |
| Modifiche della candidata | Home con netto, lordo, costi e avvisi prioritari, performance settimanale, operazioni chiuse con parametri completi e filtro notifiche per gravità. Corretti segno del funding pagato e valore mancante della curva equity per chiusure simultanee. Server e contratto invariati secondo il confronto riportato. |
| Autorizzato e inoltrato | Backup aggiornato con verifica, installazione `-2` e verifiche su privilegi e accesso privato, rollback reale alla `-1` con verifica e successiva reinstallazione `-2`. Attivare solo dopo la sequenza la registrazione temporanea, limitata ai metadati indispensabili e priva di corpi o dati di autenticazione. |
| Attività aperte | Attendere conferma effettiva di Codex prima della prova sul Fold7. Dovranno essere attestati 5G sul nuovo Linux, riconnessione, biometria, schermate e notifiche simulate. Riserva Windows, Clean e motore operativo seguono i vincoli 8C. |

[Checkpoint 8C precedente e verifica documentale](https://github.com/alexiptv82/SuperBot-Trading/blob/fcfa7816410c6450a6c64eb6072721768727959d/diario/2026-12-29_1247_checkpoint-superbot-risultati-8c.md)

## Stato corrente e novità 8C

Il rapporto Codex della fase 8C, condiviso dall’utente nella conversazione di progetto e registrato in `EVX-Infinity-Fusion-Stato.md` v111, riporta GO per il LAB offline e per la dashboard Linux `20261229-1` installata. Feed operativo Bitget e pilota PAPER con dati di mercato restano **NO-GO**. I risultati qui sotto provengono dai rapporti degli operatori. Il checkpoint ha verificato le fonti documentali disponibili senza rieseguire i test, leggere registri grezzi o risolvere la candidata LAB su GitHub.

| Ambito | Esito documentato |
| --- | --- |
| NTP Linux | Dopo un nuovo scarto di +48,001 ms, Codex riferisce di aver ridotto l’intervallo massimo degli aggiornamenti da 2.048 a 64 s, con modifica reversibile. Soglia ±10 ms, Windows Time e Hyper-V invariati. Su 10 campioni, i primi due erano fuori soglia e otto rinnovi automatici consecutivi sono rientrati. Massimo assoluto degli ultimi cinque 2,184 ms, ultimo −0,308 ms. PASS nella finestra osservata, stabilità H24 da monitorare. |
| Candidata motore | `b69391f98594`, tag riportato `lab-8c-offline`, 14/14 regressioni PASS. Corrette due ammissioni temporali nella verifica della risposta di mercato e del mark indipendente. I tempi sono controllati singolarmente anche nel recupero dal journal. Guardian, stop loss e recupero verificati con posizione virtuale aperta, inclusa chiusura SL simulata dopo disconnessione. Copia sorgente 333/333 ed evidenze 49/49 verificate secondo il rapporto. |
| Dashboard | Installazione autorizzata della `20261229-1` nella VM riportata come completata, backup e rollback a `20261228-6` verificati. Contratto in sola lettura con 10 indicatori e 4/4 risposte JSON PASS. Clean invariato, motore scollegato, accesso privato. Collaudo Fold7 della versione installata affidato a Claude Code e ancora aperto, incluso 5G sul nuovo Linux. Per la candidata distinta `20261229-2` vale l’autorizzazione circoscritta descritta sopra. |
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

- `diario` prima di questo checkpoint era a `fcfa7816410c6450a6c64eb6072721768727959d`. `main` verificato a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. I tre checkpoint più recenti di `STATO.md` coincidevano con la Libreria SuperBot v455 prima dell’aggiornamento. [Commit diario precedente](https://github.com/alexiptv82/SuperBot-Trading/commit/fcfa7816410c6450a6c64eb6072721768727959d) · [Main](https://github.com/alexiptv82/SuperBot-Trading/commit/a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e)
- RC84 #80 è aperta in bozza, head `0e29a73a36f668643da4088178bacb8616a45ac0`. #85 Classici/Brain è aperta in bozza, head `ab7e0b7d991b8f4bd714fccfec23b09a936e6717`. Le PR Brain #118–#123 consultate sono aperte in bozza. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80) · [PR #85](https://github.com/alexiptv82/SuperBot-Trading/pull/85)
- Il resoconto RC84 documenta 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano da verificare dispositivo fisico, backend sulla VPS e copertura stop. TIME V3 ha riportato 0/4 misure entro 250 ms. Il precedente mark BTCUSDT PASS vale per il campione documentato, con qualifica del feed ancora aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512) · [Storico TIME V3](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-28_2346_checkpoint-superbot-time-v3-provider.md)

## Decisioni e ripresa

1. Aprire `STATO.md`, l’ultima sezione di `ULTIMO-STATO-SUPERBOT.md` e il registro EVX v113 per i rapporti 8C e dashboard. Le conversazioni accessibili forniscono estratti e rapporti, senza una trascrizione integrale. Preservare baseline, storici, EventJournal e backup.
2. Attendere la ricevuta operativa Codex per la sequenza `-2 → -1 → -2`, con backup e verifiche. Dopo conferma, Claude può coordinare la prova unica Fold7 su versione e rete effettive. App Windows di riserva fino al 30/12/2026 01:15:06 CET e fino al consenso esplicito alla dismissione. L’avvio autonomo dell’app dopo accensione manuale è documentato. Un eventuale nuovo ciclo per dimostrare l’avvio senza sessione richiede autorizzazione propria.
3. Monitorare NTP dopo il PASS nella finestra osservata. Recuperare il quesito Bitget già preparato e tenere distinti ±10 ms locali e 250 ms remoti. Nuove prove sul feed dopo verifica dei prerequisiti e nuova autorizzazione. Feed Bitget e PAPER con dati di mercato restano NO-GO. Dopo qualificazione e consenso distinto, valutare un pilota supervisionato esclusivamente PAPER. Nessuna API a pagamento.
4. Per RC84 o backup VPS rileggere i riscontri storici prima di qualsiasi verifica operativa separatamente autorizzata. Questo checkpoint aggiunge solo documentazione.
