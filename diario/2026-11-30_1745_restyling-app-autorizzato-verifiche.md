# 30/11/2026 17:45 Europe/Rome (16:45 UTC) — Restyling dell'app SuperBot EVX: pubblicazione autorizzata, verifiche preliminari

**Autorizzazione del proprietario (30/11):** **solo** la pubblicazione dei file statici dell'app SuperBot EVX.
- **Esclusi:** la dashboard interna EVX, da installare dopo il collaudo di 48 ore; riavvii del bot; strategie,
  credenziali, connettore e protezioni.

## Verifiche preliminari (Claude Code, 16:31–16:45 UTC)
- **Stato del bot, PRIMA:**
  - `superbot-evx-ops stato` alle 16:31 UTC: stage `19e4c4470e00b070`, PAPER, pausa, mandato non approvato, budget AI
    False, spesa 0, 2.000 USDT, 0 posizioni, uscite sane, 8/8 servizi, runner `halted`.
- **Collaudo PAPER già programmato dal proprietario** (procedura B, esito OK alle 15:19 UTC):
  - inizio 2026-12-01 00:00:00 UTC, fine 2026-12-03 00:00:00 UTC;
  - tetti 1,00 + 0,50 USD al giorno, totale 3,00;
  - timer `superbot-evx-collaudo-inizio` e `-fine` attivi.
  - La pubblicazione non tocca nulla di tutto questo.
- **GitHub, senza merge:** ramo `claude/evx-restyling-20261130` @ `7fcdd256`.
  - Contiene `2ed51658` (modalità), `7e886647` (restyling) e gli asset sorgente del marchio in
    `docs/brand/superbot-evx/` (logo originale, anteprime delle maschere), fuori dalla build.
  - Il frontend è identico a `7e886647` (diff vuota).
- **Impronte del pacchetto `rilascio/web-evx-restyling-7e886647`:**
  - pacchetto `35b748b4…` e interfaccia `3fcd8bea…`;
  - tutti i file verificati, 13 file e nessuno non elencato.
- **Sito online prima:** coincide con l'interfaccia r2, sulla quale è stato collaudato lo script r3: `index.html`,
  `manifest.json`, service worker e icona identici.
- **«Modalità di esecuzione» solo consultazione:**
  - il componente non ha pulsanti, collegamenti, campi, gestori di tocco né chiamate API;
  - i 3 test sono superati (tre modalità, solo PAPER attiva, LIVE non attivabile, nessun controllo, valori sconosciuti
    mostrano PAPER);
  - nella prova mobile del 30/11 un tocco su LIVE non cambia nulla.
- **Comando:** `rilascio/web-evx-restyling-7e886647.COMANDO-TERMIUS.txt`.
  - È l'unico comando root e pubblica con `--pwa-brand`.
  - In più, fuori dal pacchetto: si rifiuta fra le 23:50 e le 00:15 UTC. All'avvio del collaudo il runner viene
    riavviato e lo script dell'interfaccia lo vedrebbe «non attivo».

Esito della pubblicazione e stato DOPO: voce successiva.
