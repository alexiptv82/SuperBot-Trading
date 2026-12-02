# Dashboard EVX — correzione del 02/12/2026 (preparata e provata, NON installata)

## Diagnosi della catena (feed prezzi → servizio intel → publisher → pagina → app Android)
- **App Android:** la scheda Evo X apre la pagina della dashboard EVX (indirizzo locale 8765 inoltrato al socket della
  dashboard). Tutto quello che vedi viene dalla pagina, quindi la correzione e' nella dashboard.
- **Equity, prezzo corrente e P&L non realizzato mancanti.**
  - La contabilita' verificata (`snapshot.json`) volutamente non valorizza le posizioni aperte: mostra `null`, mai un
    numero presunto.
  - Il publisher non ha accesso alla rete (solo socket locali) e nessun servizio gli forniva un prezzo recente.
  - L'unica valorizzazione esistente usava la candela da 15 minuti del radar, ed era confinata nei dati grezzi degli
    approfondimenti.
- **Fusion "non disponibile".** Il riquadro leggeva un vecchio indicatore della Fusion di RICERCA del laboratorio
  (campo `fusion_research` nel battito del runner), che in produzione non e' collegato. La Fusion operativa (servizio
  intel: radar, previsioni, Ghost, memoria) e' attiva e pubblica ogni 15 minuti.
- **V2 e V3 mescolati:** i risultati non erano separati per versione di strategia.
- **Dati JSON grezzi:** gli approfondimenti erano stampati con un rendering generico di dizionari annidati.
- **Risk Manager e servizio delle uscite non sono coinvolti:**
  - il Risk Manager calcola equity (capitale + realizzato − salvadanaio) e rischio aperto (perdita stimata allo stop)
    senza prezzo di mercato (`cycle.snapshot_from_summary`);
  - le uscite scaricano da sole le candele da 1 minuto (`ExitTickFeed`);
  - il limite di perdita giornaliera usa il proprio prezzo all'ultimo minuto;
  - nessuno legge la dashboard.

## Correzione
1. **Servizio intel:** ogni minuto pubblica in `intel/marks.json` l'ultima candela da 1 minuto CHIUSA e il prezzo
   migliore e peggiore dall'apertura per ogni posizione aperta. Usa lo stesso canale pubblico delle uscite (host fisso,
   27 mercati, finestre chiuse, tetti di chiamate e di tempo). Serve solo alla dashboard.
2. **Approfondimenti:** per ogni posizione
   - prezzo di ingresso e prezzo corrente, con l'ora;
   - P&L lordo e netto stimato (commissioni di entrata e uscita), rendimento sul margine, R attuale e migliore;
   - margine, leva e rischio;
   - stop iniziale e stop effettivo (pareggio o trailing, con la STESSA regola del servizio delle uscite);
   - take profit; parziale (prezzo, fatta o in attesa); stato del pareggio e del trailing;
   - versione, setup e strategia; durata.

   Inoltre: risultati **complessivi, V2 e V3**; equity valorizzata; riquadro Fusion dalla pubblicazione intel.
   Un prezzo piu' vecchio di 5 minuti NON viene mostrato come corrente.
3. **Pagina:** riquadri e tabelle leggibili, stesso stile. Su telefono una scheda per posizione, riquadri su due
   colonne, nessuno scorrimento orizzontale della pagina.
4. **Invariati:** la contabilita' verificata (`snapshot.json`, stesso schema) e la chiusura manuale PAPER (stessa
   chiave e stesso token).

## Installazione a caldo (`COMANDO-DASHBOARD.txt`, `transizione.py dashboard-v3`)
- Lo stage nuovo differisce dalla V3 installata SOLO nei file di dashboard e intel: il comando lo verifica file per file.
- Si riavviano solo intel, publisher e web della dashboard.
- Runner e uscite NON si riavviano: lo stesso processo prima e dopo, verificato. Nessuna pausa, nessuna posizione
  toccata, collaudo PAPER V3 invariato.
- Se qualcosa non va (prezzi non pubblicati, socket assente, uscite non sane, runner o uscite riavviati), torna allo
  stage V3 riavviando solo gli stessi tre servizi.

## Prove (laboratorio superbot-lab, nessuna rete reale)
- 7 nuovi test sulla run di laboratorio vera:
  - posizione V2 chiusa e posizione V3 aperta;
  - prezzi, P&L, stop effettivo, target, parziale, pareggio e trailing;
  - risultati V2/V3; prezzi scaduti mai mostrati;
  - Fusion operativa; pagina leggibile; comportamento senza approfondimenti;
  - pubblicazione dei prezzi con il canale pubblico vero sul mercato sintetico.
- Test della dashboard e della chiusura manuale: 45/45, piu 3 della revisione del 02/12 (freschezza della candela, non realizzato sconosciuto se manca la valorizzazione, stop dinamico indicato come stima).
- `transizione.py`: 231/231, di cui 5 nuovi:
  - aggiornamento a caldo che riavvia solo intel e dashboard;
  - rifiuto se lo stage tocca file del runner;
  - ritorno alla V3 se il runner risultasse riavviato o se mancano i prezzi;
  - rollback.
- Anteprime: `dash/anteprima-desktop.png`, `dash/anteprima-telefono-posizione.png`.
