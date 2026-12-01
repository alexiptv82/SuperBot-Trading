# 01/12/2026 13:12 Europe/Rome (12:12 UTC) — Installazione riuscita, sonda fallita alle 12:00: causa dimostrata, correzione pronta

## Fatti
- **Installazione:** il proprietario ha lanciato il comando definitivo alle 11:58:22 UTC.
  - Controlli superati, poi il collaudo cieco è stato terminato:
    - pausa; budget ritirato e conservato;
    - spesa 0, equity 2.000, 0 posizioni, uscite sane.
  - Backup EVX verificato due volte, poi installato lo stage `superbot-evx-stage-85620ed4036602f6` (commit `c7d28192`).
  - Uscite riavviate per prime e sane, poi il runner; 10 campioni superati.
  - **Nessun rollback.**
- **Sonda (12:00:00–12:00:01):**
  - uscite **OK**: regole per 27 mercati, tabella in 0,44 s, presa parziale 0,0011 su 0,0034 BTC, residuo a take
    profit;
  - runner: 0 mercati, 0 richieste, 0,0 s.
  - La procedura si è fermata come previsto: EVX resta in pausa senza budget e il collaudo non è ripartito.
- **Stato alle 12:12 UTC (sola lettura):**
  - stage `85620ed4` attivo;
  - uscite `exit_service_healthy`, runner `runner_halted` (pausa, nessuna autorizzazione);
  - nessun timer di quota o verifica.
  - Il timer di **fine** del collaudo terminato è ancora armato per il 03/12 alle 00:00:30 (vedi sotto).

## Causa (dimostrata)
- **Meccanismo:** il runner avvia l'analisi solo da `cycle_delay_ms` (20 s) dopo l'inizio di ogni intervallo di 30
  minuti, allineato all'epoca, per lasciare chiudere la candela. La sonda fa un solo giro.
- **Tempi:** l'installazione è finita alle 11:59:59 e la sonda è terminata alle 12:00:01, quindi il giro è caduto nei
  primi 20 s del nuovo intervallo e non è partito.
- **Riproduzione** in laboratorio con la sonda vera, cambiando solo l'orologio:

  | Istante del giro | Esito |
  |---|---|
  | +1 s dall'inizio dell'intervallo | stato `running`, 0 analisi, 0 richieste, 0,0 s: gli stessi numeri della produzione |
  | +25 s | `ok`, 27/27, 595 richieste, 118 s |

- **In laboratorio non era emerso** perché i test usano +120 s e le prove reali sono cadute per caso fuori dai primi
  20 s.
- **Nessuna eredità dalla produzione:**
  - in laboratorio l'autorizzazione è `root.parent/ai-budget.json` della run usa e getta, con il controllo obbligatorio
    `is_lab_root`;
  - pausa, mandato e cartella dati sono quelli della run di laboratorio;
  - nella riproduzione lo stato del runner è `running`, non `paused` né `halted`.
- **`reduced: 0`:** il messaggio d'errore troncava il riepilogo a 600 caratteri esatti, a metà di `"0.0011"`. Il valore
  completo è in `stato.prova_pipeline`.

## Correzione mirata (pronta, NON applicata)
Riguarda solo `transizione.py`: stage EVX, uscite, strategia, capitale, rischio e budget restano invariati.
- **Finestra della sonda:** parte almeno 45 s dopo l'inizio dell'intervallo e mai negli ultimi 120 s (attesa massima
  circa 3 minuti). Vale anche per il controllo pre-avvio permanente `prova-pipeline`.
- **Messaggio d'errore:** breve e mai troncato, dice se il giro del runner non è partito. Il riepilogo registra anche
  `runner_state`, `exit_first` ed `elapsed_s`.
- **Timer:** la fine del collaudo li ferma davvero (`disable --now`). Prova su systemd 255: `disable` da solo lascia il
  timer armato, mentre `daemon-reload` riprogramma un timer attivo, quindi una ripartenza sposta correttamente la fine a
  +48 ore.
- **Nuovo comando `collaudo-riparti`:**
  - richiede lo stage della correzione attivo e il collaudo terminato in pausa senza autorizzazione, con PAPER,
    0 posizioni, uscite sane e spesa 0;
  - **rifà il controllo pre-avvio completo** e riparte con 48 ore effettive (stesse quote, tetto 3,00 USD) solo se lo
    supera;
  - nessuna installazione, nessun riavvio delle uscite;
  - rifiuta di ripartire sullo stage cieco dopo un rollback.
- **Prove:**
  - `test_transizione.py` 176/176, con 18 test nuovi;
  - mutazioni 11/11: una prima sopravvissuta ha portato al test sul rollback allo stage cieco.
- Comando in `COMANDO-RIPARTI.txt`: `transizione.py` sha256 `e4e1e6dd…214f`.
- **Prossimo rilascio dello stage** (con E10): la sonda stessa dovrebbe attendere la finestra o segnalare «giro non
  dovuto».

## Aggiunta 13:50 Europe/Rome: approccio approvato, comando definitivo preparato
- **Codice salvato su GitHub, senza merge:**
  - ramo `claude/evx-collaudo-riparti-20261201` (commit `7f97d78d`);
  - contiene `transizione.py` (`e4e1e6dd…`), `test_transizione.py`, i diff esatti rispetto alla versione installata
    (`6ac39b10…`), lo script delle mutazioni e `verifica_ciclo.py`.
  - Impronte verificate contro il ramo remoto.
- **Comando di ripartenza** (`COMANDO-RIPARTI.txt`):
  - verifica sha256 del vecchio e del nuovo `transizione.py`;
  - backup datato; copia temporanea ricontrollata; sostituzione atomica (`mv` nella stessa cartella); ricontrollo;
  - stop e disabilitazione del timer di fine del vecchio collaudo (armato per il 03/12 00:00:30) e di quello di inizio;
  - poi `collaudo-riparti`.
  - Provato a secco: la seconda esecuzione si ferma al primo controllo, quindi niente doppie sostituzioni.
  - Nessuna reinstallazione, uscite mai riavviate.
- **Verifica del primo ciclo** (`COMANDO-VERIFICA.txt`, sola lettura):
  - rapporto di `superbot-evx-ops` più le decisioni `brain_decision` lette dal journal come `superbot-evx-brain`
    (SQLite in sola lettura) e scritte in `/tmp` per Claude Code;
  - provato su un journal di laboratorio con un giro vero del runner.
- **Budget Pacing (modalità approvata, non cambiata):** ogni giro elabora tutti i 27 mercati, ma chiama DeepSeek solo
  per quelli che entrano nella quota del giro (gli altri `budget_paced`). Le 27 analisi complete per giro sono quelle
  della sonda, che gira con il pacing spento.
