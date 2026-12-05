# Checkpoint verificabile SuperBot-Trading — 05/12/2026 15:44 Europe/Rome

> **Novità verificata/documentata:** il ramo Telegram/manutenzione è avanzato al commit `e4541a9e14028561394ff9c869f18938974d8521`. GitHub mostra che questo commit aggiunge il test che rende fatale il fallimento della verifica delle protezioni; al medesimo ref lo script di aggiornamento contiene i controlli su protezioni, quiete dei servizi, migrazione selettiva e rollback verificabile. Le conversazioni accessibili e gli screenshot Termius documentano l'installazione della 1.0.2 alle 15:21 Europe/Rome e un primo ciclo successivo completato in 4 secondi. Non esiste ancora prova indipendente su più cicli naturali: **il flood non è ancora dichiarabile definitivamente risolto**.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; storici ed EventJournal da preservare. Questo checkpoint non ha eseguito codice operativo, installazioni, deploy, merge, GitHub Actions, accessi VPS, reboot, reset, ordini o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono dati storici, non run da riattivare.
- **Ultimo stato PAPER documentato, non ricertificato in questa esecuzione:** capitale 2.134,47 USDT, zero posizioni, runner/bot in pausa, budget AI disattivato, uscite sane; 7/8 servizi. Intel bloccato/failed, Forecast riportato attivo, Fusion dipendente da Intel; X2 resta NO-GO e V3 il riferimento dopo rollback.

## Decisioni utente e configurazione desiderata versus implementata

- L'utente ha incaricato Codex di risolvere il flood Telegram mentre Claude Max è indisponibile fino al 06/12 alle 15:00. L'incarico resta limitato al problema Telegram; non autorizza modifiche generali al bot, X2, strategia o trading.
- Claude Code Max resta il canale principale quando disponibile; Codex/ChatGPT è alternativa di continuità.
- Consenso Auto: configurazione applicata secondo conversazione con riavvio del servizio Claude, poi osservato active/running, enabled e senza riavvii anomali. La policy non è ancora collaudata; privilegi, servizi, deploy, trading e Git sensibile devono restare a consenso esplicito.
- Candidato PAPER 5.000: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Ghost 1.1.0 risulta approvato/installato dal proprietario, senza verifica live indipendente. Multi-AI Fusion Brain V2 resta soltanto fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2.

## Telegram 1.0.2: fonti, installazione e collaudo

- Base pubblicata: `x2/manutenzione` `56cf1f78511ac666a9fbfdf355b64173dec188b2`; release `x2/rilasci` `d5a80e9994e93bfb8bd8c7f4f8e52ee4274562a6`; SHA-256 pacchetto 1.0.2 verificato in `SHA256SUMS`: `43560e265d6d2c2601804dbc389428129d1717af864d7fcb3b111c351705a823`.
- Staging iniziale pubblicato a `de36022c0b5816f892767b4873f3374b4b42cc3a`; successivo ref correttivo verificato `e4541a9e14028561394ff9c869f18938974d8521`, creato il 05/12/2026 14:48:56 Europe/Rome.
- **Fonte GitHub:** il diff del commit `e4541a9…` aggiunge un test mirato che fallisce se la verifica hash delle protezioni fallisce. Il file completo dello script al ref mostra: conservazione delle protezioni di sistema, attesa della quiete di controllo/notifier, migrazione dei soli eventi informativi vecchi, conservazione di critici/recenti e ID confermati, rollback con verifica esplicita e uscita distinta se non verificato.
- **Fonte conversazione:** script dichiarato con SHA-256 `67ecd9ab3f5bbb5473c4c2a875de67a19e8e54687296018774ebbbfa12b9cc06`; cinque test mirati superati. Questo checkpoint ha verificato il contenuto GitHub e il test aggiunto, ma non ha ricalcolato quell'hash né rieseguito i cinque test.
- **Fonte diario/screenshot Termius:** installazione mirata 1.0.2 dichiarata riuscita alle 15:21 Europe/Rome; integrità verificata, backup locale creato e 23 eventi storici informativi marcati come già gestiti. Nessun componente di trading risulta incluso nell'intervento. Non è una verifica live indipendente di questa esecuzione.
- **Primo controllo post-installazione da screenshot:** primo ciclo 1.0.2 completato in 4 secondi, contro un timeout di 60 secondi attribuito alla 1.0.1; registro notifiche passato da 13 a 32 ID. Questo prova un ciclo completato, non ancora la cessazione stabile del flood.
- **Stato del problema:** mancano almeno altri cicli naturali e il confronto dei nuovi messaggi/ID. Non dichiarare flood risolto, notifier stabilmente sano o rollback collaudato sulla VPS fino a evidenza successiva.

## Branch, PR e test con fonte

- `SuperBot-Trading/diario` verificato prima di questa scrittura: `622c6684165614db868f9b6ee2ccc692472e48db`; `STATO.md` blob `698aec04d00d51404ffe7e010a5fa088bdb996ac`.
- Evolution-X `main`: `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence`: `f949698861759fdc04e3184326ef31307f3fa872` — fix Intel/Forecast preparato, non installato/collaudato live; `x2/remote-ops`: `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- RC84 PR #80: open/draft/non merged, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI storica: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato dalla fonte Claude.
- Evolution-X PR #2: open/draft/non merged, head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- Test Telegram precedenti: 76 passati e 4/4 mutazioni dal commit manutenzione; audit conversazionale 82 passati, 1 skipped e riproducibilità separata, nessuna chiamata Telegram. Test correttivi nuovi: cinque mirati dichiarati passati; GitHub verifica la presenza del quinto test. Nessun test rieseguito da questo checkpoint.
- Test X2 precedenti: 5/5 mutazioni, 37/37 mirati, regressione 3.383, transizione 249/249; il tentativo reale è fallito con `EXIT_NAMESPACE`.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito secondo diario/screenshot, non verificato live da questo checkpoint:** staging/installazione Telegram 1.0.2, backup locale dell'aggiornamento, migrazione selettiva e primo ciclo post-installazione.
- **Eseguito/verificato documentalmente:** pacchetto e hash release; commit/ref correttivo; contenuto delle protezioni nello script; stato PR/branch.
- **Preparato/non attivo:** fix Intel/Forecast X2, Remote Ops, extbackup e patch V3.
- **Non attestato:** cessazione definitiva del flood, più cicli sani consecutivi, ricertificazione completa servizi/PAPER, nuovo tentativo X2, merge main, provider/spesa, ordini o LIVE.

## Blocker, prossime attività e istruzioni di ripresa

1. Osservare almeno altri due cicli naturali della 1.0.2 e confrontare durata, risultato, stato del notifier e incremento degli ID; verificare che non ricompaiano duplicati storici.
2. Controllare che allarmi critici e recenti restino inviabili e che i 23 eventi marcati siano soltanto informativi vecchi; non cancellare code, storici o EventJournal.
3. Solo dopo più cicli sani dichiarare il flood risolto. In caso di timeout/failure, conservare le prove e valutare rollback secondo la procedura già predisposta, senza eseguirlo senza autorizzazione.
4. Ricertificare SuperBot in sola lettura: PAPER in pausa, capitale, posizioni, budget, uscite, 8 servizi, Intel/Forecast/Fusion. Fino ad allora X2 resta NO-GO.
5. Non combinare il fix X2 con Telegram. Mantenere extbackup “non installato” e age “solo locale”; nessun LIVE e nessun nuovo run PAPER senza autorizzazione separata.

