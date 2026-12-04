# Checkpoint verificabile SuperBot-Trading — 04/12/2026 05:50 Europe/Rome

> **Novità verificata:** il diario e i riferimenti GitHub documentano un pacchetto di manutenzione controllata Ubuntu 1.0.0, preparato per impedire riavvii automatici non coordinati dei servizi SuperBot e per assistere una futura finestra manuale. Il ramo `x2/manutenzione` è a `131b0cc10164d54e6187b995422191cad59ac25a` e `x2/rilasci` è avanzato a `f0320b6c3a3021b592e112bee658c382739531de`. **Il pacchetto non è installato e questa esecuzione non ha avuto accesso alla VPS.**

## Stato consolidato per la ripresa

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Qui non sono stati modificati codice operativo, servizi, GitHub Actions o VPS; nessun merge, deploy, reboot, reset, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio operativo PAPER con cervello adattivo e Risk Manager indipendente; media direzionale 200–300 USDT netti/giorno dopo costi come obiettivo, mai quota o garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite/protezioni indipendenti dall’AI.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], ma dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; rapporto con equity 1.913,94, zero posizioni e APT circa −86 USD/−1 R. Sono storia comparativa, non tre run da riattivare.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`, fine collaudo dichiarata 04/12/2026 13:04:52 UTC. La fonte diary/Claude riferisce servizi attivi e nessun allarme post-Ghost; non è una verifica VPS eseguita qui.
- **Ultima dashboard puntuale disponibile:** schermate del 03/12 08:54:17 UTC: capitale 1.982,91, equity 1.954,28, realizzato −17,09, aperto stimato −28,63 e P&L giornaliero +112,99 USDT, sei chiusure 3/3. Non prova stato successivo o edge.

## Decisioni utente e architettura desiderata

- Completare e testare tutti gli strumenti prima dell’avvio; Fable resta spento inizialmente per costo.
- Continuare lo sviluppo principale con Claude Code; Codex resta alternativa, senza sostituzione automatica del flusso.
- Opus è l’unico trader che può proporre LONG/SHORT/NO_TRADE, piano e gestione; DeepSeek esplora selettivamente; radar, News e Fusion alimentano il quadro. Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- La verifica Ghost 1.1.0 risulta approvata dal proprietario. Non equivale ad autorizzare X2, collaudo X2, spesa, manutenzione Ubuntu, reboot o Remote Ops.
- La manutenzione controllata è prevista dalla fonte dopo la fine V3 e prima di X2, ma installazione e riavvio kernel richiedono autorizzazione esplicita separata.

## Configurazione e rischi: desiderati, implementati, attivi

- **Candidato PAPER 5.000:** richiesta stratega fino al 3%, hard cap X2 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- **Candidato X2:** `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; DeepSeek max due schede/giro, dodici/giorno e due ore per la stessa scheda, con persistenza fail-closed dei tentativi.
- **Budget soltanto proposto:** 5 USD/5 giorni, max 1 USD/giorno e 24 chiamate/giorno: Opus 0,90, DeepSeek 0,10. Fable non autorizzato.
- **Attivo secondo fonte:** Ghost 1.1.0 e relativi timer. **Non attivo:** X2/collaudo X2, Remote Ops, extbackup e manutenzione Ubuntu 1.0.0.

## Novità: manutenzione controllata Ubuntu 1.0.0

- Analisi fonte in sola lettura: `needrestart` 3.6 è usato automaticamente dall’hook APT; aggiornamenti di sicurezza automatici nella finestra 06:00–07:00 UTC; `Automatic-Reboot` non impostato e quindi spento. Il kernel installato e quello in esecuzione risultavano diversi; questi dati provengono dal diario/Claude, non da una verifica VPS di questo checkpoint.
- Il pacchetto prepara: elenco dei servizi SuperBot da non riavviare automaticamente; `Automatic-Reboot false` esplicito; controllo periodico in sola lettura e avvisi; procedura manuale ordinata, un servizio alla volta e stop al primo errore; modalità sistema con conferma esplicita; verifica, prova notifiche e rimozione.
- La prova a secco della fonte ha individuato e corretto il falso positivo causato dal demone permanente `unattended-upgrade-shutdown`. Ramo finale `x2/manutenzione` @ `131b0cc10164d54e6187b995422191cad59ac25a`.
- Prove dichiarate dalla fonte: **52 superate**, incluse configurazioni reali di `needrestart`/Perl. Questo checkpoint ha rieseguito **0 test**.
- Pacchetto `superbot-manutenzione-1.0.0.tar.gz` SHA-256 `6b5f8bf1c660e7f0e76906757455c0096af3a490bcd175e4edead81ad120bf08`, pubblicato in `x2/rilasci` @ `f0320b6c3a3021b592e112bee658c382739531de`.
- **Stato reale provato:** preparato/pubblicato, non installato. Nessuna modifica VPS e nessun reboot certificati da questa esecuzione.

## Rami, PR, commit e test verificati

- Evolution-X `main`: `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`, invariato.
- Codice X2 definitivo: `d62ba4e10c80f673c0db0249567fb92823f07d4d`; `x2/select-intelligence` @ `2d4eb0c7c71e695f59fc7ac88bae0a5f7ff8168f`, commit documentale avanti.
- `x2/rilasci`: **nuovo head** `f0320b6c3a3021b592e112bee658c382739531de`; contiene anche il nuovo pacchetto manutenzione. Il precedente riferimento X2 definitivo resta stage `8c0b723511409fdc`, `transizione.py` SHA-256 `f6a02f424dc0309737d1874ade4f7a4c112c628250e4e4a45b48abb1d72b5ca3`.
- `x2/remote-ops`: `b601bf8adf2e72a20b4236035df8553aaf5fe285`, non installato/NO-GO.
- Evolution-X PR #2: open, draft, non merged; head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude e non rieseguito qui.
- Test X2 fonte diary/Claude invariati: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; due non verdi attribuiti all’ambiente. Nessun edge dimostrato.

## Servizi, backup e chiavi

- Ghost 1.1.0 risulta installato dal proprietario; la fonte precedente documenta primi giri riusciti, 14 fonti News raggiunte e un timeout CISA gestito. Nessun controllo VPS indipendente qui.
- Backup esterno `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host.
- Nessun segreto letto o pubblicato.

## Eseguito, preparato, non approvato

- **Eseguito nelle fonti:** Ghost 1.1.0 installato e verificato in sola lettura; pacchetto manutenzione sviluppato, provato a secco e pubblicato.
- **Eseguito qui:** sole letture documentali e aggiornamento doppio del checkpoint.
- **Preparato/non installato:** X2 definitivo e transizione, manutenzione Ubuntu 1.0.0, Remote Ops 1.0.1, extbackup.
- **Non approvato/eseguito:** installazione manutenzione, reboot kernel, X2/collaudo X2, spesa, Fable, Remote Ops, extbackup/off-host, merge `main`, ordini.

## Blocker, prossime attività e istruzioni di ripresa

1. Partire da questo checkpoint e dalle voci append-only; non usare chat perse come fonte.
2. Verificare sempre i riferimenti completi: `main`, `x2/select-intelligence`, `x2/manutenzione`, `x2/rilasci`, PR Evolution-X #2, RC84 #80 ed extbackup.
3. Attendere la fine dichiarata del collaudo V3 e una verifica conclusiva documentata; nessun risultato è anticipabile.
4. Solo con autorizzazione separata: valutare/installare manutenzione 1.0.0 e decidere il riavvio kernel nella finestra controllata. Poi verificare rollback, servizi e allarmi senza esporre credenziali.
5. X2 e `collaudo-x2` restano fermi finché non autorizzati; Fable resta off. Preservare EventJournal e storici.
6. Non inferire stato live VPS, backup off-host, spesa o edge; distinguere sempre desiderato, implementato, preparato e attivo.

