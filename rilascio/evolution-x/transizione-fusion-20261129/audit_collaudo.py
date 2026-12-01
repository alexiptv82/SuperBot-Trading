"""AUDIT OPERATIVO IN SOLA LETTURA del collaudo PAPER EVX (01/12/2026).

Eseguito dal proprietario come superbot-evx-brain, con lo script su stdin (nessun file della run toccato):
    runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - DAL_MS < audit_collaudo.py
Legge SOLO: journal (SQLite mode=ro, query_only), registro di spesa e Credit Guardian (mode=ro), file JSON della run e
dell'intel (current.json, status.json, Ghost), stato dell'observer. Nessuna chiave, nessuna rete, nessuna scrittura,
nessuna chiamata AI. Stampa un documento JSON.

Contenuto: decisioni DeepSeek per simbolo e per giro, filtri d'ingresso, consulenze Claude, revisioni, aperture e
chiusure, stato del Guardian, ogni chiamata AI (prenotazione ed esito) abbinata alla decisione per classificare gli
``ai_unavailable`` (rifiutata prima / trasporto / risposta non valida), copertura dei 27 mercati, componenti Fusion,
Forecast, Radar, Router, Discovery, Ghost, dimensioni dei dati."""
import json
import os
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

DAL = int(sys.argv[1]) if len(sys.argv) > 1 else 0
RUN = Path(sys.argv[2] if len(sys.argv) > 2 else '/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
OSS = Path(sys.argv[3] if len(sys.argv) > 3 else '/var/lib/superbot-evx-observer')
NOW = time.time_ns() // 1_000_000
UNIVERSO = tuple(s + 'USDT' for s in 'BTC ETH XRP BNB SOL DOGE TRX ADA HYPE LINK SUI AVAX XLM BCH HBAR LTC SHIB DOT UNI '
                 'AAVE NEAR PEPE APT ICP ETC XAU XAG'.split())


def utc(ms):
    return time.strftime('%m-%d %H:%M:%S', time.gmtime(ms / 1000)) if isinstance(ms, (int, float)) else None


def ro(path):
    c = sqlite3.connect(Path(path).as_uri() + '?mode=ro', uri=True, timeout=5)
    c.execute('PRAGMA query_only=ON')
    return closing(c)


def jfile(p, limite=8 << 20):
    try:
        p = Path(p)
        if p.is_symlink() or p.stat().st_size > limite:
            return {'status': 'non_leggibile'}
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return {'status': 'assente'}


def corto(v, n=300):
    s = json.dumps(v, default=str, sort_keys=True)
    return v if len(s) <= n else s[:n] + '...'


out = {'sola_lettura': True, 'adesso': utc(NOW), 'dal': utc(DAL)}
# ------------------------------------------------------------------ journal
with ro(RUN / 'journal.db') as c:
    righe = c.execute("SELECT kind, occurred_at_ms, payload_json FROM v3_events WHERE portfolio_id='brain' "
                      "AND occurred_at_ms>=? ORDER BY seq", (DAL,)).fetchall()
ev = [(k, t, json.loads(p)) for k, t, p in righe]
out['eventi_per_tipo'] = dict(Counter(k for k, _, _ in ev))
dec = [(t, p) for k, t, p in ev if k == 'brain_decision']
out['decisioni'] = {
    'totale': len(dec),
    'per_tipo_stato_motivo': dict(Counter(f"{p.get('kind')}/{p.get('status')}/{p.get('rationale')}" for _, p in dec)),
    'per_fonte': dict(Counter('+'.join(p.get('sources') or []) for _, p in dec)),
    'per_regime': dict(Counter(str(p.get('regime')) for _, p in dec)),
    'rischio': dict(Counter(str(p.get('risk_reason')) for _, p in dec if p.get('risk_reason'))),
    'elenco': [[utc(t), p.get('symbol'), p.get('kind'), p.get('status'), p.get('rationale'), p.get('regime'),
                p.get('sources')] for t, p in dec][-150:]}
# per giro (intervallo di 30 minuti) e per simbolo
giri = defaultdict(Counter)
for t, p in dec:
    giri[utc(t // 1_800_000 * 1_800_000)][f"{p.get('kind')}:{p.get('rationale')}"] += 1
out['decisioni_per_giro'] = {g: dict(v) for g, v in sorted(giri.items())}
per_sim = {s: Counter() for s in UNIVERSO}
ultima = {}
for t, p in dec:
    s = p.get('symbol')
    if s in per_sim:
        per_sim[s][p.get('rationale') or '?'] += 1
        ultima[s] = utc(t)
out['copertura_27_mercati'] = {s: {'decisioni': dict(v), 'ultima': ultima.get(s)} for s, v in per_sim.items()}
out['mai_analizzati'] = [s for s, v in per_sim.items() if not v]
out['filtri_ingresso'] = [[utc(t), p.get('symbol'), p.get('side'), p.get('confidence'), p.get('code'), p.get('price'),
                           p.get('stop_price')] for k, t, p in ev if k == 'entry_filter']
out['consulenze'] = [[utc(t), p.get('scope'), p.get('symbol'), p.get('regime'), corto(p.get('deepseek'), 200),
                      corto(p.get('triggers'), 120), corto(p.get('claude'), 400), corto(p.get('final'), 150), p.get('code')]
                     for k, t, p in ev if k == 'ai_consultation']
out['revisioni_posizioni'] = [[utc(t), corto(p, 300)] for k, t, p in ev if k == 'position_review'][-40:]
out['aperture_chiusure'] = [[utc(t), k, corto(p, 400)] for k, t, p in ev
                            if k in ('paper_open', 'paper_close', 'paper_reduce', 'paper_add', 'stop_move')]
gs = [(t, p) for k, t, p in ev if k == 'guardian_state']
out['guardian'] = {'eventi': len(gs), 'stati': dict(Counter(str(p.get('state') or p.get('mode')) for _, p in gs)),
                   'ultimo': corto(gs[-1][1], 600) if gs else None}
snap = [p for k, _, p in ev if k == 'brain_decision_snapshot_v2']
out['snapshot_v2'] = {'totale': len(snap),
                      'azione_motivo': dict(Counter(f"{p.get('action')}/{p.get('reason_code')}" for p in snap)),
                      'feature_source': dict(Counter(str(p.get('feature_source')) for p in snap)),
                      'con_tesi': sum(1 for p in snap if p.get('thesis')), 'con_anti_rientro': sum(1 for p in snap if p.get('anti_reentry')),
                      'esempio': corto(snap[-1], 1500) if snap else None}
altri = Counter(k for k, _, _ in ev) - Counter({'brain_decision': 1 << 30, 'brain_decision_snapshot_v2': 1 << 30})
out['altri_eventi_esempi'] = {k: corto(next(p for kk, _, p in reversed(ev) if kk == k), 500) for k in altri if altri[k] > 0}
# ------------------------------------------------------------------ chiamate AI: Credit Guardian e registro di spesa
chiamate = []
for db in sorted((RUN / 'ai-credit').glob('*/credit-shadow.db')):
    with ro(db) as c:
        chiamate += c.execute('SELECT r.provider, r.at_ms, r.ceiling, o.at_ms, o.kind, o.charge, o.blocked FROM reservations r '
                              'LEFT JOIN outcomes o ON o.id=r.id WHERE r.at_ms>=? ORDER BY r.at_ms', (DAL,)).fetchall()
out['credit_guardian'] = {
    'chiamate': len(chiamate), 'per_fornitore_esito': dict(Counter(f'{p}:{k}' for p, _, _, _, k, _, _ in chiamate)),
    'aperte': sum(1 for x in chiamate if x[4] is None), 'bloccate': sum(1 for x in chiamate if x[6]),
    'addebito_usd': {p: sum((x[5] or 0) for x in chiamate if x[0] == p) / 1e6 for p in {x[0] for x in chiamate}},
    'durata_s': {p: sorted(round((x[3] - x[1]) / 1000, 1) for x in chiamate if x[0] == p and x[3]) for p in {x[0] for x in chiamate}}}
try:
    with ro(RUN / 'budget.db') as c:
        sp = c.execute('SELECT occurred_at, provider, units, metadata FROM spend_events').fetchall()
    out['registro_spesa'] = {'totale_usd': {p: sum(u for _, pp, u, _ in sp if pp == p and type(u) is int) / 1e6
                                            for p in {r[1] for r in sp}},
                             'per_base': dict(Counter(f"{r[1]}:{json.loads(r[3] or '{}').get('basis')}" for r in sp)),
                             'voci': len(sp)}
except (sqlite3.Error, OSError, ValueError) as exc:
    out['registro_spesa'] = {'errore': type(exc).__name__}
# ogni decisione DeepSeek con la chiamata che la segue (le analisi di un giro sono sequenziali)
ds = [x for x in chiamate if x[0] == 'deepseek']
abb = []
for i, (t, p) in enumerate(dec):
    fine = dec[i + 1][0] if i + 1 < len(dec) else NOW
    cand = [x for x in ds if t - 2_000 <= x[1] < fine]
    esito = 'nessuna_chiamata' if not cand else (cand[0][4] or 'aperta')
    abb.append({'utc': utc(t), 'simbolo': p.get('symbol'), 'decisione': f"{p.get('kind')}/{p.get('rationale')}",
                'chiamata': esito, 'durata_s': round((cand[0][3] - cand[0][1]) / 1000, 1) if cand and cand[0][3] else None})
out['ai_unavailable'] = {
    'regola': {'nessuna_chiamata': 'rifiutata PRIMA della chiamata (budget/autorizzazione/dati di mercato)',
               'estimate': 'chiamata partita, eccezione nel trasporto (timeout, rete, HTTP non 200)',
               'usage': 'il fornitore ha risposto con uso misurato: risposta non valida (parsing/schema)',
               'aperta': 'chiamata interrotta senza esito (processo fermato durante la chiamata)'},
    'casi': [a for a in abb if 'ai_unavailable' in a['decisione']],
    'per_classe': dict(Counter(a['chiamata'] for a in abb if 'ai_unavailable' in a['decisione'])),
    'durate_riuscite_s': sorted(a['durata_s'] for a in abb if a['durata_s'] is not None and 'ai_unavailable' not in a['decisione'])}
# ------------------------------------------------------------------ file della run
for nome in ('analysis_health.json', 'heartbeat.json', 'exit_heartbeat.json', 'daily_loss.json', 'mandate.json'):
    out[nome] = corto(jfile(RUN / nome), 1200)
# ------------------------------------------------------------------ intel: Fusion, Forecast, Radar, Router, Discovery, Ghost
cur = jfile(RUN / 'intel' / 'current.json')
if isinstance(cur.get('symbols'), dict):
    sy = cur['symbols']
    def campo(v, *ks):
        for k in ks:
            v = v.get(k) if isinstance(v, dict) else None
        return v
    out['fusion_current'] = {
        'pubblicato': utc(cur.get('published_ms')), 'slot': utc(cur.get('slot_ms')), 'priorita': cur.get('priority'),
        'router_plan': corto(cur.get('router_plan'), 400), 'forecast_issued': utc(cur.get('forecast_issued_ms')),
        'stati_per_campo': {k: dict(Counter(str(campo(v, k) if not isinstance(campo(v, k), dict) else
                                                  campo(v, k).get('status', 'dict')) for v in sy.values()))
                            for k in ('status', 'forecasts', 'radar', 'memory', 'ghost', 'window', 'data_quality')},
        'BTCUSDT': corto(sy.get('BTCUSDT'), 3000), 'XAUUSDT': corto(sy.get('XAUUSDT'), 1500)}
else:
    out['fusion_current'] = corto(cur, 400)
st = jfile(RUN / 'intel' / 'status.json')
out['intel_status'] = {k: corto(st.get(k), 2500) for k in ('slot_ms', 'published_ms', 'radar', 'windows', 'forecast',
                                                          'ghost', 'shadow', 'router_replay', 'memory') if isinstance(st, dict)}
gp = RUN / 'intel' / 'ghost' / 'proposals.jsonl'
try:
    gl = [json.loads(l) for l in gp.read_text().splitlines()[-3000:] if l.strip()]
    out['ghost_proposte'] = {'righe': len(gl), 'ultime': [corto(x, 300) for x in gl[-8:]],
                             'per_campo': {k: dict(Counter(str(x.get(k)) for x in gl)) for k in ('kind', 'side', 'source', 'status')}}
except (OSError, ValueError) as exc:
    out['ghost_proposte'] = {'errore': type(exc).__name__}
# ------------------------------------------------------------------ observer (E8): stato degli avvisi
oss = {}
try:
    for f in sorted(OSS.iterdir()):
        if f.is_file() and f.stat().st_size < 1 << 20 and not any(x in f.name.lower() for x in ('token', 'cred', 'key')):
            oss[f.name] = corto(jfile(f), 800)
except OSError as exc:
    oss = {'errore': type(exc).__name__}
out['observer'] = oss
# ------------------------------------------------------------------ dimensioni dei dati della run
dim = {}
for base in (RUN, RUN / 'intel'):
    try:
        for f in base.iterdir():
            tot = n = 0
            for d, _, fs in os.walk(f) if f.is_dir() else [(str(f.parent), [], [f.name])]:
                for x in fs:
                    try:
                        tot += os.lstat(os.path.join(d, x)).st_size
                        n += 1
                    except OSError:
                        pass
            dim[str(f.relative_to(RUN))] = [round(tot / 1048576, 2), n]
    except OSError:
        pass
out['dimensioni_mib_file'] = dict(sorted(dim.items(), key=lambda x: -x[1][0])[:40])
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
