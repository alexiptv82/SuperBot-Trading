"""Banco di prova dell'avvio (01/12/2026): il runner EVX VERO, avviato come fa ``evx_runner_service.main()`` in
produzione, su una run di LABORATORIO usa e getta.

Uguale a main(): mercato e AI di laboratorio (evx_lab_fixtures), ``inspect_run``, autorizzazione caricata UNA volta
all'avvio (``load_authorization``, nessuna = spesa zero), SIGTERM/SIGINT -> fine del tick in corso e uscita,
``serve()`` con ``_notify`` vero (sd_notify sul NOTIFY_SOCKET: STATUS a fine tick, WATCHDOG dopo ogni passo).
Diverso da main(): le chiavi finte del laboratorio al posto di /run/credentials (che main() richiede), e le risposte
delle AI di laboratorio RITARDATE di N secondi (N letto a ogni chiamata dal file indicato: risposte lente o bloccate).
Nessuna rete, nessuna chiave vera, nessuna spesa reale.

Anche la RETE del mercato di laboratorio puo' essere rallentata (secondi per richiesta, FILE_RITARDO_MERCATO): in
produzione il primo giro passa ~100 s nelle ~600 richieste pubbliche prima delle analisi AI.

Uso: python banco_runner.py RUN SCENARIO CREDENZIALI FILE_RITARDO_AI [FILE_RITARDO_MERCATO]"""
import signal
import sys
import threading
import time
from pathlib import Path

root, scenario, creds, ritardo = (Path(a) for a in sys.argv[1:5])
ritardo_mercato = Path(sys.argv[5]) if len(sys.argv) > 5 else None
import evx_lab_fixtures as fx                     # noqa: E402
import evx_runner_service as rs                   # noqa: E402
from backend.v3 import transport                  # noqa: E402
from evx_runtime import inspect_run               # noqa: E402
from evx_spend import load_authorization          # noqa: E402

fx.install_market(scenario)
fx.install_providers(scenario)
_post = transport._do_post
_risposta = fx._Connection.getresponse


def _leggi(f):
    try:
        return float(f.read_text()) if f is not None else 0.0
    except (OSError, ValueError):
        return 0.0


def _rete_lenta(self):
    time.sleep(_leggi(ritardo_mercato))
    return _risposta(self)


fx._Connection.getresponse = _rete_lenta


def _lenta(url, headers, payload, timeout=30):
    fine = time.monotonic() + _leggi(ritardo)
    while time.monotonic() < fine:                 # come una risposta HTTP che tarda: nessun controllo dello stop
        time.sleep(0.5)
    return _post(url, headers, payload, timeout)


transport._do_post = _lenta
clock = lambda: time.time_ns() // 1_000_000       # noqa: E731
inspect_run(root)
spend = load_authorization(root=root, credentials=str(creds), lab=True, clock=clock)
stop = threading.Event()
for sig in (signal.SIGTERM, signal.SIGINT):
    signal.signal(sig, lambda *_: stop.set())
sys.exit(rs.serve(root, clock=clock, stop=stop, notify=rs._notify, spend=spend, alert_send=None))
