# Evolution X — accesso al repository ufficiale e ramo X2 — 03/12/2026 05:08 Europe/Rome (Claude)

> Solo laboratorio e documentazione. Nessuna modifica operativa alla VPS, nessun deploy, nessun merge, nessuna credenziale toccata o stampata. Trading esclusivamente PAPER.

## Diagnosi del 404 (sola lettura)
- Sulla VPS non ci sono `gh`, variabili GH_/GITHUB_, helper di credenziali Git né file di credenziali HTTPS. L'unica autenticazione è SSH con due chiavi deploy per repository (alias per SuperBot-Trading e per Evolution-X).
- La chiave di Evolution-X (creata il 29/11) rispondeva «Permission denied (publickey)»: GitHub non la conosceva, perché non era mai stata registrata.
- Il connettore GitHub di claude.ai è autenticato sull'account giusto ma vede solo i quattro repository pubblici; il repo privato risponde 404 (GitHub usa 404 anche per un repo privato non visibile al token).

## Esito
- Il proprietario ha registrato la chiave pubblica come Deploy key con scrittura (impronta verificata prima: `SHA256:P6xp34X09PPjCrc9DjW+TZgrSxLaNacBB/wDaWWv/k8`).
- `ssh -T`: autenticazione riuscita su `alexiptv82/SuperBot-Evolution-X`. Rami remoti prima del push: `main` 903aca2 (importazione del 25/11), `work/ex02-isolation-shield` 80e4d78, `claude/superbot-watchdog-exit-review-1rzeo2` 24c5bab, `release/ex10-80e4d78` 1725191.
- La storia locale di sviluppo discende da 80e4d78 (genitore del commit d1778c0 del bundle del 29/11); `main` è antenato del lavoro. Il repo locale era «tagliato» a d1778c0: scaricata la storia dei soli rami `work/ex02-isolation-shield` e `main` (nessun file modello pesante), rimosso il limite, `git fsck` pulito, 150 commit raggiungibili.
- **Push riuscito** su un ramo nuovo, senza force e senza toccare `main`: `x2/select-intelligence` @ `10f8b3b` (13 commit nuovi: allineamento del codice installato 29/11–02/12 e blocchi 1–3 X2). `main` e gli altri tre rami invariati, verificato con `ls-remote` dopo il push. Quindi la scrittura funziona.
- Controllo preventivo dei segreti sui file tracciati: solo segnaposto nei test; nessun valore reale.

## Da verificare
- **Protezione di `main`: non verificabile da SSH** e il connettore non vede il repo. Per non rischiare non ho provato nessuna scrittura su `main`. Una Deploy key con scrittura può scrivere anche su `main` se non protetto: serve conferma in Settings → Branches/Rules.
- **Issue #1 (diario di ChatGPT): ancora non leggibile dal connettore** (404 su issue, rami e commit). Una Deploy key non legge le issue. Serve che il connettore veda il repo (selezione dei repository nell'app installata e ricollegamento del connettore).

## Regole da qui
- Sviluppo X2 sul ramo `x2/select-intelligence` del repository ufficiale (remoto `evx` in `wt-x2`, push predefinito limitato a quel ramo). Il pacchetto pubblico in SuperBot-Trading resta una copia di BLOCCO-2-3 (@ `3a09acdd`); il diario continua qui.
- Mai push su `main`, mai force, nessun merge, deploy o modifica operativa senza autorizzazione.
