# Checkpoint verificabile SuperBot-Trading — 02/12/2026 19:45 Europe/Rome

> Novità consolidata: dopo il checkpoint delle 18:46 è stato pubblicato su ramo separato il Blocco 1 di X2 Select Intelligence, con motore di laboratorio, replay e test dichiarati. Non è installato e non dimostra ancora un vantaggio. Le conversazioni accessibili aggiungono preferenze dell'utente su un bot meno frenato e su un possibile budget Claude Max, ma non autorizzano spese né modifiche operative.

## Perimetro e fonti

- Solo documentazione; trading esclusivamente PAPER. Nessuna modifica a VPS, servizi, strategie operative, ordini, GitHub Actions, merge, deploy, reboot, reset o API a pagamento.
- Fonti consultate: ramo GitHub `diario`, `STATO.md`, checkpoint delle 19:16, ramo X2, PR RC84 #80, ramo extbackup, specifica X2 originaria, Library v188 e conversazioni recenti effettivamente accessibili.
- Nessuna lettura live indipendente della VPS e nessuna trascrizione integrale di chat eliminate. Nessun segreto letto o pubblicato.

## Obiettivo e portafogli PAPER

- Obiettivo: Evolution X come laboratorio PAPER unificato, con memoria, adattamento ai regimi, rischio/profitti, rollback e validazione riproducibile; preservare storici, contabilità ed EventJournal.
- Falco/Hawk storico: 1.000 USDT, 10 slot. Toro/Bull storico: 1.000 USDT, 3 slot. Brain storico: 2.000 USDT, 10 slot.
- Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]; dopo il 16/10 lo stesso motore produsse 251 SHORT a −0,23 R. Il vantaggio era legato al regime.
- Brain/V2 conclusa: 320 decisioni, spesa 0,94602 USD, equity 1.913,94 e zero posizioni secondo rapporto; APTUSDT circa −86 USD/−1 R.

## Desiderato, implementato e decisioni utente

- Baseline V3 dichiarata installata: stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`; collaudo PAPER dichiarato 02/12 13:04:52 UTC → 04/12 13:04:52 UTC. Nessuno stato live è riconfermato qui.
- V3 implementata secondo fonte: 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s; setup continuation/breakout/laterale/contrarian; stop 1,2 ATR oltre struttura e non sotto i costi, target 1,8–2 R, parziale 35% a 1 R, pareggio a 1 R, trailing da 1,5 R/0,8 R; rischio 4,3%/posizione, 12% aggregato, 10 slot; Ghost per setup, Forecast consultivi e radar parziale.
- Eventi V3 disponibili: PEPE chiusa −19,73 USDT; BTC SHORT e HYPE LONG erano riferite aperte, ma lo stato corrente non è verificato. Le tre aperture riportavano `claude_missing_v3_half_risk`; degrado E8 di circa due minuti recuperato, causa ignota.
- Decisione precedente non implementata: escludere meme coin come PEPE e ridurre da 27 a circa dieci strumenti solo dopo analisi storica e fuori campione. ETH non va esclusa senza dati: nella specifica risultava seconda per liquidità.
- Nuova preferenza verificata dalle conversazioni: bot meno frenato e più offensivo, vicino allo spirito Falco/Toro/primo Brain, ma non iperattivo; non ridurlo a 1–2 trade/giorno con margine/leva minimi. Niente quota obbligatoria di trade, martingala o filtri ridondanti; confrontare profili in PAPER.
- L'utente ha chiesto quale AI deciderà e traderà: nessuna scelta finale è documentata. Fable, Opus e DeepSeek sono candidati/proposte da confrontare; il nucleo deterministico e il ruolo AI restano da validare.
- L'utente dichiara che Claude Max include circa 100 USD di crediti API e preferirebbe usare circa il 50% per test estesi, conservando il resto. Crediti e compatibilità API non sono verificati; 50 USD è un tetto proposto, non una spesa autorizzata. Il prompt precedente era già stato inviato: completare prima il lavoro corrente e aggiornare eventualmente il budget dopo, senza modifiche ora. Il budget V3 3,50 USD resta separato e non risulta provato applicato.

## Novità verificata: X2 Blocco 1

- `diario` verificato prima di questa scrittura a `d3036829c5d03fa2c74c01c40b078fb38cb11bbd`, con checkpoint `diario/2026-12-02_1916_x2-blocco-1-motore-replay.md`.
- Il checkpoint registra il pacchetto X2 di laboratorio sul ramo `claude/x2-select-intelligence-20261202` allo snapshot `60f9e7de`; il ramo è ora verificato a `18b7d3d85cb6bbb521d66162570d3bb116655983`, commit successivo che corregge nel riepilogo il conteggio della suite mirata da 25 a 23. Il totale riferito nel checkpoint resta 25 includendo 2 test esistenti del feed.
- La sorgente locale `wt-x2` @ `8b47412` e la base stage `529095dce691e191` sono affermazioni del checkpoint, non oggetti remoti controllati qui. Il repository privato Evolution-X risulta ancora non raggiungibile secondo fonte.
- Componenti preparati nel laboratorio: dati/caratteristiche/regime, strategie S1–S7, simulatore prudente, libro degli esiti a valore atteso netto, rischio adattivo con profili 1,5/2,5/4,3%, protezione dinamica profitti, replay e misure; correzione Telegram del TP preparata ma non installata.
- Test dichiarati dalla fonte: 25 verdi via `superbot-lab` (21 motore + 2 Telegram + 2 feed); 8 mutazioni mirate, 7 rilevate e 1 equivalente. Non rieseguiti indipendentemente da questo checkpoint.
- Dati dichiarati: Bitget pubblico, candele 5 minuti per 180 giorni, 11 mercati senza buchi, funding limitato agli ultimi 90 giorni; Ghost storico 6.872 candidati. Ultimo terzo tenuto non letto per una verifica finale.
- Risultati sul periodo di sviluppo 05/06–03/10: S1–S6 da −0,06 a −0,14 R netti/trade; S7 +0,04 R non significativo. X2 adattivo 407 operazioni, −0,008 R e −895 USDT senza pavimento; senza filtro −0,085 R/−1.759 USDT; solo S6 con regole V3 senza AI −0,115 R/−1.721 USDT. Con pavimento a 1.400 USDT, le varianti si fermano dopo circa −600/−700 USDT.
- Conclusione: nessun vantaggio dimostrato. Gli short perdono in ogni quindicina e i long sono positivi soltanto nei forti rialzi; rendere offensivo un segnale privo di edge aumenta la perdita. Gli ingressi limite migliorano di circa +0,02/+0,04 R rispetto al mercato, ma non rendono positiva la strategia.

## Branch, PR, backup e chiavi

- Specifica X2 originaria: `claude/evx-collaudo-riparti-20261201` @ `3c7e1678fa0ca992f9df07e53dac50bbd9f5e294`; diario della specifica @ `e4860ecdfb926ad854aada2a579c6b6662d10f38`.
- RC84 PR #80: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. I test RC84 restano quelli storicamente riportati e non sono stati rieseguiti qui.
- Backup esterno: `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline ma non installato.
- Copia cifrata age sul PC: output PowerShell esatto `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova solo la copia locale PC, non il backup VPS/off-host né un restore end-to-end.

## Eseguito, preparato, non approvato

- Eseguito/documentato: pubblicazione del Blocco 1 X2 su ramo separato, replay sul periodo di sviluppo e suite dichiarata; nuove preferenze utente su offensività e uso prudente dei crediti.
- Preparato: motore X2 di laboratorio, correzione Telegram, Blocco 2–3 con ricerca edge, LightGBM walk-forward, integrazione analista X2 e verifica finale sull'ultimo terzo.
- Non provato: edge fuori campione, integrazione nel runner, stato live VPS/V3/BTC/HYPE/Claude/E8, crediti Max, dashboard e budget applicato.
- Non approvato: installazione X2, modifica V3, risorse a pagamento, tetto 50 USD, LIVE, merge RC84, deploy/Actions, reboot/reset, extbackup o ordini reali.

## Blocker, roadmap e ripresa

1. Non promuovere X2: il replay attuale è negativo e l'ultimo terzo deve restare intatto fino alla verifica finale.
2. Cercare un vantaggio su ipotesi verificabili con walk-forward e costi realistici; confrontare i profili 1,5/2,5/4,3% soltanto dopo aver trovato edge, senza quota trade o martingala.
3. Decidere esplicitamente il ruolo delle AI e il budget dopo risultati riproducibili; non confondere crediti dichiarati con autorizzazione di spesa.
4. Ottenere accesso al repository Evolution-X e un ambiente di calcolo prima dell'integrazione; mantenere V3 PAPER invariata.
5. Alla ripresa leggere `STATO.md`, questo checkpoint, quello delle 19:16 e quello delle 18:46; verificare di nuovo gli SHA. Distinguere snapshot `60f9e7de`, head X2 `18b7d3d...`, sorgente locale riferita `8b47412` e baseline V3.

