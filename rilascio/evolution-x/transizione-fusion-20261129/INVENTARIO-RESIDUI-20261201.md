# Inventario dei residui di laboratorio sulla VPS — 01/12/2026, circa 21:00 italiane (sola lettura, nulla cancellato)

Il disco è all'85 % (32 GB usati su 38, 5,8 GB liberi); gli inode al 24 %. I dati operativi di EVX occupano 64 MB.

## Processi che usano questi percorsi (controllo fatto)
- **Processi dell'utente superbot-agent:**
  - la sessione tmux, con la sua cartella `/tmp/tmux-1001`;
  - Claude Code, che usa `/tmp/claude-1001` e il repository `/home/superbot-agent/brain-unico-lab`;
  - systemd e dbus dell'utente;
  - la guardia del laboratorio.
- **Nessun test, banco o servizio di laboratorio in esecuzione.**
- **Root (verificato):** 3 esportazioni dello storico avviate il 30/11 (alle 11:41, 11:41 e 12:01 italiane) sono
  ancora vive. Ognuna è ferma su `age -d` con la chiave di prova nella propria cartella `/tmp/evx-esporta-*`, quasi
  certamente in attesa di un input che non arriverà più. **Le 3 cartelle sono in uso: non cancellarle.** Prima
  vanno chiusi i processi, e la decisione spetta al proprietario.

## A. Eliminabili con sicurezza (utente superbot-agent, nessun processo li usa)
| Percorso | Dimensione | Voci | Origine |
|---|---|---|---|
| `/tmp/tmp*` (superbot-agent) | 2.366 MB | 90.295 | cartelle temporanee dei test, quasi tutte del 22–25/11 (solo 24 di oggi) |
| `/tmp/pytest-of-superbot-agent` | 388 MB | 1 | cartelle temporanee di pytest |
| `/tmp/jest_rt` | 44 MB | 1 | cache dei test dell'interfaccia (jest) |
| `/tmp/app-probe*` | 10 MB | 128 | prove dell'app del 25/11 |
| `/tmp/vpc*`, `/tmp/b48*`, `/tmp/gate*`, `/tmp/rc82-bull*`, `/tmp/e9-alert*`, `/tmp/sb-profiles-test*`, `/tmp/diag-alerts*`, `/tmp/evx-offline-*` | circa 12 MB | circa 340 | residui di test e simulazioni (budget, gate, profili, allarmi) |
| **Totale A** | **circa 2,8 GB** | **circa 90.800** | |

## B. Eliminabili a fine sessione di lavoro di Claude (oggi in uso dalla sessione)
- **`/tmp/claude-1001`: 1,97 GB.**
  - Tra le voci principali: browser per i test dell'interfaccia (683 MB), copie per le prove a mutazione (oltre 300 MB),
    ambiente Python dei test (223 MB).
  - Contiene la sorgente di lavoro del rilascio `c7d28192` (`evx-pipeline`) e la tabella contratti di prova. Il pacchetto
    di rilascio, i test e il codice sono anche in `rilascio/` e su GitHub, quindi la cartella è ricostruibile.
  - Da eliminare solo dopo la chiusura del lavoro sul collaudo.
- **Cache dell'utente in `/home/superbot-agent`:** `.cache` 425 MB, `.local` 883 MB, `.npm` 44 MB. Sono cache di
  strumenti (pip, browser, npm), che si possono ricreare. Da valutare.

## C. NON eliminare (preservare)
- **Repository di lavoro e storico delle sessioni:** `/home/superbot-agent/brain-unico-lab` (751 MB) e
  `/home/superbot-agent/.claude` (211 MB).
- **Root:**
  - archivio storico `/root/superbot-archivio-storico` (7,5 GB);
  - `/root/extbackup-definitivo` (1,1 GB);
  - backup EVX `/root/evx-backups` e `/var/lib/superbot-evx-backup`;
  - `/opt/superbot-v3-backups`, `/opt/superbot-backups`, `/opt/superbot-extbackup*`;
  - sorgenti `/root/evx-src-*` (servono al rollback);
  - registro `/root/superbot-transizione`.
- **Operativi:** stage EVX `19e4` (rollback) e `85620ed4` (in uso), le run, i venv, i modelli, il journal di sistema.

## D. Da valutare dal proprietario (root, contenuto non verificabile da superbot-agent)
- `/root/rc84-tests-*` (111 MB), `/root/evx-release-80e4d78` (670 MB): materiale di rilascio e test dei giorni scorsi.
- `/opt/superbot-arena-ui-builds` (2,2 GB), `/opt/superbot-arena-stage.prev-*` (circa 350 MB): build e stage precedenti
  dell'arena.
- `/var/log/journal` (1,5 GB): si può limitare con `journalctl --vacuum-size`, solo dopo il collaudo e su decisione.

## Effetto atteso
- Solo A: circa 2,8 GB, con il disco da 85 % a circa 78 %.
- A + B: circa 4,8 GB, con il disco a circa 72 %.

## Comando di pulizia
Non preparato come esecuzione: va autorizzato dopo il collaudo. Per A basterebbe un `find` limitato all'utente
superbot-agent e ai prefissi elencati, preceduto da un controllo che nessun processo li apra.
