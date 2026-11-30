# Diagnostica degli avvisi «salute uscite non verificata» (30/11/2026 20:25 Europe/Rome)

Autore: Claude Code. Riguarda **Evolution X**. Brain originale non toccato.

Il lavoro è stato tutto in sola lettura: nessun riavvio, nessuna modifica a codice, configurazione, strategie o budget,
nessuna chiamata AI.

## Richiesta
Il proprietario ha ricevuto più volte su Telegram questa coppia di avvisi:
- «EVX PAPER: salute uscite non verificata. Aperture disabilitate.»
- «salute uscite nuovamente osservata»

L'ultimo episodio è delle 19:51–19:52 (ora italiana), cioè 18:51–18:52 UTC. Ha chiesto un esito GO o NO-GO per il
collaudo delle 01:00.

## Esito: GO
Gli avvisi sono **falsi allarmi** dell'Observer. Li produce una condizione di gara nel campionamento, riprodotta in
laboratorio con il codice installato. Il servizio delle uscite è sano. Contabilità, protezioni e timer del collaudo sono
intatti.

## Prove sul sistema reale
Le prove vengono da `superbot-evx-ops stato` alle 19:15 UTC, da `systemctl`, da sysstat e dai cgroup.
- **Servizio delle uscite:**
  - sano;
  - 0 riavvii dall'avvio delle 04:53 UTC;
  - watchdog da 1 minuto con ultimo segnale puntuale;
  - mai limitato in CPU né in memoria (`memory.events` max 0, `nr_throttled` 0).
- **Observer:**
  - attivo, 0 riavvii;
  - mai limitato in CPU.
- **Dead-man**, controllo indipendente ogni 2 minuti: nessun allarme oggi. Gli ultimi allarmi di sistema risalgono al
  29/11 (incidente RAM già noto). Il dead-man si attiva dopo 2 controlli negativi consecutivi, quindi oggi le uscite non
  sono mai rimaste non sane per minuti.
- **Contabilità:**
  - catena del journal verificata;
  - equity 2000, realizzato 0, 0 posizioni, 1 evento.
  - Spesa AI: 0, stato `zero_spend_locked`.
- **Risorse:**
  - CPU: 87–98 % inattiva nelle medie di 10 minuti; carico massimo 0,46 su 2 CPU.
  - RAM disponibile: circa 2 GB su 3,8. Nessuno swap; pressione di memoria nulla.
  - Disco: attesa media massima 1,4 ms.
- **Kronos, Chronos e LightGBM** (servizio forecast):
  - circa 160 s di calcolo per ogni finestra da 15 minuti;
  - quota CPU 60 % e nice 15, limitato dalla quota per 4.006 s in totale;
  - memoria arrivata al tetto di 640 MB (11.561 recuperi interni), 0 interventi dell'OOM killer;
  - resta confinato nel suo cgroup e non tocca le risorse riservate alle uscite.
  - Da tenere d'occhio, ma non è la causa.
- **Attività alle 18:30–18:50 UTC:**
  - accesso root alle 18:30;
  - pubblicazione del restyling alle 18:30:05;
  - aggiornamento di Tailscale (1.104.2 → 1.104.7) alle 18:40:39–43;
  - picco di disco del giorno fra 18:40 e 18:50 (≈ 360 MB letti e ≈ 400 MB scritti).
  L'episodio delle 18:51 viene subito dopo. Un disco più impegnato allunga le scritture dell'heartbeat e quindi la
  finestra della gara descritta sotto. È compatibile, non provato.
- La mia sessione non ha eseguito nulla fra le 16:32 e le 19:15 UTC.

## Causa (codice installato, identico al ramo `evx/l0`)
- **Servizio delle uscite:** ogni ~5 s prende il blocco condiviso delle scritture e, dentro quel blocco, sostituisce
  `exit_heartbeat.json`.
- **Observer:** ogni ~5 s legge salute e blocco. Se legge proprio durante il tick delle uscite, ottiene uno di questi
  esiti: `writer_busy` (cioè il blocco tenuto dal servizio stesso), `observation_changed` oppure
  `exit_health_unverified` (heartbeat sostituito durante la lettura).
- **Isteresi degli avvisi** (`exit_alerts.py`):
  - `writer_busy` da solo ha 25 s di tolleranza;
  - se si mescola con un altro motivo la tolleranza scende a 5 s;
  - quindi bastano **due campioni consecutivi** letti durante un tick per mandare l'avviso critico.
  - La chiusura dell'episodio richiede 50 s di salute continua: da qui la coppia di messaggi a circa 1 minuto di distanza.
- **I due cicli durano entrambi circa 5 s.** Quando le fasi si allineano, l'Observer legge più volte di seguito durante
  il tick. Per questo gli episodi si ripetono a intervalli irregolari, alcune volte al giorno.

## Riproduzione in laboratorio
- Esecuzione: `superbot-lab`, file in `/tmp`, codice identico allo stage installato.
- Script: `scratchpad/diag_observer_race.py`.
- **A. Uscite reali, sempre sane (770 tick su 770 «healthy»):**
  - campionate a raffica dall'Observer reale, hanno dato «non pronto» nel 14,7 % dei campioni;
  - motivi: `writer_busy` 834, `observation_changed` 146, `exit_health_unverified` 100,
    `observation_unavailable` 6, su 7.374 campioni.
  - Tick delle uscite: p50 2,5 ms, p99 34 ms, massimo 54 ms (disco ext4 della VPS).
- **B. `PersistentAlerts` reale, con orologio simulato:**
  - sequenza `writer_busy` → `exit_health_unverified` a 5 s di distanza;
  - risultato: «critical» a t = 105 s e «recovery» a t = 160 s, cioè esattamente i due messaggi ricevuti;
  - con `writer_busy` da solo per 2 campioni: nessun messaggio.

## Effetti sul collaudo
- **Sicurezza:** gli avvisi non cambiano nulla. Non chiudono posizioni e non toccano journal, capitale o timer. Le
  aperture verificano la salute da sole al momento dell'apertura.
- **Avvio delle 00:00 UTC:** `collaudo-avvia` controlla una volta prima e una volta dopo il riavvio del runner che le
  uscite siano sane, leggendo l'istantanea di `stato`. La gara su quel percorso è molto più rara: serve una sostituzione
  dell'heartbeat proprio nei pochi ms della lettura. Se capitasse, l'avvio si ferma in modo sicuro: pausa e nessuna
  spesa.
- **Timer:** attivo e invariato, file del 15:19:13; prossimo scatto 01/12 00:00:00 UTC.
- **Durante le 48 ore:** sono probabili altre coppie di falsi allarmi.
  - Un **guasto vero** ha un aspetto diverso:
    - «guasto uscite ancora osservato», che si ripete ogni 15 minuti;
    - nessun «nuovamente osservata» entro 2–3 minuti;
    - oppure un allarme del dead-man o un servizio fallito.

## Permessi
- Per il GO non servono altri permessi.
- Le uscite e l'Observer non scrivono i motivi nel registro di sistema. Una conferma sul sistema reale richiederebbe una
  sonda in sola lettura, eseguita come utente EVX tramite root. È facoltativa e non è stata preparata.

## Roadmap
**E8**, dopo il collaudo: correzione dei falsi allarmi.
- Il blocco tenuto dal servizio delle uscite non va contato come «writer occupato».
- Prima di dichiarare «non pronto», l'Observer deve rileggere dopo qualche centinaio di ms.
- La prova deve usare l'esperimento A come regressione.

## Pubblicazione del restyling
- I file del sito (index, manifest, service worker) coincidono con il pacchetto `7e886647`. Pubblicato alle
  18:30:05 UTC.
- Stato DOPO, alle 19:15 UTC: invariato. Pausa, PAPER, budget AI False, 0 posizioni, 8/8 servizi, timer invariati.
