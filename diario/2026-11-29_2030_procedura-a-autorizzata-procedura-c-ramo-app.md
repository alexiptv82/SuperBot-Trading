# 29/11/2026 20:30 Europe/Rome (19:30 UTC) — Procedura A autorizzata; procedura C; ramo dell'app pubblicato

Autore: Claude Code (responsabile sviluppo). Orari presi da `date -u` sulla VPS al momento della scrittura.

## Correzione dell'orario della voce precedente
La voce `2026-11-29_1930_completamento-bot-e-app-preparato.md` ha un'etichetta sbagliata: è stata scritta e
committata alle **17:07 UTC (18:07 Europe/Rome)**, non alle 19:30; la lettura dello stato dichiarata «18:30 UTC» è
avvenuta prima del commit, quindi entro le 17:07 UTC. L'anomalia segnalata nel checkpoint 18:47 è fondata ed è un
errore di chi scrive, non un'alterazione. Stato riletto dal vivo oggi alle 18:55 e alle 19:24 UTC: invariato.

## Stato verificato dal vivo (18:55 UTC, sola lettura)
- Ultimo comando root: `riprendi` delle 14:14 UTC, esito OK. Procedura A non ancora eseguita.
- EVX stage `a968`, servizi attivi (runner, uscite, ponte chiusure, dashboard, publisher, forecast, intel, observer),
  timer backup e dead-man attivi. Pausa, PAPER, 2.000 USDT, 0 posizioni, spesa AI 0. Vecchi motori fermi.

## Decisioni del proprietario
- **Autorizzata** la procedura A completa: Budget Pacing + pubblicazione della nuova interfaccia (Evolution X sezione
  principale; Falco, Toro e Brain precedente solo archivio storico).
- **Autorizzata** la pubblicazione del ramo dell'app su GitHub, senza merge.
- **Non autorizzata** la spesa AI: EVX resta in pausa, solo PAPER.

## Fatto
- **Ramo dell'app** `claude/evx-connettore-app-20261129`: remoto confrontato (9bccad68), locale 3 commit sopra in
  avanzamento lineare, diff senza segreti → push `9bccad68..b73bb1d8`. Nessun merge.
- **Connettore Android V2.1**: ZIP verificato file per file contro i sorgenti (sha256 `ef77c375…`), consegnato al
  proprietario. 27 test, 10 mutazioni.
- **Chiavi AI**: su Evolution X sono configurate solo le credenziali Telegram (nomi letti dalle unità systemd, nessun
  valore letto). DeepSeek e Claude mancano. La procedura B ora le **riprende dal file del Brain precedente**
  (`brain-ai.env`, solo root) e le cifra con systemd-creds senza mostrarle; le chiede solo se mancano o non sono valide.
  Prova reale dello script su un sistema finto: valore mai a video né nell'esito, chiavi già presenti non toccate.
- **Procedura C (nuova, nessuna spesa)**: dopo il telefono, un solo comando root che (1) installa la chiave di
  chiusura del connettore con prova dal vivo del rifiuto senza chiave e (2) abilita una chiave SSH di Termux limitata a
  `esporta-storico` (comando forzato, `restrict`, solo rete Tailscale, copia di `authorized_keys` prima). Il test ha
  trovato e fatto correggere un difetto reale: una chiave incollata su più righe superava la validazione.
- **Copia esterna**: il proprietario non ha un PC: lo scarico cifrato avviene da Termux sul telefono (~3,6 GB), con
  decifratura di prova durante il flusso sulla VPS. Nessuno spazio acquistato, GitHub non usato.
- **Repository privato SuperBot-Evolution-X**: creata sulla VPS una chiave di deploy dedicata (vale solo per quel
  repository, revocabile); pronto il bundle del codice installato `d1778c0..5aba2ed` (albero `1dd249c0`). Push su un
  ramo dedicato, senza merge e senza force, appena il proprietario aggiunge la chiave con permesso di scrittura.

## Prove
- `transizione.py` 5166cea3…: test 133/133 nel laboratorio limitato.
- Mutazioni sul file definitivo: campagna completa 90/90 (comprese le 10 della ripresa delle chiavi) e procedura C 13/13,
  tutte colte. Pacchetto: 25 impronte in `SHA256SUMS`, tutte corrispondenti.

## Prossimi passi
1. Proprietario: procedura A (root). Poi Claude Code verifica stage `19e4c447`/commit `5aba2ed6`, 10 campioni,
   uscite, protezioni, sito pubblicato.
2. Proprietario: telefono (una riga Termux, impostazioni batteria/Tailscale, riavvio) → manda impronta e chiave pubblica.
3. Procedura C (root) con i due valori; copia esterna da Termux; verifica dell'impronta del file cifrato.
4. Deploy key sul repository privato → allineamento.
5. Solo con autorizzazione finale della spesa AI: procedura B (collaudo 48 h, tetto 3,00 USD).
