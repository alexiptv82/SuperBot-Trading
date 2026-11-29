# 29/11/2026 17:45 Europe/Rome — decisione: completare bot e app; nessuna spesa o attivazione implicita

## Criterio e fonti
Checkpoint esclusivamente documentale e append-only. Sono stati verificati il ramo `diario`, `STATO.md`, gli ultimi commit, PR #80, il ramo del backup esterno, la copia persistente e le conversazioni recenti effettivamente accessibili. Nessun controllo live autonomo della VPS è stato eseguito in questa sessione.

## Novità: decisione utente accessibile
In una conversazione recente il proprietario ha chiesto: **«completa bot al 100% e anche app sul telefono deve essere pronta»**.

Questa richiesta aggiorna l'obiettivo e la roadmap, ma non prova che il lavoro sia già stato eseguito. Non contiene un'autorizzazione esplicita a:
- spendere budget AI o chiamare API a pagamento;
- rimuovere la pausa;
- iniziare il collaudo PAPER di 48 ore;
- attivare LIVE o inviare ordini;
- fondere PR;
- installare il backup esterno.

La richiesta consente di preparare/completare il lavoro tecnico necessario sul bot e sull'app, ma ogni stato operativo deve essere confermato da commit, checkpoint o output diretto. La conversazione riferisce che Budget Pacing e integrazione app sono ancora da completare/pubblicare; questo non è elevato a prova GitHub.

## Stato verificato invariato
Fonte: `diario@ee849b359449e6c51d3f04f1ef0cc22ab605b89c`, checkpoint delle 16:53.

- Evolution X Fusion è l'unico motore operativo, esclusivamente PAPER.
- Stage stabile `a968`, commit riprodotto `d1778c0`; `protezioni` e `riprendi` corroborati.
- 35 campioni in 35 minuti: 9/9 servizi, 0 CRITICO, 0 riavvii, uscite sane, dead-man `success`.
- Capitale PAPER 2.000, realizzato 0, 0 posizioni, contabilità `verified_internal_chain`, pausa attiva, budget AI zero e spesa 0.
- Protezioni kernel e guardia attive; 21/21 motori precedenti fermi e bloccati.
- Gli allarmi ancora elencati sono storici dell'incidente RAM, non prova di un guasto corrente.

## Portafogli, obiettivi e rischio
- Falco, Toro e Brain restano identità, strategie e portafogli storici da preservare con memoria, database, log, contabilità ed `EventJournal`; non sono tre motori simultaneamente attivi.
- Falco: storico operativo assorbito da EVX PAPER.
- Toro: run storico/archivio preservato, non posizione live.
- Brain: ricerca/decision support storico; AI spenta finché non autorizzata.
- Obiettivo aggiornato: EVX completo e stabile più app Android operatore pronta, senza reset degli storici e senza allargare implicitamente autorizzazioni finanziarie.
- Vincoli: PAPER only, pausa finché non rimossa esplicitamente, rischio e uscite protetti, budget zero, nessun ordine reale.

## Budget Pacing e app: desiderato rispetto a implementato
- Budget Pacing preparato: commit `5aba2ed6`, stage `19e4c4470e00b070`; 106/106 test, 64/64 mutazioni e 583/583 test EVX sull'albero reale.
- Ultimo stato verificato: Pacing non installato; budget AI C2 non autorizzato.
- App Android: la nuova decisione richiede che sia pronta sul telefono. Non risultano in questo ramo prove verificabili successive su pubblicazione, installazione, connettore, avvio automatico o chiusure manuali dall'app.
- La disponibilità dell'app e il completamento “100%” restano quindi obiettivi aperti, non fatti acquisiti.

## Backup, chiavi, branch e PR
- Backup storico: 31.840 voci, 0 errori; archivio documentato a 3.608 MiB; backup EVX pre-correzione verificato.
- Copia cifrata locale della chiave age verificata sul PC con output PowerShell `ESITO: VERIFICA OK` e chiave pubblica coincidente. È prova locale e **non certifica** un backup sulla VPS o off-host.
- Backup esterno: `work/extbackup-bot-stopped-20261109` a `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato ma non installato.
- RC84 PR #80: aperta, draft, non fusa; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`.

## Eseguito, preparato, non approvato
- Eseguito/provato: ripresa EVX, protezioni, stabilità 35 campioni e stato PAPER documentato sopra.
- Preparato: Budget Pacing e backup esterno.
- Richiesto ma non ancora provato: completamento 100% del bot e app Android pronta.
- Non approvato: spesa AI, rimozione pausa, collaudo PAPER 48 ore, LIVE, ordini reali, merge PR #80, installazione backup esterno.

## Blocker e istruzioni di ripresa
1. Verificare nel progetto competente del connettore/app quali componenti mancano davvero e produrre prove versionate; non confondere altre app Android con l'app SuperBot.
2. Completare tecnicamente bot e app mantenendo PAPER, pausa e budget zero salvo autorizzazioni esplicite successive.
3. Registrare separatamente eventuale installazione del Pacing, pubblicazione/installazione app e collaudo del connettore.
4. Non dichiarare “100% pronto” finché bot e app non hanno prove end-to-end verificabili.
5. Preservare storici, `EventJournal`, rollback e backup; nessuna spesa, LIVE, ordine o merge implicito.
