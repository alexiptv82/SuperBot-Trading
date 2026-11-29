# Transizione approvata: condizioni integrate, comandi pronti, analisi del budget AI (29/11/2026 10:10 Europe/Rome)

Autore: Claude Code.

## Approvazione del proprietario

Il proprietario ha approvato la nuova direzione: **Evolution X Fusion è l'unico motore operativo**. Il vecchio Brain, Falco, Toro, l'Arena e le anteprime non devono più consumare risorse.

Ha autorizzato la transizione coordinata, con queste condizioni:
- conservazione integrale e verificata dei dati;
- verifica del backup EVX prima dell'aggiornamento;
- copia protetta esterna alla VPS;
- nessuna cancellazione irreversibile;
- verifica di posizioni e ordini, compresi eventuali conti reali Bitget, **senza operazioni**;
- disattivazione dei vecchi servizi e del loro avvio automatico;
- correzioni EVX con impronte e rollback;
- nginx, l'app e i servizi EVX mantenuti;
- chiusure manuali **bloccate in sicurezza** finché manca la chiave del connettore V2.1, senza toccare le uscite automatiche.

**Ordine fissato:** prima il risultato di `verifica`, poi `tutto`.

**Da ora:** niente perfezionamenti marginali dell'interfaccia. Lo sviluppo si concentra sul comportamento reale del motore.

## Integrazioni al pacchetto `transizione-fusion-20261129` (non ancora eseguito)

- **App solo PAPER:** `verifica` legge solo `TRADING_MODE` e `DESK_MODE` del container web, nessun'altra variabile.
- **Backup EVX:** controllo dell'ultimo backup notturno (meno di 36 h, verificato). Prima dell'aggiornamento si fa un backup fresco con lo strumento ufficiale, più una **seconda verifica indipendente**: ripristino di prova e confronto della catena del journal.
- **Chiusure manuali:**
  - senza impronta, la dashboard riceve un file volutamente non valido e rifiuta ogni chiusura, prima del token;
  - **prova dal vivo**: una POST /close senza chiave deve essere respinta con `close_key`;
  - provato con il codice vero della dashboard: `409 close_key`, il bridge non viene chiamato;
  - il servizio delle uscite non importa né la dashboard né la chiave (grafo degli import: 80 moduli).
- **Comando `chiave-chiusura`:** abilita le chiusure solo dal connettore, dopo il collaudo del telefono.
- **Comando `copia-esterna`:**
  - cifratura `age` verso la chiave pubblica del proprietario, con decifratura di prova reale (chiave effimera poi distrutta);
  - lo storico va in parti da 45 MB sul repository privato dei backup, su un ramo dedicato mai sovrascritto, e viene riletto da un clone;
  - le **credenziali non vanno su GitHub**: restano sulla VPS cifrate, da scaricare via SFTP.
- **Test:** `test_transizione.py` 49/49, mutazioni 20/20.

## Conti reali Bitget

La VPS non può vedere un conto reale senza usarne le chiavi API, e le credenziali non si leggono. La procedura verifica che **tutto il software** SuperBot sia solo PAPER: vecchie unità, container dell'app, EVX con `execution_authorized` false.

La verifica del conto reale (posizioni, ordini aperti, ordini TP/SL e trigger) la fa il proprietario dall'app Bitget, in sola lettura. Raccomandazione: le vecchie chiavi API Bitget non servono più, perché EVX usa solo dati pubblici. Si possono disattivare o limitare alla sola lettura.

## Analisi del budget AI proposto (1 USD al giorno DeepSeek, 0,50 USD Claude): non attivato

**Come conta il Credit Guardian:**
- prima di ogni chiamata riserva il caso peggiore;
- dopo la chiamata addebita il consumo vero, ai prezzi della configurazione (DeepSeek 0,30 e 1,20 USD per milione di token; Claude 4 e 20).

**DeepSeek:**
- caso peggiore 0,0087 USD per analisi, costo atteso 0,003-0,009;
- fabbisogno: 27 mercati × 48 giri = 1.296 analisi al giorno;
- con 1 USD: **115-320 analisi, cioè 2-6 ore dalle 01:00**, poi nulla fino al giorno dopo.

**Claude:** consultato solo quando scatta un criterio; 3-6 consulti al giorno. Senza Claude, una nuova apertura che lo richiedeva diventa NO_TRADE.

**Giudizio:**
- **sufficiente** per il collaudo funzionale e di sicurezza e per misurare il costo reale per chiamata;
- **non sufficiente** per un collaudo del comportamento: copertura solo notturna, gestione AI assente per il resto del giorno, pochi trade.

**Proposta:**
1. 48 ore a 1 + 0,50 USD con `--expires-days 2`.
2. Poi **sviluppo del ritmo del budget**: il tetto distribuito sui 48 giri, con priorità alle posizioni aperte e al radar.
3. Infine la scelta del budget sul costo misurato.

## Stato

Nessuna modifica alla VPS. EVX: pausa, PAPER, budget AI zero, spesa 0, 0 posizioni.

Il campione CRITICO isolato delle 07:55 UTC, con il servizio delle uscite sano e 0 riavvii, conferma il falso allarme che la correzione elimina.
