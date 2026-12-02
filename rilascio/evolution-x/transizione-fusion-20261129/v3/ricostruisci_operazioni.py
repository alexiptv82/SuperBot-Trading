"""RICOSTRUZIONE IN SOLA LETTURA delle operazioni PAPER del collaudo EVX (02/12/2026).

Eseguito dal proprietario come superbot-evx-brain, script su stdin:
    runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - DAL_MS < ricostruisci_operazioni.py
SQLite in sola lettura (journal.db, intel/ghost.db); nessuna scrittura, nessuna rete, nessuna chiamata AI.

Per ogni simbolo con un evento paper_open dal DAL_MS: TUTTI gli eventi del journal di quel simbolo da 35 minuti prima
dell'apertura a 5 minuti dopo l'ultima chiusura o riduzione, con il payload integro e ordinato per seq
(brain_decision, brain_decision_snapshot_v2 con il contesto Fusion, entry_filter, ai_consultation, paper_open,
stop_move, paper_reduce, paper_close, revisioni). In piu': eventi senza simbolo nella stessa finestra (guardian_state),
operazione Ghost corrispondente e contesto Fusion corrente del simbolo. JSON su stdout. Il journal non contiene
credenziali."""
import json
import sqlite3
import sys
import time
from contextlib import closing
from pathlib import Path

DAL = int(sys.argv[1]) if len(sys.argv) > 1 else 0
RUN = Path(sys.argv[2] if len(sys.argv) > 2 else '/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
PRIMA, DOPO = 35 * 60_000, 5 * 60_000


def utc(ms):
    return time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(ms / 1000)) if isinstance(ms, (int, float)) else None


def ro(p):
    c = sqlite3.connect(Path(p).as_uri() + '?mode=ro', uri=True, timeout=5)
    c.execute('PRAGMA query_only=ON')
    return closing(c)


def simbolo(p):
    if not isinstance(p, dict):
        return None
    for k in ('symbol', 'instrument'):
        if isinstance(p.get(k), str):
            return p[k]
    for k in ('position', 'decision', 'proposal'):
        if isinstance(p.get(k), dict) and isinstance(p[k].get('symbol'), str):
            return p[k]['symbol']
    return None


with ro(RUN / 'journal.db') as c:
    righe = [(s, k, t, json.loads(p), src, eid) for s, k, t, p, src, eid in c.execute(
        "SELECT seq, kind, occurred_at_ms, payload_json, source, event_id FROM v3_events WHERE portfolio_id='brain' "
        "AND occurred_at_ms>=? ORDER BY seq", (DAL - PRIMA,))]
aperture = [(s, t, simbolo(p), eid.split('.', 1)[-1]) for s, k, t, p, _, eid in righe if k == 'paper_open' and t >= DAL]
out = {'sola_lettura': True, 'adesso': utc(time.time_ns() // 1_000_000), 'dal': utc(DAL), 'aperture': len(aperture),
       'eventi_per_tipo_nel_periodo': {}, 'operazioni': []}
for s, k, t, p, _, _e in righe:
    out['eventi_per_tipo_nel_periodo'][k] = out['eventi_per_tipo_nel_periodo'].get(k, 0) + 1
try:
    ghost = sqlite3.connect((RUN / 'intel' / 'ghost.db').as_uri() + '?mode=ro', uri=True, timeout=5)
    ghost.execute('PRAGMA query_only=ON')
except sqlite3.Error:
    ghost = None
try:
    fusion = json.loads((RUN / 'intel' / 'current.json').read_text())
except (OSError, ValueError):
    fusion = {}
def della_posizione(p, eid, sym, pid):
    return simbolo(p) == sym or (pid and (pid in eid or pid in json.dumps(p)))


for seq_open, t_open, sym, pid in aperture:
    fine = t_open
    for s, k, t, p, _, eid in righe:
        if s > seq_open and della_posizione(p, eid, sym, pid) and k in ('paper_close', 'paper_reduce', 'stop_move'):
            fine = max(fine, t)
            if k == 'paper_close':
                break
    da, a = t_open - PRIMA, fine + DOPO
    eventi = [{'seq': s, 'utc': utc(t), 'kind': k, 'source': src, 'event_id': eid, 'payload': p}
              for s, k, t, p, src, eid in righe
              if da <= t <= a and (della_posizione(p, eid, sym, pid) or (simbolo(p) is None and k in ('guardian_state',)))]
    op = {'simbolo': sym, 'position_id': pid, 'apertura_utc': utc(t_open), 'fine_utc': utc(fine),
          'chiusa': any(e['kind'] == 'paper_close' for e in eventi), 'eventi': eventi}
    if ghost is not None:
        try:
            op['ghost'] = [dict(zip(('side', 'decided', 'entry', 'stop', 'target', 'why', 'status', 'exit', 'exit_price',
                                     'r', 'net_bps', 'bars'), (r[0], utc(r[1]), *r[2:7], utc(r[7]), *r[8:]))) for r in
                           ghost.execute('SELECT side, decided_ms, entry, stop, target, why, status, exit_ms, exit_price, '
                                         'r_multiple, net_bps, bars FROM ghost_trades WHERE symbol=? AND decided_ms '
                                         'BETWEEN ? AND ?', (sym, da, a))]
        except sqlite3.Error as exc:
            op['ghost'] = {'errore': type(exc).__name__}
    sy = fusion.get('symbols', fusion).get(sym) if isinstance(fusion.get('symbols', fusion), dict) else None
    op['fusion_corrente_del_simbolo'] = sy
    out['operazioni'].append(op)
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
