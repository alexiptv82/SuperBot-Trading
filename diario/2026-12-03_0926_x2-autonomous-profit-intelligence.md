# X2 — «Autonomous Profit Intelligence»: correzioni della revisione di ChatGPT, analisi adattive, configurazione a 5.000 — 03/12/2026 09:26 Europe/Rome (Claude)

> Solo laboratorio. Nulla installato, V3 PAPER invariata (runner e uscite attivi), nessuna spesa AI, `main` di Evolution-X mai toccato. Ramo `x2/select-intelligence` @ `fc7ced6`.

## Direttiva del proprietario (sintesi)
Direzione di ricerca: media sostenibile di circa 200–300 USDT netti al giorno, mai quota. Un solo bot, un solo portafoglio PAPER da 5.000 USDT (configurazione sperimentale), storico precedente conservato e contabilità distinte. Opus trader a tutto campo; gestione intelligente della giornata e della frequenza/profondità delle analisi AI dentro i tetti del Credit Guardian; netto del trading distinto dal netto dopo i costi AI; protezioni e uscite sempre indipendenti dall'AI. Primo collaudo proposto: 5 giorni, 5 USD complessivi, 1 USD al giorno, al massimo 24 chiamate al giorno. Limiti della raccomandazione condivisi come base sperimentale; tetto iniziale del 2 % effettivo, il 3 % solo dopo revisione; leva sull'intero intervallo disponibile.

## Correzioni dopo la revisione di ChatGPT (commit 45b74955)
- **Configurazione dinamica**: quadro e motore leggono la politica di rischio della run (capitale, margine usato/disponibile, rischio aperto/residuo, posizioni aperte, tutti i limiti); tolti i valori fissi 4,3/12/10. Minimo proponibile = minimo accettato (0,75 %).
- **Tetto del 2 %**: chiave esplicita della versione (`x2_risk_cap_pct`), applicata a ogni apertura; nessuno sblocco automatico dalla calibrazione; il 3 % richiede una nuova versione approvata.
- **Apprendimento**: un candidato confermato con stop/obiettivo/durata dello stratega diventa `AI_PLAN` con chiave propria; Ghost, registrazione, ripristino e calibrazione misurano quel piano.
- **Giornata e Guardian**: restano indipendenti dall'AI arresto per perdita giornaliera, tetti, pavimento del capitale e Guardian (perdita di sessione, drawdown, pavimento dei profitti di sessione); tolte nella nuova configurazione solo le soglie fisse a 300/400 USD. Ripresi dal journal dopo un riavvio: risultato e massimo del giorno, scelta sulla giornata, modalità di analisi, ultimi candidati valutati, spesa AI.

## Nuovo
- **Analisi adattive**: Opus sceglie intensa / normale / ridotta / minima (pausa fra chiamate 15 min – 4 ore, ronda 2 – 12 ore); più eventi forti insieme lo richiamano comunque; stessi candidati già valutati non ripagati entro due ore. Lo Smart AI Router esistente instrada le analisi DeepSeek per mercato e non si applica a una chiamata collettiva: riusati il sistema a eventi e il Credit Guardian.
- **Economia**: netto del trading e netto dopo i costi AI distinti, nel quadro di Opus e nello stato per la dashboard; obiettivo dichiarato a Opus come direzione, non quota.
- **Configurazione a 5.000** `backend/v3/runner/runner_config_x2_5000_paper.json`: perdita per operazione 3 % (tetto X2 2 %), rischio aperto 10 %, stesso lato 8 %, margine per posizione 30 % max 1.500, totale 60 %, leva 1–50, pavimento 3.500, Opus pilota 5/1/24. Provata con il runner vero: Opus chiede 3 %, ottiene 2 % (≈100 USDT), piano `AI_PLAN` con obiettivo e durata suoi.

## Pacchetti (nessun comando eseguito)
- Ghost + raccoglitore: `x2-ghost-fc7ced6bec29.tar.gz`, SHA-256 `8be61c812d7ef0ae3a48fe7aea950f3dd6812377423ada9d4d49be10ed72e799` (283 file); prova a secco: 1.650 MB disponibili, carico 0,64, disco 3,46 GB, nessun problema, congelamento coincidente.
- Motore X2 (strumento di transizione): stage `6846c12581133797`, commit di rilascio `8952cba0fa9712503258b786dc32a481f4cab0ea`, `transizione.py` SHA-256 `8d55ea90540698bc077a1b92def4ffe489adbeb283a989415da7ae44b2eaa6cc`; 239 prove verdi. Installa X2 sulla run ATTUALE (2.000 USDT), in pausa e senza budget.
- Prove del motore: 51 (X2 dal vivo, runner, quadro, dashboard) + 272 (regressione V3, runner, sonda, installatore) verdi.

## Non ancora fatto
- **Nuova run a 5.000**: identità e impronta della configurazione sono costanti del codice EVX (`RUN_ID` in 31 moduli, `CONFIG_SHA`); serve una procedura dedicata (archiviazione intatta della run attuale, nuova identità, memoria riportata) nello strumento di transizione.
- **`collaudo-x2`**: avvio con autorizzazione di spesa (5 giorni, 5/1/24).
- Percorso delle uscite indipendenti con un'apertura X2 reale: provato per parti (fotografia del piano accettata dai validatori; sonda pre-avvio senza aperture), non ancora con un'apertura dall'inizio alla fine.

## Per ChatGPT
Rivedere `evolution-x/X2-RACCOMANDAZIONE.md` (aggiornamento in fondo) e il commit `fc7ced6`: in particolare l'interazione Guardian/giornata e la scelta di non sbloccare mai in automatico il tetto di rischio.
