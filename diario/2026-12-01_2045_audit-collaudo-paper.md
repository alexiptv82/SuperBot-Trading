# 01/12/2026 — Audit operativo del collaudo PAPER (sola lettura), dati alle 19:41 UTC

Fonte: `audit_collaudo.py` e `COMANDO-AUDIT.txt`, eseguiti dal proprietario.
- SQLite in sola lettura come superbot-evx-brain, più i log di runner e observer e l'occupazione del disco.
- File creato con `mktemp`, 0600, di superbot-agent.
- Nessuna modifica, nessun riavvio, nessuna chiamata AI.

Il diario di ChatGPT (issue #1 del repository privato SuperBot-Evolution-X) **non è leggibile** da Claude: GitHub risponde
404 e la chiave SSH della VPS non è autorizzata.

## 1. Stato
- **Collaudo:** dal 01/12 15:19:20 UTC al 03/12 15:19:20 UTC. **10 giri** completati, verifica dal vivo superata alle
  15:54.
- **Capitale:** PAPER, equity 2.000 USDT, P&L 0, 0 posizioni aperte e 0 chiuse.
- **Servizi:** 8/8 attivi, nessun riavvio dopo la ripartenza.
- **Guardian:** NORMAL in 10 eventi su 10. Uscite sane; strategia V2 «base».
- **Decisioni dalle 15:19:** 67 in tutto.
  - 62 NO_TRADE di DeepSeek (`deepseek:analysis`) e 5 NO_TRADE `ai_unavailable`.
  - **1 consulenza Claude** (BCH, short contestato da Claude), costata 0,018556 USD.
- **Spesa, riconciliata:**
  - Credit Guardian dalle 15:19: DeepSeek 0,194004, Claude 0,018556 USD.
  - Più 0,027161 USD spesi alle 12:52–12:54: 0,221165 + 0,018556 = **0,239721 USD**, uguale al registro AI.
  - Voci del registro: 70 `usage`, 6 `estimate_failed_call`, 1 Claude.
  - 0 prenotazioni aperte, 0 bloccate.
  - **Residuo sul tetto di 3,00 USD: 2,760279 USD.** Oggi DeepSeek 0,221 su una quota di 0,3616.

## 2. Mancate aperture (cause accertate)
- DeepSeek ha proposto **5 aperture su 67 analisi**; il resto è NO_TRADE del modello.
- **Fermate dai filtri deterministici della V2 (4):**
  - ICP short e NEAR long: confidenza 0,55, sotto la soglia di 0,56;
  - AAVE long: contro il trend 1h/4h;
  - XAU short: costi superiori al 30 % di R (stop a 40 bp).
- **Contestata da Claude (1):** BCH short (confidenza 0,56, «incerto»).
- Nessun rifiuto di rischio, nessun dato mancante.
- La causa è la **selettività** di modello e filtri, non un errore.
- Ghost sulle proposte rifiutate: 3 concluse, 2 vincenti, in media 2,0 R e +84,5 bp netti. Con un campione di 3 non
  si può trarre nessuna conclusione.

## 3. Errori AI
- **Le 5 `ai_unavailable` hanno tutte la stessa causa:** chiamata DeepSeek partita e **interrotta a 30,2–30,3 s** (esito
  `estimate` nel Credit Guardian). Casi: BTC, XAU (2 volte), BCH, HBAR.
- **Origine:** il timeout HTTP di DeepSeek è fisso a 30 s (`backend/v3/transport.py`, `_TIMEOUT_SECONDS = 30`), mentre la
  configurazione usa ragionamento abilitato con sforzo «high». Le chiamate riuscite durano da 1,1 a 26,9 s. Claude ha
  90 s.
- **Non sono:** parsing, schema, dati mancanti o errori del fornitore.
- **Costo:** ogni chiamata scaduta è addebitata alla stima prudente del massimo e non produce un'analisi.

## 4. Observer (E8)
- In 4 ore il runner ha visto le uscite non sane in **un solo tick**, alle 16:57:17 UTC, fra due giri, rientrato dopo 5 s.
- All'episodio delle 18:22–18:23 italiane non corrisponde nessun tick fermato.
- **Nessuna apertura bloccata:** E8 produce notifiche, senza effetti operativi misurabili.

## 5. Componenti
- **In uso nella decisione PAPER:**
  - DeepSeek;
  - filtri V2;
  - Claude come consulente sulle aperture;
  - contesto Fusion nella richiesta (solo consultivo).
- **Solo ricerca o Shadow:**
  - previsioni: nessuna validata; Kronos con errore d'intervallo 2,99 volte il riferimento, Chronos 1,03–1,06,
    LightGBM 0,96; direzione indovinata al massimo il 49 % delle volte;
  - Router: `coverage_unavailable`, ripiega su tutti i 27 mercati;
  - Discovery: `radar_unavailable`;
  - Ghost.
- **Radar:** 26 mercati su 27. Basta un mercato mancante per invalidare il lotto di Router e Discovery.
- **Ghost, mancati a 30 minuti** (28 LONG, 20 SHORT, 4 astensioni corrette): l'etichetta indica solo un movimento oltre
  16 bp in 30 minuti, **non** un'operazione simulata con stop e target. Non sono opportunità profittevoli.

## 6. Budget Pacing
- Chiamate DeepSeek per giro: 2–11.
- L'ordine dei mercati ruota di **un solo mercato per giro** e i primi del radar vanno in testa: **5 mercati mai
  analizzati in 10 giri** (XRP, HYPE, LINK, PEPE, ETC).
- Non sono esclusi per sempre: la rotazione completa richiede 27 giri, cioè 13,5 ore. La copertura però è disomogenea.

## 7. Risorse
- **Disco:** 85 %, con 5,8 GB liberi; inode al 24 %. I dati di EVX occupano 64 MB, senza crescita anomala.
- **Voci principali:**
  - archivio storico in /root: 7,5 GB;
  - **/tmp: 6,1 GB**, quasi tutti residui dei test di superbot-agent: circa 90.000 cartelle `tmp*` (2,37 GB, 22–24/11),
    1,97 GB di file di lavoro di Claude, 388 MB di pytest;
  - containerd: 2,4 GB; home di superbot-agent: 2,3 GB; build dell'arena: 2,2 GB; journal: 1,5 GB.
- Nulla cancellato.

## Interventi consigliati (nessuno applicato; decide il proprietario)
1. **Timeout di DeepSeek:** usare il valore di configurazione (per esempio 90 s, come Claude). Media gravità: circa il
   7 % delle analisi perse. Richiede un rilascio e il riavvio del solo runner: meglio a fine collaudo, salvo diversa
   decisione.
2. **Rotazione del Pacing:** avanzare del numero di mercati analizzati, o garantire un tetto di tempo per ogni mercato.
   Dopo il collaudo.
3. **E8:** correggere la tolleranza dell'observer. Bassa gravità, solo notifiche. Dopo il collaudo.
4. **Radar:** un mercato non disponibile non dovrebbe invalidare il lotto di Router e Discovery. Bassa gravità, solo
   Shadow.
5. **Disco:** pulizia dei residui di test di superbot-agent (circa 4,7 GB), da autorizzare; valutare un limite al
   journal.
6. **Strategia V2:** nessuna modifica durante il collaudo. La selettività va valutata a fine collaudo, su più dati.
