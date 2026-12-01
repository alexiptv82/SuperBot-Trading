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

## File
| File | sha256 | Contenuto |
|---|---|---|
| `transizione.py` | `e4e1e6dd5890ec33876aef50f48bc9e30e39cb135d7d68c5f7a95bdddf54214f` | procedura corretta (sostituisce `6ac39b108289201f1236c7e1c1c59910c109ed2206e77e96122cb2d1f5e9bd39`) |
| `test_transizione.py` | `c4c946c77563b67485fd57db797714d4ea64dc1ddc5e8ff14b3d19a705898e7b` | 176 test; quelli della correzione sono nel diff |
| `verifica_ciclo.py` | `4479464529e94b7492a4cd8a5617be8a483f1d73fa077c41120367812ddc3662` | lettura delle decisioni AI dal journal (sola lettura) |
| `correzione-sonda-transizione.diff` / `correzione-sonda-test.diff` | | differenze esatte rispetto alla versione installata |
| `mutazioni_correzione_sonda.py` | | 11 mutazioni, tutte scoperte dai test |
| `COMANDO-RIPARTI.txt`, `COMANDO-VERIFICA.txt` | | comandi per il proprietario |

## Note
- La suite completa richiede anche le cartelle `laboratorio/` e `pipeline/` del pacchetto, che non sono pubblicate:
  `pipeline/` contiene codice del repository EVX privato.
- PAPER soltanto. Strategia V2, capitale, rischio e budget invariati.
