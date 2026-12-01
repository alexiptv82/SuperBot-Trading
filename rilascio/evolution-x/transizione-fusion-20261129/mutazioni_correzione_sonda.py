"""Mutazioni della correzione della sonda (finestra del runner, ripartenza, timer fermati, messaggio)."""
import subprocess, sys
from pathlib import Path
SP = Path(sys.argv[1]); PY = sys.argv[2]; TM = SP / 'trans-mut-sonda'; T = TM / 'transizione.py'
K = ['test_transizione.py', '-k', 'pipeline or riparti or sonda or fine_del_collaudo or finestra']
CASI = [
    ("    if FINESTRA_SONDA_MS[0] <= nel <= CICLO_RUNNER_MS - FINESTRA_SONDA_MS[1]:\n        return 0",
     "    if True:\n        return 0"),
    ("FINESTRA_SONDA_MS = (45_000, 120_000)", "FINESTRA_SONDA_MS = (15_000, 120_000)"),
    ("FINESTRA_SONDA_MS = (45_000, 120_000)", "FINESTRA_SONDA_MS = (45_000, 0)"),
    ("    _attendi_finestra_sonda(host, reg)\n    cmd = ['systemd-run'", "    cmd = ['systemd-run'"),
    ("    prova = prova_pipeline(host, reg)               # controllo pre-avvio", "    prova = {'ok': True}               # controllo pre-avvio"),
    ("    pm = st.get('pausa_mandato') or {}\n    pb = []\n",
     "    pm = st.get('pausa_mandato') or {}\n    pb = []\n    st = dict(st, capitale_posizioni={'open_positions': []})\n"),
    ("    if pm.get('paused') is not True or pm.get('ai_budget_authorized') is not False:", "    if False:"),
    ("    if s.get('evx_stage') != attesi['stage_nuovo'] or not s.get(attesi['registro']) or corrente != attesi['stage_nuovo']:",
     "    if False:"),
    ("        host.run(['systemctl', 'disable', '--now', f'{n}.timer'], check=False)", "        host.run(['systemctl', 'disable', f'{n}.timer'], check=False)"),
    ("                  if not esito.get('analysed') and not esito.get('public_requests')", "                  if False"),
    ("        chiave['exit_partial_ok'] = (sintesi.get('exit_partial') or {}).get('ok')", "        pass"),
]
import os
CASI = CASI[int(os.environ.get('DA', '0')):]
ok = []
src0 = T.read_text()
for old, new in CASI:
    assert src0.count(old) == 1, old[:70]
    T.write_text(src0.replace(old, new))
    try:
        r = subprocess.run([PY, '-m', 'pytest', '-q', '-x', '-p', 'no:cacheprovider', *K], cwd=TM, capture_output=True, text=True,
                           env={'PATH': '/usr/bin:/bin', 'PYTHONDONTWRITEBYTECODE': '1'}, timeout=900)
        k = r.returncode != 0; why = (r.stdout.strip().splitlines() or [''])[-1][:80]
        if 'SyntaxError' in r.stdout or 'error' in why and 'failed' not in why:
            k, why = False, 'ERRORE DI SINTASSI (mutazione non valida): ' + why
    finally:
        T.write_text(src0)
    ok.append(k); print(('UCCISA ' if k else 'SOPRAVVISSUTA ') + old.strip().splitlines()[0][:70] + ' | ' + why, flush=True)
print(f'mutazioni uccise {sum(ok)}/{len(ok)}')
