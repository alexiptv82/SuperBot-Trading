"""Analisi in sola lettura delle 93 posizioni golden (Hawk #2 + Bull #1, 12-16/10/2026) contro le run successive.

Fonte: diario/analisi-run-2026-10-27/positions.csv (audit forense del 27/10, 357 posizioni complete, solo PAPER).
Uso: python3 -I diario/2026-12-02_analisi-93-golden.py
R = netto / (margine x leva x distanza dello stop proposta); solo SHORT con caratteristiche d'ingresso registrate.
Le regole confrontate qui sono ESPLORATIVE (scoperte sugli stessi dati): vanno pre-registrate e verificate fuori campione.
"""
import csv
import json
import math
import statistics as st
from pathlib import Path

SRC = Path(__file__).with_name('analisi-run-2026-10-27') / 'positions.csv'
GOLDEN = {('hawk', '2'), ('bull', '1')}


def ic(xs):
    n, m = len(xs), st.fmean(xs)
    e = 1.96 * st.stdev(xs) / math.sqrt(n) if n > 1 else 0.0
    return f'n={n:3d}  R medio {m:+.2f}  IC95 [{m - e:+.2f}; {m + e:+.2f}]  vincenti {sum(x > 0 for x in xs) / n:.0%}'


righe = list(csv.DictReader(SRC.open()))
print('Posizioni totali:', len(righe))
for nome, sel in (('golden', lambda r: (r['bot'], r['run_no']) in GOLDEN),
                  ('dopo il 16/10', lambda r: (r['bot'], r['run_no']) not in GOLDEN)):
    rs = [r for r in righe if sel(r)]
    print(f"{nome}: {len(rs)} posizioni, SHORT {sum(r['side'] == '-1' for r in rs)}, "
          f"netto {sum(float(r['net']) for r in rs):+.1f}, lordo {sum(float(r['gross']) for r in rs):+.1f}, "
          f"commissioni {sum(float(r['fees']) for r in rs):.1f}")

obs = []
for r in righe:
    f = json.loads(r['features_json'] or '{}')
    c = json.loads(r['components_json'] or '{}')
    if not f or r['side'] != '-1':
        continue
    m, lev, sl = float(r['entry_margin'] or r['margin_realized'] or 0), float(r['leverage'] or 0), f.get('dec_sl_pct')
    if not (m and lev and sl):
        continue
    obs.append({'g': 'golden' if (r['bot'], r['run_no']) in GOLDEN else 'dopo', 'R': float(r['net']) / (m * lev * sl),
                'fee_R': float(r['fees']) / (m * lev * sl), 'rottura': 'rottura minimi' in c,
                'volume': (f.get('vol_ratio') or 0) >= 1.5, 'atr': f.get('atr_pct') or 0, 'rsi': f.get('rsi1h') or 50})

print('\nCommissioni in R (mediana):', round(st.median(o['fee_R'] for o in obs), 3))
regole = (('tutte', lambda o: True),
          ('rottura dei minimi + volume >= 1,5x', lambda o: o['rottura'] and o['volume']),
          ('ATR 1h < 0,9 %', lambda o: o['atr'] < 0.009),
          ('RSI 1h < 30 (short in ipervenduto)', lambda o: o['rsi'] < 30),
          ('ATR 1h >= 0,9 % e RSI 1h >= 30', lambda o: o['atr'] >= 0.009 and o['rsi'] >= 30),
          ('tutte le altre', lambda o: not (o['atr'] >= 0.009 and o['rsi'] >= 30)))
for g in ('golden', 'dopo'):
    print(f'\n== {g}')
    for nome, cond in regole:
        xs = [o['R'] for o in obs if o['g'] == g and cond(o)]
        if len(xs) >= 3:
            print(f'  {nome:38s} {ic(xs)}')
oro = sorted((o['R'] for o in obs if o['g'] == 'golden'), reverse=True)
print('\nGolden senza le 5 migliori: R medio', round(st.fmean(oro[5:]), 2))
