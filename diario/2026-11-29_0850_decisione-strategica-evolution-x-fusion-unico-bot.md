# Decisione strategica: Evolution X Fusion unico bot operativo; audit, backup e procedura unica pronti (29/11/2026 08:50 Europe/Rome)

Autore: Claude Code.

## Decisione del proprietario (29/11)

- **Evolution X Fusion** diventa l'unico bot operativo di SuperBot.
- Non serve più tenere in funzione il vecchio Brain Evolution, Falco e Toro. La loro dismissione dall'ambiente operativo è ammessa **purché tutti i dati siano conservati**.
- **Autorizzati:** audit, preparazione dei backup, sviluppo e test.
- **Da autorizzare:** un'unica procedura coordinata per la dismissione e per l'installazione delle correzioni EVX.
- **Vincoli:**
  - nessuna cancellazione irreversibile;
  - nessuna operatività reale;
  - nessuna spesa AI non autorizzata;
  - solo PAPER.

## Audit VPS (sola lettura, 07:20 UTC)

| Risorsa | Valore |
|---|---|
| RAM | 3.819 MiB, **1.327-1.357 disponibili**, nessuno swap |
| CPU | 2 vCPU |
| Disco | 15 GB liberi su 38 |

**Vecchi motori ancora accesi (memoria anonima):**

| Motore | MiB |
|---|---|
| Brain Scalp V2 (runner e uscite) | 208 |
| Brain RC1 | 42 |
| Arena AI (2 runner, 3 uscite) | 167 |
| Uscita del Brain V3 paper | 25 |
| Bridge RC84 | 38 |
| Due anteprime docker su loopback (RC70 e RC84) | 238 |

Falco e Toro sono già fermi.

**Conclusione sulla RAM.** Fermando i vecchi motori si liberano circa 700 MiB: la RAM disponibile prevista è di circa 2.000 MiB, contro i 1.500 richiesti dal preflight EVX. Il controllo **non** si aggira: la procedura esegue il preflight ufficiale e si ferma se fallisce.

**Indipendenza di EVX:**
- nessuna dipendenza systemd verso i vecchi motori;
- `InaccessiblePaths` rende i dati dei vecchi motori invisibili ai servizi EVX;
- le uscite EVX non dipendono dal runner.

**L'app SuperBot (container web e nginx) resta accesa:** ospita la voce Evolution X. Perde solo la chiusura delle posizioni dei vecchi bot.

## Procedura unica preparata (NON eseguita)

Pacchetto privato `rilascio/evolution-x/transizione-fusion-20261129/`, comando `tutto`:

1. **Verifica** (sola lettura):
   - EVX in pausa, PAPER, budget zero, 0 posizioni;
   - vecchi motori solo PAPER;
   - nessuna posizione aperta né chiusura pendente nei run accesi;
   - un file o una cartella illeggibile blocca.
2. **Backup storico verificato:**
   - tutti `/opt/superbot*` (EVX esclusa), `/root` e `/etc/superbot*`;
   - unità, strumenti, cron e inventario docker;
   - istantanee SQLite coerenti, integrity check e manifesto SHA-256;
   - rilettura di ogni membro;
   - le credenziali vanno in un archivio separato, solo root e mai su GitHub.
3. **Dismissione reversibile:**
   - prima un drop-in che impedisce il riavvio di 21 unità;
   - poi l'arresto: runner, uscite, bridge;
   - anteprime docker fermate, mai rimosse;
   - nessun dato o codice cancellato.
4. **Correzioni EVX:**
   - preflight ufficiale;
   - sorgente clonata, con tre impronte verificate prima di ogni modifica: albero base `e6de9228`, albero corretto `45d662a3`, commit `d1778c0e`;
   - unità systemd identiche byte per byte (16/16 nella simulazione);
   - backup EVX e installer ufficiale: stage `a968ff4d4d4bafaf`;
   - `superbot-evx-ops` aggiornato;
   - riavvio con le uscite per prime;
   - `start` verificato «paused_zero_budget» e 10 campioni senza CRITICO;
   - **rollback automatico** in caso di errore.

**Rollback manuali:** `ripristina-vecchi` (i vecchi motori ripartono in pausa) e `rollback-evx`.

**Test:**
- `test_transizione.py` **38/38** su un host simulato;
- mutazioni **12/12**;
- funzioni di sola lettura provate sulla VPS vera, che senza root si fermano in modo sicuro.

## Conteggio dei test: correzione

- Il diario delle 03:16 riportava «5462 test». È il totale della **prima** corsa (5411 + 28 + 23).
- La corsa finale conta **5473**: 5422 passati, 28 saltati, 23 falliti.
- I 27 test nuovi della patch sono compresi nel totale. I 27 del connettore Android sono un'altra suite.

**I 23 fallimenti, tutti d'ambiente** e identici sul codice originale:

| Test | N. | Causa | Prova |
|---|---|---|---|
| `test_evx_install` | 12 | Il preflight legge la RAM **vera** della VPS (1.314 MiB) | Con la soglia abbassata solo nel test: 14/14 |
| `test_fusion_supervisor` | 7 | Il processo ha più thread: rifiuto voluto dal supervisore | File da solo: 13/13 |
| `test_forecast_lab`, `test_intel_units` | 2 | Umask 0002 del laboratorio | Con 022: 2/2 |
| `test_v3_rc80_paper_stop_hardening` | 2 | Il modulo `desk` esiste solo in produzione | — |

## Motore intelligente: stato effettivo

- I 13 componenti richiesti esistono tutti e sono già raggiunti dai servizi installati: **non va ricostruito nulla**.
- **Funzionano oggi** su dati reali: Signal Lab (radar su 25 simboli su 27), Forecast (8 modelli in research), Fusion (consultiva), Market Event Memory (135 eventi), AI Credit Guardian (spesa 0).
- **In Shadow:** Smart AI Router, Opportunity Discovery, Adaptive Selectivity.
- **Mai al lavoro su dati reali:** DeepSeek trader, Claude consulente, Ghost, Risk Manager, Profit Guardian e Live Evolution. Con budget AI zero il runner resta fermo.
- **Il collaudo PAPER del motore richiede quindi una decisione del proprietario sul budget AI.** Piano a fasi in `COLLAUDO-PAPER.md` del pacchetto.

## Stato invariato

- Nessuna modifica a VPS, servizi, nginx, Brain originale, credenziali, pausa o budget.
- EVX: pausa True, PAPER, budget AI False, spesa 0, 0 posizioni.
