"""TEST INTEGRATO dell'intera sequenza di avvio del collaudo (01/12/2026), dopo l'arresto delle 12:55 UTC.

Processi VERI su una run di laboratorio usa e getta (nessuna rete, nessuna chiave, nessuna spesa reale):
* servizio delle uscite: ``evx_exit_service.main()`` (mercato di laboratorio);
* runner: ``evx_runner_service.serve()`` avviato come ``main()`` (banco/banco_runner.py), AI di laboratorio con
  risposte RITARDATE (lente o bloccate);
* sonda pre-avvio vera (banco/banco_sonda.py) nella fase della correzione.
Di systemd si riproducono solo gli effetti che la procedura legge: un socket NOTIFY_SOCKET per servizio (StatusText
dall'ultimo ``STATUS=``, WatchdogTimestamp dall'ultimo ``WATCHDOG=1``), MainPID, riavvio con SIGTERM e, oltre
TimeoutStopSec, SIGKILL. La procedura (``transizione.py``) gira com'e', con un host la cui radice punta alla run di
laboratorio. Esecuzione: superbot-lab, EVX_SORGENTE = albero dello stage (c7d28192)."""
import contextlib
import importlib.util
import json
import os
import signal
import socket
import subprocess
import sys
import threading
import time
from decimal import Decimal
from pathlib import Path

import pytest

import transizione as T

HERE = Path(__file__).resolve().parent
EVX = Path(os.environ.get('EVX_SORGENTE', '/nonexistent'))
VECCHIA = os.environ.get('TRANSIZIONE_VECCHIA')          # transizione.py e4e1e6dd (quella delle 12:50)
PY = sys.executable
pytestmark = pytest.mark.skipif(not (EVX / 'evolution-x/evx_runner_service.py').is_file(),
                                reason='EVX_SORGENTE (albero dello stage) non indicato')
if (EVX / 'evolution-x/evx_runner_service.py').is_file():
    sys.path[:0] = [str(EVX / 'evolution-x'), str(EVX)]
ENV = {'PATH': '/usr/bin:/bin', 'PYTHONPATH': f'{EVX}/evolution-x:{EVX}', 'PYTHONDONTWRITEBYTECODE': '1',
       'EVX_MODE': 'PAPER', 'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1'}
STAGE = T.ATTESI_PIPELINE['stage_nuovo']


class Unita:
    """Un servizio come lo vede systemd: processo, NOTIFY_SOCKET, StatusText, ultimo ping, riavvii."""

    def __init__(self, nome, argv, cartella, stop_timeout_s):
        self.nome, self.argv, self.stop_timeout_s = nome, argv, stop_timeout_s
        import tempfile                                       # percorso breve (limite AF_UNIX: 108 byte), 0700
        self._sock_dir = tempfile.mkdtemp(prefix='evxb-', dir='/tmp')
        self.sock_path = os.path.join(self._sock_dir, 'notify')
        self.log = open(cartella / f'{nome}.log', 'ab')
        self.status, self.ping_s, self.proc = '', None, None
        self.pings, self.storia = [], []
        self._s = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
        self._s.bind(self.sock_path)
        self._s.settimeout(0.5)
        self._via = True
        threading.Thread(target=self._ascolta, daemon=True).start()

    def _ascolta(self):
        while self._via:
            try:
                msg = self._s.recv(4096).decode('ascii', 'replace')
            except socket.timeout:
                continue
            except OSError:
                return
            for riga in msg.splitlines():
                if riga.startswith('STATUS='):
                    self.status = riga[7:]
                elif riga == 'WATCHDOG=1':
                    self.ping_s = time.time()
                    self.pings.append(self.ping_s)

    def avvia(self):
        self.status, self.ping_s = '', time.time()            # systemd: stato azzerato, watchdog dall'avvio
        self.proc = subprocess.Popen(self.argv, env=dict(ENV, NOTIFY_SOCKET=self.sock_path), cwd=str(EVX),
                                     stdout=self.log, stderr=subprocess.STDOUT)
        self.storia.append({'evento': 'avvio', 't': time.time(), 'pid': self.proc.pid})

    def ferma(self):
        if self.proc is None or self.proc.poll() is not None:
            return
        t0 = time.time()
        self.proc.send_signal(signal.SIGTERM)
        try:
            self.proc.wait(self.stop_timeout_s)
            modo = 'pulito'
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()
            modo = 'ucciso'
        self.storia.append({'evento': 'arresto', 't': time.time(), 'modo': modo, 'durata_s': round(time.time() - t0, 1)})

    def show(self, props, unix):
        attivo = self.proc is not None and self.proc.poll() is None
        val = {'ActiveState': 'active' if attivo else 'inactive', 'MainPID': str(self.proc.pid if attivo else 0),
               'StatusText': self.status,
               'WatchdogTimestamp': (f'@{int(self.ping_s)}' if unix else time.strftime(
                   '%a %Y-%m-%d %H:%M:%S UTC', time.gmtime(self.ping_s))) if self.ping_s else ''}
        return ''.join(f'{p}={val.get(p, "")}\n' for p in props)

    def chiudi(self):
        self.ferma()
        self._via = False
        self._s.close()
        self.log.close()
        os.unlink(self.sock_path)
        os.rmdir(self._sock_dir)


class LabHost(T.Host):
    """Host della procedura con radice che punta alla run di laboratorio; i comandi di sistema sono riprodotti."""

    def __init__(self, radice, run, unita):
        super().__init__(radice)
        self.run_dir, self.unita, self.sonda, self.eventi = run, unita, 'finta', []
        self._via = True
        threading.Thread(target=self._osserva, daemon=True).start()

    def _osserva(self):                                       # pausa, battito: quando cambiano
        prima = None
        while self._via:
            try:
                hb = json.loads((self.run_dir / 'heartbeat.json').read_text())
            except (OSError, ValueError):
                hb = {}
            ora = ((self.run_dir / 'pause.flag').exists(), hb.get('ts_ms'), hb.get('state'))
            if ora != prima:
                self.eventi.append({'t': time.time(), 'pausa': ora[0], 'battito_ms': ora[1], 'stato': ora[2]})
                prima = ora
            time.sleep(0.2)

    def run(self, cmd, check=True, env=None, cwd=None, timeout=1800):
        out, rc = '', 0
        if cmd[:2] == ['systemctl', 'show']:
            props = [cmd[i + 1] for i, x in enumerate(cmd) if x == '-p']
            u = self.unita.get(cmd[2])
            out = u.show(props, '--timestamp=unix' in cmd) if u else \
                ''.join(f'{p}={"active" if cmd[2] == T.UNITA_GUARDIA and p == "ActiveState" else ""}\n' for p in props)
        elif cmd[:2] == ['systemctl', 'restart']:
            u = self.unita[cmd[2]]
            self.eventi.append({'t': time.time(), 'riavvio': cmd[2], **self._battito()})
            u.ferma()
            u.avvia()
        elif cmd[0] == 'systemctl':
            pass                                              # daemon-reload, enable/disable dei timer: file verificati
        elif cmd[0] == '/usr/local/sbin/superbot-evx-ops':
            out = json.dumps(self.ops(), default=str)
        elif cmd[:3] == ['/usr/bin/python3', '-I', T.INSTALLER_CORRENTE] and cmd[3] == 'authorize':
            self.autorizza(dict(x.split('=') for x in cmd[cmd.index('--budget') + 1].split(',')))
            out = '[]'
        elif cmd[0] == 'systemd-run':
            out, rc = self.prova()
        else:
            raise AssertionError(f'comando non previsto nel banco: {cmd[:5]}')
        r = subprocess.CompletedProcess(cmd, rc, out, '')
        if check and rc:
            raise T.Errore(f'{cmd[:3]} rc {rc}')
        return r

    def _battito(self):
        try:
            hb = json.loads((self.run_dir / 'heartbeat.json').read_text())
        except (OSError, ValueError):
            hb = {}
        return {'battito_ms': hb.get('ts_ms'), 'stato': hb.get('state')}

    def autorizza(self, caps):                                # come evx_install.py authorize (mandato gia' approvato)
        from offline_bootstrap import CONFIG_SHA
        from isolation import RUN_ID
        f = self.p(T.AUTH_EVX)
        f.write_text(json.dumps({'schema': 'EVX_AI_BUDGET_V1', 'run_id': RUN_ID, 'config_sha256': CONFIG_SHA,
                                 'approved': True, 'approved_by': 'proprietario', 'daily_cap_usd': caps,
                                 'expires_at_ms': time.time_ns() // 1_000_000 + 3 * T.GIORNO_MS}))
        os.chmod(f, 0o644)

    def ops(self):                                            # le sezioni di superbot-evx-ops lette dalla procedura
        from backend.v3.compare_view import _spend
        from backend.v3.dashboard import build_summary
        from backend.v3.events import EventJournal
        from backend.v3.runner.exit_service import exit_service_healthy
        from isolation import RUN_ID
        import analysis_watch as aw
        now = time.time_ns() // 1_000_000
        s = build_summary(EventJournal(self.run_dir / 'journal.db'), 'brain', RUN_ID)
        an, anomalia = aw.read_status(self.run_dir, now_ms=now, cycle_ms=1_800_000)
        return {'mode': 'PAPER', 'execution_authorized': False,
                'capitale_posizioni': {'open_positions': [p.position_id for p in s.open_positions],
                                       'settled_equity': str(Decimal('2000') + s.realized_pnl), 'closed_positions': 0},
                'pausa_mandato': {'paused': (self.run_dir / 'pause.flag').exists(),
                                  'mandate_approved': json.loads((self.run_dir / 'mandate.json').read_text())['approved'],
                                  'ai_budget_authorized': self.p(T.AUTH_EVX).exists()},
                'uscite': {'exit_service_healthy': exit_service_healthy(data_dir=self.run_dir, run_id=RUN_ID, now_ms=now)},
                'ai': {'spend_usd': _spesa(_spend(self.run_dir / 'budget.db'))},
                'analisi_mercati': dict(an, anomaly=anomalia)}

    def prova(self):
        if self.sonda == 'vera':
            r = subprocess.run([PY, str(HERE / 'banco/banco_sonda.py')], env=dict(ENV), cwd=str(EVX),
                               capture_output=True, text=True, timeout=900)
            return 'avvio\n' + r.stdout, r.returncode
        return 'avvio\n' + json.dumps({'ok': True, 'markets': 27, 'analysed': 27, 'missing_rules': 0, 'skipped': {},
                                       'exit_rules': 27, 'exit_partial': {'ok': True}, 'runner_state': 'running',
                                       'note': 'sonda sostituita (fase non sotto prova)'}), 0

    def chiudi(self):
        self._via = False


def _spesa(sp):
    """Registro di spesa non ancora creato (nessuna chiamata) = spesa zero, come superbot-evx-ops in produzione."""
    return sp if sp.get('total') is not None else {'day': '0', 'total': '0', 'by_provider': {}}


@contextlib.contextmanager
def banco(cartella, *, ritardo_ai_s, stop_timeout_s=60, ritardo_mercato_s=0.15):
    """Lo stato della VPS alle 12:50 del 01/12: stage della correzione, collaudo terminato, pausa, nessuna
    autorizzazione, mandato approvato, uscite sane, runner attivo in pausa."""
    from offline_bootstrap import prepared_lab
    from backend.v3.runner.wiring import mandate_template
    from isolation import RUN_ID
    with prepared_lab(now_ms=time.time_ns() // 1_000_000 - 3_600_000) as (run, cfg):
        lab = run.parent
        (lab / 'scenario.json').write_text(json.dumps({'open': {}}))
        m = mandate_template(cfg.risk_policy, RUN_ID)
        m.update(approved=True, approved_by='proprietario')
        (run / 'mandate.json').write_text(json.dumps(m))
        os.chmod(run / 'mandate.json', 0o600)
        creds = lab / 'creds'
        creds.mkdir(mode=0o700)
        for n in ('EVX_DEEPSEEK_API_KEY', 'EVX_ANTHROPIC_API_KEY'):
            (creds / n).write_text('sk-laboratorio-' + n)
            os.chmod(creds / n, 0o600)
        ritardo = cartella / 'ritardo_ai_s'
        ritardo.write_text(str(ritardo_ai_s))
        (cartella / 'ritardo_mercato_s').write_text(str(ritardo_mercato_s))
        radice = cartella / 'radice'
        for d in ('opt/superbot-evolution-x/runs', f'opt/{STAGE}/evolution-x', 'etc/systemd/system', 'etc',
                  'root/superbot-transizione', 'var/lib/superbot-transizione-esito'):
            (radice / d).mkdir(parents=True, exist_ok=True)
        (radice / f'opt/{STAGE}/evolution-x/evx_pipeline_probe.py').write_text('# sonda: eseguita dal banco\n')
        (radice / 'opt/superbot-evx-current').symlink_to(f'/opt/{STAGE}')
        (radice / 'opt/superbot-evolution-x/runs/brain-v3-evx-p1').symlink_to(run)
        (radice / 'etc/superbot-evolution-x').symlink_to(lab)
        uscite = Unita('uscite', [PY, '-c', 'import sys, evx_exit_service as e; sys.exit(e.main(sys.argv[1:]))',
                                  '--root', str(run), '--lab-fixture', str(lab / 'scenario.json')], cartella, 60)
        runner = Unita('runner', [PY, str(HERE / 'banco/banco_runner.py'), str(run), str(lab / 'scenario.json'),
                                  str(creds), str(ritardo), str(cartella / 'ritardo_mercato_s')], cartella, stop_timeout_s)
        host = LabHost(radice, run, {T.EVX_SERVIZI[0]: uscite, T.RUNNER: runner})
        try:
            uscite.avvia()
            assert _attendi_vero(lambda: uscite.status == 'exit_service_healthy', 120), 'uscite non sane'
            runner.avvia()
            assert _attendi_vero(lambda: runner.status.startswith('runner_'), 120), 'runner non avviato'
            reg = T.Registro(host)
            reg.salva(evx_stage=STAGE, pipeline_utc='20261201T115959Z', pacing_utc='20261130T045505Z',
                      protezioni={'utc': '20261129T141159Z'},
                      collaudo={'avviato_utc': '20261201T000003Z', 'terminato_utc': '20261201T115838Z',
                                'motivo': 'correzione della pipeline'})
            yield host, uscite, runner, ritardo
        finally:
            host.chiudi()
            runner.chiudi()
            uscite.chiudi()


def _attendi_vero(cond, secondi):
    fine = time.time() + secondi
    while time.time() < fine:
        if cond():
            return True
        time.sleep(0.5)
    return False


def _journal(run, dal_ms):
    from backend.v3.events import EventJournal
    from isolation import RUN_ID
    out = []
    for r in EventJournal(run / 'journal.db').list_run('brain', RUN_ID):
        if r.event.kind == 'brain_decision' and r.event.occurred_at_ms >= dal_ms:
            p = r.event.payload
            out.append({'symbol': p.get('symbol'), 'kind': p.get('kind'), 'status': p.get('status'),
                        'sources': p.get('sources')})
    return out


def _guardiano(run):
    import sqlite3
    from contextlib import closing
    out = {}
    for db in (run / 'ai-credit').glob('*/credit-shadow.db'):
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as c:
            for prov, n, aperte in c.execute('SELECT r.provider, count(*), sum(o.id IS NULL) FROM reservations r '
                                             'LEFT JOIN outcomes o ON o.id=r.id GROUP BY r.provider'):
                out[prov] = {'prenotazioni': n, 'aperte': aperte}
    return out


def _vecchia():
    if not VECCHIA or not Path(VECCHIA).is_file():
        pytest.skip('TRANSIZIONE_VECCHIA (e4e1e6dd) non indicata')
    spec = importlib.util.spec_from_file_location('transizione_e4e1e6dd', VECCHIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _rapporto(cartella, nome, dati):
    (cartella / f'{nome}.json').write_text(json.dumps(dati, indent=1, default=str))


def test_avvio_integrato_riproduce_l_arresto_delle_12_55_e_la_correzione_lo_risolve(tmp_path):
    """Fase A: la procedura delle 12:50 (e4e1e6dd), rete come in produzione (~100 s) e AI lente (45 s): stesso errore della produzione e riavvio a meta'
    giro. Fase B: la procedura corretta sullo STESSO stato (spesa gia' registrata): attende il runner impegnato,
    conferma dal primo giro vero, decisioni DeepSeek nel journal, spesa conservata, 48 ore."""
    V = _vecchia()
    with banco(tmp_path, ritardo_ai_s=45) as (host, uscite, runner, ritardo):
        # ---------------- fase A: procedura delle 12:50
        assert V.main(['collaudo-riparti'], host=host) == 1
        esito_a = json.loads(host.p(T.ESITO_PUBBLICO).read_text())
        assert esito_a['errore'] == "runner non operativo: {'StatusText': 'runner_paused'}"     # = produzione
        via = [e['t'] for e in host.eventi if e.get('pausa') is False]
        riavvii = [e for e in host.eventi if e.get('riavvio') == T.RUNNER]
        t_via_a = via[0]
        fermo_a = [e for e in riavvii if e['t'] > t_via_a][0]           # il riavvio chiesto dalla fine del collaudo
        assert fermo_a['t'] - t_via_a >= 115                            # dopo i 120 s di attesa (campioni ogni 0,2 s)
        assert (fermo_a['battito_ms'] or 0) < t_via_a * 1000            # NESSUN tick concluso: riavvio a meta' giro
        spesa_a = host.ops()['ai']['spend_usd']
        assert Decimal(str(spesa_a['total'])) > 0                       # il primo giro DeepSeek era partito
        assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
        arresto_a = [s for s in runner.storia if s['evento'] == 'arresto'][-1]
        _rapporto(tmp_path, 'fase_a', {'esito': esito_a['errore'], 'riavvio_dopo_s': fermo_a['t'] - t_via_a,
                                       'battito_al_riavvio_ms': fermo_a['battito_ms'], 'pausa_tolta_s': t_via_a,
                                       'spesa': spesa_a, 'arresto_runner': arresto_a, 'guardiano': _guardiano(host.run_dir)})
        # ---------------- fase B: procedura corretta, stesso stato, sonda vera
        host.sonda = 'vera'
        # rete e AI piu' lente (lo stesso intervallo di 30 minuti salta i mercati gia' decisi nella fase A): il primo
        # giro deve comunque superare i 120 s, con silenzi lunghi del watchdog durante ogni risposta AI (80 s)
        ritardo.write_text('80')
        (ritardo.parent / 'ritardo_mercato_s').write_text('1.5')
        n_eventi = len(host.eventi)
        assert T.main(['collaudo-riparti'], host=host) == 0, json.loads(host.p(T.ESITO_PUBBLICO).read_text())
        s = T.Registro(host).stato()
        col = s['collaudo']
        assert col.get('terminato_utc') is None and col['fine_ms'] - col['inizio_ms'] == 48 * 3600 * 1000
        assert s['prova_pipeline']['ok'] is True and s['prova_pipeline']['analysed'] == 27
        assert col['spesa_precedente']['deepseek']['gia_speso_usd'] == str(Decimal(spesa_a['by_provider']['deepseek']['total']))
        t_via_b = [e['t'] for e in host.eventi[n_eventi:] if e.get('pausa') is False][0]
        hb = json.loads((host.run_dir / 'heartbeat.json').read_text())
        primo = [e for e in host.eventi[n_eventi:] if e.get('stato') == 'running' and (e['battito_ms'] or 0) >= t_via_b * 1000][0]
        durata = primo['battito_ms'] / 1000 - t_via_b
        assert durata > 120                                             # la vecchia attesa sarebbe fallita di nuovo
        pings = [p for p in runner.pings if t_via_b <= p <= primo['battito_ms'] / 1000]
        buchi = [b - a for a, b in zip([t_via_b] + pings, pings + [primo['battito_ms'] / 1000])]
        assert max(buchi) < T.SILENZIO_BLOCCATO_S                       # impegnato, mai scambiato per bloccato
        assert max(buchi) >= 75                                         # silenzio durante le risposte AI lente
        righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
        assert 'ripartenza: runner impegnato nel giro' in righe and 'primo giro concluso dopo la ripartenza' in righe
        assert 'CONSERVATA nel tetto complessivo' in righe
        decisioni = _journal(host.run_dir, int(t_via_b * 1000))
        assert decisioni and all(d['kind'] in ('NO_TRADE', 'OPEN') for d in decisioni)
        assert all(any(str(x).startswith('deepseek') for x in (d['sources'] or [])) for d in decisioni)
        g = _guardiano(host.run_dir)
        assert g['deepseek']['aperte'] == 0                             # nessuna prenotazione rimasta aperta
        spesa_b = host.ops()
        assert Decimal(str(spesa_b['ai']['spend_usd']['total'])) > Decimal(str(spesa_a['total']))
        assert spesa_b['uscite']['exit_service_healthy'] is True and spesa_b['pausa_mandato']['paused'] is False
        assert [x['evento'] for x in uscite.storia] == ['avvio']        # uscite mai riavviate
        tf = host.p('/etc/systemd/system/superbot-evx-collaudo-fine.timer').read_text()
        assert time.strftime('OnCalendar=%Y-%m-%d %H:%M:%S UTC', time.gmtime((col['fine_ms'] + 30_000) / 1000)) in tf
        _rapporto(tmp_path, 'fase_b', {'collaudo': col, 'primo_giro_s': durata, 'max_silenzio_watchdog_s': max(buchi),
                                       'ping_nel_giro': len(pings), 'decisioni': decisioni, 'guardiano': g,
                                       'spesa_dopo': spesa_b['ai']['spend_usd'], 'battito': hb,
                                       'sonda': s['prova_pipeline']})


def test_avvio_integrato_runner_bloccato_riconosciuto_e_fermato(tmp_path, monkeypatch):
    """AI che non risponde (risposta oltre 20 minuti): nessun ping -> BLOCCATO (non impegnato); la ripartenza si
    ferma, la fine del collaudo non aspetta 20 minuti e riavvia (SIGTERM, poi SIGKILL come systemd)."""
    monkeypatch.setattr(T, 'SILENZIO_BLOCCATO_S', 75)       # produzione 240 s: stesso meccanismo, test piu' breve
    with banco(tmp_path, ritardo_ai_s=1200, stop_timeout_s=20) as (host, uscite, runner, ritardo):
        t0 = time.time()
        assert T.main(['collaudo-riparti'], host=host) == 1
        err = json.loads(host.p(T.ESITO_PUBBLICO).read_text())['errore']
        assert 'runner non operativo dopo la ripartenza: bloccato' in err
        righe = (host.p('/root/superbot-transizione') / 'registro.jsonl').read_text()
        assert 'runner BLOCCATO' in righe
        assert time.time() - t0 < 900                                   # non i 30 + 20 minuti delle attese massime
        assert host.p(T.RUN_EVX + '/pause.flag').exists() and not host.p(T.AUTH_EVX).exists()
        arresti = [s for s in runner.storia if s['evento'] == 'arresto']
        assert arresti[-1]['modo'] == 'ucciso'                          # bloccato davvero: come systemd, SIGKILL
        assert [x['evento'] for x in uscite.storia] == ['avvio'] and host.ops()['uscite']['exit_service_healthy']
        _rapporto(tmp_path, 'bloccato', {'errore': err, 'arresti': arresti, 'guardiano': _guardiano(host.run_dir),
                                         'durata_s': time.time() - t0})
