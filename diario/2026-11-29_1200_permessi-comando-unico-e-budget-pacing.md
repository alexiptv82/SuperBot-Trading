# Permessi verificati, transizione ridotta a un comando, Budget Pacing sviluppato (29/11/2026 12:00 Europe/Rome)

Autore: Claude Code.

## Richiesta del proprietario

Automatizzare il più possibile, senza modificare `sudo`, senza aggirare protezioni e senza chiedere password. Prima tutto ciò che Claude Code può fare da sé, poi soltanto il comando indispensabile. Poi il Budget Pacing.

## Permessi disponibili (verificati)

`superbot-agent` può, tramite sudo:
- `superbot-evx-ops stato`;
- `superbot-ops` con stato, pausa, revoca, riavvio e log dei vecchi motori.

**Non può:** fermare unità, leggere i dati di root (cartelle 0700), usare docker, scrivere in `/etc` o `/root`.

**Blocco effettivo:** backup storico, dismissione e installazione EVX richiedono root.

## Fatto in autonomia

- Pacchetto `transizione-fusion-20261129`, impronte verificate.
- Controlli preliminari possibili senza root, tutti superati:
  - EVX: PAPER, pausa, mandato no, budget zero, 0 posizioni, uscite sane, backup verificato;
  - vecchi runner: `DESK_MODE=paper`;
  - RAM disponibile 1.297 MiB.
- Nuovo comando **`completa`**: verifica, backup, dismissione, EVX e copia esterna, in un solo passo.
- **Esito pubblico senza segreti** in `/var/lib/superbot-transizione-esito/esito.json` (0644): Claude Code verifica da solo il risultato.
- Test: 51/51; mutazioni: 20/20.

## Budget Pacing (sviluppato e collaudato in laboratorio, NON installato)

**Il problema.**
- Il runner analizza 27 mercati ogni 30 minuti.
- Il Credit Guardian riserva il caso peggiore e ammette una chiamata solo finché basta il tetto.
- Con 1 USD il budget finiva in circa 3,5 ore dopo le 00:00 UTC.

**La soluzione: `evolution-x/budget_pacing.py`.**
- **Quota del giro:** obiettivo cumulativo lineare nel giorno UTC, meno lo speso.
- **Riserva per le posizioni aperte:** le revisioni dei giri futuri più il caso peggiore del Guardian.
- **Recupero limitato:** al massimo 3 quote base, almeno 2 chiamate, l'intero residuo nell'ultimo giro.
- **Ordine:** i mercati seguono il radar.
- **Costo appreso** dalla spesa vera.
- **Condizione per passare:** `max(spesa del giro, analisi concesse × costo) + costo` deve stare nella quota.
- Se tetto o spesa non si leggono, si salta. Il tetto rigido resta del Guardian.
- Si attiva solo con un budget autorizzato.

**Simulazione** di un giorno, con il Guardian che riserva il caso peggiore:

| Budget | Senza pacing | Con pacing |
|---|---|---|
| 1 USD | 170 analisi in 3,5 ore, 1.126 rifiuti del Guardian | 170 analisi su **24 ore**, 0 rifiuti |
| 4 USD | 689 analisi in 13 ore | 689 analisi su 24 ore |

Il numero di analisi è lo stesso: cambia solo la distribuzione nella giornata.

**Prove:**
- `test_budget_pacing.py` 18/18, compreso il **runner vero** di laboratorio con il Credit Guardian vero;
- mutazioni 8/8.

**Suite `evolution-x` con il pacing:**
- solo i 19 fallimenti d'ambiente già noti: 12 dell'installer (RAM) e 7 del supervisore (thread);
- 4 scenari di `test_evx_paper_runtime` presupponevano tutti i mercati analizzati al primo giro. Lì il pacing è spento in modo esplicito, solo nel processo di prova; ora passano.

Patch `rilascio/evolution-x/budget-pacing-20261129/` (6 file, stage previsto `19e4c4470e00b070`): secondo rilascio, da autorizzare.

## Rapporto con il checkpoint HOLD delle 10:43

Il checkpoint delle 10:43 (HOLD su `tutto` finché non ci sono il controllo Bitget, l'esito di `verifica` e un nuovo consenso) resta valido. La richiesta del proprietario delle 12:00 dà il consenso alle stesse condizioni:
- **conferma Bitget prima di toccare i servizi**;
- controlli preliminari superati.

`completa` esegue per prima la verifica e si ferma su qualunque controllo bloccante, prima di toccare qualsiasi servizio. L'esito viene pubblicato e Claude Code lo controlla subito dopo.

## In attesa del proprietario

1. Conferma, dall'app Bitget, che non ci sono posizioni né ordini reali (non verificabile dalla VPS senza le chiavi).
2. L'unico comando di `COMANDO.txt`.

Nessuna modifica alla VPS. EVX in pausa, PAPER, budget AI zero.
