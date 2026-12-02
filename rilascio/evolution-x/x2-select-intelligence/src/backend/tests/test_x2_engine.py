"""Evolution X 2.0 - prove del motore quantitativo (laboratorio): niente rete, niente orologio, dati sintetici."""
import math
import random

import pytest

from backend.v3.x2.data import H1, H4, M5, M15, Series, aggregate
from backend.v3.x2.engine import PROFILES, DayState, OutcomeBook, Portfolio, X2Config, X2Engine, with_overrides
from backend.v3.x2.features import build_frame, regime_at
from backend.v3.x2.replay import Row, build_ledger, run_portfolio
from backend.v3.x2.sim import CostModel, simulate
from backend.v3.x2.strategies import (ENTRY_MODES, LIMIT_CLOSE, LIMIT_PULLBACK, MARKET, PLAN_V3, Candidate, ExitPlan,
                                      StrategyParams, candidates_at, cross_section)

T0 = 1_780_000_200_000 - 1_780_000_200_000 % H4


def walk(seed: int, n: int, *, start: float = 100.0, vol: float = 0.0015, drift=lambda i: 0.0) -> Series:
    rnd, s, p = random.Random(seed), Series(M5), start
    for i in range(n):
        o = p
        c = o * math.exp(drift(i) + rnd.gauss(0, vol))
        h, l = max(o, c) * (1 + abs(rnd.gauss(0, vol / 2))), min(o, c) * (1 - abs(rnd.gauss(0, vol / 2)))
        s.append(T0 + i * M5, o, h, l, c, 100 + 400 * rnd.random())
        p = c
    return s


def frames_of(s5: Series) -> dict:
    return build_frame(aggregate(s5, M15), aggregate(s5, H1), aggregate(s5, H4))


def bars(rows, t0=T0) -> Series:
    s = Series(M5)
    for i, (o, h, l, c) in enumerate(rows):
        s.append(t0 + i * M5, o, h, l, c, 1.0)
    return s


def cand(side=1, ref=100.0, stop=99.0, plan=PLAN_V3, at=T0, strategy="S1_PULLBACK", symbol="BTCUSDT", regime="MIXED"):
    return Candidate(symbol, strategy, side, at, ref, stop, abs(ref - stop) / ref * 1e4, plan, LIMIT_CLOSE, regime, 0.4)


FLAT = (100.0, 100.05, 99.95, 100.0)


# ----------------------------------------------------------------------------- dati e caratteristiche
def test_aggregate_keeps_only_complete_buckets():
    s = walk(1, 40)
    del s.t[7], s.o[7], s.h[7], s.l[7], s.c[7], s.v[7]            # un buco nella terza candela da 15 minuti
    a = aggregate(s, M15)
    assert T0 + 2 * M15 not in a.t and len(a) == 12
    assert a.h[0] == max(s.h[:3]) and a.c[0] == s.c[2] and a.o[0] == s.o[0]


def test_features_and_candidates_never_look_ahead():
    s5 = walk(7, 9000, drift=lambda i: 0.00012 * math.sin(i / 700))
    full = frames_of(s5)
    for cut in (6100, 7513, 8200):
        part = frames_of(s5.head(cut))
        m = part["n"]
        assert m < full["n"]
        for key, col in part.items():
            if isinstance(col, list):
                assert col == full[key][:m], key
        p = StrategyParams()
        for i in range(m - 300, m):
            a = candidates_at("X", part, i, regime_at(part, i), {}, p, {})
            b = candidates_at("X", full, i, regime_at(full, i), {}, p, {})
            assert a == b


def test_a_shock_in_the_future_changes_nothing_in_the_past():
    """Prova forte contro l'uso del futuro: da un certo istante i prezzi futuri cambiano del 40 %; ogni colonna e ogni
    candidato fino a quell'istante devono restare identici."""
    s5 = walk(21, 9000, drift=lambda i: 0.0001 * math.sin(i / 500))
    for cut in (7001, 7702, 8403):
        shocked = Series(M5)
        for i in range(len(s5)):
            k = 1.0 if i < cut else 1.4
            shocked.append(s5.t[i], s5.o[i] * k, s5.h[i] * k, s5.l[i] * k, s5.c[i] * k, s5.v[i] * (1 if i < cut else 9))
        a, b = frames_of(s5), frames_of(shocked)
        m = sum(1 for T in a["T"] if T <= s5.t[cut])          # candele da 15 minuti chiuse prima dello shock
        assert m > 2000
        for key, col in a.items():
            if isinstance(col, list):
                assert col[:m] == b[key][:m], key
        assert a["don_hi"][m - 1] != b["don_hi"][m + 1]        # controllo: dopo lo shock i valori cambiano davvero
        p = StrategyParams()
        for i in range(m - 400, m):
            assert candidates_at("X", a, i, regime_at(a, i), {}, p, {}) == \
                candidates_at("X", b, i, regime_at(b, i), {}, p, {})


def test_features_invalid_after_a_gap():
    s5 = walk(3, 9000)
    gap = Series(M5)
    for i in range(len(s5)):
        if not 8000 <= i < 8003:
            gap.append(s5.t[i], s5.o[i], s5.h[i], s5.l[i], s5.c[i], s5.v[i])
    f = frames_of(gap)
    after = [i for i, t in enumerate(f["t"]) if t > s5.t[8003]]
    assert after and not any(f["ok"][i] for i in after[:150])     # serve di nuovo tutta la storia contigua
    assert candidates_at("X", f, after[10], "MIXED", {}, StrategyParams(), {}) == []


# ----------------------------------------------------------------------------- simulazione prudente
def test_limit_order_is_not_filled_by_a_touch():
    touch = bars([(100.0, 100.2, 100.0, 100.1)] * 3 + [FLAT] * 5)          # il minimo SFIORA il limite a 100
    o = simulate(touch, 0, cand(), LIMIT_CLOSE, CostModel())
    assert not o.filled and o.reason == "unfilled" and o.release_ms == T0 + 3 * M5
    through = bars([(100.0, 100.2, 99.98, 100.1)] + [FLAT] * 5)            # attraversato di 2 bp
    o = simulate(through, 0, cand(), LIMIT_CLOSE, CostModel())
    assert o.filled and o.fill_price == 100.0 and o.fill_ms == T0


def test_fill_bar_counts_only_the_adverse_move():
    # la candela dell'esecuzione tocca anche il bersaglio (102): non vale, il massimo puo' aver preceduto l'ingresso
    rows = [(100.0, 102.5, 99.9, 100.0), (100.0, 100.1, 99.95, 100.0), (100.0, 100.1, 98.9, 99.0)]
    o = simulate(bars(rows + [FLAT]), 0, cand(), LIMIT_CLOSE, CostModel())
    assert o.filled and o.reason == "stop" and o.legs[-1][0] == T0 + 3 * M5
    # se nella stessa candela il prezzo arriva allo stop, la posizione e' persa subito
    o = simulate(bars([(100.0, 100.1, 98.5, 99.5), FLAT]), 0, cand(), LIMIT_CLOSE, CostModel())
    assert o.reason == "stop" and o.legs[-1][2] == pytest.approx(99.0 * (1 - 2e-4))


def test_stop_wins_over_target_and_gap_exits_at_open():
    both = bars([FLAT, (100.0, 102.5, 98.9, 100.0), FLAT])
    o = simulate(both, 0, cand(), MARKET, CostModel())
    assert o.reason == "stop" and o.r_net < -0.85
    gap = bars([FLAT, (98.0, 98.2, 97.5, 98.0), FLAT])
    o = simulate(gap, 0, cand(), MARKET, CostModel())
    assert o.legs[-1][2] == pytest.approx(98.0 * (1 - 2e-4))               # apertura oltre lo stop: il peggiore
    assert o.r_net < -1.5


def test_partial_break_even_and_trailing_follow_closed_bars():
    plan = ExitPlan(3.0, 0.35, 1.0, 1.0, 1.5, 0.8)
    c = cand(plan=plan)
    cost = CostModel()
    fill = 100.0 * (1 + 2e-4)
    risk = fill - 99.0
    rows = [FLAT,
            (100.0, fill + 1.2 * risk, 99.99, 101.0),      # +1,2 R: parziale a 1 R; il pareggio vale dalla prossima
            (101.0, 101.1, fill + 0.02, 101.0),            # torna vicino all'ingresso: sopra il pareggio? no -> esce
            FLAT]
    o = simulate(bars(rows), 0, c, MARKET, cost)
    kinds = [l[3] for l in o.legs]
    assert kinds == ["partial", "break_even"] and o.legs[0][1] == 0.35
    assert o.legs[0][2] == pytest.approx(fill + risk)
    be = fill * (1 + (6 + 6 + 2) / 1e4)
    assert o.legs[1][2] == pytest.approx(be * (1 - 2e-4))
    assert o.r_net > 0.15                                   # la parziale resta, il resto esce senza perdita
    rows = [FLAT, (100.0, fill + 2.0 * risk, 99.99, 101.9), (101.9, 102.0, fill + 1.1 * risk, 101.2), FLAT]
    o = simulate(bars(rows), 0, c, MARKET, cost)
    assert [l[3] for l in o.legs] == ["partial", "trailing"]
    assert o.legs[1][2] == pytest.approx((fill + 1.2 * risk) * (1 - 2e-4))  # 0,8 R sotto il massimo chiuso
    assert o.stop_path[-1][0] == T0 + 2 * M5                # il nuovo stop vale dalla candela successiva


def test_result_in_r_matches_hand_arithmetic_and_short_is_symmetric():
    plan = ExitPlan(2.0)
    o = simulate(bars([FLAT, (100.0, 102.6, 99.99, 102.5), FLAT]), 0, cand(plan=plan), MARKET, CostModel())
    fill = 100.0 * 1.0002
    tp = fill + 2 * (fill - 99.0)
    net = (tp - fill) / fill - 6e-4 - 6e-4 * tp / fill
    assert o.reason == "take_profit" and o.net_frac == pytest.approx(net)
    assert o.r_net == pytest.approx(net / ((fill - 99.0) / fill + 16e-4))
    s = simulate(bars([FLAT, (100.0, 100.01, 97.4, 97.5), FLAT]), 0, cand(side=-1, stop=101.0, plan=plan), MARKET,
                 CostModel())
    assert s.reason == "take_profit" and s.r_net == pytest.approx(o.r_net, rel=0.02)


def test_funding_is_paid_by_longs_and_truncated_outcomes_are_flagged():
    plan = ExitPlan(5.0)
    rows = [FLAT] * 100 + [(100.0, 106.0, 99.99, 105.0), FLAT]
    fund = [(T0 + 50 * M5, 0.0005)]
    a = simulate(bars(rows), 0, cand(plan=plan), MARKET, CostModel(), None)
    b = simulate(bars(rows), 0, cand(plan=plan), MARKET, CostModel(), fund)
    assert b.funding_frac == pytest.approx(0.0005) and b.net_frac == pytest.approx(a.net_frac - 0.0005)
    c = simulate(bars(rows), 0, cand(side=-1, stop=107.0, plan=plan), MARKET, CostModel(), fund)
    assert c.funding_frac == pytest.approx(-0.0005)
    t = simulate(bars([FLAT] * 5), 0, cand(plan=plan), MARKET, CostModel())
    assert t.truncated and t.reason == "truncated"


# ----------------------------------------------------------------------------- valore atteso
def test_outcome_book_shrinks_decays_and_backs_off():
    b = OutcomeBook(half_life_days=30, prior_k=20)
    assert b.estimate("S1", 1, "RANGE", MARKET, T0).ev == 0.0
    for i in range(20):
        b.add("S1", 1, "RANGE", MARKET, T0 + i, True, 1.0)
    e = b.estimate("S1", 1, "RANGE", MARKET, T0 + 20)
    assert 0.5 < e.ev < 1.0 and e.n == pytest.approx(20, abs=0.01)         # 20 esiti a +1 R non valgono +1 R
    other = b.estimate("S1", -1, "TREND_UP", MARKET, T0 + 20)
    assert 0 < other.ev < e.ev                                             # eredita dal livello superiore, attenuato
    assert b.estimate("S2", 1, "RANGE", MARKET, T0 + 20).ev == 0.0
    late = b.estimate("S1", 1, "RANGE", MARKET, T0 + 90 * 86_400_000)
    assert late.n == pytest.approx(2.5, abs=0.01) and late.ev < e.ev       # tre dimezzamenti


def test_fill_probability_reduces_value_per_attempt():
    b = OutcomeBook()
    for i in range(30):
        b.add("S1", 1, "RANGE", LIMIT_CLOSE, T0 + i, i % 3 == 0, 0.6)
    e = b.estimate("S1", 1, "RANGE", LIMIT_CLOSE, T0 + 40)
    assert e.p_fill == pytest.approx(11 / 32) and e.ev_attempt == pytest.approx(e.p_fill * e.ev)


# ----------------------------------------------------------------------------- rischio adattivo
def pf(equity=2000.0, open_risk=0.0, long=0.0, short=0.0, positions=0, busy=(), secured=0.0):
    return Portfolio(equity, open_risk, {1: long, -1: short}, positions, frozenset(busy), secured)


def engine(n=60, r=0.5, **kw) -> X2Engine:
    e = X2Engine(with_overrides(X2Config(), **kw))
    for i in range(n):
        e.book.add("S1_PULLBACK", 1, "MIXED", LIMIT_CLOSE, T0 - 1000 + i, True, r)
    e.roll_day(T0, 2000.0)
    return e


def test_profiles_follow_measured_quality_and_never_exceed_authorized_risk():
    assert max(PROFILES.values()) == 0.043
    assert engine(n=0).decide(cand(), pf()).code == "x2_explore"
    assert engine(n=0).decide(cand(), pf()).profile == "SELETTIVO"
    assert engine(r=0.5).decide(cand(), pf()).profile == "OFFENSIVO"
    assert engine(r=0.15).decide(cand(), pf()).profile == "DINAMICO"
    assert engine(r=0.03).decide(cand(), pf()).profile == "SELETTIVO"
    d = engine(r=-0.2).decide(cand(), pf())
    assert not d.open and d.code == "x2_ev_below_min"
    for open_risk, long in ((0.0, 0.0), (150.0, 150.0), (200.0, 60.0), (230.0, 195.0)):
        d = engine(r=0.9).decide(cand(), pf(open_risk=open_risk, long=long))
        assert d.risk_fraction <= 0.043 + 1e-12
        assert open_risk / 2000 + d.risk_fraction <= 0.12 + 1e-9
        assert long / 2000 + d.risk_fraction <= 0.10 + 1e-9
    assert engine(r=0.9).decide(cand(), pf(open_risk=235.0, long=100.0)).code == "x2_risk_room_exhausted"
    with pytest.raises(ValueError):
        X2Engine(with_overrides(X2Config(), max_loss_fraction=0.03))


def test_losses_slow_down_and_never_raise_the_risk():
    e = engine(r=0.5)
    base = e.decide(cand(), pf()).risk_fraction
    for _ in range(4):
        e.on_realized(-30.0, closed_total=-30.0)
    slow = e.decide(cand(), pf())
    assert slow.open and slow.profile == "SELETTIVO" and slow.code == "x2_open_slowed" and slow.risk_fraction < base
    e.on_realized(-90.0, closed_total=-90.0)                               # -10,5 % nel giorno: basta aperture
    assert e.decide(cand(), pf()).code == "x2_day_loss_stop"
    e.roll_day(T0 + 86_400_000, 1790.0)                                    # nuovo giorno: si riparte, ancora prudenti
    again = e.decide(cand(), pf(equity=1790.0))
    assert again.open and again.profile == "SELETTIVO"
    e.on_realized(40.0, closed_total=40.0)                                 # una chiusura in utile chiude la serie
    assert e.decide(cand(), pf(equity=1830.0)).profile == "OFFENSIVO"


def test_ghost_market_busy_symbol_and_slots():
    e = engine(r=0.5)
    assert e.decide(cand(symbol="ETHUSDT"), pf()).code == "x2_ghost_only_market"
    assert e.decide(cand(), pf(busy=("BTCUSDT",))).code == "x2_symbol_busy"
    assert e.decide(cand(), pf(positions=10)).code == "x2_no_free_slot"


# ----------------------------------------------------------------------------- protezione dei profitti
def test_profit_floor_ratchets_and_limits_only_new_risk():
    e = engine(r=0.5)
    assert e.decide(cand(), pf()).profit_mode == "NORMAL"                   # sotto l'attivazione: nessun pavimento
    e.on_realized(100.0, closed_total=100.0)                                # +5 %: attivo, tiene circa il 56 %
    d = e.decide(cand(), pf())
    floor = e.day.floor
    assert 40.0 < floor < 70.0 and d.open and d.profit_mode == "PROTECT"
    assert d.risk_fraction == pytest.approx((100.0 - floor) / 2000)        # rischia solo cio' che sta sopra il pavimento
    e.on_realized(-(100.0 - floor), closed_total=-1.0)                     # quel rischio e' perso: giorno bloccato
    lock = e.decide(cand(), pf())
    assert not lock.open and lock.code == "x2_profit_lock" and e.day.floor == floor
    e.on_realized(300.0, closed_total=300.0)                                # giornata molto favorevole: si continua
    d = e.decide(cand(), pf())
    assert d.open and d.profit_mode == "PRESS" and d.risk_fraction == 0.043 and e.day.floor > floor
    e.roll_day(T0 + 86_400_000, 2000.0)
    assert e.day.floor == 0.0 and e.decide(cand(), pf()).profit_mode == "NORMAL"


def test_open_positions_make_the_floor_not_guaranteed_and_nothing_is_closed():
    e = engine(r=0.5)
    e.on_realized(120.0, closed_total=120.0)
    e.profit_state(pf())                                                    # massimo assicurato 120
    st = e.profit_state(pf(secured=-90.0, open_risk=90.0, positions=2))     # due posizioni rischiano 90 agli stop
    assert st["secured"] == 30.0 and st["floor_secured"] is False and st["budget"] < 0
    d = e.decide(cand(), pf(secured=-90.0, open_risk=90.0, positions=2))
    assert not d.open and d.code == "x2_profit_lock" and d.floor_secured is False
    assert not hasattr(e, "close") and not any("close" in k for k in vars(d))   # blocca aperture, non chiude mai


def test_fixed_threshold_and_off_modes_for_comparison():
    fixed = engine(r=0.5, profit_mode="fixed")
    fixed.on_realized(101.0, closed_total=101.0)
    assert fixed.decide(cand(), pf()).code == "x2_profit_lock_fixed"
    off = engine(r=0.5, profit_mode="off")
    off.on_realized(101.0, closed_total=101.0)
    assert off.decide(cand(), pf()).profit_mode == "NORMAL"


# ----------------------------------------------------------------------------- replay
def universe(n=9000):
    drift = lambda k: (lambda i: 0.00015 * math.sin((i + 900 * k) / 600))
    syms = ("BTCUSDT", "SOLUSDT", "XRPUSDT", "LINKUSDT", "AVAXUSDT", "SUIUSDT")
    return {s: walk(11 + k, n, start=50.0 + 10 * k, drift=drift(k)) for k, s in enumerate(syms)}


@pytest.fixture(scope="module")
def ledger():
    return build_ledger(universe())


def test_ledger_has_every_entry_mode_and_respects_cooldown(ledger):
    assert len(ledger) > 50
    assert all(set(r.outcomes) == set(ENTRY_MODES) for r in ledger)
    assert [r.cand.at_ms for r in ledger] == sorted(r.cand.at_ms for r in ledger)
    seen = {}
    for r in ledger:
        assert r.cand.at_ms - seen.get(r.cand.key, -10**18) >= StrategyParams().cooldown_bars * M15
        seen[r.cand.key] = r.cand.at_ms
        assert r.cand.side * (r.cand.ref_price - r.cand.stop_price) > 0 and r.cand.stop_bp >= 40 - 1e-6


def test_portfolio_accounting_is_exact_and_deterministic(ledger):
    cfg = with_overrides(X2Config(), symbols=tuple(universe(10)))
    a, b = run_portfolio(ledger, cfg), run_portfolio(ledger, cfg)
    assert a.trades and [t.pnl for t in a.trades] == [t.pnl for t in b.trades]
    assert a.equity_curve[-1][1] == pytest.approx(2000.0 + sum(t.pnl for t in a.trades))
    by_key = {(r.cand.symbol, r.cand.strategy, r.cand.side, r.cand.at_ms): r for r in ledger}
    for t in a.trades:
        o = by_key[(t.symbol, t.strategy, t.side, t.at_ms)].outcomes[t.mode]
        # USDT = rischio x R, costi inclusi. Con ordine limite il prezzo previsto e' quello eseguito: uguaglianza
        # esatta. A mercato la quantita' nasce dal prezzo noto alla decisione e l'esecuzione e' all'apertura
        # successiva con slippage: il rischio reale differisce di poco dal preventivo (mai usato il prezzo futuro).
        assert t.pnl == pytest.approx(t.risk_usd * o.r_net, rel=1e-6 if t.mode != MARKET else 0.08, abs=0.02)
        assert t.risk_usd <= 2000 * 0.043 + 1e-6                            # mai oltre il rischio autorizzato
        assert 15 <= t.leverage <= 50 and t.margin <= 400 + 1e-6
    assert sum(d[1] for d in a.days) == pytest.approx(sum(t.pnl for t in a.trades))


def test_learning_never_uses_an_outcome_before_it_is_over():
    plan = ExitPlan(2.0)
    win = bars([FLAT] + [(100.0, 100.1, 99.95, 100.0)] * 40 + [(100.0, 103.0, 99.99, 102.9), FLAT])
    rows = []
    for k in range(3):                                                      # tre candidati, 5 minuti l'uno dall'altro
        c = cand(plan=plan, at=T0 + k * M5, symbol=f"M{k}USDT")
        rows.append(Row(c, {m: simulate(win, k, c, MARKET, CostModel()) for m in ENTRY_MODES}))
    assert all(r.outcomes[MARKET].exit_ms > rows[-1].cand.at_ms for r in rows)
    cfg = with_overrides(X2Config(), symbols=("M0USDT", "M1USDT", "M2USDT"), entry_policy="market", explore_n=1.0)
    res = run_portfolio(rows, cfg)
    # tutti e tre decisi senza conoscere l'esito degli altri: ancora in esplorazione, nessuna evidenza
    assert [(t.explore, t.ev) for t in sorted(res.trades, key=lambda t: t.at_ms)] == [(True, 0.0)] * 3
