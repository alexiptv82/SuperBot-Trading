# 29/11/2026 19:30 Europe/Rome: completamento di bot e app preparato; procedure root coordinate pronte

## Stato verificato (sola lettura, 18:30 UTC)
- **EVX:** stage `a968` / commit `d1778c0`; 9/9 servizi; uscite sane; PAPER, pausa, capitale 2.000, 0 posizioni, spesa AI 0.
- **Allarmi:** nessuno nuovo dopo l'incidente delle 11:24 UTC.
- **Budget Pacing:** autorizzato dal proprietario, **non ancora eseguito**. Il comando è stato consegnato; l'esito pubblicato è ancora `riprendi`.

## Fase 1: componenti del motore (dettaglio in `COMPLETAMENTO-20261129.md` del pacchetto)
- **Attivi:**
  - Signal Lab (27/27);
  - Forecast (8 modelli, ricerca);
  - Fusion (consultiva);
  - Market Event Memory (416 eventi);
  - Risk Manager (10 slot, daily loss 15/25 %);
  - Credit Guardian (spesa 0);
  - contabilità `verified_internal_chain` e salvadanaio;
  - uscite protette;
  - Telegram (4 allarmi consegnati durante l'incidente);
  - backup notturni (EVX 02:40, app 03:27, riusciti);
  - protezioni della VPS.
- **Shadow:** Smart AI Router, Opportunity Discovery, Adaptive Selectivity.
- **In attesa del collaudo:** DeepSeek, Claude, Ghost Trading, Profit Guardian, Budget Pacing.

**Difetti bloccanti trovati e corretti:**
1. **Chiavi API di DeepSeek e Claude mai installate:** il runner carica solo Telegram. Ora `collaudo` le chiede sul terminale (comando ufficiale `credential`, cifrate con systemd-creds).
2. **Autorizzazione scaduta lasciata al suo posto:** a un riavvio successivo il runner sarebbe fallito in ciclo. Ora alla fine viene ritirata e conservata.
3. **Scadenza «ora + 2 giorni» del comando ufficiale `authorize`:** con un avvio in ritardo sarebbe sconfinata nel terzo giorno UTC, sopra i 3 USD. Ora è esatta, `D+2 00:00 UTC`.
4. **`chiave-chiusura` rifiutava lo stage del Budget Pacing.**

## Fase 5: collaudo di 48 ore pronto (`COLLAUDO-48H.md`)
- **Tetto di 3,00 USD garantito senza codice nuovo nel motore:** il collaudo copre esattamente due giorni UTC, da mezzanotte a mezzanotte. Il Credit Guardian blocca ogni giorno a (1,00 + 0,50) USD prenotando il caso peggiore, e la scadenza è esatta. Riavvii e ritardi non lo superano.
- **Avvio e fine:** timer persistenti. A mezzanotte UTC: mandato, pausa tolta, budget, solo il runner riavviato. Alla fine: pausa, autorizzazione ritirata, nessuna chiusura forzata, uscite attive. C'è anche l'arresto d'emergenza `collaudo-ferma`.

## Fase 2: app SuperBot
- **Ramo `claude/evx-connettore-app-20261129`**, 4 commit locali, **non pubblicati**:
  - Evolution X è la sezione principale (pulsante verso il connettore locale, nessun dato EVX dal sito pubblico);
  - schede: Evo X, Brain, Trade, Risultati, Archivio;
  - avviso di storico sulle pagine dei bot dismessi;
  - nessuna chiusura inviabile ai bot dismessi.
- **Prove:** Jest 216/216; prova mobile 360/412 px 30/30; `70-interfaccia.sh` provato in copia 7/7.
- **Pacchetto:** `web-evx-principale-b73bb1d8`.
- **Da fare sul telefono, a cura del proprietario:** connettore V2.1 (ZIP pronto), avvio automatico, prova dopo il riavvio, impronta della chiave di chiusura.

## Fase 3: conservazione
- **`esporta-storico`:** flusso cifrato con `age` verso la chiave dei backup EVX, scaricato via SSH dal PC del proprietario, senza seconda copia sulla VPS e senza GitHub.
- **Recuperabilità:** provata durante il flusso con una chiave effimera, poi distrutta, che confronta il contenuto con `SHA256SUMS`.
- **Prova finale:** sul PC, con la chiave del proprietario.

## Prove del pacchetto
- `test_transizione.py`: 127/127.
- Mutazioni 80/80:
  - 47 transizione e protezioni;
  - 6 guardia;
  - 11 pacing;
  - 16 collaudo ed esportazione.
- Tutto eseguito con `superbot-lab`, dentro il tetto del laboratorio.

## Autorizzazioni richieste al proprietario (separate)
1. **Pubblicazione dell'interfaccia:** procedura A, insieme al pacing già autorizzato.
2. **Attivazione del budget AI:** procedura B, con l'impronta del connettore, dopo il collaudo del telefono.
3. **Copia esterna dal PC:** supporto e chiave privata restano al proprietario.
4. **Allineamento del codice EVX nel repository privato `SuperBot-Evolution-X`:** non accessibile a Claude Code. Serve l'accesso oppure il push del proprietario.
