# Checkpoint verificabile SuperBot-Trading — 30/11/2026 15:50 Europe/Rome

## Esito e perimetro
Rispetto al checkpoint delle 10:45, ci sono tre novità verificate:
- la procedura C è stata eseguita;
- la copia esterna cifrata dello storico è sul telefono, con impronta identica a quella della VPS;
- il controllo finale prima del collaudo PAPER di 48 ore ha esito **pronto**.

Questo checkpoint è solo documentale. Non autorizza la spesa AI né la procedura B, e non esegue merge, deploy, ordini o
chiamate a pagamento.

## Prove
| Fatto | Prova |
|---|---|
| Procedura C | `dashboard-close-key.sha256` = `aa9a0da9…` (30/11 10:39 UTC); dashboard web attiva dalle 10:39:21 |
| Copia esterna | `esportazione` nell'esito 11:13:42 UTC: 3.793.771.082 byte, sha256 `040b9ff2c0e7…61454ec`. Il proprietario riporta dal telefono gli stessi valori |
| EVX | `superbot-evx-ops stato` 14:32 UTC: stage `19e4c4470e00b070`, PAPER, pausa, mandato non approvato, budget AI False, spesa 0, 2.000 USDT, 0 posizioni, uscite sane, servizi 8/8 |
| Telegram | allarmi del 29/11 con esito `success`, cioè consegnati (il programma esce con 1 se l'invio fallisce) |
| Backup | backup EVX e backup esterno del 30/11: `success` |
| Tetto 3 USD | codice installato (`evx_spend.py`, `ai_credit_guard.py`, `metering.py`) più listini DeepSeek e Anthropic letti oggi: vedi la voce del diario delle 15:45 |

## Da verificare (proprietario)
Le chiavi DeepSeek e Anthropic che la procedura B riprende dal Brain precedente devono risultare attive e con credito
nelle console dei fornitori. Claude Code non legge i valori.

## Invariato
- RC84 #80 open/draft, non unita.
- L0 Bitget solo in laboratorio, ramo app delle modalità non pubblicato.
- Nessuna credenziale Bitget in EVX.
- Accesso SSH con password per gli utenti non root, impostato da cloud-init: segnalato, non toccato.
