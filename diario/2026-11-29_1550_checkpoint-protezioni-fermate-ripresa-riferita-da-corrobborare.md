# 29/11/2026 15:50 Europe/Rome — protezioni fermate; ripresa riferita in chat, da corroborare

## Scopo e criterio di verità
Checkpoint solo documentale, append-only, per riprendere il progetto senza dipendere dalla chat. La fonte primaria verificata resta GitHub; una successiva affermazione emersa da una conversazione accessibile è separata perché manca ancora un output diretto o un checkpoint GitHub che la corrobori. Nessun controllo live VPS è stato eseguito in questa sessione.

## Stato verificato su GitHub
Fonte: ramo `diario`, commit `e598a0b727a5285ae995beaa826adc1317c18ef1`, checkpoint `diario/2026-11-29_1500_protezioni-fermate-guardia-0700-causa-e-ripresa.md`.

- Alle 14:47 Europe/Rome il proprietario ha eseguito il comando definitivo; i 7 fingerprint iniziali risultavano conformi.
- `protezioni` si è fermato perché la guardia del laboratorio non era attiva; `riprendi` **non è partito**.
- Erano però già applicate e verificate nel kernel le protezioni di risorse: laboratorio limitato a 1 GiB RAM, niente swap, 1 CPU, peso 10 e 512 processi; riserve/protezioni per `system.slice`, uscite EVX e servizi operativi. Le impostazioni OOM dei processi avrebbero effetto solo al successivo riavvio tramite `riprendi`.
- Causa esatta documentata: cartella della guardia creata con permessi solo-root a causa di umask restrittivo; l'utente non privilegiato non poteva leggere lo script. Correzione preparata in `transizione.py`: permessi leggibili sulla sola cartella applicativa, controllo reale come utente non privilegiato e diagnosi systemd su errore; cartelle sensibili invariate.
- EVX risultava intatto sul vecchio stadio `f3277`: 9/9 servizi, uscite sane, pausa attiva, solo PAPER, budget AI zero, 0 posizioni, capitale PAPER 2.000, contabilità `verified_internal_chain`.
- I 21 motori storici risultavano fermati e bloccati.
- Verifiche della correzione: 98/98 test e 53/53 mutazioni, eseguite nel laboratorio già limitato; prove reali non-root su limite memoria, terminazione processo, pressione/stato e lettura del file installato.
- Ripresa preparata: stesso comando, nuova impronta di `transizione.py` `c5653fbb…`; `protezioni` idempotente e poi `riprendi`. Backup e dismiss non devono essere ripetuti. Budget Pacing resta non autorizzato e budget AI zero.

## Novità da conversazione accessibile, non ancora corroborata
Una sintesi successiva della conversazione ha riferito “RIPRESA COMPLETATA”, nuovo stadio `a968ff4d4d4bafaf`, 1.253 file accessibili, protezione chiusure attiva, 10/10 campioni, PAPER con capitale 2.000, budget AI zero, pausa attiva e copia esterna ancora pendente.

Questa affermazione **non è elevata a stato verificato**: nel contesto accessibile non sono presenti l'output diretto completo, lo SHA completo né un nuovo checkpoint/commit GitHub. Fino a corroborazione, un'altra AI deve considerare autorevole lo stato GitHub precedente: protezioni solo parzialmente applicate, guardia fallita e `riprendi` non avviato.

## Obiettivi, portafogli e decisioni persistenti
- Obiettivo: sistema di trading osservabile, reversibile e sicuro, esclusivamente PAPER; preservare storici ed EventJournal.
- Falco: portafoglio PAPER operativo EVX.
- Toro: storico/archivio, non un secondo motore live.
- Brain: ricerca/decision support separato; nessun ordine, nessuna spesa AI senza autorizzazione.
- Desiderato: confronto controllato Falco/Toro/Brain, rischio limitato, pausa e uscite protette, budget AI zero finché non approvato.
- Implementato e provato alla fonte sopra: solo Falco/EVX PAPER sul vecchio stadio; Toro archiviato; Brain/budget pacing non installato. Qualsiasi completamento della ripresa resta da corroborare.

## Backup, chiavi e lavori preparati
- Backup preservato: ultimo dato storico 31.840 voci, 0 errori; nessun backup è stato ripetuto da questo checkpoint.
- Copia cifrata locale della chiave age verificata sul PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica coincidente. Ciò prova soltanto la copia locale verificata: **non certifica** un backup sulla VPS o fuori sede.
- Backup esterno: ramo `work/extbackup-bot-stopped-20261109`, SHA `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato ma non installato.
- RC84: PR #80 ancora aperta e draft, non fusa; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.
- Nessuna chiave privata, passphrase, token o dettaglio di accesso è incluso.

## Eseguito, preparato, non approvato
- Eseguito/provato: protezioni kernel elencate sopra, diagnosi della guardia, correzione e test 98/98 + 53/53.
- Preparato: riesecuzione idempotente di `protezioni` e successivo `riprendi`; backup esterno sul ramo dedicato.
- Non provato in questa fonte: completamento effettivo di `riprendi` e nuovo stadio riferito dalla chat.
- Non approvato: merge PR #80, installazione backup esterno, Budget Pacing/Brain operativo, deploy o cambi operativi, LIVE, ordini o API a pagamento.

## Blocker e istruzioni di ripresa
1. Prima di qualunque azione operativa, ottenere un artefatto diretto del risultato successivo al tentativo: output completo redatto, nuovo checkpoint GitHub o controllo esplicitamente autorizzato.
2. Corroborare stadio, servizi, protezione chiusure, campioni, pausa/PAPER, capitale e budget senza esporre segreti.
3. Se la ripresa non è comprovata, ripartire dal checkpoint GitHub delle 15:00 e non assumere che `riprendi` sia già avviato.
4. Non ripetere backup/dismiss, non alterare storici/EventJournal, non unire PR, non installare rami preparati e non eseguire operazioni LIVE senza nuova autorizzazione.

## Riscontro fonti
- GitHub verificato: `diario@e598a0b727a5285ae995beaa826adc1317c18ef1`.
- Conversazione recente: accessibile solo come sintesi; affermazione di completamento non corroborata.
- Libreria prima di questo aggiornamento: versione 170, file stabile `libfile_754adf32b63881919d64ef3bc26b222a`.
