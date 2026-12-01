"""STATISTICHE IN SOLA LETTURA del collaudo PAPER EVX (01/12/2026): proposte OPEN, astensioni native di DeepSeek,
filtri V2, consulenze Claude, operazioni Ghost concluse.

Eseguito dal proprietario come superbot-evx-brain, script su stdin:
    runuser -u superbot-evx-brain -- /opt/superbot-evx-venv/bin/python -I - DAL_MS < statistiche_collaudo.py
SQLite in sola lettura (journal, intel/ghost.db); nessuna scrittura, nessuna rete, nessuna chiamata AI. JSON su stdout.
Ghost: operazioni simulate con stop, target 3,5 R, massimo 24 h e costo di andata e ritorno (16 bp), SENZA trailing ne'
presa parziale: e' un confronto separato dal capitale, non un risultato PAPER."""
import json
import sqlite3
import statistics
import sys
import time
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

DAL = int(sys.argv[1]) if len(sys.argv) > 1 else 0
RUN = Path(sys.argv[2] if len(sys.argv) > 2 else '/opt/superbot-evolution-x/runs/brain-v3-evx-p1')
NOW = time.time_ns() // 1_000_000


def utc(ms):
    return time.strftime('%m-%d %H:%M', time.gmtime(ms / 1000)) if isinstance(ms, (int, float)) else None


def ro(p):
    c = sqlite3.connect(Path(p).as_uri() + '?mode=ro', uri=True, timeout=5)
    c.execute('PRAGMA query_only=ON')
    return closing(c)


def st(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    if not xs:
        return {'n': 0}
    return {'n': len(xs), 'media': round(statistics.fmean(xs), 2), 'mediana': round(statistics.median(xs), 2),
            'min': round(min(xs), 2), 'max': round(max(xs), 2)}


out = {'sola_lettura': True, 'adesso': utc(NOW), 'dal': utc(DAL)}
with ro(RUN / 'journal.db') as c:
    ev = [(k, t, json.loads(p)) for k, t, p in c.execute(
        "SELECT kind, occurred_at_ms, payload_json FROM v3_events WHERE portfolio_id='brain' AND occurred_at_ms>=? "
        "ORDER BY seq", (DAL,))]
dec = [(t, p) for k, t, p in ev if k == 'brain_decision']
filtri = [(t, p) for k, t, p in ev if k == 'entry_filter']
cons = [(t, p) for k, t, p in ev if k == 'ai_consultation' and p.get('scope') == 'entry']
aperte = [(t, p) for k, t, p in ev if k == 'paper_open']
# proposte OPEN di DeepSeek = filtrate + consultate (+ aperte senza consulenza)
prop = [('filtro', t, p.get('symbol'), p.get('side'), p.get('confidence'), p.get('code')) for t, p in filtri]
prop += [('claude', t, p.get('symbol'), (p.get('deepseek') or {}).get('side'), (p.get('deepseek') or {}).get('confidence'),
          p.get('code')) for t, p in cons]
consultate = {(p.get('symbol'), t) for t, p in cons}
prop += [('aperta_senza_consulenza', t, p.get('symbol'), p.get('side'), None, 'opened') for t, p in aperte
         if not any(s == p.get('symbol') and abs(tt - t) < 120_000 for s, tt in consultate)]
nat = [(t, p) for t, p in dec if p.get('kind') == 'NO_TRADE' and p.get('rationale') == 'deepseek:analysis']
analisi = [(t, p) for t, p in dec if p.get('rationale') != 'ai_unavailable']
out['riepilogo'] = {
    'decisioni': len(dec), 'analisi_riuscite': len(analisi), 'ai_unavailable': len(dec) - len(analisi),
    'proposte_OPEN': len(prop), 'astensioni_native': len(nat),
    'tasso_proposte_su_analisi': round(len(prop) / len(analisi), 3) if analisi else None,
    'aperture_PAPER': len(aperte)}
out['proposte_OPEN'] = {
    'per_esito': dict(Counter(f'{x[0]}:{x[5]}' for x in prop)),
    'per_lato': dict(Counter({1: 'LONG', -1: 'SHORT'}.get(x[3], str(x[3])) for x in prop)),
    'confidenza': st([x[4] for x in prop]),
    'elenco': [[utc(x[1]), x[2], {1: 'LONG', -1: 'SHORT'}.get(x[3], x[3]), x[4], x[0], x[5]] for x in prop]}
out['astensioni_native'] = {
    'per_regime': dict(Counter(str(p.get('regime')) for _, p in nat)),
    'per_simbolo': dict(Counter(p.get('symbol') for _, p in nat).most_common()),
    'per_giro': {g: n for g, n in sorted(Counter(utc(t // 1_800_000 * 1_800_000) for t, _ in nat).items())}}
out['filtri_V2'] = {'per_codice': dict(Counter(p.get('code') for _, p in filtri)),
                    'confidenza_vs_soglia_0_56': [p.get('confidence') for _, p in filtri if p.get('code') == 'confidence_below_floor'],
                    'stop_bp': st([abs(float(p['price']) - float(p['stop_price'])) / float(p['price']) * 1e4
                                   for _, p in filtri if p.get('price') and p.get('stop_price')])}
out['consulenze_claude'] = {'per_codice': dict(Counter(p.get('code') for _, p in cons)),
                            'verdetti': dict(Counter(str((p.get('claude') or {}).get('verdict')) for _, p in cons))}
# ------------------------------------------------------------------ Ghost
g = RUN / 'intel' / 'ghost.db'
try:
    with ro(g) as c:
        tr = c.execute('SELECT symbol, side, decided_ms, entry, stop, target, why, status, exit_ms, exit_price, r_multiple, '
                       'net_bps, bars FROM ghost_trades WHERE decided_ms>=? ORDER BY decided_ms', (DAL,)).fetchall()
        nt = c.execute('SELECT symbol, decided_ms, move_bps, label FROM no_trades WHERE decided_ms>=?', (DAL,)).fetchall()
    chiuse = [r for r in tr if r[8] is not None]
    out['ghost_operazioni'] = {
        'totali': len(tr), 'concluse': len(chiuse), 'aperte': len(tr) - len(chiuse),
        'per_motivo_esito': dict(Counter(f'{r[6]}:{r[7]}' for r in tr)),
        'R_concluse': st([r[10] for r in chiuse]), 'net_bp_concluse': st([r[11] for r in chiuse]),
        'vincenti': sum(1 for r in chiuse if (r[11] or 0) > 0), 'perdenti': sum(1 for r in chiuse if (r[11] or 0) <= 0),
        'stop_bp': st([abs(r[3] - r[4]) / r[3] * 1e4 for r in tr if r[3] and r[4]]),
        'elenco': [[r[0], {1: 'LONG', -1: 'SHORT'}.get(r[1], r[1]), utc(r[2]), r[6], r[7], r[10], r[11], r[12]] for r in tr]}
    per = defaultdict(list)
    for s, t, mv, lab in nt:
        per[str(lab)].append(mv)
    out['ghost_astensioni_30m'] = {
        'nota': 'etichetta = movimento oltre 16 bp dopo 30 minuti; NON e\' un\'operazione con stop e target',
        'per_etichetta': {k: dict(st([abs(x) for x in v if x is not None]), n=len(v)) for k, v in per.items()}}
except (sqlite3.Error, OSError) as exc:
    out['ghost_operazioni'] = {'errore': type(exc).__name__}
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
