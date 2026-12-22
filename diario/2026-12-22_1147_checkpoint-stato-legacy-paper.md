# Checkpoint verificabile SuperBot-Trading · 22/12/2026 11:47 Europe/Rome

## Stato e decisioni da riprendere

- **Mandato.** SuperBot resta PAPER. Infinity Fusion prosegue come LAB offline per misurare redditività netta, drawdown e qualità degli ingressi e delle uscite con costi, funding e slippage espliciti. Council a consenso unanime sullo stesso piano, Guardian e controlli di uscita indipendenti sono obiettivi documentati. Sono ammessi `NO_TRADE` e slot vuoti. Budget LAB aggiuntivo 0 USD. PAPER operativo di Infinity Fusion e LIVE sono senza via libera. Lo stop del collaudo Evolution X2 del 10 dicembre è un fatto storico.
- **Nuova conferma utente, 22 dicembre alle 11:04 CET.** Il trading reale non è mai stato attivato e, secondo l’utente, non ci sono posizioni reali aperte. Le associazioni storiche di Falco e Toro a Bitget erano configurazioni. Nessun riscontro indipendente su Bitget in questo checkpoint. Lo stato delle posizioni PAPER è ancora da verificare. Fonte: estratto accessibile della conversazione «Verifica redditività SuperBot».
- **Rapporto operativo distinto, rilevazione delle 10:49 CET.** Il rapporto nella stessa conversazione indica monitor Deadman e Observer in errore, runner fermo e servizio uscite degradato. Riporta anche saturazione dello spazio usato dal monitor e visibilità limitata al momento della diagnosi. La causa esatta e l’efficacia delle protezioni restano da accertare. Questo quadro è successivo alla rilevazione delle 08:15. Nessuna verifica diretta della VPS è stata eseguita per questo checkpoint.
- **Avvisi Telegram.** Dopo la segnalazione di oltre cento avvisi, è stata proposta una deduplicazione temporanea, reversibile, limitata al monitor EVX Deadman. L’applicazione è stata sospesa nella diagnosi accessibile. L’estratto successivo discute precondizioni tecniche. Non c’è una conferma di applicazione o di cessazione degli avvisi. La conferma dell’utente sul LIVE riguarda le posizioni reali. Lo stato delle uscite e delle protezioni PAPER richiede un riscontro distinto.

## Portafogli PAPER legacy

| Portafoglio | Configurazione iniziale o desiderata | Evidenza e verifica residua |
| --- | --- | --- |
| Falco / Hawk | 1.000 USDT, 10 slot. Preferenza scalp intraday. | Snapshot 12/11 con 7 posizioni. Associazione storica a Bitget riferita dall’utente. RC84 propone telemetria del ciclo stop. Configurazione effettiva, posizioni e copertura stop correnti da accertare. |
| Toro / Bull | 1.000 USDT, 3 slot. Ingressi più selettivi nella proposta #85. | Snapshot 12/11 con 3 posizioni. Associazione storica a Bitget riferita dall’utente. I limiti e le posizioni correnti restano da accertare. |
| Brain | 2.000 USDT, 10 slot. DeepSeek, `NO_TRADE` valido e soglia equity proposta di 450 USDT. | Portafoglio legacy distinto da Infinity Fusion. Limiti in uso, posizioni e responsabilità del worker uscite da verificare. |

Leva 20–50× e size 350–400 USDT, TP vicini, SL con margine, avvio con cooldown e assenza di chiusure arbitrarie a mezzanotte erano preferenze storiche dei Classici. L’applicazione effettiva richiede evidenza. La ricevuta del 12/11 riporta 3/3 test isolati, integrità SQLite con copie temporanee, quattro servizi PAPER fermi durante quella verifica e tre pause preservate. Lo staging #85 ha riverificato 25 file. [Snapshot](https://github.com/alexiptv82/SuperBot-Trading/commit/999a6223f969624b9f68d20ec262145490910819) · [Staging](https://github.com/alexiptv82/SuperBot-Trading/commit/6371d939db1ec5c8319c0e20cffbb69ab5e762cd)

## Repository, test e backup

| Riferimento | SHA e stato |
| --- | --- |
| Trading `diario`, base di questa scrittura | `b2478dbcdd4c067358385543c2228d7eca1f6e49`. Ultimo checkpoint delle 10:44 e indice riletti. La sezione corrente della Libreria v384 era identica byte per byte al checkpoint GitHub. [Commit](https://github.com/alexiptv82/SuperBot-Trading/commit/b2478dbcdd4c067358385543c2228d7eca1f6e49) |
| Trading `main` | `a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e`. [Commit](https://github.com/alexiptv82/SuperBot-Trading/commit/a1e9722a1a9af32ee045ebf61d7e43858c9a1d5e) |
| RC84 | [PR #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80), bozza aperta e non unita, `0e29a73a36f668643da4088178bacb8616a45ac0`. |
| Correzioni Classici / Brain | [PR #85](https://github.com/alexiptv82/SuperBot-Trading/pull/85), bozza aperta e non unita, `ab7e0b7d991b8f4bd714fccfec23b09a936e6717`. |
| Backup esterno legacy | `work/extbackup-bot-stopped-20261109`, `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`. Preparato, installazione assente secondo i riscontri disponibili. [Commit](https://github.com/alexiptv82/SuperBot-Trading/commit/3dc2116a08058f57fc14b695431f6e3fa1a1ca45) |

- Le PR recenti #118–#123 sul Brain risultano aperte. Evidenza RC84 storica attribuita a #80: 2/2 job offline, 7.003 test backend superati, 9 esclusi e 3 xfailed, 124/124 Jest, build React e 71/71 prove browser sintetiche. Restano da verificare dispositivo fisico, backend sulla VPS e copertura degli stop. Nessun nuovo test RC84 eseguito per questo checkpoint. [PR recenti](https://github.com/alexiptv82/SuperBot-Trading/pulls?q=is%3Apr+sort%3Aupdated-desc) · [CI storico #80](https://github.com/alexiptv82/SuperBot-Trading/pull/80#issuecomment-6749841512)
- **Chiave age sul PC, prova utente.** PowerShell ha restituito `ESITO: VERIFICA OK` e la chiave pubblica derivata coincide. La prova copre la copia cifrata sul PC. Presenza, integrità e ripristino del backup su VPS restano da attestare.
- **Copia LAB e storico.** Nel checkpoint delle 10:44 sono state verificate 240/240 impronte del pacchetto in Libreria. Il ripristino LAB e il replay PL-05 risultano riusciti secondo il resoconto di progetto, con netto A −19,06, B +18,84 e C +13,54 USDT sul campione esplorativo già osservato. Nel rapporto del 19 dicembre risultano salvati e ripristinati 42 database SQLite. Restano da attestare l’archivio operativo completo, EventJournal, storici legacy, copie indipendenti e ripristino integrato isolato. [Checkpoint LAB](https://github.com/alexiptv82/SuperBot-Trading/blob/b2478dbcdd4c067358385543c2228d7eca1f6e49/diario/2026-12-22_1044_checkpoint-pacchetto-lab-verificato.md) · [Recupero database](https://github.com/alexiptv82/SuperBot-Trading/blob/b311767c71e12ed4ccde1a7040ee141d4cfd10e4/diario/2026-12-19_1152_checkpoint-recupero-database.md)

## Roadmap e istruzioni di ripresa

1. Aprire `STATO.md` su `diario` e la prima sezione di `ULTIMO-STATO-SUPERBOT.md` in Libreria. Verificare entrambe per contenuto e versione. Conservare tutti i checkpoint precedenti. Gli aggiornamenti derivati dalle conversazioni si basano sugli estratti accessibili.
2. **Legacy.** Ripartire dalla diagnosi delle 10:49 CET. Quando autorizzato nel lavoro operativo distinto, accertare in sola lettura stato del runner, delle uscite, delle protezioni e delle eventuali posizioni PAPER. Registrare separatamente il riscontro sul filtro e sugli avvisi. Chiudere il perimetro di conservazione di EventJournal e degli storici con ricevute di copie indipendenti e prova isolata, prima di eventuale dismissione.
3. **LAB.** Riprendere da PL-05 e dalla preregistrazione PL-06A: A è la baseline Conservative, B esclude il solo Toro2, C resta secondaria. Attestare via libera, custodia, firma del registro e separazione dall’holdout prima di fissare la nuova finestra prospettica. Tenere PL-03B sospeso prima dell’acquisizione fino a riscontro indipendente sui metadati. I replay esplorativi non determinano promozioni operative.
4. **H24.** Usare la baseline consolidata `h24-council` a `e6515ce662a39681e6612a7e182d7118947b07a0`, registrata nel checkpoint precedente, con chiusura manuale disabilitata. D6b-R resta in attesa di riesame. Qualifica del server effettivo, verifiche e approvazioni per il PAPER con feed di mercato restano distinte.
5. Questo checkpoint aggiorna la documentazione. Restano fuori perimetro codice operativo, merge, deploy, GitHub Actions, interventi sulla VPS, reboot, reset, ordini e API a pagamento.

