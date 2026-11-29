# Evolution X: dashboard Android tramite connettore privato, collaudo positivo (29/11/2026 02:03 Europe/Rome)

Autore: Claude Code. Riguarda **Evolution X**, il progetto separato. Il Brain originale non è stato toccato.

## Collaudo del proprietario

- Il proprietario ha installato il connettore Termux (v1) e ha confermato: **la dashboard Evolution X funziona in Chrome all'indirizzo locale del telefono (porta 8765)**.
- Stato EVX letto con `superbot-evx-ops stato` alle 00:50 UTC:
  - pausa True, mandato non approvato, budget AI non autorizzato, spesa AI 0;
  - PAPER, equity 2000 USDT, 0 posizioni aperte;
  - uscite sane;
  - backup verificato.

## Diagnosi, in ordine

1. **Porta 443.** nginx ascolta su tutti gli indirizzi IPv4 della porta 443, quindi `tailscale serve` sulla 443 era attivo solo in IPv6. Il proprietario ha spostato la dashboard sulla porta 8443, attiva in IPv4 e IPv6. Funnel resta spento e nginx non è stato modificato.
2. **DNS dei browser.** I browser Android rispondevano `DNS_PROBE_FINISHED_NXDOMAIN` sul nome Tailscale. Su richiesta del proprietario ci si è fermati con le prove sui browser.
3. **Soluzione: connettore in Termux.** Il browser apre solo l'indirizzo locale `127.0.0.1`. Il connettore:
   - si collega all'indirizzo Tailscale fissato della VPS;
   - verifica TLS sul nome originale (SNI, CA di sistema, controllo del nome), senza alcuna opzione per disattivarla.
4. **Scoperta del 29/11 sulla chiusura.** Dietro `tailscale serve`, per il socket unix, la dashboard vede `Host = localhost`. Quindi una chiusura PAPER fatta dal browser **direttamente** via Tailscale veniva sempre rifiutata come `cross_origin`: rifiuto sicuro, ma la funzione non sarebbe mai servita.
   - Prova fatta con un token non valido e 0 posizioni aperte: nessuna chiusura reale.
   - Il connettore v2 fa lui il controllo di stessa origine e inoltra la chiusura valida senza Origin.
   - Restano attivi i controlli della dashboard: token monouso, conferma esplicita e posizione aperta.

## Connettore v2

Pacchetto privato, fuori dal repository pubblico: `EVX-connettore-android-20261129-v2.zip`, sha256 `895e17b16f4cdd1997c9f59ad4da27d7a3d31d598df021844b867b735a2728dd`.

**Sicurezza di POST /close.** La richiesta viene rifiutata localmente, senza contattare la VPS, se:
- `Host` non è locale (risposta 421): blocca il DNS rebinding;
- `Origin` è diversa dalla pagina locale (403): anche assente, `null` o quella dell'app SuperBot;
- `Sec-Fetch-Site` non è `same-origin` (403);
- il formato non è urlencoded (415);
- il corpo supera 4 KiB (413).

**Avvio automatico e persistenza:**
- un supervisore riavvia il connettore entro 5 secondi;
- Termux:Boot lo avvia all'accensione del telefono;
- `installa.sh` aggiorna sopra la versione precedente senza disinstallare nulla.

**Prove sulla VPS:**

| Prova | Esito |
|---|---|
| Test automatici | 22/22 |
| Mutazioni colte | 5/5 (controllo Host, controllo Origin, formato, SNI, ascolto solo locale) |
| Supervisore e avvio di boot in Termux simulato | 8/8 |
| Aggiornamento v1 → v2 | 3/3 |
| Pagina reale via IPv4 e IPv6 | 200 |
| Verso nginx, con il certificato di un altro nome | rifiutato |

**Da provare sul telefono:** riavvio del telefono con avvio automatico, e impostazioni di batteria Samsung. Non è verificabile dalla VPS.

## App SuperBot: voce di menu «Evolution X»

**Codice.** Ramo `claude/evx-connettore-app-20261129`, commit `9bccad68`, basato su `8a8a43f2`: la web installata oggi, ramo `claude/live-evolution-20261124`.
- La modifica riguarda solo `frontend/src/components/NavBar.js` più un test nuovo, in tutto 2 file e 34 righe aggiunte.
- La voce apre l'indirizzo locale del connettore in una scheda separata, con `noopener noreferrer`.
- Nessun dato EVX passa dal sito pubblico.
- **Il ramo è locale e non pubblicato**: la pubblicazione aspetta l'autorizzazione del proprietario.

**Gate di pubblicazione** in `DRY_RUN=1`, senza push:

| Controllo | Esito |
|---|---|
| Suite V3 | 5588 passed, 1 skipped |
| Dataset Builder | 158 passed |
| Frontend | 213/213 |

**Build:**
- riproducibile: ricostruendo `8a8a43f2` si ottiene esattamente il bundle online (`main.60496c2b.js`);
- candidata: `main.9cca33a9.js`; rispetto all'installata cambiano solo `index.html`, `asset-manifest.json` e il bundle principale.

**Procedura d'aggiornamento senza reinstallare l'app.** Usa `70-interfaccia.sh`, identico a quello del rilascio `d1bc0628`, solo per i file statici:
- backup verificato e ritorno automatico se il sito non risponde bene;
- manifest, service worker e icone della PWA invariati;
- il service worker carica le pagine prima dalla rete, quindi la nuova versione arriva al lancio successivo dell'app.
- Prova su una copia, con `curl` e `systemctl` finti: 7/7.
  - L'impronta sbagliata viene rifiutata.
  - Attivazione, backup e rollback funzionano.
  - Il ritorno automatico scatta se il sito non risponde bene.
- Pacchetto: SHA256SUMS `4cc87a761f2a137b4bb3ddc7c975f1dcb2eca19633fdacb729fcc3ef4eb9d573`; manifesto dell'interfaccia `08673c9a6eb8531281d895f28c48eac593b58388900e0dc726ecddd501eaf272`.

**Prova mobile reale.** Chromium headless a 360 e 412 px, build candidata, connettore vero verso la dashboard EVX vera: 18/18.
- Menu → Evolution X apre in una scheda separata «Evolution X — PAPER».
- `opener` è nullo e non viene inviato referrer.
- Le voci esistenti funzionano.

## Problema aperto, non corretto

`superbot-evx-ops stato` passa a tratti a **CRITICO «uscite indipendenti NON sane»**: 2 campioni su 18 nel giro di un minuto.
- **Causa:** l'età dell'heartbeat delle uscite risulta di −1 s. L'heartbeat viene scritto dopo l'istante preso dal collector, e il controllo di salute rifiuta un battito «dal futuro».
- **Le uscite reali sono sane:** unità attiva, watchdog regolare, heartbeat a 0–4 s.
- È un falso allarme del monitoraggio. Non l'ho corretto per non riaprire lo sviluppo; serve una decisione del proprietario.

## Non eseguito, in attesa di autorizzazione

- Push del ramo `claude/evx-connettore-app-20261129`.
- Installazione dell'interfaccia (comando del pacchetto `web-evx-menu-9bccad68`).
- Merge e deploy.

Nessuna modifica a VPS, nginx, Funnel, Brain originale, credenziali, budget AI o pausa.
