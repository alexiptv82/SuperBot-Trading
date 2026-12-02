# 02/12/2026 12:07 UTC — passa-a-v3: V2 chiusa, V3 installata e attiva; fermo del solo controllo finale; rapporto V2

**Autorizzazione del proprietario (02/12):** chiusura anticipata della V2, installazione V3 e collaudo PAPER di 48 ore,
spesa AI fino a 3 USD. Il proprietario ha lanciato `passa-a-v3` alle 11:56:55 UTC.

## Cosa e' successo (esito pubblico e registro della procedura)
- 11:56:56 rapporto finale V2 scritto (`/var/lib/superbot-transizione-esito/rapporto-v2-20261202T115656Z.json`).
- 11:57:15 collaudo V2 terminato: spesa AI 0,94602 USD, equity 1.913,94 USDT, 0 posizioni, uscite sane.
- 11:57–11:58 backup verificato due volte (751 eventi); stage `b94a01eb9ee2e8c8` installato e collaudato (10 campioni).
- 12:02:48 sonda senza spesa su dati reali **superata**: 27 mercati scansionati, 26 senza setup, 1 candidato analizzato,
  Fusion con 5 modelli di previsione, watchdog massimo 1,4 s, uscite (contratti, presa parziale) ok.
- 12:02:51 **strategia V3 attiva nel journal** (V2 → V3).
- 12:04:51 **FERMATO** dal controllo finale: il runner in pausa SENZA budget dichiara `halted: evx_budget_locked`
  (stato normale e sicuro), il controllo accettava solo `paused`/`running`. Mio errore: nel laboratorio quello stato
  era simulato come `paused`. Nessun collaudo V3 avviato, nessuna spesa.

## Correzione
- `transizione.py` (sha `4a46c01c`): `halted: evx_budget_locked` accettato; ogni altro `halted` resta un rifiuto.
- Codice EVX invariato.
- Test 225/225, compresa la riproduzione del fermo e la ripresa. Ramo @ `f6007699`.
- Ripresa con lo stesso comando, con la nuova impronta di `transizione.py`: salta rapporto, chiusura della V2 e
  installazione; rifa' la sonda; trova la V3 gia' attiva (nessuna nuova richiesta); avvia il collaudo di 48 ore.

## Rapporto finale V2 (01/12 15:19 → 02/12 11:56 UTC)
- **Decisioni e proposte:**
  - 320 decisioni: 306 analisi, 14 non completate per il timeout di 30 s (4,4 %);
  - 286 astensioni native; 20 proposte di apertura (6,5 % delle analisi).
- **Proposte fermate:**
  - 14 dalla soglia di confidenza 0,56, quasi tutte a 0,55;
  - 2 dal filtro dei costi; 1 dal filtro di trend sui LONG; 2 dalle contestazioni di Claude;
  - **1 aperta**.
- **Ghost sulle proposte rifiutate:** 18 concluse, media +0,5 R, mediana −1 R, 6 vincenti e 12 perdenti (indicativo).
- **Prima e unica operazione — APTUSDT SHORT:**
  - aperta alle 02:01 a 0,378424, stop 0,3819 (circa 92 bp), leva 21x, nozionale circa 8.125 USDT;
  - DeepSeek con confidenza 0,58, `uncertain`, motivi `near_support` e `conflicting_signals`;
  - Claude CONFIRM con confidenza 0,55, segnalando `overextended`;
  - stop alle 02:46; netto circa **−86 USDT (−1 R)**.
- **Esecuzione corretta:** slittamento di 2 bp, commissioni 12 bp, rischio pari al massimo autorizzato.
- **Errore strategico: setup debole.** SHORT su un ribasso esteso, vicino a un supporto, con due AI incerte: e' la
  lezione delle 93 golden.
