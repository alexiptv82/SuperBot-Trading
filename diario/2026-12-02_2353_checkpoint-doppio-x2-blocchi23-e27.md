# Checkpoint verificabile SuperBot-Trading — 02/12/2026 23:53 Europe/Rome

> Novità consolidata: X2 Select Intelligence è avanzata dai soli rilievi del Blocco 1 ai Blocchi 2–3 di laboratorio e all'esperimento E27. Le fonti GitHub dichiarano replay corretto, 45 test verdi e revisione Opus, ma nessun vantaggio economico validato; E27 esclude anche l'ipotesi «folla lunga» sul campione storico 2021–2025. X2 resta **NO-GO all'installazione**, V3 PAPER non è stata modificata e nessun test o controllo VPS è stato eseguito da questo checkpoint.

## Stato consolidato per la ripresa

- **Perimetro e obiettivo:** solo documentazione, trading esclusivamente PAPER, storici ed EventJournal da preservare. Obiettivo utente: migliorare e valorizzare il bot massimizzando il rendimento netto sostenibile per unità di rischio; coprire Claude Max non è un obiettivo di trading.
- **Tre portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000 USDT/3 slot; Brain 2.000 USDT/10 slot. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **Desiderato vs implementato:** desiderati un bot più offensivo ma non iperattivo, nessuna quota di trade/martingala/filtro ridondante, confronto dei profili di rischio in PAPER, esclusione meme coin e universo di circa dieci strumenti solo dopo validazione fuori campione. Implementata secondo le fonti precedenti resta la baseline V3 PAPER a 27 mercati; top ten, X2, AI ibrida, raccolta dati e adattatore runner sono preparati o proposti, non installati.
- **V3 PAPER, ultimo stato disponibile:** stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, finestra dichiarata fino al 04/12/2026 13:04:52 UTC. PEPE chiusa −19,73 USDT; BTC SHORT/HYPE LONG erano state riferite aperte ma non sono state riconfermate. Tre aperture con `claude_missing_v3_half_risk`; degrado E8 di circa due minuti recuperato, causa ignota. Nessuna di queste condizioni è stata verificata live qui.
- **X2 verificata su GitHub:** ramo `claude/x2-select-intelligence-20261202` @ `3a09acdd5f53d4ac67b44496729a0f4d2536a426`; commit intermedio Blocchi 2–3 `5b11fcd85a7b70ca218b3bfbc8cc8a3fecaeafa8`. La specifica originaria resta `claude/evx-collaudo-riparti-20261201` @ `3c7e1678fa0ca992f9df07e53dac50bbd9f5e294`.
- **Correzioni dichiarate dal laboratorio:** la voce delle 22:45 documenta fill causale degli ordini limite, nuove riserve sigillate dal codice, drawdown dal picco, equity mark-to-market, RiskManager effettivo e funding datato; revisione Opus senza look-ahead. Sono affermazioni con fonte GitHub e suite dichiarata, non riesecuzione indipendente di questo checkpoint.
- **Test e risultati con fonte:** `diario/2026-12-02_2245_x2-blocchi-2-3-replay-corretto-ricerca.md` dichiara 45 test verdi (`test_x2_engine`, `test_x2_replay_fixes`, `test_x2_hybrid`, `test_x2_registry`, `test_x2_telegram_snapshot`) e 22 esperimenti su 11 mesi. X2 adattivo: 1.473 operazioni, −0,053 R, −1.798 USDT senza pavimento; con pavimento 1.400 USDT tutte le varianti si fermano a −600. S7 non validata; LightGBM, momentum, tendenza, flusso ordini, open interest e funding non dimostrano edge. Questo checkpoint ha eseguito **0 test**.
- **E27, fonte delle 23:49:** regola «folla lunga» predefinita, dati pubblici 2021–2025 precedenti alle riserve, costi e funding inclusi: 40 episodi, −0,124 R a 24 ore e −0,033 R a 72 ore; controllo LONG incondizionato −0,050/−0,040 R. Registro aggiornato: 23 voci, 12 escluse, 8 deboli, 2 da verificare, 0 validate. Ipotesi esclusa; nessun vantaggio validato. La leva minima 15×/stop ≤3,6% resta un limite da studiare, non una modifica proposta o approvata.
- **AI e budget:** infrastruttura Quant/Opus/Fable/DeepSeek e confronto prospettico risultano preparati. Piano circa 35 USD, tetto indicativo 50 USD: non autorizzati; nuove spese bot/API dichiarate 0. I circa 100 USD Max restano una disponibilità dichiarata, non verificata e non una metrica di successo. Budget V3 3,50 USD separato e non provato applicato.
- **RC84:** PR #80 verificata open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`; test descritti come scritti ma non eseguiti indipendentemente.
- **Backup esterno:** ramo `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline ma **non installato**.
- **Chiave age:** la verifica sul PC ha prodotto l'output PowerShell esatto `ESITO: VERIFICA OK`; la chiave pubblica derivata coincide. Prova la copia cifrata locale e la corrispondenza della chiave, **non** certifica backup/restore su VPS o off-host.
- **Servizi e VPS:** le fonti di laboratorio dichiarano servizi EVX rimasti attivi durante un incidente memoria e lavoro successivo uno alla volta; questo checkpoint non ha effettuato SSH né letture live. Non assumere stato corrente di V3, posizioni, Claude, E8, dashboard o disco.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** pubblicazione Blocchi 2–3 e E27 sul ramo X2; risultati e suite dichiarati; aggiornamento del diario. Nessuna installazione operativa.
- **Preparato/non attivo:** `hybrid.py`, raccolta dati pubblici di posizionamento, Ghost prospettico e correzione Telegram; adattatore runner, dashboard X2 e diagnostica uscite mancanti o non installati.
- **Non provato:** edge fuori campione, robustezza economica, integrazione col runner, validità indipendente dei 45 test, stato live VPS/V3/posizioni/servizi, budget applicati e backup off-host.
- **Non approvato:** installazione X2, modifica V3 o leva/politica rischio, apertura delle riserve, spese AI, LIVE, merge/deploy/Actions, reboot/reset, extbackup, ordini reali o cancellazioni di storico/EventJournal.

## Blocker e istruzioni di ripresa

1. Leggere `STATO.md`, questo checkpoint, le voci delle 22:45 e 23:49 e il checkpoint doppio delle 21:49.
2. Mantenere X2 NO-GO: 0 strategie validate. Non confondere correzione del simulatore con prova di edge.
3. Preservare le riserve; verificare indipendentemente replay e test prima di qualunque collaudo X2 o cambio rischio.
4. Studiare solo le due ipotesi deboli residue con criteri preregistrati; niente aumento di leva/rischio senza evidenza e autorizzazione.
5. Richiedere approvazioni separate per eventuale collaudo PAPER X2, spesa AI, raccolta dati o accesso repository Evolution-X.
6. Prima di decisioni operative, riconfermare in sola lettura stato V3, posizioni, servizi, Claude/E8, dashboard e SHA; questo checkpoint non li certifica.

## Fonti e SHA verificati in questa esecuzione

- `diario` prima della scrittura: `c066f7d8ac3a56639d76aa55947a4c7eeed3bad0`; `STATO.md` blob `1127e122ff1651b3caf0a717d4d27a6d8c3cfcc0`.
- X2: `3a09acdd5f53d4ac67b44496729a0f4d2536a426`; Blocchi 2–3: `5b11fcd85a7b70ca218b3bfbc8cc8a3fecaeafa8`.
- RC84 PR #80: open/draft/non merged; extbackup: `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`.
- Library consultata: `ULTIMO-STATO-SUPERBOT.md` versione 190 e checkpoint Evolution X 23:24, ID `libfile_7e0cfdf509ec81919f5d6f6837b9013d`.

