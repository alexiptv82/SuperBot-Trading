#!/usr/bin/python3 -I
"""Transizione a SuperBot Evolution X Fusion (29/11/2026): procedura unica e coordinata.

Eseguita dal proprietario come root:  sudo /usr/bin/python3 -I transizione.py <comando>

  verifica            sola lettura: posizioni, ordini/chiusure pendenti, PAPER, dipendenze, RAM prevista, disco
  backup              backup storico integrale dei vecchi motori, verificato rileggendo ogni file
  verifica-backup DIR rilegge un backup e ne confronta ogni impronta
  ripristina DIR DEST estrae un backup in una cartella NUOVA (mai sopra i dati esistenti) e lo verifica
  dismetti            ferma i vecchi motori e ne blocca il riavvio (drop-in reversibile); container fermati, mai rimossi
  evx                 installa le correzioni EVX con l'installer ufficiale (preflight RAM incluso, non aggirato)
  tutto               verifica -> backup -> dismetti -> evx, fermandosi al primo problema
  completa            tutto + copia-esterna (un solo comando)
  protezioni          regola permanente: tetto di root sul laboratorio, priorita' dei servizi EVX, guardia della
                      memoria che interrompe i test; provata dal vivo (OOM del kernel, arresto della guardia)
  riprendi            dopo un arresto nella fase evx: backup e dismissione NON si ripetono ma si riverificano
                      (backup riletto, vecchi servizi fermi e bloccati, run storico Toro intatto), poi solo evx
  ripristina-vecchi   annulla la dismissione (i vecchi motori ripartono IN PAUSA)
  rollback-evx        riporta EVX allo stage precedente, con gli strumenti di prima
  pipeline            01/12: ferma il collaudo cieco, installa la correzione della pipeline del runner e delle
                      uscite (E9; uscite riavviate per prime e verificate sane, poi il runner), prova catena e
                      uscite senza spesa, riparte con 48 ore effettive (stesso tetto)
  collaudo-quota      (timer) tetto AI del giorno UTC appena iniziato, proporzionale alle ore del collaudo
  collaudo-verifica   (timer) il runner deve analizzare davvero i mercati, altrimenti il collaudo si ferma
  collaudo-riparti    01/12: correzione installata ma sonda fallita: rifa' il controllo pre-avvio e, solo se superato,
                      riparte con 48 ore effettive (stesse quote e stesso tetto); nessuna installazione
  prova-pipeline      CONTROLLO PRE-AVVIO permanente (sola lettura, nessuna spesa): giro vero del runner su una run
                      di laboratorio con dati reali, poi le uscite (regole dei contratti, presa parziale una sola
                      volta anche dopo un riavvio); --proposta ID prova prima una versione di Live Evolution

Nessuna cancellazione di dati o codice. Nessuna attivazione: EVX resta in pausa, PAPER, budget AI zero.
"""
import argparse
import contextlib
import hashlib
import json
import os
import re
import shutil
import sqlite3
import stat
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = 'superbot-transizione-fusion-v1'

# ---------------------------------------------------------------- valori attesi (calcolati in laboratorio)
ATTESI = {
    'commit_base': '80e4d784ece611ca6c4104ae49e069778d9a2cfa',
    'albero_base': 'e6de9228b083f57e9a1c3953a0e641956c8fcc91',
    'albero_nuovo': '45d662a39e0b04bf1f530b5694e91a76605a354c',
    'commit_nuovo': 'd1778c0efa880d0d9df16a01a3d7d0074d220987',
    'stage_base': 'superbot-evx-stage-f3277267250b216f',
    'stage_nuovo': 'superbot-evx-stage-a968ff4d4d4bafaf',
    'data_commit': '1795910400 +0000',
    'sorgente_base': '/root/evx-src-80e4d78',
    'sorgente_nuova': '/root/evx-src-d1778c0',
}
# ---- secondo rilascio EVX (29/11): Budget Pacing, sopra d1778c0. Albero e stage ricostruiti dallo stage a968 installato
# (albero 45d662a3 identico) con la patch collaudata in laboratorio; stage previsto dal laboratorio: 19e4c4470e00b070
ATTESI_PACING = {
    'commit_base': 'd1778c0efa880d0d9df16a01a3d7d0074d220987',
    'albero_base': '45d662a39e0b04bf1f530b5694e91a76605a354c',
    'albero_nuovo': '1dd249c0c585c06ee57e2ee2f19bd842faa78602',
    'commit_nuovo': '5aba2ed61cc9fb6b2ee5a964f9d593f3b171f118',
    'stage_base': 'superbot-evx-stage-a968ff4d4d4bafaf',
    'stage_nuovo': 'superbot-evx-stage-19e4c4470e00b070',
    'data_commit': '1795953600 +0000',
    'sorgente_base': '/root/evx-src-d1778c0',
    'sorgente_nuova': '/root/evx-src-5aba2ed',
    'patch': 'pacing/evx-budget-pacing-20261129.patch',
    'messaggio': 'pacing/messaggio-commit.txt',
    'ops': 'pacing/superbot-evx-ops',
    'ops_prima': '/root/superbot-transizione/ops-prima-a968',
    'chiave': False,                       # la chiave di chiusura (bloccata) resta com'e': non si scrive, non si ritira
    'registro': 'pacing_utc',
}
FILE_PACING = {
    'pacing/evx-budget-pacing-20261129.patch': '733f082708b5984df101c50deab8f686e9e1b369cd1fae6b0abf534deedce946',
    'pacing/messaggio-commit.txt': 'ec6afd939b4d44b2e958593d81a0d85bec243367c90de7f2079df38ac57c40da',
    'pacing/superbot-evx-ops': 'af4c8a3d1dc8762a36b303cb35768c64610fa75c145a6b9928977416bf64ca4a',
    'evx/collector.py': 'b89538edb03fb4e4b20f731e932ca9642443032dd674de28410b5127905927c0',
}
FILE_EVX = {   # file del pacchetto -> sha256 (verificati anche da SHA256SUMS)
    'evx/evx-sorgente-20261129.patch': 'b2aa4d68d81bb3df37daded3904e69ff20d3f2c4f8a3bd5e036297a9c4329c49',
    'evx/messaggio-commit.txt': 'ece404a97b058162aabae09a9f240ba0c5467df46bb238ca2af78c4cc1cb1a64',
    'evx/collector.py': 'b89538edb03fb4e4b20f731e932ca9642443032dd674de28410b5127905927c0',
    'evx/superbot-evx-ops': '811aa9b4ddae93829b2b19d20c649f6477aa028706116a63564118a8b14478f2',
}
MIN_RAM_MIB = 1500          # requisito di evx_install.preflight: qui solo previsione, il controllo vero resta quello EVX
MARGINE_RAM_MIB = 100
MIN_DISCO_DOPO_MIB = 5000   # dopo il backup restano almeno 5 GB (l'installer EVX ne chiede 4000 liberi su /opt)

# ---------------------------------------------------------------- vecchi motori (ordine di arresto: runner, uscite, altri)
VECCHI_RUNNER = (
    'superbot-brain-scalp-p1-runner.service', 'superbot-brain-unico-rc1-runner.service',
    'superbot-arena-runner@deepseek.service', 'superbot-arena-runner@qwen.service',
    'superbot-arena-runner@minimax.service', 'superbot-v3-paper-brain-runner.service',
    'superbot-falco-evoluto-p1-runner.service', 'superbot-v3-paper-falco.service', 'superbot-v3-paper-toro.service')
VECCHI_USCITE = (
    'superbot-brain-scalp-p1-exit.service', 'superbot-brain-unico-rc1-exit.service',
    'superbot-arena-exit@deepseek.service', 'superbot-arena-exit@qwen.service', 'superbot-arena-exit@minimax.service',
    'superbot-v3-paper-brain-exit.service', 'superbot-falco-evoluto-p1-exit.service',
    'superbot-v3-falco-exit.service', 'superbot-v3-toro-exit.service')
VECCHI_ALTRI = ('superbot-v3-paper-single-close-bridge.service', 'superbot-arena-close-bridge.service',
                'superbot-v3-paper-telegram-alert-relay.service')
VECCHI = VECCHI_RUNNER + VECCHI_USCITE + VECCHI_ALTRI
# restano attivi: app SuperBot (container `superbot` + nginx), Tailscale, backup esterno storico, tutto EVX
PRESERVATI = ('nginx.service', 'tailscaled.service', 'docker.service', 'superbot-extbackup.timer')
WEB_CONTAINER = 'superbot'
PORTE_ANTEPRIME = (18003, 18004)   # backend delle anteprime RC70 e RC84, solo loopback
EVX_SERVIZI = ('superbot-evx-brain-exit.service', 'superbot-evx-brain-runner.service',
               'superbot-evx-observer.service', 'superbot-evx-close-bridge.service',
               'superbot-evx-intel.service', 'superbot-evx-forecast.service',
               'superbot-evx-dashboard-publisher.service', 'superbot-evx-dashboard-web.service')
DASHBOARD_SOCK = '/run/superbot-evx-dashboard/dashboard.sock'
CHIAVE_CHIUSURA = '/etc/superbot-evolution-x/dashboard-close-key.sha256'
BLOCCO_CHIUSURE = 'chiusure-manuali-bloccate-in-attesa-della-chiave-del-connettore-V2.1\n'   # non valida: tutto rifiutato
OFFSITE_CFG = '/etc/superbot-evolution-x/backup-offsite.json'
RAMO_ESTERNO = 'storico-vecchi-motori-20261129'
PARTE_BYTES = 45 * 1024 * 1024          # come il backup esterno EVX: ben sotto il limite di 100 MB di GitHub
MAX_INVIO_MIB = 1900                    # GitHub rifiuta push oltre 2 GB: oltre questa soglia la copia resta da scaricare
ESITO_PUBBLICO = '/var/lib/superbot-transizione-esito/esito.json'   # leggibile da superbot-agent: SENZA segreti
# 29/11 11:01 guasto reale: con l'umask 077 di questo script lo stage EVX nacque 0700 (file 0600) e il servizio delle
# uscite (utente superbot-evx-brain) falli' con 200/CHDIR. L'installer EVX eredita l'umask e copia i permessi della
# sorgente: sorgente e installazione girano con l'umask dello stage f3277 (022) e lo stage si verifica PRIMA dei riavvii.
UMASK_EVX = 0o022
SCARTATI = '/root/superbot-transizione/stage-scartati'          # stage difettosi messi da parte, mai cancellati
TORO_STORICO = '/opt/superbot-desk-data/bull/'                   # run storico Toro: 1 posizione in archivio, intoccabile
CODICI_USCITA = {200: 'CHDIR (cartella di lavoro non accessibile)', 203: 'EXEC', 216: 'GROUP', 217: 'USER',
                 226: 'NAMESPACE', 228: 'SECCOMP', 243: 'CREDENTIALS'}
# ---- regola permanente del 29/11 dopo la saturazione della RAM causata dai test (11:21-11:25 UTC)
FILE_LAB = {
    'laboratorio/guardia.py': '406b0be2953c0f3e939c6e54cfe8f17b09e5b308e16e0739d3307e75158401d4',
    'laboratorio/superbot-lab': '9c5a69345f6dbe3ab51e2b042f184eb0147b97e7ba14f2d12de8196c53d27d34',
}
UTENTE_LAB = 'superbot-agent'
MARCA_PROT = '# superbot-protezioni 20261129 (transizione.py protezioni)'
DROPIN_PROT = '50-protezione-risorse-20261129.conf'
# tetto del laboratorio, imposto da root sullo slice dell'utente: il laboratorio non puo' alzarlo
SLICE_LAB = {'MemoryHigh': '896M', 'MemoryMax': '1G', 'MemorySwapMax': '0', 'CPUQuota': '100%', 'CPUWeight': '10',
             'IOWeight': '10', 'TasksMax': '512'}
# i servizi di sistema (EVX, app, nginx) vengono per ultimi quando il kernel deve recuperare memoria
SLICE_SISTEMA = {'MemoryMin': '256M', 'MemoryLow': '1536M', 'CPUWeight': '400', 'IOWeight': '400'}
PROTEZIONE_EVX = {   # protezione prioritaria del servizio indipendente delle uscite; nessuna regola di sicurezza toccata
    'superbot-evx-brain-exit.service': {'MemoryMin': '64M', 'MemoryLow': '128M', 'CPUWeight': '1000',
                                        'IOWeight': '1000', 'OOMScoreAdjust': '-900'},
    'superbot-evx-brain-runner.service': {'MemoryLow': '64M', 'CPUWeight': '500', 'IOWeight': '500',
                                          'OOMScoreAdjust': '-500'},
    'superbot-evx-observer.service': {'MemoryLow': '64M', 'CPUWeight': '500', 'IOWeight': '500',
                                      'OOMScoreAdjust': '-500'},
    'superbot-evx-close-bridge.service': {'MemoryLow': '32M', 'CPUWeight': '500', 'IOWeight': '500',
                                          'OOMScoreAdjust': '-500'},
    'superbot-evx-deadman.service': {'MemoryLow': '32M', 'CPUWeight': '500', 'IOWeight': '500',
                                     'OOMScoreAdjust': '-500'},
    'superbot-evx-forecast.service': {'MemoryLow': '256M', 'CPUWeight': '200', 'OOMScoreAdjust': '-100'},
}
UNITA_GUARDIA = 'superbot-lab-guardia.service'
DROPIN = '90-dismesso-20261129.conf'
MARCATORE = '# superbot-transizione-fusion 20261129'
CONDIZIONE = '/etc/superbot-transizione/riattiva-vecchi-motori'

# ---------------------------------------------------------------- backup storico
DATI_VECCHI = ('/opt/superbot-v3-paper-runs', '/opt/superbot-ai-arena-paper', '/opt/superbot-desk-data')
ESCLUSI_OPT = re.compile(r'^(superbot-evx-.*|superbot-evolution-x|containerd)$')
ESCLUSI_ROOT = {'evx-backups', 'superbot-archivio-storico', 'superbot-transizione', '.cache', 'snap'}
ESCLUSI_NOMI = {'.venv', 'venv', 'node_modules', '__pycache__', '.pytest_cache', '.mypy_cache'}
SEGRETI_DIR = re.compile(r'(^|/)(\.ssh|\.gnupg|credstore|secrets?)(/|$)', re.I)
SEGRETI_NOME = re.compile(r'(^\.env|\.env$|secret|credential|token|apikey|api_key|passw|\.key$|\.pem$|\.p12$|'
                          r'\.cred$|^id_(rsa|ed25519|ecdsa|dsa))', re.I)
SEGRETI_TESTO = re.compile(rb'(?i)(api[_-]?key|secret|token|password|passphrase)["\']?\s*[=:]\s*["\']?[^\s"\']{8,}')
TESTO_CONFIG = {'.env', '.conf', '.service', '.timer', '.json', '.yaml', '.yml', '.ini', '.toml', '.txt', '.sh',
                '.cfg', ''}


class Errore(Exception):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def adesso():
    return time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())


@contextlib.contextmanager
def _umask(mask):
    vecchia = os.umask(mask)
    try:
        yield
    finally:
        os.umask(vecchia)


class Host:
    """Accesso al sistema. I test lo sostituiscono con una radice finta e comandi simulati."""

    def __init__(self, root='/'):
        self.root = Path(root)
        self.reale = str(root) == '/'

    def p(self, path):
        return self.root / str(path).lstrip('/')

    def run(self, cmd, check=True, env=None, cwd=None, timeout=1800):
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd, timeout=timeout)
        if check and r.returncode:
            raise Errore(f'{" ".join(map(str, cmd[:4]))} -> rc {r.returncode}: {(r.stderr or r.stdout).strip()[-600:]}')
        return r

    def meminfo_mib(self):
        mem = {l.split(':')[0]: int(l.split()[1]) for l in Path('/proc/meminfo').read_text().splitlines()}
        return mem['MemAvailable'] // 1024

    def anon_mib(self, cgroup):
        if not cgroup:
            return 0
        try:
            for line in Path('/sys/fs/cgroup', cgroup, 'memory.stat').read_text().splitlines():
                k, v = line.split()
                if k == 'anon':
                    return int(v) // (1 << 20)
        except (OSError, ValueError):
            pass
        return 0

    def libero_mib(self, path):
        return shutil.disk_usage(path).free // (1 << 20)

    def interattivo(self, cmd):
        """Comando che chiede dati al proprietario sul terminale (chiavi AI): niente cattura dell'output."""
        return subprocess.run(cmd)

    def sleep(self, s):
        time.sleep(s)

    def orologio(self):
        return time.monotonic()

    def http_unix(self, sock, raw):
        import socket
        c = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            c.settimeout(10)
            c.connect(str(sock))
            c.sendall(raw)
            out = b''
            while True:
                b = c.recv(65536)
                if not b:
                    return out
                out += b
        finally:
            c.close()

    def chown(self, path, uid, gid):
        if os.geteuid() == 0:
            os.chown(path, uid, gid)

    def euid(self):
        return os.geteuid()

    def uid_di(self, nome):
        import pwd
        return pwd.getpwnam(nome).pw_uid


# ---------------------------------------------------------------- registro e stato
class Registro:
    def __init__(self, host):
        self.host = host
        self.dir = host.p('/root/superbot-transizione')
        self.dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        os.chmod(self.dir, 0o700)
        self.righe = []
        self.verifica = None

    def log(self, fase, msg, **kw):
        riga = {'utc': adesso(), 'fase': fase, 'msg': msg, **kw}
        self.righe.append(riga)
        print(f'[{fase}] {msg}' + (f' {json.dumps(kw, ensure_ascii=False, default=str)}' if kw else ''), flush=True)
        with open(self.dir / 'registro.jsonl', 'a') as f:
            f.write(json.dumps(riga, ensure_ascii=False, default=str) + '\n')

    def pubblica(self, comando, esito, errore=None):
        """Riepilogo per Claude Code (utente senza root): solo esiti, conteggi e percorsi, mai contenuti o segreti."""
        s = self.stato()
        chiavi = ('backup', 'backup_verificato_utc', 'dismissione_utc', 'ram_prima_mib', 'ram_dopo_mib', 'unita_prima',
                  'anteprime', 'evx_stage', 'evx_stage_prima', 'evx_backup_pre', 'evx_correzione_utc', 'evx_rollback_utc',
                  'chiave_scritta', 'copia_esterna', 'ripristino_vecchi_utc', 'ripresa', 'stage_scartati',
                  'backup_dimensioni_mib', 'spazio_libero_mib', 'protezioni', 'pacing_utc', 'collaudo', 'esportazione',
                  'pipeline_utc', 'prova_pipeline', 'collaudi_precedenti')
        dati = {'schema': SCHEMA + '-esito', 'utc': adesso(), 'comando': comando, 'esito': esito, 'errore': errore,
                'stato': {k: s.get(k) for k in chiavi if k in s}, 'registro': self.righe[-200:],
                'verifica': self.verifica}
        f = self.host.p(ESITO_PUBBLICO)
        f.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
        os.chmod(f.parent, 0o755)
        tmp = f.with_name('.esito.tmp')
        tmp.write_text(json.dumps(dati, indent=1, ensure_ascii=False, default=str))
        os.chmod(tmp, 0o644)
        os.replace(tmp, f)

    def stato(self):
        try:
            return json.loads((self.dir / 'stato.json').read_text())
        except (OSError, ValueError):
            return {}

    def salva(self, **kw):
        s = self.stato()
        s.update(kw)
        tmp = self.dir / 'stato.json.tmp'
        tmp.write_text(json.dumps(s, indent=1, ensure_ascii=False, default=str))
        os.replace(tmp, self.dir / 'stato.json')


# ---------------------------------------------------------------- systemd e docker
def show(host, unit, *props):
    args = ['systemctl', 'show', unit]
    for p in props:
        args += ['-p', p]
    out = host.run(args, check=False).stdout
    return dict(l.split('=', 1) for l in out.splitlines() if '=' in l)


def unita_presente(host, unit):
    return show(host, unit, 'LoadState').get('LoadState') not in (None, '', 'not-found')


def docker_json(host, *args):
    r = host.run(['docker', *args], check=False)
    if r.returncode:
        return None
    try:
        return json.loads(r.stdout)
    except ValueError:
        return None


def anteprime(host):
    """Container delle anteprime, trovati per porta pubblicata; mai il container web dell'app."""
    out = []
    for porta in PORTE_ANTEPRIME:
        ids = host.run(['docker', 'ps', '-q', '--no-trunc', '--filter', f'publish={porta}'], check=False).stdout.split()
        for cid in ids:
            info = docker_json(host, 'inspect', cid)
            if not info:
                raise Errore(f'container sulla porta {porta} non ispezionabile')
            nome = info[0]['Name'].lstrip('/')
            if nome == WEB_CONTAINER:
                raise Errore('la porta di un\'anteprima risulta del container web: mi fermo')
            out.append({'id': cid, 'nome': nome, 'porta': porta,
                        'restart': info[0].get('HostConfig', {}).get('RestartPolicy', {}).get('Name', '')})
    return out


# ---------------------------------------------------------------- posizioni e chiusure pendenti dei vecchi motori
def _non_leggibile(exc):
    raise Errore(f'cartella non leggibile: {exc}')   # mai saltare in silenzio: una posizione potrebbe stare li'


def _cammina(host, radici, nomi):
    for r in radici:
        base = host.p(r)
        if not base.exists():
            continue
        for d, dirs, files in os.walk(base, onerror=_non_leggibile):
            dirs[:] = [x for x in dirs if x not in ESCLUSI_NOMI and x != '.git']
            for f in files:
                if f in nomi:
                    yield Path(d) / f


def cartelle_attive(host):
    """Cartelle dati dei vecchi motori ACCESI (--data-dir, --root, --state): li' una posizione e' viva."""
    out = set()
    for u in VECCHI:
        d = show(host, u, 'ActiveState', 'ExecStart')
        if d.get('ActiveState') != 'active':
            continue
        for m in re.finditer(r'--(?:data-dir|root|state)[= ](/[^\s;]+)', d.get('ExecStart', '')):
            out.add(m.group(1).rstrip('/'))
    return sorted(out)


def posizioni_vecchie(host):
    """(bloccanti, avvisi, letti). Bloccano (fail closed) posizioni aperte o chiusure pendenti nei run ACCESI e i file
    illeggibili; nei run gia' fermi o archiviati una posizione rimasta aperta e' storia: avviso, conservata nel backup."""
    attive = tuple(host.p(a) for a in cartelle_attive(host) if '$' not in a)
    problemi, avvisi, letti = [], [], []
    try:
        trovati = list(_cammina(host, DATI_VECCHI, {'journal.db'}))
    except Errore as exc:
        return [str(exc)], [], []
    for a in attive:
        if not any(str(j).startswith(str(a) + '/') for j in trovati):
            problemi.append(f'{a}: run acceso senza journal leggibile')

    def segnala(path, msg):
        viva = any(str(path).startswith(str(a) + '/') for a in attive)
        (problemi if viva else avvisi).append(f'{path}: {msg}' + ('' if viva else ' (run non attivo: storico)'))
    for j in trovati:
        try:
            db = sqlite3.connect(f'file:{j}?mode=ro', uri=True, timeout=10)
            try:
                righe = db.execute("SELECT portfolio_id, run_id, kind, payload_json FROM v3_events "
                                   "WHERE kind IN ('paper_open','paper_close') ORDER BY seq").fetchall()
                n = db.execute('SELECT count(*) FROM v3_events').fetchone()[0]
            finally:
                db.close()
        except sqlite3.Error as exc:
            problemi.append(f'{j}: journal illeggibile ({exc})')
            continue
        aperte = {}
        for pid_, run, kind, payload in righe:
            try:
                pos = json.loads(payload).get('position_id')
            except (ValueError, AttributeError):
                problemi.append(f'{j}: evento {kind} non leggibile')
                continue
            k = (pid_, run, pos)
            if kind == 'paper_open':
                aperte[k] = True
            else:
                aperte.pop(k, None)
        for (pf, run, pos) in aperte:
            segnala(j, f'posizione APERTA {pf}/{run}/{pos}')
        letti.append({'journal': str(j), 'eventi': n, 'aperte': len(aperte)})
    for s in _cammina(host, DATI_VECCHI, {'state_v2.json', 'state.json'}):
        try:
            st = json.loads(s.read_text())
        except (OSError, ValueError) as exc:
            problemi.append(f'{s}: stato illeggibile ({exc})')
            continue
        conti = {k: v for k, v in st.items() if isinstance(v, dict) and 'positions' in v} if isinstance(st, dict) else {}
        for conto, v in conti.items():
            if v.get('positions'):
                segnala(s, f'{len(v["positions"])} posizioni aperte nel conto {conto}')
        letti.append({'stato': str(s), 'conti': sorted(conti)})
    for r in _cammina(host, DATI_VECCHI, {'manual_close_request.json'}):
        segnala(r, 'richiesta di chiusura manuale PENDENTE')
    return problemi, avvisi, letti


# ---------------------------------------------------------------- controlli EVX (strumento ufficiale, sola lettura)
def evx_stato(host):
    r = host.run(['/usr/local/sbin/superbot-evx-ops', 'stato'], check=False, timeout=180)
    try:
        return json.loads(r.stdout)
    except ValueError:
        raise Errore(f'superbot-evx-ops stato non leggibile (rc {r.returncode})')


def evx_condizioni(st):
    """Condizioni che devono valere SEMPRE: PAPER, pausa, mandato non approvato, budget zero, nessuna posizione."""
    pm = st.get('pausa_mandato', {})
    cp = st.get('capitale_posizioni', {})
    return {'paper': st.get('mode') == 'PAPER' and st.get('execution_authorized') is False,
            'pausa': pm.get('paused') is True,
            'mandato_non_approvato': pm.get('mandate_approved') is False,
            'budget_ai_zero': pm.get('ai_budget_authorized') is False,
            'nessuna_posizione_evx': cp.get('open_positions') == []}


def evx_campioni(host, n, pausa_s):
    out = []
    for i in range(n):
        st = evx_stato(host)
        out.append({'esito': st.get('esito'), 'uscite_sane': st.get('uscite', {}).get('exit_service_healthy') is True,
                    'commit': st.get('versione', {}).get('commit'), **evx_condizioni(st)})
        if i < n - 1:
            host.sleep(pausa_s)
    return out


# ---------------------------------------------------------------- VERIFICA
def verifica(host, reg, *, campioni=3):
    c = []

    def add(nome, ok, dettaglio='', blocca=True):
        c.append({'controllo': nome, 'ok': bool(ok), 'blocca': blocca, 'dettaglio': dettaglio})

    add('eseguito come root', host.euid() == 0)
    add('python >= 3.12', sys.version_info >= (3, 12), sys.version.split()[0])
    for rel, h in FILE_EVX.items():
        p = HERE / rel
        add(f'pacchetto {rel}', p.is_file() and sha256_file(p) == h)
    # EVX: condizioni sempre vere; uscite sane nella maggioranza dei campioni (falso CRITICO noto, corretto da `evx`)
    try:
        cam = evx_campioni(host, campioni, 5)
        for k in ('paper', 'pausa', 'mandato_non_approvato', 'budget_ai_zero', 'nessuna_posizione_evx'):
            add(f'EVX {k}', all(x[k] for x in cam), f'{sum(x[k] for x in cam)}/{len(cam)} campioni')
        bk = evx_stato(host).get('backup', {})
        add('EVX ultimo backup notturno verificato (< 36 h)', bk.get('status') == 'ok' and
            not (bk.get('verification') or {}).get('errors') and (bk.get('age_h') or 99) < 36,
            f"{bk.get('latest')} eta' {bk.get('age_h')} h")
        sane = sum(x['uscite_sane'] for x in cam)
        add('EVX uscite sane', sane * 2 > len(cam), f'{sane}/{len(cam)} campioni (il falso CRITICO noto fa fallire '
            'al massimo un campione isolato)')
    except Errore as exc:
        add('EVX stato leggibile', False, str(exc))
    # vecchi motori: solo PAPER, nessuna posizione aperta, nessuna chiusura pendente
    for u in VECCHI_RUNNER:
        if unita_presente(host, u):
            env = show(host, u, 'Environment').get('Environment', '')
            live = re.search(r'\b(DESK_MODE|TRADING_MODE)=(?!paper\b)\S+', env)
            add(f'{u} solo PAPER', not live, live.group(0) if live else 'nessuna modalita\' reale')
    problemi, avvisi, letti = posizioni_vecchie(host)
    add('vecchi motori accesi: nessuna posizione aperta ne\' chiusura pendente', not problemi,
        '; '.join(problemi[:20]) or f'{len(letti)} journal/stati letti, run attivi: {cartelle_attive(host)}')
    add('run storici: posizioni rimaste aperte', not avvisi, '; '.join(avvisi[:20]) or 'nessuna', blocca=False)
    # dipendenze: nessuna unita' EVX dipende dai vecchi motori; i servizi preservati non sono nell'elenco
    dip = []
    for u in EVX_SERVIZI + ('superbot-evx.target', 'superbot-evx-deadman.service'):
        d = show(host, u, 'Requires', 'Requisite', 'BindsTo', 'PartOf', 'Wants', 'Upholds')
        legati = set(' '.join(d.values()).split()) & set(VECCHI)
        if legati:
            dip.append(f'{u} -> {sorted(legati)}')
    add('EVX indipendente dai vecchi motori', not dip, '; '.join(dip) or 'nessuna dipendenza systemd')
    add('servizi preservati fuori dall\'elenco', not set(PRESERVATI) & set(VECCHI))
    web = docker_json(host, 'inspect', WEB_CONTAINER)
    if web:
        env = dict(e.split('=', 1) for e in web[0].get('Config', {}).get('Env', []) if '=' in e)
        modi = {k: env.get(k) for k in ('TRADING_MODE', 'DESK_MODE') if k in env}   # solo questi due valori, mai altri
        add('app SuperBot solo PAPER', bool(modi) and all(v == 'paper' for v in modi.values()), json.dumps(modi))
    add('app SuperBot (container web) attiva e preservata', bool(web) and web[0]['State'].get('Running') is True,
        'resta accesa: ospita la voce Evolution X; perde solo la chiusura dei vecchi bot (nessuna posizione aperta)')
    try:
        ant = anteprime(host)
        add('anteprime individuate per porta', True, ', '.join(f"{a['nome']}:{a['porta']}" for a in ant) or 'nessuna')
    except Errore as exc:
        ant = []
        add('anteprime individuate per porta', False, str(exc))
    # RAM prevista dopo la dismissione (il controllo vero resta evx_install.py preflight)
    disp = host.meminfo_mib()
    liberata = sum(host.anon_mib(show(host, u, 'ControlGroup').get('ControlGroup', '').lstrip('/'))
                   for u in VECCHI if show(host, u, 'ActiveState').get('ActiveState') == 'active')
    liberata += sum(host.anon_mib(f'system.slice/docker-{a["id"]}.scope') for a in ant)
    prevista = disp + liberata
    add('RAM prevista dopo la dismissione', prevista >= MIN_RAM_MIB + MARGINE_RAM_MIB,
        f'oggi {disp} MiB disponibili + {liberata} MiB dei vecchi motori = {prevista} MiB (servono {MIN_RAM_MIB})',
        blocca=False)
    reg.verifica = {'utc': adesso(), 'controlli': c}
    esito = {'schema': SCHEMA, 'utc': adesso(), 'controlli': c,
             'bloccanti': [x['controllo'] for x in c if x['blocca'] and not x['ok']], 'journal_letti': letti,
             'avvisi_storici': avvisi,
             'ram': {'disponibile_mib': disp, 'liberata_prevista_mib': liberata, 'prevista_mib': prevista}}
    reg.log('verifica', 'esito', bloccanti=esito['bloccanti'], ram=esito['ram'])
    for x in c:
        print(f"  {'OK  ' if x['ok'] else ('NO  ' if x['blocca'] else 'AVV ')} {x['controllo']}"
              + (f" - {x['dettaglio']}" if x['dettaglio'] else ''))
    return esito


# ---------------------------------------------------------------- BACKUP STORICO
def sorgenti_backup(host):
    out = []
    opt = host.p('/opt')
    for e in sorted(opt.iterdir()) if opt.is_dir() else []:
        if e.name.startswith('superbot') and not ESCLUSI_OPT.match(e.name):
            out.append('/opt/' + e.name)
    root = host.p('/root')
    for e in sorted(root.iterdir()) if root.is_dir() else []:
        if e.name not in ESCLUSI_ROOT and not e.name.startswith(('evx-src-', 'superbot-ripristino')):
            out.append('/root/' + e.name)
    etc = host.p('/etc')
    for e in sorted(etc.iterdir()) if etc.is_dir() else []:
        if e.name.startswith('superbot') and e.name != 'superbot-evolution-x':
            out.append('/etc/' + e.name)
    for fisso in ('/etc/nginx', '/etc/sudoers.d', '/etc/cron.d', '/var/spool/cron/crontabs', '/etc/docker'):
        if host.p(fisso).exists():
            out.append(fisso)
    for base in ('/etc/systemd/system', '/usr/local/sbin', '/usr/local/lib'):
        b = host.p(base)
        for e in sorted(b.iterdir()) if b.is_dir() else []:
            if e.name.startswith('superbot'):
                out.append(f'{base}/{e.name}')
    return out


def _segreto(rel, path, size):
    if SEGRETI_DIR.search(rel) or SEGRETI_NOME.search(path.name):
        return True
    if size <= 256 * 1024 and path.suffix.lower() in TESTO_CONFIG and not rel.startswith('opt/'):
        try:
            return bool(SEGRETI_TESTO.search(path.read_bytes()))
        except OSError:
            return False
    return False


def _sqlite(path):
    try:
        with open(path, 'rb') as f:
            return f.read(16) == b'SQLite format 3\x00'
    except OSError:
        return False


def _instantanea_sqlite(src, dst):
    """Copia coerente anche con il servizio acceso (API di backup di SQLite), poi integrity_check."""
    a = sqlite3.connect(f'file:{src}?mode=ro', uri=True, timeout=30)
    b = sqlite3.connect(dst)
    try:
        a.backup(b)
        ok = b.execute('PRAGMA integrity_check').fetchone()[0]
        try:
            ev = b.execute('SELECT count(*), max(seq) FROM v3_events').fetchone()
            ultimo = b.execute('SELECT event_hash FROM v3_events ORDER BY seq DESC LIMIT 1').fetchone()
            journal = {'eventi': ev[0], 'ultimo_seq': ev[1], 'ultimo_hash': ultimo[0] if ultimo else None}
        except sqlite3.Error:
            journal = None
    finally:
        a.close()
        b.close()
    return ok, journal


def _inventario(host, tmpdir):
    """Configurazione dei servizi e dei container (puo' contenere segreti: va nell'archivio delle credenziali)."""
    inv = {}
    r = host.run(['systemctl', 'list-units', '--all', '--no-legend', '--plain', 'superbot*'], check=False)
    inv['unita'] = r.stdout.splitlines()
    inv['file_unita'] = host.run(['systemctl', 'list-unit-files', '--no-legend', 'superbot*'], check=False).stdout
    unita = sorted({l.split()[0] for l in inv['unita'] if l.strip()})
    inv['systemctl_cat'] = {u: host.run(['systemctl', 'cat', u], check=False).stdout for u in unita}
    ids = host.run(['docker', 'ps', '-aq', '--no-trunc'], check=False).stdout.split()
    inv['docker_inspect'] = docker_json(host, 'inspect', *ids) if ids else []
    inv['docker_images'] = host.run(['docker', 'image', 'ls', '--no-trunc', '--digests'], check=False).stdout
    inv['docker_volumes'] = host.run(['docker', 'volume', 'ls'], check=False).stdout
    p = Path(tmpdir) / 'inventario-servizi.json'
    p.write_text(json.dumps(inv, indent=1, ensure_ascii=False, default=str))
    montaggi = set()
    for c in inv['docker_inspect'] or []:
        if c.get('Name', '').lstrip('/').startswith('superbot-evx'):
            continue
        for m in c.get('Mounts', []):
            s = m.get('Source') or ''
            if s.startswith(('/opt/', '/root/', '/var/lib/docker/volumes/', '/srv/', '/home/')):
                montaggi.add(s)
    return p, sorted(montaggi)


def backup_storico(host, reg, *, dest=None):
    ts = adesso()
    out = Path(dest) if dest else host.p(f'/root/superbot-archivio-storico/{ts}')
    if out.exists():
        raise Errore(f'{out} esiste gia\'')
    out.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(out.parent, 0o700)
    out.mkdir(mode=0o700)
    tmp = Path(tempfile.mkdtemp(prefix='.lavoro-', dir=out))
    inv, montaggi = _inventario(host, tmp)
    sorgenti = sorgenti_backup(host)
    coperti = tuple(s.rstrip('/') + '/' for s in sorgenti)
    for m in montaggi:
        if not (m + '/').startswith(coperti) and host.p(m).exists():
            sorgenti.append(m)
    # stima dello spazio (caso peggiore: nessuna compressione)
    voci, esclusi, totale = [], [], 0
    for s in sorgenti:
        base = host.p(s)
        if base.is_symlink() or base.is_file():
            voci.append(base)
            continue
        for d, dirs, files in os.walk(base, onerror=_non_leggibile):
            for x in list(dirs):
                pd = Path(d) / x
                if x in ESCLUSI_NOMI:
                    esclusi.append(str(pd))
                    dirs.remove(x)
                elif pd.is_symlink():
                    voci.append(pd)
                    dirs.remove(x)
            voci.append(Path(d))
            voci.extend(Path(d) / f for f in files)
    for v in voci:
        try:
            st = v.lstat()
            if stat.S_ISREG(st.st_mode):
                totale += st.st_size
        except OSError:
            pass
    libero = host.libero_mib(out)
    reg.log('backup', 'stima', sorgenti=len(sorgenti), voci=len(voci), mib=totale >> 20, libero_mib=libero)
    if libero - (totale >> 20) < MIN_DISCO_DOPO_MIB:
        shutil.rmtree(out)
        raise Errore(f'spazio insufficiente: servono {totale >> 20} MiB e ne devono restare {MIN_DISCO_DOPO_MIB} '
                     f'(liberi {libero}). Indicare --destinazione su un disco esterno.')
    arch = {'storico': tarfile.open(out / 'storico.tar.gz', 'w:gz', compresslevel=6),
            'credenziali': tarfile.open(out / 'credenziali.tar.gz', 'w:gz', compresslevel=6)}
    os.chmod(out / 'credenziali.tar.gz', 0o600)
    os.chmod(out / 'storico.tar.gz', 0o600)
    voci_man, saltati, n = [], [], 0
    radice = str(host.root).rstrip('/')

    def aggiungi(archivio, path, arcname, extra=None):
        ti = arch[archivio].gettarinfo(str(path), arcname)
        e = {'path': '/' + arcname, 'archivio': archivio, 'mode': ti.mode, 'uid': ti.uid, 'gid': ti.gid,
             'mtime': int(ti.mtime)}
        if ti.isreg():
            e.update(tipo='file', size=ti.size, sha256=sha256_file(path))
            with open(path, 'rb') as f:
                arch[archivio].addfile(ti, f)
        elif ti.issym():
            e.update(tipo='symlink', target=ti.linkname)
            arch[archivio].addfile(ti)
        elif ti.isdir():
            e.update(tipo='dir')
            arch[archivio].addfile(ti)
        else:
            saltati.append(arcname)
            return
        if extra:
            e.update(extra)
        voci_man.append(e)

    try:
        for v in voci:
            rel = str(v)[len(radice):].lstrip('/') if radice else str(v).lstrip('/')
            try:
                st = v.lstat()
            except OSError:
                saltati.append(rel)
                continue
            if stat.S_ISREG(st.st_mode) and v.name.endswith(('-wal', '-shm', '-journal')) and \
                    _sqlite(v.with_name(re.sub(r'-(wal|shm|journal)$', '', v.name))):
                saltati.append(rel + ' (contenuto incluso nell\'istantanea SQLite)')
                continue
            dove = 'credenziali' if stat.S_ISREG(st.st_mode) and _segreto(rel, v, st.st_size) else 'storico'
            if stat.S_ISDIR(st.st_mode) and SEGRETI_DIR.search(rel + '/'):
                dove = 'credenziali'
            if stat.S_ISREG(st.st_mode) and _sqlite(v):
                snap = tmp / f'db-{n}'
                n += 1
                ok, journal = _instantanea_sqlite(v, snap)
                if ok != 'ok':
                    raise Errore(f'{v}: integrity_check {ok}')
                os.chmod(snap, stat.S_IMODE(st.st_mode))
                host.chown(snap, st.st_uid, st.st_gid)
                os.utime(snap, (st.st_atime, st.st_mtime))
                aggiungi(dove, snap, rel, {'sqlite': {'integrity': ok, 'journal': journal}})
                snap.unlink()
                continue
            aggiungi(dove, v, rel)
        aggiungi('credenziali', inv, 'superbot-transizione/inventario-servizi.json')
    finally:
        for a in arch.values():
            a.close()
        shutil.rmtree(tmp, ignore_errors=True)
    man = {'schema': SCHEMA + '-backup', 'creato_utc': ts, 'sorgenti': sorgenti, 'esclusi_ricostruibili': esclusi,
           'saltati': saltati, 'voci': voci_man,
           'totali': {k: sum(1 for e in voci_man if e['archivio'] == k) for k in arch}}
    (out / 'MANIFEST.json').write_text(json.dumps(man, indent=1, ensure_ascii=False))
    os.chmod(out / 'MANIFEST.json', 0o600)
    (out / 'RIPRISTINO.txt').write_text(
        'Ripristino (in una cartella NUOVA, mai sopra i dati esistenti):\n'
        f'  sudo /usr/bin/python3 -I transizione.py ripristina {out} /root/superbot-ripristino-PROVA\n'
        'storico.tar.gz: dati, codice, configurazioni.  credenziali.tar.gz: segreti e inventario dei servizi\n'
        '(non copiarlo su GitHub; tenerlo solo su supporti privati).\n')
    reg.log('backup', 'scritto', dir=str(out), voci=len(voci_man), totali=man['totali'])
    esito = verifica_backup(host, reg, out)
    if not esito['ok']:
        raise Errore(f'backup NON verificato: {esito["errori"][:5]}')
    _sha256sums(out)
    reg.salva(backup=str(out), backup_verificato_utc=adesso())
    return out


def _sha256sums(out):
    righe = [f'{sha256_file(out / n)}  {n}' for n in ('MANIFEST.json', 'storico.tar.gz', 'credenziali.tar.gz',
                                                      'RIPRISTINO.txt', 'VERIFICATO.json')]
    (out / 'SHA256SUMS').write_text('\n'.join(righe) + '\n')
    os.chmod(out / 'SHA256SUMS', 0o600)


def verifica_backup(host, reg, out):
    """Rilegge OGNI membro degli archivi e lo confronta con il manifesto; i database vengono estratti e controllati."""
    out = Path(out)
    man = json.loads((out / 'MANIFEST.json').read_text())
    attese = {(e['archivio'], e['path'].lstrip('/')): e for e in man['voci']}
    viste, errori = set(), []
    for archivio in ('storico', 'credenziali'):
        with tarfile.open(out / f'{archivio}.tar.gz', 'r:gz') as t:
            for ti in t:
                k = (archivio, ti.name)
                e = attese.get(k)
                if e is None:
                    errori.append(f'membro non nel manifesto: {archivio}:{ti.name}')
                    continue
                viste.add(k)
                if e['tipo'] == 'file':
                    f = t.extractfile(ti)
                    h = hashlib.sha256()
                    if e.get('sqlite'):
                        with tempfile.NamedTemporaryFile(dir=out, prefix='.v-') as tmpf:
                            for b in iter(lambda: f.read(1 << 20), b''):
                                h.update(b)
                                tmpf.write(b)
                            tmpf.flush()
                            db = sqlite3.connect(f'file:{tmpf.name}?mode=ro', uri=True)
                            try:
                                if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                                    errori.append(f'database corrotto: {ti.name}')
                            finally:
                                db.close()
                    else:
                        for b in iter(lambda: f.read(1 << 20), b''):
                            h.update(b)
                    if h.hexdigest() != e['sha256'] or ti.size != e['size']:
                        errori.append(f'impronta diversa: {ti.name}')
                elif e['tipo'] == 'symlink' and ti.linkname != e['target']:
                    errori.append(f'link diverso: {ti.name}')
    mancanti = set(attese) - viste
    errori += [f'mancante: {a}:{p}' for a, p in sorted(mancanti)[:50]]
    esito = {'ok': not errori, 'verificato_utc': adesso(), 'voci': len(attese), 'errori': errori[:200]}
    (out / 'VERIFICATO.json').write_text(json.dumps(esito, indent=1, ensure_ascii=False))
    os.chmod(out / 'VERIFICATO.json', 0o600)
    reg.log('backup', 'verifica', ok=esito['ok'], voci=esito['voci'], errori=len(errori))
    return esito


def ripristina(host, reg, out, dest):
    out, dest = Path(out), Path(dest)
    if dest.exists():
        raise Errore(f'{dest} esiste: il ripristino scrive solo in una cartella nuova')
    v = verifica_backup(host, reg, out)
    if not v['ok']:
        raise Errore('backup non integro: ripristino rifiutato')
    dest.mkdir(mode=0o700, parents=True)
    base = os.path.realpath(dest)

    def filtro(ti, _path):
        if ti.name.startswith('/') or '..' in Path(ti.name).parts:
            raise Errore(f'membro con percorso non sicuro: {ti.name}')
        if not (ti.isreg() or ti.isdir() or ti.issym()):
            return None
        padre = os.path.realpath(os.path.join(base, os.path.dirname(ti.name)))
        if padre != base and not padre.startswith(base + os.sep):
            raise Errore(f'membro che uscirebbe dalla destinazione: {ti.name}')
        return ti

    for archivio in ('storico', 'credenziali'):
        with tarfile.open(out / f'{archivio}.tar.gz', 'r:gz') as t:
            t.extractall(dest, numeric_owner=True, filter=filtro)
    man = json.loads((out / 'MANIFEST.json').read_text())
    errori = [e['path'] for e in man['voci'] if e['tipo'] == 'file'
              and sha256_file(dest / e['path'].lstrip('/')) != e['sha256']]
    reg.log('ripristino', 'eseguito', dest=str(dest), errori=len(errori))
    if errori:
        raise Errore(f'ripristino con {len(errori)} file diversi: {errori[:5]}')
    return dest


# ---------------------------------------------------------------- COPIA ESTERNA CIFRATA
def _age_cifra(src, dst, destinatari):
    args = ['age']
    for r in destinatari:
        args += ['-r', r]
    r = subprocess.run(args + ['-o', str(dst), str(src)], capture_output=True, timeout=7200)
    if r.returncode:
        raise Errore('cifratura age fallita: ' + r.stderr.decode(errors='replace')[-300:])
    os.chmod(dst, 0o600)
    with open(dst, 'rb') as f:
        if f.read(22) != b'age-encryption.org/v1\n':
            raise Errore(f'{dst}: formato age inatteso')


def _age_sha_in_chiaro(path, chiave):
    """Decifra in streaming con la chiave di prova e restituisce lo sha256 del contenuto in chiaro."""
    pr = subprocess.Popen(['age', '-d', '-i', str(chiave), str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    h = hashlib.sha256()
    for b in iter(lambda: pr.stdout.read(1 << 20), b''):
        h.update(b)
    err = pr.stderr.read()
    if pr.wait() != 0:
        raise Errore('decifratura di prova fallita: ' + err.decode(errors='replace')[-300:])
    return h.hexdigest()


def _git_esterno(host, cfg, cwd, *args):
    env = {'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1', 'HOME': '/nonexistent',
           'LC_ALL': 'C'}
    if cfg.get('ssh_key'):
        env['GIT_SSH_COMMAND'] = (f"ssh -i {cfg['ssh_key']} -o IdentitiesOnly=yes -o BatchMode=yes "
                                  f"-o StrictHostKeyChecking=yes -o UserKnownHostsFile={cfg['known_hosts']}")
    return host.run(['git', '-C', str(cwd), *args], env=env, timeout=7200).stdout.strip()


def copia_esterna(host, reg, *, invia=True):
    """Copia del backup storico fuori dalla VPS, cifrata con age verso le chiavi pubbliche del proprietario.

    La decifratura viene provata davvero con una chiave effimera aggiunta come secondo destinatario e poi distrutta.
    Su GitHub (repository privato dei backup, ramo dedicato, mai forzato) va SOLO lo storico cifrato:
    l'archivio delle credenziali resta sulla VPS, cifrato, da scaricare a mano.
    """
    s = reg.stato()
    b = Path(s.get('backup') or '/nonexistent')
    if not (b / 'VERIFICATO.json').is_file():
        raise Errore('manca il backup storico verificato')
    if not verifica_backup(host, reg, b)['ok']:
        raise Errore('il backup storico non si verifica piu\': copia esterna rifiutata')
    cfg = json.loads(host.p(OFFSITE_CFG).read_text())
    dest_ = [l.strip() for l in host.p(cfg['recipient_file']).read_text().splitlines()
             if re.fullmatch(r'age1[0-9a-z]{58}', l.strip())]
    if not dest_:
        raise Errore('nessuna chiave pubblica age del proprietario')
    est = b / 'esterna'
    if est.exists():
        raise Errore(f'{est} esiste gia\'')
    nomi = ('storico.tar.gz', 'credenziali.tar.gz', 'MANIFEST.json')
    serve = sum((b / n).stat().st_size for n in nomi) >> 20
    if host.libero_mib(b) - serve < MIN_DISCO_DOPO_MIB:
        raise Errore(f'spazio insufficiente per la copia cifrata ({serve} MiB)')
    est.mkdir(mode=0o700)
    chiave = est / '.chiave-di-prova'
    try:
        r = subprocess.run(['age-keygen', '-o', str(chiave)], capture_output=True, text=True)
        if r.returncode:
            raise Errore('age-keygen fallito')
        prova = subprocess.run(['age-keygen', '-y', str(chiave)], capture_output=True, text=True).stdout.strip()
        for n in nomi:
            _age_cifra(b / n, est / (n + '.age'), dest_ + [prova])
            if _age_sha_in_chiaro(est / (n + '.age'), chiave) != sha256_file(b / n):
                raise Errore(f'{n}: la decifratura di prova non restituisce il file originale')
    finally:
        if chiave.exists():
            chiave.write_bytes(b'\0' * chiave.stat().st_size)
            chiave.unlink()
    reg.log('copia-esterna', 'cifrata e decifrata di prova', destinatari=len(dest_))
    # parti per GitHub (solo lo storico e il manifesto)
    invio = est / 'per-github'
    invio.mkdir(mode=0o700)
    with open(est / 'storico.tar.gz.age', 'rb') as f:
        for i, blocco in enumerate(iter(lambda: f.read(PARTE_BYTES), b''), 1):
            (invio / f'storico.tar.gz.age.part{i:03d}').write_bytes(blocco)
    shutil.copy2(est / 'MANIFEST.json.age', invio / 'MANIFEST.json.age')
    righe = [f'{sha256_file(x)}  {x.name}' for x in sorted(invio.iterdir())]
    righe.append(f'{sha256_file(est / "storico.tar.gz.age")}  storico.tar.gz.age (ricomposto: cat storico.tar.gz.age.part* )')
    (invio / 'SHA256SUMS').write_text('\n'.join(righe) + '\n')
    (invio / 'LEGGIMI.txt').write_text(
        'Backup storico dei vecchi motori SuperBot (Brain, Falco, Toro, Arena), cifrato con age.\n'
        'Ripristino: cat storico.tar.gz.age.part* > storico.tar.gz.age && sha256sum -c SHA256SUMS\n'
        '            age -d -i <tua chiave privata> -o storico.tar.gz storico.tar.gz.age\n'
        'L\'archivio delle credenziali NON e\' qui: resta sulla VPS, cifrato, da scaricare a mano.\n')
    mib = sum(x.stat().st_size for x in invio.iterdir()) >> 20
    esito = {'dir': str(est), 'mib': mib, 'inviata': False, 'ramo': RAMO_ESTERNO}
    if invia and mib > MAX_INVIO_MIB:
        reg.log('copia-esterna', f'{mib} MiB: oltre il limite di un push GitHub, resta da scaricare', dir=str(est))
    elif invia:
        lav = host.p('/var/lib/superbot-transizione-git')
        if lav.exists():
            shutil.rmtree(lav)   # solo la nostra copia di lavoro, ricreata ogni volta
        lav.mkdir(mode=0o700, parents=True)
        if _git_esterno(host, cfg, lav, 'ls-remote', '--heads', cfg['remote'], f'refs/heads/{RAMO_ESTERNO}'):
            raise Errore(f'il ramo {RAMO_ESTERNO} esiste gia\' sul repository dei backup: non lo sovrascrivo')
        _git_esterno(host, cfg, lav, 'init', '-q')
        _git_esterno(host, cfg, lav, 'checkout', '-q', '--orphan', RAMO_ESTERNO)
        cart = lav / 'storico-vecchi-motori' / b.name
        shutil.copytree(invio, cart)
        _git_esterno(host, cfg, lav, 'add', '-A')
        _git_esterno(host, cfg, lav, '-c', 'user.name=SuperBot transizione', '-c', 'user.email=backup@superbot.invalid',
                     '-c', 'commit.gpgsign=false', 'commit', '-q', '-m', f'backup storico cifrato {b.name}')
        _git_esterno(host, cfg, lav, '-c', 'core.compression=0', '-c', 'pack.threads=1', 'push', '-q', cfg['remote'],
                     f'HEAD:refs/heads/{RAMO_ESTERNO}')
        verifica_dir = lav.parent / '.superbot-transizione-verifica'
        if verifica_dir.exists():
            shutil.rmtree(verifica_dir)
        _git_esterno(host, cfg, lav.parent, 'clone', '-q', '--depth', '1', '--single-branch', '--branch', RAMO_ESTERNO,
                     cfg['remote'], str(verifica_dir))
        try:
            for x in invio.iterdir():
                if sha256_file(verifica_dir / 'storico-vecchi-motori' / b.name / x.name) != sha256_file(x):
                    raise Errore(f'copia remota diversa: {x.name}')
        finally:
            shutil.rmtree(verifica_dir, ignore_errors=True)
            shutil.rmtree(lav, ignore_errors=True)
        esito['inviata'] = True
        reg.log('copia-esterna', 'inviata e riletta dal repository privato', ramo=RAMO_ESTERNO, mib=mib)
    reg.salva(copia_esterna=esito)
    return esito


# ---------------------------------------------------------------- DISMISSIONE
def _dropin(host, unit):
    return host.p(f'/etc/systemd/system/{unit}.d/{DROPIN}')


def dismetti(host, reg):
    s = reg.stato()
    b = s.get('backup')
    if not b or not (Path(b) / 'VERIFICATO.json').is_file() or \
            not json.loads((Path(b) / 'VERIFICATO.json').read_text()).get('ok'):
        raise Errore('manca un backup storico verificato: eseguire prima `backup`')
    problemi, _, _ = posizioni_vecchie(host)
    if problemi:
        raise Errore('posizioni aperte o chiusure pendenti: ' + '; '.join(problemi[:5]))
    ram_prima = host.meminfo_mib()
    prima = {u: show(host, u, 'ActiveState').get('ActiveState') for u in VECCHI if unita_presente(host, u)}
    reg.salva(unita_prima=prima)
    # 1) blocco del riavvio (drop-in con condizione mai vera), prima dell'arresto: nessuna finestra di ripartenza
    for u in prima:
        f = _dropin(host, u)
        f.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
        f.write_text(f'{MARCATORE}\n# Motore dismesso: Evolution X Fusion e\' l\'unico bot operativo. Dati e codice '
                     'conservati.\n# Riattivazione: sudo /usr/bin/python3 -I transizione.py ripristina-vecchi\n'
                     f'[Unit]\nConditionPathExists={CONDIZIONE}\n')
        os.chmod(f, 0o644)
    host.run(['systemctl', 'daemon-reload'])
    reg.log('dismissione', 'riavvio bloccato', unita=sorted(prima))
    # 2) arresto: prima i runner (nessuna nuova decisione), poi le uscite, poi bridge e relay
    for u in VECCHI:
        if prima.get(u) in ('active', 'activating', 'reloading', 'deactivating'):
            host.run(['systemctl', 'stop', u], timeout=180)
    rimasti = [u for u in prima if show(host, u, 'ActiveState').get('ActiveState') not in ('inactive', 'failed')]
    if rimasti:
        raise Errore(f'unita\' ancora attive: {rimasti}')
    reg.log('dismissione', 'vecchi motori fermati', unita=[u for u, a in prima.items() if a == 'active'])
    # 3) anteprime: niente riavvio automatico, poi stop (mai rm)
    ant = anteprime(host)
    reg.salva(anteprime=ant)
    for a in ant:
        host.run(['docker', 'update', '--restart=no', a['id']])
        host.run(['docker', 'stop', '-t', '20', a['id']])
    reg.log('dismissione', 'anteprime fermate', anteprime=[a['nome'] for a in ant])
    # 4) i journal non sono cambiati dopo il backup? Altrimenti istantanea aggiuntiva verificata
    man = json.loads((Path(b) / 'MANIFEST.json').read_text())
    agg = []
    for e in man['voci']:
        jr = (e.get('sqlite') or {}).get('journal')
        if not jr:
            continue
        p = host.p(e['path'])
        try:
            db = sqlite3.connect(f'file:{p}?mode=ro', uri=True)
            n = db.execute('SELECT count(*) FROM v3_events').fetchone()[0]
            db.close()
        except sqlite3.Error:
            n = None
        if n != jr['eventi']:
            agg.append(e['path'])
    if agg:
        dest = Path(b) / f'aggiunta-post-arresto-{adesso()}'
        dest.mkdir(mode=0o700)
        for pth in agg:
            ok, jr = _instantanea_sqlite(host.p(pth), dest / (pth.strip('/').replace('/', '__')))
            if ok != 'ok':
                raise Errore(f'{pth}: integrity_check {ok} nell\'aggiunta')
        reg.log('dismissione', 'journal cambiati dopo il backup: istantanea aggiuntiva', file=agg, dir=str(dest))
    web = docker_json(host, 'inspect', WEB_CONTAINER)
    if not (web and web[0]['State'].get('Running')):
        raise Errore('il container web dell\'app non risulta attivo')
    host.sleep(5)
    ram_dopo = host.meminfo_mib()
    reg.salva(dismissione_utc=adesso(), ram_prima_mib=ram_prima, ram_dopo_mib=ram_dopo)
    reg.log('dismissione', 'completata', ram_prima_mib=ram_prima, ram_dopo_mib=ram_dopo)
    return ram_dopo


def ripristina_vecchi(host, reg):
    s = reg.stato()
    prima = s.get('unita_prima') or {}
    for u in prima:
        f = _dropin(host, u)
        if f.is_file() and f.read_text().startswith(MARCATORE):
            f.unlink()
            try:
                f.parent.rmdir()
            except OSError:
                pass
    host.run(['systemctl', 'daemon-reload'])
    ordine = [u for u in VECCHI_USCITE + VECCHI_ALTRI + VECCHI_RUNNER if prima.get(u) == 'active']
    for u in ordine:   # prima le uscite: nessun runner senza il suo servizio d'uscita
        host.run(['systemctl', 'start', u], timeout=180)
    for a in s.get('anteprime') or []:
        host.run(['docker', 'start', a['id']], check=False)
        if a.get('restart'):
            host.run(['docker', 'update', f'--restart={a["restart"]}', a['id']], check=False)
    reg.salva(ripristino_vecchi_utc=adesso())
    reg.log('ripristino-vecchi', 'eseguito (le pause dei vecchi motori sono rimaste al loro posto)', unita=ordine)


# ---------------------------------------------------------------- CORREZIONI EVX
def _git(host, cwd, *args, env=None):
    e = {'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1', 'HOME': '/nonexistent',
         'LC_ALL': 'C', **(env or {})}
    return host.run(['git', '-C', str(cwd), *args], env=e).stdout.strip()


def _hash_stage(src, files):
    d = hashlib.sha256()
    for f in sorted(files):
        d.update(f.encode() + b'\0' + hashlib.sha256((Path(src) / f).read_bytes()).digest())
    return 'superbot-evx-stage-' + d.hexdigest()[:16]


def prepara_sorgente(host, reg, attesi=ATTESI):
    base, nuova = host.p(attesi['sorgente_base']), host.p(attesi['sorgente_nuova'])
    if _git(host, base, 'rev-parse', 'HEAD') != attesi['commit_base']:
        raise Errore(f'{base}: HEAD diverso da {attesi["commit_base"]}')
    if _git(host, base, 'status', '--porcelain', '--untracked-files=no'):
        raise Errore(f'{base}: modifiche locali non registrate')
    if _git(host, base, 'rev-parse', 'HEAD^{tree}') != attesi['albero_base']:
        raise Errore(f'{base}: albero diverso da quello del laboratorio: la patch non e\' stata provata su questo codice')
    if nuova.exists():
        if _git(host, nuova, 'rev-parse', 'HEAD') != attesi['commit_nuovo'] or \
                _git(host, nuova, 'status', '--porcelain', '--untracked-files=no'):
            raise Errore(f'{nuova} esiste ma non e\' il rilascio atteso')
        reg.log('evx', 'sorgente gia\' pronta', dir=str(nuova))
    else:
        with _umask(UMASK_EVX):
            host.run(['git', 'clone', '-q', '--no-hardlinks', '--no-checkout', str(base), str(nuova)],
                     env={'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1'})
        os.chmod(nuova, 0o700)
        _git(host, nuova, 'checkout', '-q', '--detach', attesi['commit_base'])
        patch = str(HERE / attesi.get('patch', 'evx/evx-sorgente-20261129.patch'))
        _git(host, nuova, 'apply', '--index', '--check', patch)
        _git(host, nuova, 'apply', '--index', patch)
        albero = _git(host, nuova, 'write-tree')
        if albero != attesi['albero_nuovo']:
            raise Errore(f'albero corretto {albero} diverso da quello atteso {attesi["albero_nuovo"]}')
        ident = {'GIT_AUTHOR_NAME': 'Claude Code', 'GIT_AUTHOR_EMAIL': 'noreply@anthropic.com',
                 'GIT_COMMITTER_NAME': 'Claude Code', 'GIT_COMMITTER_EMAIL': 'noreply@anthropic.com',
                 'GIT_AUTHOR_DATE': attesi['data_commit'], 'GIT_COMMITTER_DATE': attesi['data_commit']}
        commit = _git(host, nuova, 'commit-tree', albero, '-p', attesi['commit_base'], '-F',
                      str(HERE / attesi.get('messaggio', 'evx/messaggio-commit.txt')), env=ident)
        if commit != attesi['commit_nuovo']:
            raise Errore(f'commit {commit} diverso da quello atteso {attesi["commit_nuovo"]}')
        _git(host, nuova, 'update-ref', '--no-deref', 'HEAD', commit)
        _git(host, nuova, 'reset', '-q', '--hard', commit)
        reg.log('evx', 'sorgente corretta creata', dir=str(nuova), commit=commit)
    files = _git(host, nuova, 'ls-files').splitlines()
    if _hash_stage(nuova, files) != attesi['stage_nuovo']:
        raise Errore('impronta del contenuto diversa dallo stage atteso')
    return nuova


def allinea_permessi_sorgente(host, nuova):
    """L'installer copia i permessi dei FILE della sorgente (shutil.copy2): si allineano a quelli registrati da git
    (644/755), anche per la sorgente creata dalla prima esecuzione con l'umask 077 (file 0600). Le cartelle dello
    stage invece nascono dall'umask dell'installer (UMASK_EVX)."""
    modi = permessi_attesi(host, nuova)
    for rel, m in modi.items():
        os.chmod(nuova / rel, m)
    return modi


def permessi_attesi(host, src):
    """{file tracciato: permessi} dai modi registrati da git: 100755 -> 0755, il resto 0644."""
    modi = {}
    for riga in _git(host, src, 'ls-files', '-s').splitlines():
        info, rel = riga.split('\t', 1)
        tipo = info.split()[0]
        if tipo not in ('100644', '100755'):
            raise Errore(f'tipo di file inatteso nella sorgente EVX: {tipo} {rel}')
        modi[rel] = 0o755 if tipo == '100755' else 0o644
    return modi


def problemi_permessi_stage(stage, modi):
    """Cartelle 0755 e file con i permessi di git: e' cosi' che i servizi EVX (utenti non root) leggono il codice."""
    stage = Path(stage)
    pb = []
    if not stage.is_dir() or stage.is_symlink():
        return [f'{stage}: stage assente']
    cartelle = {stage}
    for rel in modi:
        cartelle.update(p for p in (stage / rel).parents if p == stage or stage in p.parents)
    for d in sorted(cartelle):
        st = d.lstat()
        if not stat.S_ISDIR(st.st_mode) or stat.S_IMODE(st.st_mode) != 0o755:
            pb.append(f'{d}: {oct(stat.S_IMODE(st.st_mode))} invece di 0o755')
    for rel, m in sorted(modi.items()):
        p = stage / rel
        try:
            st = p.lstat()
        except OSError:
            pb.append(f'{p}: mancante')
            continue
        if not stat.S_ISREG(st.st_mode) or stat.S_IMODE(st.st_mode) != m:
            pb.append(f'{p}: {oct(stat.S_IMODE(st.st_mode))} invece di {oct(m)}')
    return pb


ACCESSO = ('import json,os,sys\n'
           'r=sys.argv[1];no=[]\n'
           'for d,ds,fs in os.walk(r,onerror=lambda e:no.append(str(e.filename))):\n'
           '    ds[:]=[x for x in ds if x!="__pycache__"]\n'      # cache non tracciate: illeggibili = ignorate da Python
           '    if not os.access(d,os.R_OK|os.X_OK):no.append(d)\n'
           '    no+=[os.path.join(d,f) for f in fs if not os.access(os.path.join(d,f),os.R_OK)]\n'
           'print(json.dumps({"non_leggibili":len(no),"esempi":no[:5]}))\n')


def utenti_evx(host):
    """Gli utenti con cui girano i servizi EVX, letti dalle unita' installate (root escluso)."""
    utenti = set()
    for f in sorted(host.p('/etc/systemd/system').glob('superbot-evx*.service')):
        for riga in f.read_text().splitlines():
            if riga.startswith('User='):
                utenti.add(riga[5:].strip())
    utenti.discard('root')
    if not utenti:
        raise Errore('utenti dei servizi EVX non trovati nelle unita\' systemd')
    return sorted(utenti)


def accesso_utenti(host, stage, utenti):
    """Prova vera, con l'identita' di ogni servizio: ogni cartella attraversabile e ogni file leggibile."""
    pb = []
    for u in utenti:
        r = host.run(['/usr/sbin/runuser', '-u', u, '--', '/usr/bin/python3', '-I', '-c', ACCESSO, str(stage)],
                     check=False, timeout=180)
        try:
            d = json.loads(r.stdout)
        except ValueError:
            d = {'non_leggibili': -1, 'esempi': [(r.stderr or '').strip()[-200:]]}
        if r.returncode or d.get('non_leggibili'):
            pb.append(f'{u}: {d.get("non_leggibili")} percorsi non accessibili, es. {d.get("esempi")}')
    return pb


def scarta_stage_difettoso(host, reg, attesi, modi):
    """Lo stage della prova fallita (0700) verrebbe riusato dall'installer: si mette da parte, senza cancellarlo."""
    stage = host.p(f'/opt/{attesi["stage_nuovo"]}')
    if not stage.exists():
        return None
    if Path(os.readlink(host.p('/opt/superbot-evx-current'))).name == attesi['stage_nuovo']:
        raise Errore('lo stage nuovo e\' gia\' quello corrente: usare rollback-evx prima di riprendere')
    pb = problemi_permessi_stage(stage, modi)
    if not pb and _hash_stage(stage, modi) == attesi['stage_nuovo']:
        return None
    dst = host.p(SCARTATI) / f'{stage.name}-{adesso()}'
    dst.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.rename(stage, dst)          # stesso disco: spostamento atomico, nessuna copia ne' cancellazione
    s = reg.stato().get('stage_scartati') or []
    reg.salva(stage_scartati=s + [str(dst)])
    reg.log('evx', 'stage difettoso messo da parte (non cancellato)', da=str(stage), a=str(dst),
            problemi=len(pb), esempi=pb[:3])
    return dst


def diagnosi_unita(host, unit):
    d = show(host, unit, 'Result', 'ExecMainCode', 'ExecMainStatus', 'ActiveState')
    try:
        codice = int(d.get('ExecMainStatus') or 0)
    except ValueError:
        codice = None
    d['significato'] = CODICI_USCITA.get(codice, '')
    return d


def riavvia(host, unit, timeout):
    r = host.run(['systemctl', 'restart', unit], check=False, timeout=timeout)
    if r.returncode:
        raise Errore(f'systemctl restart {unit} -> rc {r.returncode}; diagnosi systemd: '
                     f'{json.dumps(diagnosi_unita(host, unit), ensure_ascii=False)}')


def _confronta_unita(host, nuova):
    """Le unita' che l'installer scriverebbe devono coincidere byte per byte con quelle installate."""
    with tempfile.TemporaryDirectory() as tmp:
        code = ('import sys,json;from pathlib import Path;sys.path[:0]=[sys.argv[1]+"/evolution-x/install"];'
                'import evx_install as ei;'
                'creds=sorted(p.name[:-5] for p in Path("/etc/superbot-evolution-x/credstore").glob("*.cred"));'
                'ei.render(stage=str(ei.CURRENT),python=str(ei.VENV/"bin"/"python"),out=Path(sys.argv[2]),'
                'credentials=creds,fcpython=str(ei.FCVENV/"bin"/"python"))')
        host.run(['/usr/bin/python3', '-I', '-c', code, str(nuova), tmp])
        diverse = []
        for d, _, files in os.walk(tmp):
            for f in files:
                rel = os.path.relpath(Path(d) / f, tmp)
                inst = host.p(f'/etc/systemd/system/{rel}')
                if not inst.is_file() or inst.read_bytes() != (Path(d) / f).read_bytes():
                    diverse.append(rel)
        return diverse


def prova_chiusura_senza_chiave(host):
    """POST /close SENZA chiave del connettore: deve essere rifiutata per `close_key`, prima del token.
    Nessun effetto possibile: token e posizione sono inventati, e il rifiuto avviene prima di leggerli."""
    corpo = b'token=prova-transizione&position_id=prova-transizione&confirm=yes'
    raw = (b'POST /close HTTP/1.0\r\nHost: localhost\r\nContent-Type: application/x-www-form-urlencoded\r\n'
           b'Content-Length: %d\r\n\r\n' % len(corpo)) + corpo
    try:
        r = host.http_unix(host.p(DASHBOARD_SOCK), raw)
    except OSError as exc:
        raise Errore(f'dashboard non raggiungibile per la prova di chiusura: {exc}')
    return r.split(b'\r\n', 1)[0].split(b' ')[1:2] == [b'409'] and b'close_key' in r


def scrivi_chiave(host, reg, contenuto):
    f = host.p(CHIAVE_CHIUSURA)
    tmp = f.with_name('.' + f.name + '.nuovo')
    tmp.write_text(contenuto)
    os.chmod(tmp, 0o644)
    host.chown(tmp, 0, 0)
    os.replace(tmp, f)
    reg.salva(chiave_scritta=True)


def installa_chiave(host, reg, impronta):
    """Dopo il collaudo del connettore V2.1: chiusure manuali consentite SOLO con la sua chiave."""
    if not re.fullmatch(r'[0-9a-f]{64}', impronta or ''):
        raise Errore('impronta della chiave di chiusura non valida (64 caratteri esadecimali minuscoli)')
    if Path(os.readlink(host.p('/opt/superbot-evx-current'))).name not in (ATTESI['stage_nuovo'],
                                                                           ATTESI_PACING['stage_nuovo']):
        raise Errore('prima vanno installate le correzioni EVX (comando `evx` o `tutto`)')
    scrivi_chiave(host, reg, impronta + '\n')
    host.run(['systemctl', 'restart', 'superbot-evx-dashboard-web.service'], timeout=120)
    if not _attendi(host, lambda: show(host, 'superbot-evx-dashboard-web.service', 'ActiveState')
                    .get('ActiveState') == 'active' and host.p(DASHBOARD_SOCK).exists(), 60):
        raise Errore('dashboard non ripartita')
    if not prova_chiusura_senza_chiave(host):
        raise Errore('una chiusura senza chiave NON e\' stata rifiutata: verificare subito')
    reg.log('chiave', 'chiave del connettore installata; chiusura senza chiave rifiutata (prova dal vivo)')


def _attendi(host, cond, secondi, passo=3):
    fine = host.orologio() + secondi
    while True:
        if cond():
            return True
        if host.orologio() >= fine:
            return False
        host.sleep(passo)


def _ordine_riavvii(unita):
    """Servizi da riavviare nell'ordine sicuro: le uscite (se presenti) sempre per prime; solo servizi EVX."""
    unita = tuple(unita)
    if not unita or len(set(unita)) != len(unita) or not set(unita) <= set(EVX_SERVIZI):
        raise Errore(f'elenco di riavvii non valido: {unita}')
    return tuple(sorted(unita, key=EVX_SERVIZI.index))


def installa_evx(host, reg, *, impronta=None, attesi=ATTESI):
    for rel, h in attesi.get('file', FILE_EVX).items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    if impronta is not None and not re.fullmatch(r'[0-9a-f]{64}', impronta):
        raise Errore('impronta della chiave di chiusura non valida (64 caratteri esadecimali minuscoli)')
    st0 = evx_stato(host)
    cond = evx_condizioni(st0)
    if attesi.get('mandato_ammesso'):
        # 01/12: collaudo fermato per la correzione: pausa e budget ritirato, il mandato del proprietario resta
        cond.pop('mandato_non_approvato')
    if not all(cond.values()):
        raise Errore(f'EVX non e\' in pausa/PAPER/budget zero/senza posizioni: {cond}')
    corrente = os.readlink(host.p('/opt/superbot-evx-current'))
    if Path(corrente).name not in (attesi['stage_base'], attesi['stage_nuovo']):
        raise Errore(f'stage EVX corrente inatteso: {corrente}')
    installer_base = host.p(f'/opt/{attesi["stage_base"]}/evolution-x/install/evx_install.py')
    pf = host.run(['/usr/bin/python3', '-I', str(installer_base), 'preflight'], check=False)
    if pf.returncode:
        raise Errore('preflight ufficiale EVX non superato (RAM, disco o sistema): nessuna modifica fatta.\n'
                     + pf.stdout[-1500:])
    reg.log('evx', 'preflight ufficiale superato')
    nuova = prepara_sorgente(host, reg, attesi)
    diverse = _confronta_unita(host, nuova)
    if diverse:
        raise Errore(f'le unita\' systemd cambierebbero ({diverse}): fuori dal perimetro provato, mi fermo')
    modi = allinea_permessi_sorgente(host, nuova)
    utenti = utenti_evx(host)
    scarta_stage_difettoso(host, reg, attesi, modi)
    # backup EVX fresco (strumento ufficiale, online e verificato)
    bk = host.p(f'/root/evx-backups/pre-correzione-{adesso()}')
    r = host.run(['/usr/bin/python3', '-I', str(installer_base), 'backup', '--out', str(bk)])
    try:
        man = json.loads(r.stdout)['manifest']
    except (ValueError, KeyError, TypeError):
        raise Errore('backup EVX: risposta non leggibile')
    # seconda verifica, indipendente: ripristino di prova in una cartella nuova con evx_backup.verify_into
    with tempfile.TemporaryDirectory(dir=host.p('/root/evx-backups')) as tmp:
        code = ('import sys,json;sys.path[:0]=[sys.argv[1]+"/evolution-x",sys.argv[1]];import evx_backup as b;'
                'print(json.dumps(b.verify_into(sys.argv[2],sys.argv[3]),default=str))')
        v = host.run(['/usr/bin/python3', '-I', '-c', code, str(host.p(f'/opt/{attesi["stage_base"]}')), str(bk),
                      str(Path(tmp) / 'prova')])
        try:
            rep_ = json.loads(v.stdout)
        except ValueError:
            raise Errore('verifica del backup EVX non leggibile')
    if rep_.get('journal_events') != man.get('journal_events') or rep_.get('journal_head') != man.get('journal_head'):
        raise Errore('backup EVX: la verifica indipendente non coincide con il manifesto')
    reg.log('evx', 'backup EVX verificato due volte (ripristino di prova)', dir=str(bk),
            eventi=man.get('journal_events'), testa=str(man.get('journal_head'))[:16])
    reg.salva(evx_stage_prima=Path(corrente).name, evx_backup_pre=str(bk))
    # copie degli strumenti di oggi, per il rollback
    prev = host.p(attesi.get('ops_prima', '/root/superbot-transizione/ops-prima'))
    prev.mkdir(mode=0o700, exist_ok=True)
    ops = host.p('/usr/local/sbin/superbot-evx-ops')
    col = host.p('/usr/local/lib/superbot-evx-ops/collector.py')
    for f in (ops, col):
        if not (prev / f.name).exists():
            shutil.copy2(f, prev / f.name)
    chiave = host.p('/etc/superbot-evolution-x/dashboard-close-key.sha256')
    try:
        with _umask(UMASK_EVX):        # l'installer crea le cartelle dello stage con l'umask ereditato
            r = host.run(['/usr/bin/python3', '-I', str(nuova / 'evolution-x/install/evx_install.py'), 'install',
                          '--source', str(nuova)], check=False)
        try:
            ris = json.loads(r.stdout)
        except ValueError:
            ris = {'ok': False, 'stdout': r.stdout[-1500:], 'stderr': r.stderr[-800:]}
        if not ris.get('ok') or ris.get('stage') != attesi['stage_nuovo']:
            raise Errore(f'installazione EVX non riuscita: {json.dumps(ris)[:1500]}')
        reg.log('evx', 'stage installato', stage=ris['stage'], precedente=ris.get('previous'))
        # PRIMA di qualunque riavvio: permessi, contenuto e lettura vera con l'identita' di ogni servizio
        stage = host.p(f'/opt/{attesi["stage_nuovo"]}')
        pb = problemi_permessi_stage(stage, modi)
        if not pb and _hash_stage(stage, modi) != attesi['stage_nuovo']:
            pb = ['contenuto dello stage diverso dalla sorgente verificata']
        pb = pb or accesso_utenti(host, stage, utenti)
        if pb:
            raise Errore(f'stage nuovo non utilizzabile dai servizi EVX ({len(pb)} problemi), nessun riavvio: {pb[:3]}')
        reg.log('evx', 'stage verificato prima dei riavvii: permessi di git, contenuto, lettura come servizi',
                file=len(modi), utenti=utenti)
        for src, dst, mode in ((HERE / attesi.get('collector', 'evx/collector.py'), col, 0o644),
                               (HERE / attesi.get('ops', 'evx/superbot-evx-ops'), ops, 0o755)):
            tmp = dst.with_name('.' + dst.name + '.nuovo')
            shutil.copyfile(src, tmp)
            os.chmod(tmp, mode)
            host.chown(tmp, 0, 0)
            os.replace(tmp, dst)
        reg.log('evx', 'strumento superbot-evx-ops aggiornato')
        # chiusure manuali: con l'impronta, solo dal connettore V2.1; senza, TUTTE rifiutate (file volutamente non
        # valido). Le uscite automatiche non passano dalla dashboard: stop, target e timeout restano attivi.
        if attesi.get('chiave', True):
            scrivi_chiave(host, reg, impronta + '\n' if impronta else BLOCCO_CHIUSURE)
            reg.log('evx', 'chiusure manuali ' + ('consentite solo con la chiave del connettore' if impronta
                                                   else 'BLOCCATE fino all\'installazione della chiave'))
        if attesi.get('riavvia'):
            # 01/12: si riavviano SOLO i servizi i cui file cambiano (import verificati). Le uscite devono essere
            # sane prima; se sono fra questi (E9) ripartono PER PRIME e devono tornare sane prima di ogni altro
            # riavvio, come nell'installazione completa. Observer, intel, forecast, dashboard: mai toccati.
            if show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText') != 'exit_service_healthy':
                raise Errore('servizio delle uscite non sano: nessun riavvio')
            for u in _ordine_riavvii(attesi['riavvia']):
                riavvia(host, u, 180 if u == EVX_SERVIZI[0] else 300)
                if u == EVX_SERVIZI[0] and not _attendi(
                        host, lambda: show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText')
                        == 'exit_service_healthy', 120):
                    raise Errore('servizio delle uscite non sano dopo il riavvio')
        else:
            # riavvio: prima le uscite, verificate sane; poi il resto
            riavvia(host, EVX_SERVIZI[0], 180)
            if not _attendi(host, lambda: show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText')
                            == 'exit_service_healthy', 120):
                raise Errore('servizio delle uscite non sano dopo il riavvio')
            for u in EVX_SERVIZI[1:]:
                riavvia(host, u, 300)
        r = host.run(['/usr/bin/python3', '-I', str(nuova / 'evolution-x/install/evx_install.py'), 'start'],
                     check=False, timeout=400)
        try:
            avvio = json.loads(r.stdout)
        except ValueError:
            avvio = {}
        if not (avvio.get('verified') and avvio.get('mode') == 'paused_zero_budget'):
            raise Errore(f'avvio EVX non verificato: {r.stdout[-1500:]}')
        if not _attendi(host, lambda: host.p(DASHBOARD_SOCK).exists(), 60):
            raise Errore('socket della dashboard assente')
        if not prova_chiusura_senza_chiave(host):
            raise Errore('una chiusura senza chiave NON e\' stata rifiutata')
        reg.log('evx', 'prova dal vivo: chiusura senza chiave rifiutata (close_key), nessun token consumato')
        cam = evx_campioni(host, 10, 6)
        richieste = ('paper', 'pausa', 'budget_ai_zero', 'nessuna_posizione_evx') + \
            (() if attesi.get('mandato_ammesso') else ('mandato_non_approvato',))
        male = [x for x in cam if x['esito'] == 'CRITICO' or not x['uscite_sane'] or x['commit'] != attesi['commit_nuovo']
                or not all(x[k] for k in richieste)]
        if male:
            raise Errore(f'collaudo dopo l\'installazione fallito: {male[:3]}')
        reg.salva(**{attesi.get('registro', 'evx_correzione_utc'): adesso()}, evx_stage=attesi['stage_nuovo'])
        reg.log('evx', 'rilascio installato e collaudato', stage=attesi['stage_nuovo'], campioni=len(cam))
        return cam
    except Exception as exc:
        reg.log('evx', 'ERRORE: rollback automatico', errore=str(exc)[:800])
        rollback_evx(host, reg, attesi=attesi)
        raise


def rollback_evx(host, reg, *, attesi=ATTESI):
    s = reg.stato()
    prima = s.get('evx_stage_prima') or attesi['stage_base']
    installer = host.p(f'/opt/{prima}/evolution-x/install/evx_install.py')
    host.run(['/usr/bin/python3', '-I', str(installer), 'rollback', prima])
    prev = host.p(attesi.get('ops_prima', '/root/superbot-transizione/ops-prima'))
    for nome, dst, mode in (('superbot-evx-ops', host.p('/usr/local/sbin/superbot-evx-ops'), 0o755),
                            ('collector.py', host.p('/usr/local/lib/superbot-evx-ops/collector.py'), 0o644)):
        if (prev / nome).is_file():
            tmp = dst.with_name('.' + dst.name + '.prima')
            shutil.copyfile(prev / nome, tmp)
            os.chmod(tmp, mode)
            os.replace(tmp, dst)
    chiave = host.p('/etc/superbot-evolution-x/dashboard-close-key.sha256')
    if attesi.get('chiave', True) and s.get('chiave_scritta') and chiave.is_file():
        os.replace(chiave, host.p('/root/superbot-transizione') / f'dashboard-close-key.sha256.ritirata-{adesso()}')
    if attesi.get('riavvia'):
        sane = None
        for u in _ordine_riavvii(attesi['riavvia']):
            host.run(['systemctl', 'restart', u], check=False, timeout=300)
            if u == EVX_SERVIZI[0]:              # uscite per prime, verificate sane prima del resto
                sane = _attendi(host, lambda: show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText')
                                == 'exit_service_healthy', 120)
        if sane is None:
            sane = _attendi(host, lambda: show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText')
                            == 'exit_service_healthy', 120)
    else:
        riavvia(host, EVX_SERVIZI[0], 180)
        sane = _attendi(host, lambda: show(host, EVX_SERVIZI[0], 'StatusText').get('StatusText')
                        == 'exit_service_healthy', 120)
        for u in EVX_SERVIZI[1:]:
            host.run(['systemctl', 'restart', u], check=False, timeout=300)
    reg.salva(evx_rollback_utc=adesso(), evx_stage=prima, chiave_scritta=False)
    reg.log('rollback-evx', 'EVX riportato allo stage precedente', stage=prima, uscite_sane=sane)
    if not sane:
        raise Errore('ROLLBACK FATTO MA IL SERVIZIO DELLE USCITE NON RISULTA SANO: verificare subito')


# ---------------------------------------------------------------- protezioni: il laboratorio non tocca EVX
def _testo_guardia(uid):
    return f"""{MARCA_PROT}
[Unit]
Description=SuperBot: guardia del laboratorio (interrompe i test sotto pressione di memoria)
After=user@{uid}.service

[Service]
Type=simple
User={UTENTE_LAB}
Group={UTENTE_LAB}
ExecStart=/usr/bin/python3 -I /usr/local/lib/superbot-lab/guardia.py
Restart=always
RestartSec=2
StateDirectory=superbot-lab-guardia
StateDirectoryMode=0755
UMask=0022
MemoryMax=64M
MemoryMin=16M
CPUWeight=1000
OOMScoreAdjust=-900
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
PrivateNetwork=yes
ProtectKernelModules=yes
RestrictAddressFamilies=AF_UNIX
CapabilityBoundingSet=

[Install]
WantedBy=multi-user.target
"""


LETTURA_LAB = r'''
import sys
no = []
for p in sys.argv[1:]:
    try:
        open(p, 'rb').read()
    except OSError as e:
        no.append(f'{p}: {e.strerror}')
if no:
    sys.exit('non utilizzabili: ' + '; '.join(no))
'''


def _sezione(tipo, valori):
    return f'{MARCA_PROT}\n[{tipo}]\n' + ''.join(f'{k}={v}\n' for k, v in valori.items())


def _scrivi_root(host, path, testo, mode=0o644):
    f = host.p(path)
    if f.exists() and f.read_text() != testo and (f.suffix == '.conf' or f.name.endswith('.service')) \
            and MARCA_PROT not in f.read_text():
        raise Errore(f'{path} esiste e non e\' nostro: non lo sovrascrivo')
    # 29/11 13:47 guasto reale: con l'umask 077 di main() mkdir(0o755) creo' /usr/local/lib/superbot-lab 0700 e la
    # guardia (utente superbot-agent) non poteva aprire guardia.py (python3 rc 2, Permission denied)
    f.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
    tmp = f.with_name('.' + f.name + '.nuovo')
    if all(x.name in (f.name, tmp.name) for x in f.parent.iterdir()):
        os.chmod(f.parent, 0o755)       # cartella che contiene solo il nostro file: nessun dato altrui reso visibile
    tmp.write_text(testo)
    os.chmod(tmp, mode)
    host.chown(tmp, 0, 0)
    os.replace(tmp, f)


def _byte(v):
    return str(int(v[:-1]) << (30 if v.endswith('G') else 20)) if v[-1] in 'MG' else v


def installa_protezioni(host, reg):
    """Regola permanente: i test non possono piu' compromettere i servizi EVX. Idempotente, nessun riavvio di EVX."""
    for rel, h in FILE_LAB.items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    uid = host.uid_di(UTENTE_LAB)
    file = {'/usr/local/lib/superbot-lab/guardia.py': ((HERE / 'laboratorio/guardia.py').read_text(), 0o644),
            '/usr/local/bin/superbot-lab': ((HERE / 'laboratorio/superbot-lab').read_text(), 0o755),
            f'/etc/systemd/system/{UNITA_GUARDIA}': (_testo_guardia(uid), 0o644),
            f'/etc/systemd/system/user-{uid}.slice.d/{DROPIN_PROT}': (_sezione('Slice', SLICE_LAB), 0o644),
            f'/etc/systemd/system/system.slice.d/{DROPIN_PROT}': (_sezione('Slice', SLICE_SISTEMA), 0o644)}
    for u, v in PROTEZIONE_EVX.items():
        if not host.p(f'/etc/systemd/system/{u}').is_file():
            raise Errore(f'unita\' EVX assente: {u}')
        file[f'/etc/systemd/system/{u}.d/{DROPIN_PROT}'] = (_sezione('Service', v), 0o644)
    for path, (testo, mode) in file.items():
        _scrivi_root(host, path, testo, mode)
    reg.log('protezioni', 'file installati', file=sorted(file))
    # i file del laboratorio letti davvero con l'identita' della guardia e del laboratorio, prima di avviare qualcosa
    r = host.run(['/usr/sbin/runuser', '-u', UTENTE_LAB, '--', '/usr/bin/python3', '-I', '-c', LETTURA_LAB,
                  '/usr/local/lib/superbot-lab/guardia.py', '/usr/local/bin/superbot-lab'], check=False, timeout=60)
    if r.returncode:
        raise Errore(f'file del laboratorio non utilizzabili da {UTENTE_LAB}: {(r.stderr or r.stdout).strip()[-300:]}')
    host.run(['systemctl', 'daemon-reload'])
    host.run(['loginctl', 'enable-linger', UTENTE_LAB])
    if not _attendi(host, lambda: host.p(f'/run/user/{uid}/bus').exists(), 30, passo=1):
        raise Errore('gestore utente del laboratorio non avviato')
    host.run(['systemctl', 'enable', '--now', UNITA_GUARDIA])
    stato_g = host.p('/var/lib/superbot-lab-guardia/stato.json')

    def guardia_viva():
        try:
            return time.time() - json.loads(stato_g.read_text())['ts'] < 10
        except (OSError, ValueError, KeyError):
            return False
    if not _attendi(host, guardia_viva, 30, passo=1):
        raise Errore(f'guardia del laboratorio non attiva: {json.dumps(diagnosi_unita(host, UNITA_GUARDIA))}')
    # quello che systemd ha davvero caricato
    pb = []
    attese = {f'user-{uid}.slice': {'MemoryMax': _byte('1G'), 'MemoryHigh': _byte('896M'), 'MemorySwapMax': '0',
                                     'CPUQuotaPerSecUSec': '1s', 'CPUWeight': '10', 'IOWeight': '10'},
              'system.slice': {'MemoryMin': _byte('256M'), 'MemoryLow': _byte('1536M'), 'CPUWeight': '400'}}
    for u, v in PROTEZIONE_EVX.items():
        attese[u] = {k: _byte(x) for k, x in v.items()}
    for u, v in attese.items():
        d = show(host, u, *v)
        pb += [f'{u} {k}={d.get(k)} invece di {x}' for k, x in v.items() if d.get(k) != x]
    if pb:
        raise Errore(f'limiti non applicati da systemd: {pb[:5]}')
    # prova vera del tetto: un test che supera la propria memoria deve essere ucciso dal kernel
    utente = ['/usr/sbin/runuser', '-u', UTENTE_LAB, '--', '/usr/bin/env', f'XDG_RUNTIME_DIR=/run/user/{uid}']
    r = host.run(utente + ['systemd-run', '--user', '--wait', '--collect', '-p', 'MemoryMax=64M', '-p',
                           'MemorySwapMax=0', '/usr/bin/python3', '-I', '-c', 'b=bytearray(256<<20)'],
                 check=False, timeout=120)
    if r.returncode == 0 or 'oom-kill' not in (r.stderr + r.stdout):
        raise Errore(f'il tetto di memoria del laboratorio NON e\' stato applicato dal kernel: {r.stderr[-300:]}')
    # prova vera dell'arresto: la guardia ferma un processo di laboratorio
    host.run(utente + ['systemd-run', '--user', '--collect', '--unit=superbot-lab-prova-guardia', '/usr/bin/sleep',
                       '300'], timeout=60)
    host.run(['/usr/sbin/runuser', '-u', UTENTE_LAB, '--', '/usr/bin/python3', '-I',
              '/usr/local/lib/superbot-lab/guardia.py', '--uccidi-ora'], timeout=60)
    if not _attendi(host, lambda: host.run(utente + ['systemctl', '--user', 'is-active',
                                                     'superbot-lab-prova-guardia.service'],
                                           check=False).stdout.strip() != 'active', 20, passo=1):
        raise Errore('la guardia non riesce a fermare i processi di laboratorio')
    prot = {'utc': adesso(), 'tetto_lab': SLICE_LAB, 'sistema': SLICE_SISTEMA, 'evx': PROTEZIONE_EVX,
            'prova_oom': 'ucciso dal kernel', 'prova_guardia': 'processo fermato'}
    reg.salva(protezioni=prot)
    reg.log('protezioni', 'attive e provate: tetto del laboratorio, priorita\' EVX, guardia', prove=2)
    return prot


# ---------------------------------------------------------------- ripresa dopo un arresto nella fase evx
def storico_intatto(host, b, prefisso):
    """I file live sotto ``prefisso`` sono ancora quelli del backup: impronta per i file, mtime per i database."""
    man = json.loads((Path(b) / 'MANIFEST.json').read_text())
    voci = [e for e in man['voci'] if e['path'].startswith(prefisso) and e.get('tipo') == 'file']
    diversi = []
    for e in voci:
        p = host.p(e['path'])
        try:
            if e.get('sqlite'):
                if int(p.stat().st_mtime) != e['mtime']:
                    diversi.append(e['path'])
            elif sha256_file(p) != e['sha256']:
                diversi.append(e['path'])
        except OSError:
            diversi.append(e['path'] + ' (mancante)')
    return {'ok': bool(voci) and not diversi, 'file': len(voci), 'diversi': diversi[:20]}


def _allarmi_falliti(host):
    out = host.run(['systemctl', 'list-units', '--failed', '--plain', '--no-legend', 'superbot-evx-alert@*'],
                   check=False).stdout
    return sorted({l.split()[0] for l in out.splitlines() if l.split() and l.split()[0].startswith('superbot-evx-alert@')})


def riprendi(host, reg, *, impronta=None, attesi=ATTESI):
    """Riprende dal punto raggiunto: backup e dismissione gia' fatti NON si ripetono, si riverificano; poi solo evx."""
    s = reg.stato()
    if s.get('evx_stage') == attesi['stage_nuovo'] and s.get('evx_correzione_utc'):
        raise Errore('le correzioni EVX risultano gia\' installate: niente da riprendere')
    b = Path(s.get('backup') or '/nonexistent')
    if not (s.get('dismissione_utc') and (b / 'VERIFICATO.json').is_file()):
        raise Errore('backup verificato e dismissione non risultano completati: questo comando non li sostituisce')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('prima le protezioni del laboratorio (comando `protezioni`), poi la ripresa')
    v = verifica_backup(host, reg, b)
    if not v['ok']:
        raise Errore(f'il backup storico non si verifica piu\': {v["errori"][:5]}')
    accesi, sbloccati = [], []
    for u in VECCHI:
        if not unita_presente(host, u):
            continue
        if show(host, u, 'ActiveState').get('ActiveState') not in ('inactive', 'failed'):
            accesi.append(u)
        if not host.p(f'/etc/systemd/system/{u}.d/{DROPIN}').is_file():
            sbloccati.append(u)
    if accesi or sbloccati:
        raise Errore(f'dismissione non piu\' integra: accesi {accesi}, senza blocco del riavvio {sbloccati}')
    anteprime_accese = []
    for a in s.get('anteprime') or []:
        c = (docker_json(host, 'inspect', a['id']) or [{}])[0]
        if c.get('State', {}).get('Running') or c.get('HostConfig', {}).get('RestartPolicy', {}).get('Name') != 'no':
            anteprime_accese.append(a['nome'])
    if anteprime_accese:
        raise Errore(f'anteprime di nuovo accese o con riavvio automatico: {anteprime_accese}')
    toro = storico_intatto(host, b, TORO_STORICO)
    if not toro['ok']:
        raise Errore(f'run storico Toro diverso dal backup (non tocco nulla): {toro}')
    ripresa = {'utc': adesso(), 'backup_riverificato': v['voci'], 'vecchi_fermi_e_bloccati': len(VECCHI),
               'anteprime_ferme': len(s.get('anteprime') or []), 'toro_storico_intatto': toro['file']}
    reg.salva(ripresa=ripresa)
    reg.log('riprendi', 'punto raggiunto riverificato: backup, dismissione, anteprime, run storico Toro', **ripresa)
    allarmi_vecchi = _allarmi_falliti(host)
    cam = installa_evx(host, reg, impronta=impronta, attesi=attesi)
    for u in allarmi_vecchi:           # solo gli allarmi rimasti dalla prova fallita, non quelli nuovi
        host.run(['systemctl', 'reset-failed', u], check=False)
    if allarmi_vecchi:
        reg.log('riprendi', 'azzerato lo stato fallito degli allarmi della prova precedente', unita=allarmi_vecchi)
    dim = {n: (b / n).stat().st_size >> 20 for n in ('storico.tar.gz', 'credenziali.tar.gz') if (b / n).is_file()}
    reg.salva(backup_dimensioni_mib=dim, spazio_libero_mib=host.libero_mib(b))
    return cam


def installa_pacing(host, reg):
    """Secondo rilascio EVX: solo sopra le correzioni collaudate, con le protezioni del laboratorio attive."""
    attesi = ATTESI_PACING
    s = reg.stato()
    if s.get('evx_stage') == attesi['stage_nuovo'] and s.get(attesi['registro']):
        raise Errore('il Budget Pacing risulta gia\' installato')
    if not (s.get('evx_correzione_utc') and s.get('evx_stage') == attesi['stage_base']):
        raise Errore('prima le correzioni EVX (stage a968) installate e collaudate, poi il Budget Pacing')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    return installa_evx(host, reg, attesi={**attesi, 'file': FILE_PACING})


# ---------------------------------------------------------------- collaudo PAPER di 48 ore (C2)
# Tetto complessivo INDEROGABILE senza codice nuovo in EVX: il collaudo copre esattamente due giorni UTC
# [D 00:00, D+2 00:00) e il Credit Guardian blocca ogni giorno UTC al tetto autorizzato, prenotando il caso peggiore
# prima di ogni chiamata e contando gli esiti incerti per intero. Quindi spesa <= 2 x (1,00 + 0,50) = 3,00 USD, anche
# con riavvii (il registro del Guardian e' persistente) o con un avvio in ritardo (la scadenza resta D+2 00:00).
COLLAUDO = {'deepseek': '1.00', 'claude': '0.50', 'ore': 48, 'tetto_totale_usd': '3.00'}
GIORNO_MS = 86_400_000
RUN_EVX = '/opt/superbot-evolution-x/runs/brain-v3-evx-p1'
AUTH_EVX = '/etc/superbot-evolution-x/ai-budget.json'
CREDSTORE = '/etc/superbot-evolution-x/credstore'
CHIAVI_AI = ('EVX_DEEPSEEK_API_KEY', 'EVX_ANTHROPIC_API_KEY')
PAUSA_EVX = 'prepared_and_paused\n'
INSTALLER_CORRENTE = '/opt/superbot-evx-current/evolution-x/install/evx_install.py'
UNITA_COLLAUDO = {'inizio': 'superbot-evx-collaudo-inizio', 'fine': 'superbot-evx-collaudo-fine',
                  'quota': 'superbot-evx-collaudo-quota', 'verifica': 'superbot-evx-collaudo-verifica'}
RITARDO_MAX_MS = 6 * 3600 * 1000          # oltre 6 ore di ritardo (VPS spenta) l'avvio si rifiuta: decide il proprietario
RUNNER = 'superbot-evx-brain-runner.service'
FINE_GIRO_MAX_S = 1200                     # attesa massima della fine del giro prima del riavvio
# chiavi gia' custodite dal Brain precedente (file root 0600 letto solo dai suoi servizi): se valide si cifrano per EVX
# senza mostrarle; altrimenti si chiedono dal terminale. Il valore non passa mai da argv, log o file in chiaro.
FONTE_CHIAVI = '/etc/superbot-v3-paper/brain-ai.env'
CHIAVI_FONTE = {'EVX_DEEPSEEK_API_KEY': 'DEEPSEEK_API_KEY', 'EVX_ANTHROPIC_API_KEY': 'ANTHROPIC_API_KEY'}
LEGGI_ENV = r"""
def valore_env(percorso, nome):
    try:
        righe = open(percorso, encoding='utf-8').read().splitlines()
    except (OSError, UnicodeDecodeError):
        return None
    trovato = None
    for r in righe:
        r = r.strip()
        if r.startswith('export '):
            r = r[7:].lstrip()
        k, sep, v = r.partition('=')
        if not sep or k.strip() != nome:
            continue
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
            v = v[1:-1]
        trovato = v                                   # come systemd: vale l'ultima assegnazione
    if trovato and all(33 <= ord(c) <= 126 for c in trovato):
        return trovato
    return None
"""
# chiavi AI (dal Brain precedente o dal terminale, mai in argv o nei log) e drop-in delle credenziali generati
# dall'installer EVX: si installano SOLO se le unita' generate coincidono byte per byte con quelle installate
CHIAVI_SCRIPT = LEGGI_ENV + r"""
import json, os, shutil, sys, tempfile
from pathlib import Path
stage = Path('/opt/superbot-evx-current')
for p in (stage / 'evolution-x/install', stage / 'evolution-x', stage):
    sys.path.insert(0, str(p))
import evx_install as ei
esito, fonte, nomi = Path(sys.argv[1]), sys.argv[2], [x.split('=') for x in sys.argv[3:]]
store = Path('/etc/superbot-evolution-x/credstore')
impostate, importate = [], []
for n, var in nomi:
    if not (store / (n + '.cred')).is_file():
        v = valore_env(fonte, var)
        if v:
            ei.set_credential(n, secret=v)
            importate.append(n)
            print('Chiave ' + n + ': ripresa da ' + fonte + ' (' + var + '), cifrata, non mostrata', flush=True)
        else:
            print('Chiave ' + n + ' (non viene mostrata):', flush=True)
            ei.set_credential(n)
        impostate.append(n)
nomi = [n for n, _ in nomi]
creds = sorted(p.name[:-5] for p in store.glob('*.cred'))
tmp = Path(tempfile.mkdtemp(prefix='evx-dropins-'))
try:
    d = ei.render(stage=str(ei.CURRENT), python=str(ei.VENV / 'bin' / 'python'), out=str(tmp), credentials=creds,
                  fcpython=str(ei.FCVENV / 'bin' / 'python'))
    unita = Path('/etc/systemd/system')
    diverse = [n for n in d if not (unita / n).is_file() or (unita / n).read_bytes() != (tmp / n).read_bytes()]
    cambiate = []
    if not diverse:
        for n in d:
            new, live = tmp / (n + '.d') / 'credentials.conf', unita / (n + '.d') / 'credentials.conf'
            if new.is_file() and (not live.is_file() or live.read_bytes() != new.read_bytes()):
                live.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
                shutil.copyfile(new, live)
                os.chmod(live, 0o644)
                cambiate.append(n)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
esito.write_text(json.dumps({'impostate': impostate, 'importate': importate, 'presenti': [n for n in nomi if n in creds],
                             'unita_diverse': diverse, 'cambiate': cambiate}))
"""


def _mezzanotte_successiva(now_ms, margine_ms=10 * 60 * 1000):
    m = (now_ms // GIORNO_MS + 1) * GIORNO_MS
    return m if m - now_ms >= margine_ms else m + GIORNO_MS


def _utc(ms):
    return time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(ms / 1000))


def _ora_ms(host):
    return int(host.adesso_ms()) if hasattr(host, 'adesso_ms') else time.time_ns() // 1_000_000


def _condizioni_collaudo(host, st, *, attivo=False):
    """Punto di partenza sicuro: pacing installato, protezioni attive, EVX a riposo e senza spesa."""
    pb = []
    if Path(os.readlink(host.p('/opt/superbot-evx-current'))).name != ATTESI_PACING['stage_nuovo']:
        pb.append('Budget Pacing non installato')
    if show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        pb.append('guardia del laboratorio non attiva')
    cond = evx_condizioni(st)
    if not attivo and not all(cond.values()):
        pb.append(f'EVX non e\' a riposo: {cond}')
    if not (st.get('uscite') or {}).get('exit_service_healthy'):
        pb.append('servizio delle uscite non sano')
    if str(((st.get('ai') or {}).get('spend_usd') or {}).get('total')) not in ('0', '0.0', '0.00'):
        pb.append('spesa AI gia\' presente prima del collaudo')
    if not attivo and os.path.lexists(host.p(AUTH_EVX)):
        pb.append('autorizzazione di spesa gia\' presente')
    return pb


def _testo_timer(nome, quando_ms, comando, descrizione):
    servizio = f"""{MARCA_PROT}
[Unit]
Description={descrizione}

[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -I /root/superbot-transizione-pacchetto/transizione.py {comando}
"""
    timer = f"""{MARCA_PROT}
[Unit]
Description={descrizione} (timer)

[Timer]
OnCalendar={_utc(quando_ms)}
Persistent=true
AccuracySec=1s
Unit={nome}.service

[Install]
WantedBy=timers.target
"""
    return servizio, timer


def programma_collaudo(host, reg):
    """Autorizzazione finale del proprietario: chiavi AI (se mancano), credenziali nelle unita', avvio e fine
    programmati. Nessuna spesa e nessuna apertura prima dell'ora di inizio."""
    s = reg.stato()
    if (s.get('collaudo') or {}).get('programmato_utc') and not (s.get('collaudo') or {}).get('terminato_utc'):
        raise Errore('collaudo gia\' programmato')
    st = evx_stato(host)
    pb = _condizioni_collaudo(host, st)
    if pb:
        raise Errore(f'collaudo non programmabile: {pb}')
    esito_f = host.p('/root/superbot-transizione/chiavi-esito.json')
    if esito_f.exists():
        esito_f.unlink()
    r = host.interattivo(['/usr/bin/python3', '-I', '-c', CHIAVI_SCRIPT, str(esito_f), FONTE_CHIAVI,
                          *(f'{n}={CHIAVI_FONTE[n]}' for n in CHIAVI_AI)])
    try:
        ch = json.loads(esito_f.read_text())
    except (OSError, ValueError):
        raise Errore(f'inserimento delle chiavi AI non concluso (rc {r.returncode})') from None
    if ch['unita_diverse']:
        raise Errore(f'unita\' EVX diverse da quelle dello stage: non tocco le credenziali {ch["unita_diverse"]}')
    if sorted(ch['presenti']) != sorted(CHIAVI_AI):
        raise Errore(f'chiavi AI mancanti: {sorted(set(CHIAVI_AI) - set(ch["presenti"]))}')
    reg.log('collaudo', 'chiavi AI presenti (valori mai letti da questo script)', impostate=ch['impostate'],
            riprese_dal_brain=ch.get('importate', []), unita_aggiornate=ch['cambiate'])
    host.run(['systemctl', 'daemon-reload'])
    if ch['cambiate']:
        for u in ch['cambiate']:          # in pausa e senza autorizzazione: il runner resta fermo, nessuna spesa
            riavvia(host, u, 300)
        if not _attendi(host, lambda: (evx_stato(host).get('uscite') or {}).get('exit_service_healthy'), 120):
            raise Errore('uscite non sane dopo l\'aggiornamento delle credenziali')
    conf = host.p(f'/etc/systemd/system/{RUNNER}.d/credentials.conf')
    testo = conf.read_text() if conf.is_file() else ''
    if not all(f'LoadCredentialEncrypted={n}:' in testo for n in CHIAVI_AI):
        raise Errore('le chiavi AI non risultano caricate dal runner')
    now = _ora_ms(host)
    inizio = _mezzanotte_successiva(now)
    fine = inizio + COLLAUDO['ore'] * 3600 * 1000
    for chiave, quando, cmd, descr in (('inizio', inizio, 'collaudo-avvia', 'EVX: avvio del collaudo PAPER di 48 ore'),
                                       ('fine', fine + 30_000, 'collaudo-termina', 'EVX: fine del collaudo PAPER')):
        servizio, timer = _testo_timer(UNITA_COLLAUDO[chiave], quando, cmd, descr)
        _scrivi_root(host, f'/etc/systemd/system/{UNITA_COLLAUDO[chiave]}.service', servizio)
        _scrivi_root(host, f'/etc/systemd/system/{UNITA_COLLAUDO[chiave]}.timer', timer)
    host.run(['systemctl', 'daemon-reload'])
    for n in UNITA_COLLAUDO.values():
        host.run(['systemctl', 'enable', '--now', f'{n}.timer'])
    col = {'programmato_utc': adesso(), 'inizio_ms': inizio, 'fine_ms': fine, 'inizio': _utc(inizio),
           'fine': _utc(fine), 'tetti_giornalieri_usd': {'deepseek': COLLAUDO['deepseek'], 'claude': COLLAUDO['claude']},
           'tetto_totale_usd': COLLAUDO['tetto_totale_usd'], 'giorni_utc': 2}
    reg.salva(collaudo=col)
    reg.log('collaudo', 'programmato: nessuna spesa prima dell\'inizio', inizio=col['inizio'], fine=col['fine'])
    return col


def avvia_collaudo(host, reg):
    """Dal timer di inizio: mandato, pausa tolta, budget con scadenza esatta a D+2 00:00 UTC, runner riavviato."""
    s = reg.stato()
    col = dict(s.get('collaudo') or {})
    if not col.get('inizio_ms') or col.get('avviato_utc') or col.get('terminato_utc'):
        raise Errore('nessun collaudo da avviare (non programmato, gia\' avviato o terminato)')
    now = _ora_ms(host)
    if not col['inizio_ms'] <= now < col['inizio_ms'] + RITARDO_MAX_MS:
        raise Errore(f'fuori dalla finestra di avvio ({col["inizio"]} + 6 ore): non avvio')
    pb = _condizioni_collaudo(host, evx_stato(host))
    if pb:
        raise Errore(f'avvio rifiutato: {pb}')
    caps = f'deepseek={COLLAUDO["deepseek"]},claude={COLLAUDO["claude"]}'
    host.run(['/usr/bin/python3', '-I', INSTALLER_CORRENTE, 'authorize', '--approve-mandate', 'proprietario',
              '--remove-pause', '--budget', caps, '--expires-days', '2'], timeout=120)
    f = host.p(AUTH_EVX)
    auth = json.loads(f.read_text())
    if auth.get('daily_cap_usd') != {'deepseek': COLLAUDO['deepseek'], 'claude': COLLAUDO['claude']} \
            or not now < col['fine_ms'] <= auth['expires_at_ms']:
        raise Errore('autorizzazione ufficiale inattesa')
    auth['expires_at_ms'] = col['fine_ms']          # scadenza esatta: D+2 00:00 UTC, mai un minuto del terzo giorno
    tmp = f.with_name('.' + f.name + '.nuovo')
    tmp.write_text(json.dumps(auth, sort_keys=True))
    os.chmod(tmp, 0o644)
    host.chown(tmp, 0, 0)
    os.replace(tmp, f)
    col['avviato_utc'] = adesso()
    reg.salva(collaudo=col)
    reg.log('collaudo', 'autorizzazione scritta', scadenza=_utc(col['fine_ms']), tetti=auth['daily_cap_usd'])
    try:
        riavvia(host, RUNNER, 300)
        if not _attendi(host, lambda: show(host, RUNNER, 'StatusText').get('StatusText') == 'runner_running', 180):
            raise Errore(f'runner non operativo: {show(host, RUNNER, "StatusText")}')
        st = evx_stato(host)
        pm = st.get('pausa_mandato') or {}
        if not (pm.get('paused') is False and pm.get('mandate_approved') is True and pm.get('ai_budget_authorized') is True
                and st.get('mode') == 'PAPER' and (st.get('uscite') or {}).get('exit_service_healthy')):
            raise Errore(f'stato EVX inatteso dopo l\'avvio: {pm}')
    except Errore as exc:
        reg.log('collaudo', 'ERRORE all\'avvio: fermo il collaudo', errore=str(exc)[:300])
        termina_collaudo(host, reg, motivo='avvio non riuscito')
        raise
    reg.log('collaudo', 'AVVIATO: PAPER, 27 strumenti, 10 slot, budget con scadenza esatta', fine=_utc(col['fine_ms']))
    return col


def _battito_runner(host):
    """heartbeat.json della run (riscritto in modo atomico a FINE di ogni tick): {'ts_ms', 'state', ...} oppure {}."""
    try:
        b = json.loads(host.p(RUN_EVX + '/heartbeat.json').read_text())
        return b if isinstance(b, dict) and type(b.get('ts_ms')) is int else {}
    except (OSError, ValueError):
        return {}


# 01/12 12:55 (arresto della ripartenza): lo StatusText del runner cambia SOLO a fine tick (sd_notify dopo il tick), e
# il primo tick dopo la pausa tolta e' un giro completo di minuti: per systemd il runner restava 'runner_paused'.
# Il runner pero' invia WATCHDOG=1 dopo OGNI passo concluso (richiesta pubblica o chiamata AI, al piu' ogni 5 s) e
# systemd ne registra l'ora (WatchdogTimestamp). Quindi:
#   concluso  = battito heartbeat.json scritto DOPO l'istante di riferimento (fine di un tick, con il suo stato);
#   impegnato = nessun tick concluso ancora, ma stesso processo e ultimo ping al watchdog recente;
#   bloccato  = stesso processo, nessun ping da SILENZIO_BLOCCATO_S (una chiamata AI dura al massimo 90 s; systemd
#               ucciderebbe il runner a WATCHDOG_RUNNER_S);
#   fermo / riavviato = processo non attivo o diverso (MainPID cambiato).
WATCHDOG_RUNNER_S = 300
SILENZIO_BLOCCATO_S = 240
PRIMO_GIRO_MAX_S = 1800          # anche con ping regolari, un primo giro oltre 30 minuti e' anomalo


def _runner_systemd(host):
    """ActiveState, MainPID e ora (ms) dell'ultimo ping al watchdog del runner, letti da systemd."""
    r = host.run(['systemctl', 'show', RUNNER, '--timestamp=unix', '-p', 'ActiveState', '-p', 'MainPID',
                  '-p', 'WatchdogTimestamp'], check=False)
    d = dict(x.split('=', 1) for x in r.stdout.splitlines() if '=' in x)
    ping = d.get('WatchdogTimestamp', '')
    return {'ActiveState': d.get('ActiveState'), 'MainPID': d.get('MainPID'),
            'ping_ms': int(ping[1:]) * 1000 if re.fullmatch(r'@[0-9]{1,12}', ping) else None}


def _stato_giro(host, t_ms, stati_fine, pid0):
    b = _battito_runner(host)
    if b.get('ts_ms', -1) >= t_ms and b.get('state') in stati_fine:
        return 'concluso', {'state': b.get('state'), 'cycle': b.get('cycle'), 'last_error': b.get('last_error')}
    u = _runner_systemd(host)
    if u['ActiveState'] != 'active' or u['MainPID'] in (None, '', '0'):
        return 'fermo', u
    if u['MainPID'] != pid0:
        return 'riavviato', u
    silenzio = _ora_ms(host) - max(u['ping_ms'] or 0, t_ms)
    if silenzio > SILENZIO_BLOCCATO_S * 1000:
        return 'bloccato', dict(u, silenzio_s=silenzio // 1000)
    return 'impegnato', dict(u, silenzio_s=max(0, silenzio) // 1000)


def _attendi_giro(host, reg, t_ms, stati_fine, massimo_s, cosa):
    """Attende la fine del giro in corso distinguendo un runner IMPEGNATO (aspetta) da uno BLOCCATO o FERMO."""
    pid0 = _runner_systemd(host)['MainPID']
    inizio = host.orologio()
    n = 0
    while True:
        esito, info = _stato_giro(host, t_ms, stati_fine, pid0)
        if esito != 'impegnato':
            return esito, info
        if host.orologio() - inizio >= massimo_s:
            return 'troppo_lungo', info
        if n % 6 == 0:
            reg.log('collaudo', f'{cosa}: runner impegnato nel giro (ultimo ping al watchdog {info["silenzio_s"]} s fa)')
        n += 1
        host.sleep(10)


def termina_collaudo(host, reg, *, motivo='scadenza'):
    """Fine (timer) o arresto: pausa, autorizzazione ritirata (non cancellata), runner fermo. Le posizioni aperte
    restano: le gestisce il servizio delle uscite (stop, target, timeout). Nessuna chiusura forzata."""
    s = reg.stato()
    col = dict(s.get('collaudo') or {})
    if col.get('terminato_utc'):
        raise Errore('collaudo gia\' terminato')
    run = host.p(RUN_EVX)
    pausa = run / 'pause.flag'
    t_pausa = _ora_ms(host)
    if not pausa.exists():
        tmp = run / '.pause.flag.nuovo'
        tmp.write_text(PAUSA_EVX)
        os.chmod(tmp, 0o600)
        host.chown(tmp, run.stat().st_uid, run.stat().st_gid)
        os.replace(tmp, pausa)
    f = host.p(AUTH_EVX)
    ritirata = None
    if os.path.lexists(f):
        ritirata = host.p('/root/superbot-transizione') / f'ai-budget-collaudo-ritirata-{adesso()}.json'
        os.replace(f, ritirata)
    reg.log('collaudo', 'pausa ripristinata e autorizzazione di spesa ritirata (conservata)', motivo=motivo,
            copia=str(ritirata) if ritirata else None)
    # 01/12: un giro con il budget attivo dura minuti; il riavvio a meta' giro (SIGKILL dopo TimeoutStopSec) puo'
    # lasciare una prenotazione AI aperta, che blocca il fornitore nel Credit Guardian. Si aspetta la fine del giro:
    # con la pausa il tick successivo riporta runner_paused (al massimo FINE_GIRO_MAX_S, poi si riavvia comunque).
    # 01/12 12:55: NON lo StatusText (durante il primo giro dopo una ripartenza resta 'runner_paused' e sembrava
    # concluso): un tick concluso DOPO la pausa; finche' il runner e' impegnato (ping) si aspetta, se e' bloccato no.
    esito_giro, info = _attendi_giro(host, reg, t_pausa, ('paused', 'halted'), FINE_GIRO_MAX_S, 'fine del collaudo')
    reg.log('collaudo', {'concluso': 'giro in corso concluso prima del riavvio',
                         'bloccato': 'runner BLOCCATO (nessun ping al watchdog): riavvio',
                         'troppo_lungo': 'giro ancora in corso dopo l\'attesa massima: riavvio comunque',
                         'fermo': 'runner non attivo: avvio', 'riavviato': 'runner gia\' riavviato da systemd'}[esito_giro],
            stato=info)
    riavvia(host, RUNNER, 300)
    fermo = _attendi(host, lambda: show(host, RUNNER, 'StatusText').get('StatusText') in ('runner_paused',
                                                                                          'runner_halted'), 180)
    st = evx_stato(host)
    finale = host.p('/root/superbot-transizione') / f'collaudo-finale-{adesso()}.json'
    finale.write_text(json.dumps(st, ensure_ascii=False, default=str))
    os.chmod(finale, 0o600)
    for n in UNITA_COLLAUDO.values():          # --now: fermati anche se armati (disable da solo li lascia attivi)
        host.run(['systemctl', 'disable', '--now', f'{n}.timer'], check=False)
    cp = st.get('capitale_posizioni') or {}
    col.update(terminato_utc=adesso(), motivo=motivo, runner_fermo=fermo,
               uscite_sane=bool((st.get('uscite') or {}).get('exit_service_healthy')),
               spesa_usd=((st.get('ai') or {}).get('spend_usd') or {}).get('total'),
               equity=cp.get('settled_equity'), posizioni_aperte=len(cp.get('open_positions') or []),
               chiuse=cp.get('closed_positions'), stato_finale=str(finale))
    reg.salva(collaudo=col)
    reg.log('collaudo', 'TERMINATO: nessuna nuova apertura, nessuna chiamata AI; uscite attive', **{
        k: col[k] for k in ('spesa_usd', 'equity', 'posizioni_aperte', 'uscite_sane')})
    if not (fermo and col['uscite_sane']):
        raise Errore('collaudo terminato ma runner non fermo o uscite non sane: verificare subito')
    return col


# ---------------------------------------------------------------- 01/12: correzione della pipeline del runner
# Il collaudo partito il 01/12 00:00 UTC e' rimasto CIECO: la tabella dei contratti di Bitget (~700 KB) superava il
# limite di 128 KiB del client pubblico; 0 mercati analizzati, nessun avviso. Terzo rilascio EVX, sopra il pacing:
# tabella contratti fino a 2 MiB (solo runner, solo quell'endpoint), budget di rete per tick a tempo di rete,
# un nuovo tentativo sui 429, watchdog a ogni passo, sorveglianza dell'analisi con avviso Telegram.
# E9 (autorizzato dal proprietario il 01/12): lo stesso lettore a 2 MiB della tabella contratti nel servizio delle
# uscite (presa parziale strategica 35 % a 2 R e riduzioni dell'AI); il runner lo eredita.
# Cambiano SOLO file importati da runner e uscite: si riavviano le uscite (per prime, verificate sane) e poi il
# runner; observer, close-bridge, intel, forecast e dashboard non si toccano.
ATTESI_PIPELINE = {
    'commit_base': '5aba2ed61cc9fb6b2ee5a964f9d593f3b171f118',
    'albero_base': '1dd249c0c585c06ee57e2ee2f19bd842faa78602',
    'albero_nuovo': '76b07ddd76381d70c26020fbaf5b59f78bd9b376',
    'commit_nuovo': 'c7d28192855df6d846e9d33fce98e7c656290db7',
    'stage_base': 'superbot-evx-stage-19e4c4470e00b070',
    'stage_nuovo': 'superbot-evx-stage-85620ed4036602f6',
    'data_commit': '1796083200 +0000',
    'sorgente_base': '/root/evx-src-5aba2ed',
    'sorgente_nuova': '/root/evx-src-c7d2819',
    'patch': 'pipeline/evx-pipeline-20261201.patch',
    'messaggio': 'pipeline/messaggio-commit.txt',
    'ops': 'pipeline/superbot-evx-ops',
    'collector': 'pipeline/collector.py',
    'ops_prima': '/root/superbot-transizione/ops-prima-19e4',
    'chiave': False,
    'registro': 'pipeline_utc',
    'mandato_ammesso': True,
    'riavvia': ('superbot-evx-brain-exit.service', 'superbot-evx-brain-runner.service'),
}
FILE_PIPELINE = {
    'pipeline/evx-pipeline-20261201.patch': '5949c05a2d8890f40de70efe0ed4b8ec77894b6b8da56ccf806ec070e604c658',
    'pipeline/messaggio-commit.txt': 'd322442ff9f94a8496fe5da110392fee550e83a42c5fc6d39d78fafdf6f3b440',
    'pipeline/superbot-evx-ops': 'd850b3ab2147dc5be8df7333069b14d79601987a1f74fa851efff12fdedf0f24',
    'pipeline/collector.py': '2acab72fb8f9810bbedace37d9c6228b8c78b66b870544ef58e6a323cd10a3d5',
}
PROVA_UNITA = 'superbot-evx-prova-pipeline'
PROVA_MAX_S = 900
# 01/12 12:00:00 UTC (guasto osservato all'installazione): la sonda fa UN giro del runner, e il runner avvia l'analisi
# solo da cycle_delay_ms (20 s) dopo l'inizio di ogni intervallo di 30 minuti (cycle_minutes della run, allineato
# all'epoca). Partita alle 12:00:00, la sonda ha fatto il giro nei primi 20 s: nessuna analisi (0 mercati, 0 richieste,
# 0,0 s). La sonda parte quindi almeno 45 s dopo l'inizio dell'intervallo e mai negli ultimi 120 s.
CICLO_RUNNER_MS = 30 * 60_000
FINESTRA_SONDA_MS = (45_000, 120_000)


def _attendi_finestra_sonda(host, reg, ciclo_ms=CICLO_RUNNER_MS):
    """Attesa (al massimo ~3 minuti) finche' il giro della sonda cade dove il runner analizza davvero.
    02/12 (V3): con la strategia V3 i giri sono di 15 minuti (``ciclo_ms``)."""
    nel = _ora_ms(host) % ciclo_ms
    if FINESTRA_SONDA_MS[0] <= nel <= ciclo_ms - FINESTRA_SONDA_MS[1]:
        return 0
    attesa = FINESTRA_SONDA_MS[0] - nel if nel < FINESTRA_SONDA_MS[0] else ciclo_ms - nel + FINESTRA_SONDA_MS[0]
    reg.log('pipeline', 'attesa della finestra utile del runner prima della sonda', secondi=round(attesa / 1000, 1))
    host.sleep(attesa / 1000)
    return attesa
VERIFICA_DOPO_MIN = (35, 65, 95, 125)      # controlli dal vivo dopo la ripartenza; all'ultimo: o analizza o si ferma


def prova_pipeline(host, reg, *, proposta=None, ciclo_ms=CICLO_RUNNER_MS):
    """CONTROLLO PRE-AVVIO permanente (runner e, da E9, uscite): la sonda dello stage CORRENTE
    (evolution-x/evx_pipeline_probe.py) come
    superbot-evx-brain, in un sandbox: run di laboratorio usa e getta in /tmp privata, dati Bitget reali, contesto
    Fusion reale (sola lettura), POST AI sostituito (nessuna spesa possibile). Nulla scritto nella run di produzione.
    ``proposta``: id di una proposta di Live Evolution (strategy_proposals/<id>.json): la versione candidata viene
    applicata alla run di laboratorio con il vero apply_request e provata prima di approvarla in produzione."""
    stage = host.p('/opt') / Path(os.readlink(host.p('/opt/superbot-evx-current'))).name
    sonda = stage / 'evolution-x' / 'evx_pipeline_probe.py'
    if not sonda.is_file():
        raise Errore('sonda della pipeline assente nello stage corrente')
    extra = []
    if proposta is not None:
        if not re.fullmatch(r'[0-9a-f]{10}', proposta or ''):
            raise Errore('identificativo di proposta non valido (10 caratteri esadecimali)')
        f = f'{RUN_EVX}/strategy_proposals/{proposta}.json'
        if not host.p(f).is_file():
            raise Errore(f'proposta di Live Evolution inesistente: {proposta}')
        extra = ['--strategy-proposal', f]
    _attendi_finestra_sonda(host, reg, ciclo_ms)
    cmd = ['systemd-run', '--quiet', '--wait', '--pipe', '--collect', f'--unit={PROVA_UNITA}-{adesso().lower()}',
           '-p', 'User=superbot-evx-brain', '-p', 'Group=superbot-evx-brain', '-p', 'UMask=0077',
           '-p', 'NoNewPrivileges=yes', '-p', 'PrivateTmp=yes', '-p', 'PrivateDevices=yes',
           '-p', 'ProtectSystem=strict', '-p', 'ProtectHome=yes', '-p', 'CapabilityBoundingSet=',
           '-p', f'ReadOnlyPaths={RUN_EVX} /etc/superbot-evolution-x',
           '-p', 'InaccessiblePaths=-/etc/superbot-evolution-x/credstore -/opt/superbot-v3-paper-runs '
                 '-/opt/superbot-desk-data',
           '-p', 'MemoryMax=700M', '-p', 'CPUWeight=20', '-p', 'Nice=10', '-p', f'RuntimeMaxSec={PROVA_MAX_S}',
           '-p', 'Environment=EVX_MODE=PAPER PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1',
           '--', '/opt/superbot-evx-venv/bin/python', '-I', str(Path('/opt') / stage.name / 'evolution-x' /
                                                                'evx_pipeline_probe.py'),
           '--intel-dir', f'{RUN_EVX}/intel', *extra]
    r = host.run(cmd, check=False, timeout=PROVA_MAX_S + 60)
    try:
        esito = json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        esito = {'ok': False, 'error': f'sonda non leggibile (rc {r.returncode})', 'stderr': r.stderr[-300:]}
    sintesi = {k: esito.get(k) for k in ('ok', 'markets', 'analysed', 'missing_rules', 'skipped',
                                         'deepseek_requests_prepared', 'fusion_in_requests',
                                         'forecast_models_in_context', 'forecast_models_unavailable',
                                         'ghost_proposals', 'public_requests', 'network_s', 'tick_s',
                                         'max_watchdog_gap_s', 'ai_calls_intercepted', 'strategy',
                                         'strategy_active', 'exit_rules', 'exit_contracts_s', 'exit_partial',
                                         'runner_state', 'exit_first', 'elapsed_s', 'error', 'detail', 'v3')}
    sintesi['stage'] = stage.name
    sintesi['proposta'] = proposta
    reg.salva(prova_pipeline=dict(sintesi, utc=adesso()))
    reg.log('pipeline', 'prova della catena senza spesa', **sintesi)
    if not esito.get('ok'):
        # messaggio breve e mai troncato a meta' di un valore; il riepilogo completo resta in stato.prova_pipeline
        chiave = {k: sintesi.get(k) for k in ('analysed', 'missing_rules', 'public_requests', 'tick_s', 'runner_state',
                                              'exit_first', 'exit_rules', 'error', 'detail')}
        chiave['exit_partial_ok'] = (sintesi.get('exit_partial') or {}).get('ok')
        motivo = ('giro del runner non avviato (fuori dalla finestra del ciclo)'
                  if not esito.get('analysed') and not esito.get('public_requests')
                  and esito.get('runner_state') == 'running' else 'soglie non raggiunte')
        raise Errore(f'pipeline NON verificata dalla sonda ({motivo}): {json.dumps(chiave, default=str)}; '
                     'riepilogo completo in stato.prova_pipeline')
    return esito


def quote_giornaliere(inizio_ms, fine_ms, piene=None):
    """Tetti per ogni giorno UTC toccato da [inizio, fine): proporzionali alle ore coperte di quel giorno.
    48 ore toccano al piu' 3 giorni UTC; la somma non supera mai 2 x (1,00 + 0,50) = 3,00 USD."""
    from decimal import Decimal, ROUND_FLOOR
    piene = piene or {'deepseek': COLLAUDO['deepseek'], 'claude': COLLAUDO['claude']}
    out = {}
    g = inizio_ms // GIORNO_MS * GIORNO_MS
    while g < fine_ms:
        coperto = min(fine_ms, g + GIORNO_MS) - max(inizio_ms, g)
        q = {}
        for prov, v in piene.items():
            if coperto == GIORNO_MS:
                q[prov] = v                               # giorno intero: il tetto ufficiale, identico
                continue
            x = (Decimal(v) * coperto / GIORNO_MS).quantize(Decimal('0.000001'), rounding=ROUND_FLOOR)
            q[prov] = str(max(x, Decimal('0.000001')))
        out[str(g)] = q
        g += GIORNO_MS
    return out


def scadenze_giornaliere(inizio_ms, fine_ms):
    """Scadenza dell'autorizzazione di ogni giorno UTC del collaudo: la mezzanotte successiva (l'ultimo giorno: la
    fine). Se un timer di mezzanotte non parte, la spesa si FERMA (fail-safe) invece di continuare con il tetto
    del giorno prima: la somma resta <= 3,00 USD anche con un timer mancato."""
    return {g: min(int(g) + GIORNO_MS, fine_ms) for g in quote_giornaliere(inizio_ms, fine_ms)}


def _scrivi_auth(host, auth):
    f = host.p(AUTH_EVX)
    tmp = f.with_name('.' + f.name + '.nuovo')
    tmp.write_text(json.dumps(auth, sort_keys=True))
    os.chmod(tmp, 0o644)
    host.chown(tmp, 0, 0)
    os.replace(tmp, f)


def _testo_timer_multi(nome, quandi_ms, comando, descrizione):
    servizio = f"""{MARCA_PROT}
[Unit]
Description={descrizione}
OnFailure=superbot-evx-alert@%n.service

[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -I /root/superbot-transizione-pacchetto/transizione.py {comando}
"""
    righe = ''.join(f'OnCalendar={_utc(q)}\n' for q in quandi_ms)
    timer = f"""{MARCA_PROT}
[Unit]
Description={descrizione} (timer)

[Timer]
{righe}Persistent=true
AccuracySec=1s
Unit={nome}.service

[Install]
WantedBy=timers.target
"""
    return servizio, timer


def riparti_collaudo(host, reg, prova, precedente=None, motivo='pipeline corretta e verificata'):
    """48 ore EFFETTIVE dalla verifica della pipeline, senza aumentare il budget complessivo (3,00 USD), conservando la
    spesa gia' registrata (``precedente``: per AI, totale e oggi UTC)."""
    s = reg.stato()
    prec = dict(s.get('collaudo') or {})
    if prec and not prec.get('terminato_utc'):
        raise Errore('collaudo precedente non terminato')
    run = host.p(RUN_EVX)
    if not (run / 'pause.flag').exists() or os.path.lexists(host.p(AUTH_EVX)):
        raise Errore('punto di partenza della ripartenza non sicuro: serve la pausa senza autorizzazione di spesa')
    inizio = _ora_ms(host)
    fine = inizio + COLLAUDO['ore'] * 3600 * 1000
    quote, conto = quote_con_spesa_precedente(quote_giornaliere(inizio, fine), inizio, precedente or {})
    scadenze = scadenze_giornaliere(inizio, fine)
    piene = {'deepseek': COLLAUDO['deepseek'], 'claude': COLLAUDO['claude']}
    if precedente:
        from decimal import Decimal
        speso = sum(Decimal(v['gia_speso_usd']) for v in conto.values())
        reg.log('collaudo', 'spesa gia\' registrata CONSERVATA nel tetto complessivo', tetto_usd=COLLAUDO['tetto_totale_usd'],
                gia_speso_usd=str(speso), residuo_usd=str(Decimal(COLLAUDO['tetto_totale_usd']) - speso), conto=conto,
                quote=quote)
    # 1) autorizzazione ufficiale (validata dall'installer) con i tetti pieni; la pausa resta
    host.run(['/usr/bin/python3', '-I', INSTALLER_CORRENTE, 'authorize', '--approve-mandate', 'proprietario',
              '--budget', f'deepseek={piene["deepseek"]},claude={piene["claude"]}', '--expires-days', '3'],
             timeout=120)
    if not (run / 'pause.flag').exists():
        raise Errore('la pausa e\' stata tolta dall\'autorizzazione: inatteso')
    auth = json.loads(host.p(AUTH_EVX).read_text())
    if auth.get('daily_cap_usd') != piene:
        raise Errore('autorizzazione ufficiale inattesa')
    auth['expires_at_ms'] = fine                      # 48 ore esatte dalla verifica
    _scrivi_auth(host, auth)
    col = {'programmato_utc': adesso(), 'avviato_utc': adesso(), 'inizio_ms': inizio, 'fine_ms': fine,
           'inizio': _utc(inizio), 'fine': _utc(fine), 'tetti_giornalieri_usd': piene, 'quote_per_giorno_utc': quote,
           'scadenze_per_giorno_utc': {g: v for g, v in scadenze.items()},
           'tetto_totale_usd': COLLAUDO['tetto_totale_usd'], 'motivo_ripartenza': motivo,
           'spesa_precedente': conto if precedente else None,
           'prova_pipeline_utc': (s.get('prova_pipeline') or {}).get('utc'), 'verificato_dal_vivo': None}
    storia = list(s.get('collaudi_precedenti') or [])
    if prec:
        storia.append(prec)
    reg.salva(collaudo=col, collaudi_precedenti=storia)
    try:
        # 2) runner riavviato IN PAUSA: carica i tetti pieni (tetto in vigore = minimo fra file e tetti di avvio)
        riavvia(host, RUNNER, 300)
        if not _attendi(host, lambda: show(host, RUNNER, 'StatusText').get('StatusText') == 'runner_paused', 180):
            raise Errore(f'runner non in pausa dopo il riavvio: {show(host, RUNNER, "StatusText")}')
        # 3) quota del giorno in corso, che scade alla mezzanotte: da qui la spesa di oggi non supera la parte di
        #    giornata coperta, e senza il timer di mezzanotte domani non si spende nulla (fail-safe)
        oggi = str(inizio // GIORNO_MS * GIORNO_MS)
        auth['daily_cap_usd'] = quote[oggi]
        auth['expires_at_ms'] = scadenze[oggi]
        _scrivi_auth(host, auth)
        # 4) timer: quote alle mezzanotti, verifiche dal vivo, fine a +48 h
        mezzanotti = [int(g) + 5_000 for g in quote if int(g) > inizio]
        for chiave, quandi, cmd, descr in (
                ('quota', mezzanotti, 'collaudo-quota', 'EVX: quota giornaliera del budget AI del collaudo'),
                ('verifica', [inizio + m * 60_000 for m in VERIFICA_DOPO_MIN], 'collaudo-verifica',
                 'EVX: verifica dal vivo dell\'analisi dei mercati'),
                ('fine', [fine + 30_000], 'collaudo-termina', 'EVX: fine del collaudo PAPER')):
            servizio, timer = _testo_timer_multi(UNITA_COLLAUDO[chiave], quandi, cmd, descr)
            _scrivi_root(host, f'/etc/systemd/system/{UNITA_COLLAUDO[chiave]}.service', servizio)
            _scrivi_root(host, f'/etc/systemd/system/{UNITA_COLLAUDO[chiave]}.timer', timer)
        host.run(['systemctl', 'daemon-reload'])
        for chiave in ('quota', 'verifica', 'fine'):
            host.run(['systemctl', 'enable', '--now', f'{UNITA_COLLAUDO[chiave]}.timer'])
        # 5) pausa tolta: il runner la rilegge a ogni tick
        t_via = _ora_ms(host)
        (run / 'pause.flag').unlink()
        # 01/12 12:55: il primo tick dopo la pausa tolta e' un giro COMPLETO (dati dei 27 mercati e analisi DeepSeek
        # della quota: minuti) e lo StatusText cambia solo alla sua fine. Prova: un tick concluso dopo la pausa tolta
        # con stato running ('paused' = tick partito prima, si aspetta il successivo; 'halted' = errore subito).
        esito_giro, info = _attendi_giro(host, reg, t_via, ('running', 'halted'), PRIMO_GIRO_MAX_S, 'ripartenza')
        if esito_giro != 'concluso' or info.get('state') != 'running':
            raise Errore(f'runner non operativo dopo la ripartenza: {esito_giro} {json.dumps(info, default=str)[:300]}')
        reg.log('collaudo', 'primo giro concluso dopo la ripartenza', battito={
            k: _battito_runner(host).get(k) for k in ('ts_ms', 'state', 'cycle', 'last_error')})
        st = evx_stato(host)
        pm = st.get('pausa_mandato') or {}
        if not (pm.get('paused') is False and pm.get('mandate_approved') is True and pm.get('ai_budget_authorized') is True
                and st.get('mode') == 'PAPER' and (st.get('uscite') or {}).get('exit_service_healthy')):
            raise Errore(f'stato EVX inatteso dopo la ripartenza: {pm}')
    except Errore as exc:
        reg.log('collaudo', 'ERRORE alla ripartenza: fermo il collaudo', errore=str(exc)[:300])
        termina_collaudo(host, reg, motivo='ripartenza non riuscita')
        raise
    reg.log('collaudo', 'RIPARTITO: 48 ore effettive dalla verifica della pipeline', inizio=col['inizio'],
            fine=col['fine'], quote=quote)
    return col


def collaudo_quota(host, reg):
    """Timer di mezzanotte: tetto del giorno UTC appena iniziato (quota precalcolata). Idempotente."""
    col = dict(reg.stato().get('collaudo') or {})
    quote = col.get('quote_per_giorno_utc') or {}
    if not quote or col.get('terminato_utc'):
        reg.log('collaudo', 'quota: nessun collaudo attivo con quote, nulla da fare')
        return None
    now = _ora_ms(host)
    giorno = str(now // GIORNO_MS * GIORNO_MS)
    f = host.p(AUTH_EVX)
    if giorno not in quote or not os.path.lexists(f):
        reg.log('collaudo', 'quota: giorno fuori dal collaudo o autorizzazione assente, nulla da fare', giorno=giorno)
        return None
    auth = json.loads(f.read_text())
    scadenze = {g: int(v) for g, v in (col.get('scadenze_per_giorno_utc') or {}).items()}
    if auth.get('expires_at_ms') not in set(scadenze.values()) | {col.get('fine_ms')} or giorno not in scadenze:
        raise Errore('autorizzazione diversa da quella del collaudo: non la tocco')
    if auth.get('daily_cap_usd') != quote[giorno] or auth.get('expires_at_ms') != scadenze[giorno]:
        auth['daily_cap_usd'] = quote[giorno]
        auth['expires_at_ms'] = scadenze[giorno]
        _scrivi_auth(host, auth)
    reg.log('collaudo', 'quota del giorno applicata', giorno=_utc(int(giorno)), tetti=quote[giorno])
    return quote[giorno]


SCANNER_MIN_MERCATI = 25           # come la sonda: al piu' 2 mercati senza dati in un giro
SCANNER_MAX_ETA_MS = 2 * 15 * 60_000 + 5 * 60_000     # due giri V3 + 5 minuti


def _scanner_sano(an, inizio_ms, now_ms):
    """V3: ultima scansione successiva all'avvio del collaudo, recente e con copertura valida (None = sana)."""
    sc = an.get('last_scan')
    if not isinstance(sc, dict) or type(sc.get('at_ms')) is not int:
        return 'nessuna scansione registrata'
    if sc['at_ms'] < inizio_ms:
        return 'ultima scansione precedente all\'avvio del collaudo'
    if now_ms - sc['at_ms'] > SCANNER_MAX_ETA_MS:
        return f'ultima scansione vecchia di {(now_ms - sc["at_ms"]) // 60_000} minuti'
    if (sc.get('scanned') or 0) < SCANNER_MIN_MERCATI:
        return f'copertura dello scanner insufficiente ({sc.get("scanned")}/27)'
    return None


def _verifica_v3(host, reg, col, an, now, ultimo):
    """Collaudo V3: lo scanner decide la salute; le chiamate AI si verificano a parte e non fermano mai il collaudo
    (scanner_no_setup e' un risultato valido: nessun setup = nessuna spesa)."""
    if an.get('status') in ('starved', 'no_cycle'):
        reg.log('collaudo', 'verifica V3 NON superata: runner senza analisi per guasto', analisi=an)
        termina_collaudo(host, reg, motivo=f'analisi dei mercati non verificata dal vivo ({an.get("status")})')
        return 'fermato'
    ai = an.get('last_ai_ms')
    if type(ai) is int and ai >= col['inizio_ms'] and not col.get('ai_verificata_dal_vivo'):
        col['ai_verificata_dal_vivo'] = adesso()
        col['verifica_ai'] = {k: an.get(k) for k in ('last_ai_ms', 'last_analysed', 'last_reasons')}
        reg.log('collaudo', 'VERIFICATO DAL VIVO: chiamate AI sui candidati dello scanner', **col['verifica_ai'])
    if not col.get('verificato_dal_vivo'):
        motivo = _scanner_sano(an, col['inizio_ms'], now)
        if motivo is None:
            col['verificato_dal_vivo'] = adesso()
            col['verifica'] = {k: an.get(k) for k in ('status', 'last_cycle_ms', 'last_scan', 'last_analysed', 'cycles')}
            reg.log('collaudo', 'VERIFICATO DAL VIVO: lo scanner V3 analizza i mercati', **col['verifica'])
        elif ultimo:
            reg.salva(collaudo=col)
            reg.log('collaudo', 'verifica V3 NON superata: collaudo fermato', motivo=motivo, analisi=an)
            termina_collaudo(host, reg, motivo=f'scanner V3 non verificato dal vivo: {motivo}')
            return 'fermato'
        else:
            reg.salva(collaudo=col)
            reg.log('collaudo', 'verifica V3: scanner non ancora verificato', motivo=motivo)
            return 'in attesa'
    if ultimo and not col.get('ai_verificata_dal_vivo'):
        col['ai_verifica_nota'] = 'nessun candidato analizzato dall\'AI nelle prime ore: scanner sano, collaudo prosegue'
        reg.log('collaudo', 'verifica V3: AI non ancora chiamata (nessun candidato), il collaudo PROSEGUE')
    reg.salva(collaudo=col)
    return 'verificato'


def collaudo_verifica(host, reg):
    """Timer dopo la ripartenza: il runner deve analizzare davvero; altrimenti, all'ultimo controllo, si ferma."""
    s = reg.stato()
    col = dict(s.get('collaudo') or {})
    v3 = col.get('motivo_ripartenza') == 'collaudo PAPER della V3'
    fatto = col.get('verificato_dal_vivo') and (not v3 or col.get('ai_verificata_dal_vivo'))
    if not col.get('avviato_utc') or col.get('terminato_utc') or fatto:
        return 'nulla da fare'
    st = evx_stato(host)
    an = st.get('analisi_mercati') or {}
    now = _ora_ms(host)
    ultimo = now >= col['inizio_ms'] + VERIFICA_DOPO_MIN[-1] * 60_000
    if v3:
        return _verifica_v3(host, reg, col, an, now, ultimo)
    if an.get('status') == 'ok' and (an.get('last_analysed') or 0) > 0:
        col['verificato_dal_vivo'] = adesso()
        col['verifica'] = {k: an.get(k) for k in ('last_cycle_ms', 'last_analysed', 'last_reasons', 'cycles')}
        reg.salva(collaudo=col)
        reg.log('collaudo', 'VERIFICATO DAL VIVO: il runner analizza i mercati', **col['verifica'])
        return 'verificato'
    if an.get('status') in ('starved', 'no_cycle') or ultimo:
        reg.log('collaudo', 'verifica dal vivo NON superata: collaudo fermato', analisi=an)
        termina_collaudo(host, reg, motivo=f'analisi dei mercati non verificata dal vivo ({an.get("status")})')
        return 'fermato'
    reg.log('collaudo', 'verifica dal vivo: primo giro non ancora concluso', analisi=an.get('status'))
    return 'in attesa'


def correggi_pipeline(host, reg):
    """Comando unico: ferma il collaudo cieco, installa la correzione (uscite riavviate per prime e verificate sane,
    poi il runner), prova la catena e le uscite senza spesa, riparte con 48 ore effettive e la stessa spesa massima
    complessiva."""
    attesi = ATTESI_PIPELINE
    s = reg.stato()
    if s.get('evx_stage') == attesi['stage_nuovo'] and s.get(attesi['registro']):
        raise Errore('la correzione della pipeline risulta gia\' installata')
    if s.get('evx_stage') != attesi['stage_base'] or not s.get('pacing_utc'):
        raise Errore('punto di partenza inatteso: serve il Budget Pacing (stage 19e4) installato')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    for rel, h in FILE_PIPELINE.items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    st = evx_stato(host)
    pb = []
    if st.get('mode') != 'PAPER' or st.get('execution_authorized') is not False:
        pb.append('non PAPER')
    if (st.get('capitale_posizioni') or {}).get('open_positions') != []:
        pb.append('posizioni EVX aperte')
    if not (st.get('uscite') or {}).get('exit_service_healthy'):
        pb.append('uscite non sane')
    if str(((st.get('ai') or {}).get('spend_usd') or {}).get('total')) not in ('0', '0.0', '0.00'):
        pb.append('spesa AI gia\' presente: il tetto complessivo va ricalcolato dal proprietario')
    if pb:
        raise Errore(f'correzione rifiutata, nulla toccato: {pb}')
    # preflight ufficiale PRIMA di fermare il collaudo: con RAM o disco insufficienti non si tocca nulla
    pf = host.run(['/usr/bin/python3', '-I', str(host.p(f'/opt/{attesi["stage_base"]}/evolution-x/install/evx_install.py')),
                   'preflight'], check=False)
    if pf.returncode:
        raise Errore('preflight ufficiale EVX non superato (RAM, disco o sistema): nulla toccato, il collaudo '
                     'resta com\'e\'. Riprovare fra qualche minuto (fuori dai picchi del forecast).\n' + pf.stdout[-800:])
    col = dict(s.get('collaudo') or {})
    if col.get('avviato_utc') and not col.get('terminato_utc'):
        termina_collaudo(host, reg, motivo='correzione della pipeline: 0 mercati analizzati (tabella contratti)')
    installa_evx(host, reg, attesi={**attesi, 'file': FILE_PIPELINE})
    prova = prova_pipeline(host, reg)
    return riparti_collaudo(host, reg, prova)


def _spesa_precedente(host, spesa):
    """Spesa AI gia' registrata (registro della run: totale e oggi UTC, per AI) che la ripartenza CONSERVA: nulla si
    azzera. Rifiuta solo se non leggibile o a meno di 30 minuti dalla mezzanotte UTC (il conto di 'oggi' cambierebbe
    fra il controllo e l'autorizzazione)."""
    from decimal import Decimal, InvalidOperation
    try:
        tot, oggi_usd = Decimal(str(spesa.get('total'))), Decimal(str(spesa.get('day')))
        per = {p: {'totale': Decimal(str((v or {}).get('total'))), 'oggi': Decimal(str((v or {}).get('day')))}
               for p, v in (spesa.get('by_provider') or {}).items()}
    except (InvalidOperation, TypeError, AttributeError):
        return {}, ['spesa AI non leggibile']
    if tot == 0 and oggi_usd == 0:
        return {}, []
    if (not set(per) <= {'deepseek', 'claude'} or sum(v['totale'] for v in per.values()) != tot
            or sum(v['oggi'] for v in per.values()) != oggi_usd or any(v['oggi'] > v['totale'] for v in per.values())):
        return {}, [f'spesa AI non coerente nel registro ({spesa})']
    if GIORNO_MS - _ora_ms(host) % GIORNO_MS < 30 * 60_000:
        return {}, ['a meno di 30 minuti dalla mezzanotte UTC con spesa gia\' registrata: riprovare dopo le 00:00 UTC']
    return per, []


def quote_con_spesa_precedente(quote, inizio_ms, precedente):
    """Tetto complessivo CONSERVATO (01/12): per ogni AI spesa precedente + nuova spesa <= somma delle quote (2 giorni
    pieni: 3,00 USD in tutto). La spesa di OGGI la conta gia' il Credit Guardian nella quota di oggi (stesso registro
    per tutta la run); quella dei giorni precedenti, e l'eventuale eccedenza di oggi sulla quota di oggi, si tolgono
    dalle quote dei giorni successivi, dall'ultimo all'indietro. Restituisce (quote, conto)."""
    from decimal import Decimal, ROUND_FLOOR
    oggi = str(inizio_ms // GIORNO_MS * GIORNO_MS)
    nuove = {g: dict(v) for g, v in quote.items()}
    conto = {}
    for prov in ('deepseek', 'claude'):
        p = precedente.get(prov) or {}
        tot, di_oggi = Decimal(str(p.get('totale', '0'))), Decimal(str(p.get('oggi', '0')))
        q_oggi = Decimal(nuove[oggi][prov])
        da_togliere = (tot - di_oggi) + max(Decimal(0), di_oggi - q_oggi)
        resto = da_togliere
        for g in sorted(nuove, key=int, reverse=True):
            if g == oggi or resto <= 0:
                continue
            q = Decimal(nuove[g][prov])
            t = min(q, resto)
            nuove[g][prov] = str((q - t).quantize(Decimal('0.000001'), rounding=ROUND_FLOOR))
            resto -= t
        if resto > 0:
            raise Errore(f'spesa precedente di {prov} ({tot} USD) oltre il tetto del collaudo: decide il proprietario')
        conto[prov] = {'gia_speso_usd': str(tot), 'di_cui_oggi_usd': str(di_oggi), 'tolto_dalle_quote_usd': str(da_togliere)}
    return nuove, conto


def riparti_dopo_sonda(host, reg):
    """01/12: correzione installata ma sonda fallita (giro caduto nei primi 20 s di un intervallo del runner). Rifa' il
    CONTROLLO PRE-AVVIO (mai aggirato) e SOLO se superato riparte con 48 ore effettive, stesse quote e stesso tetto
    complessivo. Nessuna installazione e nessun riavvio delle uscite: solo il runner, in pausa, come in ogni ripartenza."""
    attesi = ATTESI_PIPELINE
    s = reg.stato()
    corrente = Path(os.readlink(host.p('/opt/superbot-evx-current'))).name
    if s.get('evx_stage') != attesi['stage_nuovo'] or not s.get(attesi['registro']) or corrente != attesi['stage_nuovo']:
        raise Errore(f'serve la correzione della pipeline installata ({attesi["stage_nuovo"]}); stage corrente {corrente}')
    col = s.get('collaudo') or {}
    if not col.get('terminato_utc'):
        raise Errore('collaudo in corso: nessuna ripartenza')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    st = evx_stato(host)
    pm = st.get('pausa_mandato') or {}
    pb = []
    if st.get('mode') != 'PAPER' or st.get('execution_authorized') is not False:
        pb.append('non PAPER')
    if (st.get('capitale_posizioni') or {}).get('open_positions') != []:
        pb.append('posizioni EVX aperte')
    if not (st.get('uscite') or {}).get('exit_service_healthy'):
        pb.append('uscite non sane')
    precedente, pbs = _spesa_precedente(host, ((st.get('ai') or {}).get('spend_usd') or {}))
    pb += pbs
    if precedente and not pbs:
        ora = _ora_ms(host)
        try:                                        # oltre il tetto: rifiutato PRIMA della sonda, nulla toccato
            quote_con_spesa_precedente(quote_giornaliere(ora, ora + COLLAUDO['ore'] * 3600 * 1000), ora, precedente)
        except Errore as exc:
            pb.append(str(exc))
    if pm.get('paused') is not True or pm.get('ai_budget_authorized') is not False:
        pb.append('EVX non in pausa senza autorizzazione di spesa')
    if pb:
        raise Errore(f'ripartenza rifiutata, nulla toccato: {pb}')
    prova = prova_pipeline(host, reg)               # controllo pre-avvio: se fallisce, tutto resta in pausa
    return riparti_collaudo(host, reg, prova, precedente=precedente)


# ---------------------------------------------------------------- 02/12: Evolution X V3 sperimentale
# Indirizzo del proprietario del 02/12: un bot completo e intraprendente da collaudare in PAPER. Codice V3 (scanner sui
# 27 mercati ogni 15 minuti, DeepSeek sui migliori candidati con attesa di 90 s, selettivita' per esposizione, stop ATR,
# target per setup, Ghost per setup, Forecast consultivi, copertura parziale del radar, correzione E8) sopra la
# pipeline c7d28192. La STRATEGIA V3 e' una versione di Live Evolution registrata nel journal (genitore V2, rollback
# a V2 senza reset); rischio, leva, margini, capitale, Guardian, budget AI, mercati e modello NON cambiano.
# Si riavviano i servizi i cui file cambiano: uscite (per prime, verificate sane), runner, observer, intel, dashboard.
ATTESI_V3 = {
    'commit_base': 'c7d28192855df6d846e9d33fce98e7c656290db7',
    'albero_base': '76b07ddd76381d70c26020fbaf5b59f78bd9b376',
    'albero_nuovo': 'd478239a25572a5f8e062e2ad3a127504d0123a5',
    'commit_nuovo': 'a136309796b47a86241a2bb71ca46dfccd9f03b9',
    'stage_base': 'superbot-evx-stage-85620ed4036602f6',
    'stage_nuovo': 'superbot-evx-stage-b94a01eb9ee2e8c8',
    'data_commit': '1796169600 +0000',
    'sorgente_base': '/root/evx-src-c7d2819',
    'sorgente_nuova': '/root/evx-src-a136309',
    'patch': 'v3/evx-v3-20261202.patch',
    'messaggio': 'v3/messaggio-commit.txt',
    'ops': 'v3/superbot-evx-ops',
    'collector': 'v3/collector.py',
    'ops_prima': '/root/superbot-transizione/ops-prima-8562',
    'chiave': False,
    'registro': 'v3_utc',
    'mandato_ammesso': True,
    'riavvia': ('superbot-evx-brain-exit.service', 'superbot-evx-brain-runner.service', 'superbot-evx-observer.service',
                'superbot-evx-intel.service', 'superbot-evx-dashboard-publisher.service'),
}
FILE_V3 = {
    'v3/evx-v3-20261202.patch': '12917f8db326689501e4aca7da6127c534d083535b11a2bbdb1e7316550be9f0',
    'v3/messaggio-commit.txt': 'f9e8b236e3f8708be9e46642baab1794bc510c75337896709e8757a507e1ade4',
    'v3/superbot-evx-ops': '0697389f0e65b4c0ebec9a74be4053d5dc4779c47e0b81539033fd369ad3da56',
    'v3/collector.py': '2acab72fb8f9810bbedace37d9c6228b8c78b66b870544ef58e6a323cd10a3d5',
    'v3/strategia-v3.json': '5342ed57729b759d4ac19f748cddc28974bb5af876a85215073288b4d771ceec',
    'v3/statistiche_collaudo.py': 'd42b87c3595469bd60608f467bb8acdde3a2fc7317e5af215ecd454f18552c19',
    'v3/ricostruisci_operazioni.py': '70609465c1a0b05045f94ec6ee8d84e7ac775cda060e855690aa78c2da458dfc',
}
V3_PROPOSTA = 'e3c0de0302'
STRATEGIA_ATTESA_S = 120
CICLO_V3_MS = 15 * 60_000


def _proposta_v3():
    d = json.loads((HERE / 'v3/strategia-v3.json').read_text())
    if d.get('id') != V3_PROPOSTA or d.get('version') != 'V3' or d.get('parent') != 'V2':
        raise Errore('proposta V3 del pacchetto inattesa')
    return d


def _scrivi_run(host, nome, obj, mode=0o640):
    """File nella cartella della run, con proprietario e gruppo della run (il runner lo legge e lo cancella)."""
    run = host.p(RUN_EVX)
    st = run.stat()
    dst = run / nome
    dst.parent.mkdir(mode=0o750, exist_ok=True)
    if dst.parent != run:
        host.chown(dst.parent, st.st_uid, st.st_gid)
    tmp = dst.with_name('.' + dst.name + '.nuovo')
    tmp.write_text(json.dumps(obj, sort_keys=True, indent=1))
    os.chmod(tmp, mode)
    host.chown(tmp, st.st_uid, st.st_gid)
    os.replace(tmp, dst)
    return dst


def versioni_journal(host):
    """Sola lettura del journal della run: (versione attiva, versioni registrate). Stessa regola del runner
    (strategy_versions.read_registry): attiva = ultimo strategy_switch verso una versione registrata; base = V2.
    None se il journal non c'e' o non e' leggibile."""
    import sqlite3
    db = host.p(RUN_EVX + '/journal.db')
    if not db.is_file():
        return None
    try:
        con = sqlite3.connect(db.as_uri() + '?mode=ro', uri=True, timeout=10)
        try:
            righe = con.execute("SELECT kind, payload_json FROM v3_events WHERE kind IN "
                                "('strategy_version', 'strategy_switch') ORDER BY seq").fetchall()
        finally:
            con.close()
    except sqlite3.Error:
        return None
    attiva, registrate = 'V2', {'V2'}
    for kind, raw in righe:
        try:
            pl = json.loads(raw)
        except ValueError:
            continue
        if kind == 'strategy_version' and isinstance(pl.get('version'), str):
            registrate.add(pl['version'])
        elif kind == 'strategy_switch' and pl.get('to') in registrate:
            attiva = pl['to']
    return attiva, registrate


def _ritira_richiesta(host, reg):
    """Una richiesta non applicata in tempo si RITIRA: non deve poter cambiare strategia piu' tardi, a sorpresa."""
    f = host.p(RUN_EVX) / 'strategy_request.json'
    try:
        f.unlink()
        reg.log('v3', 'richiesta di strategia non applicata in tempo: ritirata')
    except FileNotFoundError:
        pass


def _richiesta_strategia(host, reg, richiesta, attesa_versione):
    """Scrive strategy_request.json e attende che il runner lo applichi (fra due tick, anche in pausa). L'esito vero
    e' la versione attiva nel journal: un timeout o un esito ambiguo si risolvono leggendolo, mai ripetendo alla cieca."""
    run = host.p(RUN_EVX)
    if (run / 'strategy_request.json').exists():
        raise Errore('c\'e\' gia\' una richiesta di strategia in attesa del runner')
    try:
        (run / 'strategy_result.json').unlink()
    except FileNotFoundError:
        pass
    _scrivi_run(host, 'strategy_request.json', richiesta)
    ok = _attendi(host, lambda: (run / 'strategy_result.json').exists() and not (run / 'strategy_request.json').exists(),
                  STRATEGIA_ATTESA_S)
    if not ok:
        _ritira_richiesta(host, reg)
        v = versioni_journal(host)
        if v is not None and v[0] == attesa_versione:
            reg.log('v3', 'versione di strategia attiva (verificata nel journal)', a=attesa_versione)
            return {'ok': True, 'to': attesa_versione, 'da_journal': True}
        raise Errore('il runner non ha applicato la richiesta di strategia entro '
                     f'{STRATEGIA_ATTESA_S} s (richiesta ritirata, nulla cambiato; runner attivo? vedi '
                     'superbot-evx-ops stato). Si riprende con lo stesso comando.')
    res = json.loads((run / 'strategy_result.json').read_text())
    if res.get('ok') is not True or res.get('to') != attesa_versione:
        raise Errore(f'richiesta di strategia rifiutata dal runner: {json.dumps(res)[:300]}')
    reg.log('v3', 'versione di strategia attiva', da=res.get('from'), a=res.get('to'))
    return res


def _id_richiesta(host):
    """Identificativo nuovo a ogni richiesta (l'evento strategy_switch del journal ha l'id nel suo nome)."""
    return os.urandom(5).hex()


def _sha_obj(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def _runner_fermo_sano(b):
    """Runner vivo dopo l'attivazione. 02/12 12:04 (passa-a-v3 FERMATO a torto): in pausa e SENZA budget AI il runner
    dichiara 'halted' con motivo evx_budget_locked (nessuna chiamata possibile): e' lo stato atteso e sicuro, non un
    guasto. Ogni altro 'halted' (uscite non sane, perdita giornaliera, mandato, errore) resta un rifiuto."""
    st, err = b.get('state'), str(b.get('last_error') or '')
    if st in ('paused', 'running'):
        return True
    return st == 'halted' and err.split(';')[0] in ('halted:evx_budget_locked', 'halted:budget_locked')


def installa_v3(host, reg):
    """Comando unico (dopo la fine del collaudo V2): installa il codice V3, prova la catena V3 senza spesa con la
    sonda (versione V3 applicata a una run di laboratorio con il percorso vero) e attiva la strategia V3 nella run.
    Alla fine EVX resta in PAUSA con budget AI zero: il collaudo V3 parte solo con ``collaudo-v3``."""
    attesi = ATTESI_V3
    s = reg.stato()
    corrente = Path(os.readlink(host.p('/opt/superbot-evx-current'))).name
    # RIPRESA (02/12): codice V3 gia' installato ma sonda o attivazione fallite -> si rifanno SOLO sonda e attivazione,
    # con EVX ancora in pausa, budget zero e senza posizioni; nessuna reinstallazione, nessun reset
    riprendi = bool(s.get(attesi['registro'])) and s.get('evx_stage') == attesi['stage_nuovo'] \
        and corrente == attesi['stage_nuovo']
    if s.get('v3_attiva_utc'):
        raise Errore('la V3 risulta gia\' installata e attiva')
    if s.get(attesi['registro']) and not riprendi:
        raise Errore(f'stato incoerente: V3 registrata ma stage corrente {corrente}')
    if not riprendi and (s.get('evx_stage') != attesi['stage_base'] or not s.get('pipeline_utc')):
        raise Errore(f'punto di partenza inatteso: serve la pipeline {attesi["stage_base"]} installata')
    col = dict(s.get('collaudo') or {})
    if col.get('avviato_utc') and not col.get('terminato_utc'):
        raise Errore(f'collaudo PAPER V2 in corso (fine {col.get("fine")}): la V3 si installa dopo la fine del collaudo '
                     '(o dopo collaudo-ferma, se il proprietario decide di fermarlo prima)')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    for rel, h in FILE_V3.items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    prop = _proposta_v3()
    if _sha_obj(prop['overlay']) != prop.get('overlay_sha'):
        raise Errore('proposta V3 alterata')
    if riprendi:
        cond = evx_condizioni(evx_stato(host))
        cond.pop('mandato_non_approvato', None)
        if not all(cond.values()):
            raise Errore(f'ripresa rifiutata: EVX non e\' in pausa/PAPER/budget zero/senza posizioni: {cond}')
        reg.log('v3', 'RIPRESA: codice V3 gia\' installato, si rifanno sonda e attivazione', stage=corrente)
    else:
        installa_evx(host, reg, attesi={**attesi, 'file': FILE_V3})
    # la proposta nella run: la sonda la applica a una run di LABORATORIO con il vero apply_request
    _scrivi_run(host, f'strategy_proposals/{V3_PROPOSTA}.json', prop)
    prova = prova_pipeline(host, reg, proposta=V3_PROPOSTA, ciclo_ms=CICLO_V3_MS)
    if prova.get('strategy_active') != 'V3' or not prova.get('v3'):
        raise Errore(f'la sonda non ha provato la V3: {json.dumps({k: prova.get(k) for k in ("strategy_active", "v3")})}')
    ora = _ora_ms(host)
    v = versioni_journal(host)
    if v is not None and v[0] == 'V3':
        reg.log('v3', 'strategia V3 gia\' attiva nel journal: nessuna nuova richiesta')
    elif v is not None and 'V3' in v[1]:
        # gia' registrata (tentativo precedente applicato a meta'): si attiva, non si registra di nuovo
        _richiesta_strategia(host, reg, {'proposal': dict(prop, id=_id_richiesta(host), action='activate',
                                                          parent=v[0], changes=[], created_ms=ora),
                                         'approved_by': 'proprietario (transizione v3, ripresa)',
                                         'approved_at_ms': ora, 'reason': 'Evolution X V3: ripresa dell\'attivazione'},
                             'V3')
    else:
        _richiesta_strategia(host, reg, {'proposal': prop, 'approved_by': 'proprietario (transizione v3)',
                                         'approved_at_ms': ora, 'reason': 'Evolution X V3 sperimentale (02/12/2026)'},
                             'V3')
    if not _attendi(host, lambda: _runner_fermo_sano(_battito_runner(host)), 120):
        b = _battito_runner(host)
        raise Errore(f'runner in stato inatteso dopo l\'attivazione della V3: {b.get("state")} {b.get("last_error")}')
    reg.salva(v3_attiva_utc=adesso(), v3_prova=prova.get('v3'))
    reg.log('v3', 'V3 INSTALLATA, PROVATA E ATTIVA: EVX in pausa, budget AI zero', stage=attesi['stage_nuovo'],
            prova=prova.get('v3'))
    return prova


def collaudo_v3(host, reg, prova=None):
    """Collaudo PAPER della V3 (richiede l'autorizzazione di spesa del proprietario): controllo pre-avvio V3 rifatto,
    poi 48 ore effettive con gli stessi tetti giornalieri del collaudo V2 (1,00 + 0,50 USD; 3,00 USD complessivi).
    La spesa di OGGI gia' registrata resta nel conto della quota di oggi (stesso Credit Guardian)."""
    s = reg.stato()
    if not s.get('v3_utc') or not s.get('v3_attiva_utc'):
        raise Errore('V3 non installata o non attiva: prima il comando v3')
    corrente = Path(os.readlink(host.p('/opt/superbot-evx-current'))).name
    if corrente != ATTESI_V3['stage_nuovo']:
        raise Errore(f'stage corrente {corrente}: non e\' la V3')
    col = s.get('collaudo') or {}
    if col.get('avviato_utc') and not col.get('terminato_utc'):
        raise Errore('collaudo in corso: nessun nuovo avvio')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    st = evx_stato(host)
    pm = st.get('pausa_mandato') or {}
    pb = []
    if st.get('mode') != 'PAPER' or st.get('execution_authorized') is not False:
        pb.append('non PAPER')
    if not (st.get('uscite') or {}).get('exit_service_healthy'):
        pb.append('uscite non sane')
    if pm.get('paused') is not True or pm.get('ai_budget_authorized') is not False:
        pb.append('EVX non in pausa senza autorizzazione di spesa')
    per, pbs = _spesa_precedente(host, ((st.get('ai') or {}).get('spend_usd') or {}))
    pb += pbs
    if pb:
        raise Errore(f'collaudo V3 rifiutato, nulla toccato: {pb}')
    # solo la spesa di OGGI (stesso registro giornaliero); i giorni del collaudo V2 non riducono il collaudo V3
    oggi = {p: {'totale': v['oggi'], 'oggi': v['oggi']} for p, v in per.items() if v['oggi'] > 0}
    if prova is None:                                           # controllo pre-avvio V3: se fallisce, resta in pausa
        prova = prova_pipeline(host, reg, proposta=V3_PROPOSTA, ciclo_ms=CICLO_V3_MS)
    if prova.get('strategy_active') != 'V3' or not prova.get('v3') or not prova.get('ok'):
        raise Errore('la sonda non ha provato la V3: collaudo non avviato')
    return riparti_collaudo(host, reg, prova, precedente=oggi or None, motivo='collaudo PAPER della V3')


RAPPORTO_V2_DIR = '/var/lib/superbot-transizione-esito'
ATTESA_POSIZIONI_S = 12 * 3600           # chiusura NATURALE delle posizioni (stop/target/trailing): al massimo 12 ore
PASSO_POSIZIONI_S = 60


def rapporto_v2(host, reg):
    """Sola lettura, prima di terminare la V2: statistiche del collaudo e ricostruzione delle operazioni (stessi script
    gia' verificati), eseguiti come superbot-evx-brain. Il rapporto non blocca mai il passaggio."""
    col = reg.stato().get('collaudo') or {}
    dal = int(col.get('inizio_ms') or 0)
    out = {'schema': 'evx-rapporto-v2', 'utc': adesso(), 'dal_ms': dal, 'collaudo': col}
    for nome, rel in (('statistiche', 'v3/statistiche_collaudo.py'), ('operazioni', 'v3/ricostruisci_operazioni.py')):
        r = host.run(['sh', '-c', f'cd / && exec runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - '
                      f'{dal} < {HERE / rel}'], check=False, timeout=300)
        try:
            out[nome] = json.loads(r.stdout)
        except ValueError:
            out[nome] = {'errore': f'rc {r.returncode}', 'stderr': (r.stderr or '')[-300:]}
    dst = host.p(RAPPORTO_V2_DIR) / f'rapporto-v2-{adesso()}.json'
    dst.parent.mkdir(mode=0o755, exist_ok=True)
    dst.write_text(json.dumps(out, default=str, indent=1))
    os.chmod(dst, 0o644)
    reg.salva(rapporto_v2=str(dst))
    reg.log('v2', 'rapporto finale della V2 (sola lettura)', file=str(dst),
            riepilogo=(out.get('statistiche') or {}).get('riepilogo'))
    return dst


def attendi_posizioni_chiuse(host, reg):
    """EVX in pausa: nessuna nuova apertura; le uscite continuano. Si attende la chiusura NATURALE (mai forzata)."""
    inizio = host.orologio()
    ultimo_log = -1e9
    while True:
        st = evx_stato(host)
        aperte = (st.get('capitale_posizioni') or {}).get('open_positions')
        if aperte == []:
            return 0
        if not (st.get('uscite') or {}).get('exit_service_healthy'):
            raise Errore('servizio delle uscite non sano mentre si attende la chiusura delle posizioni: verificare subito')
        if host.orologio() - inizio >= ATTESA_POSIZIONI_S:
            raise Errore(f'posizioni ancora aperte dopo {ATTESA_POSIZIONI_S // 3600} ore (nessuna chiusura forzata): '
                         'la V2 resta terminata in pausa; rilanciare passa-a-v3 per riprendere')
        if host.orologio() - ultimo_log >= 600:
            ultimo_log = host.orologio()
            reg.log('v3', 'attesa della chiusura naturale delle posizioni', aperte=len(aperte or []),
                    simboli=[x.get('symbol') for x in (aperte or []) if isinstance(x, dict)])
        host.sleep(PASSO_POSIZIONI_S)


def passa_a_v3(host, reg):
    """COMANDO UNICO (autorizzazione del proprietario del 02/12): rapporto V2 -> fine anticipata della V2 -> attesa
    della chiusura naturale delle posizioni -> backup verificato, installazione V3 (uscite per prime), sonda senza spesa,
    attivazione della strategia V3 -> collaudo PAPER V3 di 48 ore (3,00 USD massimi, stessi tetti giornalieri).
    Riprendibile: rilanciato dopo un'interruzione, salta i passi gia' fatti."""
    s = reg.stato()
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    for rel, h in FILE_V3.items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    col = dict(s.get('collaudo') or {})
    if col.get('motivo_ripartenza') == 'collaudo PAPER della V3' and not col.get('terminato_utc'):
        raise Errore('collaudo V3 gia\' in corso')
    if not s.get('v3_utc') and s.get('evx_stage') != ATTESI_V3['stage_base']:
        raise Errore(f'punto di partenza inatteso: stage {s.get("evx_stage")}')
    if col.get('avviato_utc') and not col.get('terminato_utc'):
        try:
            rapporto_v2(host, reg)
        except Exception as exc:                                # il rapporto non blocca mai il passaggio
            reg.log('v2', 'rapporto della V2 non prodotto', errore=str(exc)[:200])
        termina_collaudo(host, reg, motivo='fine anticipata: passaggio alla V3 (decisione del proprietario 02/12)')
    attendi_posizioni_chiuse(host, reg)
    prova = None
    if not reg.stato().get('v3_attiva_utc'):
        prova = installa_v3(host, reg)
    return collaudo_v3(host, reg, prova=prova)


TETTO_V3_MASSIMO = '3.50'          # autorizzazione del proprietario del 02/12 (da 3,00)


def budget_v3_oggi_pieno(host, reg, tetto=TETTO_V3_MASSIMO):
    """02/12 (autorizzazione del proprietario): tetto complessivo del collaudo V3 portato a ``tetto`` (max 3,50 USD) e
    DeepSeek di OGGI al tetto giornaliero pieno (1,00 USD, spesa V2 di oggi compresa). Le quote dei giorni successivi
    NON cambiano; se la somma supererebbe il tetto, si riduce solo la quota di Claude di OGGI (mai sotto la sua spesa
    di oggi). Nessun riavvio: il runner rilegge l'autorizzazione a ogni chiamata (minimo fra file e tetti di avvio,
    1,00 + 0,50). Credit Guardian, contabilita', timer e durata invariati."""
    from decimal import Decimal, ROUND_FLOOR
    s = reg.stato()
    col = dict(s.get('collaudo') or {})
    if col.get('motivo_ripartenza') != 'collaudo PAPER della V3' or not col.get('avviato_utc') or col.get('terminato_utc'):
        raise Errore('nessun collaudo V3 in corso')
    if Decimal(tetto) > Decimal(TETTO_V3_MASSIMO):
        raise Errore(f'tetto oltre quello autorizzato ({TETTO_V3_MASSIMO} USD)')
    ora = _ora_ms(host)
    oggi = str(ora // GIORNO_MS * GIORNO_MS)
    quote = {g: dict(v) for g, v in col['quote_per_giorno_utc'].items()}
    if oggi not in quote:
        raise Errore('oggi non e\' un giorno del collaudo')
    if GIORNO_MS - ora % GIORNO_MS < 30 * 60_000:
        raise Errore('a meno di 30 minuti dalla mezzanotte UTC: lasciare agire il timer della quota')
    st = evx_stato(host)
    pm = st.get('pausa_mandato') or {}
    if pm.get('ai_budget_authorized') is not True or st.get('mode') != 'PAPER':
        raise Errore('autorizzazione di spesa del collaudo non attiva')
    try:
        spesa = {p: Decimal(str(((st.get('ai') or {}).get('spend_usd') or {}).get('by_provider', {}).get(p, {}).get('day', '0')))
                 for p in ('deepseek', 'claude')}
    except Exception:
        raise Errore('spesa di oggi non leggibile')
    prima = {g: dict(v) for g, v in quote.items()}
    quote[oggi]['deepseek'] = COLLAUDO['deepseek']
    q6 = Decimal('0.000001')
    totale = sum(Decimal(v) for d in quote.values() for v in d.values())
    if totale > Decimal(tetto):
        nuova = Decimal(quote[oggi]['claude']) - (totale - Decimal(tetto))
        if nuova < spesa['claude'] + Decimal('0.01'):
            raise Errore(f'impossibile restare entro {tetto} USD senza ridurre i giorni successivi')
        quote[oggi]['claude'] = str(nuova.quantize(q6, rounding=ROUND_FLOOR))
    totale = sum(Decimal(v) for d in quote.values() for v in d.values())
    for g, d in quote.items():
        if g != oggi and d != prima[g]:
            raise Errore('quote dei giorni successivi modificate: inatteso')
        for p, v in d.items():
            if Decimal(v) > Decimal(COLLAUDO[p]):
                raise Errore(f'quota {p} del giorno {g} oltre il tetto giornaliero')
    if totale > Decimal(tetto):
        raise Errore(f'totale {totale} oltre il tetto {tetto}')
    auth = json.loads(host.p(AUTH_EVX).read_text())
    if auth.get('daily_cap_usd') != prima[oggi]:
        raise Errore(f'autorizzazione corrente diversa dalla quota registrata di oggi: {auth.get("daily_cap_usd")}')
    auth['daily_cap_usd'] = quote[oggi]                      # stessa scadenza (mezzanotte UTC), stesso formato
    _scrivi_auth(host, auth)
    if json.loads(host.p(AUTH_EVX).read_text()).get('daily_cap_usd') != quote[oggi]:
        raise Errore('autorizzazione non scritta come atteso')
    storia = list(col.get('modifiche_budget') or [])
    storia.append({'utc': adesso(), 'tetto_prima': col.get('tetto_totale_usd'), 'tetto': tetto, 'oggi': oggi,
                   'quota_oggi_prima': prima[oggi], 'quota_oggi': quote[oggi],
                   'spesa_oggi_usd': {p: str(v) for p, v in spesa.items()},
                   'motivo': 'autorizzazione del proprietario 02/12: residuo DeepSeek di oggi subito disponibile'})
    col.update(quote_per_giorno_utc=quote, tetto_totale_usd=tetto, modifiche_budget=storia)
    reg.salva(collaudo=col)
    reg.log('collaudo', 'BUDGET V3 aggiornato senza riavvii', tetto=tetto, quota_oggi=quote[oggi],
            totale_quote=str(totale), spesa_oggi={p: str(v) for p, v in spesa.items()})
    return {'tetto': tetto, 'quota_oggi': quote[oggi], 'quote': quote, 'totale': str(totale),
            'scadenza_oggi_ms': auth.get('expires_at_ms')}


# ---------------------------------------------------------------- 02/12: dashboard (prezzi correnti, V2/V3, Fusion)
# Aggiornamento A CALDO della sola dashboard, a collaudo V3 in corso: nuovo stage che differisce dalla V3 installata
# SOLO in file della dashboard e del servizio intel (verificato sui file, non sulla parola). Si riavviano soltanto
# intel, publisher e web della dashboard; runner e uscite NON si riavviano (stesso processo prima e dopo, verificato),
# nessuna pausa, nessuna posizione toccata. I moduli che runner e uscite caricano piu' tardi sono identici byte per
# byte nei due stage. Errore: ritorno allo stage V3 riavviando solo gli stessi tre servizi.
ATTESI_DASH = {
    'commit_base': 'a136309796b47a86241a2bb71ca46dfccd9f03b9',
    'albero_base': 'd478239a25572a5f8e062e2ad3a127504d0123a5',
    'albero_nuovo': '4d6e689c5609a9383bc5351b97e114d8aa811aeb',
    'commit_nuovo': '335a4043667c3709a35711776e4cb88e3db6377e',
    'stage_base': 'superbot-evx-stage-b94a01eb9ee2e8c8',
    'stage_nuovo': 'superbot-evx-stage-981e218d0ffc958a',
    'data_commit': '1796227200 +0000',
    'sorgente_base': '/root/evx-src-a136309',
    'sorgente_nuova': '/root/evx-src-335a404',
    'patch': 'dash/evx-dash-20261202.patch',
    'messaggio': 'dash/messaggio-commit.txt',
    'ops': 'dash/superbot-evx-ops',
    'collector': 'dash/collector.py',
    'ops_prima': '/root/superbot-transizione/ops-prima-b94a',
    'chiave': False,
    'registro': 'dash_utc',
    'riavvia': ('superbot-evx-intel.service', 'superbot-evx-dashboard-publisher.service',
                'superbot-evx-dashboard-web.service'),
}
FILE_DASH = {
    'dash/evx-dash-20261202.patch': 'f1395b10a0249005f291ddcb929c20a7dd6d0cfa9e895ed5939c6798af6d86ed',
    'dash/messaggio-commit.txt': 'a431cdeb73cb73dff1a286c0ea1836aacd07c41c2b731291fb17c3e5df655a40',
    'dash/superbot-evx-ops': '98cfe25696918fe852e6771ddb63ebf28c74f4b2cefbaf86d3a2034a73e67967',
    'dash/collector.py': '2acab72fb8f9810bbedace37d9c6228b8c78b66b870544ef58e6a323cd10a3d5',
}
CAMBI_DASH = re.compile(r'evolution-x/(evx_dashboard_[a-z_]+|intel_marks|evx_intel_service|test_[a-z0-9_]+)\.py')
INTOCCABILI = ('superbot-evx-brain-runner.service', 'superbot-evx-brain-exit.service')


def _pid(host, unit):
    return show(host, unit, 'MainPID').get('MainPID')


def aggiorna_dashboard(host, reg):
    attesi = ATTESI_DASH
    s = reg.stato()
    if s.get(attesi['registro']):
        raise Errore('la dashboard aggiornata risulta gia\' installata')
    corrente = Path(os.readlink(host.p('/opt/superbot-evx-current'))).name
    if s.get('evx_stage') != attesi['stage_base'] or corrente != attesi['stage_base']:
        raise Errore(f'punto di partenza inatteso: serve la V3 {attesi["stage_base"]} (stage corrente {corrente})')
    if not s.get('protezioni') or show(host, UNITA_GUARDIA, 'ActiveState').get('ActiveState') != 'active':
        raise Errore('protezioni del laboratorio non attive')
    for rel, h in FILE_DASH.items():
        if sha256_file(HERE / rel) != h:
            raise Errore(f'pacchetto alterato: {rel}')
    st = evx_stato(host)
    if st.get('mode') != 'PAPER' or st.get('execution_authorized') is not False:
        raise Errore('EVX non in PAPER: nulla toccato')
    if not (st.get('uscite') or {}).get('exit_service_healthy'):
        raise Errore('uscite non sane: nulla toccato')
    pid0 = {u: _pid(host, u) for u in INTOCCABILI}
    if not all(pid0.values()) or '0' in pid0.values():
        raise Errore(f'runner o uscite non attivi: {pid0}')
    nuova = prepara_sorgente(host, reg, attesi)
    cambiati = [f for f in _git(host, nuova, 'diff', '--name-only', attesi['commit_base'], 'HEAD').splitlines() if f]
    fuori = [f for f in cambiati if not CAMBI_DASH.fullmatch(f)]
    if not cambiati or fuori:
        raise Errore(f'il nuovo stage cambia file fuori dalla dashboard: {fuori[:5]}')
    diverse = _confronta_unita(host, nuova)
    if diverse:
        raise Errore(f'le unita\' systemd cambierebbero ({diverse}): mi fermo')
    modi = allinea_permessi_sorgente(host, nuova)
    utenti = utenti_evx(host)
    reg.log('dashboard', 'stage nuovo limitato a dashboard e intel', file=cambiati)
    prev = host.p(attesi['ops_prima'])
    prev.mkdir(mode=0o700, exist_ok=True)
    ops = host.p('/usr/local/sbin/superbot-evx-ops')
    col = host.p('/usr/local/lib/superbot-evx-ops/collector.py')
    for f in (ops, col):
        if not (prev / f.name).exists():
            shutil.copy2(f, prev / f.name)
    reg.salva(evx_stage_prima=attesi['stage_base'])
    try:
        with _umask(UMASK_EVX):
            r = host.run(['/usr/bin/python3', '-I', str(nuova / 'evolution-x/install/evx_install.py'), 'install',
                          '--source', str(nuova)], check=False)
        try:
            ris = json.loads(r.stdout)
        except ValueError:
            ris = {'ok': False, 'stdout': r.stdout[-1500:], 'stderr': r.stderr[-800:]}
        if not ris.get('ok') or ris.get('stage') != attesi['stage_nuovo']:
            raise Errore(f'installazione dello stage non riuscita: {json.dumps(ris)[:1500]}')
        stage = host.p(f'/opt/{attesi["stage_nuovo"]}')
        pb = problemi_permessi_stage(stage, modi)
        if not pb and _hash_stage(stage, modi) != attesi['stage_nuovo']:
            pb = ['contenuto dello stage diverso dalla sorgente verificata']
        pb = pb or accesso_utenti(host, stage, utenti)
        if pb:
            raise Errore(f'stage nuovo non utilizzabile ({len(pb)} problemi): {pb[:3]}')
        for src, dst, mode in ((HERE / attesi['collector'], col, 0o644), (HERE / attesi['ops'], ops, 0o755)):
            tmp = dst.with_name('.' + dst.name + '.nuovo')
            shutil.copyfile(src, tmp)
            os.chmod(tmp, mode)
            host.chown(tmp, 0, 0)
            os.replace(tmp, dst)
        for u in attesi['riavvia']:
            riavvia(host, u, 180)
        if not _attendi(host, lambda: all(show(host, u, 'ActiveState').get('ActiveState') == 'active'
                                          for u in attesi['riavvia']), 120):
            raise Errore('intel o dashboard non attivi dopo il riavvio')
        if not _attendi(host, lambda: host.p(DASHBOARD_SOCK).exists(), 60):
            raise Errore('socket della dashboard assente')
        marks = host.p(RUN_EVX + '/intel/marks.json')
        if not _attendi(host, lambda: marks.is_file() and _ora_ms(host) - json.loads(marks.read_text()).get(
                'published_ms', 0) < 180_000, 180):
            raise Errore('il servizio intel non pubblica i prezzi correnti (intel/marks.json)')
        pid1 = {u: _pid(host, u) for u in INTOCCABILI}
        if pid1 != pid0:
            raise Errore(f'runner o uscite riavviati durante l\'aggiornamento: {pid0} -> {pid1}')
        st = evx_stato(host)
        if not (st.get('uscite') or {}).get('exit_service_healthy'):
            raise Errore('uscite non sane dopo l\'aggiornamento della dashboard')
    except Exception as exc:
        reg.log('dashboard', 'ERRORE: ritorno allo stage V3 (solo intel e dashboard)', errore=str(exc)[:600])
        rollback_evx(host, reg, attesi=attesi)
        raise
    reg.salva(**{attesi['registro']: adesso()}, evx_stage=attesi['stage_nuovo'])
    reg.log('dashboard', 'DASHBOARD AGGIORNATA a caldo: runner e uscite non riavviati', stage=attesi['stage_nuovo'],
            pid=pid0)
    return {'stage': attesi['stage_nuovo'], 'file': cambiati, 'pid_invariati': pid0}


def rollback_v3(host, reg):
    """Strategia di nuovo V2 per le NUOVE aperture (nessun reset, posizioni aperte con le loro regole). Il codice V3
    resta (con la V2 attiva si comporta come la V2); per tornare anche al codice: rollback-evx a EVX in pausa."""
    s = reg.stato()
    if not s.get('v3_attiva_utc'):
        raise Errore('V3 non attiva')
    ora = _ora_ms(host)
    prop = {'id': _id_richiesta(host), 'text': 'Rollback a V2', 'action': 'activate', 'version': 'V2', 'parent': 'V3',
            'overlay': {}, 'changes': [], 'rollback': True, 'created_ms': ora, 'overlay_sha': _sha_obj({})}
    res = _richiesta_strategia(host, reg, {'proposal': prop, 'approved_by': 'proprietario (transizione rollback-v3)',
                                           'approved_at_ms': ora, 'reason': 'Rollback a V2'}, 'V2')
    reg.salva(v3_attiva_utc=None, v3_rollback_utc=adesso())
    return res


def riattiva_v3(host, reg):
    s = reg.stato()
    if not s.get('v3_utc') or s.get('v3_attiva_utc'):
        raise Errore('V3 non installata o gia\' attiva')
    base = _proposta_v3()
    ora = _ora_ms(host)
    prop = {'id': _id_richiesta(host), 'text': 'Riattiva V3', 'action': 'activate', 'version': 'V3', 'parent': 'V2',
            'overlay': base['overlay'], 'changes': [], 'rollback': False, 'created_ms': ora,
            'overlay_sha': base['overlay_sha']}
    res = _richiesta_strategia(host, reg, {'proposal': prop, 'approved_by': 'proprietario (transizione riattiva-v3)',
                                           'approved_at_ms': ora, 'reason': 'Riattiva V3'}, 'V3')
    reg.salva(v3_attiva_utc=adesso())
    return res


# ---------------------------------------------------------------- copia esterna in streaming (nessuna copia sul disco)
NOMI_ESPORTA = ('storico.tar.gz', 'MANIFEST.json', 'SHA256SUMS', 'VERIFICATO.json', 'RIPRISTINO.txt')


def esporta_storico(host, reg, uscita):
    """Archivio storico cifrato con age verso la chiave del proprietario (quella dei backup EVX) scritto su ``uscita``
    (stdout: lo scarica il PC del proprietario via SSH). Una chiave effimera, secondo destinatario, decifra lo stesso
    flusso MENTRE esce e ne confronta il contenuto con SHA256SUMS: recuperabilita' provata senza seconda copia."""
    s = reg.stato()
    b = Path(s.get('backup') or '/nonexistent')
    if not (b / 'VERIFICATO.json').is_file():
        raise Errore('manca il backup storico verificato')
    cfg = json.loads(host.p(OFFSITE_CFG).read_text())
    dest_ = [l.strip() for l in host.p(cfg['recipient_file']).read_text().splitlines()
             if re.fullmatch(r'age1[0-9a-z]{58}', l.strip())]
    if not dest_:
        raise Errore('nessuna chiave pubblica age del proprietario')
    attese = {}
    for riga in (b / 'SHA256SUMS').read_text().splitlines():
        h, n = riga.split('  ', 1)
        attese[n] = h
    with tempfile.TemporaryDirectory(prefix='evx-esporta-') as tmpd:
        chiave = Path(tmpd) / 'prova.key'
        if subprocess.run(['age-keygen', '-o', str(chiave)], capture_output=True).returncode:
            raise Errore('age-keygen fallito')
        prova = subprocess.run(['age-keygen', '-y', str(chiave)], capture_output=True, text=True).stdout.strip()
        args = ['age'] + [x for r in dest_ + [prova] for x in ('-r', r)]
        tar = subprocess.Popen(['tar', '-C', str(b), '-cf', '-', *[n for n in NOMI_ESPORTA if (b / n).is_file()]],
                               stdout=subprocess.PIPE)
        age = subprocess.Popen(args, stdin=tar.stdout, stdout=subprocess.PIPE)
        tar.stdout.close()
        dec = subprocess.Popen(['age', '-d', '-i', str(chiave)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        ottenute, guasti = {}, []

        def leggi_in_chiaro():                       # decifratura di prova in parallelo, membro per membro
            try:
                with tarfile.open(fileobj=dec.stdout, mode='r|') as tf:
                    for m in tf:
                        if m.isfile():
                            hh = hashlib.sha256()
                            src = tf.extractfile(m)
                            for x in iter(lambda: src.read(1 << 20), b''):
                                hh.update(x)
                            ottenute[m.name] = hh.hexdigest()
            except Exception as exc:                 # noqa: BLE001 - riportato come esportazione non valida
                guasti.append(repr(exc)[:200])
            finally:
                dec.stdout.read()
        lettore = threading.Thread(target=leggi_in_chiaro, daemon=True)
        lettore.start()
        h, n = hashlib.sha256(), 0
        try:
            for blocco in iter(lambda: age.stdout.read(1 << 20), b''):
                uscita.write(blocco)
                dec.stdin.write(blocco)
                h.update(blocco)
                n += len(blocco)
            dec.stdin.close()
            lettore.join()
        finally:
            for pr in (tar, age, dec):
                pr.wait()
            chiave.write_bytes(b'\0' * 64)
        uscita.flush()
    if any(pr.returncode for pr in (tar, age, dec)) or guasti:
        raise Errore('esportazione interrotta: archivio scaricato NON valido')
    diversi = [k for k in ('storico.tar.gz', 'MANIFEST.json') if ottenute.get(k) is None or ottenute[k] != attese.get(k)]
    if diversi:
        raise Errore(f'la decifratura di prova non restituisce lo storico originale: {diversi}')
    es = {'utc': adesso(), 'sha256_cifrato': h.hexdigest(), 'byte': n, 'mib': n >> 20,
          'file_verificati': sorted(ottenute), 'destinatari': len(dest_)}
    reg.salva(esportazione=es)
    reg.log('esporta-storico', 'cifrato, scaricato e decifrato di prova durante il flusso', **es)
    return es


# ---------------------------------------------------------------- comandi
def main(argv=None, host=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('verifica')
    b = sub.add_parser('backup')
    b.add_argument('--destinazione')
    vb = sub.add_parser('verifica-backup')
    vb.add_argument('dir')
    rp = sub.add_parser('ripristina')
    rp.add_argument('dir')
    rp.add_argument('dest')
    sub.add_parser('dismetti')
    e = sub.add_parser('evx')
    e.add_argument('--impronta-chiusura')
    t = sub.add_parser('tutto')
    t.add_argument('--impronta-chiusura')
    t.add_argument('--destinazione')
    ce = sub.add_parser('copia-esterna')
    ce.add_argument('--senza-invio', action='store_true')
    ck = sub.add_parser('chiave-chiusura')
    ck.add_argument('impronta')
    co = sub.add_parser('completa')
    co.add_argument('--impronta-chiusura')
    co.add_argument('--destinazione')
    sub.add_parser('protezioni')
    rr = sub.add_parser('riprendi')
    rr.add_argument('--impronta-chiusura')
    sub.add_parser('pacing')
    cl = sub.add_parser('collaudo')
    cl.add_argument('--impronta-chiusura')
    sub.add_parser('collaudo-avvia')
    sub.add_parser('collaudo-termina')
    sub.add_parser('collaudo-ferma')
    sub.add_parser('pipeline')
    sub.add_parser('collaudo-quota')
    sub.add_parser('collaudo-verifica')
    sub.add_parser('collaudo-riparti')
    pp = sub.add_parser('prova-pipeline')
    pp.add_argument('--proposta')
    sub.add_parser('esporta-storico')
    ck2 = sub.add_parser('chiave-e-pacing')
    ck2.add_argument('impronta')
    sub.add_parser('ripristina-vecchi')
    sub.add_parser('rollback-evx')
    sub.add_parser('v3')
    sub.add_parser('collaudo-v3')
    sub.add_parser('rollback-v3')
    sub.add_parser('riattiva-v3')
    sub.add_parser('passa-a-v3')
    sub.add_parser('budget-v3-oggi')
    sub.add_parser('dashboard-v3')
    a = ap.parse_args(argv)
    host = host or Host()
    uscita = None
    if a.cmd == 'esporta-storico':        # stdout = SOLO il flusso cifrato; registro e messaggi su stderr
        uscita = getattr(sys.stdout, 'buffer', sys.stdout)
        sys.stdout = sys.stderr
    a.uscita = uscita
    if host.reale and host.euid() != 0:
        print('eseguire come root: sudo /usr/bin/python3 -I transizione.py ' + a.cmd, file=sys.stderr)
        return 2
    os.umask(0o077)
    reg = Registro(host)
    try:
        rc = _esegui(a, host, reg)
    except Errore as exc:
        reg.log(a.cmd, 'FERMATO', errore=str(exc))
        reg.pubblica(a.cmd, 'FERMATO', str(exc))
        print(f'\nFERMATO: {exc}', file=sys.stderr)
        return 1
    except BaseException as exc:
        reg.log(a.cmd, 'ERRORE INATTESO', errore=repr(exc)[:800])
        reg.pubblica(a.cmd, 'ERRORE INATTESO', repr(exc)[:800])
        raise
    reg.pubblica(a.cmd, 'OK' if rc == 0 else f'rc {rc}')
    return rc


def _esegui(a, host, reg):
    if True:
        if a.cmd == 'verifica':
            return 0 if not verifica(host, reg)['bloccanti'] else 1
        if a.cmd == 'backup':
            v = verifica(host, reg)
            if v['bloccanti']:
                raise Errore(f'verifica non superata: {v["bloccanti"]}')
            print(f'BACKUP VERIFICATO: {backup_storico(host, reg, dest=a.destinazione)}')
            return 0
        if a.cmd == 'verifica-backup':
            return 0 if verifica_backup(host, reg, a.dir)['ok'] else 1
        if a.cmd == 'ripristina':
            print(f'RIPRISTINATO E VERIFICATO IN: {ripristina(host, reg, a.dir, a.dest)}')
            return 0
        if a.cmd == 'dismetti':
            v = verifica(host, reg)
            if v['bloccanti']:
                raise Errore(f'verifica non superata: {v["bloccanti"]}')
            print(f'DISMISSIONE COMPLETATA: RAM disponibile {dismetti(host, reg)} MiB')
            return 0
        if a.cmd == 'evx':
            installa_evx(host, reg, impronta=a.impronta_chiusura)
            print('CORREZIONI EVX INSTALLATE E COLLAUDATE (pausa, PAPER, budget AI zero)')
            return 0
        if a.cmd in ('tutto', 'completa'):
            v = verifica(host, reg)
            if v['bloccanti']:
                raise Errore(f'verifica non superata: {v["bloccanti"]}')
            out = backup_storico(host, reg, dest=a.destinazione)
            print(f'BACKUP VERIFICATO: {out}')
            ram = dismetti(host, reg)
            print(f'DISMISSIONE COMPLETATA: RAM disponibile {ram} MiB')
            installa_evx(host, reg, impronta=a.impronta_chiusura)
            print('CORREZIONI EVX INSTALLATE E COLLAUDATE (pausa, PAPER, budget AI zero)')
            if a.cmd == 'completa':
                e = copia_esterna(host, reg)
                print(f"COPIA ESTERNA CIFRATA E VERIFICATA ({e['mib']} MiB), "
                      + ('inviata al repository privato' if e['inviata'] else 'da scaricare: vedi il registro'))
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'protezioni':
            installa_protezioni(host, reg)
            print('PROTEZIONI ATTIVE E PROVATE: tetto del laboratorio (1 GiB, 1 CPU, nessuno swap), priorita\' EVX, '
                  'guardia della memoria')
            return 0
        if a.cmd == 'riprendi':
            riprendi(host, reg, impronta=a.impronta_chiusura)
            print('RIPRESA COMPLETATA: backup e dismissione riverificati, correzioni EVX installate e collaudate '
                  '(pausa, PAPER, budget AI zero). Copia esterna: non eseguita, in attesa di decisione.')
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'chiave-e-pacing':      # una sola procedura root: pacing, poi la chiave del connettore V2.1
            if not reg.stato().get('pacing_utc'):
                installa_pacing(host, reg)
            installa_chiave(host, reg, a.impronta)
            print('BUDGET PACING INSTALLATO E COLLAUDATO; CHIUSURE MANUALI SOLO CON LA CHIAVE DEL CONNETTORE')
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'collaudo':
            if a.impronta_chiusura:          # chiusure manuali dalla dashboard solo con la chiave del connettore V2.1
                installa_chiave(host, reg, a.impronta_chiusura)
            col = programma_collaudo(host, reg)
            print(f"COLLAUDO PAPER PROGRAMMATO: inizio {col['inizio']}, fine {col['fine']}; tetto totale "
                  f"{col['tetto_totale_usd']} USD. Fino all'inizio: pausa, nessuna spesa.")
            return 0
        if a.cmd == 'collaudo-avvia':
            avvia_collaudo(host, reg)
            return 0
        if a.cmd in ('collaudo-termina', 'collaudo-ferma'):
            termina_collaudo(host, reg, motivo='scadenza' if a.cmd == 'collaudo-termina' else 'arresto del proprietario')
            print('COLLAUDO TERMINATO: pausa, nessuna chiamata AI, nessuna chiusura forzata; uscite attive')
            return 0
        if a.cmd == 'pipeline':
            col = correggi_pipeline(host, reg)
            print(f"PIPELINE CORRETTA E VERIFICATA; COLLAUDO PAPER RIPARTITO: {col['inizio']} -> {col['fine']} "
                  f"(48 ore effettive), quote giornaliere {col['quote_per_giorno_utc']}, tetto complessivo "
                  f"{col['tetto_totale_usd']} USD. Verifica dal vivo automatica nei prossimi minuti.")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'collaudo-riparti':   # dopo una sonda fallita: controllo pre-avvio rifatto, poi 48 ore effettive
            col = riparti_dopo_sonda(host, reg)
            print(f"CONTROLLO PRE-AVVIO SUPERATO; COLLAUDO PAPER RIPARTITO: {col['inizio']} -> {col['fine']} "
                  f"(48 ore effettive), quote giornaliere {col['quote_per_giorno_utc']}, tetto complessivo "
                  f"{col['tetto_totale_usd']} USD. Verifica dal vivo automatica nei prossimi minuti.")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'prova-pipeline':     # controllo pre-avvio permanente: sola lettura, nessuna spesa
            es = prova_pipeline(host, reg, proposta=a.proposta)
            print(f"PIPELINE VERIFICATA: {es.get('analysed')}/{es.get('markets')} mercati analizzati, regole mancanti "
                  f"{es.get('missing_rules')}, Fusion {es.get('fusion_in_requests')}"
                  + (f", versione di prova {es.get('strategy_active')}" if a.proposta else ''))
            return 0
        if a.cmd == 'collaudo-quota':
            collaudo_quota(host, reg)
            return 0
        if a.cmd == 'collaudo-verifica':
            print(collaudo_verifica(host, reg))
            return 0
        if a.cmd == 'esporta-storico':
            es = esporta_storico(host, reg, a.uscita)
            print(f"ESPORTATO E VERIFICATO: {es['mib']} MiB cifrati, sha256 {es['sha256_cifrato']}", file=sys.stderr)
            return 0
        if a.cmd == 'pacing':
            installa_pacing(host, reg)
            print('BUDGET PACING INSTALLATO E COLLAUDATO (pausa, PAPER, budget AI zero: il pacing resta inattivo '
                  'finche\' non autorizzi una spesa)')
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'copia-esterna':
            e = copia_esterna(host, reg, invia=not a.senza_invio)
            print(f"COPIA ESTERNA CIFRATA E VERIFICATA: {e['dir']} ({e['mib']} MiB)")
            print('Inviata al repository privato, ramo ' + e['ramo'] if e['inviata'] else
                  'NON inviata: va scaricata (vedi sotto)')
            print('Per scaricare la copia cifrata delle credenziali (e, se non inviata, lo storico) nella tua home:\n'
                  f'  sudo install -o "$(id -un)" -m 600 {e["dir"]}/credenziali.tar.gz.age ~/\n'
                  f'  sudo install -o "$(id -un)" -m 600 {e["dir"]}/storico.tar.gz.age ~/   # se non inviata\n'
                  'poi scaricali con l\'SFTP di Termius e cancellali dalla home.')
            return 0
        if a.cmd == 'chiave-chiusura':
            installa_chiave(host, reg, a.impronta)
            print('CHIAVE DEL CONNETTORE INSTALLATA: chiusure manuali solo dal connettore V2.1')
            return 0
        if a.cmd == 'ripristina-vecchi':
            ripristina_vecchi(host, reg)
            return 0
        if a.cmd == 'v3':
            prova = installa_v3(host, reg)
            v = prova.get('v3') or {}
            print(f"EVOLUTION X V3 INSTALLATA, PROVATA SENZA SPESA E ATTIVA (strategia V3 nel journal). Sonda: "
                  f"{v.get('scanned')}/27 mercati scansionati, {v.get('candidates')} candidati, {prova.get('analysed')} "
                  f"analisi DeepSeek preparate. EVX resta in PAUSA con budget AI zero: il collaudo parte solo con "
                  f"collaudo-v3 (spesa da autorizzare).")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'collaudo-v3':
            col = collaudo_v3(host, reg)
            print(f"COLLAUDO PAPER V3 AVVIATO: {col['inizio']} -> {col['fine']} (48 ore effettive), quote giornaliere "
                  f"{col['quote_per_giorno_utc']}, tetto complessivo {col['tetto_totale_usd']} USD.")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'passa-a-v3':
            col = passa_a_v3(host, reg)
            print(f"V2 TERMINATA, V3 INSTALLATA E ATTIVA; COLLAUDO PAPER V3 AVVIATO: {col['inizio']} -> {col['fine']} "
                  f"(48 ore), quote giornaliere {col['quote_per_giorno_utc']}, tetto {col['tetto_totale_usd']} USD.")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'dashboard-v3':
            d = aggiorna_dashboard(host, reg)
            print(f"DASHBOARD AGGIORNATA A CALDO: stage {d['stage']}, file {len(d['file'])}; runner e uscite NON "
                  f"riavviati (processi {d['pid_invariati']}); collaudo PAPER V3 invariato.")
            print('FATTO. Claude Code legge l\'esito da ' + ESITO_PUBBLICO)
            return 0
        if a.cmd == 'budget-v3-oggi':
            b = budget_v3_oggi_pieno(host, reg)
            print(f"BUDGET V3 AGGIORNATO SENZA RIAVVII: tetto complessivo {b['tetto']} USD, quota di oggi {b['quota_oggi']}, "
                  f"quote {b['quote']} (totale {b['totale']} USD)")
            return 0
        if a.cmd == 'rollback-v3':
            rollback_v3(host, reg)
            print('STRATEGIA V2 DI NUOVO ATTIVA per le nuove aperture (nessun reset; posizioni aperte con le loro regole)')
            return 0
        if a.cmd == 'riattiva-v3':
            riattiva_v3(host, reg)
            print('STRATEGIA V3 DI NUOVO ATTIVA per le nuove aperture')
            return 0
        if a.cmd == 'rollback-evx':     # dal Budget Pacing si torna alle correzioni a968, con i loro strumenti
            s = reg.stato()
            if s.get('evx_stage') == ATTESI_DASH['stage_nuovo']:          # dalla dashboard si torna alla V3
                rollback_evx(host, reg, attesi=ATTESI_DASH)
                return 0
            if s.get('evx_stage') == ATTESI_V3['stage_nuovo']:            # dalla V3 si torna alla pipeline
                rollback_evx(host, reg, attesi=ATTESI_V3)
                reg.salva(v3_attiva_utc=None)
                return 0
            if s.get('evx_stage') == ATTESI_PIPELINE['stage_nuovo']:      # dalla pipeline si torna al pacing
                rollback_evx(host, reg, attesi=ATTESI_PIPELINE)
                return 0
            pac = s.get('evx_stage') == ATTESI_PACING['stage_nuovo']
            rollback_evx(host, reg, attesi=ATTESI_PACING if pac else ATTESI)
            return 0
    return 2


if __name__ == '__main__':
    sys.exit(main())
