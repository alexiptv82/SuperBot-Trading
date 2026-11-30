# 30/11/2026 10:54 Europe/Rome (09:54 UTC) — L0: esecuzione separata PAPER / DEMO / LIVE, solo laboratorio

Autore: Claude Code. Autorizzazione del proprietario (30/11): sviluppo L0 solo in laboratorio, su un ramo separato,
recuperando il connettore maturo di Toro e Falco. Nessun deploy, nessun ordine, nessuna chiave toccata, nessun
trasferimento. Motore PAPER installato non modificato (verificato alle 09:54 UTC: stage 19e4, pausa, PAPER, budget AI
False, servizi 8/8).

## Evolution X (codice) — ramo `evx/l0-esecuzione-bitget-20261130`, commit `20817dc`
- Il ramo parte da `5aba2ed`, l'albero installato. Contiene **solo file nuovi** (12 file, 2.474 righe): nessun file
  esistente è cambiato.
- Per ora è locale, perché il repository privato non è ancora accessibile (manca la deploy key). Bundle pronto:
  `rilascio/evolution-x/allineamento-repo-20261129/evx-l0-20817dc.bundle` (sha256 `4a1eae40…`).
- Documento tecnico nel ramo: `evolution-x/EVX-L0-ESECUZIONE-BITGET.md`.

**Struttura:**
- Un solo motore intelligente e tre modalità: PAPER (motore attuale), DEMO (Bitget Demo, header `paptrading: 1`) e LIVE
  (sub-account nuovo dedicato).
- Ogni modalità ha esecuzione, credenziali, portafoglio, run, journal, contabilità, unità systemd e utente propri. Il
  codice verifica che non condividano nulla.
- LIVE è disattivato nel codice (`LIVE_ORDERS_ENABLED = False`): il servizio di esecuzione e il client lo rifiutano.

**Requisiti del proprietario e come sono coperti:**

| Requisito | Come |
|---|---|
| Connettore maturo senza duplicazioni | `exec_gateway` è il connettore `a0fa0526` portato con le stesse regole collaudate; nessun modulo EVX importa la vecchia versione |
| SL/TP sull'exchange | nell'ordine d'ingresso e verificati dopo l'apertura; se mancano si piazzano, se non si riesce la posizione si richiude e le aperture si bloccano; si spostano insieme agli stop del servizio uscite |
| Chiusure parziali | riduzione solo-riduzione sulla quantità reale, protezione ridimensionata, PnL e commissioni registrati |
| Verifica di ordini ed esecuzioni | posizione reale riletta dopo ogni ordine, esecuzioni lette da Bitget |
| Riconciliazione automatica | l'exchange fa fede: chiusure e riduzioni fatte da Bitget registrate, aperture perse adottate, protezioni ripristinate; posizioni estranee o più grandi mai toccate (bloccano le aperture) |
| Ordini duplicati | `clientOid` deterministico per intenzione, ordine cercato prima dell'invio; un'intenzione interrotta non viene mai rieseguita |
| Esecuzioni parziali, errori API, disconnessioni | esecuzioni parziali adottate; un errore ambiguo si risolve cercando il `clientOid`, mai reinviando; una lettura fallita non vale mai «nessuna posizione» |
| Commissioni e funding reali | da esecuzioni e storico funding, registrati una sola volta, inclusi nella perdita del giorno |
| Ripresa dopo riavvio | `recover()`: ordini in sospeso risolti, riconciliazione, protezioni |
| Uscite indipendenti dalle AI | `exec_exit_sink`: nessuna AI nel percorso, identificativi deterministici per candela |
| Arresto d'emergenza | (1) blocco delle aperture con protezioni e uscite attive; (2) liquidazione completa solo con codice monouso e frase esatta entro 120 s, con le stesse posizioni |
| Nessun accesso AI alle credenziali | solo systemd-creds dell'unità della modalità; rifiutate variabili d'ambiente, credenziali dell'altra modalità, unità AI che citano Bitget e moduli AI nel processo |

**Prove:**
- `test_exec_l0.py`: 57/57, senza rete e senza credenziali, con un Bitget simulato e guasti iniettati.
- Mutazioni sulle protezioni critiche: **42/42 colte**. Il primo giro ne aveva lasciate 5:
  - un controllo ridondante, rimosso;
  - quattro casi non provati, ora con test dedicati. Il più importante: un'intenzione bloccata e ripresentata dopo lo
    sblocco poteva aprire.
- Controllo d'identità di EVX: OK.

**Da verificare solo in L1 (Demo):**
- `paptrading` con ccxt 4.2.95;
- ricerca per `clientOid` e messaggio esatto del rifiuto per duplicato;
- forma reale degli ordini di protezione;
- commissioni e funding.

## App SuperBot — ramo `claude/evx-modalita-esecuzione-20261130`, commit `2ed51658`
- Sezione «Modalità di esecuzione» in Evolution X: PAPER attiva, DEMO in preparazione, LIVE non attivabile.
- È solo visualizzazione: nessun comando per cambiare modalità; un valore sconosciuto mostra PAPER.
- Prove: Jest 219/219; prova reale a 360 e 412 px, 20/20.
- Ramo locale, **non pubblicato e non installato**. Parte dal ramo app `b73bb1d8` già online.

## Nuovo sub-account
Previsto e descritto nel documento tecnico: per ora nessuna azione. Andrà creato su Bitget, poi una chiave Demo (L1);
LIVE solo con autorizzazione scritta (L2).

## Priorità invariate
Completamento dell'app Android (procedura C dopo il telefono) e primo collaudo PAPER di 48 ore: non toccati, non ritardati.
