# 29/11/2026 16:00 Europe/Rome: correzioni EVX installate e stabili, protezioni attive, Budget Pacing pronto

## Esito del comando (14:11-14:14 UTC)

- **`protezioni`:**
  - cartella della guardia corretta;
  - file letti come `superbot-agent`;
  - limiti verificati;
  - prova OOM e prova dell'arresto superate.
- **`riprendi`:**
  - backup storico riletto (31.840 voci, 0 errori), dismissione integra, anteprime ferme, run storico Toro intatto (38 file);
  - stage 0700 della prova precedente messo da parte, non cancellato;
  - backup EVX verificato due volte;
  - stage `a968` controllato con permessi, contenuto e lettura come i 3 utenti dei servizi, prima dei riavvii;
  - chiusure manuali bloccate, prova dal vivo superata (rifiuto `close_key`);
  - 10 campioni;
  - azzerati i 2 allarmi falliti della prova precedente.

## Verifiche successive (senza root)

**Limiti del kernel**
- Laboratorio: 1 GiB, 896 MiB alti, swap 0, 1 CPU, 512 processi.
- `system.slice`: 256 MiB minimi, 1,5 GiB protetti.
- Uscite: 64 MiB minimi, 128 MiB protetti, peso 1000, OOM −900.
- Runner, observer, close-bridge: −500. Forecast: −100.

**Guardia**
- Attiva dalle 14:11:58, stato aggiornato ogni 2 s, nessun intervento.
- Il lanciatore `superbot-lab` funziona: i test girano dentro il tetto.

**Stabilità: 35 campioni in 35 minuti**
- 0 CRITICO: il falso allarme è eliminato. Prima compariva a intermittenza con heartbeat −1.
- Uscite sempre sane, heartbeat al massimo 4 s.
- 9/9 servizi, 0 riavvii, nessuna unità fallita.
- Dead-man `success`; forecast aggiornato a ogni slot.
- RAM disponibile minima 1.841 MiB.
- Lo stato resta `ATTENZIONE` per un solo motivo: lo strumento elenca gli allarmi realmente partiti durante l'incidente RAM delle 11:21-11:24, ancora caricati in systemd. Non è un guasto attuale.

**Dati**
- Capitale 2000, realizzato 0, 0 posizioni, contabilità `verified_internal_chain`, journal 1 evento.
- Backup EVX `pre-correzione-20261129T141249Z` verificato.
- Pausa, PAPER, budget AI non autorizzato, spesa 0.

**Vecchi motori:** 21/21 fermi e con il blocco del riavvio; porte delle anteprime chiuse.

**Backup storico per il trasferimento esterno**
- `storico.tar.gz`: 3.608 MiB; credenziali sotto 1 MiB.
- 7,1 GB liberi.
- Proposta invariata: streaming cifrato verso un supporto del proprietario, senza seconda copia sulla VPS e senza GitHub.

## Budget Pacing: installazione preparata

- **Codice reale.** Ricostruito dallo stage installato: albero `45d662a3` identico, commit `d1778c0` riprodotto.
- **Rilascio.** Con la patch collaudata: commit `5aba2ed6`, stage `19e4c4470e00b070`, lo stesso previsto in laboratorio.
- **Strumento di stato.** Aggiornato in due righe per riconoscere il nuovo stage.
- **Procedura (`transizione.py pacing`).** È quella già collaudata. La chiave di chiusura non viene toccata; il rollback torna ad `a968` con i suoi strumenti.
- **Prove:** test 106/106, mutazioni 64/64, test EVX sull'albero reale 583/583.
- **Con budget zero non cambia nulla.**
- **Comando:** `COMANDO-PACING.txt`, **in attesa di autorizzazione**.

## Prossimi passi verso il collaudo PAPER di 48 ore
1. Autorizzazione e installazione del Budget Pacing.
2. Autorizzazione del budget AI (C2) da parte del proprietario.
3. Avvio delle 48 ore PAPER con controllo orario.
