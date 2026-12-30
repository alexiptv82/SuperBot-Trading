# Checkpoint SuperBot-Trading · 30/12/2026 01:51 Europe/Rome

## Arena Bitget · primo tentativo arrestato, storico H4 completato

Fonte documentale: rapporti Codex e Claude Code condivisi dall’utente nella conversazione EVX e conservati nel registro privato EVX-Infinity-Fusion-Stato.md v146. Consultati il registro e gli estratti disponibili della conversazione. Orari, contatori e prove operative restano attestazioni dei rapporti. Log, payload e host originali non sono stati riletti direttamente e i test non sono stati rieseguiti. [Checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/67cd709c3680cdbc3233316ce242ebec6a7f9a45/diario/2026-12-30_0047_checkpoint-superbot-arena-fold7-okx.md)

| Stato | Riscontro |
| --- | --- |
| Tentativo iniziale | Servizi avviati alle 00:41:28 CET, primo GET alle 00:50:15, arresto automatico alle 00:50:19 secondo Codex. 10 GET HTTP 200, 105.560 byte, storico H4 di 539 candele chiuse su 725 per ciascuno dei due mercati. Zero barre operative confermate, zero operazioni simulate, nessun risultato economico. Journal e risposte conservati secondo i rapporti. |
| Diagnostica e backfill completati | Sonda Classic da singola risposta fermata su BTC con 538/725, una GET. Prova storica paginata successiva con due GET autorizzate, entrambe HTTP 200, 966 ms complessivi, costo zero e sonda arrestata. Per BTCUSDT ed ETHUSDT, 186 candele recuperate ciascuno, 725/725 chiuse, sovrapposizioni identiche 6/6 per mercato, zero buchi, duplicati o discordanze OHLCV/controvalore. Il totale noto di questo percorso è 13 GET (10 + 1 + 2). |
| Candidata preparata | `67db1d8a64e6`, SHA breve riportato da Codex, 13/13 verifiche offline PASS e verifica pacchetto/backup 32/32 file riferita. Quattro strategie congelate e warm-up di 120 giorni. GO tecnico all’Arena di ricerca. Nuova campagna riferita spenta e nuovo GO utente per questa candidata ancora da attestare. A un eventuale avvio, verificare freschezza e continuità delle ultime candele chiuse. |
| Decisioni e limiti | Il GO precedente riguardava Arena con dati pubblici e capitale virtuale. Codex ha espresso GO territoriale sul perimetro di ricerca in base ai chiarimenti individuali. Il riscontro formale richiesto dall’utente a Compliance/Legal resta atteso secondo il registro. La nuova autorizzazione richiesta riguarda fino a 1.258 GET separate dalle 13 pregresse, 64 MiB, 24 ore e 12 minuti, quattro conti da 5.000 USDT virtuali ciascuno e costo zero. |
| OKX | Riserva `4c5f241ab395`, preflight 13/13 secondo Codex, con storico H4 e funding della campagna ancora da qualificare. Campagna 24H separata, avvio e autorizzazione da attestare. |
| App e servizi | Ultima dashboard installata riferita `20261229-3`, con biometria conservata, backup e rollback a `-2` pronti. Ponte in sola lettura collaudato in isolamento. La campagna effettiva via ponte, lo stress ×1,5, lo stato Conclusa e il formato Fold7 chiuso restano da attestare. `-4` preparata e verificata secondo Codex, installazione da autorizzare e verificare. Stato della riserva Windows oltre la finestra documentata da attestare, con consenso esplicito richiesto per la dismissione. |

Feed operativo, PAPER con dati di mercato nel motore attuale, Demo autenticato e LIVE restano **NO-GO**. Arena è ricerca a capitale virtuale. L’Esempio nell’app mostra valori sintetici.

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
- GitHub verificato prima della scrittura. `diario` a `67cd709c3680cdbc3233316ce242ebec6a7f9a45`, `main` a `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. RC84 #80 aperta in bozza con head `0e29a73a36f668643da4088178bacb8616a45ac0`. Le PR Brain #118–#123 restano riferimenti alla preparazione offline, con elenco corrente consultato. [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80)
- RC84, dal resoconto storico della PR. 2/2 job offline, 7.003 PASS backend, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano aperti dispositivo fisico, backend sulla VPS e copertura stop. La fase 8C e i collaudi della dashboard sono nel checkpoint precedente. TIME V3 ha riportato 0/4 entro 250 ms e la qualificazione del feed resta aperta. [Resoconto RC84](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)

## Ripresa

1. Aprire `STATO.md`, `ULTIMO-STATO-SUPERBOT.md` e la versione corrente del registro EVX. Conservare il GO utente precedente, i chiarimenti originali e l’eventuale risposta formale nel registro privato. Verificare il nuovo GO riferito espressamente a `67db1d8a64e6` prima di registrare una ripartenza autorizzata.
2. Registrare un riavvio e un primo ciclo solo a fronte di evidenza effettiva. Tenere separati i 13 GET pregressi e il budget della nuova campagna. Preservare strategie, warm-up, protezioni, journal, dati e prove. Qualificare OKX separatamente. Per il motore operativo ripartire dai prerequisiti 8F e dalla garanzia temporale.
3. Per la dashboard ripartire da `-3` e verificare i soli casi Fold7 aperti, poi il ponte con una campagna effettiva se autorizzata. Trattare pacchetto `-4`, eventuale installazione e dismissione della riserva come decisioni distinte. Per RC84 e VPS partire dalle fonti storiche prima di eventuali verifiche operative autorizzate separatamente.
