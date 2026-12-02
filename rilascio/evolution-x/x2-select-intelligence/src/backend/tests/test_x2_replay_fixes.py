"""X2 - correzioni del replay (revisione del 02/12/2026): ordini in attesa, RiskManager effettivo, confine dei
periodi, calo sul picco, equity realizzata e valorizzata, simmetria LONG/SHORT del simulatore."""
import math
import random

import pytest

from backend.v3.x2.data import M5, M15, Series, load_csv
from backend.v3.x2.engine import OutcomeBook, X2Config, with_overrides
from backend.v3.x2.lab import periods
from backend.v3.x2.metrics import drawdown, report
from backend.v3.x2.replay import Row, run_portfolio
from backend.v3.x2.risk_bridge import authorized_policy, fit_quote, open_risk_usd, risk_scale_for
from backend.v3.x2.sim import CostModel, simulate
from backend.v3.x2.strategies import ENTRY_MODES, LIMIT_CLOSE, MARKET, PLAN_V3, Candidate, ExitPlan

T0 = 1_780_000_200_000 - 1_780_000_200_000 % (4 * 3_600_000)
FLAT = (100.0, 100.05, 99.95, 100.0)
COST = CostModel()


def bars(rows, t0=T0) -> Series:
    s = Series(M5)
    for i, (o, h, l, c) in enumerate(rows):
        s.append(t0 + i * M5, o, h, l, c, 1.0)
    return s


def cand(side=1, ref=100.0, stop=99.0, plan=PLAN_V3, at=T0, symbol="BTCUSDT", default=LIMIT_CLOSE):
    return Candidate(symbol, "S1_PULLBACK", side, at, ref, stop, abs(ref - stop) / ref * 1e4, plan, default, "MIXED", 0.4)


def row(series, k0, c) -> Row:
    return Row(c, {m: simulate(series, k0, c, m, COST) for m in ENTRY_MODES})


def cfg(*symbols, **kw) -> X2Config:
    base = dict(symbols=symbols, entry_policy="default", explore_n=1e18, fixed_profile="DINAMICO", profit_mode="off")
    base.update(kw)
    return with_overrides(X2Config(), **base)


# ----------------------------------------------------------------------------- ordini in attesa
def test_a_limit_order_becomes_a_position_only_when_it_is_filled():
    plan = ExitPlan(2.0)
    # il limite a 100 viene attraversato solo alla terza candela (10 minuti dopo la decisione)
    s = bars([(100.2, 100.3, 100.02, 100.2), (100.2, 100.3, 100.05, 100.1), (100.1, 100.2, 99.9, 100.0)]
             + [FLAT] * 3 + [(100.0, 102.2, 99.99, 102.1), FLAT])
    r1 = row(s, 0, cand(plan=plan))
    assert r1.outcomes[LIMIT_CLOSE].filled and r1.outcomes[LIMIT_CLOSE].fill_ms == T0 + 2 * M5
    # un secondo mercato decide 5 minuti dopo: deve vedere un ORDINE (rischio e margine riservati), non una posizione
    r2 = row(bars([FLAT] * 8, T0 + M5), 0, cand(plan=plan, at=T0 + M5, symbol="SOLUSDT"))
    res = run_portfolio([r1, r2], cfg("BTCUSDT", "SOLUSDT"), marks={"BTCUSDT": s})
    at = {u[0]: u for u in res.usage}
    assert at[T0][3:] == (0, 1) and at[T0][1] > 0 and at[T0][2] == pytest.approx(0.025, rel=1e-6)
    assert at[T0 + M5][3:] == (0, 2)                         # entrambi ancora ordini: nessuna posizione prima del fill
    t = next(t for t in res.trades if t.symbol == "BTCUSDT")
    assert (t.at_ms, t.fill_ms) == (T0, T0 + 3 * M5)        # posizione dalla chiusura della candela dell'esecuzione
    # la commissione d'ingresso e' del momento dell'esecuzione: prima l'equity realizzata e' intatta
    assert [p[1] for p in res.equity_curve if p[0] <= T0 + M5] == [2000.0, 2000.0]


def test_an_unfilled_order_frees_what_it_reserved_and_is_never_a_trade():
    s = bars([(100.0, 100.4, 100.0, 100.3)] * 6)             # il prezzo sfiora il limite senza attraversarlo
    r1 = row(s, 0, cand())
    later = row(bars([FLAT] * 4, T0 + 6 * M5), 0, cand(at=T0 + 6 * M5, symbol="SOLUSDT", stop=99.0))
    res = run_portfolio([r1, later], cfg("BTCUSDT", "SOLUSDT"))
    assert not [t for t in res.trades if t.symbol == "BTCUSDT"] and len(res.unfilled) >= 1
    at = {u[0]: u for u in res.usage}
    assert at[T0][4] == 1 and at[T0 + 6 * M5][3:] == (0, 1)  # scaduto: liberato; resta solo il nuovo ordine
    assert at[T0 + 6 * M5][2] == pytest.approx(0.025, rel=1e-6)


def test_a_market_order_is_sized_on_the_decision_price_never_on_the_future_fill():
    # l'apertura successiva e' piu' alta dello 0,3 %: la quantita' e' gia' fissata dal prezzo noto alla decisione
    s = bars([(100.3, 100.4, 100.25, 100.3)] * 3 + [(100.3, 103.5, 100.29, 103.4), FLAT])
    c = cand(plan=ExitPlan(2.0), default=MARKET)
    res = run_portfolio([row(s, 0, c)], cfg("BTCUSDT"))
    t = res.trades[0]
    qty = 2000 * 0.025 / (1.0 + 100.0 * 16e-4)               # rischio / (distanza dallo stop + costi) alla decisione
    assert t.notional == pytest.approx(qty * 100.3 * 1.0002, rel=1e-6)
    assert t.risk_usd == pytest.approx(50.0, rel=1e-6)       # il preventivo; il rischio reale e' maggiore (1,32 vs 1,0)
    assert open_risk_usd(qty, 100.3 * 1.0002, 99.0, 16.0) > 60.0


# ----------------------------------------------------------------------------- RiskManager effettivo
def test_the_real_risk_manager_decides_leverage_margin_and_liquidation_room():
    policy, maint = authorized_policy()
    kw = dict(equity=2000.0, margin_used=0.0, open_risk=0.0, same_side_risk=0.0, open_positions=0, side=1,
              maintenance=maint)
    lev, q = fit_quote(policy, price=100.0, stop=98.66, risk_cap_usd=50.0, **kw)
    assert q.allowed and lev == 15                           # la leva piu' bassa che raggiunge la dimensione piena
    assert float(q.worst_case_loss_estimate) == pytest.approx(50.0, rel=1e-4)
    assert float(q.margin) == pytest.approx(50.0 / 0.015 / 15, rel=1e-4)
    # stop al 5 %: nessuna leva fra 15 e 50 lascia margine dalla liquidazione -> rifiuto, non stop piu' stretto
    lev, q = fit_quote(policy, price=100.0, stop=95.0, risk_cap_usd=50.0, **kw)
    assert not q.allowed and q.reason == "stop_near_liquidation"
    # margine totale quasi esaurito: serve piu' leva per la stessa dimensione
    kw2 = dict(kw, margin_used=1050.0)
    lev, q = fit_quote(policy, price=100.0, stop=99.5, risk_cap_usd=50.0, **kw2)
    assert q.allowed and lev > 15 and float(q.margin) <= 50.0 + 1e-6
    # rischio aperto al tetto del 12 %
    lev, q = fit_quote(policy, price=100.0, stop=99.0, risk_cap_usd=None, **dict(kw, open_risk=240.0))
    assert not q.allowed and q.reason == "risk_budget_exhausted"


def test_caps_hold_with_many_orders_in_the_same_instant():
    rows = [row(bars([FLAT] * 3 + [(100.0, 100.1, 98.5, 98.6), FLAT]), 0,
                cand(symbol=f"M{k}USDT", default=MARKET, plan=ExitPlan(2.0))) for k in range(8)]
    c = cfg(*[f"M{k}USDT" for k in range(8)], fixed_profile="OFFENSIVO")
    res = run_portfolio(rows, c, research_no_floor=True)
    assert max(u[2] for u in res.usage) <= 0.10 + 1e-9       # stesso lato: 10 % (piu' stretto del 12 % complessivo)
    assert max(u[1] for u in res.usage) <= 0.55 + 1e-9
    assert len(res.trades) == 3 and res.skips.get("x2_risk_room_exhausted", 0) + res.skips.get(
        "risk_risk_budget_exhausted", 0) == 5
    assert res.liquidation_breaches == 0
    assert all(t.reason == "stop" and t.pnl == pytest.approx(-t.risk_usd, rel=0.2) for t in res.trades)


# ----------------------------------------------------------------------------- misure
def test_drawdown_is_measured_from_the_peak():
    d = drawdown([2000.0, 3000.0, 2400.0, 2700.0], 2000.0)
    assert d == {"usd": 600.0, "pct_of_peak": 20.0, "pct_of_initial": 30.0}
    assert drawdown([2000.0, 1800.0], 2000.0)["pct_of_peak"] == 10.0


def test_valued_equity_follows_the_market_while_realized_waits_for_the_close():
    plan = ExitPlan(5.0)
    s = bars([FLAT, FLAT] + [(100.0, 100.05, 99.4, 99.5)] + [(99.5, 99.6, 99.4, 99.5)] * 6)
    r1 = row(s, 0, cand(plan=plan, default=MARKET))
    tick = row(bars([FLAT] * 3, T0 + 6 * M5), 0, cand(at=T0 + 6 * M5, symbol="SOLUSDT"))   # solo per campionare
    res = run_portfolio([r1, tick], cfg("BTCUSDT", "SOLUSDT"), marks={"BTCUSDT": s})
    ms, realized, valued = next(p for p in res.equity_curve if p[0] == T0 + 6 * M5)
    qty = 2000 * 0.025 / (1.0 + 100.0 * 16e-4)
    assert realized == pytest.approx(2000.0 - qty * 100.02 * 6e-4)        # realizzata: solo la commissione d'ingresso
    # valorizzata: la perdita aperta c'e' gia', al prezzo PEGGIORE dell'ultimo quarto d'ora (minimo 99,4, non 99,5)
    assert valued == pytest.approx(realized + qty * (99.4 - 100.02))
    rep = report(res)
    assert rep["drawdown_valued"]["usd"] > rep["drawdown_realized"]["usd"] - 1e-9
    assert rep["drawdown_valued"]["pct_of_peak"] >= (2000.0 - valued) / 2000.0 * 100 - 0.01


# ----------------------------------------------------------------------------- confine dei periodi
def test_candles_beyond_the_period_are_never_loaded_and_crossing_outcomes_do_not_count(tmp_path):
    full = bars([FLAT] * 4 + [(100.0, 100.1, 99.95, 100.0)] * 20 + [(100.0, 103.0, 99.99, 102.9), FLAT])
    path = tmp_path / "BTCUSDT_5m.csv"
    with path.open("w") as f:
        f.write("open_time_ms,open,high,low,close,volume\n")
        for i in range(len(full)):
            f.write(f"{full.t[i]},{full.o[i]},{full.h[i]},{full.l[i]},{full.c[i]},{full.v[i]}\n")
    end = T0 + 10 * M5
    cut = load_csv(path, M5, end_ms=end)
    assert len(cut) == 10 and cut.t[-1] + M5 == end
    c = cand(plan=ExitPlan(2.0), default=MARKET)
    whole, limited = simulate(full, 0, c, MARKET, COST), simulate(cut, 0, c, MARKET, COST)
    assert whole.reason == "take_profit" and limited.truncated and limited.reason == "truncated"
    book = OutcomeBook()
    res = run_portfolio([Row(c, {m: simulate(cut, 0, c, m, COST) for m in ENTRY_MODES})], cfg("BTCUSDT"), book=book)
    assert book.estimate("S1_PULLBACK", 1, "MIXED", MARKET, end + 10**9).n == 0      # non insegna
    assert report(res)["n"] == 0 and res.truncated == 1                                # non e' un risultato


def test_sealed_periods_refuse_to_open_without_the_explicit_flag(tmp_path):
    with pytest.raises(PermissionError):
        periods.load_universe([tmp_path], ["BTCUSDT"], "riserva_recente")
    a, b = periods.bounds("ricerca", end_ms=periods.PERIODS["ricerca"][1] + 10**9)
    assert b == periods.PERIODS["ricerca"][1]                # un periodo si puo' restringere, mai allargare


# ----------------------------------------------------------------------------- simmetria LONG / SHORT
@pytest.mark.parametrize("mode", ENTRY_MODES)
def test_the_simulator_treats_long_and_short_as_mirror_images(mode):
    """Specchiando i prezzi attorno al prezzo d'ingresso, un LONG diventa uno SHORT con lo stesso esito."""
    rnd, same, total = random.Random(7), 0, 0
    for _ in range(300):
        p, rows = 100.0, []
        for _i in range(120):
            c = p * math.exp(rnd.gauss(0, 0.002))
            h, l = max(p, c) * (1 + abs(rnd.gauss(0, 0.001))), min(p, c) * (1 - abs(rnd.gauss(0, 0.001)))
            rows.append((p, h, l, c))
            p = c
        K = 200.0
        mirror = [(K - o, K - l, K - h, K - c) for o, h, l, c in rows]
        a = simulate(bars(rows), 0, cand(side=1, ref=100.0, stop=99.2), mode, COST)
        b = simulate(bars(mirror), 0, cand(side=-1, ref=100.0, stop=100.8), mode, COST)
        assert a.filled == b.filled
        if not a.filled:
            continue
        total += 1
        assert a.fill_ms == b.fill_ms
        if (a.reason, [l[0] for l in a.legs]) == (b.reason, [l[0] for l in b.legs]):
            same += 1
            assert a.r_net == pytest.approx(b.r_net, abs=0.02)
    # le rare differenze stanno sul filo di slippage e pareggio (proporzionali al prezzo, non speculari al centesimo)
    assert total > 100 and same >= 0.97 * total


# ----------------------------------------------------------------------------- revisione indipendente (Opus, 02/12)
def test_risk_scale_for_the_runner_matches_the_production_cap():
    """Il runner legge ``risk_scale`` come quota del rischio massimo per operazione, non come frazione dell'equity."""
    from types import SimpleNamespace
    from decimal import Decimal
    from backend.v3.brain_f2.engine import _scale_in_cap
    policy, _ = authorized_policy()
    assert risk_scale_for(0.043, policy) is None                       # rischio pieno: nessun tetto esterno
    for frac in (0.015, 0.025):
        scale = risk_scale_for(frac, policy)
        assert 0 < scale < 1
        cap = _scale_in_cap(None, SimpleNamespace(risk_fraction=None, risk_scale=scale), Decimal("2000"),
                            policy.max_loss_fraction)
        assert float(cap) == pytest.approx(2000 * frac, rel=1e-9)
    # l'errore da evitare: la frazione dell'equity passata cosi' com'e' darebbe un tetto 40 volte piu' piccolo
    wrong = _scale_in_cap(None, SimpleNamespace(risk_fraction=None, risk_scale=0.025), Decimal("2000"),
                          policy.max_loss_fraction)
    assert float(wrong) == pytest.approx(2000 * 0.043 * 0.025)
    assert _scale_in_cap(None, SimpleNamespace(risk_fraction=None, risk_scale=1.0), Decimal("2000"),
                         policy.max_loss_fraction) == 0               # quota 1 = rifiuto: per questo si passa None


def test_a_limit_order_cut_by_the_end_of_data_is_not_a_genuine_unfilled():
    s = bars([(100.2, 100.4, 100.1, 100.3)] * 2)                        # due candele, poi i dati finiscono
    o = simulate(s, 0, cand(), LIMIT_CLOSE, COST)                       # la finestra dell'ordine e' di tre candele
    assert not o.filled and o.truncated and o.release_ms is None
    whole = simulate(bars([(100.2, 100.4, 100.1, 100.3)] * 4), 0, cand(), LIMIT_CLOSE, COST)
    assert not whole.filled and not whole.truncated and whole.release_ms == T0 + 3 * M5


def test_break_even_is_the_production_level_whatever_the_entry_fee():
    plan = ExitPlan(5.0, None, None, 1.0, None, None)                   # pareggio a 1R, niente altro
    rows = [(100.05, 100.1, 99.9, 100.0), (100.0, 101.2, 99.99, 101.1), (101.1, 101.15, 100.05, 100.1), FLAT]
    o = simulate(bars(rows), 0, cand(plan=plan), LIMIT_CLOSE, COST)     # eseguito a 100 (maker), stop 99
    assert o.reason == "break_even"
    be = 100.0 * (1 + (2 * 6 + 2) / 1e4)                                # 2 commissioni piene + slippage, come exits.py
    assert o.legs[-1][2] == pytest.approx(be * (1 - 2e-4))
