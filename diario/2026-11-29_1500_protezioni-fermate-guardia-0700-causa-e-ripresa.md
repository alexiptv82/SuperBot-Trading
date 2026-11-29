# 29/11/2026 15:00 Europe/Rome: `protezioni` fermato (guardia non avviata), causa esatta e ripresa

## Cosa è successo (14:47 ora di Roma, 13:47 UTC)

- Il proprietario ha eseguito il comando definitivo:
  - le 7 impronte sono risultate OK;
  - `protezioni` si è fermato con «guardia del laboratorio non attiva»;
  - `riprendi` non è partito.
- **Già attivo nel kernel**, verificato in `/sys/fs/cgroup`:
  - tetto del laboratorio: 1 GiB di RAM, nessuno swap, 1 CPU, peso 10, 512 processi;
  - `system.slice`: 256 MiB minimi e 1,5 GiB protetti;
  - uscite EVX: 64 MiB minimi, 128 MiB protetti, peso 1000;
  - runner, observer, close-bridge e forecast protetti.
- **OOMScoreAdjust** configurato, ma si applica ai processi al loro prossimo avvio, cioè con `riprendi`.
- **Evolution X:** non toccato e sano su `f3277` (9/9 servizi, uscite sane). Pausa, PAPER, budget zero, 0 posizioni, capitale 2000, contabilità `verified_internal_chain`.
- **Vecchi motori:** 21/21 fermi e bloccati.

## Causa esatta

- Lo stesso errore di permessi delle 11:01, in un altro punto:
  - lo script lavora con umask 077;
  - la cartella `/usr/local/lib/superbot-lab` è nata `0700 root`;
  - la guardia gira come `superbot-agent` e non può aprire il proprio script.
- Il journal dell'utente lo riporta ogni 2 s: `can't open file '/usr/local/lib/superbot-lab/guardia.py': [Errno 13] Permission denied` (rc 2).
- systemd la riavvia in ciclo: effetto nullo su EVX, costo trascurabile.

## Correzione (solo `transizione.py`)

- Una cartella che contiene **solo il nostro file** viene portata a 0755.
- Le cartelle con file altrui (es. `credentials.conf` di EVX) restano come sono: **nessun permesso allargato su dati riservati**.
- **Prima** di avviare la guardia, i file vengono letti davvero come `superbot-agent`: se la lettura fallisce, ci si ferma.
- Se la guardia non parte, l'esito riporta la diagnosi di systemd.

## Verifiche sul sistema reale, con l'identità effettiva e senza root

- Il kernel uccide un test di laboratorio fuori tetto (`oom-kill`, picco 660 KiB).
- La guardia ferma un processo di laboratorio.
- La guardia, eseguita in una sandbox come quella del servizio, legge la pressione e scrive il suo stato.
- Il nuovo controllo di lettura, sui file installati, segnala esattamente il guasto.
- Prerequisiti della ripresa:
  - vecchi servizi fermi e bloccati;
  - anteprime chiuse;
  - 7,0 GB liberi, 2,07 GB di RAM;
  - nessuna unità di prova rimasta.
- Prove: test 98/98, mutazioni 53/53, eseguite dentro lo slice del laboratorio già limitato dal kernel.

## Ripresa

- **Stesso comando della riga 7**: cambia solo l'impronta di `transizione.py` (`c5653fbb…`).
- `protezioni` è idempotente: corregge la cartella, riprova dal vivo e non riavvia EVX. Poi `riprendi`.
- Backup e dismissione non si ripetono.
- Budget Pacing resta in attesa di autorizzazione. Nessuna operatività reale, budget AI zero.
