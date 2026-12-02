# Checkpoint verificabile SuperBot-Trading — 02/12/2026 17:50 Europe/Rome

> Novità consolidata: il proprietario richiede un salto di qualità rapido verso “Evolution X 2.0”, senza scartare il lavoro esistente. Vuole sottoporre a Faber/Fable un prompt unico per valutare, progettare, creare, fondere e infine mettere in funzione un “mega motore” con l’attuale bot. La modalità scelta nella conversazione è una sessione Remote Control separata, sulla VPS esistente, con Fable 5.2 e avvio in Plan Mode. È un mandato di analisi/progettazione: nessun codice, installazione, fusione, spesa o modifica live risulta approvato o eseguito.

## Esito e perimetro

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, VPS, servizi, strategie, GitHub Actions, ordini o configurazioni; nessun merge/deploy. Trading esclusivamente PAPER, storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, ultimi commit, RC84 PR #80, extbackup, Library v186 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato e nessun controllo SSH/live indipendente.

## Stato consolidato per la ripresa

- **Obiettivo storico:** sistema PAPER algoritmico con AI, memoria, gestione rischio/profitti, adattamento ai regimi e rollback. Portafogli originari: Falco/Hawk 1.000 USDT/10 slot, Toro/Bull 1.000 USDT/3 slot, Brain 2.000 USDT/10 slot.
- **Risultati Falco/Toro:** 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore produsse 251 SHORT a −0,23 R; rottura+volume −0,43 R: vantaggio legato al regime.
- **Brain/V2 conclusa:** 320 decisioni, 306 analisi, 14 timeout, 286 astensioni native, 20 proposte OPEN, una eseguita; spesa 0,94602 USD, equity 1.913,94, zero posizioni secondo rapporto. APTUSDT SHORT circa −86 USD/−1 R.
- **V3 installata/attiva secondo fonte:** stage `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`; collaudo PAPER dichiarato 02/12 13:04:52 UTC → 04/12 13:04:52 UTC. Nessuna riconferma live in questo checkpoint.
- **V3 implementata:** 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s; setup continuation/breakout/laterale/contrarian; stop 1,2 ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, pareggio a 1 R, trailing da 1,5 R/0,8 R; rischio 4,3%/posizione, 12% aggregato, 10 slot; Ghost per setup, Forecast consultivi e radar parziale.
- **Ultimi eventi PAPER:** PEPE/USDT chiusa allo stop alle 15:20 UTC con −19,73 USDT. BTC SHORT e HYPE LONG erano riferite aperte in una conversazione/checkpoint recente; stato corrente non verificato qui. Le tre aperture riportano `claude_missing_v3_half_risk`; rischio dimezzato, ma Claude consulente non disponibile.
- **E8/uscite:** degrado reale ~2 minuti, runner halted 15:06:09 UTC e ripresa entro 15:08:07; causa non ricostruibile. TP effettivo V3 documentato 2 R; 3,5 R Telegram è errore di notifica.
- **Decisione sull’universo, non implementata:** escludere meme coin come PEPE e ridurre da 27 a circa dieci strumenti selezionati con dati storici Falco/Toro/Brain, rivalutando anche ETH; richiedere analisi indipendente a Faber. Nessun elenco definitivo o commit/test applicativo.
- **Nuovo indirizzo Evolution X 2.0:** non buttare l’architettura attuale, ma usarla come base per un salto di qualità più rapido e meno gravato da tecnicismi/backup manuali. Faber deve produrre una propria proposta e valutare se può progettare, creare, fondere e mettere in funzione il nuovo motore. Nessuna delega autonoma a modificare il bot è stata approvata.
- **Materiale tutorial considerato:** VectorBT/quant lab, motore auto-migliorante, Trading AI, ricerca multi-agente, memoria delle operazioni e validazione indipendente. OpenJarvis, Graphify e altri strumenti sono soltanto piste da verificare; nessuna installazione o capacità reale provata.
- **Modalità di lavoro scelta:** nuova sessione Remote Control separata, VPS esistente, Fable 5.2, **Plan Mode** iniziale. Serve evitare che la sessione operi sul collaudo o sui servizi prima di un piano verificato e di approvazioni distinte.
- **Prima specifica Fable verificata su GitHub:** `diario/2026-12-02_1650_x2-select-intelligence-specifica.md`, commit `e4860ecdfb926ad854aada2a579c6b6662d10f38`. È documentazione/proposta sul ramo V3, senza modifica a VPS o strategia.
- **Risultati quantitativi della specifica:** Kronos/Chronos risultano peggiori della previsione ingenua su circa 9.700 previsioni maturate e LightGBM solo marginale. Lo storico Falco/Toro considerato contiene 357 operazioni/14 giorni, netto +518,97 USDT e profit factor 1,08; le cinque migliori operazioni superano l’intero netto, le durate <4 h totalizzano −2.014 e quelle ≥4 h +2.533. Il filtro “Select” ricavato da questo stesso storico è esplicitamente selezione a posteriori, non prova fuori campione.
- **Mercati e obiettivi:** DOT aveva spread 15 bp e non era idonea al momento della verifica; ETH risultava secondo contratto per liquidità, quindi non va esclusa solo per percezione storica senza analisi completa. La specifica giudica 200–300 USDT/giorno su 2.000 USDT irraggiungibili senza rischio di rovina e propone un traguardo T1 misurabile.
- **Architettura proposta, non approvata:** nucleo quantitativo deterministico basato su valore atteso netto; stratega AI a bassa frequenza autorizzato soltanto a ridurre il rischio; ciclo di ricerca con promozioni esplicitamente autorizzate; ingresso X2 tramite Live Evolution. Restano da decidere repository Evolution-X, ambiente backtest, budget AI, Remote Ops e approvazione.
- **Dashboard/budget:** correzione dashboard e tetto 3,50 USD non risultano verificati come applicati. V3 deve restare invariata durante la fase di analisi 2.0; zero nuove spese senza autorizzazione.
- **Remote Ops precedente:** proposta tecnica diversa dal Remote Control di Claude/Fable; letture autonome e azioni Telegram monouso. Non approvata e non installata.
- **GitHub:** `diario` prima di questa scrittura @ `7a525cd757fc68641405d5c7e886c0deca064179`; nessun commit operativo successivo al checkpoint 16:48.
- **RC84 PR #80:** open/draft/non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Extbackup:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** verifica PC con output esatto `ESITO: VERIFICA OK` e chiave pubblica derivata coincidente; certifica soltanto la copia cifrata locale, non il backup VPS/off-host.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** decisioni utente su Evolution X 2.0, utilizzo dei tutorial come input, coinvolgimento Faber/Fable, scelta Remote Control/Plan Mode e prima specifica quantitativa X2 su GitHub.
- **Preparato a livello di proposta:** architettura Select Intelligence e percorso di ingresso via Live Evolution; non equivalgono a codice, test X2, fusione o installazione.
- **Non verificato:** capacità dichiarate degli strumenti tutorial, validità fuori campione della proposta, stato live VPS/V3/BTC/HYPE, dashboard, budget e Claude consulente.
- **Non approvato:** modifiche V3, fusione 2.0, installazioni, permessi Remote Ops, nuove spese, LIVE, merge RC84, deploy/Actions, reboot/reset, extbackup, ordini reali o cancellazioni storico/EventJournal.

## Blocker, roadmap e istruzioni di ripresa

1. Congelare la V3 corrente come baseline PAPER: nessuna modifica dal nuovo lavoro di analisi.
2. Sottoporre la specifica Fable a revisione: distinguere analisi in-sample, validazione fuori campione, costi, rischio di rovina, rollback e piano di fusione.
3. Eseguire backtest riproducibili fuori campione prima di fissare la top ten; non promuovere il filtro Select ricavato dagli stessi 357 trade.
4. Nessuna creazione/installazione/attivazione finché proposta, perimetro, budget e gate di sicurezza non sono approvati separatamente.
5. Per riprendere: leggere `STATO.md`, questo checkpoint, il checkpoint 16:48 e le conversazioni 17:22–17:42 su Evolution X 2.0. Non confondere Remote Control di sviluppo, proposta Remote Ops e stato live del bot.

---

