# X2 — Dynamic Opportunity Intelligence: radar esteso in sola osservazione — 03/12/2026 17:15 Europe/Rome (Claude)

> Nulla installato, V3 invariata, nessuna spesa API, primo collaudo di Opus invariato. Ramo `x2/select-intelligence` @ `24b21e490c92a48f73ba9c2d20e4311e7cfb45eb`; il commit di rilascio resta `6a41374` (questa estensione è fuori dal pacchetto).

## Richiesta del proprietario
Non perdere le capacità della V3 sui mercati fuori dall'universo X2. Architettura da valutare: Opus unico trader, DeepSeek esploratore selettivo, Fable direttore; un solo bot, portafoglio e contabilità; universo X2 prioritario più un radar sugli altri strumenti della V3; scanner quantitativo come monitoraggio permanente a basso costo; all'inizio solo shadow, senza nuove spese; compromesso economico DeepSeek–Opus da proporre dopo. Non attribuire la redditività di una giornata a una strategia.

## Verifica del riuso
Lo scanner V3 (`evolution_v3.scan_symbol`), la vista di mercato, le candele del runner, l'analista DeepSeek con il prompt V3, il sistema a eventi, il Credit Guardian, il Risk Manager, la rete D e le uscite esistono e valgono già per i 27 mercati della run. Mancava solo: scegliere i mercati esterni, tenere le ipotesi delle schede e misurarne l'esito.

## Fatto (passo 1)
`backend/v3/x2/radar.py` + chiave `x2_radar` (`off` | `shadow`, predefinita `off`): a ogni giro lo scanner V3 legge i mercati fuori dall'universo X2, registra le schede (`x2_radar`), apre un'ipotesi per ogni scheda sopra soglia e ne misura l'esito a candele chiuse, netto dei costi (`x2_radar_outcome`). Nessuna AI, nessuna apertura, nulla mostrato a Opus; un errore del radar non tocca il giro di X2. Prove: 7 del modulo + 1 nel runner vero con lo scanner vero; insieme a X2 e V3 101 verdi.

## Passi successivi (da decidere con i dati)
Radar nel quadro di Opus senza spesa DeepSeek; DeepSeek esploratore chiamato solo da schede forti o eventi esterni; universo adattivo con criteri fissati prima. Dettaglio e limiti in `evolution-x/X2-OPPORTUNITA.md`.

## Da fare alla fine del collaudo V3 (04/12 13:04 UTC)
Recuperare e studiare i risultati veri: operazioni per setup e per mercato, costi AI, mercati X2 contro mercati esterni.

## Per ChatGPT
Rivedere `24b21e4` (`x2/radar.py`, `_x2_radar` in `runner/wiring.py`) e `X2-OPPORTUNITA.md`.
