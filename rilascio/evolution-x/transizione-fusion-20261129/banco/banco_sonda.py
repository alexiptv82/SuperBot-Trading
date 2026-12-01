"""Banco di prova dell'avvio: la sonda pre-avvio VERA (evx_pipeline_probe.probe) come la lancia ``prova_pipeline``,
con mercato e AI di laboratorio e un contesto Fusion pubblicato dal VERO servizio intel di laboratorio (come i test
della sonda). Stampa il documento JSON della sonda sull'ultima riga, come in produzione. Nessuna rete, nessuna spesa."""
import contextlib
import json
import sys
import tempfile

import evx_lab_fixtures as fx
import evx_pipeline_probe as probe
from test_evx_paper_runtime import G
from test_evx_pipeline_probe import _intel_snapshot

with contextlib.ExitStack() as st:
    d = st.enter_context(tempfile.TemporaryDirectory())
    open(d + '/sc.json', 'w').write(json.dumps({'open': {}}))
    fx.install_market(d + '/sc.json')
    intel = _intel_snapshot(st, None)
    try:
        out = probe.probe(intel, clock=lambda: G + 120_000)
    except Exception as exc:                                     # come main(): solo il tipo
        out = {'ok': False, 'error': type(exc).__name__, 'detail': str(exc)[:120]}
print(json.dumps(out, sort_keys=True, default=str))
sys.exit(0 if out.get('ok') else 1)
