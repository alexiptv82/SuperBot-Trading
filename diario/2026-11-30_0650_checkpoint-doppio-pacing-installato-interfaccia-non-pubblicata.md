# Checkpoint verificabile SuperBot-Trading — 30/11/2026 06:50 Europe/Rome

## Esito e perimetro

Novità verificata rispetto al checkpoint doppio del 29/11 21:49: il **Budget Pacing è stato installato dal proprietario e verificato** sull'ambiente Evolution X. La pubblicazione della nuova interfaccia, invece, è stata fermata prima di modificare il sito; lo script è stato corretto e provato, ma il comando root della sola interfaccia non risulta ancora eseguito.

Questo documento consolida esclusivamente prove già presenti nel ramo `diario`, nella Library e nelle conversazioni recenti effettivamente accessibili. Non certifica uno stato live ulteriore e non esegue codice operativo, merge, deploy, GitHub Actions, accessi VPS, reboot, reset, ordini o API a pagamento.

## Obiettivo e decisioni utente

- Solo trading **PAPER**. Storici, contabilità e `EventJournal` vanno preservati; nessun reset implicito.
- Evolution X è il futuro motore principale. Le strategie devono essere versionate: le regole nuove valgono per nuove aperture senza riscrivere la storia delle posizioni esistenti.
- `NO_TRADE` e slot vuoto sono esiti validi. L'advisory LONG non deve forzare un ingresso.
- DeepSeek resta l'analista principale desiderato; Claude è consulente. La spesa AI e la procedura B/48h richiedono approvazione separata.
- Nessun LIVE, merge, deploy o riavvio senza autorizzazione esplicita.

## Tre portafogli PAPER: desiderato vs provato

| Portafoglio | Configurazione/rischio desiderati o storici | Stato implementato/provato |
| --- | --- | --- |
| **Falco** | Classico rules-only; capitale storico 1.000 USDT, 10 slot, margine 100→250, soglia 60; protezioni ed equity guard preservati. | Motore legacy fermo nella dismissione reversibile; nessuna nuova apertura. Storico ed EventJournal da conservare. Nessuna prova nuova di posizioni. |
| **Toro** | Classico rules-only; capitale storico 1.000 USDT, 3 slot, margine 350, soglia 70; rischio dimensionato e stop protetti. | Motore legacy fermo; nessuna nuova apertura. Storico ed EventJournal da conservare. Nessuna prova nuova di posizioni. |
| **Brain / Evolution X** | PAPER 2.000 USDT, 10 slot, 27 strumenti, size/margine indicativi 350–400, leva 20–50× solo con perdita allo stop entro il profilo; memoria, versioni strategiche e chiusure parziali. | Verifica delle 05:02 UTC documentata nel checkpoint 06:08: PAPER, equity 2.000, **0 posizioni**, pausa attiva, mandato disattivo e budget AI disattivo; 8/8 servizi attesi attivi e nessun riavvio dopo l'installazione. Non è una nuova lettura live di questo checkpoint. |

## Novità verificata: Budget Pacing e interfaccia

### Eseguito e verificato

- Esito della procedura Pacing: **OK alle 04:55:05 UTC**.
- Stage installato `19e4c4470e00b070`, sorgente/commit `5aba2ed61cc9`.
- Backup del passaggio verificato due volte, inclusa prova di ripristino.
- Modelli: lock coerente; **10 campioni superati**.
- Prova protettiva: una chiusura senza chiave è stata rifiutata; nessun token consumato.
- Stato successivo documentato: pausa, PAPER, 2.000 USDT, 0 posizioni, budget AI disattivo, uscite sane e 8/8 servizi.

**Fonte:** checkpoint GitHub `diario/2026-11-30_0608_pacing-installato-interfaccia-fermata-script-corretto.md`, che attribuisce l'esecuzione al proprietario e la verifica a letture delle 04:55–05:02 UTC. Questo checkpoint non ripete il controllo sulla VPS.

### Preparato/provato ma non installato

- La prima pubblicazione dell'interfaccia è stata rifiutata prima del backup/scambio perché lo script controllava unità legacy ormai dismesse. Il sito è rimasto invariato.
- È stato preparato il pacchetto corretto `web-evx-principale-b73bb1d8-r2`.
- Prove documentate sullo script corretto: **111/111**, mutazioni **39/39**, più prova contro servizi reali su una copia del sito con ritorno automatico atteso.
- Il comando root della **sola interfaccia** resta da eseguire; nessuna prova disponibile di pubblicazione del sito corretto.

## GitHub, PR, branch e test

- Ramo `diario` verificato prima di questo checkpoint a `551ad0ba545411b573f8aa0ff16a79d49d2aa69b` (30/11 06:08 Europe/Rome).
- Ramo app già pubblicato senza merge: `b73bb1d8f388c9744f3904afa7b4c93c295cc24a`.
- **RC84 PR #80:** open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Per RC84, la descrizione corrente della PR mantiene il caveat “test scritti ma non eseguiti indipendentemente”. Lo storico del checkpoint conserva anche la run `42681449471`: backend 7.003 passed / 9 deselected / 3 xfailed; frontend 124/124 e build; browser 71/71 sintetici. Non equivale a review, merge o deploy.
- Nessuna GitHub Action è stata avviata da questo checkpoint.

## Backup e chiavi, senza segreti

- Ramo `work/extbackup-bot-stopped-20261109` verificato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: backup esterno **preparato e testato offline, non installato**.
- Copia cifrata della chiave age sul PC: output PowerShell **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente con quella attesa.
- Tale prova certifica solo la copia locale verificata sul PC: **non certifica** il backup su VPS, una copia off-host/Termux, né un restore end-to-end.
- Nessuna chiave privata, passphrase, token o dato di accesso è riportato qui.

## Eseguito, preparato, non approvato

### Eseguito
- Installazione e verifica Budget Pacing sullo stage `19e4c4470e00b070`.
- Pubblicazione del ramo app GitHub senza merge.
- Correzione e prove offline/controllate dello script dell'interfaccia.

### Preparato ma non eseguito o non collaudato end-to-end
- Pubblicazione della nuova interfaccia corretta.
- Connettore Android V2.1 e avvio automatico.
- Procedura C per chiusure manuali dal telefono.
- Copia esterna da Termux e bundle/deploy key del repository privato.
- Backup esterno del ramo `work/extbackup-bot-stopped-20261109`.
- RC84 #80, ancora DRAFT e non integrata.

### Non approvato
- Procedura B / run PAPER 48h con consumo AI.
- Qualsiasi spesa AI, LIVE trading, merge, deploy, restart, reset o nuovo ordine.

## Blocker e prossime attività

1. Eseguire, solo con autorizzazione e output verificabile, il comando della sola interfaccia corretta; poi verificare sito, backend, versione e rollback.
2. Completare il connettore Android V2.1, avvio automatico e collaudo end-to-end; solo dopo passare alla procedura C.
3. Installare e collaudare backup esterno/off-host con prova di restore; la verifica age locale non basta.
4. Fare review RC84 sullo SHA esatto e mantenere separati test storici, review e deploy.
5. Avviare procedura B/48h solo dopo approvazione esplicita della spesa AI.
6. Conservare sempre storici, contabilità ed EventJournal.

## Istruzioni di ripresa per un'altra AI

1. Leggere prima `STATO.md`, questo checkpoint e il checkpoint delle 06:08 sul ramo `diario`.
2. Verificare nuovamente branch/SHA, PR #80 e ramo extbackup; non assumere che un comando preparato sia stato eseguito.
3. Trattare il Pacing come installato secondo la prova documentata; trattare l'interfaccia corretta come **non pubblicata** finché non esiste output post-installazione.
4. Non inferire stato live VPS, telefono o posizioni oltre l'ultima prova: PAPER, pausa, 2.000 USDT, 0 posizioni, budget AI disattivo alle 05:02 UTC.
5. Non esporre segreti e non eseguire operazioni operative senza mandato esplicito.
