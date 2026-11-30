# 30/11/2026 15:45 Europe/Rome (14:45 UTC) — Procedura C e copia esterna completate; controllo finale prima del collaudo PAPER di 48 ore

Autore: Claude Code. Solo letture sulla VPS (stato EVX, unità systemd, codice installato, registro della transizione).
Nessuna modifica, nessuna spesa AI. EVX resta in pausa, PAPER, budget AI zero, in attesa dell'autorizzazione finale.

## Eseguito dal proprietario e verificato
- **Procedura C**, eseguita alle 10:39 UTC.
  - `/etc/superbot-evolution-x/dashboard-close-key.sha256` contiene ora l'impronta del connettore V2.1 (`aa9a0da9…`), al
    posto del segnaposto di blocco.
  - La dashboard web è stata riavviata (attiva dalle 10:39:21 UTC); le chiusure manuali PAPER sono accettate solo con
    quella chiave.
  - La chiave del telefono è abilitata con `restrict`, `from=` sulla sola rete Tailscale e `command=` forzato
    all'esportazione.
  - Il primo tentativo di copia esterna aveva chiesto la password perché la procedura C non era ancora stata eseguita;
    la password non è stata inserita. Comando di trasferimento rifatto con `BatchMode=yes` e `IdentitiesOnly=yes`.
- **Copia esterna cifrata** (`esporta-storico`), terminata alle 11:13 UTC, esito OK.
  - Sul telefono: 3.793.771.082 byte, sha256 `040b9ff2c0e7252aa254a9a36900a26918adb4ebdff6718c5119efffa61454ec`.
  - Sulla VPS (`esportazione` nell'esito): stessi byte e stessa impronta. Archivio decifrato di prova durante il flusso,
    5 file verificati.
- Ancora da sistemare, preesistente e non toccato: `50-cloud-init.conf` lascia attivo l'accesso con password per gli
  utenti diversi da root (root resta `prohibit-password`). Si corregge più avanti, con il consenso del proprietario.

## Controllo finale prima del collaudo di 48 ore (14:32–14:40 UTC)

| Area | Esito |
|---|---|
| Versione | stage `19e4c4470e00b070`, commit `5aba2ed6`, modelli 16/16, venv forecast fissato |
| Stato | PAPER, pausa, mandato non approvato, budget AI False, spesa 0, nessuna autorizzazione di spesa presente |
| Portafoglio | 2.000 USDT, 0 posizioni, 0 chiuse, journal `verified_internal_chain` |
| Servizi | 8/8 attivi, 0 riavvii; `superbot-evx.target` abilitato all'avvio (le unità partono con il target) |
| Uscite | servizio delle uscite sano, heartbeat 3 s, watchdog 1 min; nessuna credenziale AI; indipendente dal runner |
| Dead-man, backup | dead-man `success` ogni 2 min; backup EVX (02:42) e backup esterno (03:27) `success` |
| Telegram | credenziali presenti; gli allarmi del 29/11 risultano `success`, che significa consegnati (il programma esce con 1 se l'invio fallisce) |
| Dashboard | web e publisher attivi; chiave del connettore installata |
| Protezioni | guardia del laboratorio attiva; Signal Lab 27/27, Fusion integra |
| Vecchi motori | nessun runner caricato; restano 3 unità d'uscita vecchie in stato `failed`, disabilitate (solo cosmetico) |
| Risorse | RAM disponibile 1.923 MiB; disco libero 6,7 GB |
| Chiavi AI | non ancora su EVX, ed è previsto: le aggiunge la procedura B |

**Allarmi nell'«ATTENZIONE» dello stato.** Sono le quattro esecuzioni del 29/11 alle 11:21–11:24 UTC, durante il guasto
già documentato. Nessuna è nuova.

## Tetto di 3 USD: verifica sul codice installato
- **Scadenza esatta.** L'autorizzazione viene riletta prima di ogni chiamata (`EvxSpend.allowed_cap`) e scade
  esattamente a `D+2 00:00 UTC`. Dopo, o senza file, nessuna chiamata.
- **Tetto giornaliero.** Prima di ogni chiamata il Credit Guardian prenota il caso peggiore: ingresso stimato a
  caratteri/2 token, uscita a `max_tokens` (6.000 DeepSeek, 8.000 Claude). Rifiuta se il totale del giorno UTC più la
  prenotazione supera il tetto autorizzato (1,00 e 0,50).
  - Il registro è persistente.
  - Una chiamata a cavallo della mezzanotte conta su entrambi i giorni.
  - Un esito ignoto conta per intero.
- **Prezzi.** Quelli della configurazione sono ≥ ai listini ufficiali verificati oggi:
  - DeepSeek `deepseek-flash`: configurati 0,30 / 1,20 USD per milione, cioè la tariffa di picco; fuori picco costa la
    metà.
  - Claude Opus 5.5: 4 / 20, uguale al listino. La cache si conta a prezzo pieno; il consulente non usa la cache.
- **Superamento possibile.** Solo se un fornitore fatturasse più token di uscita di `max_tokens`. In quel caso il Guardian
  registra la chiamata intera e blocca il fornitore fino alla fine (nessuno sblocco automatico): al massimo una chiamata
  oltre il tetto.
  - Per DeepSeek la documentazione non dice esplicitamente se il ragionamento rientra in `max_tokens`. La spesa effettiva
    misurata a ottobre era di circa 0,002 USD per chiamata.
- **Conclusione:** spesa massima = 2 × (1,00 + 0,50) = 3,00 USD, misurata a prezzi pari o superiori ai listini.
- **Fuori dal controllo di EVX:** altri usi delle stesse chiavi fuori dalla VPS. Sulla VPS nessun altro motore è attivo.

## Impedimenti residui
Nessun impedimento tecnico sulla VPS. Resta solo una verifica del proprietario prima della procedura B:
- La procedura B riprende le chiavi DeepSeek e Anthropic del Brain precedente da `/etc/superbot-v3-paper/brain-ai.env`.
  Claude Code non può leggere quel file, né deve.
- Lo script ne controlla solo il formato, non la validità né il credito. Il proprietario deve verificare dalle console
  dei fornitori che le due chiavi siano attive e con credito (almeno 2 USD DeepSeek e 1 USD Anthropic).
- Con una chiave revocata le chiamate fallirebbero e consumerebbero il budget giornaliero come stima, senza decisioni.

## Procedura di avvio
Vedi la risposta di oggi e `PROCEDURE-FINALI-20261129.md` (B):
1. Il proprietario lancia `transizione.py collaudo`, che programma il collaudo.
2. Alla mezzanotte UTC successiva parte `collaudo-avvia`.
3. 48 ore dopo, `collaudo-termina`.
4. Arresto d'emergenza in qualunque momento: `collaudo-ferma`.
