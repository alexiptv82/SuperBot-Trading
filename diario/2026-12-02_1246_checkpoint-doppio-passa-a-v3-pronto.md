# Checkpoint verificabile SuperBot-Trading — 02/12/2026 12:46 Europe/Rome

> Novità consolidata: il passaggio anticipato PAPER V2→V3 è ora preparato in un comando unico riprendibile, `transizione.py passa-a-v3`, con test e identificativi aggiornati. Non è stato eseguito: V3 non è attestata come installata o avviata sulla VPS, non risultano nuove spese e le posizioni non sono state verificate live da questa esecuzione.

## Esito e perimetro

Checkpoint di sola documentazione. Nessuna modifica a codice operativo, VPS, servizi, strategie installate, GitHub Actions, ordini o configurazioni; nessun merge/deploy. Trading esclusivamente PAPER, storici ed EventJournal preservati. Consultati GitHub `diario`, `STATO.md`, il checkpoint sorgente delle 10:59 UTC, il ramo V3, RC84 PR #80, extbackup, Library v184 e conversazioni recenti effettivamente accessibili. Nessun segreto letto o pubblicato; nessun controllo live VPS/exchange.

## Stato consolidato per la ripresa

- **Obiettivo:** laboratorio PAPER completo e intraprendente che unisce Falco/Toro/Brain con Evolution X, preservando limiti, storico, rollback, EventJournal e separazione assoluta dal LIVE.
- **Falco/Hawk e Toro/Bull:** le 93 “golden” sono 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31; +0,88]. Dopo il 16/10 lo stesso motore ha prodotto 251 SHORT a −0,23 R; rottura+volume −0,43 R. È un vantaggio legato al regime, non stabile.
- **Brain:** V3 storico: 98 operazioni, lordo +658, commissioni 857, netto −199. Audit V2 corretto: 67 decisioni = 57 astensioni native, 5 OPEN rifiutate e 5 `ai_unavailable`. La prima perdita resta da ricostruire dall’EventJournal.
- **Desiderato/deciso dall’utente:** PAPER completo, meno frenato e capace di apprendere; perdite virtuali e costi AI ragionevoli/giustificati sono accettabili. Richiesto di valutare l’avvio V3 in giornata; lo “zero posizioni” resta un’affermazione utente, non prova live. Non è un’autorizzazione operativa finale.
- **V3 implementata nel rilascio, non installata:** scanner 27 mercati/15 min; max 6 candidati DeepSeek/giro; timeout 90 s; setup continuation/breakout/laterale/contrarian; stop 1,2×ATR oltre struttura e non sotto i costi; target 1,8–2 R; parziale 35% a 1 R, BE e trailing da 1,5 R; selettività/rischio per esposizione; Ghost per setup; Forecast consultivi; radar parziale. Rischio, leva, margini, capitale, Risk Manager, Profit/Credit Guardian, budget, mercati e uscite indipendenti dichiarati invariati; rollback a V2 senza reset.
- **Procedura preparata `passa-a-v3`:** rapporto V2 in sola lettura; fine anticipata V2/stop nuove aperture; verifica come root e attesa fino a 12 ore della chiusura naturale di eventuali posizioni, senza chiusure forzate; backup verificato; installazione V3 con uscite per prime; sonda senza spesa; attivazione; collaudo PAPER 48 ore con tetto 3,00 USD (1,00 DeepSeek + 0,50 Claude al giorno UTC). Se sonda/attivazione falliscono, EVX resta in pausa, budget zero e strategia V2; lo stesso comando riprende senza reinstallare e senza reset.
- **Verifica V3 preparata:** scanner valido se scansione successiva all’avvio, fresca ≤35 minuti e copertura ≥25/27; `scanner_no_setup` è esito valido; verifiche AI separate e non fermano uno scanner sano. Tempi dichiarati compatibili: watchdog 300 s, decisione 300 s; caso tipico 6 candidati in circa 2–4 minuti.
- **Identificativi verificati:** ramo `claude/evx-collaudo-riparti-20261201` @ `4277d70a9af8ed7de4cb72348bbc289e08aecd6c`; release logica `a136309796b47a86241a2bb71ca46dfccd9f03b9`; stage `superbot-evx-stage-b94a01eb9ee2e8c8`; `transizione.py` sha256 `f76f37e3167baea1d11fd1ec37fb23219f00eeb5b6d5e86775a8fe0eace30e08` (sostituisce l’identificativo precedente `8bcd2ea2...`). Checkpoint sorgente `diario` commit `e81c00f505260626d9df977eead34de116d816ef`.
- **Test con fonte:** il checkpoint GitHub delle 10:59 UTC dichiara `transizione.py` 222/222 (17 nuovi), sorveglianza/V3 37/37, integrazione sul runner reale 2/2, impronte `COMANDO-V3.txt` 8/8 e pacchetto `SHA256SUMS` 55/55. Le conversazioni accessibili sintetizzano 46 test mirati includendo verifica V3 e ripresa senza reinstallazione; questo checkpoint non li ha rieseguiti. Restano anche i risultati precedenti: EVX 1.392 passati con 6 fallimenti ambientali preesistenti e backend 1.508/1.508.
- **E8/Telegram:** correzioni incluse nel pacchetto V3 e testate, ma non installate; non dichiarare risolti gli avvisi live. Nessun nuovo controllo live di Observer/uscite/runner/EventJournal.
- **Posizioni e servizi:** il journal non era leggibile dalla sessione sorgente perché riservato all’utente di servizio; la procedura farà il controllo come root prima dell’installazione. Stato VPS, servizi, capitale, spesa e posizioni correnti non verificati qui.
- **RC84 PR #80:** invariata open/draft/non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- **Backup esterno:** `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline, non installato.
- **Chiave age:** sul PC l’output PowerShell è `ESITO: VERIFICA OK` e la chiave pubblica derivata coincide. Prova la copia cifrata locale sul PC; non certifica il backup sulla VPS né un backup off-host.

## Eseguito, preparato, non verificato e non approvato

- **Eseguito/documentato:** codice/release V3 nel ramo GitHub, procedura unica, test dichiarati, identificativi aggiornati e checkpoint sorgente.
- **Preparato ma non eseguito:** stop anticipato V2, controllo root delle posizioni, backup/installazione/sonda/attivazione V3, collaudo 48 h, correzioni E8, extbackup.
- **Non verificato live:** zero posizioni, stato VPS/servizi, installazione/avvio/spesa V3, risoluzione Telegram, backup VPS/off-host.
- **Non approvato/eseguito:** LIVE, merge RC84, GitHub Actions, deploy, reboot/reset, ordini reali, chiusure forzate, installazione extbackup, cancellazioni o spese oltre l’autorizzazione specifica.

## Blocker, prossime attività e istruzioni di ripresa

1. Ottenere l’autorizzazione operativa finale separata prima di qualsiasi intervento.
2. Eseguire i gate read-only/root: posizioni, uscite/runner/observer, V2, budget, journal, backup e spazio; se ci sono posizioni attendere la chiusura naturale, mai forzarla.
3. Solo con gate verdi e autorizzazione: usare la procedura documentata; verificare sonda e stato in pausa prima del collaudo PAPER; confermare il tetto 3,00 USD/48 h.
4. Dopo l’eventuale avvio: verificare E8/Telegram, ricostruire la prima operazione e produrre riscontro con EventJournal preservato.

Per riprendere: leggere `STATO.md`, `diario/2026-12-02_1059_v3-passaggio-anticipato-pronto.md`, questo checkpoint e la sezione più recente di `ULTIMO-STATO-SUPERBOT.md`. Usare gli SHA completi sopra; distinguere sempre `implementato nel rilascio`, `preparato`, `installato/attivo` e `verificato live`. Non inferire lo stato VPS e non esporre segreti.
