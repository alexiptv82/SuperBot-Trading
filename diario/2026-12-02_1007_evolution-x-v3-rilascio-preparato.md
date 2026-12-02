# 02/12/2026 — Evolution X V3 sperimentale: rilascio unico preparato e provato in laboratorio (non installato)

**Richiesta del proprietario (02/12, «SUPERBOT EVOLUTION X V3 — NUOVO INDIRIZZO STRATEGICO»):** un bot completo,
intraprendente e da collaudare in PAPER (perdite virtuali accettate), con la mentalità di Falco, Toro e Brain e gli
strumenti di Evolution X; rischio massimo invariato; nessun deploy, riavvio o spesa senza autorizzazione.

**Fatto:** codice V3 sopra il rilascio installato `c7d28192`, comandi di installazione e rollback, documentazione.
Nulla eseguito sulla VPS; il collaudo V2 continua invariato fino al 03/12 15:19:20 UTC.

## Rilascio
- Commit `00d4e6ccffb5fd0263c943161f5fc253fa045f1e`, stage `superbot-evx-stage-519391a8a4aca979`, `transizione.py` sha `8bcd2ea2def749585af0fbf5491ee8421dcecf886f8a1d76d53afea4138722f8` (pacchetto `rilascio/evolution-x/
  transizione-fusion-20261129/`, cartella `v3/`, documento `V3-20261202.md`, comando `COMANDO-V3.txt`).
- La strategia V3 è una **versione di Live Evolution** (V3, genitore V2) registrata nel journal: la configurazione di
  base della run non si può cambiare (la sua impronta è nell'evento di nascita del journal). Rollback a V2 senza reset.

## Cosa fa la V3 (dettagli in V3-20261202.md)
- Scanner deterministico sui 27 mercati ogni 15 minuti (continuazione SHORT/LONG, breakout con volume, rientro in
  laterale, contrarian su funding); stop 1,2 ATR 1h oltre la struttura (mai sotto la soglia dei costi); target 1,8–2 R.
- DeepSeek solo sui migliori candidati (al massimo 6 per giro), con scheda e classifica del giro; prompt operativo V3;
  attesa 90 s. Pacing: quota spesa solo sui candidati, più recupero a portafoglio vuoto.
- Selettività per esposizione (0,55/0,62/0,70; rischio 1/0,75/0,5; Claude obbligatorio oltre 2/3 del tetto).
- LONG contro trend solo con setup di inversione o contrarian, a rischio dimezzato. RSI e volatilità: correzioni del
  punteggio, non divieti. Claude non raggiungibile: rischio dimezzato (veto solo ad alta esposizione).
- Uscite coerenti: 35 % a 1 R, pareggio, trailing da 1,5 R, target del setup nella fotografia della posizione.
- Ghost per setup (ogni scheda è un'ipotesi; esito per setup nel punteggio). Forecast consultivi. Radar: copertura
  parziale non invalida il lotto Shadow.
- Rischio, leva, margini, capitale, Risk Manager, Profit e Credit Guardian, budget AI, mercati, modello, uscite
  indipendenti: invariati.

## E8 / avvisi Telegram «salute uscite non verificata» + ripristino
- Fatti (systemd, sola lettura): observer `NRestarts=2` (ultimo avvio 01/12 20:57 UTC); uscite e runner mai riavviati;
  nessun nuovo riavvio dell'observer stamattina.
- Cause nel codice:
  1. il buco di osservazione (riavvio o poll lento) diventava subito CRITICO;
  2. l'invio Telegram nel poll poteva superare il watchdog di 30 s;
  3. **principale con posizioni aperte:** il battito delle uscite datato all'INIZIO di un passaggio che scarica
     candele per 8–12 s superava i 15 s con le uscite al lavoro (avviso e, nello stesso intervallo, un'apertura valida
     sarebbe stata rifiutata);
  4. un monitor fallito per rete restava degradato fino al minuto successivo.
- Correzioni nel rilascio V3, senza silenziare e senza allentare le regole delle aperture: battito e comandi datati alla
  fine del lavoro; buco dell'observer non inferito come guasto (il dead-man resta indipendente); invio con tempo
  massimo; tolleranza 25 s per un proprietario vivo in ripresa (5 s se assente); ritentativo del monitor nel minuto.

## Prove (laboratorio superbot-lab, nessuna rete, nessuna spesa)
- `transizione.py`: 205/205 (12 nuovi: installazione V3, sonda, attivazione, rifiuti senza toccare nulla, sonda fallita,
  strategia rifiutata, collaudo V3, rollback e riattivazione, rollback del codice, finestra della sonda a 15 minuti).
- Suite EVX in 27 blocchi: 1.392 test passati, tra cui runtime PAPER completo (comportamento V2) 28/28, runtime V3 2/2,
  sonda pre-avvio 8/8 (anche con la proposta V3), installazione 14/14. Restano 6 fallimenti, tutti preesistenti e
  d'ambiente: file di root, strumenti installati e autorizzazione del collaudo V2 presenti o assenti sulla macchina.
- Test backend dei moduli toccati: 1.508/1.508.
- Ramo GitHub `claude/evx-collaudo-riparti-20261201`, commit `295e3781` (pacchetto, documento, comando).

## Prossimi passi (decisioni del proprietario)
1. Fine del collaudo V2 (automatica, 03/12 15:19:50 UTC).
2. Con EVX senza posizioni aperte: comando `v3` (installa, sonda senza spesa con la strategia V3, attiva; resta in pausa).
3. Autorizzazione della spesa e comando `collaudo-v3` (stessi tetti del V2: 3,00 USD in 48 ore).
4. Ricostruzione della prima operazione: `COMANDO-RICOSTRUZIONE.txt` resta in attesa.
