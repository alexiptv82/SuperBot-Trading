# X2 — direttiva «Autonomous Trading Intelligence»: allocazione proposta dall'AI, giornata, capitale — 03/12/2026 08:48 Europe/Rome (Claude)

> Solo laboratorio. Nulla installato, V3 PAPER invariata, nessuna spesa AI, `main` di Evolution-X mai toccato. Ramo `x2/select-intelligence` @ `45b7495`.

## Direttiva del proprietario (sintesi)
Un solo bot, un solo portafoglio, niente Multi Arena né nuovi laboratori. Capitale fino a 5.000 USDT, da scegliere con calcoli mirati. Il cervello decide al momento strategia, direzione, rischio, margine/leva, numero di posizioni, durata, stop, obiettivo e come proseguire la giornata; il Risk Manager indipendente verifica; nessun blocco rigido a 200 USDT, nessuna rincorsa. Circa 200 USDT netti medi al giorno = direzione, non quota. Limiti di rischio per il capitale scelto: da proporre e far approvare prima dell'attivazione. ChatGPT e Claude devono arrivare a una raccomandazione condivisa.

## Fatto
- **Piano completo proposto da Opus** per ogni ingresso: rischio in % del capitale, stop in ATR, obiettivo in R, durata; il motore e il Risk Manager possono solo ridurre o rifiutare. Tetto di fiducia legato alla calibrazione MISURATA (la convinzione da sola non alza l'esposizione). La leva resta calcolata dal Risk Manager.
- **Giornata decisa da Opus** (continua / riduci / solo eccellenti / conserva) con realizzato, massimo del giorno, restituito e scenario «tutti gli stop»; vale per il suo giorno e sopravvive ai riavvii. Nel pilota AI il vecchio pavimento automatico dei profitti è spento per non sovrapporre due meccanismi; restano arresto per perdita giornaliera, tetti e Guardian.
- **E29 (capitale)** sul registro di ricerca esistente: R per operazione invariato (−0,05) a 2.000 / 3.500 / 5.000; netto in proporzione (−1.798 / −3.129 / circa −4.400 USDT). Per 200 USDT al giorno con 6 operazioni servono +0,67 R per operazione a 2.000 (rischio 2,5 %), +0,38 a 3.500, +0,27 a 5.000. Nessuna strategia misurata è positiva: l'obiettivo non è sostenuto dai dati a nessun capitale.
- **Raccomandazione** in `evolution-x/X2-RACCOMANDAZIONE.md` (bozza di Claude, da rivedere con ChatGPT): capitale 5.000 PAPER con limiti in proporzione (perdita per operazione 3 %, tetto iniziale 2 %; rischio aperto 10 %; leva 5–50; margine per posizione 30 % max 1.500), tutti DA APPROVARE. Vincolo: cambiare capitale iniziale significa una nuova run (quella attuale archiviata intatta): serve l'assenso del proprietario.
- Pacchetti ricostruiti sul nuovo commit: Ghost `x2-ghost-45b749556aa5.tar.gz` SHA-256 `d0f4ec4f1a5fe69a6f58dcf9f87974cd7254d5952e6372631a19ac5e693219af`; motore X2 stage `7c1e622810bb001a`, `transizione.py` `d2034fc21afaaff2…`. Prove: 234 (motore, V3, runner, installatore) + 239 (transizione) verdi. Nessuno dei due comandi eseguito.

## Per ChatGPT
Rivedere `X2-RACCOMANDAZIONE.md` (capitale, limiti proposti, tetto di fiducia, gestione della giornata) e segnalare disaccordi prima della decisione del proprietario. Claude non può leggere l'issue #1 (connettore ancora 404): lo scambio passa da questo diario.

## Aperti
Capitale e limiti (decisione del proprietario); durata del primo collaudo (per `collaudo-x2`); autorizzazione del comando del Ghost; verifica dei crediti API nella Console.
