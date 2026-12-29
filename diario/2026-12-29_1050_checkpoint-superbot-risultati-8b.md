# Checkpoint SuperBot-Trading · 29/12/2026 10:50 Europe/Rome

## Novità verificate nelle fonti

Il rapporto 8B trasmesso dall’utente il 29/12 alle 09:42 CET e registrato in EVX Infinity Fusion v105 supera lo stato di sola preparazione del [checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-29_0346_checkpoint-superbot-piano-8b.md). I risultati 8B sono attestati dal rapporto operatore e dal registro che lo riepiloga. Questa verifica documentale non ha rieseguito i test, interrogato l’host o risolto il tag locale in GitHub. Il resoconto sull’app Linux 20261228-6 condiviso di nuovo ripete verifiche già registrate.

| Ambito | Esito e fonte |
| --- | --- |
| Candidata 8B | GO LAB offline riferito per `6179161bf4e0` e tag locale `lab-8b-offline`, baseline 8A preservata. Cinque difetti corretti e 21 test finali superati, quattro con correzione delle fixture. Coperti stop loss, persistenza, quarantena, recupero supervisionato e notifiche simulate. Backup della candidata 332/332 file ed evidenze 50/50, secondo il rapporto. |
| Criterio temporale remoto | La revisione riporta 263 ms di intersezione per le quattro misure precedenti e due ricostruzioni compatibili distanti 255 ms, con limite di 250 ms. Nel modello alternativo offline: 49.149 combinazioni, 10.407 ammesse, 38.742 bloccate, zero ammissioni insicure nel modello verificato. Garanzie temporali REST/WebSocket Bitget ancora da dimostrare. |
| NTP Linux | Due nuovi campioni, +10,844 e +14,257 ms, superano la soglia locale vigente di ±10 ms. Rinnovi osservati e campioni rifiutati nelle regressioni offline. Il PASS precedente di 70 minuti resta circoscritto alla finestra osservata. La soglia NTP locale e il limite remoto di 250 ms sono misure distinte. |
| App e host | Contratto dei dieci indicatori e quattro risposte della candidata verificati offline in sola lettura, incluso il rifiuto della scrittura. Ricezione da parte di Claude Code, integrazione nella dashboard, prova Fold7 5G sul nuovo Linux e accensione integrale dell’host prima del login ancora da attestare. Motore scollegato dalla dashboard. |
| Autorizzazioni | GO per la candidata LAB e integrazione applicativa in sola lettura entro il mandato documentato. Feed Bitget e pilota PAPER con dati di mercato restano NO-GO. La finestra del 30/12 per il collaudo a freddo è una proposta da confermare esplicitamente. App Windows di riserva da mantenere almeno fino al 30/12 01:15:06 CET e fino alla conferma esplicita dell’utente. Nessun avvio di pilota, spegnimento o dismissione autorizzati da questo checkpoint. |

I cinque difetti riportati riguardano il timestamp preso dopo l’accodamento, la perdita di una discontinuità del feed dopo una nuova quotazione, la disconnessione tra validazione e decisione, la sessione scaduta durante l’ultimo controllo e la visualizzazione finanziaria senza indicatori obbligatori.

## Obiettivi e rischio PAPER

Sviluppare da Evolution X a Infinity Fusion un sistema con memoria, protezioni di rischio e pilota supervisionabile dall’app. Priorità al server domestico e al controllo dal telefono. Codex segue motore, feed e collaudo host. Claude Code segue app e notifiche, con prove simulate per Telegram. Tenere separati il motore legacy, il LAB e il futuro pilota. Budget incrementale di questo lavoro pari a zero.

| Portafoglio | Configurazione desiderata storica | Ultima evidenza disponibile |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot, scalp intraday | 7 posizioni nello snapshot del 12/11. Parametri correnti e copertura stop da verificare. |
| Toro / Bull | 1.000 USDT, 3 slot, ingressi più selettivi nella proposta #85 | 3 posizioni nello snapshot del 12/11. Parametri e posizioni correnti da verificare. |
| Brain | 2.000 USDT, 10 slot, DeepSeek, attesa ammessa, soglia equity proposta 450 USDT | Brain legacy distinto da Infinity Fusion. Limiti, posizioni e responsabilità del worker uscite da verificare. |

Leva storicamente desiderata 20–50×, size 350–400 USDT, TP vicini, SL con margine, cooldown all’avvio 15–30 minuti e nessuna chiusura forzata a mezzanotte. Sono preferenze storiche. L’applicazione effettiva richiede la configurazione in uso e dati di processo verificati. Il [riscontro del 12/11](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819) documenta 3/3 test isolati e controlli SQLite su copie temporanee.

## Servizi, backup e ripristino

- App Linux `20261228-6` già installata e verificata secondo l’operatore. Il rapporto 8A documenta 41 risposte HTTP 200 da Fold7, autenticazione e nuova biometria, riapertura dopo riavvio VM, recupero processo, SuperBot Clean sulla stessa release, backup protetto e zero invii Telegram reali. 21 prove sintetiche 8A al commit LAB `805866a2c2a5`, distinte dalle 21 prove 8B. [Checkpoint fase 8A](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-29_0244_checkpoint-superbot-app-linux-fase-8a.md)
- Ultima diagnosi VPS documentata il 27/12. Filesystem di sistema al 100%, processi legacy Brain EVX e dashboard osservati, errori di pubblicazione e altre automazioni, Infinity Fusion PAPER inattivo. Stato attuale dei servizi VPS e delle posizioni aperte da verificare separatamente. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-29_0346_checkpoint-superbot-piano-8b.md)
- Backup del 19/12 secondo rapporto conservato in Libreria v422 e riscontro utente. Due copie fisiche, 263 archivi cifrati verificati, prova di ripristino di 42/42 database, EventJournal e memoria AI verificati, un file vuoto assente. Sul PC PowerShell ha restituito `ESITO: VERIFICA OK` per la copia cifrata della chiave age e il confronto della chiave pubblica è coincidente. Questo riscontro riguarda la copia sul PC. Il backup sulla VPS, la decifratura dell’archivio originale PL-01B, il ripristino applicativo completo e la copertura dei dati successivi restano da attestare. Preservare storici e EventJournal.
- Il backup esterno è preparato su `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45` e risulta non installato. Lo ZIP LAB del 22/12 risulta presente in Libreria con 240/240 impronte del manifest verificate da rapporto. La copia fisica indipendente dello ZIP resta da attestare. [Commit del ramo backup](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45)

## GitHub e prove storiche

- `diario` prima di questo checkpoint era a `6713bea7344df323bffe8aa96557e965741fb72c`. `main` verificato a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. I tre checkpoint più recenti di `STATO.md` coincidevano con la Libreria SuperBot v453 prima dell’aggiornamento. [Commit diario precedente](https://github.com/alexiptv82/SuperBot-Trading/commit/6713bea7344df323bffe8aa96557e965741fb72c) · [Main](https://github.com/alexiptv82/SuperBot-Trading/commit/a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e)
- RC84 #80 è aperta in bozza, head `0e29a73a36f668643da4088178bacb8616a45ac0`. #85 Classici/Brain è aperta in bozza, head `ab7e0b7d991b8f4bd714fccfec23b09a936e6717`. Le PR Brain #118–#123 consultate sono aperte in bozza. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80) · [PR #85](https://github.com/alexiptv82/SuperBot-Trading/pull/85)
- Il resoconto RC84 documenta 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano da verificare dispositivo fisico, backend sulla VPS e copertura stop. TIME V3 ha riportato 0/4 misure entro 250 ms. Il precedente mark BTCUSDT PASS vale per il campione documentato, con qualifica del feed ancora aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512) · [Storico TIME V3](https://github.com/alexiptv82/SuperBot-Trading/blob/6713bea7344df323bffe8aa96557e965741fb72c/diario/2026-12-28_2346_checkpoint-superbot-time-v3-provider.md)

## Ripresa

1. Aprire `STATO.md` e l’ultima sezione di `ULTIMO-STATO-SUPERBOT.md`. Per dettaglio 8B usare il rapporto operatore riportato in `EVX-Infinity-Fusion-Stato.md` v105 e le prove riferite alla candidata locale `6179161bf4e0`. Le conversazioni consultabili sono estratti di contesto e il riepilogo non è una trascrizione integrale.
2. Partire dal blocco NTP locale. Qualificare rinnovi e freschezza entro ±10 ms con diagnosi mirata, conservando configurazione e risultati storici. Accertare separatamente le garanzie temporali REST/WS e il rispetto dei 250 ms. Nessun allentamento tacito o nuova prova Bitget senza autorizzazione separata. Dopo PASS dei prerequisiti e consenso distinto, qualificare BTCUSDT ed ETHUSDT e valutare un pilota supervisionato esclusivamente PAPER.
3. In parallelo proseguire con Claude Code su indicatori in sola lettura, prova Fold7 5G Linux e coordinamento del collaudo fisico a freddo. Attendere conferma della finestra e possibilità di recupero fisico. Applicare la condizione di coesistenza Windows documentata.
4. Per riprendere RC84 o backup VPS rileggere le fonti storiche e verificare stato effettivo, copertura stop e recuperabilità senza esporre materiale sensibile. Conservare storici, EventJournal e backup. Questo checkpoint riguarda solo documentazione.
