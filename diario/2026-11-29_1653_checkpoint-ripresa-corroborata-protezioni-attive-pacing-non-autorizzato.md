# 29/11/2026 16:53 Europe/Rome — ripresa corroborata, protezioni attive, Budget Pacing non autorizzato

## Criterio e fonti
Checkpoint esclusivamente documentale e append-only. Fonte primaria: ramo `diario`, commit `0979be4473ec18eb667d6cf49ca49d343cf2d925` e checkpoint delle 16:00 `diario/2026-11-29_1600_correzioni-installate-protezioni-attive-pacing-pronto.md`. Sono stati confrontati `STATO.md`, PR #80, ramo del backup esterno, la copia persistente e il contesto recente accessibile. Nessuna verifica live autonoma della VPS è stata eseguita in questa sessione.

## Novità verificata: la ripresa è ora corroborata
Il checkpoint delle 16:00 chiude la cautela registrata alle 15:50: contiene prove dirette lette sulla VPS e documenta `esito.json` di `riprendi` con esito OK alle 14:14:14 UTC.

- Correzioni EVX installate: stage `a968`, commit riprodotto `d1778c0`.
- `protezioni` riuscito: guardia leggibile dall'utente di servizio, limiti verificati, prove OOM e arresto guardia superate.
- `riprendi` riuscito: backup storico riletto, dismissione integra, anteprime ferme, Toro storico preservato; stage errato precedente messo da parte e non cancellato; backup EVX verificato due volte.
- Chiusure manuali protette: prova dal vivo di rifiuto senza `close_key` superata; nessun segreto è riportato.
- Stabilità: 35 campioni in 35 minuti, 0 CRITICO, uscite sempre sane, 9/9 servizi, 0 riavvii, nessuna unità fallita, dead-man `success`, forecast aggiornato.
- Lo stato `ATTENZIONE` dipende solo dagli allarmi storici dell'incidente RAM ancora elencati da systemd, non da un guasto corrente.
- Dati PAPER: capitale 2.000, realizzato 0, 0 posizioni, contabilità `verified_internal_chain`, journal 1 evento; pausa attiva, budget AI non autorizzato, spesa 0.
- Vecchi motori: 21/21 fermi e bloccati; porte delle anteprime chiuse.

## Protezioni implementate
- Laboratorio: 1 GiB, soglia alta 896 MiB, swap 0, 1 CPU, 512 processi.
- `system.slice`: 256 MiB minimi e 1,5 GiB protetti.
- Uscite: 64 MiB minimi, 128 MiB protetti, peso 1000, priorità OOM −900.
- Runner, observer e close-bridge: priorità OOM −500; forecast −100.
- Guardia attiva con stato aggiornato ogni 2 secondi; nessun intervento nei campioni documentati.
- RAM disponibile minima nei campioni: 1.841 MiB.

## Obiettivo e portafogli: desiderato rispetto a implementato
- Decisione utente vigente: **Evolution X Fusion è l'unico motore operativo**, esclusivamente PAPER.
- Falco, Toro e Brain restano identità/strategie e portafogli storici da preservare integralmente insieme a memoria, database, log, contabilità ed `EventJournal`; non sono tre motori simultaneamente attivi.
- Falco: storico della strategia operativa; la funzione corrente è assorbita da EVX PAPER.
- Toro: run storico/archivio preservato (38 file), non posizione live.
- Brain: ricerca e decision support storico; AI e Budget Pacing restano spenti finché non autorizzati.
- Desiderato: apprendimento versionato senza reset, uscite protette, rischio limitato, capitale PAPER 2.000, pausa controllabile e budget AI distribuito solo dopo consenso.
- Implementato: EVX PAPER stabile sullo stage `a968`, pausa attiva, budget zero; storici preservati e servizi legacy bloccati. Nessun LIVE o ordine reale.

## Budget Pacing: preparato, non installato
- Codice ricostruito dallo stage installato: albero `45d662a3`, commit `d1778c0`.
- Patch pronta: commit `5aba2ed6`, stage `19e4c4470e00b070`.
- Procedura `pacing` collaudata con rollback ad `a968`; non modifica la chiave di chiusura.
- Prove: 106/106 test, 64/64 mutazioni e 583/583 test EVX sull'albero reale.
- Con budget zero non cambia nulla.
- Installazione e budget AI **non autorizzati**. Restano necessari due consensi separati prima del collaudo PAPER di 48 ore.

## Backup e chiavi, senza segreti
- Backup storico riletto: 31.840 voci, 0 errori; archivio `storico.tar.gz` documentato a 3.608 MiB e run Toro intatto.
- Backup EVX pre-correzione verificato.
- Copia cifrata locale della chiave age verificata sul PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica coincidente. Prova soltanto la copia locale: **non certifica** il backup sulla VPS né una copia off-host.
- Backup esterno: ramo `work/extbackup-bot-stopped-20261109`, SHA `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato ma non installato.
- La proposta di streaming cifrato verso un supporto del proprietario resta non eseguita.
- Nessuna chiave privata, passphrase, token o dettaglio di accesso è incluso.

## Branch, PR, test e stato delle modifiche
- `diario` verificato a `0979be4473ec18eb667d6cf49ca49d343cf2d925` prima di questo checkpoint.
- RC84 PR #80: aperta, draft, non fusa; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Eseguito e provato: correzioni EVX, protezioni, ripresa, 35 campioni, backup e stato PAPER sopra indicati.
- Preparato: Budget Pacing e backup esterno.
- Non approvato: installazione Pacing, budget AI C2, collaudo PAPER 48 ore, merge PR #80, installazione backup esterno, LIVE, ordini reali o API a pagamento.

## Blocker, prossime attività e istruzioni di ripresa
1. Non ripetere `protezioni`, `riprendi`, backup o dismissione: risultano completati e corroborati.
2. Conservare lo stage stabile `a968` finché il proprietario non autorizza separatamente Budget Pacing e budget AI.
3. Dopo entrambi i consensi, installare il Pacing con la procedura già collaudata e solo allora valutare il collaudo PAPER di 48 ore con controllo orario.
4. Non confondere gli allarmi storici dell'incidente RAM con un guasto attuale; verificare comunque la fonte prima di qualunque intervento.
5. Preservare storici, EventJournal e rollback; nessun merge, deploy aggiuntivo, LIVE, ordine o spesa senza nuova autorizzazione.
