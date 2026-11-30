# 30/11/2026 06:08 Europe/Rome (05:08 UTC) — Budget Pacing installato; pubblicazione dell'interfaccia fermata da un controllo obsoleto, script corretto

Autore: Claude Code (responsabile sviluppo). Orari da `date -u` sulla VPS. Letture in sola lettura, nessun comando root.

## Procedura A, prima parte: Budget Pacing — ESEGUITO e verificato
Eseguita dal proprietario. Verifica di Claude Code sull'esito (`/var/lib/superbot-transizione-esito/esito.json`, comando
`pacing`, esito OK alle 04:55:05 UTC) e su `superbot-evx-ops stato` (05:02 UTC):
- preflight superato; sorgente `/root/evx-src-5aba2ed` (commit `5aba2ed61cc9`); backup EVX verificato due volte
  (`pre-correzione-20261130T045336Z`, ripristino di prova);
- stage `superbot-evx-stage-19e4c4470e00b070` (1.255 file, letto come ogni utente dei servizi prima dei riavvii),
  `/opt/superbot-evx-current` → 19e4; lock dei modelli corrispondente, 16/16 file;
- prova dal vivo alle 04:53:54: chiusura senza chiave **rifiutata**, nessun token consumato; 10 campioni superati;
- PAPER, equity 2.000 USDT, 0 posizioni, **pausa True, mandato False, budget AI False**; uscite sane, servizi 8/8,
  0 riavvii dalle 04:53; dead-man riuscito alle 05:02. RAM disponibile 2.264 MiB, disco libero 6,7 GB.
- `ATTENZIONE` dello stato EVX: sono gli allarmi del 29/11 11:21–11:24 UTC (incidente RAM, già registrato). Nessun
  allarme nuovo.

## Procedura A, seconda parte: interfaccia — FERMATA prima di cambiare qualcosa
`70-interfaccia.sh` ha rifiutato con `BRAIN_UI_REFUSED=BRAIN_UNICO_UNITS_NOT_ACTIVE` (`UI_EXIT_CODE=2`). Il rifiuto
avviene prima del backup e dello scambio: il sito è rimasto quello di prima (index `e61df6e3…`, verificato).

**Causa:** lo script, ereditato dai rilasci del Brain Unico, pretendeva attive le unità
`superbot-brain-unico-rc1-runner/exit`, cioè il vecchio Brain dismesso il 29/11, e le ricontrollava anche dopo lo
scambio. **Errore di Claude Code:** il test della pubblicazione usava un `systemctl` finto che rispondeva «active» per
qualsiasi unità, quindi non poteva vedere la dipendenza. Il risultato «7/7» del 29/11 non provava il caso reale.

## Correzione (pacchetto `rilascio/web-evx-principale-b73bb1d8-r2`)
- Stessa interfaccia già provata (`ui/SHA256SUMS` 7da4d982…, Jest 216/216, mobile 30/30). Cambia solo lo script.
- Il controllo obsoleto è sostituito, prima e dopo lo scambio, da due controlli:
  1. servizi EVX da cui dipende l'app attivi: runner, autorità unica delle uscite, ponte chiusure, dashboard web;
  2. **nessun vecchio motore in esecuzione**, sulle 21 unità della dismissione. Valgono come «in esecuzione» gli
     stati active, activating, reloading e deactivating; inactive e failed sono «fermo».
- Restano tutti gli altri controlli: impronte, file non elencati, URL HTTP di ripiego, rotte dell'app, identità della
  PWA, cartella dei backup, sito sano e backend dell'app sano (container `superbot`, preservato: non è un vecchio
  motore). Lo script usa `systemctl` solo per `is-active` e non avvia, ferma o riattiva nulla.
- Altri prerequisiti verificati dal vivo: strumenti presenti, sito e build senza link simbolici, backup precedente
  valido, manifest e service worker identici alla candidata, `/opt/superbot-v3-backups` presente; risposte del sito
  200 e del backend 200/401. Nessun'altra dipendenza dai vecchi motori.

## Prove
- Nuovo test con `systemctl` che riproduce lo stato reale della VPS: **111/111**. Comprende la riproduzione del
  guasto con lo script vecchio, i rifiuti senza alcun cambiamento, la pubblicazione nello stato reale, il backup, il
  rollback e il ritorno automatico se dopo lo scambio cade un servizio EVX o riparte un vecchio motore.
- Mutazioni dello script: **39/39 colte**, ognuna delle 4 unità EVX e delle 21 vecchie compresa.
- Prova contro i servizi **reali** su una copia del sito (05:07 UTC): tutti i controlli preliminari superati dal vivo,
  backup fatto, poi ritorno automatico atteso perché il sito vero non era cambiato. Sito vero invariato.
- Pacchetto: `SHA256SUMS` cc333b30…, comando in `web-evx-principale-b73bb1d8-r2.COMANDO-TERMIUS.txt`.

## Stato e prossimi passi
EVX 19e4 in pausa, PAPER, budget AI zero. Il Budget Pacing **non** va reinstallato.
1. Proprietario: comando della sola interfaccia (root). Poi Claude Code verifica il sito pubblicato.
2. Telefono: connettore V2.1 e avvio automatico; poi impronta e chiave pubblica → procedura C (chiusure manuali).
3. Copia esterna da Termux; deploy key del repository privato; procedura B solo con l'autorizzazione della spesa AI.
