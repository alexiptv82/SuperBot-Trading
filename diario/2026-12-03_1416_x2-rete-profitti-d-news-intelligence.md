# X2 — rilascio definitivo con la rete dei profitti (opzione D) e News & Event Intelligence come aggiornamento separato — 03/12/2026 14:16 Europe/Rome (Claude)

> Solo laboratorio. **Nulla installato, nulla eseguito sulla VPS oltre a letture pubbliche e prove nella guardia del laboratorio**, V3 PAPER invariata (collaudo fino al 04/12 13:04 UTC), nessuna spesa AI, `main` di Evolution-X mai toccato. Ramo `x2/select-intelligence` @ `08b87fdcf052b0227215f2ec2c815f473ab99840`; **commit di rilascio `6a413742c68047882c148cb995f650057030cd64`**.

## Decisioni del proprietario (03/12)
Ghost 1.0.0 approvato. Opzione D come rete indipendente di protezione dei profitti. News & Event Opportunity Intelligence come capacità permanente, senza ritardare il rilascio. Fable resta **spento come direttore API** nel primo collaudo (si misura Opus da solo); attivabile dopo con una versione di strategia, senza cambiare run. Collaudo confermato: 5 giorni, 5 USD in tutto, 1 USD al giorno, 24 chiamate al giorno come limite. Installazione di X2 e avvio della spesa autorizzati separatamente.

## Rete dei profitti (opzione D) — nel rilascio
- Chiave esplicita `x2_profit_guard` (`off` | `rete`), attiva nella configurazione della run da 5.000: nuova impronta `7dd5962ff08bd1e860cbd66f664fa89571de1ca2c7b7238998312408734d2d63`.
- Usa il pavimento adattivo già presente nel motore X2 (file delle regole congelate del Ghost non toccato), sul profitto **assicurato** = realizzato + posizioni aperte valutate ai loro stop con i costi completi di andata e ritorno (16 bp, come il RiskManager).
- Sotto il +6 % del capitale d'inizio giornata non esiste (nessun blocco a 200 o 300). Armata, trattiene dal 50 % al 70 % (dal +12 %) del massimo; limita **solo il rischio delle nuove aperture** a ciò che sta sopra il pavimento; non chiude nulla e non tocca le uscite.
- Massimo e pavimento aggiornati a ogni giro anche senza candidati né chiamate AI, salvati nel journal e ripresi al riavvio. Opus vede lo stato nel quadro e resta libero di ridurre, attendere, conservare; la rete non alza mai nulla. Stato in dashboard.

## Prove del rilascio (commit `6a41374`, copia separata, un file alla volta)
- 3.316 prove verdi su 113 file di Evolution X e 62 del backend; strumento di transizione **249 su 249**.
- Restano rossi, senza essere difetti del codice: (1) il test della dashboard che presuppone l'assenza dell'autorizzazione di spesa reale, presente finché dura il collaudo V3 (già verificato: stesso codice, esito diverso solo per quel file); (2) `test_exit_lab_supervisor::test_deadline_restarts_without_double_close`, un test a tempo su file mai toccati dal ramo X2: fallito in un'esecuzione su tre, verde nelle altre e nelle due regressioni precedenti — intermittente, da tenere d'occhio. Quattro errori di cartella temporanea di pytest sono spariti rieseguendo il file.
- Pacchetto di transizione: stage `4b3786ca4b0a90a2`, commit di rilascio ricostruito `fb505dc7c7e92ff9930c695830ba859655f5d26b`, `transizione.py` SHA-256 `37e53b898109ca6733e180ae20d11cb2444bfde200c57b0c113f00c833ce18fe`. Ghost invariato: `x2-ghost-1.0.0`, SHA-256 `a4d33b3a6a3b2b574dcb687e60058825219c1c68a891100e9acc886cc915851a`.

## News & Event Opportunity Intelligence — commit `08b87fd`, SPENTA, fuori dal pacchetto di rilascio
- Inventario: nessuna lettura di notizie esisteva. Riusati il sistema a eventi di X2, i tetti del Credit Guardian, lo schema «servizio separato pubblica un file, il runner lo legge solo se fresco», il journal come memoria, il Ghost.
- Fonti gratuite verificate: Fed, BCE, BIS, SEC, CFTC, NIST, CISA, annunci Bitget, CoinDesk, Cointelegraph, The Block, Decrypt, Hacker News, calendario BLS (+ riunione FOMC del 9/12, l'unica verificata sulla pagina ufficiale).
- Selezione senza AI: titoli come dati ripuliti, duplicati, eventi ancorati al nucleo, credibilità, conferme, smentite, importanza senza «sentiment». Solo gli eventi sopra soglia arrivano a Opus.
- Aggancio: chiave `x2_news` (predefinita `off`). Un evento nuovo, alto, pubblicato da meno di 24 ore e ricevuto da meno di 6 giustifica **una** analisi anche in modalità `minima`; mai due per lo stesso evento (una seconda solo se smentito), almeno 30 minuti fra analisi da notizia, al massimo 4 al giorno, sempre dentro i tetti. Nessuna apertura obbligata; nessuna dipendenza (file assente = giro identico).
- Memoria: `x2_news`, `x2_news_reaction` (1, 4, 24 ore, solo a candela chiusa), letture di Opus, aperture collegate; `news.memory_rows` per lo studio.
- **Verifiche chieste dal proprietario.** Tempestività: sui titoli reali del 2–3 dicembre l'evento «crittografia / quantum» diventa alto la sera del 2/12, circa dieci ore prima dei titoli sul crollo (dice che l'informazione sarebbe stata disponibile, non che ne sarebbe nato un profitto); nella raccolta vera la voce più recente aveva 45 minuti. Duplicati: mai ricontati, e lo stesso fatto è un solo evento in ogni ordine d'arrivo. Fonti indisponibili: una fonte guasta non ferma le altre; senza file il trading è identico (confronto delle due esecuzioni). Limiti di spesa: tetto delle chiamate, tetto giornaliero e cumulativo di X2 e rifiuto del Credit Guardian bloccano l'analisi da notizia, senza spesa.
- Raccolta vera dalla VPS (laboratorio, nessuna spesa): 14 fonti su 14; 285 voci → 86 eventi → 2 pubblicati, file di 1,9 KB. Ha rivelato due difetti di taratura (eventi che si allargavano per parole generiche; stesso fatto diviso secondo l'ordine d'arrivo), corretti e coperti da prove.
- Prove: 18 del modulo e del raccoglitore, 8 dell'integrazione; insieme a X2, strategia e collaudo integrato 125 verdi.
- Non fatto: servizio del raccoglitore (arriverà come terzo timer del pacchetto Ghost 1.1.0), risultato economico unito a ogni riga della memoria, confronto appaiato con il Ghost. Dettaglio e limiti: `evolution-x/X2-NEWS.md`.

## Per ChatGPT
Rivedere `6a41374` (rete dei profitti: `live.py` `PROFIT_NET`, `_track_day`, `net_block`, `facts_from_summary`) e `08b87fd` (`backend/v3/x2/news.py`, `lab/collect_news.py`, aggancio in `live._news_step` / `_news_triggers`).

## Serve dal proprietario
1. Eseguire il comando del Ghost 1.0.0 (già approvato).
2. Autorizzazione definitiva per `x2` (dopo il 04/12 13:04 UTC; con `--attendi` aspetta la chiusura naturale delle posizioni) e, separatamente, per `collaudo-x2`.
3. Più avanti: raccoglitore delle notizie (Ghost 1.1.0) e chiave `x2_news`.
