# Checkpoint verificabile SuperBot-Trading — 30/11/2026 16:20 Europe/Rome

## Esito
L'audit finale prima del collaudo PAPER di 48 ore dà **GO condizionato**: l'avvio procede solo se la verifica delle chiavi
AI a costo zero risulta OK.

Dettaglio: [audit 16:15](./2026-11-30_1615_audit-finale-pre-collaudo-48h.md).

Questo checkpoint è documentale. Non autorizza né esegue spesa AI, merge, deploy o LIVE.

## Prove principali
| Fatto | Prova | Tipo |
|---|---|---|
| Configurazione installata = V2 approvata | sha `91dadf12…` = `CONFIG_SHA` del codice; tabella A dell'audit | VIVO + codice |
| EVX a riposo | `superbot-evx-ops stato` 14:32 e 15:06 UTC: PAPER, pausa, budget False, spesa 0, 0 posizioni, 8/8 servizi, uscite sane | VIVO |
| Nessun ordine reale possibile | nessuna funzione d'ordine nel percorso EVX; feed Bitget solo GET pubblico; credenziali ammesse solo AI e Telegram | codice |
| Uscite indipendenti dalle AI | unità separata senza credenziali AI; test sul codice installato superati | VIVO + LAB |
| Tetto AI | registro con prenotazione del caso peggiore e scadenza esatta; prezzi ≥ listini di oggi; tre casi di possibile sforamento documentati | codice + listini |
| Test leggeri | 282/283; 1 test intermittente di concorrenza, 5/5 alla ripetizione | LAB (`superbot-lab`) |

## Da dimostrare nelle 48 ore
- Costo reale per analisi.
- Primo uso dei 5 componenti operativi mai provati su dati reali in EVX: trader, consulente, Risk Manager, Profit Guardian,
  Ghost.
- Chiusura manuale PAPER con la chiave.
- Assenza di timeout e di blocchi del Credit Guardian.

## Invariato
- RC84 #80 open/draft.
- L0 Bitget solo in laboratorio; app delle modalità non pubblicata.
- Accesso SSH con password per gli utenti non root, segnalato.
