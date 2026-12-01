# 01/12/2026 15:38 Europe/Rome (14:38 UTC) — Avvio del collaudo: causa reale e soluzione definitiva, con test integrato (NON installata)

## Diagnosi (sola lettura sulla VPS)
- Nessuna esecuzione dopo le 12:55:13 UTC: l'errore «runner non operativo: {'StatusText': 'runner_paused'}» è quello
  della procedura `e4e1e6dd`. La versione `aeb56d5b` non è mai stata eseguita.
- **DeepSeek:** 0,027161 USD registrati. Il registro scrive dopo ogni chiamata del fornitore; prima la spesa era 0.
  Numero, esiti e decisioni vanno letti con `COMANDO-VERIFICA.txt` (sola lettura).
- **Il limite di 120 s:** strutturalmente insufficiente. Il primo tick è un giro completo: ~100 s di rete in produzione
  più le analisi DeepSeek.
- **StatusText vecchio:** systemd mostra l'ultimo `STATUS=`, e il runner lo invia solo a fine tick. Il runner però
  invia `WATCHDOG=1` a ogni passo e systemd ne registra l'ora (`WatchdogTimestamp`, verificato sulla VPS).
- **Perché non risultava running:** il runner era impegnato, non bloccato. Lo stop delle 12:54:52 è stato pulito
  (13 s, `Result=success`).
- **Stato attuale (13:41 UTC):**
  - stage `85620ed4`, uscite sane (attive dalle 11:58:46), runner `runner_halted`;
  - tutti i timer del collaudo disattivati;
  - protezioni EVX e guardia attive; equity 2.000, 0 posizioni.

## Soluzione (`transizione.py` `610b5979`; stage, uscite, strategia, capitale, rischio invariati)
- **Stato del giro:**
  - concluso: battito `heartbeat.json` dopo l'istante di riferimento;
  - impegnato: stesso `MainPID`, ping al watchdog recente;
  - bloccato: nessun ping da 240 s (chiamata AI max 90 s, watchdog 300 s);
  - fermo o riavviato.
- **Ripartenza:** aspetta finché il runner è impegnato (fino a 30 minuti) e conferma dal primo giro concluso con stato
  `running`.
- **Fine del collaudo:** aspetta un giro impegnato, riavvia subito un runner bloccato.
- **Spesa conservata:** tetto 3,00 USD meno quanto già speso, in qualsiasi giorno. La spesa di oggi la conta il Credit
  Guardian; quella dei giorni prima, o l'eccedenza, si toglie dalle quote dei giorni successivi.

## Prove
- **Test integrato** `test_avvio_integrato.py` (processi veri di uscite e runner, `sd_notify` vero, AI lente;
  systemd riprodotto per StatusText, WatchdogTimestamp, MainPID, SIGTERM/SIGKILL):
  - **Fase A, procedura `e4e1e6dd`:**
    - stesso errore della produzione a 120,003 s;
    - riavvio a metà giro (ultimo battito precedente alla pausa tolta);
    - 3 decisioni DeepSeek, spesa 0,007506, arresto pulito in 34,5 s.
  - **Fase B, procedura corretta sullo stesso stato:**
    - sonda vera 27/27 (Fusion 27, uscite OK);
    - primo giro di 813 s, silenzi del watchdog fino a 85 s, sempre «impegnato»;
    - confermato a fine tick (`running`); 7 decisioni DeepSeek nel journal;
    - Credit Guardian: 10 prenotazioni, 0 aperte;
    - spesa conservata (residuo 2,992494), 48 ore esatte, uscite mai riavviate.
  - **Runner bloccato:**
    - riconosciuto dopo 82 s senza ping (soglia del test 75 s); collaudo fermato;
    - riavvio senza attendere 20 minuti (SIGKILL dopo il timeout, come systemd);
    - 1 prenotazione aperta, conseguenza voluta.
- **Altre prove:**
  - `test_transizione.py` 193/193; mutazioni 13/13;
  - simulazione del budget: 13 scenari (compresi spesa di ieri e spesa di oggi oltre la quota), tutti ≤ 3,00 USD.
- **Rapporto diagnostico:** `mktemp`, `umask 077`, 0600, solo per superbot-agent (non pubblicato).
- **GitHub, senza merge:** ramo `claude/evx-collaudo-riparti-20261201`, commit `4eb6ec5c` e `780b6050`.
- In attesa dell'autorizzazione.
