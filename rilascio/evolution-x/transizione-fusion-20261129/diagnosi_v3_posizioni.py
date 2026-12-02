"""DIAGNOSI IN SOLA LETTURA (02/12/2026): regole d'uscita delle posizioni V3 aperte e stato delle uscite/observer.

Eseguito dal proprietario come superbot-evx-brain, script su stdin:
    runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - DAL_MS < diagnosi_v3_posizioni.py
SQLite in sola lettura; nessuna scrittura, nessuna rete, nessuna AI. JSON su stdout, senza credenziali.

Per ogni posizione aperta (o chiusa dal DAL_MS): fotografia delle regole con cui e' nata (versione, take profit in R e in
prezzo, presa parziale, pareggio, trailing), stop iniziale e spostamenti, riduzioni, chiusura, scheda V3 (v3_entry).
In piu': battito attuale del servizio delle uscite, stato del registro avvisi dell'observer, ultimo stato del Guardian.
"""
from decimal import Decimal
import json
import sqlite3
import sys
import time
from contextlib import closing
from pathlib import Path

DAL = int(sys.argv[1]) if len(sys.argv) > 1 else 0
RUN = Path(sys.argv[2] if len(sys.argv) > 2 else '/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
OBS = Path('/var/lib/superbot-evx-observer/exit-alert-state.json')


def utc(ms):
    return time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(ms / 1000)) if isinstance(ms, (int, float)) else None


def jload(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError) as exc:
        return {'errore': type(exc).__name__}


with closing(sqlite3.connect((RUN / 'journal.db').as_uri() + '?mode=ro', uri=True, timeout=5)) as c:
    c.execute('PRAGMA query_only=ON')
    rows = [(s, k, t, json.loads(p)) for s, k, t, p in c.execute(
        "SELECT seq, kind, occurred_at_ms, payload_json FROM v3_events WHERE portfolio_id='brain' AND kind IN "
        "('paper_open','paper_add','paper_reduce','paper_close','stop_move','v3_entry','guardian_state',"
        "'strategy_switch') AND occurred_at_ms>=? ORDER BY seq", (DAL,))]
base = jload(RUN / 'runner_config.json')
pos = {}
for s, k, t, p in rows:
    pid = p.get('position_id')
    if k == 'paper_open':
        snap = p.get('strategy') if isinstance(p.get('strategy'), dict) else None
        ep = (snap or {}).get('exit_policy') or base.get('exit_policy') or {}
        part = (snap or {}).get('partial_take_profit') or ((base.get('brain_unico') or {}).get('partial_take_profit'))
        fill, stop, side = Decimal(str(p['fill_price'])), Decimal(str(p['stop_price'])), int(p['side'])
        risk = abs(fill - stop)
        tp_r = Decimal(str(ep.get('take_profit_r')))
        pos[pid] = {'simbolo': p.get('symbol'), 'lato': 'LONG' if side == 1 else 'SHORT', 'apertura_utc': utc(t),
                    'versione_regole': (snap or {}).get('version') or 'BASE (nessuna fotografia)',
                    'setup_v3': ((snap or {}).get('v3') or {}).get('setup'),
                    'ingresso': str(fill), 'stop_iniziale': str(stop), 'quantita': p.get('quantity'),
                    'leva': p.get('leverage'), 'margine': p.get('margin_used'),
                    'take_profit_r': str(tp_r), 'take_profit_prezzo': str(fill + side * tp_r * risk),
                    'parziale': part, 'pareggio_da_r': ep.get('be_at_r'),
                    'trailing': {'da_r': ep.get('trail_at_r'), 'distanza_r': ep.get('trail_dist_r')},
                    'regole_uscita_complete': ep, 'eventi': []}
    elif pid in pos:
        pos[pid]['eventi'].append({'utc': utc(t), 'kind': k, **{x: p.get(x) for x in (
            'quantity', 'remaining_quantity', 'stop_price', 'exit_price', 'reason', 'realized_pnl', 'net_pnl')
            if p.get(x) is not None}})
v3 = [{'utc': utc(t), **{x: p.get(x) for x in ('symbol', 'side', 'confidence', 'code', 'risk_scale', 'stop_proposed',
                                               'stop_final', 'card', 'exposure', 'to_risk_manager')}}
      for s, k, t, p in rows if k == 'v3_entry']
guardian = next(({'utc': utc(t), **p} for s, k, t, p in reversed(rows) if k == 'guardian_state'), None)
print(json.dumps({'sola_lettura': True, 'adesso_utc': utc(time.time_ns() // 1_000_000), 'dal_utc': utc(DAL),
                  'take_profit_base_della_run': (base.get('exit_policy') or {}).get('take_profit_r'),
                  'posizioni': pos, 'v3_entry': v3, 'ultimo_guardian': guardian,
                  'battito_uscite': jload(RUN / 'exit_heartbeat.json'),
                  'registro_avvisi_observer': jload(OBS)}, ensure_ascii=False, indent=1, default=str))
