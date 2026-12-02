# 02/12/2026 10:59 UTC — Evolution X V3: passaggio anticipato pronto (un comando, in attesa dell'autorizzazione)

**Richiesta del proprietario:** avviare oggi il collaudo PAPER V3 senza attendere la scadenza della V2. Il proprietario
riferisce che non ci sono posizioni aperte. Prima dell'installazione: le correzioni operative indicate dalla revisione
di ChatGPT, senza nuove restrizioni strategiche. Strategia V3 invariata.

## Correzioni fatte (solo tecniche)
1. **Verifica dal vivo V3.** Si giudica lo scanner: ultima scansione successiva all'avvio, non piu' vecchia di 35
   minuti, almeno 25 mercati su 27. `scanner_no_setup` e' valido; le chiamate AI sono verificate a parte e non
   fermano mai una V3 funzionante. La salute dello scanner viene registrata dal runner in `analysis_health.json`
   (`last_scan`, `last_ai_ms`). La verifica della V2 resta invariata.
2. **Ripresa sicura.** Con il codice V3 installato e la sonda o l'attivazione fallite, EVX resta in pausa, con budget
   zero e strategia V2. Lo stesso comando riprende senza reinstallare e legge la versione attiva dal journal; una
   richiesta scaduta viene ritirata. Nessun reset.
3. **Tempi verificati, nessuna modifica.**
   - Watchdog del runner a 300 s, con un segnale dopo ogni chiamata (il passo piu' lungo dura 90 s).
   - Decisione valida 300 s, contro i 180 s di DeepSeek piu' Claude.
   - Nel caso peggiore teorico il giro da 15 minuti si satura (circa 900 s): i mercati in eccesso si saltano senza
     spesa. Caso tipico: 6 candidati in circa 2-4 minuti.
4. **Comando unico `passa-a-v3`:**
   - rapporto finale V2 in sola lettura;
   - fine anticipata della V2;
   - attesa della chiusura NATURALE di eventuali posizioni, verificata come root (al massimo 12 ore, mai chiusure
     forzate);
   - backup verificato, installazione V3 (uscite per prime), sonda senza spesa, attivazione;
   - collaudo PAPER V3 di 48 ore: 3,00 USD massimi, 1,00 + 0,50 USD al giorno.

## Pacchetto definitivo
- Commit `a136309796b47a86241a2bb71ca46dfccd9f03b9`, stage `superbot-evx-stage-b94a01eb9ee2e8c8`, `transizione.py`
  `f76f37e3167baea1d11fd1ec37fb23219f00eeb5b6d5e86775a8fe0eace30e08`.
- `COMANDO-V3.txt` ha le impronte di 8 file, verificate; `SHA256SUMS` del pacchetto 55/55.
- Ramo `claude/evx-collaudo-riparti-20261201` @ `4277d70a`.
- Prove mirate: `transizione.py` 222/222 (17 nuovi), sorveglianza e V3 37/37, integrazione V3 sul runner vero 2/2.

## Posizioni
- Da questa sessione non posso leggere il journal: e' accessibile solo all'utente del servizio.
- Il comando verifica le posizioni come root prima di installare e attende se ce ne sono.
- Ultimo esito pubblico: `collaudo-quota` OK alle 00:00:05 UTC; stage della pipeline in uso; collaudo V2 verificato
  dal vivo alle 15:54 UTC del 01/12.

**Nulla eseguito sulla VPS. Nessuna spesa nuova.** Serve l'unica autorizzazione operativa finale del proprietario.
