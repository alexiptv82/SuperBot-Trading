# Checkpoint verificabile SuperBot-Trading — 28/11/2026 21:47 Europe/Rome

## Novità verificata e limiti della prova

Una conversazione recente effettivamente accessibile riporta una verifica **read-only** della VPS alle **20:57 Europe/Rome** circa, svolta durante attività separate su Evolution X:

- Brain originale ancora in pausa (`superbot-ops`: pausa **ATTIVA**);
- runner originale senza nuovi cicli dal **27/11/2026 07:36**;
- servizi originali osservati attivi e uscite storiche ancora attive;
- servizio periodico `superbot-extbackup` con ultimo esito positivo riportato alle **03:23**.

Nessuna modifica al Brain originale è stata effettuata durante quella lettura. L'evidenza non certifica posizioni/P&L correnti, correttezza di tutte le dipendenze di uscita, contenuto o ripristinabilità del backup, copia off-host/SFTP, né installazione del ramo storico `work/extbackup-bot-stopped-20261109`. Il servizio periodico osservato non è prova che quel ramo preparato sia stato installato.

## Stato consolidato

### Obiettivi, perimetro e decisioni utente

- Tre portafogli distinti **Falco**, **Toro** e **Brain**, esclusivamente **PAPER**; preservare storici, wallet simulati, database, memoria dei trade ed `EventJournal`.
- `NO_TRADE` e slot vuoti restano esiti validi; niente chiusure forzate, reset, merge, deploy, LIVE o ordini senza autorizzazione separata.
- Decisione vigente: Brain originale in pausa per evitare nuove analisi/aperture e costi AI, mantenendo uscite e protezioni; sviluppo strategico spostato su Evolution X, che resta progetto separato.

### Falco e Toro

- Nessuna nuova configurazione o decisione verificata in questa esecuzione.
- Stato storico: Falco SHORT da conservare; Toro sospeso/abbandonato come direzione operativa. Non dedurre attività corrente senza una nuova verifica live specifica.

### Brain originale — desiderato rispetto a implementato/osservato

- **Desiderato:** PAPER, capitale 2.000 USDT, 10 slot, universo 27 strumenti, DeepSeek analista principale e Claude consulente, leve 20–50x, margine 350–400 USD, ingressi selettivi, parziali e salvadanaio; niente nuove aperture durante la pausa, uscite preservate.
- **Ultima baseline implementata dimostrata:** Brain Evolution V2. La proposta V3 `f9ae6e8bf8` risulta generata/preparata ma non approvata per installazione.
- **Osservato 28/11 read-only:** pausa ancora ATTIVA; runner senza cicli dal 27/11 07:36; servizi originali e uscite storiche osservati attivi. L'ultima diagnostica completa precedente riportava runner `halted` e quattro journal PAPER con zero posizioni, ma questo checkpoint non ripete il conteggio delle posizioni.
- Dipendenze note: exit Brain Unico dipende dal runner; exit V3 e Close Bridge erano riportati attivi. Prima di arrestare servizi serve verificare owner e dipendenze effettive.

### Backup, chiavi e servizi

- Backup finale cifrato delle quattro run: output operatore del 27/11 riportava **4/4 run**, **5.843 eventi**, **33 file**, **0 errori**, integrità SQLite/catena eventi/hash script e prova locale di decifratura/ripristino superate; quattro archivi cifrati e quattro manifest in directory locale VPS.
- Nuova lettura: `superbot-extbackup` con ultimo esito positivo alle 03:23. Non certifica contenuto, destinazione esterna o restore indipendente.
- Ramo storico `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: ancora classificato **preparato, non installato**; nessuna prova contraria acquisita.
- Copia cifrata della chiave `age` sul PC: PowerShell **`ESITO: VERIFICA OK`** e confronto della chiave pubblica coincidente. È prova locale del PC e **non certifica** il backup sulla VPS o una copia off-host.
- Nessun servizio originale risulta arrestato, disabilitato o cancellato da questa attività; nessun segreto è stato letto o pubblicato.

### Branch, PR, SHA e test con fonte

- Ramo `diario`: checkpoint precedente `41ec4bc23023a2ed5807516b2029a7ca17492f22`; indice precedente `fb0d37e5da568b81717e79166af7d31c66baeccc`.
- RC84 PR **#80** verificata ancora **open**, **draft**, non mergiata; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- RC84, fonte storica run `42681449471`: backend 7.003 passed/9 deselected/3 xfailed; frontend 124/124 e build compilata; browser 71/71 su ambiente sintetico, non prova VPS o Android fisico.
- Brain, non rieseguiti ora: V2/V3 5.588; Builder 158; Jest 212; restart 13/13; simulatore 2/2; integrazione 5.500 con 1 skipped. Non dichiarare questi test come appena eseguiti.

### Eseguito, preparato, non approvato

- **Eseguito/verificato:** pausa Brain; backup locale cifrato finale 4/4 secondo output operatore; verifica locale PC della chiave age; lettura VPS read-only del 28/11; documentazione di questo checkpoint.
- **Preparato ma non installato/completato:** ramo backup esterno bot-stopped; pensionamento reversibile dei servizi; proposta Brain V3; restore da destinazione esterna e inventario memorie extra.
- **Non approvato/non eseguito:** merge/deploy PR #80, modifiche operative, arresto/rimozione servizi, riavvio/reset, nuovo run PAPER, LIVE, ordini, uso API a pagamento.

### Blocker e prossime attività

1. Verificare con mandato separato la catena delle uscite/owner prima di qualsiasi arresto del runner o pensionamento.
2. Confermare contenuto, copia off-host e restore in destinazione indipendente dei backup; non inferirli dall'esito del servizio periodico.
3. Inventariare eventuali memorie extra non incluse e mantenere intatti `EventJournal`, database e storici.
4. Lasciare RC84 e il ramo extbackup non installati finché non esiste approvazione esplicita.
5. Prima di descrivere posizioni, P&L, provider AI o servizi come correnti, ripetere un controllo live read-only autorizzato.

### Istruzioni di ripresa

Leggere questo checkpoint, poi `STATO.md` sul ramo `diario`, il checkpoint GitHub del 27/11 12:47 e la PR #80 agli SHA sopra indicati. Separare sempre SuperBot-Trading originale da SuperBot Evolution X. Le conversazioni recuperabili non costituiscono trascrizioni integrali delle chat eliminate. Non riportare segreti, valori sensibili o dettagli di accesso VPS.
