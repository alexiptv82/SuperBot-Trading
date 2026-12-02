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
def num(x):
    """Confidenze e prezzi possono essere salvati come numeri o come stringhe numeriche."""
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def lato(x):
    return {1: 'LONG', -1: 'SHORT', '1': 'LONG', '-1': 'SHORT'}.get(x, str(x).upper() if x is not None else None)


GIRO = 1_800_000                                   # i giri sono a slot di 30 minuti
dec = [(t, p) for k, t, p in ev if k == 'brain_decision']
filtri = [(t, p) for k, t, p in ev if k == 'entry_filter']
cons = [(t, p) for k, t, p in ev if k == 'ai_consultation' and p.get('scope') == 'entry']
aperte = [(t, p) for k, t, p in ev if k == 'paper_open']
# Una proposta OPEN fermata (filtro V2 o Claude) genera ANCHE una brain_decision NO_TRADE con rationale
# deepseek:analysis (consult.py). Correlazione per (simbolo, giro): ogni simbolo e' analizzato al massimo una volta
# per giro. Le chiavi duplicate vengono contate e segnalate, mai sommate due volte.
prop = {}
dup = []
for fonte, t, p, side, conf, code in (
        [('filtro_V2', t, p, p.get('side'), p.get('confidence'), p.get('code')) for t, p in filtri]
        + [('claude', t, p, (p.get('deepseek') or {}).get('side'), (p.get('deepseek') or {}).get('confidence'),
            p.get('code')) for t, p in cons]
        + [('aperta', t, p, p.get('side'), None, 'opened') for t, p in aperte]):
    key = (p.get('symbol'), t // GIRO)
    if key in prop:
        dup.append([p.get('symbol'), utc(t), prop[key]['esito'], fonte])
        if fonte == 'aperta':                       # consultata e poi aperta: stessa proposta, esito finale = aperta
            prop[key]['esito'], prop[key]['codice'] = 'claude_poi_aperta', code
        continue
    prop[key] = {'t': t, 'simbolo': p.get('symbol'), 'lato': lato(side), 'conf': num(conf), 'esito': fonte,
                 'codice': code}
dec_per_chiave = defaultdict(list)
for t, p in dec:
    dec_per_chiave[(p.get('symbol'), t // GIRO)].append(p)
nat, rifiutate_come_notrade, senza_decisione = [], 0, []
for (sym, g), ps in dec_per_chiave.items():
    for p in ps:
        if p.get('kind') == 'NO_TRADE' and p.get('rationale') == 'deepseek:analysis':
            if (sym, g) in prop:
                rifiutate_come_notrade += 1
            else:
                nat.append((g * GIRO, p))
for key, v in prop.items():
    if key not in dec_per_chiave:
        senza_decisione.append([v['simbolo'], utc(v['t'])])
err = sum(1 for _, p in dec if p.get('rationale') == 'ai_unavailable')
analisi = len(dec) - err
out['riepilogo'] = {
    'decisioni_brain': len(dec), 'ai_unavailable': err, 'analisi_riuscite': analisi,
    'proposte_OPEN_uniche': len(prop), 'astensioni_native': len(nat),
    'NO_TRADE_che_erano_OPEN_rifiutate': rifiutate_come_notrade,
    'controllo_somma': analisi == len(nat) + rifiutate_come_notrade + sum(
        1 for _, p in dec if p.get('kind') != 'NO_TRADE' and p.get('rationale') != 'ai_unavailable'),
    'tasso_proposte_su_analisi': round(len(prop) / analisi, 3) if analisi else None,
    'aperture_PAPER': len(aperte),
    'chiavi_duplicate': dup, 'proposte_senza_brain_decision': senza_decisione}
vs = sorted(prop.values(), key=lambda v: v['t'])
out['proposte_OPEN'] = {
    'per_esito': dict(Counter(f"{v['esito']}:{v['codice']}" for v in vs)),
    'per_lato': dict(Counter(v['lato'] for v in vs)),
    'confidenza': st([v['conf'] for v in vs]),
    'elenco': [[utc(v['t']), v['simbolo'], v['lato'], v['conf'], v['esito'], v['codice']] for v in vs]}
out['astensioni_native'] = {
    'per_regime': dict(Counter(str(p.get('regime')) for _, p in nat)),
    'per_simbolo': dict(Counter(p.get('symbol') for _, p in nat).most_common()),
    'per_giro': {g: n for g, n in sorted(Counter(utc(t) for t, _ in nat).items())}}
out['filtri_V2'] = {
    'per_codice': dict(Counter(p.get('code') for _, p in filtri)),
    'confidenze_sotto_soglia_0_56': [num(p.get('confidence')) for _, p in filtri
                                     if p.get('code') == 'confidence_below_floor'],
    'stop_bp': st([abs(num(p['price']) - num(p['stop_price'])) / num(p['price']) * 1e4 for _, p in filtri
                   if num(p.get('price')) and num(p.get('stop_price')) is not None])}
out['consulenze_claude'] = {'per_codice': dict(Counter(p.get('code') for _, p in cons)),
                            'verdetti': dict(Counter(str((p.get('claude') or {}).get('verdict')) for _, p in cons)),
                            'confidenza_claude': st([num((p.get('claude') or {}).get('confidence')) for _, p in cons])}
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
        'R_concluse': st([num(r[10]) for r in chiuse]), 'net_bp_concluse': st([num(r[11]) for r in chiuse]),
        'vincenti': sum(1 for r in chiuse if (num(r[11]) or 0) > 0), 'perdenti': sum(1 for r in chiuse if (num(r[11]) or 0) <= 0),
        'stop_bp': st([abs(num(r[3]) - num(r[4])) / num(r[3]) * 1e4 for r in tr if num(r[3]) and num(r[4]) is not None]),
        'elenco': [[r[0], lato(r[1]), utc(r[2]), r[6], r[7], r[10], r[11], r[12]] for r in tr]}
    per = defaultdict(list)
    for s, t, mv, lab in nt:
        per[str(lab)].append(num(mv))
    out['ghost_astensioni_30m'] = {
        'nota': 'etichetta = movimento oltre 16 bp dopo 30 minuti; NON e\' un\'operazione con stop e target',
        'per_etichetta': {k: dict(st([abs(x) for x in v if x is not None]), n=len(v)) for k, v in per.items()}}
except (sqlite3.Error, OSError) as exc:
    out['ghost_operazioni'] = {'errore': type(exc).__name__}
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
