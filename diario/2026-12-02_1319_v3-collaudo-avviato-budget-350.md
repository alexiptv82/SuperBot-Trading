# 02/12/2026 13:19 UTC — Collaudo PAPER V3 avviato; comando per il budget a 3,50 USD pronto (non eseguito)

## Collaudo V3 avviato
- Ripresa `passa-a-v3` OK alle 13:07:11 UTC, senza reinstallare, senza nuove richieste di strategia e senza riavviare
  le uscite.
- Sonda reale superata: 27/27 mercati, 2 schede (CONT_LONG, CONT_SHORT), 1 candidato analizzato.
- Collaudo dalle **13:04:52 UTC del 02/12** alle **13:04:52 UTC del 04/12**; runner `running`, uscite sane.
- Timer programmati: verifica dal vivo (13:39 UTC), quota a mezzanotte, fine.
- Spesa di oggi della V2 conservata nel conto (DeepSeek 0,498, Claude 0,064 USD). La quota proporzionale di DeepSeek
  per oggi (0,455) era gia' esaurita: fino a mezzanotte niente DeepSeek.

## Autorizzazione del proprietario (02/12): tetto 3,50 USD e residuo DeepSeek di oggi subito disponibile
- Comando `budget-v3-oggi` (`transizione.py` sha `a2e5bf80`, test 226/226):
  - DeepSeek di oggi al tetto giornaliero di 1,00 USD (residuo circa 0,50);
  - quote dei giorni successivi invariate;
  - per restare entro 3,50 USD si riduce solo Claude di oggi, da 0,227475 a 0,225360.
- Nessun riavvio: il runner rilegge l'autorizzazione a ogni chiamata (minimo fra file e tetti di avvio 1,00/0,50).
- Credit Guardian, contabilita', scadenza di mezzanotte, timer e durata invariati.
- Codice EVX invariato (stage `b94a01eb`). In attesa dell'esecuzione del proprietario.
