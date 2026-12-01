"""SOLA LETTURA (01/12/2026): decisioni AI effettive del collaudo PAPER EVX dopo la ripartenza.

Eseguito dal proprietario come superbot-evx-brain (lo script arriva su stdin: nessun file della run toccato):
    runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - [ORE] < verifica_ciclo.py
Legge il journal della run in sola lettura (SQLite mode=ro, query_only) e analysis_health.json / heartbeat.json.
Stampa: Credit Guardian (prenotazioni aperte, esiti, addebiti; sola lettura), decisioni ``brain_decision`` delle ultime ORE (default 3) con tipo (OPEN / NO_TRADE...), stato, motivo e
fonti; conteggi; eventi della run per tipo; ultimo giro del runner secondo la sorveglianza dell'analisi.
Nessuna chiave, nessuna rete, nessuna scrittura."""
import json
import sqlite3
import sys
import time
from collections import Counter
from contextlib import closing
from pathlib import Path

RUN = Path(sys.argv[2] if len(sys.argv) > 2 else '/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
ORE = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0


def utc(ms):
    return time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(ms / 1000)) if isinstance(ms, int) else None


def leggi_json(nome):
    try:
        p = RUN / nome
        if p.is_symlink() or p.stat().st_size > 1 << 20:
            return {'status': 'non_leggibile'}
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return {'status': 'assente'}


now = time.time_ns() // 1_000_000
dal = now - int(ORE * 3_600_000)
with closing(sqlite3.connect((RUN / 'journal.db').as_uri() + '?mode=ro', uri=True, timeout=5)) as c:
    c.execute('PRAGMA query_only=ON')
    righe = c.execute("SELECT kind, occurred_at_ms, payload_json FROM v3_events WHERE portfolio_id='brain' "
                      "AND occurred_at_ms>=? ORDER BY seq", (dal,)).fetchall()
eventi = Counter(k for k, _, _ in righe)
decisioni = []
for k, t, pj in righe:
    if k != 'brain_decision':
        continue
    try:
        p = json.loads(pj)
    except ValueError:
        continue
    decisioni.append({'utc': utc(t), 'simbolo': p.get('symbol'), 'tipo': p.get('kind'), 'stato': p.get('status'),
                      'motivo': str(p.get('rationale') or '')[:100], 'regime': p.get('regime'),
                      'fonti': [str(s)[:40] for s in (p.get('sources') or [])][:4],
                      'rischio': p.get('risk_reason'), 'strategia': p.get('strategy_id')})
guardiano = {}
for db in sorted((RUN / 'ai-credit').glob('*/credit-shadow.db')):         # Credit Guardian, SQLite in sola lettura
    with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True, timeout=5)) as c:
        c.execute('PRAGMA query_only=ON')
        for prov, n, aperte, tot, oggi, bloccate in c.execute(
                "SELECT r.provider, count(*), sum(o.id IS NULL), sum(coalesce(o.charge,0)), "
                "sum(CASE WHEN o.at_ms>=? THEN coalesce(o.charge,0) ELSE 0 END), sum(o.blocked IS NOT NULL) "
                "FROM reservations r LEFT JOIN outcomes o ON o.id=r.id GROUP BY r.provider", (now // 86_400_000 * 86_400_000,)):
            esiti = dict(c.execute("SELECT o.kind, count(*) FROM reservations r JOIN outcomes o ON o.id=r.id "
                                   "WHERE r.provider=? GROUP BY o.kind", (prov,)).fetchall())
            guardiano[prov] = {'prenotazioni': n, 'prenotazioni_aperte': aperte, 'bloccate': bloccate,
                               'addebito_totale_usd': tot / 1e6, 'addebito_oggi_utc_usd': oggi / 1e6, 'esiti': esiti}
salute = leggi_json('analysis_health.json')
battito = leggi_json('heartbeat.json')
print(json.dumps({
    'sola_lettura': True, 'adesso_utc': utc(now), 'finestra_ore': ORE,
    'decisioni_totali': len(decisioni),
    'per_tipo_e_stato': dict(Counter(f"{d['tipo']}/{d['stato']}" for d in decisioni)),
    'simboli_decisi': sorted({d['simbolo'] for d in decisioni if d['simbolo']}),
    'decisioni': decisioni[-40:],
    'eventi_per_tipo': dict(eventi),
    'credit_guardian': guardiano or {'status': 'nessun registro trovato'},
    'analisi': {k: salute.get(k) for k in ('status', 'last_cycle_ms', 'last_analysed', 'last_reasons', 'cycles',
                                            'alerts_sent', 'alert_failures') if isinstance(salute, dict)},
    'ultimo_giro_utc': utc(salute.get('last_cycle_ms')) if isinstance(salute, dict) else None,
    'runner': {k: battito.get(k) for k in ('state', 'cycle', 'last_error', 'exit_mode') if isinstance(battito, dict)},
    'battito_utc': utc(battito.get('ts_ms')) if isinstance(battito, dict) else None,
}, ensure_ascii=False, indent=1))
