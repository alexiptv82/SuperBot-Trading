# Checkpoint verificabile SuperBot-Trading — 06/12/2026 08:44 Europe/Rome

> **Novità verificata/documentata:** l'ultimo commento EX-00 aggiunge evidenza Termius del proprietario: le richieste pendenti risultano vuote nei quattro percorsi canonici e il timestamp effettivo di avvio Intel coincide con il timestamp storico del guasto. Sono chiuse due lacune del checkpoint 07:50; non è un controllo VPS indipendente di questa esecuzione. La procedura `7fa5309…` continua a rifiutare almeno il doppio alert e l'inattività runner, quindi X2 resta **NO-GO**.

## Stato consolidato

- **Perimetro/obiettivo:** esclusivamente PAPER e documentazione; storici ed EventJournal preservati. Obiettivo: un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido e uscite indipendenti dall'AI.
- **Falco/Toro/Brain, storico:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Dati storici, non run da riattivare.
- **Ultimo snapshot PAPER disponibile, fonte proprietario/Termius e non verifica VPS indipendente di questo checkpoint:** 2.134,47326675 USDT; zero posizioni; pausa `True`; budget AI `False`; uscite sane; 7/8 servizi. Stage riportato `c18a3a9a0cb18c27`; backup 06/12 02:44:16 riferito verificato, senza prova off-host/restore indipendente.
- **Coda:** schermata Termius del proprietario riferisce `RICHIESTE PENDENTI []` per quattro percorsi canonici. Vale come evidenza operatore dell'assenza di richieste pendenti in quel momento, non come controllo live di questa esecuzione.

## Desiderato versus implementato e decisioni

- Candidato PAPER 5.000 desiderato: stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato desiderato: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; budget soltanto proposto 5 USD/5 giorni, max 1 USD/giorno. Nessuna spesa autorizzata.
- Implementato/documentato: Ghost 1.1.0 risulta approvato/installato dal proprietario; Maintenance 1.0.2 ha chiuso il flood Telegram per il comportamento osservato dopo 4/4 cicli naturali, zero timeout e nessun duplicato ricevuto. Non è provata la consegna di un futuro allarme critico reale.
- Intel/Forecast: causa storica ricondotta dall'operatore alla directory Intel mancante; directory Intel e Forecast ora riportate presenti con permessi restrittivi. Il timestamp effettivo Intel riportato è 04/12/2026 22:30:28 UTC e coincide con `INTEL_FAILED_AT`. Questo rafforza la classificazione storica, ma non prova un avvio Intel riuscito.
- La revisione ammette la scelta progettuale di evitare il riavvio Intel intermedio: in un futuro apply autorizzato si avviano prima le uscite e poi Intel, verificando freschezza Intel→Forecast e non soltanto `ActiveState`. Non è autorizzazione a installare.
- Multi-AI Fusion Brain V2 resta fattibilità/audit SHADOW read-only, costo 0 USD, separata da X2. Claude Code Max resta principale e Codex/ChatGPT alternativa; accesso VPS di Codex dichiarato ma non verificato/usato qui.

## Otto anomalie effettive e gate

Fonte: evidenza Termius riportata in EX-00, non controllo VPS indipendente.

1. Intel failed;
2. Intel riavviato cinque volte;
3. Forecast riavviato tre volte;
4. Intel tra le unità fallite;
5. alert eseguiti per Forecast e Intel;
6. Signal Lab/Intel non aggiornato;
7. Fusion stale;
8. runner senza analisi completata da oltre un'ora.

- Lo script `7fa5309…` ammette soltanto l'alert Intel singolo e non la mancata analisi runner: rifiuterebbe almeno due condizioni reali. Vietato allargare genericamente l'allowlist.
- I due alert richiedono prove strutturate di esito, timestamp storico, Forecast sano e contatore coerente. L'inattività runner è ammissibile solo con stato effettivo halted/paused e con pausa, zero posizioni/coda, budget assente e uscite sane. Resta da spiegare `Fusion stale`.
- L'assenza di coda e il timestamp Intel ora hanno evidenza operatore; restano da acquisire le prove strutturate mancanti e da correggere/testare script e comando prima del `--check` reale.

## Branch, PR, SHA e test con fonte

- RC84 SuperBot-Trading PR [#80](https://github.com/alexiptv82/SuperBot-Trading/pull/80): verificata aperta/DRAFT/non unita, head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. La descrizione continua a dire che i test sintetici sono scritti ma non eseguiti indipendentemente; non si assume CI verde. Fonte storica separata: backend 7.003 passati/9 esclusi/3 xfailed, frontend 124/124, browser 71/71 dalla fonte Claude.
- Evolution-X PR [#3](https://github.com/alexiptv82/SuperBot-Evolution-X/pull/3): verificata aperta/DRAFT/non unita, base `f949698861759fdc04e3184326ef31307f3fa872`, head invariato `a187f7d6fe3357dd5135370d932d4aa81a93ddbe`. Fonte PR: 40 PASS installer/new-run e 6/6 casi mirati sul candidato finale, `systemd-analyze verify`, install/new-run/restore-run isolati e confronto V3 byte-per-byte; non rieseguiti qui, nessuna API reale o modello VPS.
- Procedura di revisione: ramo `work/x2-installation-review-codex`, commit [`7fa530959a326b8c2af37dc7eeef89cc6c04c9c7`](https://github.com/alexiptv82/SuperBot-Evolution-X/commit/7fa530959a326b8c2af37dc7eeef89cc6c04c9c7). Revisione indipendente: SHA-256 ricalcolato sui 19.908 byte GitHub e coincidente con `a25ae7009ec4c17c2dacdcb74819b727e27a0cba3c651975213363cbf4f4cdc9`. I 6 PASS restano laboratorio con mock systemd/scambi e non equivalgono a esecuzione privilegiata.

## Backup, chiavi e stato modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma **non installato**; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host. Nessun segreto letto o pubblicato.
- **Eseguito:** acquisizione documentale dell'evidenza proprietario su coda vuota e timestamp Intel. **Preparato:** script/comando/test X2, PR #3 ed extbackup. **Non eseguito/non approvato:** diagnostica VPS di questa esecuzione, `--check` reale, staging privilegiato, installazione X2, restart Intel/V3, merge, deploy, reboot, reset, ordini, API a pagamento, nuova run PAPER o LIVE.

## Blocker, prossime attività e ripresa

1. Riprendere da PR #3/head `a187f7d…` e procedura `7fa5309…`; mantenere PR DRAFT e X2 **NO-GO**.
2. Correggere script/comando con riconoscimento stretto della combinazione reale; aggiungere regressioni su doppio alert, runner paused/halted, Fusion stale e anomalie sconosciute, quindi pubblicare nuovo commit/SHA.
3. Se indispensabile e autorizzato, acquisire con un unico controllo diagnostico aggregato le sole prove strutturate ancora mancanti: stato/contatori Forecast, runner halted/paused e causa Fusion stale. Non riavviare V3 per azzerare gli allarmi.
4. Eseguire prima `--check` privilegiato, previa autorizzazione distinta per eventuale staging; qualunque apply/collaudo PAPER richiede un ulteriore consenso, zero posizioni/coda, uscite sane, backup/rollback e confronto V3 verificati. Conservare Maintenance 1.0.2, storici/EventJournal, extbackup “non installato” e age “verifica solo locale”; nessun LIVE.

---
