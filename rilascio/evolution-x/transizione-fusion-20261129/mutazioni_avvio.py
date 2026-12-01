"""Mutazioni della soluzione definitiva dell'avvio: runner impegnato/bloccato/riavviato, spesa conservata."""
import subprocess, sys
from pathlib import Path
SP = Path(sys.argv[1]); PY = sys.argv[2]; TM = SP / 'trans-mut-avvio'; T = TM / 'transizione.py'
K = ['test_transizione.py', '-k', 'ripartenza or riparti or fine_del_collaudo or quote_con_spesa or systemd_vero or fine_collaudo']
CASI = [
    ("    silenzio = _ora_ms(host) - max(u['ping_ms'] or 0, t_ms)", "    silenzio = _ora_ms(host) - t_ms"),
    ("SILENZIO_BLOCCATO_S = 240", "SILENZIO_BLOCCATO_S = 10 ** 6"),
    ("    if u['MainPID'] != pid0:\n        return 'riavviato', u", "    if False:\n        return 'riavviato', u"),
    ("        if esito != 'impegnato':\n            return esito, info", "        if True:\n            return esito, info"),
    ("        if esito_giro != 'concluso' or info.get('state') != 'running':", "        if esito_giro not in ('concluso', 'impegnato'):"),
    ("    if b.get('ts_ms', -1) >= t_ms and b.get('state') in stati_fine:", "    if b.get('state') in stati_fine:"),
    ("        da_togliere = (tot - di_oggi) + max(Decimal(0), di_oggi - q_oggi)", "        da_togliere = max(Decimal(0), di_oggi - q_oggi)"),
    ("            if g == oggi or resto <= 0:\n                continue", "            if resto <= 0:\n                continue"),
    ("    if GIORNO_MS - _ora_ms(host) % GIORNO_MS < 30 * 60_000:", "    if False:"),
    ("            or sum(v['oggi'] for v in per.values()) != oggi_usd or any(v['oggi'] > v['totale'] for v in per.values())):",
     "            or any(v['oggi'] > v['totale'] for v in per.values())):"),
    ("    if precedente and not pbs:", "    if False:"),
    ("            'ping_ms': int(ping[1:]) * 1000 if re.fullmatch(r'@[0-9]{1,12}', ping) else None}",
     "            'ping_ms': int(ping[1:]) if re.fullmatch(r'@[0-9]{1,12}', ping) else None}"),
    ("    if u['ActiveState'] != 'active' or u['MainPID'] in (None, '', '0'):\n        return 'fermo', u",
     "    if False:\n        return 'fermo', u"),
]
import os
if os.environ.get('SOLO'):
    CASI = [CASI[9], CASI[12]]
ok = []
src0 = T.read_text()
for old, new in CASI:
    assert src0.count(old) == 1, old[:70]
    T.write_text(src0.replace(old, new))
    try:
        r = subprocess.run([PY, '-m', 'pytest', '-q', '-x', '-p', 'no:cacheprovider', *K], cwd=TM, capture_output=True, text=True,
                           env={'PATH': '/usr/bin:/bin', 'PYTHONDONTWRITEBYTECODE': '1'}, timeout=900)
        k = r.returncode != 0; why = (r.stdout.strip().splitlines() or [''])[-1][:80]
        if 'SyntaxError' in r.stdout or ('error' in why and 'failed' not in why):
            k, why = False, 'ERRORE (mutazione non valida): ' + why
    finally:
        T.write_text(src0)
    ok.append(k); print(('UCCISA ' if k else 'SOPRAVVISSUTA ') + old.strip().splitlines()[0][:70] + ' | ' + why, flush=True)
print(f'mutazioni uccise {sum(ok)}/{len(ok)}')
