# 29/11/2026 13:00 Europe/Rome: incidente infrastrutturale (saturazione RAM dal laboratorio) e protezioni permanenti

## Incidente: problema infrastrutturale significativo

**Quando:** 12:21-12:25 ora di Roma (11:21-11:25 UTC).

**Causa:**
- un test di laboratorio di Claude Code, eseguito sulla VPS operativa, conteneva un'attesa di 120 s con orologio reale e un registro delle chiamate senza limite;
- la memoria della sessione ha raggiunto **3,0 GB su 3,8 GB**, senza swap;
- la pressione di memoria del kernel è arrivata a 188 s di stallo cumulato.

**Effetti su Evolution X:**
- servizio indipendente delle uscite riavviato da systemd, **non disponibile per circa 1,5 minuti**;
- observer e forecast riavviati;
- dead-man fallito;
- due allarmi Telegram scaduti.

**Impatto sul conto:** nessuno. EVX era in pausa, PAPER, con 0 posizioni e budget zero.

**Perché è grave:** con posizioni aperte, le uscite automatiche (stop, target, timeout) sarebbero rimaste senza servizio per un minuto e mezzo. Un test non deve poter succedere mai più.

## Regola permanente introdotta

**I test di laboratorio non possono più compromettere i servizi operativi.** Pacchetto `transizione-fusion-20261129`, comando `protezioni`, eseguito da root prima della ripresa.

**Limiti imposti dal sistema operativo.**
- Il laboratorio gira solo nello slice dell'utente `superbot-agent`, che non ha sessioni umane.
- Root impone un tetto che il laboratorio non può alzare:
  - 1 GiB di RAM, nessuno swap;
  - 1 CPU su 2;
  - peso CPU/IO 10;
  - 512 processi.

**Priorità minima dei test.** Il lanciatore `superbot-lab` è l'unico ingresso. Ogni prova riceve:
- un tetto proprio;
- nice 19;
- CPU e IO in modalità idle;
- OOMScoreAdjust +800, così sotto pressione è la prima cosa che il kernel sacrifica;
- una durata massima.

**Controllo preventivo.** `superbot-lab` non parte se:
- la guardia è ferma;
- il tetto di root è assente;
- la RAM disponibile è inferiore al tetto della prova più 700 MiB;
- c'è già pressione di memoria.

**Arresto automatico.**
- Un servizio di sistema non root (`superbot-lab-guardia`, senza capability, senza rete) legge la pressione del kernel ogni 2 s.
- Al primo segnale termina tutti i test e registra l'evento.

**Protezione prioritaria delle uscite.**
- Memoria garantita: 64 MiB minimi, 128 MiB protetti.
- Peso CPU/IO 1000.
- OOMScoreAdjust −900.
- Protetti anche runner, observer, close-bridge, dead-man e forecast.
- L'intero `system.slice` (EVX, app, nginx) ha 1,5 GiB protetti dal recupero di memoria.
- Le regole di sicurezza delle unità EVX non sono toccate: solo drop-in sulle risorse.

**Suite pesanti.**
- Con `--pesante` partono solo con EVX a riposo: pausa, 0 posizioni, budget zero, uscite sane.
- Durante l'operatività vanno in un ambiente isolato, non sulla VPS.

**Prove.**
- Test 92/92.
- Mutazioni 47/47, di cui 13 sulle protezioni.
- Sintassi delle unità verificata con `systemd-analyze verify`; guardia provata sui veri dati del kernel.
- Il comando root prova dal vivo che il kernel uccide un test fuori tetto e che la guardia ferma un processo di laboratorio. Se una prova fallisce, la ripresa non parte.

## Backup storico e copia esterna

- **Archivio esistente:** conservato integralmente. `riprendi` lo rilegge per intero e pubblica la dimensione reale.
- **Proposta:** streaming cifrato con `age` verso un supporto del proprietario (PC o disco esterno) via SSH, senza seconda copia sulla VPS. Impronta confrontata e decifratura di prova sul PC.
- **GitHub:** non adatto a un archivio di più GB.
- Nessun acquisto, nessuna cancellazione.

## Stato

- **Comando definitivo pronto** (`protezioni`, poi `riprendi`), non ancora eseguito.
- **Evolution X:** pausa, PAPER, budget zero, 0 posizioni, sano sullo stage `f3277`.
- **Dopo l'esecuzione:**
  - verifica della stabilità di uscite, dead-man, forecast e observer su più slot;
  - preparazione dell'installazione del Budget Pacing.
