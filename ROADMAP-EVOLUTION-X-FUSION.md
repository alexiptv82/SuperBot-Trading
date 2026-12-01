# Roadmap: SuperBot Evolution X Fusion (dal 29/11/2026)

**Decisione del proprietario (29/11/2026).** Evolution X Fusion è l'unico bot operativo di SuperBot. Il vecchio Brain Evolution, Falco e Toro escono dall'ambiente operativo e i loro dati restano conservati integralmente.

Questa roadmap sostituisce le precedenti per la parte operativa. `claude/stato-roadmap-completa.md` (ottobre 2026) resta come storico.

**Regole sempre valide:**
- solo PAPER;
- nessuna spesa AI senza autorizzazione;
- nessuna cancellazione irreversibile;
- ogni attivazione la decide il proprietario.

## Fase 1. Infrastruttura (in corso)

| Passo | Stato |
|---|---|
| Audit risorse VPS | **fatto** (29/11): con la dismissione si liberano circa 700 MiB e la RAM prevista arriva a circa 2.000 MiB (servono 1.500) |
| Backup storico verificato dei vecchi motori | **fatto** (29/11 11:00): 31.840 voci, riverificate con 0 errori; run storico Toro incluso |
| Dismissione reversibile dei vecchi motori | **fatta** (29/11 11:01): 21 servizi fermi e bloccati, anteprime ferme; RAM disponibile da 1.293 a 1.963 MiB |
| Correzioni EVX: falso CRITICO delle uscite, chiave di chiusura della dashboard | **fatte** (29/11 14:14 UTC, `riprendi`): stage `a968ff4d4d4bafaf`, commit `d1778c0`. 35 campioni in 35 minuti: 0 CRITICO, uscite sempre sane, 0 riavvii. Chiusure manuali bloccate fino alla chiave del connettore |
| Copia esterna cifrata del backup storico | **FATTA** (30/11 11:13 UTC): archivio cifrato sul telefono, 3.793.771.082 byte, sha256 `040b9ff2…` identica a quella registrata sulla VPS. Preparazione: **pronta** (29/11 sera): `esporta-storico` in streaming cifrato verso la chiave dei backup EVX, scaricato **da Termux sul telefono** (il proprietario non ha un PC) con una chiave SSH limitata al solo invio dell'archivio (procedura C); decifratura di prova durante il flusso; nessuna copia sulla VPS, niente GitHub, nessuno spazio acquistato |
| Conteggio dei test e 23 fallimenti ambientali | **chiarito** |
| Protezione dei servizi dai test di laboratorio (dopo l'incidente RAM del 29/11) | **attiva e provata** (29/11 14:11 UTC): tetto del laboratorio di 1 GiB, priorità e memoria garantita per EVX (uscite −900), guardia attiva, prove dal vivo superate; test solo con `superbot-lab` |
| Installer EVX: permessi dello stage espliciti | **coperto dalla procedura**: umask 022 e lettura come ogni utente dei servizi prima dei riavvii. La modifica dell'installer non è indispensabile e resta rinviata |
| Connettore Android V2.1 e avvio automatico | ZIP verificato e consegnato (29/11 sera); una riga Termux installa connettore, avvio automatico e chiave per la copia esterna. Prova dopo il riavvio **a cura del proprietario sul telefono** |
| Chiave delle chiusure manuali PAPER | **FATTA** (procedura C, 30/11 10:39 UTC): chiave del connettore V2.1 installata, dashboard riavviata, chiave di esportazione con `restrict`/`from=`/`command=` |
| Accesso SSH con password per utenti non root (`50-cloud-init.conf`) | difetto preesistente, **non toccato**; da chiudere con il consenso del proprietario e una prova che non chiuda fuori Termius |
| Allineamento del repository privato SuperBot-Evolution-X | **pronto**: bundle `d1778c0..5aba2ed` e chiave di deploy dedicata della VPS; attende che il proprietario aggiunga la chiave (scrittura) |
| App SuperBot: Evolution X sezione principale, bot precedenti come storico | **pronta e provata**; ramo `claude/evx-connettore-app-20261129` **pubblicato** (b73bb1d8, senza merge); pubblicazione del sito **autorizzata** il 29/11 (procedura A); primo tentativo (30/11 04:55 UTC) **rifiutato senza modifiche** da un controllo obsoleto sul vecchio Brain; script corretto (`web-evx-principale-b73bb1d8-r2`: servizi EVX attivi + vecchi motori fermi; test 111/111, mutazioni 39/39); **PUBBLICATA** il 30/11 (`UI_EXIT_CODE=0`, verificata alle 08:30 UTC) |

## Fase 2. Collaudo operativo PAPER

1. **C0.** 24 ore in pausa dopo la procedura: nessun CRITICO, dead-man, backup, regressione con più RAM. **Avviato** il 29/11 alle 14:14 UTC; primi 35 minuti senza anomalie nuove.
2. **C1.** Telefono e app: riavvio, voce del menu, chiave di chiusura. **Fatto** il 30/11: connettore funzionante, procedura C eseguita, copia esterna verificata.
3. **C2.** PAPER con il motore intelligente. **Serve l'autorizzazione del budget AI.**
   - **01/12: collaudo avviato alle 00:00 UTC ma CIECO.** 0 mercati analizzati: la tabella contratti di 698 KB supera
     i 128 KiB del client. Correzione della pipeline **preparata** (commit `27b906ff`, stage `27c1c904…`; anche
     watchdog, budget di rete, 429 e sorveglianza dell'analisi). Comando unico `transizione.py pipeline`: il collaudo
     riparte con **48 ore effettive** dalla verifica, con lo stesso tetto di 3,00 USD. **Da autorizzare**
     ([diario](diario/2026-12-01_0654_pipeline-runner-collaudo-cieco.md)).
     **Verifiche finali (08:39): GO.** Rilascio `383ca942` / stage `2068568fe12c8b6c`, con controllo pre-avvio
     `prova-pipeline` (anche per Live Evolution) e scadenze giornaliere del budget. Spesa massima simulata 2,71 USD
     ([diario](diario/2026-12-01_0839_verifiche-finali-pipeline-go.md)).
   - **Audit finale del 30/11 alle 15:15 UTC: GO condizionato** alla verifica delle chiavi AI a costo zero, inclusa nel comando di avvio. P0 nessuno; 7 P2 da misurare nel collaudo, senza correggerli prima. Dettaglio nel [diario](diario/2026-11-30_1615_audit-finale-pre-collaudo-48h.md).
   - Dopo il collaudo, da valutare: guida degli stop contro filtro costi, anti-reingresso operativo, «timeout» nei documenti, Kronos-mini.
   - **Controllo finale del 30/11 alle 14:40 UTC: pronto.** Nessun impedimento tecnico. Tetto di 3 USD verificato sul codice installato e sui listini di oggi. Unico punto aperto: il proprietario conferma che le chiavi AI del Brain precedente sono attive e con credito ([diario](diario/2026-11-30_1545_procedura-c-copia-esterna-prontezza-collaudo-48h.md)).
   - **Preparato il 29/11** (`COLLAUDO-48H.md`): 48 ore = due giorni UTC esatti; DeepSeek 1,00 e Claude 0,50 USD al giorno; tetto totale 3,00 USD garantito dal Credit Guardian; chiavi API riprese dal Brain precedente se valide, altrimenti dal terminale; timer persistenti; fine senza chiusure forzate. Procedura B: **spesa AI non ancora autorizzata**.
   - Ipotesi del proprietario: 1 USD al giorno DeepSeek e 0,50 Claude per 48 ore. Bastano per la prova funzionale e per misurare il costo reale, non per il comportamento.
   - Poi il budget va scelto sul costo misurato.
4. **C3.** Valutazione fuori campione, con soglie del proprietario.

## Fase 3. Motore intelligente

**Priorità del proprietario (29/11):** il comportamento reale del motore, niente perfezionamenti marginali dell'interfaccia.

**Primo lavoro: Budget Pacing**, **installazione autorizzata** il 29/11 (procedura A): commit `5aba2ed6`, stage `19e4c4470e00b070`, ricostruiti sul codice reale. Test 106/106, mutazioni 64/64, test EVX 583/583. **INSTALLATO** il 30/11 alle 04:55 UTC: 10 campioni, backup verificato, EVX in pausa, budget AI zero.
- Il tetto di DeepSeek è distribuito su tutti i giri del giorno UTC.
- Le posizioni aperte hanno la precedenza; poi l'ordine del radar.
- Con 1 USD la copertura passa da 3,5 a 24 ore.

Il codice c'è tutto: si verifica e si collauda, **non** si ricostruisce.

| Componente | Oggi | Prossimo passo |
|---|---|---|
| DeepSeek trader principale | collegato, fermo (budget zero) | primo lavoro reale in C2; misura di costo per decisione |
| Claude consulente | collegato, fermo (budget zero) | misura del valore del veto e del consiglio in C2 |
| Signal Lab | attivo, 25/27 simboli | qualità del radar contro gli esiti reali |
| Fusion Intelligence | attiva, consultiva | effetto nel prompt, misurato in C2 |
| Market Event Memory | attiva, 135 eventi | maturazione con le decisioni reali |
| Ghost Trading | attivo, senza dati | contabilità separata dei NO_TRADE e dei rifiuti in C2 |
| Smart AI Router | Shadow | misura del risparmio contro gli esiti; modalità operativa solo con autorizzazione |
| Opportunity Discovery | Shadow | come sopra |
| Adaptive Selectivity | Shadow | come sopra |
| Risk Manager | collegato | limiti verificati sulle prime aperture |
| Profit Guardian | collegato, nessuno stato | prime chiusure in C2 |
| AI Credit Guardian | attivo, spesa 0 | ledger contro il tetto autorizzato |
| Live Evolution | versione base V2 | cambi di versione solo su decisione del proprietario; ogni versione candidata va provata prima con `transizione.py prova-pipeline --proposta ID` (pronto, 01/12) |

Il dettaglio è nel diario del 29/11/2026, alle 08:50.

## Fase 4. Predisposizione Bitget: Demo e poi LIVE (solo con autorizzazione esplicita)

Audit in sola lettura del 30/11/2026, alle 09:26 UTC: [diario](diario/2026-11-30_1026_audit-predisposizione-bitget-live.md). **Nessun passo è autorizzato.** Toro e Falco restano fermi.

| Area | Oggi | Prossimo passo |
|---|---|---|
| Connettore Bitget ed esecuzione separata | **L0 FATTO in laboratorio** (30/11): ramo `evx/l0-esecuzione-bitget-20261130` `20817dc`, solo file nuovi; connettore `a0fa0526` portato; idempotenza, riconciliazione, ripresa, SL/TP sull'exchange, parziali, fee/funding, emergenza a due funzioni; test 57/57, mutazioni 42/42 | L1: chiave Demo sul sub-account dedicato, collaudo Demo completo |
| Credenziali | EVX non ne ha (solo Telegram); vecchie chiavi Toro/Falco nei segreti GitHub per sub-account | nuova chiave dedicata, sub-account nuovo, senza prelievi, limitata all'IP; revoca delle vecchie su decisione del proprietario |
| Demo Trading | supportato da Bitget (chiave Demo + `paptrading: 1`); ccxt 4.2.95 da verificare | L1: collaudo completo in demo, run e journal propri |
| SL/TP sull'exchange, uscite reali, riconciliazione, ripresa | solo PAPER | L0/L1 |
| Separazione PAPER/DEMO/LIVE | **predisposta in L0**: portafogli `evx-demo`/`evx-live`, run, journal, credenziali, unità e utenti propri, verificati dal codice | installazione delle unità solo con L1 |
| App SuperBot | **predisposta** (ramo `claude/evx-modalita-esecuzione-20261130` `2ed51658`, non pubblicato): PAPER attiva, DEMO in preparazione, LIVE non attivabile; Jest 219/219, mobile 20/20 | pubblicazione insieme al prossimo rilascio dell'app |
| Limiti e arresto d'emergenza | **predisposti in L0**: limiti dedicati per modalità; blocco delle aperture con protezioni attive; liquidazione completa solo con codice monouso e frase esatta | valori dei limiti DEMO da decidere per L1; LIVE dal proprietario |
| LIVE minimo (L2) | non autorizzato | solo con autorizzazione scritta, dopo L1 e la valutazione fuori campione del PAPER |

## Fase 5. Evolvibilità dopo il collaudo (verifica del 30/11/2026; nulla da sviluppare prima delle 48 ore)

Obiettivo del proprietario: chiedere modifiche in linguaggio naturale. ChatGPT e Claude si occupano di preparazione, collaudo e pacchetto. Nessuna riprogettazione e nessun reset.

| Capacità | Oggi | Da fare (priorità) |
|---|---|---|
| Parametri strategici autorizzati, versioni, rollback, solo per le nuove aperture | **pronto nel motore** (Live Evolution, provato: 17/17 + test EVX con posizione aperta) | **E1 (prima):** comando operatore `superbot-evx-strategia` (proponi / approva / stato / rollback); oggi `strategia.py` è bloccato in EVX e `superbot-strategia` punta al vecchio Brain |
| Strumenti, rischio, leva, margini, budget massimo | solo con un rilascio: configurazione fissata con sha | **E2:** emendamento della configurazione EVX senza reset (marcatore con impronta, approvazione, journal e capitale conservati) |
| Interruttori dei componenti | budget, pausa, Router, forecast validati: sì, senza riavvio | **E3:** modo operativo autorizzabile per Opportunity Discovery e Adaptive Selectivity, dopo le misure in Shadow |
| Nuovi indicatori, modelli, moduli quantitativi | struttura modulare; rilascio con stage e rollback | **E4:** riavvio dei soli servizi toccati; eventuale rilascio differenziale |
| Richieste in linguaggio naturale | italiano deterministico per i parametri ammessi; il resto con ramo, test e pacchetto | **E5:** voce «richiedi modifica» nell'app (sola proposta, approvazione sempre del proprietario) |
| Dati del collaudo (P2 dell'audit) | — | **E6:** coerenza fra guida degli stop e filtro costi; anti-reingresso da osservazione a regola; «timeout» nei documenti; Kronos-mini |
| Aspetto grafico SuperBot EVX | app `7e886647` **pubblicata** (30/11 18:30 UTC); dashboard EVX `a292d79` (solo CSS) pronta | **E7:** installare la dashboard con il primo rilascio EVX dopo il collaudo |
| Avvisi Telegram dell'Observer | falsi allarmi «salute uscite non verificata» per gara di campionamento (diagnosi del 30/11, riprodotta in laboratorio) | **E8:** il blocco tenuto dalle uscite non conta come «writer occupato»; rilettura dopo qualche centinaio di ms prima del «non pronto»; regressione con l'esperimento A |
| Riduzioni parziali nelle uscite | il servizio delle uscite ammette la tabella contratti fino a 128 KiB. Falliscono (`partial_rules_unavailable`) la riduzione `PARTIAL_CLOSE` dell'AI **e la presa parziale strategica 35 % a 2 R**. Dopo 2 R le uscite sono degradate: aperture bloccate e avviso CRITICO falso fino alla chiusura. Stop, break-even, trailing, take profit e chiusure totali restano operativi (prova del 01/12 09:49) | **E9: corretto in laboratorio il 01/12** (autorizzato): lettore a 2 MiB nel canale delle uscite, ereditato dal runner; incluso nel pacchetto unico `c7d28192`. Installazione in attesa dell'autorizzazione |
| Signal Lab e limiti di Bitget | l'intel non ritenta i 429 e può perdere 1–2 mercati in uno slot (laboratorio del 01/12) | **E10:** un nuovo tentativo nel canale dell'intel, come nel runner |
