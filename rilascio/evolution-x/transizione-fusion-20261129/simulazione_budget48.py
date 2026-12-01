"""Collaudo di 48 ore: spesa massima POSSIBILE con il Credit Guardian VERO, l'autorizzazione VERA (parse_authorization)
riscritta come fa transizione.py (tetti pieni al riavvio, quota del giorno, quota a ogni mezzanotte) e un caso
peggiore avversario: a ogni giro di 30 minuti DeepSeek e Claude chiamati finche' il Guardian non rifiuta, ogni
chiamata con il costo massimo prenotabile. Varianti: diverse ore di partenza, riavvio del runner a meta' giorno,
timer di mezzanotte mancati. Nessuna rete, nessuna chiave."""
import json, os, sys, tempfile
from decimal import Decimal
from pathlib import Path

PK = Path(sys.argv[1])
sys.path.insert(0, str(PK))
import transizione as TR
from ai_credit_guard import CreditGuard
from evx_spend import EvxSpend, CreditGuardedTransport, parse_authorization, _usd_units, guard_used
from backend.v3.brain_f3.providers import TransportResponse, ProviderUnavailable
from backend.v3.runner.config import load_runner_config
from offline_bootstrap import CONFIG_SHA
from isolation import RUN_ID

STAGE = Path(sys.argv[2])
cfg = load_runner_config((STAGE / 'backend/v3/runner/runner_config_brain_unico_2000_paper.json').read_bytes())
DAY, CYC = 86_400_000, 1_800_000
PRICES = {'deepseek': (cfg.input_usd_per_million, cfg.output_usd_per_million),
          'claude': (cfg.unico.claude.input_usd_per_million, cfg.unico.claude.output_usd_per_million)}
MAXTOK = {'deepseek': cfg.max_tokens, 'claude': cfg.unico.claude.max_tokens}


def run(start, *, restart_at=None, skip_midnight=(), prior_calls=0, prior_giorni_prima=0):
    d = Path(tempfile.mkdtemp(prefix='b48-')); os.chmod(d, 0o700)
    g = d / 'g'; os.mkdir(g, 0o700)
    guard = CreditGuard(g, caps={'deepseek': cfg.daily_cap_units, 'claude': cfg.unico.claude.daily_cap_units},
                        initialize=True)
    auth_f = d / 'ai-budget.json'
    now = [start]
    fine = start + 48 * 3600 * 1000
    quote = TR.quote_giornaliere(start, fine)
    scad = TR.scadenze_giornaliere(start, fine)
    piene = {'deepseek': '1.00', 'claude': '0.50'}

    def write(caps, exp=fine):
        auth_f.write_text(json.dumps({'schema': 'EVX_AI_BUDGET_V1', 'run_id': RUN_ID, 'config_sha256': CONFIG_SHA,
                                      'approved': True, 'approved_by': 'prova', 'expires_at_ms': exp,
                                      'daily_cap_usd': caps}))
        os.chmod(auth_f, 0o644)

    def load():                                           # come load_authorization all'avvio del runner
        caps = parse_authorization(auth_f.read_bytes(), cfg, now_ms=now[0])
        return EvxSpend(caps_units=caps, credentials='x', guard=guard, prices=PRICES, config=cfg,
                        auth_path=str(auth_f), lab=True, clock=lambda: now[0])
    from backend.v3.runner.metering import usage_units
    spesi = {}                                            # (giorno UTC, fornitore) -> micro-USD addebitati

    def inner_for(prov):
        def inner(payload):                               # costo vero = il massimo prenotabile (caso peggiore)
            chars = len(json.dumps(payload, sort_keys=True))
            body = {'usage': {'prompt_tokens': chars // 2 + 1, 'completion_tokens': payload['max_tokens']}} \
                if prov == 'deepseek' else \
                {'usage': {'input_tokens': chars // 2 + 1, 'output_tokens': payload['max_tokens']}}
            k = (TR._utc(now[0])[:10], prov)
            spesi[k] = spesi.get(k, 0) + usage_units(body, *PRICES[prov])
            return TransportResponse(status_code=200, body=body)
        return inner
    if prior_calls:                                       # 12:52-12:55: spesa dello stesso giorno PRIMA della ripartenza
        write(piene, start)
        sp0 = EvxSpend(caps_units=parse_authorization(auth_f.read_bytes(), cfg, now_ms=start - 1_800_000), credentials='x',
                       guard=guard, prices=PRICES, config=cfg, auth_path=str(auth_f), lab=True, clock=lambda: now[0])
        now[0] = start - 1_800_000 - prior_giorni_prima * DAY
        for _ in range(prior_calls):
            CreditGuardedTransport(guard, 'deepseek', inner_for('deepseek'), input_usd_per_million=PRICES['deepseek'][0],
                                   output_usd_per_million=PRICES['deepseek'][1], clock_ms=lambda: now[0],
                                   cap_of=sp0.allowed_cap)({'model': 'x', 'max_tokens': MAXTOK['deepseek'],
                                                            'messages': [{'role': 'user', 'content': 'x' * 10_000}]})
        now[0] = start
        # quote della ripartenza con la spesa CONSERVATA (stessa funzione della procedura)
        prec = {}
        for (dd, prov), u in spesi.items():
            v = prec.setdefault(prov, {'totale': Decimal(0), 'oggi': Decimal(0)})
            v['totale'] += Decimal(u) / 1_000_000
            if dd == TR._utc(start)[:10]:
                v['oggi'] += Decimal(u) / 1_000_000
        quote, _ = TR.quote_con_spesa_precedente(quote, start, {p: {k: str(x) for k, x in v.items()} for p, v in prec.items()})
    write(piene)                                          # 1) tetti pieni, runner riavviato in pausa
    spend = load()
    write(quote[str(start // DAY * DAY)], scad[str(start // DAY * DAY)])   # 2) quota del giorno, scade a mezzanotte
    applied = {str(start // DAY * DAY)}
    calls = {'deepseek': 0, 'claude': 0}
    t = start
    while t < fine + DAY:
        if t >= fine:                                     # oltre la scadenza: deve essere tutto rifiutato
            pass
        now[0] = t
        day = str(t // DAY * DAY)
        if day not in applied and day in quote and day not in skip_midnight:      # timer di mezzanotte
            write(quote[day], scad[day]); applied.add(day)
        if restart_at is not None and t >= restart_at:
            try:
                spend = load()
            except Exception:
                pass                                      # autorizzazione scaduta: il runner non riparte
            restart_at = None             # riavvio: tetti di avvio = file in quel momento
        for prov in ('deepseek', 'claude'):
            tr = CreditGuardedTransport(guard, prov, inner_for(prov), input_usd_per_million=PRICES[prov][0],
                                        output_usd_per_million=PRICES[prov][1], clock_ms=lambda: now[0],
                                        cap_of=spend.allowed_cap)
            payload = {'model': 'x', 'max_tokens': MAXTOK[prov], 'messages': [{'role': 'user', 'content': 'x' * 10_000}]}
            while True:
                try:
                    tr(payload); calls[prov] += 1
                except ProviderUnavailable:
                    break
        t += CYC
    per_day = {}
    for (dd, prov), u in sorted(spesi.items()):
        per_day.setdefault(dd, {})[prov] = u / 1e6
    total = sum(spesi.values())
    stato = {p: guard.status(p, now_ms=now[0]).get('status') for p in ('deepseek', 'claude')}
    dopo = 0
    for prov in ('deepseek', 'claude'):                  # dopo la scadenza: nessuna chiamata ammessa
        now[0] = fine + 60_000
        dopo += int(spend.allowed_cap(prov, now[0]) is not None)
    return {'partenza': TR._utc(start), 'spesa_per_giorno_usd': per_day, 'totale_usd': total / 1e6,
            'chiamate': calls, 'quote': quote, 'guardian': stato, 'ammessi_dopo_scadenza': dopo}


START = 1796110000000            # 01/12 07:26:40 UTC (esempio del rapporto)
casi = {
    'spesa di IERI prima della ripartenza (3 chiamate, ripartenza 13:30)': run(1796132400000, prior_calls=3, prior_giorni_prima=1),
    'spesa di IERI + entrambi i timer mancati': run(1796132400000, prior_calls=3, prior_giorni_prima=1,
        skip_midnight={str(1796132400000 // DAY * DAY + DAY), str(1796132400000 // DAY * DAY + 2 * DAY)}),
    'spesa di oggi OLTRE la quota di oggi (60 chiamate)': run(1796132400000, prior_calls=60),
    'spesa di oggi prima della ripartenza (3 chiamate, ripartenza 13:30)': run(1796132400000, prior_calls=3),
    'spesa di oggi prima della ripartenza + entrambi i timer mancati': run(1796132400000, prior_calls=3,
        skip_midnight={str(1796132400000 // DAY * DAY + DAY), str(1796132400000 // DAY * DAY + 2 * DAY)}),
    'partenza 07:26:40': run(START),
    'partenza 23:50': run(1796169000000),
    'partenza 00:00:00': run(1796169600000),
    'riavvio del runner a meta\' giorno 1': run(START, restart_at=START + 6 * 3600 * 1000),
    'entrambi i timer di mezzanotte mancati': run(START, skip_midnight={str(START // DAY * DAY + DAY), str(START // DAY * DAY + 2 * DAY)}),
    'solo il primo timer mancato': run(START, skip_midnight={str(START // DAY * DAY + DAY)}),
    'solo il secondo timer mancato (caso critico)': run(START, skip_midnight={str(START // DAY * DAY + 2 * DAY)}),
    'partenza 00:05 e primo timer mancato': run(1796169900000, skip_midnight={str(1796169900000 // DAY * DAY + DAY)}),
}
for k, v in casi.items():
    print(k, '->', json.dumps({x: v[x] for x in ('spesa_per_giorno_usd', 'totale_usd', 'chiamate', 'guardian', 'ammessi_dopo_scadenza')}))
assert all(v['totale_usd'] <= 3.0 for v in casi.values()), 'SUPERATO IL TETTO'
print('TUTTI I CASI <= 3,00 USD')
