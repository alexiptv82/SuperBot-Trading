# Checkpoint verificabile SuperBot-Trading · 22/12/2026 20:44 Europe/Rome

## PL-13A e PL-14A · eseguiti nel LAB offline

- **Mandato.** Nella conversazione «Verifica redditività SuperBot» l’utente ha approvato la prosecuzione della prova LAB. PL-13A ha provato R, una singola ipotesi di rientro verso la media attribuita a ChatGPT, derivata dalla specifica senza breakout. Il rapporto PL-14A conferma l’esito di R sul campione di sviluppo gennaio–marzo 2026. Le proposte alternative degli altri autori restano da ricevere. Il pacchetto di dipendenze «PL-12A-13A-LAB-20261222.zip» è reperibile in Libreria.
- **PL-14A.** Replay sullo stesso trimestre già osservato, BTCUSDT ed ETHUSDT, 5.000 USDT virtuali per scenario senza reset mensile, costi e rischio PL-09B, Guardian nativo. Il piano osserva solo le chiusure già disponibili nel rispettivo replay di controllo. Dopo almeno cinque chiusure sospende i nuovi segnali se il cumulato netto in unità di rischio è negativo, con possibile riattivazione al ritorno a zero o sopra. Le uscite restano invariate.

| Scenario | Netto (USDT) | Max drawdown | Chiuse |
| --- | ---: | ---: | ---: |
| F, ingressi ChatGPT e gestione Nemotron | +370,91 | 1,226% | 13 |
| R, rientro verso la media PL-13A | −264,18 | 5,992% | 42 |
| S, F e R senza memoria | +83,55 | 4,232% | 55 |
| M, F e R con memoria | +326,88 | 1,224% | 18 |

- **Lettura.** M supera S di 243,32 USDT e resta 44,03 USDT sotto F. Il criterio più severo del piano, superare l’equity di F senza peggiorare il drawdown, fallisce. La regola ha sospeso R dopo cinque chiusure e filtrato 91 candidature. Nessuna riattivazione osservata. M conserva 13 operazioni F e ne chiude cinque R. La soglia è esplorativa e il test usa un solo trimestre già osservato. Nessuna prova di apprendimento autonomo o di efficacia su periodi distinti.
- **Test e fonti.** «PL-14A-rapporto.md» registra due processi con JSON identici e controlli F/R coincidenti con gli originali, zero violazioni Guardian, ingressi o uscite alla cieca e posizioni residue. Nessun accesso al secondo trimestre o a campioni protetti, servizio di trading o costo API. In questo checkpoint ho verificato il CRC dello ZIP PL-14A, tutte le otto impronte del manifest e l’identità del testo del rapporto, al netto del ritorno a capo finale. Ho confrontato le quattro righe numeriche, i differenziali e il conteggio delle candidature bloccate con `uno.json`. Replay presi dal rapporto, senza riesecuzione in questo checkpoint.
- **Ripresa.** Conservare F congelata e i controlli PL-14A. PL-14B per l’autocorrezione risulta proposto negli estratti. Protocollo, approvazione ed esecuzione non sono attestati. Per PL-15 eventuali mesi aggiuntivi richiedono provenienza, separazione e mandato verificati. PL-06A resta separato. Nessuna nuova evidenza live VPS, modifica operativa o promozione PAPER H24.

## PL-12B · secondo trimestre storico, esito positivo con riserva

- **Mandato.** Nella conversazione «Verifica redditività SuperBot», il custode ha confermato il 22 dicembre alle 18:44 CET che aprile, maggio e giugno 2026 per BTCUSDT ed ETHUSDT erano liberi da riserve, inclusi i campioni X2. Il via libera riguarda PL-12B offline con capitale virtuale. Il possibile uso precedente in X2 impedisce di assumere indipendenza piena. PL-06A resta separato. Nessuna autorizzazione PAPER H24 o reale.
- **Test eseguito secondo il rapporto.** F, ChatGPT, Nemotron e B (almeno 3/7) sono stati congelati a partire da PL-11 e confrontati dal 1º aprile al 1º luglio 2026 escluso, UTC. 5.000 USDT virtuali per conto, senza reset mensile. Segnali orari, esecuzione simulata a 5 minuti, rischio e Guardian invariati. F combina gli ingressi ChatGPT con la gestione Nemotron. Le regole sono predefinite, senza decisioni di modelli durante il replay.

| Configurazione | Netto (USDT) | Max drawdown | Chiuse |
| --- | ---: | ---: | ---: |
| F | +150,34 | 1,148% | 11 |
| ChatGPT | +96,01 | 1,538% | 10 |
| B, almeno 3/7 | +19,26 | 1,801% | 12 |
| Nemotron | +12,54 | 1,606% | 9 |
| Inattivo, riferimento contabile | 0 | 0% | 0 |

- **Lettura.** F soddisfa i tre criteri riportati sul trimestre. Il netto supera ChatGPT di 54,33 USDT e il drawdown è inferiore di 0,39 punti percentuali. Sui dieci segnali comuni la differenza è −7,19 USDT. Una sola operazione aggiuntiva contribuisce +61,51 USDT. Escludendo la coppia abbinata più favorevole, con quantità osservate e senza ricalcolo del portafoglio, il vantaggio diventa −10,11 USDT. Il campione sostiene altra verifica. Non dimostra superiorità replicabile, operatività di un Council o affidabilità H24.
- **Integrità e controlli riportati.** Il controllo preliminare ha fermato il caricamento prima dei replay per un giorno mancante nei mark mensili di giugno. Aggiunti due ZIP giornalieri ufficiali dello stesso giorno e serie, senza interpolazione. Il rapporto registra 20 checksum, quattro confronti esatti nella regressione gennaio–marzo, due repliche del secondo trimestre coincidenti e zero violazioni Guardian, ingressi o uscite alla cieca e posizioni residue. Nessun accesso a campioni protetti, API a pagamento, ordine o servizio avviato. Fonte: «PL-12B-rapporto.md» e relativo pacchetto in Libreria.
- **Verificato durante il checkpoint.** CRC del pacchetto, 58 impronte del manifest e corrispondenza del rapporto tra ZIP e Libreria salvo il ritorno a capo finale. Netto, drawdown e numero di chiusure sono stati confrontati con `Q2.json`. Replay e acquisizione di dati non sono stati ripetuti. Il materiale del LAB resta privato.

## Percorso LAB precedente

- PL-07C, sul campione osservato di ottobre, ha riprodotto il Conservative e documentato 562 candidati, 10 operazioni e 297 etichette deduplicate sulle 300 richieste per il fit. PL-07D era la proposta di inventario storico. Nessun fit o integrazione dei provider è attestato da questa prova. [Checkpoint PL-07C](https://github.com/alexiptv82/SuperBot-Trading/blob/458d295c7926345a0c34375f272dcb1ef44059cb/diario/2026-12-22_1552_checkpoint-diagnosi-pl07c.md)
- PL-08B, controllo esplorativo su ottobre, non ha dimostrato vantaggio dell’adattiva. PL-09B, sviluppo retrospettivo gennaio–marzo, ha riportato −491,72 USDT per Conservative, −378,40 per la politica fissa e −437,35 per l’adattiva. [Checkpoint PL-08B e PL-09B](https://github.com/alexiptv82/SuperBot-Trading/blob/1d8960b14540473ed260a7b33e513ab06e9e8705/diario/2026-12-22_1652_checkpoint-lab-pl09b.md)
- PL-10G e PL-11 hanno confrontato proposte tradotte in regole sul primo trimestre già osservato. Il criterio principale del voto 4/7 non è stato superato. F è emersa come ipotesi e PL-12B ne registra la prima verifica su un trimestre diverso. [Checkpoint PL-10G e PL-11](https://github.com/alexiptv82/SuperBot-Trading/blob/a1a4220bb1a2ce5ea6a48f5b3e18b408c8b25f67/diario/2026-12-22_1748_checkpoint-lab-pl11.md)

## PL-06A · calendario assegnato e verifica documentale

- Nella conversazione «Verifica redditività SuperBot», il custode ha approvato il calendario, attestato che l’intervallo futuro non è riservato ad altri esperimenti e autorizzato acquisizioni gratuite e replay A/B offline alle scadenze. Il registro colloca la registrazione della dichiarazione alle 12:13:30 CET del 22 dicembre, prima del warmup previsto. L’approvazione è attestata in chat. PAPER H24 e ordini reali restano senza via libera. Il protocollo a 42 giorni è distinto e PL-03B rimane sospeso.
- Sono stati riletti registro, calendario effettivo e rapporto «PL-06A-controllo-anticipato-20261222.md». In questo checkpoint sono state verificate le cinque impronte di registro, calendario, ZIP del LAB, preregistrazione e configurazioni nello ZIP. Le date coincidono tra registro e calendario. Il rapporto del controllo anticipato documenta anche 240/240 impronte del manifest, 74/74 archivi storici e 49/49 impronte del manifest del motore. Nessun replay economico o acquisizione dati è stato eseguito per questo checkpoint.

| Tappa prevista | Europe/Rome (CET) | UTC |
| --- | --- | --- |
| Inizio warmup, 612 barre per simbolo | 22/12/2026 12:15 | 22/12/2026 11:15 |
| Inizio valutazione A/B, 51 ore dopo | 24/12/2026 15:15 | 24/12/2026 14:15 |
| Confine giorno 7, 2.016 barre di valutazione | 31/12/2026 15:15 | 31/12/2026 14:15 |
| Confine giorno 14, 4.032 barre cumulative | 07/01/2027 15:15 | 07/01/2027 14:15 |

- BTCUSDT ed ETHUSDT, 5.000 USDT virtuali per braccio, seed 5. A è il Conservative congelato a `e6515ce662a39681e6612a7e182d7118947b07a0`. B cambia solo l’esclusione di Toro2. Commissione 6 punti base per lato, spread proxy 8, slippage mercato 1 e stop 2. Rischio, uscite e Guardian sono uguali. La prima lettura è descrittiva. La seconda è favorevole a B solo con equity superiore ad A, netto B positivo e drawdown B al massimo quello di A. Verificare che il prefisso dei primi sette giorni si riproduca nella seconda lettura. I dati sul confine e quelli successivi sono esclusi.
- **Blocco prima dell’acquisizione.** Il rapporto anticipato osserva che i contenitori giornalieri e il funding mensile usati nella prova storica possono includere periodi fuori dalla finestra autorizzata. Disponibilità, condizioni d’uso correnti e copertura dei dati futuri restano da accertare. Prima di ogni acquisizione verificare i metadati dei campioni protetti e cercare file con intervalli compatibili. Per un archivio indivisibile servono prima dell’acquisizione autorizzazione circoscritta e attestazione di estraneità ai campioni protetti per l’intero contenitore. Il filtro dopo il download lascia irrisolto il vincolo di acquisizione. Se le condizioni mancano, registrare il blocco e tenere ferme le letture. Funding mancante resta tale. Il calendario assegnato resta la fonte delle scadenze.
- Il controllo anticipato e gli estratti consultati non segnalano nuovi conflitti documentati. L’attestazione riguarda l’intervallo futuro assegnato. L’inventario storico richiesto da PL-03B resta incompleto. La finestra è assegnata e il controllo non fornisce risultati economici.

## Stato e decisioni da riprendere

- **Mandato.** SuperBot resta PAPER. Infinity Fusion prosegue come LAB offline per misurare redditività netta, drawdown e qualità degli ingressi e delle uscite con costi, funding e slippage espliciti. Council a consenso unanime sullo stesso piano, Guardian e controlli di uscita indipendenti sono obiettivi documentati. Sono ammessi `NO_TRADE` e slot vuoti. Budget LAB aggiuntivo 0 USD. PAPER operativo di Infinity Fusion e LIVE sono senza via libera. Lo stop del collaudo Evolution X2 del 10 dicembre è un fatto storico.
- **Conferma utente, 22 dicembre alle 11:04 CET.** Il trading reale non è mai stato attivato e, secondo l’utente, non ci sono posizioni reali aperte. Le associazioni storiche di Falco e Toro a Bitget erano configurazioni. Nessun riscontro indipendente su Bitget in questo checkpoint. Lo stato delle posizioni PAPER è ancora da verificare. Fonte: estratto accessibile della conversazione «Verifica redditività SuperBot».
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
| Trading `diario`, base di questa scrittura | `2dd4149fcc57fb6bc3f218d91aea0e741b8a48dd` | La sezione corrente della Libreria v392 coincideva byte per byte con l’ultimo checkpoint GitHub. [Commit](https://github.com/alexiptv82/SuperBot-Trading/commit/2dd4149fcc57fb6bc3f218d91aea0e741b8a48dd) |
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
3. **LAB.** Ripartire da PL-12B, PL-13A e PL-14A, conservando F congelata. La specifica PL-13 e le ipotesi ancora attese sono nel [checkpoint precedente](https://github.com/alexiptv82/SuperBot-Trading/blob/2dd4149fcc57fb6bc3f218d91aea0e741b8a48dd/diario/2026-12-22_1946_checkpoint-mandato-lab-pl13.md). PL-14B e PL-15 restano proposte. Per PL-06A usare registro e calendario assegnati, con controllo dei confini e del perimetro di acquisizione. PL-03B resta sospeso.
4. **H24.** Usare la baseline consolidata `h24-council` a `e6515ce662a39681e6612a7e182d7118947b07a0`, registrata nel checkpoint precedente, con chiusura manuale disabilitata. D6b-R resta in attesa di riesame. Qualifica del server effettivo, verifiche e approvazioni per il PAPER con feed di mercato restano distinte.
5. Questo checkpoint aggiorna la documentazione. Restano fuori perimetro codice operativo, merge, deploy, GitHub Actions, interventi sulla VPS, reboot, reset, ordini e API a pagamento.

