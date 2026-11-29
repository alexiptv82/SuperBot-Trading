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
| Correzioni EVX: falso CRITICO delle uscite, chiave di chiusura della dashboard | **annullate dal rollback** (29/11 11:01): stage nato 0700, uscite fallite con 200/CHDIR. Causa e correzione in `GUASTO-20261129-1101.md`; ripresa con `riprendi`, in attesa dell'esecuzione |
| Copia esterna cifrata del backup storico | **non eseguita**; proposta: streaming cifrato `age` verso un supporto del proprietario via SSH, senza seconda copia sulla VPS e senza GitHub. Serve la scelta del supporto |
| Conteggio dei test e 23 fallimenti ambientali | **chiarito** |
| Protezione dei servizi dai test di laboratorio (dopo l'incidente RAM del 29/11) | **in parte attiva** (29/11 13:47): tetto del laboratorio e priorità EVX applicati dal kernel. Guardia non avviata: cartella dello script 0700. Corretta, con lettura come `superbot-agent` prima dell'avvio; si completa con lo stesso comando (nuova impronta di `transizione.py`) |
| Installer EVX: permessi dello stage espliciti, senza dipendere dall'umask del chiamante | da includere nel prossimo rilascio EVX (Budget Pacing) |
| Connettore Android V2.1 e avvio automatico | in collaudo dal proprietario |
| Voce Evolution X nell'app | ramo `claude/evx-connettore-app-20261129` pubblicato; interfaccia da pubblicare previa autorizzazione |

## Fase 2. Collaudo operativo PAPER

1. **C0.** 24 ore in pausa dopo la procedura: nessun CRITICO, dead-man, backup, regressione con più RAM.
2. **C1.** Telefono e app: riavvio, voce del menu, eventuale chiave di chiusura.
3. **C2.** PAPER con il motore intelligente. **Serve l'autorizzazione del budget AI.**
   - Ipotesi del proprietario: 1 USD al giorno DeepSeek e 0,50 Claude per 48 ore. Bastano per la prova funzionale e per misurare il costo reale, non per il comportamento.
   - Poi il budget va scelto sul costo misurato.
4. **C3.** Valutazione fuori campione, con soglie del proprietario.

## Fase 3. Motore intelligente

**Priorità del proprietario (29/11):** il comportamento reale del motore, niente perfezionamenti marginali dell'interfaccia.

**Primo lavoro: Budget Pacing**, **sviluppato e collaudato** il 29/11 (patch `budget-pacing-20261129`, da installare previa autorizzazione).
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
| Live Evolution | versione base V2 | cambi di versione solo su decisione del proprietario |

Il dettaglio è nel diario del 29/11/2026, alle 08:50.
