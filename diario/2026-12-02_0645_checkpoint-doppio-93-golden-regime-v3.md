# Checkpoint verificabile SuperBot-Trading — 02/12/2026 06:45 Europe/Rome

## Esito e perimetro

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, VPS, servizi, strategie, GitHub Actions, ordini o configurazioni; nessun merge o deploy. Trading esclusivamente PAPER; storici ed EventJournal da preservare.

Fonti consultate: ramo GitHub `diario` e `STATO.md`; commit e revisione V3 recenti; RC84 PR #80; ramo extbackup; Library `libfile_754adf32b63881919d64ef3bc26b222a` versione 180; conversazioni recenti effettivamente accessibili. Nessuna trascrizione persa è stata ricostruita e nessun controllo live VPS/exchange è stato eseguito.

## Novità verificata dopo il checkpoint delle 05:49

La frase «oltre 90 operazioni» è stata corretta: non indicava le 98 operazioni del Brain V3, ma **93 posizioni golden di Hawk #2 e Bull #1**, dal 12 al 16 ottobre. Fonte GitHub: CSV forense del 27/10 e script riproducibile `diario/2026-12-02_analisi-93-golden.py`; commit `bd3daf1e9e2fc3eb91d19607bf670057fdb59e45`.

- 93 posizioni in quattro giorni, circa 22/giorno; 91 SHORT.
- Netto +1.861 USDT, lordo +2.145, commissioni 283.
- Media **+0,59 R**, IC 95% [+0,31; +0,88], 62% vincenti; senza i cinque migliori trade resta +0,52 R.
- Setup prevalente: trend ribassista 4h/1h, rottura minimi e volume elevato; stop circa 1,2 ATR/1,2% del prezzo, target 1,8 R, leva circa 23, durata mediana circa quattro ore; costi circa 0,12 R.
- Dopo il 16/10, con lo stesso motore, 251 SHORT hanno prodotto −0,23 R medio; lo stesso setup rottura+volume −0,43 R su 61 operazioni. Il vantaggio era quindi **specifico del regime ribassista impulsivo e volatile**, non stabile.
- Indizi esplorativi, non regole approvate: evitare SHORT con RSI 1h <30; ATR 1h almeno 0,9%. Devono essere verificati fuori campione.

Correzione strategica: non è più corretto dire che nessun periodo storico mostrava un vantaggio; il periodo golden lo mostra. Resta corretto che **nessun motore ha dimostrato un vantaggio stabile attraverso i regimi**.

## Obiettivo e tre portafogli PAPER

Obiettivo: recuperare l'iniziativa e la visione trasversale dei classici senza recuperarne DCA, stop troppo stretti, sovraoperatività o incapacità di riconoscere il cambio di regime.

| Portafoglio | Mentalità desiderata | Evidenza disponibile | Stato |
|---|---|---|---|
| Falco/Hawk | Reattivo, confronto simultaneo dei mercati, setup intraday e accelerazione con posizioni aperte. | Campione complessivo non dimostra edge stabile; parte delle 93 golden proviene da Hawk #2. | Storici semanticamente non certificati; motore fermo; nessuna riattivazione approvata. |
| Toro/Bull | Più paziente e direzionale, ma non paralizzato. | Risultato complessivo debole/negativo; parte delle 93 golden proviene da Bull #1. | Storici semanticamente non certificati; motore fermo; nessuna riattivazione approvata. |
| Brain | AI trasversale che confronta tutti i mercati e gestisce attivamente. | Brain V3: 98 operazioni, lordo +658, commissioni 857, netto −199; Brain libero: 182 operazioni, netto −1.030. | Nessun edge stabile; costi e stop stretti hanno distrutto il lordo. Non recuperare DCA/stop sotto costo. |

Decisione utente accessibile: EVX appare troppo frenato rispetto a Falco/Toro/Brain. La risposta deve essere un migliore flusso delle opportunità e un interruttore di regime, non l'abbassamento indiscriminato delle soglie.

## Evolution X V2: desiderato e implementato

Configurazione documentata come installata: 2.000 USDT PAPER; 10 slot; 27 mercati; DeepSeek principale, Claude veto; rischio 4,3%/operazione, rischio aperto 12%, stesso lato 10%; leva 15–50x; margine 5–400 e massimo 55%; filtro costi con stop minimo effettivo circa 0,53%; parziale 35% a 2R, BE 2R, trailing da 2,5R/1R, TP 3,5R; LONG solo con trend 1h/4h; confidenza minima 0,56; costi ≤0,3R; seconda entrata al 65% solo con doppio accordo; Risk/Credit/Profit Guardian e uscite indipendenti.

- **Desiderato:** confronto dei 27 mercati, prompt operativo con stop minimo, frequenza guidata dai setup e selettività crescente con l'esposizione.
- **Implementato:** un mercato per chiamata, rotazione lenta, prompt neutro, stop minimo non comunicato, selettività legata al profitto, timeout DeepSeek fisso 30 s.
- **Da mantenere:** filtro costi, trend LONG, veto Claude, Risk/Credit/Profit Guardian, uscite indipendenti.
- **Audit corretto delle prime decisioni:** 67 decisioni = 57 astensioni native, 5 proposte OPEN poi rifiutate e 5 `ai_unavailable`; le 5 proposte non vanno contate anche come astensioni. Dato emerso nella conversazione accessibile e nella correzione dello script; raw journal non riletto in questa esecuzione.

## Collaudo e prima operazione

- Decisione registrata: collaudo PAPER fino al 03/12/2026 15:19:20 UTC senza modifiche operative.
- Il proprietario riferisce una prima posizione chiusa in perdita. Simbolo, lato, PnL, causa e stato residuo non sono certificati in questo checkpoint.
- `ricostruisci_operazioni.py` e `COMANDO-RICOSTRUZIONE.txt` restano pronti in sola lettura, ma non provati eseguiti. Devono correlare decisione, Fusion, filtri, Claude, apertura, leva/margine/stop, gestione, chiusura, Ghost e statistiche.
- Un singolo stop pieno nel profilo B può valere circa −4,3%; prima di cambiare regole occorre distinguere normale perdita, errore di segnale, filtro, costi o problema tecnico.

## Proposta V3 aggiornata — preparata, non attiva

Restano proposti: scanner deterministico sui 27 mercati ogni 15 minuti; una chiamata DeepSeek sui migliori candidati; prompt operativo con stop minimo; selettività crescente con l'esposizione; protezioni V2 invariate.

Nuova aggiunta solo analitica:

- interruttore attivo/in attesa per ciascun setup, calcolato solo su dati passati e sugli esiti Ghost recenti;
- setup sospeso quando l'R recente degrada sotto una soglia preregistrata, riattivato solo dopo recupero Ghost;
- ATR ≥0,9%, niente SHORT con RSI <30, stop 1–1,2 ATR e target 1,8–2 R esclusivamente come bracci da validare fuori campione;
- la frequenza segue il regime, non un obiettivo di numero di trade.

Prima replay deterministico 12–26/10, poi novembre fuori campione; eventuale Shadow richiede autorizzazione e budget separati. Nessuna promozione automatica.

## Servizi, sicurezza, backup e chiavi

- Ultima evidenza documentale: collaudo PAPER e protezioni dichiarati invariati. Nessun controllo live VPS in questa esecuzione.
- Pipeline E9/transizione già documentate come installate; fonti precedenti: giro integrato 813 s, 7 decisioni DeepSeek, 193/193 test, mutazioni 13/13, budget ≤3 USD in 13 scenari; suite E9 1.376 test; audit pre-collaudo 282/283 con test intermittente poi 5/5. Non rieseguiti ora.
- Copia cifrata age sul PC: output PowerShell esatto **`ESITO: VERIFICA OK`**, chiave pubblica derivata coincidente. Prova locale PC; **non certifica il backup sulla VPS né un'altra copia off-host**. Nessun segreto letto o pubblicato.
- `work/extbackup-bot-stopped-20261109` verificato a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`: preparato/provato offline, **non installato**.
- RC84 PR #80 invariata: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.

## GitHub e stato delle modifiche

- Head `diario` prima di questo checkpoint: `bd3daf1e9e2fc3eb91d19607bf670057fdb59e45`, tree `73632f07f0845b5a88060672ca0b35a259bf9e1b`.
- `STATO.md` blob: `8215d2b80f36e4afdb043d4e933bf74f8545ef15`.
- Revisione strategica aggiornata blob: `5e17e6c2a18a58569bbf9654ec68644835661f2c`.
- Library pre-checkpoint: versione 180, file `file_00000000afd881f59f9fc7e9003366d7`, intestazione 05:49.

**Eseguito/documentato:** analisi forense delle 93 golden e aggiornamento della proposta V3; nessuna modifica operativa.

**Preparato:** ricostruzione prima operazione; statistiche corrette; correzioni tecniche post-collaudo; scanner/replay/Shadow V3; pulizia residui a fine collaudo; extbackup.

**Non approvato/non eseguito:** attivare V3 o i filtri esplorativi; cambiare soglie/rischio/leva; nuova spesa AI; Shadow; riattivare classici; Demo/LIVE; DCA; merge RC84; installare extbackup; cancellare storici/EventJournal.

## Blocker, prossime attività e ripresa

1. Ricostruire in sola lettura la prima operazione; non assumere causa o PnL.
2. Non modificare il collaudo senza nuova decisione esplicita.
3. A fine finestra produrre statistiche corrette per giro/simbolo e confrontare V2, Ghost e costi.
4. Verificare fuori campione l'interruttore di regime e le condizioni golden prima di qualsiasi Shadow.
5. Richiedere approvazione separata per spesa, installazione, pulizia, merge, deploy o modifica operativa.

Per riprendere: rileggere `STATO.md`, questa voce e il file Library tramite ID stabile; verificare head, PR #80 ed extbackup; distinguere fatto, affermazione utente e proposta; non leggere segreti né affermare stato live senza prova; preservare PAPER, storici ed EventJournal.

---

