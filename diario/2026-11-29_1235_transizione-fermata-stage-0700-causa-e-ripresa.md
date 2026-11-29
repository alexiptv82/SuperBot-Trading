# 29/11/2026 12:35 Europe/Rome: transizione fermata nella fase EVX, causa esatta e ripresa preparata

## Cosa ha eseguito il proprietario (11:55-12:02 ora di Roma, `completa`)

**Riuscito e verificato:**
- verifica (0 bloccanti);
- backup storico dei vecchi motori:
  - 31.840 voci, rilette con 0 errori;
  - include il run storico Toro con 1 posizione in archivio;
- dismissione:
  - 21 servizi fermi e con blocco del riavvio reversibile;
  - anteprime RC70/RC84 ferme, mai rimosse;
  - RAM disponibile da 1.293 a 1.963 MiB;
- preflight ufficiale EVX superato;
- backup EVX verificato due volte.

**Fallito:** il riavvio del servizio delle uscite sul nuovo stage. Il **rollback automatico** ha riportato EVX allo stage `f3277267250b216f`.

**Non eseguito:** la copia esterna cifrata.

## Causa esatta

- Il nuovo stage `/opt/superbot-evx-stage-a968ff4d4d4bafaf` è nato con permessi `0700 root`.
- I servizi EVX girano con utenti non root e non possono entrarci.
- L'unità d'allarme, che ha la stessa cartella di lavoro, è fallita nello stesso secondo con `ExecMainStatus=200` (`EXIT_CHDIR`).
- **Il meccanismo:**
  - lo script della transizione imposta l'umask 077;
  - l'installer EVX lo eredita;
  - crea le cartelle con quell'umask e copia i permessi dei file della sorgente, anch'essa creata con umask 077.
- Riprodotto in laboratorio con la funzione vera dell'installer: stage 0700, file 0600, come sulla VPS.
- Gli altri effetti dell'installazione sono stati controllati e sono a posto: unità systemd 0644, venv non toccate, dati del run intatti.

## Stato verificato dopo il rollback (sola lettura)

- **Servizio delle uscite:** attivo e sano. Nei campioni ripetuti l'unico KO è il falso CRITICO noto, quello che la correzione risolve. 9/9 servizi EVX attivi.
- **Conto PAPER:**
  - equity 2.000 USDT, realizzato 0, 0 posizioni;
  - catena contabile verificata;
  - pausa attiva, mandato non approvato, budget AI zero.
- **Vecchi servizi:** tutti e 21 fermi, con il blocco presente; porte delle anteprime chiuse.
- **Chiusure manuali:**
  - la chiave di blocco è stata ritirata dal rollback, perché lo stage `f3277` non la usa;
  - con 0 posizioni e motore in pausa non c'è nulla da chiudere;
  - la correzione reinstalla il blocco.
- **Backup storico:** verificato alle 11:01 UTC (0 errori). La disponibilità dalla VPS si riconferma con `riprendi`, che lo rilegge per intero.

## Incidente causato dal laboratorio (12:21-12:25)

**Cosa è successo.**
- Un test di Claude Code, eseguito sulla VPS, conteneva un'attesa di 120 s con orologio reale e un registro delle chiamate senza limite.
- La memoria della sessione è arrivata a 3,0 GB, con stallo da memoria.
- systemd ha riavviato:
  - il servizio delle uscite (non disponibile per circa 1,5 minuti);
  - l'observer;
  - il forecast.
- È fallito il dead-man.

**Impatto:** nessuno sul conto (pausa, PAPER, 0 posizioni). I servizi sono ripartiti da soli.

**Correzione:**
- orologio simulato nei test;
- suite sulla VPS con limite di memoria (`ulimit -v`) e `nice`.

## Correzione (`transizione.py`, sha256 `7743f2f8…`)

- Permessi della sorgente allineati a git (644/755) e installer eseguito con umask 022.
- Stage della prova fallita messo da parte, non cancellato.
- Prima di qualunque riavvio:
  - controllo dei permessi e del contenuto;
  - lettura vera come utente di ogni servizio (`runuser`).
- Diagnosi systemd del riavvio fallito nell'esito leggibile senza root.
- Il rollback controlla che le uscite siano sane.
- **Test:** 66/66, tra cui la riproduzione del guasto con l'installer vero.
- **Mutazioni:** 34/34 colte (20 precedenti e 14 nuove).
- Una prova dal vivo sugli stage reali ha scoperto un falso allarme sulle cache `__pycache__`, ora escluse.

## Ripresa preparata: `transizione.py riprendi`

**Non ripete backup né dismissione: li riverifica.**
- Il backup viene riletto.
- I servizi vecchi devono essere fermi e bloccati, le anteprime ferme.
- Il run storico Toro deve essere identico al backup: la sua contabilità non viene toccata.

**Poi installa solo le correzioni EVX.**

**La copia esterna è esclusa.**
- Con circa 3,6 GB compressi non sta né nel disco (la procedura richiede il doppio) né in un push GitHub (1,9 GB).
- Serve una decisione del proprietario.

**In attesa:**
- il comando unico del proprietario;
- nessun deploy oltre a questo, nessuna spesa AI, nessuna operatività reale.
