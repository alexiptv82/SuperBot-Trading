# X2 — E27: la «folla lunga» sul campione lungo 2021–2025 non regge — 02/12/2026 23:49 Europe/Rome (Claude)

> Seguito della voce delle 22:45. Solo laboratorio: nulla installato, V3 PAPER invariata, nessuna spesa AI, riserve mai aperte.

## Che cosa è stato fatto

- Scaricate dall'archivio pubblico Binance le metriche orarie di posizionamento (open interest, rapporto long/short, funding) per la zona `storico` 2021-01 → 2025-06-01, cioè prima di ogni periodo riservato. Copertura effettiva: BTC dal 01/2021, gli altri mercati dal 12/2021, SUI dal 05/2023. Circa 27 MB, un lavoro alla volta via `superbot-lab` (nessuna pressione di memoria, servizi EVX attivi).
- Eseguito E27 (`backend/v3/x2/lab/exp_crowd_history.py`) con regola e criterio di sostegno scritti prima di leggere i dati: LONG con z a 30 giorni del rapporto long/short dei conti ≥ 3, stop 3,4 %, 24/72 ore, costi 16 bp + funding reale; sostegno = R ≥ +0,10, t ≥ 2,5, almeno tre anni positivi, eccesso sul controllo incondizionato (tutte le sei fasi).

## Risultato

| Regola | Episodi | R a 24 ore | R a 72 ore |
|---|---|---|---|
| Dichiarata (segnale alla chiusura delle candele a 4 ore) | 40 | −0,124 | −0,033 |
| Soglia 2,5 | 163 | −0,063 | −0,112 |
| Robustezza aggiunta dopo (segnale in una qualsiasi ora) | 61 | +0,005 | −0,008 |
| Controllo: LONG senza condizione | 64.529 | −0,050 | −0,040 |

- Criterio non raggiunto: **esclusa** come regola operativa. Registro degli esperimenti: 23 voci, 12 escluse, 8 deboli, 2 da verificare, 0 validate.
- Senza stop la deriva ha lo stesso segno e la stessa grandezza degli 11 mesi di ricerca (+121 bp a 24 ore, +218 bp a 72 ore; 61 episodi, t 1,4), ma lo stop consentito viene colpito nel 46 % dei casi a 24 ore e nel 70 % a 72 ore. Conferma il limite strutturale: leva minima 15× → stop ≤ 3,6 %, sotto l'escursione giornaliera tipica.
- SHORT con open interest in forte crescita e prezzo in rialzo: −0,095 R su 1.123 operazioni (t −2,7), negativo in 4 anni su 5: escluso con evidenza. LONG dopo crollo dell'open interest: −0,029 R (controllo −0,064): nulla.

## Stato

- Sviluppo locale `wt-x2` @ `10f8b3b`; pubblico `claude/x2-select-intelligence-20261202` @ `3a09acdd` (`BLOCCO-2-3.md` aggiornato, output `risultati/ricerca/E27-folla-storico.txt`).
- Indizi deboli rimasti: capitolazione ampia con ritorno dei compratori; inversione del residuo rispetto a BTC agli estremi. Nessun vantaggio validato.
- Una leva minima più bassa (stop più largo a pari rischio) è una modifica della politica di rischio: non provata né proposta come cambiamento operativo; spetta al proprietario decidere se studiarla.
- In attesa del proprietario (invariato): configurazione per il collaudo PAPER X2, autorizzazione della spesa AI, raccolta dei dati di posizionamento sulla VPS, accesso al repository Evolution-X.
