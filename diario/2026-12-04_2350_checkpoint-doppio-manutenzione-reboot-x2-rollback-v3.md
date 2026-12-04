# Checkpoint verificabile SuperBot-Trading — 04/12/2026 23:50 Europe/Rome

> **Novità verificata nelle conversazioni accessibili:** dopo la correzione dei permessi, la manutenzione Ubuntu 1.0.1 risulta installata e verificata; il reboot autorizzato è riuscito con kernel `6.8.0-151`. È stata poi autorizzata ed eseguita la transizione X2/V4 con stage `c18a3a9a0cb18c27`, ma la verifica finale ha fallito su Fusion Intelligence (`ExecMainStatus=226` / `EXIT_NAMESPACE`) e la procedura ha ripristinato V3. **Stato finale riportato: X2 non attivo, V3 ripristinata, 7/8 servizi, Fusion Intelligence fermo, uscite sane, zero posizioni, capitale 2.134,47 USDT, budget AI disattivato.** Questo checkpoint non ha accesso diretto alla VPS.

## Stato consolidato

- **Perimetro:** esclusivamente PAPER e documentazione; preservare storici ed EventJournal. Nessuna modifica operativa è stata eseguita da questo checkpoint; nessun merge, GitHub Actions, ordine o API a pagamento.
- **Obiettivo:** un solo portafoglio PAPER con cervello adattivo e Risk Manager indipendente; 200–300 USDT netti/giorno come direzione, mai garanzia; pochi trade selettivi, `NO_TRADE` valido, uscite e protezioni indipendenti dall'AI.
- **Storico Falco/Toro/Brain:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88], poi 251 SHORT a -0,23 R. Brain/V2: 320 decisioni, 306 analisi, 14 timeout, 286 astensioni, 20 proposte OPEN, una operazione, costo 0,94602 USD; equity 1.913,94, zero posizioni e APT circa -86 USD/-1 R. Sono confronti storici, non run da riattivare.
- **V3 PAPER:** stage storico dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`. Dopo il rollback X2, la conversazione riporta il portafoglio V3 ripristinato a 2.134,47 USDT e zero posizioni. Il dato proviene dalla sequenza operativa e non da una verifica live indipendente di questo checkpoint.

## Decisioni utente e roadmap

- Completare e testare tutti gli strumenti prima dell'avvio; Claude Code resta flusso principale, Codex alternativa; Fable spento inizialmente.
- Roadmap Multi-AI SHADOW approvata come laboratorio esterno e separato da X2. Non autorizza implicitamente provider, spese, integrazione nella strategia attiva, PAPER/LIVE o modifiche operative.
- L'utente ha dato autorizzazioni distinte per: manutenzione 1.0.1, reboot, quindi transizione X2. La separazione delle autorizzazioni va mantenuta anche in futuro.
- Opus propone LONG/SHORT/NO_TRADE e gestione; DeepSeek esplora selettivamente; radar/News/Fusion informano; Risk Manager, Guardian, rete D e uscite possono ridurre o rifiutare.
- **Limite degli strumenti:** Codex dispone di GitHub, codice e test, ma non risulta configurato con accesso SSH diretto alla VPS; non può certificare autonomamente diagnostica/installazioni live. Le operazioni VPS riportate provengono dalla conversazione/strumento che le ha eseguite.

## Manutenzione Ubuntu 1.0.1 e reboot

- Pacchetto `superbot-manutenzione-1.0.1.tar.gz`, SHA-256 `e6f297af67be3e1721ccfbac3124d54abce7ee3c6da96bd8c1760bba20f038c7`.
- Primo tentativo: fallito il test Telegram con `Permission denied` perché `umask 077` aveva lasciato directory programma/versione `0700`; rollback automatico.
- Dopo la correzione dei permessi, la conversazione riporta installazione 1.0.1 riuscita: test Telegram, servizi, monitoraggio e registrazione superati; motore trading invariato.
- Reboot successivamente autorizzato e riuscito; kernel attivo riportato `6.8.0-151`. Dopo il riavvio: 8/8 servizi EVX, uscite sane, PAPER in pausa, zero posizioni, capitale 2.134,47 USDT, budget AI disattivato e backup verificato secondo la fonte.
- Non confondere il backup verificato nel precheck operativo con l'extbackup esterno: l'installazione dell'extbackup non risulta avvenuta.

## Transizione X2/V4: tentata e ripristinata

- Stage autorizzato e usato: `superbot-evx-stage-c18a3a9a0cb18c27`; `transizione.py` SHA-256 `492fc275c3c108ae927a6ce32644875d4508aed1c89dced6a428d2e1c7662d77`. Non usare il precedente stage `8c0b723511409fdc`.
- Durante la transizione è stato creato il portafoglio X2 PAPER da 5.000 USDT.
- La verifica finale ha fallito su `superbot-evx-intel.service`: `ExecMainStatus=226` / `EXIT_NAMESPACE`. Ipotesi riportata, non ancora confermata: directory Intel/Forecast non create nel percorso di cambio portafoglio.
- La procedura ha eseguito il rollback a V3. Stato finale riportato: V3 a 2.134,47 USDT, zero posizioni, budget AI disattivato, uscite sane, 7/8 servizi e Fusion Intelligence fermo.
- Il portafoglio X2 creato durante il tentativo non prova che X2 sia installato/attivo; il collaudo X2 resta **NO-GO temporaneo** finché causa e ripristino completo non sono verificati e corretti.

## Configurazione e rischi: desiderato versus implementato

- Candidato PAPER 5.000: richiesta stratega fino al 3%, hard cap 2% (~100 USDT), minimo 0,75%; rischio aperto 10%, stesso lato 8%, margine/posizione 30% max 1.500, totale 60%, leva 1–50, floor 3.500. Config SHA-256 `d9c8e9739e09f898f4b731df89bf378321b8192fbb01a547fd20e6bb51d1f0b8`.
- Candidato X2: `x2_news=on`, `x2_radar=opus`, `x2_explorer=deepseek`, `x2_director=off`, Profit Guard D `rete`; persistenza tentativi fail-closed. Budget soltanto proposto: 5 USD/5 giorni, max 1 USD/giorno; dopo il rollback il budget risulta disattivato.
- Ghost 1.1.0 risulta approvato/installato dal proprietario; non è stato verificato live qui.
- Correzione chiusura Android: `Referrer-Policy: same-origin` in `evolution-x/evx_dashboard_page.py`; prova reale sul telefono dell'utente non ancora documentata.

## Riferimenti, PR e test verificati alle 23:50 Europe/Rome

- SuperBot-Trading `diario` prima di questo checkpoint: `4eada36d51f7ec6b08f63edb2cba63600d0861e6`; `STATO.md` blob `fa0e1366684ab8a83f405765df78559f26d83e23`; checkpoint precedente blob `48c4bfdecf7d5398fb3d28deabef814f9dbb2fe0`.
- Evolution-X `main` `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`; `x2/select-intelligence` `232cc10ff9d09ca43f9a228a1b58992af5161b23`; `x2/manutenzione` `1d86cde950fb3580f1d7ab8a764995ba40abfa11`; `x2/rilasci` `3954a0bffae7af6cdfb45b03a9b54fe5f99f9b8b`; `x2/remote-ops` `b601bf8adf2e72a20b4236035df8553aaf5fe285`.
- Nessun avanzamento GitHub dei rami sopra è stato rilevato nonostante la correzione/installazione operativa; non attribuire al repository una correzione non committata.
- Evolution-X PR #2 open/draft/non merged: head `80e4d784ece611ca6c4104ae49e069778d9a2cfa`, base `903aca25ed5706cb653f0db7a5dfe40b7f5fa771`.
- RC84 PR #80 open/draft/non merged: head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Fonte CI: backend 7.003 passed/9 deselected/3 xfailed, frontend 124/124; browser 71/71 dichiarato da Claude.
- Test fonte X2: 5/5 mutazioni, 37/37 mirati, regressione 3.383; dashboard/chiusura 97 e transizione 249/249. Manutenzione 1.0.1: 77 prove e 9/9 mutazioni dichiarate; installazione reale ora positiva dopo la correzione. Il fallimento `EXIT_NAMESPACE` dimostra però una lacuna della transizione reale non coperta dal 249/249. Questo checkpoint ha rieseguito 0 test.

## Backup, chiavi e stato delle modifiche

- Extbackup `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/testato offline ma non installato; non certifica backup off-host o restore VPS.
- Chiave age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`** e chiave pubblica derivata coincidente. Prova la copia cifrata locale; **non certifica il backup sulla VPS**, freschezza o ripristinabilità off-host.
- Patch V3 dashboard SHA-256 `38d211dda0caf772622bbe5e7546f3d90b7276e1fdb9ea7b2f9e3d402634988d`: verificata ma non applicata.
- **Eseguito nelle fonti:** manutenzione 1.0.1 installata dopo correzione; reboot sul kernel 6.8.0-151; transizione X2 tentata e rollback V3 eseguito. **Attivo riportato:** manutenzione 1.0.1 e V3 ripristinata; 7/8 servizi, Intel fermo. **Preparato/non attivo:** X2/transizione, Remote Ops, extbackup, patch V3. **Non approvato/eseguito:** collaudo X2 dopo il fallimento, nuove spese, provider SHADOW, Fable, Remote Ops, off-host, merge `main`, ordini.
- Nessun segreto letto o pubblicato.

## Blocker, prossime attività e istruzioni di ripresa

1. Partire da questo checkpoint e dalle voci append-only; non inventare chat perse o stato VPS.
2. Trattare X2 come non attivo e il collaudo come NO-GO finché `superbot-evx-intel.service` resta in `EXIT_NAMESPACE`.
3. Eseguire diagnosi read-only della namespace del servizio e verificare l'ipotesi delle directory Intel/Forecast mancanti. Non applicare correzioni o ritentare la transizione senza autorizzazione distinta.
4. Verificare che il rollback abbia ripristinato integralmente V3, che il servizio Intel possa essere riportato sano senza alterare trading/storici e che EventJournal, capitale e zero posizioni coincidano.
5. Conservare attiva la manutenzione 1.0.1 solo se la verifica post-reboot resta positiva; documentare qualsiasi differenza tra correzione installata e ramo GitHub invariato.
6. Tenere il laboratorio Multi-AI separato da X2 e a costo zero; roadmap approvata non significa deploy o integrazione.
7. Prima di un nuovo tentativo X2: zero posizioni/richieste, PAPER, budget disattivato, 8/8 servizi e uscite sane, backup/rollback verificati. Preservare EventJournal e storici.
