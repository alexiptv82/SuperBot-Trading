"""Test della procedura di transizione su un host simulato (radice temporanea, systemctl/docker finti, git vero)."""
import hashlib
import io
import json
import os
import sqlite3
import subprocess
import tarfile
import time
from pathlib import Path

import pytest

import transizione as T

BATTITO_VERO = T._battito_runner


SYSTEMD_VERO = T._runner_systemd


def _battito_simulato(monkeypatch):
    """Host simulato: il runner conclude un tick a ogni lettura del suo stato (battito = ora, stato = StatusText);
    processo attivo, stesso MainPID, ping al watchdog adesso."""
    monkeypatch.setattr(T, '_battito_runner', lambda h: {
        'ts_ms': T._ora_ms(h), 'state': (T.show(h, T.RUNNER, 'StatusText').get('StatusText') or '').removeprefix('runner_')})
    monkeypatch.setattr(T, '_runner_systemd', lambda h: {'ActiveState': 'active', 'MainPID': '4242',
                                                         'ping_ms': T._ora_ms(h)})

ATTIVE = {'superbot-brain-scalp-p1-runner.service': '/opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1',
          'superbot-brain-scalp-p1-exit.service': '/opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1',
          'superbot-arena-runner@qwen.service': '/opt/superbot-ai-arena-paper',
          'superbot-v3-paper-single-close-bridge.service': None}
WEB_ID, ANT_ID = 'w' * 64, 'a' * 64


def evx_ok(**over):
    st = {'esito': 'ATTENZIONE', 'mode': 'PAPER', 'execution_authorized': False,
          'pausa_mandato': {'paused': True, 'mandate_approved': False, 'ai_budget_authorized': False},
          'capitale_posizioni': {'open_positions': []}, 'uscite': {'exit_service_healthy': True},
          'versione': {'commit': T.ATTESI['commit_base']},
          'backup': {'status': 'ok', 'verification': {'errors': []}, 'age_h': 4.8, 'latest': '20261129-024041'}}
    for k, v in over.items():
        if isinstance(v, dict):
            st[k] = {**st[k], **v}
        else:
            st[k] = v
    return st


class FakeHost(T.Host):
    def __init__(self, root):
        super().__init__(root)
        self.reale = False
        self.calls = []
        self.units = {}
        for u in T.VECCHI:
            d = ATTIVE.get(u, '')
            self.units[u] = {'LoadState': 'loaded', 'ActiveState': 'active' if u in ATTIVE else 'inactive',
                             'Environment': 'DESK_MODE=paper', 'ControlGroup': f'/system.slice/{u}',
                             'ExecStart': f'{{ argv[]=/x/python -m r --data-dir {d} ; }}' if d else ''}
        for u in T.EVX_SERVIZI + ('superbot-evx.target', 'superbot-evx-deadman.service'):
            self.units[u] = {'LoadState': 'loaded', 'ActiveState': 'active', 'Requires': 'sysinit.target',
                             'Wants': 'superbot-evx-brain-exit.service', 'StatusText': 'exit_service_healthy'}
        self.containers = {WEB_ID: {'Name': '/superbot', 'State': {'Running': True}, 'port': 8002,
                                    'Config': {'Env': ['TRADING_MODE=paper', 'DESK_MODE=paper', 'BITGET_API_KEY=x']},
                                    'HostConfig': {'RestartPolicy': {'Name': 'unless-stopped'}}, 'Mounts': []},
                           ANT_ID: {'Name': '/superbot-v3-rc84-preview', 'State': {'Running': True}, 'port': 18004,
                                    'HostConfig': {'RestartPolicy': {'Name': 'no'}}, 'Mounts': []}}
        self.evx = [evx_ok()]
        self.ram = 1327
        self.anon = {f'system.slice/{u}': 40 for u in ATTIVE}
        self.anon[f'system.slice/docker-{ANT_ID}.scope'] = 120
        self.installer = {}
        self.risposta_chiusura = (b'HTTP/1.0 409 Conflict\r\nContent-Type: text/html\r\n\r\n'
                                  b'Chiusura non eseguita (refused: close_key).')
        self.manifest_evx = {'journal_events': 7, 'journal_head': 'h7'}
        self.verifica_evx = dict(self.manifest_evx)
        self.riavvio_fallito = {}          # unita' -> ExecMainStatus del riavvio che fallisce
        self.allarmi_falliti = []
        self.t = 0.0
        self.oom_non_applicato = self.guardia_impotente = self.guardia_muta = self.dropin_ignorati = False
        self.prova_attiva = False

    def uid_di(self, nome):
        assert nome == 'superbot-agent'
        return 1001

    def _per_altri(self, path, esegui=False):
        """Come il kernel per un utente non root e non proprietario (superbot-agent sui file di root)."""
        f = self.p(path)
        cartelle = [d for d in f.parents if d != self.root and self.root in d.parents]
        if not f.is_file() or any(d.stat().st_mode & 0o001 == 0 for d in cartelle):
            return False
        return bool(f.stat().st_mode & 0o004) and (not esegui or bool(f.stat().st_mode & 0o001))

    def _carica_protezioni(self):
        """Come systemd: i drop-in delle protezioni diventano proprieta' delle unita'."""
        if self.dropin_ignorati:
            return
        for f in self.p('/etc/systemd/system').glob(f'*.d/{T.DROPIN_PROT}'):
            u = f.parent.name[:-2]
            for riga in f.read_text().splitlines():
                if '=' in riga and not riga.startswith('#'):
                    k, v = riga.split('=', 1)
                    if k == 'CPUQuota':
                        k, v = 'CPUQuotaPerSecUSec', f'{int(v[:-1]) // 100}s'
                    self.units.setdefault(u, {})[k] = T._byte(v)

    def http_unix(self, sock, raw):
        self.calls.append(['http_unix', str(sock), raw.decode()])
        assert b'X-EVX-Close-Key' not in raw
        return self.risposta_chiusura

    def euid(self):
        return 0

    def chown(self, *a):
        pass

    def meminfo_mib(self):
        return self.ram

    def anon_mib(self, cg):
        return self.anon.get(cg, 0)

    def libero_mib(self, path):
        return 15000

    def sleep(self, s):
        self.t += s

    def orologio(self):
        return self.t

    def _cp(self, out='', rc=0, err=''):
        return subprocess.CompletedProcess([], rc, out, err)

    def run(self, cmd, check=True, env=None, cwd=None, timeout=0):
        cmd = [str(c) for c in cmd]
        self.calls.append(cmd)
        if cmd[0] == 'git':
            return super().run(cmd, check=check, env=env, cwd=cwd)
        r = self._dispatch(cmd)
        if check and r.returncode:
            raise T.Errore(f'{cmd} rc {r.returncode}')
        return r

    def _dispatch(self, cmd):
        if cmd[:2] == ['systemctl', 'daemon-reload']:
            self._carica_protezioni()
            return self._cp()
        if cmd[:2] == ['loginctl', 'enable-linger']:
            self.p('/run/user/1001').mkdir(parents=True, exist_ok=True)
            self.p('/run/user/1001/bus').write_text('')
            return self._cp()
        if cmd[:3] == ['systemctl', 'enable', '--now']:
            self.units.setdefault(cmd[3], {})['ActiveState'] = 'active'
            if cmd[3] == T.UNITA_GUARDIA and not self._per_altri('/usr/local/lib/superbot-lab/guardia.py'):
                # come il 29/11 13:47: python3 non apre lo script (Permission denied) -> rc 2, riavvio continuo
                self.units[cmd[3]].update(ActiveState='activating', Result='exit-code', ExecMainCode='1',
                                          ExecMainStatus='2')
            elif cmd[3] == T.UNITA_GUARDIA and not self.guardia_muta:
                self.p('/var/lib/superbot-lab-guardia').mkdir(parents=True, exist_ok=True)
                self.p('/var/lib/superbot-lab-guardia/stato.json').write_text(json.dumps({'ts': time.time()}))
            return self._cp()
        if cmd[:2] == ['systemctl', 'show']:
            u = self.units.get(cmd[2], {'LoadState': 'not-found', 'ActiveState': 'inactive'})
            props = cmd[4::2]
            return self._cp(''.join(f'{p}={u.get(p, "")}\n' for p in props))
        if cmd[:2] == ['systemctl', 'stop']:
            self.units[cmd[2]]['ActiveState'] = 'inactive'
            return self._cp()
        if cmd[:2] in (['systemctl', 'start'], ['systemctl', 'restart']):
            if cmd[2] in self.riavvio_fallito:
                self.units[cmd[2]].update(Result='exit-code', ExecMainCode='1',
                                          ExecMainStatus=str(self.riavvio_fallito.pop(cmd[2])), ActiveState='failed')
                return self._cp(rc=1, err=f'Job for {cmd[2]} failed because the control process exited with error code.')
            dropin = self.p(f'/etc/systemd/system/{cmd[2]}.d/{T.DROPIN}')
            if not dropin.exists():
                self.units.setdefault(cmd[2], {})['ActiveState'] = 'active'
            return self._cp()
        if cmd[0] == 'systemctl' and '--failed' in cmd:
            return self._cp(''.join(f'{u} loaded failed failed allarme\n' for u in self.allarmi_falliti))
        if cmd[0] == 'systemctl':
            return self._cp('superbot-x.service loaded active running x\n' if 'list-units' in cmd else '')
        if cmd[0] == '/usr/sbin/runuser' and 'systemd-run' in cmd and any('bytearray' in c for c in cmd):
            if self.oom_non_applicato:
                return self._cp()
            return self._cp(rc=1, err='Finished with result: oom-kill\nMain processes terminated with: code=killed')
        if cmd[0] == '/usr/sbin/runuser' and 'systemd-run' in cmd:
            self.prova_attiva = True
            return self._cp()
        if cmd[0] == '/usr/sbin/runuser' and '--uccidi-ora' in cmd:
            if not self.guardia_impotente:
                self.prova_attiva = False
            return self._cp('laboratorio terminato\n')
        if cmd[0] == '/usr/sbin/runuser' and '--user' in cmd and 'is-active' in cmd:
            return self._cp('active\n' if self.prova_attiva else 'inactive\n')
        if cmd[0] == '/usr/sbin/runuser' and T.LETTURA_LAB in cmd:
            no = [p for p in cmd[cmd.index(T.LETTURA_LAB) + 1:] if not self._per_altri(p)]
            return self._cp(rc=1, err='non utilizzabili: ' + '; '.join(no)) if no else self._cp()
        if cmd[0] == '/usr/sbin/runuser':
            # l'utente di un servizio EVX non e' root ne' proprietario: valgono i permessi per "altri"
            no = []
            for d, ds, fs in os.walk(cmd[-1], onerror=lambda e: no.append(e.filename)):
                ds[:] = [x for x in ds if x != '__pycache__']
                if os.stat(d).st_mode & 0o005 != 0o005:
                    no.append(d)
                    ds[:] = []
                    continue
                no += [os.path.join(d, f) for f in fs if not os.stat(os.path.join(d, f)).st_mode & 0o004]
            return self._cp(json.dumps({'non_leggibili': len(no), 'esempi': no[:5]}))
        if cmd[:2] == ['docker', 'ps']:
            if '-aq' in cmd:
                return self._cp('\n'.join(self.containers))
            port = int(cmd[-1].split('=')[1])
            return self._cp('\n'.join(i for i, c in self.containers.items()
                                      if c['port'] == port and c['State']['Running']))
        if cmd[:2] == ['docker', 'inspect']:
            out = []
            for k in cmd[2:]:
                c = next((dict(c, Id=i) for i, c in self.containers.items() if k in (i, c['Name'].lstrip('/'))), None)
                if c is None:
                    return self._cp(rc=1)
                out.append(c)
            return self._cp(json.dumps(out))
        if cmd[:2] == ['docker', 'stop']:
            self.containers[cmd[-1]]['State']['Running'] = False
            return self._cp()
        if cmd[:2] == ['docker', 'start']:
            self.containers[cmd[-1]]['State']['Running'] = True
            return self._cp()
        if cmd[:2] == ['docker', 'update']:
            self.containers[cmd[-1]]['HostConfig']['RestartPolicy']['Name'] = cmd[2].split('=')[1]
            return self._cp()
        if cmd[0] == 'docker':
            return self._cp('')
        if cmd[0] == '/usr/local/sbin/superbot-evx-ops':
            st = self.evx[0] if len(self.evx) == 1 else self.evx.pop(0)
            return self._cp(json.dumps(st))
        if cmd[:3] == ['/usr/bin/python3', '-I', '-c'] and 'verify_into' in cmd[3]:
            return self._cp(json.dumps(self.verifica_evx))
        if cmd[0] == '/usr/bin/python3' and len(cmd) > 3 and cmd[2].endswith('evx_install.py'):
            sub = cmd[3]
            if sub == 'backup' and sub not in self.installer:
                return self._cp(json.dumps({'backup': cmd[5], 'manifest': self.manifest_evx, 'verified': True}))
            f = self.installer.get(sub)
            if f:
                return f(cmd)
            return self._cp(json.dumps({'ok': True}))
        raise AssertionError(f'comando inatteso {cmd}')


def journal(path, events):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('CREATE TABLE v3_events(seq INTEGER PRIMARY KEY AUTOINCREMENT, event_id TEXT, portfolio_id TEXT, '
               'run_id TEXT, kind TEXT, occurred_at_ms INTEGER, source TEXT, payload_json TEXT, previous_hash TEXT, '
               'event_hash TEXT)')
    for i, (kind, pos) in enumerate(events):
        db.execute('INSERT INTO v3_events(event_id,portfolio_id,run_id,kind,occurred_at_ms,source,payload_json,'
                   'previous_hash,event_hash) VALUES (?,?,?,?,?,?,?,?,?)',
                   (f'e{i}', 'brain', 'r1', kind, i, 's', json.dumps({'position_id': pos}), 'p', f'h{i}'))
    db.commit()
    return db


@pytest.fixture
def host(tmp_path):
    h = FakeHost(tmp_path / 'host')
    r = h.root
    for d in ('opt', 'root', 'etc/systemd/system', 'usr/local/sbin', 'usr/local/lib/superbot-evx-ops',
              'etc/superbot-evolution-x', 'root/evx-backups', 'run/superbot-evx-dashboard'):
        (r / d).mkdir(parents=True, exist_ok=True)
    journal(r / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1/journal.db',
            [('paper_open', 'p1'), ('paper_close', 'p1')]).close()
    journal(r / 'opt/superbot-ai-arena-paper/qwen/r/journal.db', []).close()
    (r / 'opt/superbot-desk-data/hawk').mkdir(parents=True)
    (r / 'opt/superbot-desk-data/hawk/state_v2.json').write_text(json.dumps({'main': {'positions': {}}}))
    (r / 'opt/superbot-falco-scalp-6a96/backend').mkdir(parents=True)
    (r / 'opt/superbot-falco-scalp-6a96/backend/wiring.py').write_text('print(1)\n')
    (r / 'opt/superbot-falco-scalp-6a96/.venv/lib').mkdir(parents=True)
    (r / 'opt/superbot-falco-scalp-6a96/.venv/lib/big.so').write_bytes(b'x' * 1000)
    (r / 'opt/superbot/.env').parent.mkdir(parents=True)
    (r / 'opt/superbot/.env').write_text('BITGET_API_KEY=SEGRETOabcdefghijkl\n')
    (r / 'opt/superbot/server.py').write_text('token = request.headers["x"]\n')
    (r / 'opt/superbot-current').symlink_to('/opt/superbot-falco-scalp-6a96')
    (r / 'opt/superbot-evx-venv').mkdir()
    (r / 'opt/superbot-evx-venv/escluso.txt').write_text('EVX: ha il suo backup\n')
    (r / 'root/.ssh').mkdir()
    (r / 'root/.ssh/id_ed25519').write_text('PRIVATA\n')
    (r / 'root/brain-unico-avvio').mkdir()
    (r / 'root/brain-unico-avvio/80-paper.sh').write_text('echo ok\n')
    (r / 'etc/superbot-v3.env').write_text('X=1\n')
    (r / 'etc/systemd/system/superbot-brain-scalp-p1-runner.service').write_text(
        '[Service]\nEnvironment=DEEPSEEK_API_KEY=sk-1234567890abc\n')
    (r / 'etc/nginx').mkdir()
    (r / 'etc/nginx/nginx.conf').write_text('events {}\n')
    (r / 'usr/local/sbin/superbot-evx-ops').write_text('VECCHIO OPS\n')
    (r / 'usr/local/lib/superbot-evx-ops/collector.py').write_text('VECCHIO COLLECTOR\n')
    return h


def reg(host):
    return T.Registro(host)


# ------------------------------------------------------------------ verifica
def test_verifica_pulita_non_ha_bloccanti_e_prevede_la_ram(host):
    v = T.verifica(host, reg(host))
    assert v['bloccanti'] == [], v
    assert v['ram'] == {'disponibile_mib': 1327, 'liberata_prevista_mib': 4 * 40 + 120, 'prevista_mib': 1607}


@pytest.mark.parametrize('caso', ['aperta_attiva', 'chiusura_pendente', 'live', 'evx_non_in_pausa', 'budget',
                                  'journal_corrotto', 'evx_dipende', 'web_spenta', 'pacchetto', 'app_live',
                                  'backup_evx_vecchio'])
def test_verifica_blocca(host, caso):
    r = host.root
    run = r / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1'
    if caso == 'aperta_attiva':
        journal(run / 'sub/journal.db', [('paper_open', 'p9')]).close()
    elif caso == 'chiusura_pendente':
        (run / 'manual_close_request.json').write_text('{}')
    elif caso == 'live':
        host.units['superbot-brain-scalp-p1-runner.service']['Environment'] = 'DESK_MODE=live'
    elif caso == 'evx_non_in_pausa':
        host.evx = [evx_ok(pausa_mandato={'paused': False})]
    elif caso == 'budget':
        host.evx = [evx_ok(pausa_mandato={'ai_budget_authorized': True})]
    elif caso == 'journal_corrotto':
        (run / 'altro').mkdir()
        (run / 'altro/journal.db').write_bytes(b'non e un database')
    elif caso == 'evx_dipende':
        host.units['superbot-evx-brain-runner.service']['Wants'] = 'superbot-brain-scalp-p1-exit.service'
    elif caso == 'web_spenta':
        host.containers[WEB_ID]['State']['Running'] = False
    elif caso == 'app_live':
        host.containers[WEB_ID]['Config']['Env'] = ['TRADING_MODE=live', 'DESK_MODE=paper']
    elif caso == 'backup_evx_vecchio':
        host.evx = [evx_ok(backup={'age_h': 50})]
    elif caso == 'pacchetto':
        T.FILE_EVX = dict(T.FILE_EVX, **{'evx/collector.py': '0' * 64})
    try:
        assert T.verifica(host, reg(host))['bloccanti']
    finally:
        T.FILE_EVX['evx/collector.py'] = 'b89538edb03fb4e4b20f731e932ca9642443032dd674de28410b5127905927c0'


def test_posizione_rimasta_in_un_run_storico_e_solo_un_avviso(host):
    journal(host.root / 'opt/superbot-v3-paper-runs/archivio-20261111/journal.db', [('paper_open', 'x')]).close()
    v = T.verifica(host, reg(host))
    assert v['bloccanti'] == []
    assert any('archivio-20261111' in a and 'storico' in a for a in v['avvisi_storici'])


def test_un_solo_campione_evx_con_il_falso_critico_noto_non_blocca_ma_due_si(host):
    bad = evx_ok(uscite={'exit_service_healthy': False}, esito='CRITICO')
    host.evx = [evx_ok(), bad, evx_ok()]
    assert T.verifica(host, reg(host))['bloccanti'] == []
    host.evx = [bad, bad, evx_ok()]
    assert 'EVX uscite sane' in T.verifica(host, reg(host))['bloccanti']


# ------------------------------------------------------------------ backup
def test_backup_completo_separa_i_segreti_e_si_verifica(host):
    r = host.root
    attivo = sqlite3.connect(r / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1/journal.db')
    attivo.execute("INSERT INTO v3_events(event_id,portfolio_id,run_id,kind,occurred_at_ms,source,payload_json,"
                   "previous_hash,event_hash) VALUES ('w','brain','r1','tick',9,'s','{}','p','hw')")
    attivo.commit()          # resta aperto in WAL: l'istantanea deve includere l'evento
    out = T.backup_storico(host, reg(host))
    attivo.close()
    man = json.loads((out / 'MANIFEST.json').read_text())
    dove = {e['path']: e['archivio'] for e in man['voci']}
    assert dove['/opt/superbot/.env'] == 'credenziali'
    assert dove['/root/.ssh/id_ed25519'] == 'credenziali'
    assert dove['/etc/systemd/system/superbot-brain-scalp-p1-runner.service'] == 'credenziali'
    assert dove['/superbot-transizione/inventario-servizi.json'] == 'credenziali'
    assert dove['/opt/superbot/server.py'] == 'storico'            # codice: mai spostato per parole come "token"
    assert dove['/root/brain-unico-avvio/80-paper.sh'] == 'storico'
    assert dove['/etc/nginx/nginx.conf'] == 'storico'
    assert dove['/opt/superbot-current'] == 'storico'
    assert not any('superbot-evx-venv' in p or '/.venv/' in p for p in dove)
    assert any(p.endswith('/.venv') for p in man['esclusi_ricostruibili'])
    j = next(e for e in man['voci'] if e['path'].endswith('brain-v3-brain-scalp-p1/journal.db'))
    assert j['sqlite']['integrity'] == 'ok' and j['sqlite']['journal']['eventi'] == 3
    assert json.loads((out / 'VERIFICATO.json').read_text())['ok']
    assert oct(out.stat().st_mode & 0o777) == '0o700'
    assert oct((out / 'credenziali.tar.gz').stat().st_mode & 0o777) == '0o600'
    for riga in (out / 'SHA256SUMS').read_text().splitlines():
        h, n = riga.split('  ')
        assert T.sha256_file(out / n) == h
    assert reg(host).stato()['backup'] == str(out)


def test_backup_alterato_non_si_verifica_e_non_si_ripristina(host, tmp_path):
    out = T.backup_storico(host, reg(host))
    man = json.loads((out / 'MANIFEST.json').read_text())
    next(e for e in man['voci'] if e['path'] == '/root/brain-unico-avvio/80-paper.sh')['sha256'] = '0' * 64
    (out / 'MANIFEST.json').write_text(json.dumps(man))
    assert not T.verifica_backup(host, reg(host), out)['ok']
    with pytest.raises(T.Errore):
        T.ripristina(host, reg(host), out, tmp_path / 'r')
    assert not (tmp_path / 'r').exists()


def test_ripristino_in_cartella_nuova_identico_e_mai_sopra(host, tmp_path):
    out = T.backup_storico(host, reg(host))
    dest = T.ripristina(host, reg(host), out, tmp_path / 'ripr')
    assert (dest / 'root/brain-unico-avvio/80-paper.sh').read_text() == 'echo ok\n'
    assert (dest / 'root/.ssh/id_ed25519').read_text() == 'PRIVATA\n'
    db = sqlite3.connect(dest / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1/journal.db')
    assert db.execute('select count(*) from v3_events').fetchone()[0] == 2
    assert os.readlink(dest / 'opt/superbot-current') == '/opt/superbot-falco-scalp-6a96'
    with pytest.raises(T.Errore):
        T.ripristina(host, reg(host), out, dest)


def test_ripristino_rifiuta_un_archivio_che_scrive_fuori_dalla_destinazione(host, tmp_path):
    out = tmp_path / 'malevolo'
    out.mkdir()
    voci = []
    with tarfile.open(out / 'storico.tar.gz', 'w:gz') as t:
        ti = tarfile.TarInfo('a')
        ti.type, ti.linkname = tarfile.SYMTYPE, str(tmp_path)
        t.addfile(ti)
        voci.append({'path': '/a', 'archivio': 'storico', 'tipo': 'symlink', 'target': str(tmp_path)})
        data = b'evil'
        ti = tarfile.TarInfo('a/evil')
        ti.size = len(data)
        t.addfile(ti, io.BytesIO(data))
        voci.append({'path': '/a/evil', 'archivio': 'storico', 'tipo': 'file', 'size': 4,
                     'sha256': hashlib.sha256(data).hexdigest()})
    with tarfile.open(out / 'credenziali.tar.gz', 'w:gz'):
        pass
    (out / 'MANIFEST.json').write_text(json.dumps({'voci': voci}))
    with pytest.raises(T.Errore):
        T.ripristina(host, reg(host), out, tmp_path / 'dest')
    assert not (tmp_path / 'evil').exists()


def test_backup_rifiutato_se_non_resta_spazio(host, monkeypatch):
    monkeypatch.setattr(host, 'libero_mib', lambda p: T.MIN_DISCO_DOPO_MIB - 1)
    with pytest.raises(T.Errore, match='spazio insufficiente'):
        T.backup_storico(host, reg(host))
    assert not any((host.root / 'root/superbot-archivio-storico').iterdir())


# ------------------------------------------------------------------ dismissione
def test_dismissione_senza_backup_verificato_rifiutata(host):
    with pytest.raises(T.Errore, match='backup'):
        T.dismetti(host, reg(host))
    assert not any(c[:2] == ['systemctl', 'stop'] for c in host.calls)


def test_dismissione_blocca_poi_ferma_in_ordine_e_preserva_app_ed_evx(host):
    g = reg(host)
    T.backup_storico(host, g)
    host.calls.clear()
    T.dismetti(host, g)
    stop = [c[2] for c in host.calls if c[:2] == ['systemctl', 'stop']]
    assert stop == ['superbot-brain-scalp-p1-runner.service', 'superbot-arena-runner@qwen.service',
                    'superbot-brain-scalp-p1-exit.service', 'superbot-v3-paper-single-close-bridge.service']
    primo_stop = next(i for i, c in enumerate(host.calls) if c[:2] == ['systemctl', 'stop'])
    reload_ = next(i for i, c in enumerate(host.calls) if c == ['systemctl', 'daemon-reload'])
    assert reload_ < primo_stop                    # il blocco del riavvio precede l'arresto
    for u in T.VECCHI:
        f = host.p(f'/etc/systemd/system/{u}.d/{T.DROPIN}')
        assert f.read_text().startswith(T.MARCATORE) and T.CONDIZIONE in f.read_text()
    assert all(host.units[u]['ActiveState'] == 'active' for u in T.EVX_SERVIZI)
    assert host.containers[WEB_ID]['State']['Running'] is True
    assert host.containers[ANT_ID]['State']['Running'] is False
    assert host.containers[ANT_ID]['HostConfig']['RestartPolicy']['Name'] == 'no'
    assert not any(c[:2] in (['docker', 'rm'], ['docker', 'rmi']) or c[0] == 'rm' for c in host.calls)
    # un riavvio tentato da chiunque non riparte (condizione mai vera)
    host.run(['systemctl', 'start', 'superbot-brain-scalp-p1-runner.service'])
    assert host.units['superbot-brain-scalp-p1-runner.service']['ActiveState'] == 'inactive'
    assert (host.root / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1/journal.db').exists()


def test_journal_cambiato_tra_backup_e_arresto_riceve_un_istantanea_aggiuntiva(host):
    g = reg(host)
    out = T.backup_storico(host, g)
    db = sqlite3.connect(host.root / 'opt/superbot-v3-paper-runs/brain-v3-brain-scalp-p1/journal.db')
    db.execute("INSERT INTO v3_events(event_id,portfolio_id,run_id,kind,occurred_at_ms,source,payload_json,"
               "previous_hash,event_hash) VALUES ('z','brain','r1','tick',9,'s','{}','p','hz')")
    db.commit()
    db.close()
    T.dismetti(host, g)
    agg = [d for d in out.iterdir() if d.name.startswith('aggiunta-post-arresto-')]
    assert len(agg) == 1 and len(list(agg[0].iterdir())) == 1


def test_dismissione_rifiutata_con_posizione_aperta_comparsa_dopo_il_backup(host):
    g = reg(host)
    T.backup_storico(host, g)
    journal(host.root / 'opt/superbot-ai-arena-paper/qwen/r2/journal.db', [('paper_open', 'q')]).close()
    host.calls.clear()
    with pytest.raises(T.Errore, match='posizioni aperte'):
        T.dismetti(host, g)
    assert not any(c[:2] == ['systemctl', 'stop'] for c in host.calls)


def test_ripristina_vecchi_annulla_solo_i_propri_drop_in_e_riparte_dalle_uscite(host):
    g = reg(host)
    T.backup_storico(host, g)
    T.dismetti(host, g)
    altro = host.p('/etc/systemd/system/superbot-brain-scalp-p1-exit.service.d/50-proprietario.conf')
    altro.write_text('[Service]\n')
    host.calls.clear()
    T.ripristina_vecchi(host, g)
    start = [c[2] for c in host.calls if c[:2] == ['systemctl', 'start']]
    assert start.index('superbot-brain-scalp-p1-exit.service') < start.index('superbot-brain-scalp-p1-runner.service')
    assert set(start) == set(ATTIVE)
    assert altro.exists()
    assert not any(host.p(f'/etc/systemd/system/{u}.d/{T.DROPIN}').exists() for u in T.VECCHI)
    assert all(host.units[u]['ActiveState'] == 'active' for u in ATTIVE)
    assert host.containers[ANT_ID]['State']['Running'] is True


# ------------------------------------------------------------------ correzioni EVX: sorgente
def _git(cwd, *a, env=None):
    e = {'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1',
         'GIT_AUTHOR_NAME': 'x', 'GIT_AUTHOR_EMAIL': 'x@x', 'GIT_COMMITTER_NAME': 'x', 'GIT_COMMITTER_EMAIL': 'x@x',
         **(env or {})}
    return subprocess.run(['git', '-C', str(cwd), *a], check=True, capture_output=True, text=True, env=e).stdout.strip()


@pytest.fixture
def sorgente(host, tmp_path, monkeypatch):
    """Una sorgente EVX sintetica, con la patch vera ridotta a un file, e i valori attesi calcolati qui."""
    base = host.p('/root/evx-src-base')
    (base / 'evolution-x').mkdir(parents=True)
    (base / 'evolution-x/a.py').write_text('x = 1\n')
    (base / 'evolution-x/run.sh').write_text('#!/bin/sh\n')
    os.chmod(base / 'evolution-x/run.sh', 0o755)
    _git(base, 'init', '-q')
    _git(base, 'add', '-A')
    _git(base, 'commit', '-q', '-m', 'base')
    patch = tmp_path / 'p.patch'
    w = tmp_path / 'w'
    _git(tmp_path, 'clone', '-q', str(base), str(w))
    (w / 'evolution-x/a.py').write_text('x = 2\n')
    (w / 'evolution-x/test_new.py').write_text('def test(): pass\n')
    _git(w, 'add', '-A')
    patch.write_text(_git(w, 'diff', '--cached', '--binary') + '\n')
    pk = tmp_path / 'pacchetto'
    (pk / 'evx').mkdir(parents=True)
    os.replace(patch, pk / 'evx/evx-sorgente-20261129.patch')
    (pk / 'evx/messaggio-commit.txt').write_text('fix: prova\n')
    monkeypatch.setattr(T, 'HERE', pk)
    albero_nuovo = _git(w, 'write-tree')
    ident = {'GIT_AUTHOR_NAME': 'Claude Code', 'GIT_AUTHOR_EMAIL': 'noreply@anthropic.com',
             'GIT_COMMITTER_NAME': 'Claude Code', 'GIT_COMMITTER_EMAIL': 'noreply@anthropic.com',
             'GIT_AUTHOR_DATE': T.ATTESI['data_commit'], 'GIT_COMMITTER_DATE': T.ATTESI['data_commit']}
    commit = _git(w, 'commit-tree', albero_nuovo, '-p', _git(base, 'rev-parse', 'HEAD'), '-F',
                  str(pk / 'evx/messaggio-commit.txt'), env=ident)
    files = ['evolution-x/a.py', 'evolution-x/run.sh', 'evolution-x/test_new.py']
    attesi = dict(T.ATTESI, commit_base=_git(base, 'rev-parse', 'HEAD'), albero_base=_git(base, 'rev-parse', 'HEAD^{tree}'),
                  albero_nuovo=albero_nuovo, commit_nuovo=commit, stage_nuovo=T._hash_stage(w, files),
                  sorgente_base='/root/evx-src-base', sorgente_nuova='/root/evx-src-nuova')
    return attesi


def test_sorgente_corretta_riproduce_commit_albero_e_stage_attesi(host, sorgente):
    nuova = T.prepara_sorgente(host, reg(host), sorgente)
    assert _git(nuova, 'rev-parse', 'HEAD') == sorgente['commit_nuovo']
    assert (nuova / '.git/HEAD').read_text().strip() == sorgente['commit_nuovo']     # HEAD staccato
    assert (nuova / 'evolution-x/a.py').read_text() == 'x = 2\n'
    assert os.stat(nuova / 'evolution-x/run.sh').st_mode & 0o111
    assert _git(host.p('/root/evx-src-base'), 'status', '--porcelain') == ''        # la base non si tocca
    assert T.prepara_sorgente(host, reg(host), sorgente) == nuova                  # ripetibile


@pytest.mark.parametrize('guasto', ['base_modificata', 'albero_diverso', 'commit_atteso_diverso'])
def test_sorgente_rifiutata(host, sorgente, guasto):
    if guasto == 'base_modificata':
        (host.p('/root/evx-src-base') / 'evolution-x/a.py').write_text('manomesso\n')
    elif guasto == 'albero_diverso':
        sorgente = dict(sorgente, albero_base='0' * 40)
    else:
        sorgente = dict(sorgente, commit_nuovo='0' * 40)
    with pytest.raises(T.Errore):
        T.prepara_sorgente(host, reg(host), sorgente)


# ------------------------------------------------------------------ correzioni EVX: installazione
INSTALLER_EVX = (Path('/opt/superbot-evx-stage-f3277267250b216f/evolution-x/install/evx_install.py'),
                 Path('/tmp/claude-1001/-home-superbot-agent-brain-unico-lab/5a01059f-2b59-4605-a79d-1e4cc9e33966/'
                      'scratchpad/evx-fix/evolution-x/install/evx_install.py'))


def _installer_vero():
    """L'installer EVX vero (stage f3277 sulla VPS, o la copia di lavoro): ``_stage`` e ``rollback`` non cambiano
    fra 80e4d78 e d1778c0 (confrontati il 29/11)."""
    import importlib.util
    f = next((p for p in INSTALLER_EVX if p.is_file()), None)
    if f is None:
        pytest.skip('installer EVX vero non disponibile')
    spec = importlib.util.spec_from_file_location('evx_install_vero', f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def evx_pronto(host, monkeypatch, tmp_path):
    pk = tmp_path / 'pk'
    (pk / 'evx').mkdir(parents=True)
    file_evx = {}
    for rel, txt in (('evx/evx-sorgente-20261129.patch', 'p'), ('evx/messaggio-commit.txt', 'm'),
                     ('evx/collector.py', 'NUOVO COLLECTOR\n'), ('evx/superbot-evx-ops', 'NUOVO OPS\n')):
        (pk / rel).write_text(txt)
        file_evx[rel] = T.sha256_file(pk / rel)
    import shutil
    shutil.copytree(Path(T.__file__).parent / 'laboratorio', pk / 'laboratorio')
    for u in T.PROTEZIONE_EVX:
        f = host.p(f'/etc/systemd/system/{u}')
        if not f.exists():
            f.write_text(f'[Service]\nExecStart=/x {u}\n')
    for d in ('/usr', '/usr/local', '/usr/local/bin', '/usr/local/lib', '/usr/local/sbin', '/etc',
              '/etc/systemd', '/etc/systemd/system'):                    # come su un sistema vero: 0755
        host.p(d).mkdir(exist_ok=True)
        os.chmod(host.p(d), 0o755)
    monkeypatch.setattr(T, 'HERE', pk)
    monkeypatch.setattr(T, 'FILE_EVX', file_evx)
    # sorgente git vera, creata come il 29/11 dalla prima esecuzione: umask 077 (file 0600, cartelle 0700)
    nuova = host.p(T.ATTESI['sorgente_nuova'])
    with T._umask(0o077):
        (nuova / 'evolution-x/install').mkdir(parents=True)
        (nuova / 'evolution-x/evx_exit_service.py').write_text('print("uscite")\n')
        (nuova / 'evolution-x/install/avvio.sh').write_text('#!/bin/sh\n')
        os.chmod(nuova / 'evolution-x/install/avvio.sh', 0o700)
        _git(nuova, 'init', '-q')
        _git(nuova, 'add', '-A')
        _git(nuova, 'commit', '-q', '-m', 'evx')
    files = _git(nuova, 'ls-files').splitlines()
    monkeypatch.setitem(T.ATTESI, 'stage_nuovo', T._hash_stage(nuova, files))
    monkeypatch.setattr(T, 'prepara_sorgente', lambda h, r, a=None: nuova)
    monkeypatch.setattr(T, '_confronta_unita', lambda h, n: [])
    for unita, utente in (('superbot-evx-brain-exit.service', 'superbot-evx-brain'),
                          ('superbot-evx-alert@.service', 'superbot-evx-alert'),
                          ('superbot-evx-backup.service', 'root')):
        host.p(f'/etc/systemd/system/{unita}').write_text(f'[Service]\nUser={utente}\n')
    (host.root / 'opt' / T.ATTESI['stage_base']).mkdir()
    host.p(T.DASHBOARD_SOCK).write_text('')
    (host.root / 'opt/superbot-evx-current').symlink_to('/opt/' + T.ATTESI['stage_base'])
    ei = _installer_vero()

    def installa(cmd):            # la funzione VERA dell'installer EVX che crea lo stage e sposta il collegamento
        stage, prima = ei._stage(str(host.root), cmd[cmd.index('--source') + 1], [])
        return host._cp(json.dumps({'ok': True, 'stage': stage.name, 'previous': prima}))

    def rollback(cmd):
        return host._cp(json.dumps(ei.rollback(to=cmd[4], root=str(host.root))))
    host.installer['install'] = installa
    host.installer['rollback'] = rollback
    host.installer['start'] = lambda cmd: host._cp(json.dumps({'verified': True, 'mode': 'paused_zero_budget'}))
    host.evx = [evx_ok()] + [evx_ok(versione={'commit': T.ATTESI['commit_nuovo']})]
    return host


def test_preflight_ram_ufficiale_non_superato_nessuna_modifica(evx_pronto):
    host = evx_pronto
    host.installer['preflight'] = lambda cmd: host._cp('{"memory_available": "1324 MiB"}', rc=1)
    with pytest.raises(T.Errore, match='preflight'):
        T.installa_evx(host, reg(host))
    assert not any(c[3:4] == ['install'] or c[:2] == ['systemctl', 'restart'] for c in host.calls)
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'VECCHIO OPS\n'


def test_installazione_completa_riavvia_prima_le_uscite_e_collauda_dieci_campioni(evx_pronto):
    host = evx_pronto
    T.installa_evx(host, reg(host), impronta='ab' * 32)
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    assert restart[0] == 'superbot-evx-brain-exit.service' and len(restart) == len(T.EVX_SERVIZI)
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'NUOVO OPS\n'
    assert host.p('/usr/local/lib/superbot-evx-ops/collector.py').read_text() == 'NUOVO COLLECTOR\n'
    k = host.p('/etc/superbot-evolution-x/dashboard-close-key.sha256')
    assert k.read_text() == 'ab' * 32 + '\n' and oct(k.stat().st_mode & 0o777) == '0o644'
    assert sum(1 for c in host.calls if c[0] == '/usr/local/sbin/superbot-evx-ops') == 11
    assert any(c[:3] == ['/usr/bin/python3', '-I', '-c'] and 'verify_into' in c[3] for c in host.calls)
    assert any(c[3:5] == ['backup', '--out'] for c in host.calls)
    assert reg(host).stato()['evx_stage'] == T.ATTESI['stage_nuovo']


def test_senza_impronta_le_chiusure_manuali_restano_bloccate_e_la_prova_dal_vivo_lo_conferma(evx_pronto):
    T.installa_evx(evx_pronto, reg(evx_pronto))
    k = evx_pronto.p(T.CHIAVE_CHIUSURA)
    assert k.read_text() == T.BLOCCO_CHIUSURE and oct(k.stat().st_mode & 0o777) == '0o644'
    prove = [c for c in evx_pronto.calls if c[0] == 'http_unix']
    assert len(prove) == 1 and 'POST /close' in prove[0][2]
    # le uscite automatiche non sono state toccate oltre al riavvio previsto
    assert [c[2] for c in evx_pronto.calls if c[:2] == ['systemctl', 'stop']] == []


def test_contenuto_di_blocco_e_rifiutato_dal_codice_vero_della_dashboard(tmp_path):
    import importlib.util
    src = Path('/tmp/claude-1001/-home-superbot-agent-brain-unico-lab/5a01059f-2b59-4605-a79d-1e4cc9e33966/'
               'scratchpad/evx-fix/evolution-x')
    if not src.is_dir():
        pytest.skip('copia di lavoro EVX assente')
    import sys
    sys.path[:0] = [str(src), str(src.parent), str(src.parent / 'backend')]
    try:
        import evx_dashboard_service as svc
        import evx_dashboard_page as page
    finally:
        del sys.path[:3]
    f = tmp_path / 'k'
    f.write_text(T.BLOCCO_CHIUSURE)
    os.chmod(f, 0o644)
    cfg = svc.close_key_config(f, owner_uid=os.geteuid())
    assert cfg == ''                                                  # presente ma non valida: tutto rifiutato
    called = []
    app = page.application(str(tmp_path), owner_uid=os.geteuid(), read_gid=os.getegid(), close_key_sha256=cfg,
                           bridge=lambda pid: called.append(pid))
    corpo = b'token=prova-transizione&position_id=prova-transizione&confirm=yes'
    env = {'REQUEST_METHOD': 'POST', 'PATH_INFO': '/close', 'QUERY_STRING': '', 'HTTP_HOST': 'localhost',
           'CONTENT_TYPE': 'application/x-www-form-urlencoded', 'CONTENT_LENGTH': str(len(corpo)),
           'wsgi.input': io.BytesIO(corpo), 'HTTP_X_EVX_CLOSE_KEY': 'a' * 64}
    st = []
    body = b''.join(app(env, lambda s, h: st.append(s)))
    assert st == ['409 Conflict'] and b'close_key' in body and called == []
    # con la risposta vera, la prova della procedura riconosce il rifiuto
    class H(T.Host):
        def http_unix(self, sock, raw):
            return b'HTTP/1.0 409 Conflict\r\n\r\n' + body
    assert T.prova_chiusura_senza_chiave(H(tmp_path))


def test_chiave_valida_installata_dopo_e_prova_ripetuta(evx_pronto):
    host = evx_pronto
    T.installa_evx(host, reg(host))
    host.calls.clear()
    with pytest.raises(T.Errore):
        T.installa_chiave(host, reg(host), 'xyz')
    os.unlink(host.p('/opt/superbot-evx-current'))
    (host.root / 'opt' / T.ATTESI['stage_nuovo']).mkdir(exist_ok=True)
    host.p('/opt/superbot-evx-current').symlink_to('/opt/' + T.ATTESI['stage_nuovo'])
    T.installa_chiave(host, reg(host), 'ef' * 32)
    assert host.p(T.CHIAVE_CHIUSURA).read_text() == 'ef' * 32 + '\n'
    assert [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']] == ['superbot-evx-dashboard-web.service']
    host.risposta_chiusura = b'HTTP/1.0 200 OK\r\n\r\naccodata'
    with pytest.raises(T.Errore, match='NON'):
        T.installa_chiave(host, reg(host), 'ef' * 32)


def test_impronta_malformata_rifiutata_prima_di_tutto(evx_pronto):
    with pytest.raises(T.Errore, match='impronta'):
        T.installa_evx(evx_pronto, reg(evx_pronto), impronta='AB' * 32)
    assert evx_pronto.calls == []


@pytest.mark.parametrize('guasto', ['critico_dopo', 'avvio_non_verificato', 'install_fallita', 'commit_vecchio'])
def test_guasto_dopo_l_installazione_provoca_il_rollback_automatico(evx_pronto, guasto):
    host = evx_pronto
    if guasto == 'critico_dopo':
        host.evx = [evx_ok()] + [evx_ok(versione={'commit': T.ATTESI['commit_nuovo']})] * 4 + \
            [evx_ok(esito='CRITICO', uscite={'exit_service_healthy': False},
                    versione={'commit': T.ATTESI['commit_nuovo']})] * 6
    elif guasto == 'avvio_non_verificato':
        host.installer['start'] = lambda cmd: host._cp(json.dumps({'verified': False}), rc=1)
    elif guasto == 'install_fallita':
        host.installer['install'] = lambda cmd: host._cp(json.dumps({'ok': False, 'preflight': []}), rc=1)
    else:
        host.evx = [evx_ok()]
    with pytest.raises(T.Errore):
        T.installa_evx(host, reg(host), impronta='cd' * 32)
    rb = [c for c in host.calls if c[3:4] == ['rollback']]
    assert rb and rb[0][4] == T.ATTESI['stage_base']
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'VECCHIO OPS\n'
    assert host.p('/usr/local/lib/superbot-evx-ops/collector.py').read_text() == 'VECCHIO COLLECTOR\n'
    assert not host.p('/etc/superbot-evolution-x/dashboard-close-key.sha256').exists()


@pytest.mark.parametrize('guasto', ['chiusura_accettata', 'backup_evx_incoerente'])
def test_chiusura_non_bloccata_o_backup_evx_incoerente(evx_pronto, guasto):
    host = evx_pronto
    if guasto == 'chiusura_accettata':
        host.risposta_chiusura = b'HTTP/1.0 409 Conflict\r\n\r\nChiusura non eseguita (refused: token).'
    else:
        host.verifica_evx = {'journal_events': 6, 'journal_head': 'h6'}
    with pytest.raises(T.Errore):
        T.installa_evx(host, reg(host))
    if guasto == 'chiusura_accettata':
        assert any(c[3:4] == ['rollback'] for c in host.calls)
    else:
        assert not any(c[3:4] == ['install'] for c in host.calls)     # fermato prima di installare


def test_evx_non_in_pausa_rifiuta_l_installazione(evx_pronto):
    evx_pronto.evx = [evx_ok(pausa_mandato={'paused': False})]
    with pytest.raises(T.Errore, match='pausa'):
        T.installa_evx(evx_pronto, reg(evx_pronto))
    assert not any(c[3:4] == ['preflight'] for c in evx_pronto.calls)


def test_comando_tutto_si_ferma_al_primo_problema(host):
    host.evx = [evx_ok(pausa_mandato={'paused': False})]
    assert T.main(['tutto'], host=host) == 1
    assert not (host.root / 'root/superbot-archivio-storico').exists()
    assert not any(c[:2] == ['systemctl', 'stop'] for c in host.calls)


def test_i_valori_attesi_del_pacchetto_vero_coincidono_con_i_file():
    here = Path(T.__file__).resolve().parent
    for rel, h in T.FILE_EVX.items():
        assert T.sha256_file(here / rel) == h, rel
    ops = (here / 'evx/superbot-evx-ops').read_text()
    assert f"'{T.ATTESI['stage_nuovo'][-16:]}': '{T.ATTESI['commit_nuovo']}'" in ops
    assert T.sha256_file(here / 'evx/collector.py') in ops
    assert T.ATTESI['sorgente_nuova'] + '/.git/HEAD' in ops


def test_cartella_illeggibile_o_run_acceso_senza_journal_bloccano(host, monkeypatch):
    real_walk = os.walk

    def walk(top, onerror=None, **kw):
        if 'superbot-ai-arena-paper' in str(top):
            onerror(PermissionError(13, 'Permission denied', str(top)))
        yield from real_walk(top, onerror=onerror, **kw)
    assert T.verifica(host, reg(host))['bloccanti'] == []
    monkeypatch.setattr(T.os, 'walk', walk)
    assert T.verifica(host, reg(host))['bloccanti']
    monkeypatch.setattr(T.os, 'walk', real_walk)
    (host.root / 'opt/superbot-ai-arena-paper/qwen/r/journal.db').unlink()
    v = T.verifica(host, reg(host))
    assert any('nessuna posizione' in b for b in v['bloccanti'])


# ------------------------------------------------------------------ copia esterna cifrata (age vero, git vero)
@pytest.fixture
def chiavi(tmp_path):
    k = tmp_path / 'proprietario.key'
    subprocess.run(['age-keygen', '-o', str(k)], check=True, capture_output=True)
    pub = subprocess.run(['age-keygen', '-y', str(k)], check=True, capture_output=True, text=True).stdout.strip()
    return k, pub


def _esterna_pronta(host, tmp_path, pub, monkeypatch):
    remoto = tmp_path / 'remoto.git'
    subprocess.run(['git', 'init', '-q', '--bare', str(remoto)], check=True)
    host.p('/etc/superbot-evolution-x/backup-recipients.txt').write_text(f'# proprietario\n{pub}\n')
    host.p(T.OFFSITE_CFG).write_text(json.dumps({'remote': str(remoto), 'ssh_key': None, 'known_hosts': None,
                                                 'recipient_file': '/etc/superbot-evolution-x/backup-recipients.txt'}))
    monkeypatch.setattr(T, 'PARTE_BYTES', 700)
    host.p('/var/lib').mkdir(parents=True, exist_ok=True)
    (host.root / 'opt/superbot-desk-data/hawk/grande.bin').write_bytes(os.urandom(5000))
    g = reg(host)
    T.backup_storico(host, g)
    return g, remoto


def test_copia_esterna_cifrata_decifrabile_dal_proprietario_e_inviata_senza_credenziali(host, tmp_path, chiavi,
                                                                                      monkeypatch):
    k, pub = chiavi
    g, remoto = _esterna_pronta(host, tmp_path, pub, monkeypatch)
    e = T.copia_esterna(host, g)
    est = Path(e['dir'])
    assert e['inviata'] and not (est / '.chiave-di-prova').exists()
    clone = tmp_path / 'clone'
    subprocess.run(['git', 'clone', '-q', '--branch', T.RAMO_ESTERNO, str(remoto), str(clone)], check=True)
    files = sorted(p.name for p in (clone / 'storico-vecchi-motori').iterdir() for p in p.iterdir())
    assert not any('credenziali' in f for f in files)
    parti = sorted((clone / 'storico-vecchi-motori').glob('*/storico.tar.gz.age.part*'))
    assert len(parti) > 1
    ric = tmp_path / 'ric.age'
    ric.write_bytes(b''.join(p.read_bytes() for p in parti))
    out = tmp_path / 'storico.tar.gz'
    subprocess.run(['age', '-d', '-i', str(k), '-o', str(out), str(ric)], check=True)
    assert T.sha256_file(out) == T.sha256_file(Path(g.stato()['backup']) / 'storico.tar.gz')
    subprocess.run(['age', '-d', '-i', str(k), '-o', str(tmp_path / 'c'), str(est / 'credenziali.tar.gz.age')],
                   check=True)
    with pytest.raises(T.Errore, match='esiste'):
        T.copia_esterna(host, g)


def test_copia_esterna_non_sovrascrive_un_ramo_remoto_esistente(host, tmp_path, chiavi, monkeypatch):
    _, pub = chiavi
    g, remoto = _esterna_pronta(host, tmp_path, pub, monkeypatch)
    w = tmp_path / 'w'
    subprocess.run(['git', 'init', '-q', str(w)], check=True)
    (w / 'x').write_text('x')
    e = {'GIT_AUTHOR_NAME': 'x', 'GIT_AUTHOR_EMAIL': 'x@x', 'GIT_COMMITTER_NAME': 'x', 'GIT_COMMITTER_EMAIL': 'x@x',
         'PATH': '/usr/bin:/bin'}
    for c in (['add', '-A'], ['commit', '-q', '-m', 'x'], ['push', '-q', str(remoto), f'HEAD:refs/heads/{T.RAMO_ESTERNO}']):
        subprocess.run(['git', '-C', str(w), *c], check=True, env=e)
    with pytest.raises(T.Errore, match='esiste gia'):
        T.copia_esterna(host, g)


def test_copia_esterna_oltre_il_limite_resta_da_scaricare(host, tmp_path, chiavi, monkeypatch):
    _, pub = chiavi
    g, remoto = _esterna_pronta(host, tmp_path, pub, monkeypatch)
    monkeypatch.setattr(T, 'MAX_INVIO_MIB', -1)
    e = T.copia_esterna(host, g)
    assert not e['inviata'] and (Path(e['dir']) / 'storico.tar.gz.age').is_file()


def test_copia_esterna_rifiutata_se_il_backup_e_stato_alterato(host, tmp_path, chiavi, monkeypatch):
    _, pub = chiavi
    g, _ = _esterna_pronta(host, tmp_path, pub, monkeypatch)
    b = Path(g.stato()['backup'])
    with open(b / 'storico.tar.gz', 'r+b') as f:
        f.seek(40)
        f.write(b'\xff\xff\xff')
    with pytest.raises((T.Errore, Exception)):
        T.copia_esterna(host, g)
    assert not (b / 'esterna').exists()


def test_copia_esterna_che_non_si_decifra_nel_file_originale_e_rifiutata(host, tmp_path, chiavi, monkeypatch):
    _, pub = chiavi
    g, _ = _esterna_pronta(host, tmp_path, pub, monkeypatch)
    vera = T._age_cifra

    def sbagliata(src, dst, dest_):
        alt = tmp_path / 'altro'
        alt.write_bytes(b'contenuto diverso')
        vera(alt, dst, dest_)
    monkeypatch.setattr(T, '_age_cifra', sbagliata)
    with pytest.raises(T.Errore, match='decifratura di prova'):
        T.copia_esterna(host, g)
    assert not (Path(g.stato()['backup']) / 'esterna' / '.chiave-di-prova').exists()


def test_esito_pubblico_leggibile_senza_root_e_senza_segreti(host, tmp_path, chiavi, monkeypatch):
    host.containers[WEB_ID]['Config']['Env'].append('DEEPSEEK_API_KEY=SEGRETOdeepseek123')
    assert T.main(['verifica'], host=host) == 0
    f = host.p(T.ESITO_PUBBLICO)
    assert oct(f.stat().st_mode & 0o777) == '0o644' and oct(f.parent.stat().st_mode & 0o777) == '0o755'
    d = json.loads(f.read_text())
    assert d['comando'] == 'verifica' and d['esito'] == 'OK' and d['verifica']['controlli']
    host.evx = [evx_ok(pausa_mandato={'paused': False})]
    assert T.main(['completa'], host=host) == 1
    d = json.loads(f.read_text())
    assert d['esito'] == 'FERMATO' and 'verifica non superata' in d['errore']
    assert not any(c[:2] == ['systemctl', 'stop'] for c in host.calls)


def test_completa_esegue_tutto_e_la_copia_esterna_e_pubblica_l_esito(evx_pronto, tmp_path, chiavi, monkeypatch):
    host = evx_pronto
    _, pub = chiavi
    remoto = tmp_path / 'remoto.git'
    subprocess.run(['git', 'init', '-q', '--bare', str(remoto)], check=True)
    host.p('/etc/superbot-evolution-x/backup-recipients.txt').write_text(pub + '\n')
    host.p(T.OFFSITE_CFG).write_text(json.dumps({'remote': str(remoto), 'ssh_key': None, 'known_hosts': None,
                                                 'recipient_file': '/etc/superbot-evolution-x/backup-recipients.txt'}))
    host.p('/var/lib').mkdir(parents=True, exist_ok=True)
    host.evx = [evx_ok()] * 4 + [evx_ok(versione={'commit': T.ATTESI['commit_nuovo']})]
    assert T.main(['completa'], host=host) == 0
    d = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    assert d['esito'] == 'OK' and d['stato']['evx_stage'] == T.ATTESI['stage_nuovo']
    assert d['stato']['copia_esterna']['inviata'] is True
    testo = host.p(T.ESITO_PUBBLICO).read_text()
    assert 'SEGRETO' not in testo and 'PRIVATA' not in testo


# ------------------------------------------------------------------ 29/11 11:01: guasto reale e ripresa
def _vecchio_comportamento(monkeypatch):
    """La prima esecuzione: umask 077 ereditato dall'installer, sorgente con i permessi dell'umask 077."""
    monkeypatch.setattr(T, 'UMASK_EVX', 0o077)
    monkeypatch.setattr(T, 'allinea_permessi_sorgente', lambda h, n: T.permessi_attesi(h, n))


def test_guasto_reale_lo_stage_nato_0700_ferma_tutto_prima_di_ogni_riavvio(evx_pronto, monkeypatch):
    host = evx_pronto
    _vecchio_comportamento(monkeypatch)
    with T._umask(0o077), pytest.raises(T.Errore, match='non utilizzabile dai servizi EVX') as e:
        T.installa_evx(host, reg(host))
    stage = host.root / 'opt' / T.ATTESI['stage_nuovo']
    assert oct(stage.stat().st_mode & 0o777) == '0o700'                            # come sulla VPS alle 11:01
    assert oct((stage / 'evolution-x/evx_exit_service.py').stat().st_mode & 0o777) == '0o600'
    assert 'invece di 0o755' in str(e.value)
    i_rb = next(i for i, c in enumerate(host.calls) if c[3:4] == ['rollback'])
    assert not any(c[:2] == ['systemctl', 'restart'] for c in host.calls[:i_rb])   # nessun servizio sullo stage rotto
    assert os.readlink(host.p('/opt/superbot-evx-current')) == '/opt/' + T.ATTESI['stage_base']
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'VECCHIO OPS\n'


def test_guasto_reale_anche_con_permessi_giusti_la_prova_come_servizio_decide(evx_pronto, monkeypatch):
    host = evx_pronto
    monkeypatch.setattr(T, 'problemi_permessi_stage', lambda s, m: [])               # solo la lettura vera
    _vecchio_comportamento(monkeypatch)
    with T._umask(0o077), pytest.raises(T.Errore, match='superbot-evx-alert: .*non accessibili'):
        T.installa_evx(host, reg(host))
    utenti = sorted(c[2] for c in host.calls if c[0] == '/usr/sbin/runuser')
    assert utenti == ['superbot-evx-alert', 'superbot-evx-brain']                    # root escluso, allarmi inclusi


def test_corretto_lo_stage_e_leggibile_dai_servizi_anche_con_lo_script_a_umask_077(evx_pronto):
    host = evx_pronto
    with T._umask(0o077):                                                           # come main()
        T.installa_evx(host, reg(host))
    stage = host.root / 'opt' / T.ATTESI['stage_nuovo']
    assert T.problemi_permessi_stage(stage, T.permessi_attesi(host, host.p(T.ATTESI['sorgente_nuova']))) == []
    assert oct((stage / 'evolution-x/install/avvio.sh').stat().st_mode & 0o777) == '0o755'
    assert oct((stage / 'evolution-x/evx_exit_service.py').stat().st_mode & 0o777) == '0o644'
    prima = min(i for i, c in enumerate(host.calls) if c[:2] == ['systemctl', 'restart'])
    assert any(c[0] == '/usr/sbin/runuser' for c in host.calls[:prima])             # verificato PRIMA dei riavvii
    assert reg(host).stato()['evx_stage'] == T.ATTESI['stage_nuovo']


def test_lo_stage_della_prova_fallita_e_messo_da_parte_e_rifatto_mai_cancellato(evx_pronto, monkeypatch):
    host = evx_pronto
    with monkeypatch.context() as m:
        _vecchio_comportamento(m)
        with T._umask(0o077), pytest.raises(T.Errore):
            T.installa_evx(host, reg(host))
    with T._umask(0o077):
        T.installa_evx(host, reg(host))
    scartati = list(host.p(T.SCARTATI).iterdir())
    assert len(scartati) == 1 and scartati[0].name.startswith(T.ATTESI['stage_nuovo'])
    assert (scartati[0] / 'evolution-x/evx_exit_service.py').read_text() == 'print("uscite")\n'   # conservato
    assert reg(host).stato()['stage_scartati'] == [str(scartati[0])]
    stage = host.root / 'opt' / T.ATTESI['stage_nuovo']
    assert oct(stage.stat().st_mode & 0o777) == '0o755'


def test_stage_nuovo_gia_corrente_non_viene_spostato(evx_pronto):
    host = evx_pronto
    T.installa_evx(host, reg(host))
    with pytest.raises(T.Errore, match='gia\' quello corrente'):
        T.scarta_stage_difettoso(host, reg(host), T.ATTESI, {'evolution-x/x.py': 0o644})


def test_riavvio_fallito_riporta_la_diagnosi_di_systemd_e_fa_il_rollback(evx_pronto):
    host = evx_pronto
    host.riavvio_fallito['superbot-evx-brain-exit.service'] = 200
    with pytest.raises(T.Errore, match='CHDIR') as e:
        T.installa_evx(host, reg(host))
    assert '"ExecMainStatus": "200"' in str(e.value)
    assert any(c[3:4] == ['rollback'] for c in host.calls)
    assert os.readlink(host.p('/opt/superbot-evx-current')) == '/opt/' + T.ATTESI['stage_base']


def test_rollback_che_non_ritrova_le_uscite_sane_lo_dice_chiaramente(evx_pronto):
    host = evx_pronto
    host.units['superbot-evx-brain-exit.service']['StatusText'] = 'starting'
    with pytest.raises(T.Errore, match='NON RISULTA SANO'):
        T.rollback_evx(host, reg(host))


TORO = '/opt/superbot-desk-data/bull/archive/20261029-112526/state_v2.json'


def _fermato_alla_fase_evx(host, monkeypatch):
    """Riproduce il 29/11: verifica, backup, dismissione riusciti; installazione EVX fallita e annullata."""
    host.p(TORO).parent.mkdir(parents=True)
    host.p(TORO).write_text(json.dumps({'classic_scalp': {'positions': {'t1': {'side': 'long', 'qty': '1'}}}}))
    host.p('/var/lib').mkdir(parents=True, exist_ok=True)
    with monkeypatch.context() as m:
        _vecchio_comportamento(m)
        assert T.main(['completa'], host=host) == 1
    d = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    assert d['esito'] == 'FERMATO' and d['stato']['dismissione_utc'] and d['stato']['evx_rollback_utc']
    T.installa_protezioni(host, reg(host))
    host.calls.clear()
    host.evx = [evx_ok()] + [evx_ok(versione={'commit': T.ATTESI['commit_nuovo']})]   # 1 prima, 10 dopo


def test_riprendi_non_ripete_backup_ne_dismissione_e_installa_le_correzioni(evx_pronto, monkeypatch):
    host = evx_pronto
    _fermato_alla_fase_evx(host, monkeypatch)
    toro_prima = host.p(TORO).read_bytes()
    host.allarmi_falliti = ['superbot-evx-alert@superbot-evx-brain-exit.service.service']
    assert T.main(['riprendi'], host=host) == 0
    assert len(list(host.p('/root/superbot-archivio-storico').iterdir())) == 1        # nessun nuovo backup
    assert not any(c[:2] in (['systemctl', 'stop'], ['docker', 'stop'], ['docker', 'update']) for c in host.calls)
    assert host.p(TORO).read_bytes() == toro_prima                                    # contabilita' Toro intatta
    assert ['systemctl', 'reset-failed', 'superbot-evx-alert@superbot-evx-brain-exit.service.service'] in host.calls
    d = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    assert d['comando'] == 'riprendi' and d['esito'] == 'OK'
    assert d['stato']['evx_stage'] == T.ATTESI['stage_nuovo'] and d['stato']['ripresa']['toro_storico_intatto'] >= 1
    assert d['stato']['stage_scartati'] and set(d['stato']['backup_dimensioni_mib']) == {'storico.tar.gz',
                                                                                         'credenziali.tar.gz'}
    assert 'copia_esterna' not in d['stato']                                          # in attesa di decisione


@pytest.mark.parametrize('guasto', ['vecchio_riacceso', 'blocco_rimosso', 'toro_modificato', 'backup_alterato',
                                    'anteprima_riaccesa'])
def test_riprendi_si_ferma_se_il_punto_raggiunto_non_e_piu_integro(evx_pronto, monkeypatch, guasto):
    host = evx_pronto
    _fermato_alla_fase_evx(host, monkeypatch)
    s = reg(host).stato()
    if guasto == 'vecchio_riacceso':
        host.units['superbot-brain-scalp-p1-runner.service']['ActiveState'] = 'active'
    elif guasto == 'blocco_rimosso':
        host.p(f'/etc/systemd/system/superbot-v3-paper-toro.service.d/{T.DROPIN}').unlink()
    elif guasto == 'toro_modificato':
        host.p(TORO).write_text(json.dumps({'classic_scalp': {'positions': {}}}))
    elif guasto == 'backup_alterato':
        f = Path(s['backup']) / 'MANIFEST.json'
        man = json.loads(f.read_text())
        next(e for e in man['voci'] if e.get('tipo') == 'file')['sha256'] = '0' * 64
        f.write_text(json.dumps(man))
    else:
        host.containers[ANT_ID]['State']['Running'] = True
    assert T.main(['riprendi'], host=host) == 1
    assert not any(c[3:4] == ['install'] for c in host.calls)
    d = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    motivo = {'vecchio_riacceso': "accesi ['superbot-brain-scalp-p1-runner.service']",
              'blocco_rimosso': "senza blocco del riavvio ['superbot-v3-paper-toro.service']",
              'toro_modificato': 'Toro', 'backup_alterato': 'non si verifica', 'anteprima_riaccesa': 'anteprime'}
    assert d['esito'] == 'FERMATO' and motivo[guasto] in d['errore'], d['errore']


def test_riprendi_rifiutato_senza_backup_verificato_e_dismissione(evx_pronto):
    assert T.main(['riprendi'], host=evx_pronto) == 1
    assert not any(c[3:4] == ['install'] for c in evx_pronto.calls)


def test_la_prova_d_accesso_vera_ignora_solo_le_cache_python(tmp_path):
    """Il codice ACCESSO eseguito davvero: cache 0600 ignorate, codice 0600 o cartella 0700 segnalati."""
    st = tmp_path / 'stage'
    (st / 'evolution-x/__pycache__').mkdir(parents=True)
    (st / 'evolution-x/a.py').write_text('x = 1\n')
    (st / 'evolution-x/__pycache__/a.pyc').write_bytes(b'x')
    os.chmod(st / 'evolution-x/__pycache__/a.pyc', 0)
    def prova():
        r = subprocess.run(['/usr/bin/python3', '-I', '-c', T.ACCESSO, str(st)], capture_output=True, text=True)
        return json.loads(r.stdout)['non_leggibili']
    if os.geteuid() == 0:
        pytest.skip('root legge tutto')
    assert prova() == 0
    os.chmod(st / 'evolution-x/a.py', 0)
    assert prova() == 1
    os.chmod(st / 'evolution-x/a.py', 0o644)
    os.chmod(st / 'evolution-x', 0o600)
    assert prova() >= 1
    os.chmod(st / 'evolution-x', 0o755)



# ------------------------------------------------------------------ 29/11: regola permanente sul laboratorio
def test_protezioni_installate_provate_e_senza_toccare_le_regole_di_evx(evx_pronto):
    host = evx_pronto
    prima = {u: host.p(f'/etc/systemd/system/{u}').read_bytes() for u in T.PROTEZIONE_EVX}
    T.installa_protezioni(host, reg(host))
    for u in T.PROTEZIONE_EVX:
        assert host.p(f'/etc/systemd/system/{u}').read_bytes() == prima[u]            # unita' EVX intatte
        d = host.p(f'/etc/systemd/system/{u}.d/{T.DROPIN_PROT}').read_text()
        assert all(k in ('MemoryMin', 'MemoryLow', 'CPUWeight', 'IOWeight', 'OOMScoreAdjust')
                   for k in (r.split('=')[0] for r in d.splitlines() if '=' in r))   # solo risorse
    uscite = host.units['superbot-evx-brain-exit.service']
    assert uscite['MemoryMin'] == str(64 << 20) and uscite['OOMScoreAdjust'] == '-900' and uscite['CPUWeight'] == '1000'
    lab = host.units['user-1001.slice']
    assert lab['MemoryMax'] == str(1 << 30) and lab['MemorySwapMax'] == '0' and lab['CPUQuotaPerSecUSec'] == '1s'
    assert oct(host.p('/usr/local/bin/superbot-lab').stat().st_mode & 0o777) == '0o755'
    g = host.p(f'/etc/systemd/system/{T.UNITA_GUARDIA}').read_text()
    assert 'User=superbot-agent' in g and 'CapabilityBoundingSet=\n' in g and 'ProtectKernelTunables' not in g
    assert not any(c[:2] in (['systemctl', 'restart'], ['systemctl', 'stop']) for c in host.calls)  # EVX non toccato
    assert any(c[0] == '/usr/sbin/runuser' and any('bytearray' in x for x in c) for c in host.calls)
    assert any('--uccidi-ora' in c for c in host.calls)
    assert reg(host).stato()['protezioni']['prova_oom'] == 'ucciso dal kernel'
    T.installa_protezioni(host, reg(host))                                            # ripetibile


@pytest.mark.parametrize('guasto', ['oom_non_applicato', 'guardia_impotente', 'guardia_muta', 'dropin_ignorati',
                                    'file_altrui', 'pacchetto_alterato'])
def test_protezioni_che_non_funzionano_davvero_fermano_tutto(evx_pronto, guasto):
    host = evx_pronto
    if guasto == 'file_altrui':
        f = host.p(f'/etc/systemd/system/system.slice.d/{T.DROPIN_PROT}')
        f.parent.mkdir(parents=True)
        f.write_text('[Slice]\nMemoryMax=10M\n')
    elif guasto == 'pacchetto_alterato':
        (T.HERE / 'laboratorio/guardia.py').write_text('print("altro")\n')
    else:
        setattr(host, guasto, True)
    with pytest.raises(T.Errore):
        T.installa_protezioni(host, reg(host))
    assert 'protezioni' not in reg(host).stato()


def test_guasto_reale_1347_umask_077_ora_la_guardia_legge_il_suo_script(evx_pronto):
    """29/11 13:47: con l'umask 077 di main() /usr/local/lib/superbot-lab nacque 0700 -> guardia rc 2 in ciclo."""
    host = evx_pronto
    with T._umask(0o077):                                                             # come main()
        T.installa_protezioni(host, reg(host))
    for d in ('/usr/local/lib/superbot-lab', f'/etc/systemd/system/user-1001.slice.d',
              '/etc/systemd/system/system.slice.d'):
        assert oct(host.p(d).stat().st_mode & 0o777) == '0o755', d
    assert host._per_altri('/usr/local/lib/superbot-lab/guardia.py')
    assert host._per_altri('/usr/local/bin/superbot-lab', esegui=True)
    assert host.units[T.UNITA_GUARDIA]['ActiveState'] == 'active'


def test_ripresa_dallo_stato_reale_della_vps_corregge_le_cartelle_0700(evx_pronto):
    """Stato lasciato dall'esecuzione delle 13:47: cartelle 0700 con dentro solo i nostri file."""
    host = evx_pronto
    with T._umask(0o077):
        for d, nome in (('/usr/local/lib/superbot-lab', 'guardia.py'),
                        ('/etc/systemd/system/system.slice.d', T.DROPIN_PROT),
                        ('/etc/systemd/system/superbot-evx-brain-exit.service.d', T.DROPIN_PROT)):
            host.p(d).mkdir(mode=0o700, parents=True, exist_ok=True)
            (host.p(d) / nome).write_text('vecchio\n' if nome == 'guardia.py' else T.MARCA_PROT + '\n')
            os.chmod(host.p(d), 0o700)
        assert not host._per_altri('/usr/local/lib/superbot-lab/guardia.py')       # il guasto, riprodotto
        T.installa_protezioni(host, reg(host))
    assert oct(host.p('/usr/local/lib/superbot-lab').stat().st_mode & 0o777) == '0o755'
    assert host.p('/usr/local/lib/superbot-lab/guardia.py').read_text() == (T.HERE / 'laboratorio/guardia.py').read_text()
    assert reg(host).stato()['protezioni']['prova_guardia'] == 'processo fermato'


def test_cartelle_con_file_altrui_non_vengono_aperte(evx_pronto):
    """Nessun permesso allargato su dati altrui: una cartella 0700 con un file non nostro resta 0700."""
    host = evx_pronto
    d = host.p('/etc/systemd/system/superbot-evx-forecast.service.d')
    d.mkdir(mode=0o700, parents=True, exist_ok=True)
    (d / 'credentials.conf').write_text('[Service]\nLoadCredential=x:/etc/x\n')
    os.chmod(d, 0o700)
    with T._umask(0o077):
        T.installa_protezioni(host, reg(host))
    assert oct(d.stat().st_mode & 0o777) == '0o700'
    assert (d / T.DROPIN_PROT).is_file()


def test_script_della_guardia_illeggibile_fermo_prima_di_avviare(evx_pronto):
    host = evx_pronto
    d = host.p('/usr/local/lib/superbot-lab')
    d.mkdir(mode=0o700, parents=True)
    (d / 'altro.txt').write_text('non nostro\n')                     # la cartella non e' solo nostra: resta 0700
    os.chmod(d, 0o700)
    with T._umask(0o077), pytest.raises(T.Errore, match='non utilizzabili da superbot-agent: .*guardia.py'):
        T.installa_protezioni(host, reg(host))
    assert not any(c[:2] == ['systemctl', 'enable'] or c[:2] == ['systemctl', 'daemon-reload'] for c in host.calls)
    assert 'protezioni' not in reg(host).stato()


def test_controllo_di_lettura_vero(tmp_path):
    """Il codice LETTURA_LAB eseguito davvero (come lo esegue runuser): un file illeggibile lo fa fallire."""
    ok, chiuso = tmp_path / 'ok.py', tmp_path / 'chiuso.py'
    ok.write_text('x\n')
    chiuso.write_text('x\n')
    os.chmod(chiuso, 0o000)
    prova = lambda *p: subprocess.run(['/usr/bin/python3', '-I', '-c', T.LETTURA_LAB, *map(str, p)],
                                      capture_output=True, text=True)
    assert prova(ok).returncode == 0
    r = prova(ok, chiuso)
    assert r.returncode == 1 and 'chiuso.py' in r.stderr and 'ok.py' not in r.stderr
    os.chmod(chiuso, 0o644)


def test_guardia_che_non_parte_riporta_la_diagnosi(evx_pronto):
    host = evx_pronto
    host.guardia_muta = True
    host.units[T.UNITA_GUARDIA] = {'Result': 'exit-code', 'ExecMainStatus': '2'}
    with pytest.raises(T.Errore, match='guardia del laboratorio non attiva: .*ExecMainStatus'):
        T.installa_protezioni(host, reg(host))


def test_riprendi_rifiutato_senza_protezioni_attive(evx_pronto, monkeypatch):
    host = evx_pronto
    _fermato_alla_fase_evx(host, monkeypatch)
    host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    assert T.main(['riprendi'], host=host) == 1
    assert 'protezioni' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    assert not any(c[3:4] == ['install'] for c in host.calls)


def _modulo(nome, rel):
    import importlib.machinery
    import importlib.util
    loader = importlib.machinery.SourceFileLoader(nome, str(Path(T.__file__).parent / rel))
    spec = importlib.util.spec_from_loader(nome, loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def _cgroup_finto(tmp_path, popolato=True):
    lab = tmp_path / 'app.slice'
    (lab / 'superbot-lab-x.service').mkdir(parents=True)
    (lab / 'cgroup.events').write_text(f'populated {int(popolato)}\nfrozen 0\n')
    (lab / 'memory.pressure').write_text('some avg10=0.00 avg60=0.00 avg300=0.00 total=0\n'
                                         'full avg10=0.00 avg60=0.00 avg300=0.00 total=0\n')
    return lab


def _lettore(psi_some, disp_mib, psi_full=0.0):
    def leggi(p):
        p = str(p)
        if p == '/proc/pressure/memory':
            return (f'some avg10={psi_some} avg60=1.00 avg300=1.00 total=1\n'
                    f'full avg10={psi_full} avg60=0.00 avg300=0.00 total=1\n')
        if p == '/proc/meminfo':
            return f'MemTotal: 3910000 kB\nMemAvailable: {disp_mib * 1024} kB\n'
        return Path(p).read_text()
    return leggi


@pytest.mark.parametrize('some,disp,full,uccide', [(0.0, 2200, 0.0, False),     # VPS tranquilla
                                                   (18.6, 2200, 0.0, True),     # come l'incidente delle 11:22
                                                   (0.0, 650, 0.0, True),       # RAM quasi finita
                                                   (0.0, 2200, 3.0, True)])     # tutti fermi per memoria
def test_guardia_interrompe_i_test_solo_sotto_pressione(tmp_path, some, disp, full, uccide):
    g = _modulo('guardia', 'laboratorio/guardia.py')
    lab = _cgroup_finto(tmp_path)
    stato, evento = g.giro(lab, leggi=_lettore(some, disp, full))
    assert (lab / 'cgroup.kill').exists() is uccide
    assert (evento is not None) is uccide
    if uccide:
        assert evento['unita'] == ['superbot-lab-x.service'] and evento['motivi']


def test_guardia_non_scrive_nulla_se_non_ci_sono_test(tmp_path):
    g = _modulo('guardia', 'laboratorio/guardia.py')
    lab = _cgroup_finto(tmp_path, popolato=False)
    stato, evento = g.giro(lab, leggi=_lettore(50.0, 300))
    assert evento is None and not (lab / 'cgroup.kill').exists() and stato['motivi']


def test_guardia_ferma_un_test_che_soffoca_dentro_il_suo_tetto(tmp_path):
    g = _modulo('guardia', 'laboratorio/guardia.py')
    lab = _cgroup_finto(tmp_path)
    (lab / 'memory.pressure').write_text('some avg10=55.0 avg60=20 avg300=5 total=9\nfull avg10=30 avg60=9 avg300=2 total=9\n')
    _, evento = g.giro(lab, leggi=_lettore(0.5, 2200))
    assert evento and 'sofferenza' in evento['motivi'][0]


class _A:
    memoria, cpu, tempo, pesante, e = '768M', '80%', 600, False, []


def _ambiente_lab(tmp_path, monkeypatch, *, guardia='active', eta=1, tetto='1073741824', disp=2200, some60=0.0,
                  evx=None):
    lab = _modulo('superbot_lab', 'laboratorio/superbot-lab')
    stato = tmp_path / 'stato.json'
    stato.write_text(json.dumps({'ts': time.time() - eta}))
    monkeypatch.setattr(lab, 'STATO_GUARDIA', stato)

    def leggi(p):
        p = str(p)
        if p.endswith('/memory.max'):
            return tetto + '\n'
        if p == '/proc/meminfo':
            return f'MemAvailable: {disp * 1024} kB\n'
        if p == '/proc/pressure/memory':
            return f'some avg10=0.00 avg60={some60} avg300=0.00 total=0\nfull avg10=0.00 avg60=0.00 avg300=0 total=0\n'
        return Path(p).read_text()

    def esegui(cmd, **kw):
        if cmd[:2] == ['systemctl', 'is-active']:
            return subprocess.CompletedProcess(cmd, 0, guardia + '\n', '')
        return subprocess.CompletedProcess(cmd, 0, json.dumps(evx or evx_ok()), '')
    return lab, leggi, esegui


@pytest.mark.parametrize('caso,attesa', [
    ({}, None),
    ({'guardia': 'inactive'}, 'guardia del laboratorio non attiva'),
    ({'eta': 60}, 'guardia ferma'),
    ({'tetto': 'max'}, 'tetto di root'),
    ({'disp': 1300}, 'RAM disponibile'),
    ({'some60': 9.0}, 'pressione di memoria'),
])
def test_lanciatore_controlla_le_risorse_prima_di_partire(tmp_path, monkeypatch, caso, attesa):
    lab, leggi, esegui = _ambiente_lab(tmp_path, monkeypatch, **caso)
    no = lab.controlli(_A(), leggi=leggi, esegui=esegui)
    assert (no == []) if attesa is None else any(attesa in x for x in no), no


@pytest.mark.parametrize('evx,parte', [(None, True), (evx_ok(pausa_mandato={'paused': False}), False),
                                       (evx_ok(capitale_posizioni={'open_positions': [{'id': 1}]}), False),
                                       (evx_ok(pausa_mandato={'ai_budget_authorized': True}), False),
                                       (evx_ok(uscite={'exit_service_healthy': False}), False)])
def test_suite_pesante_solo_con_evx_a_riposo(tmp_path, monkeypatch, evx, parte):
    lab, leggi, esegui = _ambiente_lab(tmp_path, monkeypatch, evx=evx)
    a = _A()
    a.pesante = True
    no = lab.controlli(a, leggi=leggi, esegui=esegui)
    assert (no == []) is parte, no


def test_lanciatore_impone_tetto_priorita_minima_e_vittima_preferita_dell_oom(tmp_path, monkeypatch):
    lab, _, _ = _ambiente_lab(tmp_path, monkeypatch)
    a = _A()
    a.dir, a.comando = '/tmp', ['pytest', '-q']
    nome, cmd = lab.comando(a, 1001)
    s = ' '.join(cmd)
    for p in ('--user', 'MemoryMax=768M', 'MemoryHigh=652M', 'MemorySwapMax=0', 'CPUQuota=80%', 'Nice=19',
              'CPUSchedulingPolicy=idle', 'IOSchedulingClass=idle', 'OOMScoreAdjust=800', 'RuntimeMaxSec=600'):
        assert p in s, p
    assert cmd[-3:] == ['--', 'pytest', '-q'] and nome.startswith('superbot-lab-')
    with pytest.raises(SystemExit):
        lab.main(['--memoria', '2G', '--', 'true'])


# ------------------------------------------------------------------ 29/11: secondo rilascio, Budget Pacing
RICOSTRUZIONE_A968 = Path('/tmp/claude-1001/-home-superbot-agent-brain-unico-lab/5a01059f-2b59-4605-a79d-1e4cc9e33966/'
                          'scratchpad/ricostruzione-a968')


def test_pacing_sorgente_vera_riproduce_commit_albero_e_stage_attesi(host):
    """Il codice d1778c0 ricostruito dallo stage a968 installato (albero 45d662a3 identico) e la patch vera del pacchetto:
    prepara_sorgente produce esattamente albero, commit e stage fissati in ATTESI_PACING."""
    if not (RICOSTRUZIONE_A968 / '.git').is_dir():
        pytest.skip('ricostruzione dello stage a968 assente')
    base = host.p(T.ATTESI_PACING['sorgente_base'])
    base.parent.mkdir(parents=True, exist_ok=True)
    env = {'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1'}
    subprocess.run(['git', 'clone', '-q', '--no-hardlinks', str(RICOSTRUZIONE_A968), str(base)], check=True, env=env)
    _git(base, 'checkout', '-q', '--detach', T.ATTESI_PACING['commit_base'])
    for rel, h in T.FILE_PACING.items():
        assert T.sha256_file(T.HERE / rel) == h, rel
    with T._umask(0o077):                                                             # come main()
        nuova = T.prepara_sorgente(host, reg(host), T.ATTESI_PACING)
    assert _git(nuova, 'rev-parse', 'HEAD') == T.ATTESI_PACING['commit_nuovo']
    assert (nuova / 'evolution-x/budget_pacing.py').is_file()
    modi = T.allinea_permessi_sorgente(host, nuova)
    assert T._hash_stage(nuova, modi) == T.ATTESI_PACING['stage_nuovo']
    ops = (T.HERE / 'pacing/superbot-evx-ops').read_text()
    assert "'19e4c4470e00b070': '5aba2ed61cc9fb6b2ee5a964f9d593f3b171f118'" in ops
    assert "Path('/root/evx-src-5aba2ed/.git/HEAD')" in ops


@pytest.fixture
def pacing_pronto(evx_pronto, monkeypatch, tmp_path):
    """Stato reale dopo la ripresa: protezioni attive, correzioni a968 installate e collaudate."""
    host = evx_pronto
    T.installa_protezioni(host, reg(host))
    T.installa_evx(host, reg(host))
    assert reg(host).stato()['evx_stage'] == T.ATTESI['stage_nuovo']
    (T.HERE / 'pacing').mkdir()
    file_p = {}
    for rel, txt in (('pacing/evx-budget-pacing-20261129.patch', 'pp'), ('pacing/messaggio-commit.txt', 'mp'),
                     ('pacing/superbot-evx-ops', 'OPS PACING\n')):
        (T.HERE / rel).write_text(txt)
        file_p[rel] = T.sha256_file(T.HERE / rel)
    file_p['evx/collector.py'] = T.FILE_EVX['evx/collector.py']
    monkeypatch.setattr(T, 'FILE_PACING', file_p)
    seconda = host.p('/root/evx-src-pacing')
    with T._umask(0o077):
        (seconda / 'evolution-x/install').mkdir(parents=True)
        (seconda / 'evolution-x/evx_exit_service.py').write_text('print("uscite")\n')
        (seconda / 'evolution-x/budget_pacing.py').write_text('QUOTA = 1\n')
        (seconda / 'evolution-x/install/avvio.sh').write_text('#!/bin/sh\n')
        os.chmod(seconda / 'evolution-x/install/avvio.sh', 0o700)
        _git(seconda, 'init', '-q')
        _git(seconda, 'add', '-A')
        _git(seconda, 'commit', '-q', '-m', 'pacing')
    att = dict(T.ATTESI_PACING, stage_base=T.ATTESI['stage_nuovo'], sorgente_nuova='/root/evx-src-pacing',
               stage_nuovo=T._hash_stage(seconda, _git(seconda, 'ls-files').splitlines()))
    monkeypatch.setattr(T, 'ATTESI_PACING', att)
    prima = T.prepara_sorgente
    monkeypatch.setattr(T, 'prepara_sorgente', lambda h, r, a=None: seconda if a and a.get('registro') else prima(h, r, a))
    host.p('/usr/local/sbin/superbot-evx-ops').write_text('NUOVO OPS\n')              # strumenti di a968
    host.evx = [evx_ok()] + [evx_ok(versione={'commit': att['commit_nuovo']})]
    host.calls.clear()
    return host, att


def test_pacing_installato_sopra_a968_senza_toccare_la_chiave(pacing_pronto):
    host, att = pacing_pronto
    k = host.p(T.CHIAVE_CHIUSURA)
    k.write_text('cd' * 32 + '\n')                         # anche una chiave del connettore gia' installata resta
    chiave_prima = k.read_text()
    assert T.main(['pacing'], host=host) == 0
    s = reg(host).stato()
    assert s['evx_stage'] == att['stage_nuovo'] and s['pacing_utc'] and s['evx_stage_prima'] == att['stage_base']
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS PACING\n'
    assert k.read_text() == chiave_prima                                              # chiave non toccata
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    assert restart[0] == 'superbot-evx-brain-exit.service' and len(restart) == len(T.EVX_SERVIZI)
    assert any(c[0] == 'http_unix' for c in host.calls)                              # prova dal vivo ripetuta
    assert oct(host.p('/opt/' + att['stage_nuovo']).stat().st_mode & 0o777) == '0o755'
    assert json.loads(host.p(T.ESITO_PUBBLICO).read_text())['stato']['pacing_utc']
    assert T.main(['pacing'], host=host) == 1                                        # non si ripete
    assert 'gia\' installato' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']


def test_pacing_fallito_torna_ad_a968_con_i_suoi_strumenti_e_la_chiave(pacing_pronto):
    host, att = pacing_pronto
    host.evx = [evx_ok()] + [evx_ok(versione={'commit': 'unknown stage hash'})]     # collaudo non superato
    assert T.main(['pacing'], host=host) == 1
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(T.ATTESI['stage_nuovo'])
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'NUOVO OPS\n'    # non quelli di f3277
    assert host.p(T.CHIAVE_CHIUSURA).read_text() == T.BLOCCO_CHIUSURE                 # chiave non ritirata
    assert 'pacing_utc' not in reg(host).stato()


@pytest.mark.parametrize('guasto', ['senza_correzioni', 'guardia_ferma', 'budget_autorizzato', 'pacchetto_alterato'])
def test_pacing_rifiutato_se_il_punto_di_partenza_non_e_quello_atteso(pacing_pronto, guasto):
    host, att = pacing_pronto
    if guasto == 'senza_correzioni':
        reg(host).salva(evx_stage=T.ATTESI['stage_base'])
    elif guasto == 'guardia_ferma':
        host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    elif guasto == 'budget_autorizzato':
        host.evx = [evx_ok(pausa_mandato={'ai_budget_authorized': True})]
    else:
        (T.HERE / 'pacing/superbot-evx-ops').write_text('OPS MANOMESSO\n')
    assert T.main(['pacing'], host=host) == 1
    assert not any(c[3:4] == ['install'] or c[:2] == ['systemctl', 'restart'] for c in host.calls)
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'NUOVO OPS\n'


def test_rollback_manuale_dal_pacing_torna_ad_a968(pacing_pronto):
    host, att = pacing_pronto
    assert T.main(['pacing'], host=host) == 0
    assert T.main(['rollback-evx'], host=host) == 0
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(T.ATTESI['stage_nuovo'])
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'NUOVO OPS\n'
    assert host.p(T.CHIAVE_CHIUSURA).read_text() == T.BLOCCO_CHIUSURE


# ------------------------------------------------------------------ 29/11: collaudo PAPER di 48 ore
def _ops_collaudo(**over):
    ai = over.pop('ai', {'spend_usd': {'total': '0'}})
    st = evx_ok(**over)
    st['ai'] = ai
    return st


@pytest.fixture
def collaudo_pronto(evx_pronto, monkeypatch):
    """EVX sopra il Budget Pacing, in pausa, protezioni attive, chiavi AI da inserire."""
    host = evx_pronto
    T.installa_protezioni(host, reg(host))
    stage = host.root / 'opt' / T.ATTESI_PACING['stage_nuovo']
    stage.mkdir(exist_ok=True)
    cur = host.root / 'opt/superbot-evx-current'
    cur.unlink()
    cur.symlink_to('/opt/' + T.ATTESI_PACING['stage_nuovo'])
    run = host.p(T.RUN_EVX)
    run.mkdir(parents=True, exist_ok=True)
    (run / 'pause.flag').write_text(T.PAUSA_EVX)
    host.p('/etc/superbot-evolution-x/credstore').mkdir(parents=True, exist_ok=True)
    host.evx = [_ops_collaudo()]
    host.ora = 1795972000000                                     # 29/11 16:26 UTC
    host.adesso_ms = lambda: host.ora
    host.units[T.RUNNER] = {'ActiveState': 'active', 'StatusText': 'runner_halted'}
    host.chiavi_digitate = []

    def interattivo(cmd):
        host.calls.append(['interattivo'] + cmd[:3])
        assert T.CHIAVI_SCRIPT in cmd and not any('sk-' in c for c in cmd)     # mai valori in argv
        assert cmd[5] == T.FONTE_CHIAVI
        esito, nomi = Path(cmd[4]), [x.split('=')[0] for x in cmd[6:]]
        assert cmd[6:] == [f'{n}={T.CHIAVI_FONTE[n]}' for n in T.CHIAVI_AI]
        store = host.p('/etc/superbot-evolution-x/credstore')
        nuove = [n for n in nomi if not (store / f'{n}.cred').exists()]
        for n in nuove:
            (store / f'{n}.cred').write_text('cifrata')
            host.chiavi_digitate.append(n)
        conf = host.p(f'/etc/systemd/system/{T.RUNNER}.d/credentials.conf')
        conf.parent.mkdir(parents=True, exist_ok=True)
        conf.write_text('[Service]\n' + ''.join(f'LoadCredentialEncrypted={n}:/x/{n}.cred\n' for n in nomi))
        esito.write_text(json.dumps({'impostate': nuove, 'presenti': list(nomi), 'unita_diverse': [],
                                     'cambiate': [T.RUNNER] if nuove else []}))
        return subprocess.CompletedProcess(cmd, 0)
    host.interattivo = interattivo
    vecchio = host._dispatch

    def dispatch(cmd):
        if cmd[:3] == ['/usr/bin/python3', '-I', T.INSTALLER_CORRENTE] and cmd[3] == 'authorize':
            caps = dict(x.split('=') for x in cmd[cmd.index('--budget') + 1].split(','))
            host.p(T.AUTH_EVX).write_text(json.dumps({'schema': 'EVX_AI_BUDGET_V1', 'run_id': 'evx-brain-paper-p1',
                                                      'config_sha256': 'c' * 64, 'approved': True,
                                                      'approved_by': 'proprietario', 'daily_cap_usd': caps,
                                                      'expires_at_ms': host.ora + 2 * T.GIORNO_MS}))
            (run / 'pause.flag').unlink()
            host.evx = [_ops_collaudo(pausa_mandato={'paused': False, 'mandate_approved': True,
                                                     'ai_budget_authorized': True})]
            return host._cp(json.dumps(['mandate approved', 'pause removed', 'AI budget authorized']))
        if cmd[:2] == ['systemctl', 'restart'] and cmd[2] == T.RUNNER:
            attivo = host.p(T.AUTH_EVX).exists() and not (run / 'pause.flag').exists()
            host.units[T.RUNNER]['StatusText'] = 'runner_running' if attivo and not host.runner_guasto else 'runner_paused'
            if not attivo:
                host.evx = [_ops_collaudo()]
            return host._cp()
        return vecchio(cmd)
    host.runner_guasto = False
    host._dispatch = dispatch
    _battito_simulato(monkeypatch)
    host.calls.clear()
    return host


def test_il_collaudo_copre_esattamente_due_giorni_utc():
    for now in (1795972000000, 1795996799000, 1795996200000, 1795910400000):
        inizio = T._mezzanotte_successiva(now)
        assert inizio % T.GIORNO_MS == 0 and inizio - now >= 10 * 60 * 1000 and inizio - now <= T.GIORNO_MS + 600_000
        assert (inizio + 48 * 3600 * 1000) // T.GIORNO_MS - inizio // T.GIORNO_MS == 2     # giorni D e D+1, non D+2
    assert T.COLLAUDO == {'deepseek': '1.00', 'claude': '0.50', 'ore': 48, 'tetto_totale_usd': '3.00'}
    from decimal import Decimal
    assert 2 * (Decimal(T.COLLAUDO['deepseek']) + Decimal(T.COLLAUDO['claude'])) == Decimal('3.00')


def test_collaudo_programmato_senza_spesa_fino_alla_mezzanotte(collaudo_pronto):
    host = collaudo_pronto
    assert T.main(['collaudo'], host=host) == 0
    col = reg(host).stato()['collaudo']
    assert col['inizio_ms'] == 1795996800000 and col['fine_ms'] == 1795996800000 + 2 * T.GIORNO_MS
    assert host.chiavi_digitate == list(T.CHIAVI_AI)
    t_inizio = host.p('/etc/systemd/system/superbot-evx-collaudo-inizio.timer').read_text()
    t_fine = host.p('/etc/systemd/system/superbot-evx-collaudo-fine.timer').read_text()
    assert 'OnCalendar=2026-11-30 00:00:00 UTC' in t_inizio and 'Persistent=true' in t_inizio
    assert 'OnCalendar=2026-12-02 00:00:30 UTC' in t_fine and 'Persistent=true' in t_fine
    assert 'transizione.py collaudo-avvia' in host.p('/etc/systemd/system/superbot-evx-collaudo-inizio.service').read_text()
    assert ['systemctl', 'enable', '--now', 'superbot-evx-collaudo-fine.timer'] in host.calls
    assert not host.p(T.AUTH_EVX).exists() and host.p(T.RUN_EVX + '/pause.flag').exists()   # ancora in pausa
    assert not any('authorize' in c for c in host.calls)
    assert T.main(['collaudo'], host=host) == 1                                      # non si riprogramma


@pytest.mark.parametrize('guasto', ['senza_pacing', 'spesa_presente', 'autorizzazione_presente', 'non_in_pausa',
                                    'uscite_non_sane', 'guardia_ferma', 'chiavi_non_caricate'])
def test_collaudo_non_programmabile_se_il_punto_di_partenza_non_e_sicuro(collaudo_pronto, guasto):
    host = collaudo_pronto
    if guasto == 'senza_pacing':
        cur = host.root / 'opt/superbot-evx-current'
        cur.unlink()
        cur.symlink_to('/opt/' + T.ATTESI['stage_nuovo'])
    elif guasto == 'spesa_presente':
        host.evx = [_ops_collaudo(ai={'spend_usd': {'total': '0.0123'}})]
    elif guasto == 'autorizzazione_presente':
        host.p(T.AUTH_EVX).write_text('{}')
    elif guasto == 'non_in_pausa':
        host.evx = [_ops_collaudo(pausa_mandato={'paused': False})]
    elif guasto == 'uscite_non_sane':
        host.evx = [_ops_collaudo(uscite={'exit_service_healthy': False})]
    elif guasto == 'guardia_ferma':
        host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    else:
        inter = host.interattivo

        def senza(cmd):
            r = inter(cmd)
            host.p(f'/etc/systemd/system/{T.RUNNER}.d/credentials.conf').write_text('[Service]\n')
            return r
        host.interattivo = senza
    assert T.main(['collaudo'], host=host) == 1
    assert not host.p('/etc/systemd/system/superbot-evx-collaudo-inizio.timer').exists()
    assert not any('authorize' in c for c in host.calls)


def test_avvio_scrive_la_scadenza_esatta_e_riavvia_solo_il_runner(collaudo_pronto):
    host = collaudo_pronto
    T.main(['collaudo'], host=host)
    host.calls.clear()
    host.ora = 1795996800000 + 65_000                              # il timer parte con un minuto di ritardo
    assert T.main(['collaudo-avvia'], host=host) == 0
    auth = json.loads(host.p(T.AUTH_EVX).read_text())
    assert auth['expires_at_ms'] == 1795996800000 + 2 * T.GIORNO_MS                  # NON ora + 48 h
    assert auth['daily_cap_usd'] == {'deepseek': '1.00', 'claude': '0.50'}
    assert oct(host.p(T.AUTH_EVX).stat().st_mode & 0o777) == '0o644'
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    assert restart == [T.RUNNER]                                                    # uscite mai toccate
    assert not any('close' in ' '.join(c) for c in host.calls)
    assert T.main(['collaudo-avvia'], host=host) == 1                                # non si ripete


@pytest.mark.parametrize('ritardo_ms', [-1000, T.RITARDO_MAX_MS])
def test_avvio_fuori_finestra_rifiutato(collaudo_pronto, ritardo_ms):
    host = collaudo_pronto
    T.main(['collaudo'], host=host)
    host.ora = 1795996800000 + ritardo_ms
    assert T.main(['collaudo-avvia'], host=host) == 1
    assert not host.p(T.AUTH_EVX).exists()


def test_avvio_non_riuscito_rimette_la_pausa_e_ritira_il_budget(collaudo_pronto):
    host = collaudo_pronto
    T.main(['collaudo'], host=host)
    host.ora = 1795996800000 + 1000
    host.runner_guasto = True
    assert T.main(['collaudo-avvia'], host=host) == 1
    assert host.p(T.RUN_EVX + '/pause.flag').read_text() == T.PAUSA_EVX
    assert not host.p(T.AUTH_EVX).exists()
    assert list(host.p('/root/superbot-transizione').glob('ai-budget-collaudo-ritirata-*.json'))    # conservata


def test_fine_del_collaudo_senza_chiusure_forzate_e_uscite_attive(collaudo_pronto):
    host = collaudo_pronto
    T.main(['collaudo'], host=host)
    host.ora = 1795996800000 + 1000
    T.main(['collaudo-avvia'], host=host)
    host.evx = [_ops_collaudo(capitale_posizioni={'open_positions': [{'id': 'p1'}], 'settled_equity': '2003.1',
                                                  'closed_positions': 4})]
    host.calls.clear()
    host.ora = 1795996800000 + 2 * T.GIORNO_MS + 30_000
    assert T.main(['collaudo-termina'], host=host) == 0
    pausa = host.p(T.RUN_EVX + '/pause.flag')
    assert pausa.read_text() == T.PAUSA_EVX and oct(pausa.stat().st_mode & 0o777) == '0o600'
    assert not host.p(T.AUTH_EVX).exists()
    assert len(list(host.p('/root/superbot-transizione').glob('ai-budget-collaudo-ritirata-*.json'))) == 1
    assert [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']] == [T.RUNNER]
    assert not any(c[0] == 'http_unix' or 'close' in ' '.join(c) for c in host.calls)            # nessuna chiusura
    assert ['systemctl', 'disable', '--now', 'superbot-evx-collaudo-inizio.timer'] in host.calls    # fermato davvero
    col = reg(host).stato()['collaudo']
    assert col['terminato_utc'] and col['uscite_sane'] and col['runner_fermo']
    assert T.main(['collaudo-termina'], host=host) == 1                              # una volta sola


def test_esportazione_cifrata_in_streaming_e_recuperabile(tmp_path, monkeypatch):
    """age vero: il proprietario decifra con la SUA chiave; la prova interna usa una chiave effimera."""
    if not shutil_which('age'):
        pytest.skip('age assente')
    host = T.Host(tmp_path / 'h')
    b = host.p('/root/superbot-archivio-storico/20261129T105548Z')
    b.mkdir(parents=True)
    (b / 'storico.tar.gz').write_bytes(os.urandom(3 << 20))
    (b / 'MANIFEST.json').write_text('{"voci": []}')
    (b / 'VERIFICATO.json').write_text('{}')
    (b / 'SHA256SUMS').write_text(''.join(f'{T.sha256_file(b / n)}  {n}\n'
                                          for n in ('MANIFEST.json', 'storico.tar.gz', 'VERIFICATO.json')))
    chiave = tmp_path / 'proprietario.key'
    subprocess.run(['age-keygen', '-o', str(chiave)], check=True, capture_output=True)
    pub = subprocess.run(['age-keygen', '-y', str(chiave)], capture_output=True, text=True).stdout.strip()
    host.p('/etc/superbot-evolution-x').mkdir(parents=True)
    host.p('/etc/superbot-evolution-x/rec.txt').write_text('# proprietario\n' + pub + '\n')
    monkeypatch.setattr(T, 'OFFSITE_CFG', '/etc/superbot-evolution-x/cfg.json')
    host.p(T.OFFSITE_CFG).write_text(json.dumps({'recipient_file': '/etc/superbot-evolution-x/rec.txt'}))
    r = reg(host)
    r.salva(backup=str(b))
    out = io.BytesIO()
    es = T.esporta_storico(host, r, out)
    dati = out.getvalue()
    assert dati.startswith(b'age-encryption.org/v1\n') and es['sha256_cifrato'] == hashlib.sha256(dati).hexdigest()
    (tmp_path / 'storico.age').write_bytes(dati)
    chiaro = subprocess.run(['age', '-d', '-i', str(chiave), str(tmp_path / 'storico.age')], capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(chiaro)) as tf:
        assert hashlib.sha256(tf.extractfile('storico.tar.gz').read()).hexdigest() == T.sha256_file(b / 'storico.tar.gz')
    assert 'storico.tar.gz' in es['file_verificati'] and not list(b.glob('*.age'))      # nessuna copia sul disco
    # archivio alterato rispetto a SHA256SUMS: esportazione dichiarata non valida
    (b / 'storico.tar.gz').write_bytes(b'manomesso')
    with pytest.raises(T.Errore, match='decifratura di prova'):
        T.esporta_storico(host, r, io.BytesIO())


def shutil_which(x):
    import shutil
    return shutil.which(x)


def test_procedura_unica_pacing_e_chiave_del_connettore(pacing_pronto):
    host, att = pacing_pronto
    impronta = 'ef' * 32
    assert T.main(['chiave-e-pacing', impronta], host=host) == 0
    assert reg(host).stato()['evx_stage'] == att['stage_nuovo']
    assert host.p(T.CHIAVE_CHIUSURA).read_text() == impronta + '\n'
    assert ['systemctl', 'restart', 'superbot-evx-dashboard-web.service'] in host.calls
    assert sum(1 for c in host.calls if c[0] == 'http_unix') >= 2                   # prova dal vivo dopo la chiave
    host.calls.clear()
    assert T.main(['chiave-e-pacing', impronta], host=host) == 0                    # ripetibile: pacing gia' fatto
    assert not any(c[3:4] == ['install'] for c in host.calls)
    assert T.main(['chiave-e-pacing', 'non-valida'], host=host) == 1


@pytest.mark.parametrize('cambiato', ['posizione_aperta', 'uscite_non_sane', 'guardia_ferma'])
def test_avvio_rifiutato_se_le_condizioni_cambiano_dopo_la_programmazione(collaudo_pronto, cambiato):
    host = collaudo_pronto
    T.main(['collaudo'], host=host)
    if cambiato == 'posizione_aperta':
        host.evx = [_ops_collaudo(capitale_posizioni={'open_positions': [{'id': 'x'}]})]
    elif cambiato == 'uscite_non_sane':
        host.evx = [_ops_collaudo(uscite={'exit_service_healthy': False})]
    else:
        host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    host.ora = 1795996800000 + 1000
    assert T.main(['collaudo-avvia'], host=host) == 1
    assert not host.p(T.AUTH_EVX).exists() and host.p(T.RUN_EVX + '/pause.flag').exists()


def test_autorizzazione_finale_unica_chiave_del_connettore_e_collaudo(collaudo_pronto):
    host = collaudo_pronto
    impronta = 'a1' * 32
    assert T.main(['collaudo', '--impronta-chiusura', impronta], host=host) == 0
    assert host.p(T.CHIAVE_CHIUSURA).read_text() == impronta + '\n'
    assert reg(host).stato()['collaudo']['inizio_ms'] == 1795996800000
    assert T.main(['collaudo', '--impronta-chiusura', 'zz'], host=host) == 1


def test_chiave_non_valida_ferma_prima_di_toccare_le_chiavi_ai(collaudo_pronto):
    host = collaudo_pronto
    assert T.main(['collaudo', '--impronta-chiusura', 'G' * 64], host=host) == 1
    assert host.chiavi_digitate == [] and 'collaudo' not in reg(host).stato()


INSTALLER_FINTO = r'''
import json, os, sys
from pathlib import Path
CURRENT = Path('/x'); VENV = Path('/v'); FCVENV = Path('/f')
STORE = Path(os.environ['FINTO_STORE'])
def set_credential(name, *, root='/', secret=None):
    if secret is None:
        secret = sys.stdin.readline().strip()
    if not secret or any(ord(c) < 33 or ord(c) > 126 for c in secret):
        raise SystemExit('EVX_INSTALL_REFUSED: credential value')
    (STORE / (name + '.cred')).write_text('cifrata:' + str(len(secret)))
    with open(os.environ['FINTO_LOG'], 'a') as f:
        f.write(json.dumps([name, secret]) + '\n')
def render(*, stage, python, out, credentials, fcpython):
    d = Path(out) / 'superbot-evx-brain-runner.service.d'
    d.mkdir(parents=True)
    (Path(out) / 'superbot-evx-brain-runner.service').write_text('unita\n')
    (d / 'credentials.conf').write_text(''.join(f'LoadCredentialEncrypted={c}:/s/{c}.cred\n' for c in credentials))
    return ['superbot-evx-brain-runner.service']
'''


def _esegui_chiavi(tmp_path, fonte_testo, gia=(), digitate=''):
    stage, store, unita = tmp_path / 'stage', tmp_path / 'store', tmp_path / 'unita'
    (stage / 'evolution-x/install').mkdir(parents=True)
    (stage / 'evolution-x/install/evx_install.py').write_text(INSTALLER_FINTO)
    store.mkdir()
    unita.mkdir()
    (unita / 'superbot-evx-brain-runner.service').write_text('unita\n')
    for n in gia:
        (store / f'{n}.cred').write_text('vecchia')
    fonte = tmp_path / 'brain-ai.env'
    if fonte_testo is not None:
        fonte.write_text(fonte_testo)
    script = (T.CHIAVI_SCRIPT.replace("'/opt/superbot-evx-current'", repr(str(stage)))
              .replace("'/etc/superbot-evolution-x/credstore'", repr(str(store)))
              .replace("'/etc/systemd/system'", repr(str(unita))))
    assert script.count(str(tmp_path)) == 3
    esito, log = tmp_path / 'esito.json', tmp_path / 'log'
    log.write_text('')
    r = subprocess.run(['/usr/bin/python3', '-I', '-c', script, str(esito), str(fonte),
                        *(f'{n}={T.CHIAVI_FONTE[n]}' for n in T.CHIAVI_AI)], input=digitate, text=True,
                       capture_output=True, timeout=30, env={'FINTO_STORE': str(store), 'FINTO_LOG': str(log)})
    usate = [json.loads(x) for x in log.read_text().splitlines()]
    conf = unita / 'superbot-evx-brain-runner.service.d/credentials.conf'
    return r, (json.loads(esito.read_text()) if esito.exists() else None), usate, conf


def test_chiavi_riprese_dal_brain_precedente_senza_mostrarle(tmp_path):
    r, es, usate, conf = _esegui_chiavi(tmp_path, '# chiavi del Brain\nexport DEEPSEEK_API_KEY="sk-ds-vecchia"\n'
                                                  "DEEPSEEK_API_KEY='sk-ds-1234'\nexport  ANTHROPIC_API_KEY=sk-ant-5678\n"
                                                  'DEEPSEEK_API_KEY_VECCHIA=sk-no\nALTRO=x\n')
    assert r.returncode == 0, r.stderr
    assert usate == [['EVX_DEEPSEEK_API_KEY', 'sk-ds-1234'], ['EVX_ANTHROPIC_API_KEY', 'sk-ant-5678']]
    assert es['importate'] == es['impostate'] == list(T.CHIAVI_AI) and es['presenti'] == list(T.CHIAVI_AI)
    assert es['cambiate'] == ['superbot-evx-brain-runner.service'] and es['unita_diverse'] == []
    assert all(f'LoadCredentialEncrypted={n}:' in conf.read_text() for n in T.CHIAVI_AI)
    assert 'sk-' not in r.stdout + r.stderr + json.dumps(es)          # mai il valore a video o nell'esito


def test_chiavi_assenti_o_non_valide_nel_brain_si_chiedono_dal_terminale(tmp_path):
    r, es, usate, _ = _esegui_chiavi(tmp_path, 'DEEPSEEK_API_KEY=\nANTHROPIC_API_KEY="con spazio"\n',
                                     digitate='sk-ds-nuova\nsk-ant-nuova\n')
    assert r.returncode == 0, r.stderr
    assert usate == [['EVX_DEEPSEEK_API_KEY', 'sk-ds-nuova'], ['EVX_ANTHROPIC_API_KEY', 'sk-ant-nuova']]
    assert es['importate'] == [] and es['impostate'] == list(T.CHIAVI_AI)
    r, es, usate, _ = _esegui_chiavi(tmp_path / 'b', None, digitate='sk-ds-n\nsk-ant-n\n')
    assert r.returncode == 0 and es['importate'] == [] and len(usate) == 2


def test_chiavi_evx_gia_presenti_non_si_toccano(tmp_path):
    r, es, usate, _ = _esegui_chiavi(tmp_path, 'DEEPSEEK_API_KEY=sk-a\nANTHROPIC_API_KEY=sk-b\n',
                                     gia=['EVX_DEEPSEEK_API_KEY'])
    assert r.returncode == 0, r.stderr
    assert usate == [['EVX_ANTHROPIC_API_KEY', 'sk-b']] and es['importate'] == ['EVX_ANTHROPIC_API_KEY']
    assert (tmp_path / 'store/EVX_DEEPSEEK_API_KEY.cred').read_text() == 'vecchia'


PUB_TERMUX = 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIFeh+8mPGn+vRboS/la6xJApdKyKZD5Oo9H2oQzc+gSn u0_a123@localhost'


def _proc_c(tmp_path, imp='ab' * 32, pub=PUB_TERMUX, ak=None, trans_rc=0):
    tmp_path.mkdir(parents=True, exist_ok=True)
    sshd, log = tmp_path / 'ssh', tmp_path / 'trans.log'
    if ak is not None:
        sshd.mkdir(parents=True, exist_ok=True)
        (sshd / 'authorized_keys').write_text(ak)
    fake = tmp_path / 'trans.sh'
    fake.write_text(f'#!/bin/sh\necho "$@" >> {log}\nexit {trans_rc}\n')
    fake.chmod(0o755)
    r = subprocess.run(['/bin/sh', str(HERE_TEST / 'procedura-c.sh'), imp, pub], capture_output=True, text=True,
                       timeout=30, env={'PATH': '/usr/bin:/bin', 'EVX_C_SSHDIR': str(sshd), 'EVX_C_TRANS': str(fake)})
    akf = sshd / 'authorized_keys'
    return r, (akf.read_text() if akf.exists() else None), (log.read_text() if log.exists() else '')


HERE_TEST = Path(__file__).resolve().parent
RIGA_ATTESA = ('restrict,from="100.64.0.0/10,fd7a:115c:a1e0::/48",command="/usr/bin/python3 -I '
               '/root/superbot-transizione-pacchetto/transizione.py esporta-storico" ssh-ed25519 '
               'AAAAC3NzaC1lZDI1NTE5AAAAIFeh+8mPGn+vRboS/la6xJApdKyKZD5Oo9H2oQzc+gSn evx-esporta-storico\n')


def test_procedura_c_aggiunge_la_chiave_limitata_senza_toccare_le_altre(tmp_path):
    vecchie = 'ssh-ed25519 AAAAvecchia1 termius\nssh-rsa AAAAvecchia2 pc'          # senza a capo finale
    r, ak, log = _proc_c(tmp_path, ak=vecchie)
    assert r.returncode == 0 and 'PROCEDURA C COMPLETATA' in r.stdout, r.stdout + r.stderr
    assert ak == vecchie + '\n' + RIGA_ATTESA
    assert log == 'chiave-chiusura ' + 'ab' * 32 + '\n'
    copie = list((tmp_path / 'ssh').glob('authorized_keys.prima-*'))
    assert len(copie) == 1 and copie[0].read_text() == vecchie
    assert oct((tmp_path / 'ssh/authorized_keys').stat().st_mode & 0o777) == '0o600'
    r, ak2, _ = _proc_c(tmp_path)                                               # ripetibile, nessun doppione
    assert r.returncode == 0 and 'invariata' in r.stdout and ak2 == ak
    r, ak3, _ = _proc_c(tmp_path / 'nuovo')                                     # nessun authorized_keys prima
    assert r.returncode == 0 and ak3 == RIGA_ATTESA and 'nessuna' in r.stdout


def test_procedura_c_rifiuta_input_non_validi_prima_di_agire(tmp_path):
    for imp, pub in (('AB' * 32, PUB_TERMUX), ('ab' * 31, PUB_TERMUX), ('ab' * 32, 'ssh-rsa AAAAB3Nza x'),
                     ('ab' * 32, PUB_TERMUX + '\nssh-ed25519 AAAAaltra'), ('ab' * 32 + '\nx', PUB_TERMUX), ('ab' * 32, PUB_TERMUX + '\r'), ('ab' * 32, 'command="sh" ' + PUB_TERMUX),
                     ('ab' * 32, PUB_TERMUX.replace('u0_a123@localhost', 'x"y'))):
        r, ak, log = _proc_c(tmp_path, imp=imp, pub=pub, ak='k1\n')
        assert r.returncode == 2 and ak == 'k1\n' and log == '', (imp, pub, r.stdout)


def test_procedura_c_non_modifica_chiave_gia_presente_o_dopo_un_errore(tmp_path):
    corpo = PUB_TERMUX.split()[1]
    r, ak, _ = _proc_c(tmp_path, ak=f'ssh-ed25519 {corpo} senza-limiti\n')
    assert r.returncode == 3 and ak == f'ssh-ed25519 {corpo} senza-limiti\n'
    r, ak, log = _proc_c(tmp_path / 'b', ak='k1\n', trans_rc=1)                # chiave di chiusura non installata
    assert r.returncode != 0 and ak == 'k1\n' and log


# ------------------------------------------------------------------ 01/12: correzione della pipeline del runner
ORA_PIPE = 1796110000000            # 01/12/2026 07:26:40 UTC: correzione dopo ore di collaudo cieco
PROVA_OK = {'ok': True, 'markets': 27, 'analysed': 27, 'missing_rules': 0, 'skipped': {},
            'deepseek_requests_prepared': 27, 'fusion_in_requests': {'ok': 27},
            'forecast_models_in_context': {'kronos-mini': 27, 'chronos-2-small': 27, 'lightgbm-quantile': 27},
            'ghost_proposals': 27, 'public_requests': 480, 'tick_s': 120.0, 'max_watchdog_gap_s': 1.2,
            'ai_calls_intercepted': {'deepseek': 27}, 'exit_rules': 27, 'exit_contracts_s': 0.4,
            'exit_partial': {'ok': True, 'events': [['paper_reduce', 'take_profit'], ['paper_close', 'take_profit']],
                             'ticks': [{'state': 'healthy', 'closed': ['take_profit_partial'], 'errors': []},
                                       {'state': 'healthy', 'closed': ['take_profit'], 'errors': []}]}}


@pytest.fixture
def pipeline_pronto(evx_pronto, monkeypatch, tmp_path):
    """Stato reale del 01/12: pacing (19e4) installato, protezioni attive, collaudo avviato alle 00:00 e cieco."""
    host = evx_pronto
    T.installa_protezioni(host, reg(host))
    base = T.ATTESI_PIPELINE['stage_base']
    (host.root / 'opt' / base).mkdir(exist_ok=True)
    cur = host.root / 'opt/superbot-evx-current'
    cur.unlink()
    cur.symlink_to('/opt/' + base)
    host.p('/usr/local/sbin/superbot-evx-ops').write_text('OPS PACING\n')
    host.p('/usr/local/lib/superbot-evx-ops/collector.py').write_text('COLLECTOR PACING\n')
    run = host.p(T.RUN_EVX)
    run.mkdir(parents=True, exist_ok=True)
    host.p(T.AUTH_EVX).write_text(json.dumps({'daily_cap_usd': {'deepseek': '1.00', 'claude': '0.50'},
                                              'expires_at_ms': 1796256000000}))
    inizio = 1796083200000
    reg(host).salva(evx_stage=base, pacing_utc='20261130T045500Z',
                    collaudo={'programmato_utc': 'x', 'inizio_ms': inizio, 'fine_ms': inizio + 2 * T.GIORNO_MS,
                              'avviato_utc': '20261201T000003Z', 'inizio': T._utc(inizio)})
    pk = T.HERE
    (pk / 'pipeline').mkdir()
    file_p = {}
    for rel, txt in (('pipeline/evx-pipeline-20261201.patch', 'pp'), ('pipeline/messaggio-commit.txt', 'mp'),
                     ('pipeline/superbot-evx-ops', 'OPS PIPELINE\n'), ('pipeline/collector.py', 'COLLECTOR PIPELINE\n')):
        (pk / rel).write_text(txt)
        file_p[rel] = T.sha256_file(pk / rel)
    monkeypatch.setattr(T, 'FILE_PIPELINE', file_p)
    terza = host.p('/root/evx-src-pipeline')
    with T._umask(0o077):
        (terza / 'evolution-x/install').mkdir(parents=True)
        (terza / 'evolution-x/evx_exit_service.py').write_text('print("uscite")\n')
        (terza / 'evolution-x/evx_pipeline_probe.py').write_text('print("sonda")\n')
        (terza / 'evolution-x/install/avvio.sh').write_text('#!/bin/sh\n')
        os.chmod(terza / 'evolution-x/install/avvio.sh', 0o700)
        _git(terza, 'init', '-q')
        _git(terza, 'add', '-A')
        _git(terza, 'commit', '-q', '-m', 'pipeline')
    att = dict(T.ATTESI_PIPELINE, sorgente_nuova='/root/evx-src-pipeline', commit_nuovo='c' * 40,
               stage_nuovo=T._hash_stage(terza, _git(terza, 'ls-files').splitlines()))
    monkeypatch.setattr(T, 'ATTESI_PIPELINE', att)
    prima = T.prepara_sorgente
    monkeypatch.setattr(T, 'prepara_sorgente',
                        lambda h, r, a=None: terza if a and a.get('registro') == 'pipeline_utc' else prima(h, r, a))
    host.ora = ORA_PIPE
    host.adesso_ms = lambda: host.ora
    host.units[T.RUNNER] = {'ActiveState': 'active', 'StatusText': 'runner_running'}
    host.prova = dict(PROVA_OK)
    host.analisi = {'status': 'starting'}
    host.spesa = '0'
    host.posizioni = []
    commit_di = {base: T.ATTESI_PACING['commit_nuovo'], att['stage_nuovo']: att['commit_nuovo']}
    host.campioni_guasti = False
    vecchio = host._dispatch

    def ops():
        attivo = host.p(T.AUTH_EVX).exists() and not (run / 'pause.flag').exists()
        stage = Path(os.readlink(host.root / 'opt/superbot-evx-current')).name
        st = _ops_collaudo(
            pausa_mandato={'paused': (run / 'pause.flag').exists(), 'mandate_approved': True,
                           'ai_budget_authorized': host.p(T.AUTH_EVX).exists()},
            capitale_posizioni={'open_positions': host.posizioni},
            versione={'commit': 'unknown stage hash' if host.campioni_guasti else commit_di.get(stage)},
            ai={'spend_usd': {'total': host.spesa, 'day': getattr(host, 'spesa_oggi', host.spesa),
                              'by_provider': getattr(host, 'spesa_per', {})}})
        st['analisi_mercati'] = host.analisi if attivo else {'status': 'paused'}
        return st

    def dispatch(cmd):
        if cmd[0] == '/usr/local/sbin/superbot-evx-ops':
            return host._cp(json.dumps(ops()))
        if cmd[0] == 'systemd-run':
            host.calls_sonda = cmd
            return host._cp('avvio\n' + json.dumps(host.prova), rc=0 if host.prova.get('ok') else 1)
        if cmd[:3] == ['/usr/bin/python3', '-I', T.INSTALLER_CORRENTE] and cmd[3] == 'authorize':
            assert '--remove-pause' not in cmd
            caps = dict(x.split('=') for x in cmd[cmd.index('--budget') + 1].split(','))
            host.p(T.AUTH_EVX).write_text(json.dumps({'schema': 'EVX_AI_BUDGET_V1', 'run_id': 'evx-brain-paper-p1',
                                                      'config_sha256': 'c' * 64, 'approved': True,
                                                      'approved_by': 'proprietario', 'daily_cap_usd': caps,
                                                      'expires_at_ms': host.ora + 3 * T.GIORNO_MS}))
            return host._cp('[]')
        if cmd[:2] == ['systemctl', 'restart'] and cmd[2] == T.RUNNER:
            # come il vero: il processo nuovo legge l'autorizzazione all'avvio, qualche istante dopo il restart
            host.carica = 3
            host.units[T.RUNNER]['StatusText'] = 'activating'
            return host._cp()
        return vecchio(cmd)
    host._dispatch = dispatch
    host.carica = 0
    host.tetti_al_riavvio = None
    # la pausa tolta e' vista dal runner al tick successivo (qui: alla prima lettura dello stato)
    vecchio_show = T.show

    def show(h, unit, *props):
        if unit == T.RUNNER and 'StatusText' in props and h is host:
            if host.carica > 0:
                host.carica -= 1
                if host.carica == 0:        # avvio concluso: tetti caricati ORA (minimo fra file e tetti di avvio)
                    host.tetti_al_riavvio = json.loads(host.p(T.AUTH_EVX).read_text())['daily_cap_usd'] \
                        if host.p(T.AUTH_EVX).exists() else None
            if host.carica == 0:
                host.units[T.RUNNER]['StatusText'] = 'runner_paused' if (run / 'pause.flag').exists() else 'runner_running'
        return vecchio_show(h, unit, *props)
    monkeypatch.setattr(T, 'show', show)
    _battito_simulato(monkeypatch)
    host.calls.clear()
    return host, att


USCITE = 'superbot-evx-brain-exit.service'


def _uscite_prima_e_sane(host):
    """Dopo OGNI riavvio delle uscite: stato letto (attesa della salute) prima del successivo riavvio di altro."""
    calls = host.calls
    for i, c in enumerate(calls):
        if c[:3] == ['systemctl', 'restart', USCITE]:
            dopo = calls[i + 1:]
            j = next((k for k, x in enumerate(dopo) if x[:2] == ['systemctl', 'restart']), len(dopo))
            assert any(x[:3] == ['systemctl', 'show', USCITE] and 'StatusText' in x for x in dopo[:j]), i


def test_quote_giornaliere_48_ore_mai_oltre_3_usd():
    from decimal import Decimal
    for inizio in (ORA_PIPE, 1796083200000, 1796169599000, 1796083200000 + 1000, 1796140800000):
        fine = inizio + 48 * 3600 * 1000
        q = T.quote_giornaliere(inizio, fine)
        assert 2 <= len(q) <= 3
        tot = sum(Decimal(v) for d in q.values() for v in d.values())
        assert Decimal('2.99999') <= tot <= Decimal('3.00')
        for prov, piena in (('deepseek', Decimal('1.00')), ('claude', Decimal('0.50'))):
            assert all(Decimal(d[prov]) <= piena for d in q.values())
    q = T.quote_giornaliere(ORA_PIPE, ORA_PIPE + 48 * 3600 * 1000)
    giorni = sorted(q, key=int)
    assert q[giorni[1]] == {'deepseek': '1.00', 'claude': '0.50'}                   # giorno intero
    assert q[giorni[0]]['deepseek'] == '0.689814' and q[giorni[2]]['deepseek'] == '0.310185'   # 16h33m20s, 7h26m40s


def test_pipeline_ferma_il_collaudo_cieco_installa_prova_e_riparte_con_48_ore_effettive(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    s = reg(host).stato()
    # stage nuovo, strumenti nuovi; riavviati SOLO uscite (E9, una volta, per prime e verificate sane) e runner
    assert s['evx_stage'] == att['stage_nuovo'] and s['pipeline_utc'] and s['evx_stage_prima'] == att['stage_base']
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS PIPELINE\n'
    assert host.p('/usr/local/lib/superbot-evx-ops/collector.py').read_text() == 'COLLECTOR PIPELINE\n'
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    # fine del collaudo cieco (runner), installazione (USCITE per prime, poi runner), ripartenza (runner in pausa)
    assert restart == [T.RUNNER, USCITE, T.RUNNER, T.RUNNER]
    _uscite_prima_e_sane(host)
    # collaudo precedente terminato e conservato, budget ritirato e conservato
    prec = s['collaudi_precedenti'][-1]
    assert prec['terminato_utc'] and 'pipeline' in prec['motivo']
    assert list(host.p('/root/superbot-transizione').glob('ai-budget-collaudo-ritirata-*.json'))
    # sonda: come superbot-evx-brain, sandbox, run in sola lettura, credenziali inaccessibili
    sonda = ' '.join(host.calls_sonda)
    for x in ('User=superbot-evx-brain', 'PrivateTmp=yes', 'ProtectSystem=strict', f'ReadOnlyPaths={T.RUN_EVX}',
              'credstore', 'MemoryMax=700M', 'evx_pipeline_probe.py', f'--intel-dir {T.RUN_EVX}/intel'):
        assert x in sonda, x
    assert s['prova_pipeline']['ok'] is True and s['prova_pipeline']['analysed'] == 27
    # E9: l'esito delle uscite della sonda e' registrato (regole dei contratti e presa parziale una sola volta)
    assert s['prova_pipeline']['exit_rules'] == 27 and s['prova_pipeline']['exit_partial'] == PROVA_OK['exit_partial']
    # 48 ore effettive dalla verifica; il runner ha caricato i tetti pieni, poi vale la quota del giorno
    col = s['collaudo']
    assert col['inizio_ms'] == ORA_PIPE and col['fine_ms'] == ORA_PIPE + 48 * 3600 * 1000
    auth = json.loads(host.p(T.AUTH_EVX).read_text())
    oggi = ORA_PIPE // T.GIORNO_MS * T.GIORNO_MS
    assert auth['expires_at_ms'] == oggi + T.GIORNO_MS                              # scade alla mezzanotte (fail-safe)
    assert col['scadenze_per_giorno_utc'] == {str(oggi): oggi + T.GIORNO_MS, str(oggi + T.GIORNO_MS): oggi + 2 * T.GIORNO_MS,
                                              str(oggi + 2 * T.GIORNO_MS): col['fine_ms']}
    assert host.tetti_al_riavvio == {'deepseek': '1.00', 'claude': '0.50'}
    assert auth['daily_cap_usd'] == col['quote_per_giorno_utc'][str(ORA_PIPE // T.GIORNO_MS * T.GIORNO_MS)]
    assert oct(host.p(T.AUTH_EVX).stat().st_mode & 0o777) == '0o644'
    assert not host.p(T.RUN_EVX + '/pause.flag').exists()
    # timer: quote alle due mezzanotti, quattro verifiche dal vivo, fine a +48 h (+30 s)
    tq = host.p('/etc/systemd/system/superbot-evx-collaudo-quota.timer').read_text()
    assert 'OnCalendar=2026-12-02 00:00:05 UTC' in tq and 'OnCalendar=2026-12-03 00:00:05 UTC' in tq
    tv = host.p('/etc/systemd/system/superbot-evx-collaudo-verifica.timer').read_text()
    assert tv.count('OnCalendar=') == 4 and 'OnCalendar=2026-12-01 08:01:40 UTC' in tv
    tf = host.p('/etc/systemd/system/superbot-evx-collaudo-fine.timer').read_text()
    assert 'OnCalendar=2026-12-03 07:27:10 UTC' in tf
    assert 'OnFailure=superbot-evx-alert@%n.service' in \
        host.p('/etc/systemd/system/superbot-evx-collaudo-quota.service').read_text()
    for n in ('quota', 'verifica', 'fine'):
        assert ['systemctl', 'enable', '--now', f'superbot-evx-collaudo-{n}.timer'] in host.calls
    esito = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    assert esito['esito'] == 'OK' and esito['stato']['pipeline_utc'] and esito['stato']['prova_pipeline']['ok']
    assert T.main(['pipeline'], host=host) == 1                                    # non si ripete


@pytest.mark.parametrize('guasto', ['spesa', 'posizione', 'uscite', 'pacchetto', 'stage', 'guardia'])
def test_pipeline_rifiutata_senza_toccare_nulla(pipeline_pronto, guasto):
    host, att = pipeline_pronto
    if guasto == 'spesa':
        host.spesa = '0.0042'
    elif guasto == 'posizione':
        host.posizioni = [{'id': 'p1'}]
    elif guasto == 'uscite':
        vecchio = host._dispatch

        def d(cmd):
            r = vecchio(cmd)
            if cmd[0] == '/usr/local/sbin/superbot-evx-ops':
                st = json.loads(r.stdout)
                st['uscite'] = {'exit_service_healthy': False}
                return host._cp(json.dumps(st))
            return r
        host._dispatch = d
    elif guasto == 'pacchetto':
        (T.HERE / 'pipeline/superbot-evx-ops').write_text('MANOMESSO\n')
    elif guasto == 'stage':
        reg(host).salva(evx_stage=T.ATTESI['stage_nuovo'])
    else:
        host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    assert T.main(['pipeline'], host=host) == 1
    assert not any(c[:2] == ['systemctl', 'restart'] or c[3:4] == ['install'] for c in host.calls)
    assert host.p(T.AUTH_EVX).exists() and not host.p(T.RUN_EVX + '/pause.flag').exists()   # collaudo com'era
    assert 'terminato_utc' not in reg(host).stato()['collaudo']


def test_sonda_non_superata_resta_in_pausa_senza_spesa(pipeline_pronto):
    host, att = pipeline_pronto
    host.prova = dict(PROVA_OK, ok=False, analysed=3, missing_rules=24, skipped={'no_market_rules': 24})
    assert T.main(['pipeline'], host=host) == 1
    s = reg(host).stato()
    assert s['evx_stage'] == att['stage_nuovo']                                     # correzione installata
    assert s['collaudo']['terminato_utc'] and s['prova_pipeline']['ok'] is False    # nessuna ripartenza
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
    assert 'NON verificata' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']


CICLO = 30 * 60_000


def _orologio_che_avanza(host):
    """host.sleep fa avanzare anche l'orologio di parete (come sulla VPS); registra l'ora di avvio della sonda."""
    vecchio_sleep, vecchio = host.sleep, host._dispatch
    host.ore_sonda = []

    def sleep(sec):
        host.ora += int(sec * 1000)
        vecchio_sleep(sec)

    def d(cmd):
        if cmd[0] == 'systemd-run':
            host.ore_sonda.append(host.ora)
        return vecchio(cmd)
    host.sleep, host._dispatch = sleep, d


@pytest.mark.parametrize('nel_ciclo_s,attesa_s', [(0, 45), (1, 44), (44, 1), (45, 0), (600, 0), (1680, 0),
                                                  (1681, 164), (1799, 46)])
def test_sonda_parte_solo_nella_finestra_utile_del_runner(pipeline_pronto, nel_ciclo_s, attesa_s):
    """01/12 12:00:00: la sonda e' partita nei primi 20 s dell'intervallo e il runner non ha analizzato nulla."""
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    _orologio_che_avanza(host)
    host.ora = (host.ora // CICLO + 1) * CICLO + nel_ciclo_s * 1000
    prima = host.ora
    assert T.main(['prova-pipeline'], host=host) == 0
    partenza = host.ore_sonda[-1]
    assert partenza - prima == attesa_s * 1000
    assert T.FINESTRA_SONDA_MS[0] <= partenza % CICLO <= CICLO - T.FINESTRA_SONDA_MS[1]
    assert partenza % CICLO >= 20_000 + 25_000                     # >= cycle_delay_ms del runner + margine


def test_sonda_fallita_messaggio_chiaro_e_riepilogo_completo(pipeline_pronto):
    host, att = pipeline_pronto
    host.prova = dict(PROVA_OK, ok=False, analysed=0, public_requests=0, tick_s=0.0, deepseek_requests_prepared=0,
                      fusion_in_requests={}, runner_state='running', exit_first='healthy',
                      exit_partial=dict(PROVA_OK['exit_partial'], quantity='0.0034', reduced='0.0011'))
    assert T.main(['pipeline'], host=host) == 1
    err = json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    assert 'giro del runner non avviato' in err and '"exit_partial_ok": true' in err and err.endswith('stato.prova_pipeline')
    s = reg(host).stato()
    assert s['prova_pipeline']['exit_partial']['reduced'] == '0.0011'                 # mai troncato
    assert s['prova_pipeline']['runner_state'] == 'running'
    for n in ('fine', 'quota', 'verifica', 'inizio'):                                  # timer fermati davvero
        assert ['systemctl', 'disable', '--now', f'superbot-evx-collaudo-{n}.timer'] in host.calls


def _sonda_fallita(host):
    host.prova = dict(PROVA_OK, ok=False, analysed=0, public_requests=0, tick_s=0.0, runner_state='running')
    assert T.main(['pipeline'], host=host) == 1
    host.prova = dict(PROVA_OK)
    host.calls.clear()


def test_collaudo_riparti_rifa_il_controllo_e_riparte_con_48_ore_effettive_senza_reinstallare(pipeline_pronto):
    host, att = pipeline_pronto
    _sonda_fallita(host)
    _orologio_che_avanza(host)
    host.ora = (host.ora // CICLO + 1) * CICLO + 3_000                                 # come alle 12:00:03
    assert T.main(['collaudo-riparti'], host=host) == 0
    s = reg(host).stato()
    col = s['collaudo']
    inizio = host.ore_sonda[-1]                                                         # dopo l'attesa della finestra
    assert inizio % CICLO == T.FINESTRA_SONDA_MS[0] and s['prova_pipeline']['ok'] is True
    assert col['inizio_ms'] == inizio and col['fine_ms'] == inizio + 48 * 3600 * 1000
    tot = sum(float(v) for d in col['quote_per_giorno_utc'].values() for v in d.values())
    assert 2.99 <= tot <= 3.00
    auth = json.loads(host.p(T.AUTH_EVX).read_text())
    oggi = inizio // T.GIORNO_MS * T.GIORNO_MS
    assert auth['daily_cap_usd'] == col['quote_per_giorno_utc'][str(oggi)] and auth['expires_at_ms'] == oggi + T.GIORNO_MS
    assert host.tetti_al_riavvio == {'deepseek': '1.00', 'claude': '0.50'}
    assert not host.p(T.RUN_EVX + '/pause.flag').exists()
    # nessuna installazione, uscite mai riavviate: solo il runner (in pausa, per caricare i tetti)
    assert not any(c[3:4] in (['install'], ['rollback']) for c in host.calls)
    assert [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']] == [T.RUNNER]
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(att['stage_nuovo'])
    tf = host.p('/etc/systemd/system/superbot-evx-collaudo-fine.timer').read_text()
    assert time.strftime('OnCalendar=%Y-%m-%d %H:%M:%S UTC', time.gmtime((col['fine_ms'] + 30_000) / 1000)) in tf
    for n in ('quota', 'verifica', 'fine'):
        assert ['systemctl', 'enable', '--now', f'superbot-evx-collaudo-{n}.timer'] in host.calls
    esito = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
    assert esito['esito'] == 'OK' and esito['comando'] == 'collaudo-riparti'
    assert T.main(['collaudo-riparti'], host=host) == 1                                # collaudo in corso: rifiutato


@pytest.mark.parametrize('guasto', ['sonda', 'posizione', 'spesa', 'uscite', 'autorizzazione', 'guardia'])
def test_collaudo_riparti_rifiutato_o_fermo_senza_toccare_nulla(pipeline_pronto, guasto):
    host, att = pipeline_pronto
    _sonda_fallita(host)
    if guasto == 'sonda':
        host.prova = dict(PROVA_OK, ok=False, analysed=3)
    elif guasto == 'posizione':
        host.posizioni = [{'id': 'p1'}]
    elif guasto == 'spesa':
        host.spesa = '0.0042'
    elif guasto == 'uscite':
        vecchio = host._dispatch

        def d(cmd):
            r = vecchio(cmd)
            if cmd[0] == '/usr/local/sbin/superbot-evx-ops':
                st = json.loads(r.stdout)
                st['uscite'] = {'exit_service_healthy': False}
                return host._cp(json.dumps(st))
            return r
        host._dispatch = d
    elif guasto == 'autorizzazione':
        host.p(T.AUTH_EVX).write_text('{}')
    else:
        host.units[T.UNITA_GUARDIA]['ActiveState'] = 'failed'
    assert T.main(['collaudo-riparti'], host=host) == 1
    assert not any(c[:2] == ['systemctl', 'restart'] or c[3:4] == ['install'] for c in host.calls)
    assert host.p(T.RUN_EVX + '/pause.flag').exists()                                  # resta in pausa
    if guasto != 'autorizzazione':
        assert not host.p(T.AUTH_EVX).exists()                                          # nessun budget
    if guasto != 'sonda':
        assert not any(c[0] == 'systemd-run' for c in host.calls)                      # rifiutato prima della sonda


def _runner_con_giro_lungo(host, monkeypatch, durata_s, stato_fine='running', silenzio_da_s=None, nuovo_pid_a_s=None,
                           fermo_a_s=None):
    """Come il 01/12 alle 12:52-12:55: tolta la pausa, il primo tick e' un giro di ``durata_s`` secondi; fino alla sua
    fine lo StatusText resta 'runner_paused' (valore precedente) e heartbeat.json ha l'ora del tick precedente. Durante
    il giro il runner fa ping al watchdog (impegnato) salvo ``silenzio_da_s`` (da li' nessun ping: bloccato);
    ``nuovo_pid_a_s``: systemd lo ha riavviato. Una pausa rimessa conta dal tick successivo."""
    monkeypatch.setattr(T, '_battito_runner', BATTITO_VERO)
    run = host.p(T.RUN_EVX)
    hb = run / 'heartbeat.json'
    st = {'giro_inizio': None, 'giro_fine': None, 'ping': host.ora, 'pid': '4242', 'attivo': True}
    vecchio_sleep, vecchio_show = host.sleep, T.show

    def battito(ts, stato):
        hb.write_text(json.dumps({'ts_ms': ts, 'state': stato, 'cycle': 1}))

    def avanza(sec):
        host.ora += int(sec * 1000)
        vecchio_sleep(sec)
        if st['giro_fine'] is None and not (run / 'pause.flag').exists():
            st['giro_inizio'], st['giro_fine'] = host.ora, host.ora + durata_s * 1000      # parte il giro
        in_giro = st['giro_fine'] not in (None, -1)
        trascorso = (host.ora - st['giro_inizio']) / 1000 if in_giro else 0
        if not in_giro or silenzio_da_s is None or trascorso < silenzio_da_s:
            st['ping'] = host.ora                                                   # ping dopo ogni passo
        if in_giro and nuovo_pid_a_s is not None and trascorso >= nuovo_pid_a_s:
            st['pid'] = '5151'
        if in_giro and fermo_a_s is not None and trascorso >= fermo_a_s:
            st['attivo'] = False                                                     # processo uscito, non riavviato
        if in_giro and host.ora >= st['giro_fine'] and (silenzio_da_s is None or durata_s < silenzio_da_s):
            battito(st['giro_fine'], stato_fine)                                     # tick concluso
            st['giro_fine'] = -1
        if st['giro_fine'] == -1 and (run / 'pause.flag').exists():
            battito(host.ora, 'paused')                                              # tick successivi, in pausa

    def show(h, unit, *props):
        d = vecchio_show(h, unit, *props)
        if unit == T.RUNNER and 'StatusText' in props and st['giro_fine'] not in (None, -1):
            d['StatusText'] = 'runner_paused'                                        # valore vecchio fino a fine tick
        return d
    battito(host.ora - 60_000, 'paused')
    host.sleep = avanza
    monkeypatch.setattr(T, 'show', show)
    monkeypatch.setattr(T, '_runner_systemd', lambda h: {'ActiveState': 'active' if st['attivo'] else 'inactive',
                                                         'MainPID': st['pid'] if st['attivo'] else '0',
                                                         'ping_ms': st['ping']})
    return st


def _da_sonda_fallita(host):
    _sonda_fallita(host)
    host.ora = (host.ora // CICLO) * CICLO + 600_000


def test_systemd_vero_legge_processo_e_ultimo_ping(pipeline_pronto, monkeypatch):
    host, att = pipeline_pronto
    vecchio = host._dispatch
    host._dispatch = lambda cmd: host._cp('ActiveState=active\nMainPID=3984227\nWatchdogTimestamp=@1796131883\n') \
        if cmd[:4] == ['systemctl', 'show', T.RUNNER, '--timestamp=unix'] else vecchio(cmd)
    assert SYSTEMD_VERO(host) == {'ActiveState': 'active', 'MainPID': '3984227', 'ping_ms': 1796131883000}
    host._dispatch = lambda cmd: host._cp('ActiveState=active\nMainPID=7\nWatchdogTimestamp=\n') \
        if cmd[:2] == ['systemctl', 'show'] else vecchio(cmd)
    assert SYSTEMD_VERO(host)['ping_ms'] is None                                      # mai un ping: non inventato


def test_ripartenza_attende_un_primo_giro_lungo_finche_il_runner_e_impegnato(pipeline_pronto, monkeypatch):
    """01/12 12:55: la procedura giudicava il runner dallo StatusText dopo 120 s. Ora: giro di 25 minuti con ping
    regolari -> impegnato -> si aspetta; conferma dal battito di fine tick (running)."""
    host, att = pipeline_pronto
    _da_sonda_fallita(host)
    _runner_con_giro_lungo(host, monkeypatch, 25 * 60)
    assert T.main(['collaudo-riparti'], host=host) == 0
    s = reg(host).stato()
    assert s['collaudo'].get('terminato_utc') is None and s['collaudo']['avviato_utc']
    assert not host.p(T.RUN_EVX + '/pause.flag').exists() and host.p(T.AUTH_EVX).exists()
    righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
    assert 'primo giro concluso dopo la ripartenza' in righe and 'runner impegnato nel giro' in righe


@pytest.mark.parametrize('caso,attesa', [('bloccato', 'bloccato'), ('riavviato', 'riavviato'), ('fermo_halted', 'halted'),
                                         ('troppo_lungo', 'troppo_lungo'), ('processo_fermo', 'fermo')])
def test_ripartenza_distingue_runner_impegnato_da_bloccato(pipeline_pronto, monkeypatch, caso, attesa):
    host, att = pipeline_pronto
    _da_sonda_fallita(host)
    if caso == 'bloccato':                       # dopo 60 s nessun ping: un passo fermo (oltre i 90 s di una chiamata)
        _runner_con_giro_lungo(host, monkeypatch, 3600, silenzio_da_s=60)
    elif caso == 'riavviato':
        _runner_con_giro_lungo(host, monkeypatch, 600, nuovo_pid_a_s=120)
    elif caso == 'fermo_halted':
        _runner_con_giro_lungo(host, monkeypatch, 90, stato_fine='halted')
    elif caso == 'processo_fermo':
        _runner_con_giro_lungo(host, monkeypatch, 600, fermo_a_s=100)
    else:
        _runner_con_giro_lungo(host, monkeypatch, T.PRIMO_GIRO_MAX_S + 600)
    inizio = host.ora
    assert T.main(['collaudo-riparti'], host=host) == 1
    err = json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    assert 'runner non operativo dopo la ripartenza' in err and err.split('ripartenza: ')[1].startswith(attesa) \
        or attesa == 'halted' and err.split('ripartenza: ')[1].startswith('concluso') and '"state": "halted"' in err
    if caso == 'bloccato':                       # riconosciuto entro SILENZIO_BLOCCATO_S dall'ultimo ping, non prima
        righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
        assert 'runner BLOCCATO' in righe
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
    assert reg(host).stato()['collaudo']['terminato_utc']


def test_fine_del_collaudo_non_riavvia_il_runner_a_meta_del_primo_giro(pipeline_pronto, monkeypatch):
    """Il difetto delle 12:54:52: StatusText 'runner_paused' (vecchio) preso per fine del giro -> riavvio a meta' giro.
    Ora il riavvio aspetta il battito di un tick concluso DOPO la pausa, finche' il runner e' impegnato."""
    host, att = pipeline_pronto
    _da_sonda_fallita(host)
    st = _runner_con_giro_lungo(host, monkeypatch, 400)
    host.sleep(5)
    (host.p(T.RUN_EVX) / 'pause.flag').unlink()
    reg(host).salva(collaudo=dict(reg(host).stato()['collaudo'], terminato_utc=None, avviato_utc='x'))
    host.sleep(10)                                                               # parte il giro (400 s)
    fine_giro = st['giro_fine']
    host.calls.clear()
    T.termina_collaudo(host, reg(host), motivo='prova')
    assert any(c[:3] == ['systemctl', 'restart', T.RUNNER] for c in host.calls)
    assert host.ora >= fine_giro                                                 # riavvio solo a giro concluso
    righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
    assert 'giro in corso concluso prima del riavvio' in righe and 'riavvio comunque' not in righe


def test_fine_del_collaudo_con_runner_bloccato_riavvia_senza_attendere_20_minuti(pipeline_pronto, monkeypatch):
    host, att = pipeline_pronto
    _da_sonda_fallita(host)
    _runner_con_giro_lungo(host, monkeypatch, 3600, silenzio_da_s=30)
    host.sleep(5)
    (host.p(T.RUN_EVX) / 'pause.flag').unlink()
    reg(host).salva(collaudo=dict(reg(host).stato()['collaudo'], terminato_utc=None, avviato_utc='x'))
    host.sleep(10)
    prima = host.ora
    T.termina_collaudo(host, reg(host), motivo='prova')
    attesa_s = (host.ora - prima) / 1000
    assert T.SILENZIO_BLOCCATO_S - 30 <= attesa_s <= T.SILENZIO_BLOCCATO_S + 60      # non i 1200 s massimi
    assert 'runner BLOCCATO' in (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()


def test_quote_con_spesa_precedente_conservano_il_tetto_complessivo():
    """Per ogni AI: spesa precedente + spesa massima nuova <= 2 giorni pieni (3,00 USD in tutto), in ogni caso."""
    from decimal import Decimal as D
    for inizio in (1796132400000, 1796169600000 + 1000, 1796255000000):
        q = T.quote_giornaliere(inizio, inizio + 48 * 3600 * 1000)
        oggi = str(inizio // T.GIORNO_MS * T.GIORNO_MS)
        for prec in ({'deepseek': {'totale': '0.027161', 'oggi': '0.027161'}},
                     {'deepseek': {'totale': '0.027161', 'oggi': '0'}},
                     {'deepseek': {'totale': '0.9', 'oggi': '0.9'}, 'claude': {'totale': '0.3', 'oggi': '0.1'}}):
            n, conto = T.quote_con_spesa_precedente(q, inizio, prec)
            for prov, piena in (('deepseek', D('2.00')), ('claude', D('1.00'))):
                p = prec.get(prov) or {}
                tot, di_oggi = D(p.get('totale', '0')), D(p.get('oggi', '0'))
                massimo = (tot - di_oggi) + max(di_oggi, D(n[oggi][prov])) + sum(D(n[g][prov]) for g in n if g != oggi)
                assert massimo <= piena, (inizio, prec, prov, massimo)
                assert n[oggi][prov] == q[oggi][prov]                                # oggi: la protegge il Guardian
    with pytest.raises(T.Errore, match='oltre il tetto'):
        T.quote_con_spesa_precedente(q, inizio, {'deepseek': {'totale': '2.5', 'oggi': '0'}})


@pytest.mark.parametrize('caso,ammessa', [('oggi', True), ('ieri', True), ('oggi_oltre_la_quota', True),
                                          ('oltre_il_tetto', False), ('vicino_mezzanotte', False),
                                          ('senza_dettaglio', False), ('oggi_incoerente', False)])
def test_ripartenza_conserva_la_spesa_gia_registrata(pipeline_pronto, caso, ammessa):
    """12:55: il primo giro ha speso 0,027161 USD. Nulla si azzera: tetto 3,00 - speso = residuo; la spesa di oggi la
    conta il Credit Guardian, quella di altri giorni (o l'eccedenza) si toglie dalle quote dei giorni successivi."""
    from decimal import Decimal as D
    host, att = pipeline_pronto
    _da_sonda_fallita(host)
    per = {'deepseek': {'day': '0.027161', 'total': '0.027161'}}
    host.spesa, host.spesa_oggi, host.spesa_per = '0.027161', '0.027161', per
    if caso == 'ieri':
        host.spesa_oggi, host.spesa_per = '0', {'deepseek': {'day': '0', 'total': '0.027161'}}
    elif caso == 'oggi_oltre_la_quota':
        host.spesa = host.spesa_oggi = '0.9'
        host.spesa_per = {'deepseek': {'day': '0.9', 'total': '0.9'}}
    elif caso == 'oltre_il_tetto':
        host.spesa = host.spesa_oggi = '2.5'
        host.spesa_per = {'deepseek': {'day': '2.5', 'total': '2.5'}}
    elif caso == 'vicino_mezzanotte':
        host.ora = (host.ora // T.GIORNO_MS + 1) * T.GIORNO_MS - 20 * 60_000
    elif caso == 'senza_dettaglio':
        host.spesa_per = {}
    elif caso == 'oggi_incoerente':            # il totale di oggi non e' la somma delle AI: registro non affidabile
        host.spesa_oggi = '0.03'
    assert (T.main(['collaudo-riparti'], host=host) == 0) is ammessa
    if ammessa:
        col = reg(host).stato()['collaudo']
        sp = D(host.spesa)
        q = col['quote_per_giorno_utc']
        oggi = str(col['inizio_ms'] // T.GIORNO_MS * T.GIORNO_MS)
        di_oggi = D(host.spesa_oggi)
        nuova_max = max(di_oggi, D(q[oggi]['deepseek'])) - di_oggi + sum(D(q[g]['deepseek']) for g in q if g != oggi)
        assert sp + nuova_max <= D('2.00')                                         # DeepSeek: 2 giorni pieni
        assert col['spesa_precedente']['deepseek']['gia_speso_usd'] == host.spesa
        righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
        assert 'CONSERVATA nel tetto complessivo' in righe and f'"residuo_usd": "{D("3.00") - sp}"' in righe
    else:
        assert not any(c[0] == 'systemd-run' for c in host.calls)               # nessuna sonda, nulla toccato
        assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
        if caso in ('senza_dettaglio', 'oggi_incoerente'):
            assert 'spesa AI non coerente' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']


def test_collaudo_riparti_rifiutato_dopo_un_rollback_allo_stage_cieco(pipeline_pronto):
    """Installazione fallita -> rollback a 19e4, collaudo terminato e in pausa: MAI ripartire sullo stage cieco."""
    host, att = pipeline_pronto
    host.campioni_guasti = True
    assert T.main(['pipeline'], host=host) == 1
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(att['stage_base'])
    host.campioni_guasti = False
    host.calls.clear()
    assert T.main(['collaudo-riparti'], host=host) == 1
    assert 'serve la correzione della pipeline installata' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    assert not any(c[:2] == ['systemctl', 'restart'] or c[0] == 'systemd-run' for c in host.calls)
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()


def test_collaudo_riparti_rifiutato_prima_della_correzione(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['collaudo-riparti'], host=host) == 1                                # stage 19e4, collaudo in corso
    assert not any(c[:2] == ['systemctl', 'restart'] or c[0] == 'systemd-run' for c in host.calls)


def test_installazione_fallita_torna_al_pacing_riavviando_uscite_e_runner(pipeline_pronto):
    host, att = pipeline_pronto
    host.campioni_guasti = True
    assert T.main(['pipeline'], host=host) == 1
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(att['stage_base'])
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS PACING\n'
    assert host.p('/usr/local/lib/superbot-evx-ops/collector.py').read_text() == 'COLLECTOR PACING\n'
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    assert set(restart) == {USCITE, T.RUNNER} and restart.count(USCITE) == 2      # installazione e rollback
    _uscite_prima_e_sane(host)
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
    assert 'pipeline_utc' not in reg(host).stato()


def test_rollback_manuale_dalla_pipeline_torna_al_pacing(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    host.calls.clear()
    assert T.main(['rollback-evx'], host=host) == 0
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(att['stage_base'])
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS PACING\n'
    assert [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']] == [USCITE, T.RUNNER]
    _uscite_prima_e_sane(host)
    assert reg(host).stato()['evx_stage'] == att['stage_base']


def test_uscite_non_sane_dopo_il_riavvio_nessun_riavvio_del_runner_e_rollback(pipeline_pronto):
    """E9: le uscite ripartono per prime; se non tornano sane il runner non viene riavviato sullo stage nuovo e
    tutto torna allo stage 19e4 (uscite di nuovo per prime)."""
    host, att = pipeline_pronto
    vecchio = host._dispatch
    n = {'uscite': 0}

    def d(cmd):
        if cmd[:2] == ['systemctl', 'restart'] and cmd[2] == USCITE:
            n['uscite'] += 1
            host.units[USCITE]['StatusText'] = 'activating' if n['uscite'] == 1 else 'exit_service_healthy'
            return host._cp()
        return vecchio(cmd)
    host._dispatch = d
    assert T.main(['pipeline'], host=host) == 1
    assert 'non sano dopo il riavvio' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    i1, i2 = [i for i, u in enumerate(restart) if u == USCITE]
    assert restart[:i1] == [T.RUNNER]                             # solo la fine del collaudo: uscite per prime
    assert T.RUNNER not in restart[i1 + 1:i2]                     # runner mai avviato con uscite non sane
    assert os.readlink(host.p('/opt/superbot-evx-current')).endswith(att['stage_base'])
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS PACING\n'
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()   # in pausa, budget zero
    assert 'pipeline_utc' not in reg(host).stato()


def test_ordine_dei_riavvii_uscite_sempre_per_prime_e_solo_servizi_evx():
    assert T._ordine_riavvii((T.RUNNER, USCITE)) == (USCITE, T.RUNNER)
    assert T._ordine_riavvii((T.RUNNER,)) == (T.RUNNER,)
    assert T.ATTESI_PIPELINE['riavvia'] == (USCITE, T.RUNNER)
    for bad in ((), (USCITE, USCITE), ('nginx.service',), (T.RUNNER, 'superbot-v3-paper-brain-exit.service')):
        with pytest.raises(T.Errore):
            T._ordine_riavvii(bad)


def test_quota_a_mezzanotte_idempotente_e_solo_sulla_autorizzazione_del_collaudo(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    col = reg(host).stato()['collaudo']
    giorni = sorted(col['quote_per_giorno_utc'], key=int)
    host.ora = int(giorni[1]) + 5_000
    assert T.main(['collaudo-quota'], host=host) == 0
    a2 = json.loads(host.p(T.AUTH_EVX).read_text())
    assert a2['daily_cap_usd'] == {'deepseek': '1.00', 'claude': '0.50'} and a2['expires_at_ms'] == int(giorni[2])
    assert T.main(['collaudo-quota'], host=host) == 0                               # idempotente
    host.ora = int(giorni[2]) + 5_000
    assert T.main(['collaudo-quota'], host=host) == 0
    auth = json.loads(host.p(T.AUTH_EVX).read_text())
    assert auth['daily_cap_usd'] == col['quote_per_giorno_utc'][giorni[2]] and auth['expires_at_ms'] == col['fine_ms']
    auth['expires_at_ms'] += 1                                                    # un'autorizzazione diversa
    host.p(T.AUTH_EVX).write_text(json.dumps(auth))
    assert T.main(['collaudo-quota'], host=host) == 1


def test_verifica_dal_vivo_registra_il_successo(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    host.ora = ORA_PIPE + 35 * 60_000
    host.analisi = {'status': 'ok', 'last_analysed': 9, 'cycles': 1, 'last_reasons': {'budget_paced': 18}}
    assert T.main(['collaudo-verifica'], host=host) == 0
    col = reg(host).stato()['collaudo']
    assert col['verificato_dal_vivo'] and col['verifica']['last_analysed'] == 9
    assert not col.get('terminato_utc')


@pytest.mark.parametrize('analisi,minuti,fermato', [({'status': 'starting'}, 35, False),
                                                     ({'status': 'starved'}, 65, True),
                                                     ({'status': 'empty'}, 125, True),
                                                     ({'status': 'no_cycle'}, 95, True)])
def test_verifica_dal_vivo_ferma_il_collaudo_se_il_runner_non_analizza(pipeline_pronto, analisi, minuti, fermato):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    host.ora = ORA_PIPE + minuti * 60_000
    host.analisi = analisi
    assert T.main(['collaudo-verifica'], host=host) == 0
    col = reg(host).stato()['collaudo']
    assert bool(col.get('terminato_utc')) is fermato
    assert host.p(T.RUN_EVX + '/pause.flag').exists() is fermato


@pytest.mark.parametrize('giro_lungo', [False, True])
def test_fine_collaudo_aspetta_la_fine_del_giro_prima_del_riavvio(pipeline_pronto, monkeypatch, giro_lungo):
    """Un riavvio a meta' giro puo' lasciare una prenotazione AI aperta (fornitore bloccato): si aspetta il tick."""
    host, att = pipeline_pronto
    letture = []
    vero = T.show

    def show(h, unit, *props):
        d = vero(h, unit, *props)
        if unit == T.RUNNER and 'StatusText' in props and not any(c[:2] == ['systemctl', 'restart'] for c in host.calls):
            letture.append(host.t)
            if giro_lungo or len(letture) < 4:          # giro in corso: lo stato resta running
                d['StatusText'] = 'runner_running'
        return d
    monkeypatch.setattr(T, 'show', show)
    T.termina_collaudo(host, reg(host), motivo='prova')
    righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
    restart = [i for i, c in enumerate(host.calls) if c[:2] == ['systemctl', 'restart']]
    assert restart and len(letture) >= 4
    if giro_lungo:
        assert 'riavvio comunque' in righe and max(letture) - min(letture) >= T.FINE_GIRO_MAX_S - 10
    else:
        assert 'giro in corso concluso prima del riavvio' in righe and max(letture) - min(letture) < 60


def test_pipeline_sorgente_vera_riproduce_commit_albero_e_stage_attesi(host):
    """Il codice 5aba2ed (stage 19e4 installato, ricostruito) e la patch vera del pacchetto: prepara_sorgente
    produce esattamente albero, commit e stage fissati in ATTESI_PIPELINE; il pacchetto e' quello fissato."""
    if not (RICOSTRUZIONE_A968 / '.git').is_dir():
        pytest.skip('ricostruzione dello stage installato assente')
    for rel, h in T.FILE_PIPELINE.items():
        assert T.sha256_file(T.HERE / rel) == h, rel
    base = host.p(T.ATTESI_PIPELINE['sorgente_base'])
    base.parent.mkdir(parents=True, exist_ok=True)
    env = {'PATH': '/usr/bin:/bin', 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_NOSYSTEM': '1'}
    subprocess.run(['git', 'clone', '-q', '--no-hardlinks', str(RICOSTRUZIONE_A968), str(base)], check=True, env=env)
    _git(base, 'checkout', '-q', '--detach', T.ATTESI_PIPELINE['commit_base'])
    with T._umask(0o077):                                                             # come main()
        nuova = T.prepara_sorgente(host, reg(host), T.ATTESI_PIPELINE)
    assert _git(nuova, 'rev-parse', 'HEAD') == T.ATTESI_PIPELINE['commit_nuovo']
    for f in ('analysis_watch.py', 'evx_pipeline_probe.py', 'test_evx_contracts_limit.py', 'test_exit_e9_contracts.py'):
        assert (nuova / 'evolution-x' / f).is_file()
    modi = T.allinea_permessi_sorgente(host, nuova)
    assert T._hash_stage(nuova, modi) == T.ATTESI_PIPELINE['stage_nuovo']
    # E9: delle uscite cambia SOLO il canale pubblico (tabella contratti a 2 MiB); client condiviso, servizio,
    # monitor, politica d'uscita, contabilita' e regole dei contratti identici allo stage installato
    assert (nuova / 'evolution-x/exit_public_feed.py').read_bytes() != (base / 'evolution-x/exit_public_feed.py').read_bytes()
    for rel in ('evolution-x/public_transport.py', 'evolution-x/evx_lab_fixtures.py', 'evolution-x/evx_exit_service.py',
                'evolution-x/exit_recovery_worker.py', 'backend/v3/runner/exit_service.py',
                'backend/v3/runner/exit_worker.py', 'backend/v3/runner/monitor.py', 'backend/v3/runner/exits.py',
                'backend/v3/runner/manual_close.py', 'backend/v3/runner/contracts.py',
                'backend/v3/executor/paper_scale.py', 'backend/v3/executor/paper_close.py',
                'backend/v3/runner/runner_config_brain_unico_2000_paper.json', 'backend/v3/strategy_versions.py'):
        assert (nuova / rel).read_bytes() == (base / rel).read_bytes(), rel
    ops = (T.HERE / 'pipeline/superbot-evx-ops').read_text()
    stage = T.ATTESI_PIPELINE['stage_nuovo'].rsplit('-', 1)[1]
    assert f"'{stage}': '{T.ATTESI_PIPELINE['commit_nuovo']}'" in ops
    assert f"Path('{T.ATTESI_PIPELINE['sorgente_nuova']}/.git/HEAD')" in ops
    assert f"COLLECTOR_SHA256 = '{T.FILE_PIPELINE['pipeline/collector.py']}'" in ops


def test_preflight_non_superato_prima_di_fermare_il_collaudo(pipeline_pronto):
    host, att = pipeline_pronto
    host.installer['preflight'] = lambda cmd: host._cp('{"memory_available": "1210 MiB"}', rc=1)
    assert T.main(['pipeline'], host=host) == 1
    assert 'preflight' in json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
    assert 'terminato_utc' not in reg(host).stato()['collaudo']                    # collaudo com'era
    assert host.p(T.AUTH_EVX).exists() and not host.p(T.RUN_EVX + '/pause.flag').exists()
    assert not any(c[:2] == ['systemctl', 'restart'] for c in host.calls)


def test_controllo_pre_avvio_permanente_anche_per_una_versione_di_live_evolution(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    host.calls.clear()
    assert T.main(['prova-pipeline'], host=host) == 0                               # sola lettura, nessun riavvio
    assert not any(c[:2] == ['systemctl', 'restart'] for c in host.calls)
    sonda = ' '.join(host.calls_sonda)
    assert f"/opt/{att['stage_nuovo']}/evolution-x/evx_pipeline_probe.py" in sonda and '--strategy' not in sonda
    d = host.p(T.RUN_EVX + '/strategy_proposals')
    d.mkdir()
    (d / 'abcdef0123.json').write_text('{}')
    host.prova = dict(PROVA_OK, strategy={'version': 'V3'}, strategy_active='V3')
    assert T.main(['prova-pipeline', '--proposta', 'abcdef0123'], host=host) == 0
    assert f'--strategy-proposal {T.RUN_EVX}/strategy_proposals/abcdef0123.json' in ' '.join(host.calls_sonda)
    s = reg(host).stato()['prova_pipeline']
    assert s['proposta'] == 'abcdef0123' and s['strategy_active'] == 'V3' and s['stage'] == att['stage_nuovo']
    for bad in ('../../etc', 'ABCDEF0123', 'ffffffffff'):                          # id non valido o inesistente
        assert T.main(['prova-pipeline', '--proposta', bad], host=host) == 1
    host.prova = dict(PROVA_OK, ok=False, error='strategy_rejected')
    assert T.main(['prova-pipeline', '--proposta', 'abcdef0123'], host=host) == 1
    assert not any(c[:2] == ['systemctl', 'restart'] for c in host.calls)



def test_scadenze_giornaliere_fail_safe():
    """Ogni autorizzazione giornaliera scade alla mezzanotte: un timer di quota mancato FERMA la spesa."""
    for inizio in (ORA_PIPE, 1796169000000, 1796169600000):
        fine = inizio + 48 * 3600 * 1000
        sc = T.scadenze_giornaliere(inizio, fine)
        assert sorted(sc) == sorted(T.quote_giornaliere(inizio, fine))
        for g, v in sc.items():
            assert int(g) < v <= min(int(g) + T.GIORNO_MS, fine)
        assert max(sc.values()) == fine


# ---------------------------------------------------------------- 02/12: Evolution X V3
PROVA_V3 = dict(PROVA_OK, analysed=3, deepseek_requests_prepared=3, fusion_in_requests={'ok': 3}, ghost_proposals=9,
                ai_calls_intercepted={'deepseek': 3}, skipped={'scanner_no_setup': 24}, strategy_active='V3',
                strategy={'version': 'V3', 'overlay': {'cycle_minutes': 15}, 'changes': []},
                v3={'scans': 1, 'scanned': 27, 'scan_errors': {}, 'cards': 6, 'candidates': 3, 'admitted': 3,
                    'scanner_in_requests': 3, 'deepseek_timeout_s': [90], 'v3_prompt': True})


@pytest.fixture
def v3_pronto(pipeline_pronto, monkeypatch):
    """Dopo il collaudo V2: pipeline installata, collaudo terminato, EVX in pausa con budget zero."""
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    assert T.main(['collaudo-termina'], host=host) == 0
    return _prepara_v3(host, att, monkeypatch)


@pytest.fixture
def v2_in_corso(pipeline_pronto, monkeypatch):
    """Oggi: collaudo V2 in corso (pipeline), pacchetto V3 pronto."""
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    return _prepara_v3(host, att, monkeypatch)


def _prepara_v3(host, att, monkeypatch):
    pk = T.HERE
    (pk / 'v3').mkdir()
    prop = {'id': T.V3_PROPOSTA, 'text': 'V3', 'action': 'new_version', 'version': 'V3', 'parent': 'V2',
            'overlay': {'cycle_minutes': 15}, 'changes': [], 'rollback': False, 'created_ms': 1,
            'overlay_sha': T._sha_obj({'cycle_minutes': 15})}
    file_v3 = {}
    for rel, txt in (('v3/evx-v3-20261202.patch', 'v3p'), ('v3/messaggio-commit.txt', 'v3m'),
                     ('v3/superbot-evx-ops', 'OPS V3\n'), ('v3/collector.py', 'COLLECTOR V3\n'),
                     ('v3/strategia-v3.json', json.dumps(prop)), ('v3/statistiche_collaudo.py', 'print(1)'),
                     ('v3/ricostruisci_operazioni.py', 'print(2)')):
        (pk / rel).write_text(txt)
        file_v3[rel] = T.sha256_file(pk / rel)
    monkeypatch.setattr(T, 'FILE_V3', file_v3)
    src = host.p('/root/evx-src-v3')
    with T._umask(0o077):
        (src / 'evolution-x/install').mkdir(parents=True)
        (src / 'evolution-x/evx_exit_service.py').write_text('print("uscite v3")\n')
        (src / 'evolution-x/evolution_v3.py').write_text('print("v3")\n')
        (src / 'evolution-x/evx_pipeline_probe.py').write_text('print("sonda v3")\n')
        (src / 'evolution-x/install/avvio.sh').write_text('#!/bin/sh\n')
        os.chmod(src / 'evolution-x/install/avvio.sh', 0o700)
        _git(src, 'init', '-q')
        _git(src, 'add', '-A')
        _git(src, 'commit', '-q', '-m', 'v3')
    a3 = dict(T.ATTESI_V3, stage_base=att['stage_nuovo'], sorgente_nuova='/root/evx-src-v3', commit_nuovo='d' * 40,
              stage_nuovo=T._hash_stage(src, _git(src, 'ls-files').splitlines()))
    monkeypatch.setattr(T, 'ATTESI_V3', a3)
    prima = T.prepara_sorgente
    monkeypatch.setattr(T, 'prepara_sorgente',
                        lambda h, r, a=None: src if a and a.get('registro') == 'v3_utc' else prima(h, r, a))
    vecchio = host._dispatch

    host.rapporto_cmd = []

    def dispatch(cmd):
        if cmd[:2] == ['sh', '-c'] and 'runuser -u superbot-evx-brain' in cmd[2]:
            host.rapporto_cmd.append(cmd[2])
            return host._cp(json.dumps({'riepilogo': {'aperture_PAPER': 1}}))
        out = vecchio(cmd)
        if cmd[0] == '/usr/local/sbin/superbot-evx-ops':          # lo strumento V3 riconosce lo stage V3
            st = json.loads(out.stdout)
            if Path(os.readlink(host.root / 'opt/superbot-evx-current')).name == a3['stage_nuovo']:
                st['versione'] = {'commit': a3['commit_nuovo']}
            return host._cp(json.dumps(st))
        return out
    host._dispatch = dispatch
    run = host.p(T.RUN_EVX)
    host.strategie = []
    host.strategia_rifiutata = False
    sleep = host.sleep

    # journal della run (solo le tabelle lette da transizione.py): versioni di strategia scritte dal runner finto
    import sqlite3
    with sqlite3.connect(run / 'journal.db') as db:
        db.execute('CREATE TABLE v3_events(seq INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, payload_json TEXT)')
    host.runner_fermo = False

    def scrivi_evento(kind, payload):
        with sqlite3.connect(run / 'journal.db') as db:
            db.execute('INSERT INTO v3_events(kind, payload_json) VALUES(?, ?)', (kind, json.dumps(payload)))
    host.scrivi_evento = scrivi_evento

    def sleep_e_runner(s):
        """Il runner applica la richiesta di strategia fra due tick (anche in pausa) e la scrive nel journal."""
        req = run / 'strategy_request.json'
        if req.exists() and not host.runner_fermo:
            r = json.loads(req.read_text())
            p = r['proposal']
            host.strategie.append(p)
            ok = not host.strategia_rifiutata
            if ok:
                if p['action'] == 'new_version':
                    scrivi_evento('strategy_version', {'version': p['version'], 'parent': p['parent']})
                scrivi_evento('strategy_switch', {'from': p['parent'], 'to': p['version']})
            (run / 'strategy_result.json').write_text(json.dumps(
                {'ok': ok, 'from': p['parent'], 'to': p['version']} if ok else {'ok': False, 'error': 'rifiutata'}))
            req.unlink()
        sleep(s)
    host.sleep = sleep_e_runner
    host.prova = dict(PROVA_V3)
    host.calls.clear()
    return host, a3


def test_v3_installa_prova_senza_spesa_e_attiva_la_strategia_restando_in_pausa(v3_pronto):
    host, a3 = v3_pronto
    assert T.main(['v3'], host=host) == 0
    s = reg(host).stato()
    assert s['evx_stage'] == a3['stage_nuovo'] and s['v3_utc'] and s['v3_attiva_utc']
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS V3\n'
    restart = [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]
    # uscite per prime e verificate sane, poi runner, observer, intel, dashboard; forecast e close-bridge MAI
    assert restart[0] == USCITE and set(restart) == set(a3['riavvia'])
    assert 'superbot-evx-forecast.service' not in restart and 'superbot-evx-close-bridge.service' not in restart
    _uscite_prima_e_sane(host)
    # sonda con la proposta V3 salvata nella run, prima dell'attivazione
    sonda = ' '.join(host.calls_sonda)
    assert f'--strategy-proposal {T.RUN_EVX}/strategy_proposals/{T.V3_PROPOSTA}.json' in sonda
    prop = json.loads(host.p(f'{T.RUN_EVX}/strategy_proposals/{T.V3_PROPOSTA}.json').read_text())
    assert prop['version'] == 'V3' and prop['overlay_sha'] == T._sha_obj(prop['overlay'])
    assert s['prova_pipeline']['v3']['scanned'] == 27 and s['v3_prova']['admitted'] == 3
    # attivazione: una richiesta V3 applicata dal runner; EVX resta in pausa senza autorizzazione di spesa
    assert [p['version'] for p in host.strategie] == ['V3']
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
    assert T.main(['v3'], host=host) == 1                                           # non si ripete


@pytest.mark.parametrize('guasto', ['collaudo_attivo', 'posizione', 'pacchetto', 'proposta'])
def test_v3_rifiutata_senza_toccare_nulla(v3_pronto, guasto, monkeypatch):
    host, a3 = v3_pronto
    if guasto == 'collaudo_attivo':
        s = reg(host).stato()
        col = dict(s['collaudo'])
        col.pop('terminato_utc')
        reg(host).salva(collaudo=col)
    elif guasto == 'posizione':
        host.posizioni = [{'symbol': 'BTCUSDT'}]
    elif guasto == 'pacchetto':
        (T.HERE / 'v3/evx-v3-20261202.patch').write_text('alterata')
    elif guasto == 'proposta':
        d = json.loads((T.HERE / 'v3/strategia-v3.json').read_text())
        d['overlay'] = {'cycle_minutes': 30}
        (T.HERE / 'v3/strategia-v3.json').write_text(json.dumps(d))
        monkeypatch.setattr(T, 'FILE_V3', dict(T.FILE_V3, **{'v3/strategia-v3.json':
                                                              T.sha256_file(T.HERE / 'v3/strategia-v3.json')}))
    prima = Path(os.readlink(host.root / 'opt/superbot-evx-current')).name
    assert T.main(['v3'], host=host) == 1
    assert Path(os.readlink(host.root / 'opt/superbot-evx-current')).name == prima
    assert not [c for c in host.calls if c[:2] == ['systemctl', 'restart']]
    assert host.strategie == [] and not reg(host).stato().get('v3_utc')


def test_v3_sonda_fallita_nessuna_attivazione_e_pausa(v3_pronto):
    host, a3 = v3_pronto
    host.prova = dict(PROVA_V3, ok=False, error='soglie')
    assert T.main(['v3'], host=host) == 1
    s = reg(host).stato()
    assert host.strategie == [] and not s.get('v3_attiva_utc')
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()


def test_v3_strategia_rifiutata_dal_runner_resta_v2(v3_pronto):
    host, a3 = v3_pronto
    host.strategia_rifiutata = True
    assert T.main(['v3'], host=host) == 1
    assert not reg(host).stato().get('v3_attiva_utc')


def test_collaudo_v3_rifa_la_sonda_e_parte_con_i_tetti_del_collaudo(v3_pronto):
    host, a3 = v3_pronto
    assert T.main(['collaudo-v3'], host=host) == 1                                  # prima serve la V3
    assert T.main(['v3'], host=host) == 0
    host.calls.clear()
    assert T.main(['collaudo-v3'], host=host) == 0
    s = reg(host).stato()
    col = s['collaudo']
    assert col['motivo_ripartenza'] == 'collaudo PAPER della V3' and col['tetto_totale_usd'] == '3.00'
    assert col['fine_ms'] - col['inizio_ms'] == 48 * 3600 * 1000
    assert '--strategy-proposal' in ' '.join(host.calls_sonda)
    assert not host.p(T.RUN_EVX + '/pause.flag').exists()
    assert T.main(['collaudo-v3'], host=host) == 1                                  # collaudo in corso


def test_collaudo_v3_rifiutato_se_la_sonda_fallisce(v3_pronto):
    host, a3 = v3_pronto
    assert T.main(['v3'], host=host) == 0
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['collaudo-v3'], host=host) == 1
    assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()


def test_rollback_v3_e_riattivazione_senza_reset(v3_pronto):
    host, a3 = v3_pronto
    assert T.main(['v3'], host=host) == 0
    assert T.main(['rollback-v3'], host=host) == 0
    assert T.main(['riattiva-v3'], host=host) == 0
    vers = [(p['action'], p['version'], p['parent']) for p in host.strategie]
    assert vers == [('new_version', 'V3', 'V2'), ('activate', 'V2', 'V3'), ('activate', 'V3', 'V2')]
    ids = [p['id'] for p in host.strategie]
    assert len(set(ids)) == 3                                                       # id mai ripetuti
    assert host.strategie[2]['overlay_sha'] == host.strategie[0]['overlay_sha']


def test_rollback_evx_dalla_v3_torna_alla_pipeline(v3_pronto):
    host, a3 = v3_pronto
    assert T.main(['v3'], host=host) == 0
    assert T.main(['rollback-evx'], host=host) == 0
    s = reg(host).stato()
    assert s['evx_stage'] == a3['stage_base'] and not s.get('v3_attiva_utc')
    _uscite_prima_e_sane(host)


def test_finestra_della_sonda_v3_su_giri_da_15_minuti(v3_pronto):
    host, a3 = v3_pronto
    base = host.ora // (30 * 60_000) * (30 * 60_000)
    host.ora = base + 15 * 60_000 + 5_000          # 5 s dopo l'inizio di un giro da 15 minuti
    attesa = T._attendi_finestra_sonda(host, reg(host), T.CICLO_V3_MS)
    assert attesa == 40_000



def _restart(host):
    return [c[2] for c in host.calls if c[:2] == ['systemctl', 'restart']]


def test_v3_ripresa_dopo_sonda_fallita_senza_reinstallare(v3_pronto):
    host, a3 = v3_pronto
    host.prova = dict(PROVA_V3, ok=False, error='soglie')
    assert T.main(['v3'], host=host) == 1
    s = reg(host).stato()
    assert s['v3_utc'] and s['evx_stage'] == a3['stage_nuovo'] and not s.get('v3_attiva_utc')
    host.calls.clear()
    host.prova = dict(PROVA_V3)
    assert T.main(['v3'], host=host) == 0                       # ripresa: sonda e attivazione, nessuna installazione
    assert _restart(host) == [] and reg(host).stato()['v3_attiva_utc']
    assert [p['version'] for p in host.strategie] == ['V3']
    assert T.versioni_journal(host) == ('V3', {'V2', 'V3'})


def test_v3_richiesta_non_applicata_in_tempo_si_ritira_e_si_riprende(v3_pronto):
    host, a3 = v3_pronto
    host.runner_fermo = True
    assert T.main(['v3'], host=host) == 1
    assert not host.p(T.RUN_EVX + '/strategy_request.json').exists()          # ritirata: nessuna attivazione tardiva
    assert T.versioni_journal(host) == ('V2', {'V2'}) and not reg(host).stato().get('v3_attiva_utc')
    host.runner_fermo = False
    host.calls.clear()
    assert T.main(['v3'], host=host) == 0 and _restart(host) == []
    assert T.versioni_journal(host)[0] == 'V3'


def test_v3_ripresa_con_versione_gia_registrata_o_gia_attiva(v3_pronto):
    host, a3 = v3_pronto
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['v3'], host=host) == 1
    host.prova = dict(PROVA_V3)
    host.scrivi_evento('strategy_version', {'version': 'V3', 'parent': 'V2'})   # registrata, non attiva
    assert T.main(['v3'], host=host) == 0
    assert [(p['action'], p['version']) for p in host.strategie] == [('activate', 'V3')]
    assert T.versioni_journal(host)[0] == 'V3'


def test_v3_gia_attiva_nel_journal_nessuna_nuova_richiesta(v3_pronto):
    host, a3 = v3_pronto
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['v3'], host=host) == 1
    host.prova = dict(PROVA_V3)
    host.scrivi_evento('strategy_version', {'version': 'V3', 'parent': 'V2'})
    host.scrivi_evento('strategy_switch', {'from': 'V2', 'to': 'V3'})
    assert T.main(['v3'], host=host) == 0 and host.strategie == []
    assert T.main(['v3'], host=host) == 1                                          # attiva: non si ripete


def test_v3_ripresa_rifiutata_con_posizioni_o_budget(v3_pronto):
    host, a3 = v3_pronto
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['v3'], host=host) == 1
    host.prova = dict(PROVA_V3)
    host.posizioni = [{'symbol': 'BTCUSDT'}]
    assert T.main(['v3'], host=host) == 1 and host.strategie == []


def _collaudo_v3_avviato(host):
    assert T.main(['v3'], host=host) == 0
    assert T.main(['collaudo-v3'], host=host) == 0
    return reg(host).stato()['collaudo']


def _scan(at, scanned=27):
    return {'at_ms': at, 'slot_ms': at - 20_000, 'scanned': scanned, 'errors': 27 - scanned, 'cards': 0,
            'candidates': 0, 'admitted': 0}


@pytest.mark.parametrize('caso,atteso,fermato', [
    ('scanner_senza_setup', 'verificato', False),       # V3 sana senza candidati: NON si ferma
    ('scanner_vecchio', 'fermato', True),
    ('scanner_prima_avvio', 'fermato', True),
    ('copertura_bassa', 'fermato', True),
    ('guasto', 'fermato', True),
])
def test_verifica_dal_vivo_v3_distingue_scanner_e_ai(v3_pronto, caso, atteso, fermato):
    host, a3 = v3_pronto
    col = _collaudo_v3_avviato(host)
    host.ora = col['inizio_ms'] + 126 * 60_000                                   # ultimo controllo (125 minuti)
    an = {'status': 'scanner_no_setup', 'last_analysed': 0, 'last_ai_ms': None, 'last_scan': _scan(host.ora - 60_000)}
    if caso == 'scanner_vecchio':
        an['last_scan'] = _scan(host.ora - 50 * 60_000)
    elif caso == 'scanner_prima_avvio':
        an['last_scan'] = _scan(col['inizio_ms'] - 1)
    elif caso == 'copertura_bassa':
        an['last_scan'] = _scan(host.ora - 60_000, scanned=20)
    elif caso == 'guasto':
        an['status'] = 'starved'
    host.analisi = an
    assert T.collaudo_verifica(host, reg(host)) == atteso
    s = reg(host).stato()
    assert bool(s['collaudo'].get('terminato_utc')) == fermato
    if not fermato:
        assert s['collaudo']['verificato_dal_vivo'] and not s['collaudo'].get('ai_verificata_dal_vivo')
        assert 'prosegue' in s['collaudo']['ai_verifica_nota']


def test_verifica_dal_vivo_v3_registra_le_chiamate_ai_a_parte(v3_pronto):
    host, a3 = v3_pronto
    col = _collaudo_v3_avviato(host)
    host.ora = col['inizio_ms'] + 36 * 60_000
    host.analisi = {'status': 'scanner_no_setup', 'last_analysed': 0, 'last_ai_ms': None,
                    'last_scan': _scan(host.ora - 30_000)}
    assert T.collaudo_verifica(host, reg(host)) == 'verificato'                   # scanner verificato, AI non ancora
    host.ora += 30 * 60_000
    host.analisi = {'status': 'ok', 'last_analysed': 2, 'last_ai_ms': host.ora - 10_000,
                    'last_scan': _scan(host.ora - 10_000)}
    assert T.collaudo_verifica(host, reg(host)) == 'verificato'
    c = reg(host).stato()['collaudo']
    assert c['ai_verificata_dal_vivo'] and c['verifica_ai']['last_analysed'] == 2
    assert T.collaudo_verifica(host, reg(host)) == 'nulla da fare'


def test_verifica_dal_vivo_v2_invariata(pipeline_pronto):
    host, att = pipeline_pronto
    assert T.main(['pipeline'], host=host) == 0
    col = reg(host).stato()['collaudo']
    host.ora = col['inizio_ms'] + 126 * 60_000
    host.analisi = {'status': 'scanner_no_setup', 'last_analysed': 0}       # in V2 non vale: si ferma come prima
    assert T.collaudo_verifica(host, reg(host)) == 'fermato'



def test_passa_a_v3_comando_unico_dalla_v2_in_corso_al_collaudo_v3(v2_in_corso):
    host, a3 = v2_in_corso
    assert not reg(host).stato()['collaudo'].get('terminato_utc')
    assert T.main(['passa-a-v3'], host=host) == 0
    s = reg(host).stato()
    # rapporto V2 in sola lettura come superbot-evx-brain, poi V2 terminata e conservata
    assert len(host.rapporto_cmd) == 2 and all('python -I -' in c for c in host.rapporto_cmd)
    rap = json.loads(Path(s['rapporto_v2']).read_text())
    assert rap['statistiche']['riepilogo']['aperture_PAPER'] == 1
    prec = s['collaudi_precedenti'][-1]
    assert prec['terminato_utc'] and 'passaggio alla V3' in prec['motivo']
    # V3 installata (uscite per prime), sonda una sola volta, strategia attiva, collaudo V3 in corso
    assert s['evx_stage'] == a3['stage_nuovo'] and s['v3_attiva_utc']
    assert sum(1 for c in host.calls if c and c[0] == 'systemd-run') == 1
    _uscite_prima_e_sane(host)
    col = s['collaudo']
    assert col['motivo_ripartenza'] == 'collaudo PAPER della V3' and col['tetto_totale_usd'] == '3.00'
    assert col['tetti_giornalieri_usd'] == {'deepseek': '1.00', 'claude': '0.50'}
    assert not host.p(T.RUN_EVX + '/pause.flag').exists()
    assert T.main(['passa-a-v3'], host=host) == 1                                   # collaudo V3 gia' in corso


def test_passa_a_v3_attende_la_chiusura_naturale_delle_posizioni(v2_in_corso):
    host, a3 = v2_in_corso
    host.posizioni = [{'symbol': 'ETHUSDT'}]
    attese = []
    sleep = host.sleep

    def chiude_dopo(s):
        attese.append(s)
        if attese.count(T.PASSO_POSIZIONI_S) == 5:
            host.posizioni = []                     # chiusura naturale (stop o target) dal servizio delle uscite
        sleep(s)
    host.sleep = chiude_dopo
    assert T.main(['passa-a-v3'], host=host) == 0
    assert attese.count(T.PASSO_POSIZIONI_S) == 5                     # attesa a passi di 60 s, poi prosegue
    run = host.p(T.RUN_EVX)
    assert not list(run.glob('close_request*')) and not list(run.glob('*close*.json'))      # mai chiusure forzate


def test_passa_a_v3_posizioni_oltre_il_tempo_massimo_e_ripresa(v2_in_corso, monkeypatch):
    host, a3 = v2_in_corso
    host.posizioni = [{'symbol': 'ETHUSDT'}]
    monkeypatch.setattr(T, 'ATTESA_POSIZIONI_S', 300)
    assert T.main(['passa-a-v3'], host=host) == 1
    s = reg(host).stato()
    assert s['collaudo']['terminato_utc'] and s['evx_stage'] != a3['stage_nuovo']   # V2 ferma, nulla installato
    host.posizioni = []
    assert T.main(['passa-a-v3'], host=host) == 0                                  # ripresa: niente secondo rapporto
    assert len(host.rapporto_cmd) == 2 and reg(host).stato()['v3_attiva_utc']


def test_passa_a_v3_sonda_fallita_e_ripresa(v2_in_corso):
    host, a3 = v2_in_corso
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['passa-a-v3'], host=host) == 1
    s = reg(host).stato()
    assert s['v3_utc'] and not s.get('v3_attiva_utc') and host.p(T.RUN_EVX + '/pause.flag').exists()
    assert not host.p(T.AUTH_EVX).exists()                                          # nessuna spesa
    host.prova = dict(PROVA_V3)
    host.calls.clear()
    assert T.main(['passa-a-v3'], host=host) == 0 and _restart(host).count(USCITE) == 0
    assert reg(host).stato()['collaudo']['motivo_ripartenza'] == 'collaudo PAPER della V3'


def test_passa_a_v3_rifiutato_con_pacchetto_alterato_senza_toccare_la_v2(v2_in_corso):
    host, a3 = v2_in_corso
    (T.HERE / 'v3/statistiche_collaudo.py').write_text('alterato')
    assert T.main(['passa-a-v3'], host=host) == 1
    assert not reg(host).stato()['collaudo'].get('terminato_utc') and host.rapporto_cmd == []


def test_runner_in_pausa_senza_budget_e_halted_evx_budget_locked_non_e_un_guasto():
    # 02/12 12:04: il controllo dopo l'attivazione rifiutava lo stato normale di EVX in pausa senza budget
    assert T._runner_fermo_sano({'state': 'halted', 'last_error': 'halted:evx_budget_locked'})
    assert T._runner_fermo_sano({'state': 'paused'}) and T._runner_fermo_sano({'state': 'running'})
    for err in ('halted:exit_service_unhealthy', 'halted:daily_loss', 'halted:mandate_mismatch', None):
        assert not T._runner_fermo_sano({'state': 'halted', 'last_error': err})
    assert not T._runner_fermo_sano({})


def test_passa_a_v3_come_sulla_vps_runner_halted_per_budget_e_ripresa(v2_in_corso, monkeypatch):
    """Riproduce il 02/12 12:04 (runner VERO: in pausa senza budget = halted evx_budget_locked) e la ripresa."""
    host, a3 = v2_in_corso
    vero = T._battito_runner
    run = host.p(T.RUN_EVX)

    def battito(h):
        b = vero(h)
        if (run / 'pause.flag').exists() and not h.p(T.AUTH_EVX).exists():
            return dict(b, state='halted', last_error='halted:evx_budget_locked')
        return b
    monkeypatch.setattr(T, '_battito_runner', battito)
    assert T.main(['passa-a-v3'], host=host) == 0
    s = reg(host).stato()
    assert s['v3_attiva_utc'] and s['collaudo']['motivo_ripartenza'] == 'collaudo PAPER della V3'
    assert T.versioni_journal(host)[0] == 'V3'


def test_ripresa_dopo_il_fermo_del_02_12_con_v3_gia_attiva(v2_in_corso):
    """Stato reale dopo il fermo: V2 terminata, stage V3, sonda superata, V3 attiva nel journal, nessun collaudo V3."""
    host, a3 = v2_in_corso
    assert T.main(['collaudo-termina'], host=host) == 0
    host.prova = dict(PROVA_V3, ok=False)
    assert T.main(['v3'], host=host) == 1                       # installato, poi fermo (come sulla VPS)
    host.scrivi_evento('strategy_version', {'version': 'V3', 'parent': 'V2'})
    host.scrivi_evento('strategy_switch', {'from': 'V2', 'to': 'V3'})
    host.prova = dict(PROVA_V3)
    host.calls.clear()
    assert T.main(['passa-a-v3'], host=host) == 0
    assert _restart(host).count(USCITE) == 0 and host.strategie == []               # nessuna reinstallazione o richiesta
    s = reg(host).stato()
    assert s['v3_attiva_utc'] and s['collaudo']['motivo_ripartenza'] == 'collaudo PAPER della V3'


def test_budget_v3_oggi_pieno_senza_riavvii_e_giorni_successivi_invariati(v2_in_corso):
    from decimal import Decimal
    host, a3 = v2_in_corso
    assert T.main(['budget-v3-oggi'], host=host) == 1                              # nessun collaudo V3 in corso
    assert T.main(['passa-a-v3'], host=host) == 0
    s0 = reg(host).stato()['collaudo']
    auth0 = json.loads(host.p(T.AUTH_EVX).read_text())
    oggi = str(host.ora // T.GIORNO_MS * T.GIORNO_MS)
    host.spesa_per = {'deepseek': {'total': '0.497883', 'day': '0.497883'}, 'claude': {'total': '0.064176', 'day': '0.064176'}}
    host.calls.clear()
    assert T.main(['budget-v3-oggi'], host=host) == 0
    c = reg(host).stato()['collaudo']
    q = c['quote_per_giorno_utc']
    assert q[oggi]['deepseek'] == '1.00' and c['tetto_totale_usd'] == '3.50'
    assert all(q[g] == s0['quote_per_giorno_utc'][g] for g in q if g != oggi)           # giorni successivi invariati
    tot = sum(Decimal(v) for d in q.values() for v in d.values())
    assert tot <= Decimal('3.50') and Decimal(q[oggi]['claude']) >= Decimal('0.074176')
    auth = json.loads(host.p(T.AUTH_EVX).read_text())
    assert auth['daily_cap_usd'] == q[oggi] and auth['expires_at_ms'] == auth0['expires_at_ms']   # stessa scadenza
    assert [c_ for c_ in host.calls if c_[:2] == ['systemctl', 'restart']] == []              # nessun riavvio
    assert c['modifiche_budget'][-1]['quota_oggi_prima'] == s0['quote_per_giorno_utc'][oggi]
    # il timer di mezzanotte applica la quota del giorno dopo, invariata, e la sua scadenza
    domani = str(int(oggi) + T.GIORNO_MS)
    host.ora = int(domani) + 5_000
    assert T.collaudo_quota(host, reg(host)) == s0['quote_per_giorno_utc'][domani]
    assert json.loads(host.p(T.AUTH_EVX).read_text())['expires_at_ms'] == c['scadenze_per_giorno_utc'][domani]


# ---------------------------------------------------------------- 02/12: dashboard a caldo
@pytest.fixture
def dash_pronto(v2_in_corso, monkeypatch):
    """Collaudo V3 in corso (passa-a-v3), poi il pacchetto della dashboard pronto."""
    host, a3 = v2_in_corso
    assert T.main(['passa-a-v3'], host=host) == 0
    pk = T.HERE
    (pk / 'dash').mkdir()
    file_d = {}
    for rel, txt in (('dash/evx-dash-20261202.patch', 'dp'), ('dash/messaggio-commit.txt', 'dm'),
                     ('dash/superbot-evx-ops', 'OPS DASH\n'), ('dash/collector.py', 'COLLECTOR DASH\n')):
        (pk / rel).write_text(txt)
        file_d[rel] = T.sha256_file(pk / rel)
    monkeypatch.setattr(T, 'FILE_DASH', file_d)
    src = host.p('/root/evx-src-dash')
    with T._umask(0o077):
        (src / 'evolution-x/install').mkdir(parents=True)
        (src / 'evolution-x/evx_exit_service.py').write_text('print("uscite v3")\n')
        (src / 'evolution-x/evx_dashboard_page.py').write_text('print("pagina v3")\n')
        (src / 'evolution-x/install/avvio.sh').write_text('#!/bin/sh\n')
        os.chmod(src / 'evolution-x/install/avvio.sh', 0o700)
        _git(src, 'init', '-q')
        _git(src, 'add', '-A')
        _git(src, 'commit', '-q', '-m', 'v3')
        base = _git(src, 'rev-parse', 'HEAD').strip()
        (src / 'evolution-x/evx_dashboard_page.py').write_text('print("pagina nuova")\n')
        (src / 'evolution-x/intel_marks.py').write_text('print("prezzi")\n')
        _git(src, 'add', '-A')
        _git(src, 'commit', '-q', '-m', 'dash')
    stage_v3 = Path(os.readlink(host.root / 'opt/superbot-evx-current')).name
    ad = dict(T.ATTESI_DASH, commit_base=base, stage_base=stage_v3, sorgente_nuova='/root/evx-src-dash',
              commit_nuovo='e' * 40, stage_nuovo=T._hash_stage(src, _git(src, 'ls-files').splitlines()))
    monkeypatch.setattr(T, 'ATTESI_DASH', ad)
    prima = T.prepara_sorgente
    monkeypatch.setattr(T, 'prepara_sorgente',
                        lambda h, r, a=None: src if a and a.get('registro') == 'dash_utc' else prima(h, r, a))
    for u, pid in ((T.RUNNER, '4242'), (USCITE, '3131')):
        host.units[u]['MainPID'] = pid
    intel = host.p(T.RUN_EVX + '/intel')
    intel.mkdir(parents=True, exist_ok=True)
    (intel / 'marks.json').write_text(json.dumps({'schema': 'EVX_MARKS_V1', 'published_ms': host.ora, 'marks': {}}))
    vecchio = host._dispatch

    def dispatch(cmd):
        out = vecchio(cmd)
        if cmd[0] == '/usr/local/sbin/superbot-evx-ops':
            st = json.loads(out.stdout)
            if Path(os.readlink(host.root / 'opt/superbot-evx-current')).name == ad['stage_nuovo']:
                st['versione'] = {'commit': ad['commit_nuovo']}
            return host._cp(json.dumps(st))
        return out
    host._dispatch = dispatch
    host.calls.clear()
    return host, ad


def test_dashboard_a_caldo_riavvia_solo_intel_e_dashboard(dash_pronto):
    host, ad = dash_pronto
    col0 = reg(host).stato()['collaudo']
    assert T.main(['dashboard-v3'], host=host) == 0
    s = reg(host).stato()
    assert s['evx_stage'] == ad['stage_nuovo'] and s['dash_utc']
    assert Path(os.readlink(host.root / 'opt/superbot-evx-current')).name == ad['stage_nuovo']
    assert _restart(host) == list(ad['riavvia'])                    # mai runner ne' uscite
    assert host.p('/usr/local/sbin/superbot-evx-ops').read_text() == 'OPS DASH\n'
    assert s['collaudo'] == col0 and not host.p(T.RUN_EVX + '/pause.flag').exists()   # collaudo invariato
    assert not any(c[:2] == ['systemctl', 'stop'] for c in host.calls)
    assert T.main(['dashboard-v3'], host=host) == 1                                   # non si ripete


def test_dashboard_rifiutata_se_lo_stage_cambia_file_del_runner(dash_pronto):
    host, ad = dash_pronto
    src = host.p('/root/evx-src-dash')
    with T._umask(0o077):
        (src / 'evolution-x/evx_exit_service.py').write_text('print("uscite cambiate")\n')
        _git(src, 'add', '-A')
        _git(src, 'commit', '-q', '-m', 'tocca le uscite')
    assert T.main(['dashboard-v3'], host=host) == 1
    assert _restart(host) == [] and not any(c[3:4] == ['install'] for c in host.calls)


def test_dashboard_riavvio_del_runner_rilevato_e_ritorno_alla_v3(dash_pronto):
    host, ad = dash_pronto
    vecchio = host._dispatch

    def dispatch(cmd):
        if cmd[:2] == ['systemctl', 'restart'] and cmd[2] == 'superbot-evx-dashboard-web.service':
            host.units[T.RUNNER]['MainPID'] = '9999'          # simulazione: il runner e' ripartito (non deve accadere)
        return vecchio(cmd)
    host._dispatch = dispatch
    assert T.main(['dashboard-v3'], host=host) == 1
    s = reg(host).stato()
    assert s['evx_stage'] == ad['stage_base'] and not s.get('dash_utc')
    assert Path(os.readlink(host.root / 'opt/superbot-evx-current')).name == ad['stage_base']
    assert USCITE not in _restart(host) and T.RUNNER not in _restart(host)


def test_dashboard_senza_prezzi_pubblicati_torna_alla_v3(dash_pronto, monkeypatch):
    host, ad = dash_pronto
    host.p(T.RUN_EVX + '/intel/marks.json').unlink()
    assert T.main(['dashboard-v3'], host=host) == 1
    assert reg(host).stato()['evx_stage'] == ad['stage_base']
    assert USCITE not in _restart(host) and T.RUNNER not in _restart(host)


def test_rollback_evx_dalla_dashboard_torna_alla_v3_senza_toccare_runner_e_uscite(dash_pronto):
    host, ad = dash_pronto
    assert T.main(['dashboard-v3'], host=host) == 0
    host.calls.clear()
    assert T.main(['rollback-evx'], host=host) == 0
    assert reg(host).stato()['evx_stage'] == ad['stage_base']
    assert set(_restart(host)) == set(ad['riavvia'])
