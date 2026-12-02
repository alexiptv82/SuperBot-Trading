"""superbot-evx-ops collector: READ-ONLY readers run inside a systemd sandbox started by the wrapper.

Never run by hand with privileges: the wrapper (root) starts it with ``systemd-run`` and a
read-only filesystem (ProtectSystem=strict), no network, no capabilities, credentials inaccessible.

  run <stage>      as superbot-evx-brain (owner of the run): REUSES the tested EVX readers of the
                   installed stage (dashboard snapshot + insights, IntelReader) and summarises the
                   latest real forecast results. Nothing is written (the filesystem is read-only).
  backup <dir>     as root without capabilities, filesystem read-only: verifies the latest backup
                   WITHOUT restoring it (manifests, SHA-256 of every file, journal copy count/head).

Output: one JSON document on stdout.
"""
import hashlib
import json
import os
from pathlib import Path
import socket
import sqlite3
import statistics
import sys
import time

RUN = Path('/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
EXPORT = Path('/opt/superbot-evolution-x/state/dashboard-export')
DASH_SOCK = '/run/superbot-evx-dashboard/dashboard.sock'
BACKUP_SCHEMA, RUN_BACKUP_SCHEMA = 'EVX_RUN_BACKUP_V1', 'brain_unico_run_backup_v1'
M15 = 900_000


def _guard(fn, *a, **k):
    try:
        return fn(*a, **k)
    except Exception as exc:                                      # one broken source never hides the others
        return {'status': 'unavailable', 'reason': type(exc).__name__}


def _json_file(p, limit=4 << 20):
    p = Path(p)
    if not p.is_file() or p.stat().st_size > limit:
        return None
    return json.loads(p.read_bytes())


# ------------------------------------------------------------------------------------------- run
def _forecast(now):
    d = RUN / 'intel' / 'forecast' / 'results'
    files = sorted((p for p in d.glob('*.json') if p.stem.isdigit()), key=lambda p: int(p.stem)) if d.is_dir() else []
    if not files:
        return {'status': 'unavailable', 'reason': 'no_forecast_results_yet'}
    doc = _json_file(files[-1])
    models = {}
    for name, e in (doc.get('models') or {}).items():
        res = e.get('results') or {}
        ok = [r for r in res.values() if r.get('status') == 'ok']
        reasons = {}
        for r in res.values():
            if r.get('status') != 'ok':
                reasons[str(r.get('reason'))[:40]] = reasons.get(str(r.get('reason'))[:40], 0) + 1
        hz = {}
        for r in ok:
            ref = float(r.get('ref_price') or 0)
            for h in r.get('horizons') or []:
                if ref > 0:
                    k = f"{h.get('minutes')}m"
                    hz.setdefault(k, {'width': [], 'q50': []})
                    hz[k]['width'].append((h['q90'] - h['q10']) / ref * 1e4)
                    hz[k]['q50'].append((h['q50'] / ref - 1) * 1e4)
        models[name] = {
            'status': e.get('status'), 'version': e.get('version'), 'skipped': e.get('skipped'),
            'ok': len(ok), 'n': len(res), 'abstentions': reasons,
            'elapsed_ms_p50': statistics.median([r['elapsed_ms'] for r in ok if r.get('elapsed_ms') is not None])
            if ok else None,
            'median_band_q10_q90_bps': {k: round(statistics.median(v['width']), 1) for k, v in hz.items()},
            'median_q50_move_bps': {k: round(statistics.median(v['q50']), 1) for k, v in hz.items()},
            'metrics': e.get('metrics')}
    issued = int(doc.get('issued_ms') or 0)
    return {'status': 'ok', 'basis': 'latest_real_inference_results (research unless validated by the owner)',
            'issued_ms': issued, 'age_min': (now - issued) // 60_000 if issued else None,
            'elapsed_s': doc.get('elapsed_s'), 'invalid_windows': len(doc.get('invalid_windows') or {}),
            'execution_authorized': doc.get('execution_authorized'), 'models': models}


def _fusion(now):
    from intel_reader import IntelReader
    r = IntelReader(RUN, clock=lambda: now)
    doc, why = r._load()
    ctx = r.context_of('BTCUSDT', now)
    out = {'status': ctx.get('status'), 'reason': ctx.get('reason'),
           'slot_ms': None if doc is None else doc.get('slot_ms'),
           'age_min': None if doc is None else (now - doc['slot_ms']) // 60_000,
           'symbols': None if doc is None else len(doc.get('symbols') or {}),
           'priority_top': None if doc is None else (doc.get('priority') or [])[:5],
           'integrity': why}
    if ctx.get('status') == 'ok':
        fc = ctx.get('forecasts') or {}
        out['example_BTCUSDT'] = {'radar': (ctx.get('radar') or {}).get('status'), 'regime': ctx.get('regime'),
                                  'forecasts': fc.get('status'), 'validated': sorted(fc.get('validated') or {}),
                                  'research': sorted(fc.get('research') or []) if isinstance(fc.get('research'), (list, dict)) else None,
                                  'authority': ctx.get('authority'), 'data_quality': ctx.get('data_quality')}
    return out


def _dashboard(now):
    out = {}
    for n in ('snapshot.json', 'insights.json'):
        d = _guard(_json_file, EXPORT / n, 1 << 20)            # {'payload': {...}, 'sha256': ...} (export format)
        pl = d.get('payload') if isinstance(d, dict) else None
        ok_hash = None
        if isinstance(pl, dict):
            from evx_dashboard_export import canonical             # the exporter's own canonical form
            ok_hash = hashlib.sha256(canonical(pl)).hexdigest() == d.get('sha256')
        at = pl.get('as_of_ms') if isinstance(pl, dict) else None
        out[n] = {'present': isinstance(at, int), 'sha256_ok': ok_hash,
                  'age_s': None if not isinstance(at, int) else (now - at) // 1000}
    try:
        s = socket.socket(socket.AF_UNIX)
        s.settimeout(10)
        s.connect(DASH_SOCK)
        s.sendall(b'GET / HTTP/1.0\r\nHost: localhost\r\n\r\n')
        data = b''
        while len(data) < 2 << 20:
            c = s.recv(65536)
            if not c:
                break
            data += c
        s.close()
        out['http'] = data.split(b'\r\n', 1)[0].decode('ascii', 'replace')[:40]
        out['page_bytes'] = len(data.partition(b'\r\n\r\n')[2])
    except OSError as exc:
        out['http'] = f'unreachable: {type(exc).__name__}'
    return out


def _analysis(now):
    """01/12/2026: stato dell'analisi dei mercati scritto dal runner (analysis_watch.py dello stage)."""
    try:
        import analysis_watch as aw
    except ImportError:
        return {'status': 'not_in_stage'}
    st, anomaly = aw.read_status(RUN, now_ms=now, cycle_ms=1_800_000)
    return dict(st, anomaly=anomaly)


def run(stage):
    stage = str(Path(stage))
    sys.path[:0] = [stage, stage + '/backend', stage + '/evolution-x']
    os.umask(0o077)
    now = time.time_ns() // 1_000_000
    out = {'collector': 'run', 'as_of_ms': now, 'uid': os.geteuid()}
    try:
        import evx_dashboard_snapshot as snap
        # 29/11: the exit health is judged when its heartbeat is read (no false CRITICO from a 'future' beat).
        # Compatible with a stage whose snapshot() has no clock_ms (then the previous behaviour applies).
        import inspect
        live = {'clock_ms': lambda: time.time_ns() // 1_000_000} \
            if 'clock_ms' in inspect.signature(snap.snapshot).parameters else {}
        s = snap.snapshot(RUN, now_ms=now, **live)
    except Exception as exc:
        s = {'status': 'unavailable', 'reason': type(exc).__name__}
    out['snapshot'] = s
    try:
        import evx_dashboard_insights as ins
        out['insights'] = ins.insights(RUN, now_ms=now, finance=s.get('finance'))
    except Exception as exc:
        out['insights'] = {'status': 'unavailable', 'reason': type(exc).__name__}
    out['fusion'] = _guard(_fusion, now)
    out['forecast'] = _guard(_forecast, now)
    out['dashboard'] = _guard(_dashboard, now)
    out['analisi'] = _guard(_analysis, now)
    hb = _guard(_json_file, RUN / 'exit_heartbeat.json', 65536)
    out['exit_heartbeat_age_s'] = None if not isinstance(hb, dict) or not isinstance(hb.get('ts_ms'), int) \
        else (now - hb['ts_ms']) // 1000
    return out


# ---------------------------------------------------------------------------------------- backup
def _sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def _verify(b):
    errors = []
    m = _json_file(b / 'EVX_BACKUP.json')
    if not isinstance(m, dict) or m.get('schema') != BACKUP_SCHEMA or not isinstance(m.get('files'), dict):
        return {'verified': False, 'errors': ['manifest_invalid']}, m
    extra = set(os.listdir(b)) - {'run', 'evx', 'EVX_BACKUP.json'}
    if extra:
        errors.append('unlisted_files')
    rm_path = b / 'run' / 'backup_manifest.json'
    if not rm_path.is_file() or _sha(rm_path) != m.get('run_manifest_sha256'):
        errors.append('run_manifest_mismatch')
    rm = _json_file(rm_path) if rm_path.is_file() else None
    if not isinstance(rm, dict) or rm.get('schema') != RUN_BACKUP_SCHEMA:
        errors.append('run_manifest_invalid')
        rm = {'files': {}}
    for name, h in (rm.get('files') or {}).items():
        p = b / 'run' / name
        if '/' in name or not p.is_file() or _sha(p) != h:
            errors.append(f'run_file_mismatch:{name[:40]}')
    present = set()
    if (b / 'evx').is_dir():
        for dp, dirs, names in os.walk(b / 'evx'):
            for n in dirs + names:
                if os.path.islink(os.path.join(dp, n)):
                    errors.append('symlink_in_backup')
            present |= {str(Path(dp, n).relative_to(b / 'evx')) for n in names}
    if present != set(m['files']):
        errors.append('evx_file_set_mismatch')
    for rel, h in m['files'].items():
        p = b / 'evx' / rel
        if '..' in rel.split('/') or not p.is_file() or _sha(p) != h:
            errors.append(f'evx_file_mismatch:{rel[:40]}')
    j = b / 'run' / 'journal.db'
    try:
        with sqlite3.connect(f'file:{j}?immutable=1', uri=True) as c:   # immutable: no -shm/-wal created
            n = c.execute('SELECT count(*) FROM v3_events').fetchone()[0]
            head = c.execute('SELECT event_hash FROM v3_events ORDER BY seq DESC LIMIT 1').fetchone()
        if n != m.get('journal_events') or (head[0] if head else None) != m.get('journal_head'):
            errors.append('journal_copy_mismatch')
    except sqlite3.Error:
        errors.append('journal_copy_unreadable')
    return {'verified': not errors, 'errors': errors[:20]}, m


def backup(top):
    top = Path(top)
    now = time.time_ns() // 1_000_000
    if not top.is_dir():
        return {'collector': 'backup', 'status': 'no_backup_directory', 'dir': str(top)}
    found = []
    for b in top.iterdir():
        if b.is_dir() and not b.is_symlink() and (b / 'EVX_BACKUP.json').is_file():
            m = _guard(_json_file, b / 'EVX_BACKUP.json')
            found.append((int(m.get('created_ms') or 0) if isinstance(m, dict) and 'status' not in m else 0, b))
    if not found:
        return {'collector': 'backup', 'status': 'no_backup_found', 'dir': str(top), 'count': 0}
    found.sort()
    created, latest = found[-1]
    check, m = _verify(latest)
    size = sum(f.stat().st_size for f in latest.rglob('*') if f.is_file())
    return {'collector': 'backup', 'status': 'ok', 'dir': str(top), 'count': len(found), 'latest': latest.name,
            'created_ms': created, 'age_h': round((now - created) / 3_600_000, 1) if created else None,
            'size_mb': round(size / 2**20, 1),
            'journal_events': (m or {}).get('journal_events'), 'files': len((m or {}).get('files') or {}),
            'verification': dict(check, method='read-only: manifests + SHA-256 of every file + journal copy '
                                                'count/head (full restore test is done by evx_backup at creation)'),
            'off_host_copy': 'not observable from the VPS'}


def main(argv):
    if len(argv) != 2 or argv[0] not in ('run', 'backup'):
        print(json.dumps({'status': 'refused'}))
        return 2
    out = run(argv[1]) if argv[0] == 'run' else backup(argv[1])
    sys.stdout.write(json.dumps(out, default=str, sort_keys=True) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
