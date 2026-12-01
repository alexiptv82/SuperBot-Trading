# Correzione della sonda pre-avvio e ripartenza del collaudo PAPER EVX (01/12/2026)

Ramo di sola consultazione, **non unito**. Contiene il codice esatto della correzione e i suoi test.

## Contesto
- Il 01/12 alle 11:58 UTC il proprietario ha installato lo stage EVX `85620ed4036602f6` (commit `c7d28192`, pipeline del
  runner + E9 uscite).
- La sonda pre-avvio ha fatto il suo unico giro del runner tra le 12:00:00 e le 12:00:01 UTC, dentro i primi 20 s
  dell'intervallo di 30 minuti (`cycle_delay_ms`), dove il runner per progetto non analizza. Risultato: 0 mercati.
- La procedura si è fermata come previsto (pausa, budget zero).

## Correzione (solo `transizione.py`, la procedura di root; lo stage EVX non cambia)
- La sonda parte solo nella finestra utile del runner: da 45 s dopo l'inizio dell'intervallo, mai negli ultimi 120 s.
- Il messaggio d'errore non è più troncato a 600 caratteri.
- A fine collaudo i timer vengono fermati davvero: `disable --now`.
- Nuovo comando `collaudo-riparti`: rifà il controllo pre-avvio completo e, solo se lo supera, riparte con 48 ore
  effettive. Nessuna reinstallazione e nessun riavvio delle uscite.

## Seconda correzione (13:05 UTC), dopo l'arresto della ripartenza delle 12:55
- Il controllo pre-avvio è stato superato in produzione alle 12:52:45: 27/27 mercati, Fusion in 27 richieste, uscite OK.
- La ripartenza giudicava il runner dallo StatusText, che cambia solo a fine tick: durante il primo giro, lungo
  minuti, risultava ancora `runner_paused` e il collaudo è stato fermato dopo 120 s.
- Ora ripartenza e fine del collaudo leggono il battito `heartbeat.json`, cioè un tick concluso dopo la pausa
  tolta o rimessa.
- Una spesa già fatta oggi è ammessa solo se entra nella quota di oggi (il Credit Guardian la conta).
- Test 184/184, mutazioni 18/18, simulazione del budget con 10 scenari tutti ≤ 3,00 USD.

## File
| File | sha256 | Contenuto |
|---|---|---|
| `transizione.py` | `aeb56d5b217d6d074a1769860733b82110fbcb7f6afd2cbae958f0ed4f09f47d` | procedura corretta (sostituisce `e4e1e6dd5890ec33876aef50f48bc9e30e39cb135d7d68c5f7a95bdddf54214f`, che a sua volta sostituiva `6ac39b10…`) |
| `test_transizione.py` | `162d736120d9f95a24342196563a1f3e8f11ffc5f4c24f4cff06c774f126cb9c` | 184 test |
| `verifica_ciclo.py` | `00543580b14234d2e44a53482add7fbb08aad8f7ab7cb671e8ed85fc241c7e62` | lettura delle decisioni AI dal journal (sola lettura) |
| `correzione-sonda-transizione.diff` / `correzione-sonda-test.diff` | | differenze esatte rispetto alla versione installata |
| `correzione-battito-transizione.diff` / `correzione-battito-test.diff` | | seconda correzione rispetto a e4e1e6dd |
| `mutazioni_correzione_sonda.py` | | 18 mutazioni, tutte scoperte dai test |
| `simulazione_budget48.py` | | caso peggiore del budget, anche con spesa precedente dello stesso giorno |
| `COMANDO-RIPARTI.txt`, `COMANDO-VERIFICA.txt` | | comandi per il proprietario |

## Note
- La suite completa richiede anche le cartelle `laboratorio/` e `pipeline/` del pacchetto, che non sono pubblicate:
  `pipeline/` contiene codice del repository EVX privato.
- PAPER soltanto. Strategia V2, capitale, rischio e budget invariati.
