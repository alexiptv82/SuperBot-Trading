"""X2 - livello strategico AI (senza rete): quadro, verdetto, applicazione, tabellone ombra, budget cumulativo."""
import json
import math
import random

import pytest

from backend.v3.x2 import hybrid
from backend.v3.x2.data import H1, H4, M5, M15, Series, aggregate
from backend.v3.x2.engine import OutcomeBook, Portfolio, X2Config, X2Engine, with_overrides
from backend.v3.x2.features import build_frame, feature_row, regime_at
from backend.v3.x2.strategies import LIMIT_CLOSE, MARKET, PLAN_V3, Candidate

T0 = 1_780_000_200_000 - 1_780_000_200_000 % H4


def walk(seed, n=9000, start=100.0):
    rnd, s, p = random.Random(seed), Series(M5), start
    for i in range(n):
        c = p * math.exp(rnd.gauss(0, 0.0015))
        s.append(T0 + i * M5, p, max(p, c) * 1.0005, min(p, c) * 0.9995, c, 100.0)
        p = c
    return s


@pytest.fixture(scope="module")
def world():
    frames = {}
    for k, sym in enumerate(("BTCUSDT", "SOLUSDT", "XRPUSDT")):
        s5 = walk(3 + k, start=100.0 * (k + 1))
        frames[sym] = build_frame(aggregate(s5, M15), aggregate(s5, H1), aggregate(s5, H4))
    idx = {s: f["n"] - 1 for s, f in frames.items()}
    assert all(f["ok"][idx[s]] for s, f in frames.items())
    rows = [(s, feature_row(f, idx[s]), regime_at(f, idx[s])) for s, f in frames.items()]
    f = frames["BTCUSDT"]
    c = f["c"][idx["BTCUSDT"]]
    cand = Candidate("BTCUSDT", "S1_PULLBACK", 1, f["T"][idx["BTCUSDT"]], c, c * 0.99, 100.0, PLAN_V3, LIMIT_CLOSE,
                     "MIXED", f["atr15"][idx["BTCUSDT"]], ("pullback",))
    return frames, idx, rows, cand


def brief_of(world, anonymous=False):
    frames, idx, rows, cand = world
    est = {("BTCUSDT", "S1_PULLBACK", 1): (0.12, 44.0)}
    return hybrid.build_brief(cand.at_ms, rows, [cand], est, {"posizioni": 0, "rischio_aperto_pct": 0.0},
                              anonymous=anonymous)


def test_brief_is_compact_deterministic_and_can_hide_the_period(world):
    b = brief_of(world)
    text = hybrid.brief_text(b)
    assert text == hybrid.brief_text(brief_of(world)) and len(text) < 2500 and "_nomi" not in text
    assert json.loads(text)["candidati"][0] == {"mercato": "BTCUSDT", "strategia": "S1_PULLBACK", "lato": "LONG",
                                                "stop_bp": 100.0, "valore_atteso_R": 0.12, "evidenza": 44.0,
                                                "note": ["pullback"]}
    anon = hybrid.brief_text(brief_of(world, anonymous=True))
    assert "BTC" not in anon and "USDT" not in anon and '"ms"' not in anon and '"M1"' in anon
    assert str(world[3].at_ms) not in anon                    # nessuna data, nessun prezzo assoluto


def test_verdict_is_validated_strictly_and_garbage_means_no_verdict(world):
    b = brief_of(world)
    good = json.dumps({"postura": "offensiva", "decisioni": [
        {"mercato": "BTCUSDT", "azione": "LONG", "convinzione": 0.8, "ingresso": "MARKET", "motivo": "ok"},
        {"mercato": "DOGEUSDT", "azione": "LONG", "convinzione": 0.9},               # mercato sconosciuto: scartato
        {"mercato": "SOLUSDT", "azione": "BUY", "convinzione": 0.9},                 # azione sconosciuta: scartata
        {"mercato": "XRPUSDT", "azione": "SHORT", "convinzione": 1.7},               # convinzione fuori scala: scartata
        {"mercato": "BTCUSDT", "azione": "SHORT", "convinzione": 0.9}]})             # doppione: vale il primo
    v = hybrid.parse_verdict("testo prima " + good + " testo dopo", b)
    assert v.valid and v.posture == "offensiva" and [(c.symbol, c.action, c.entry) for c in v.calls] == [
        ("BTCUSDT", "LONG", MARKET)]
    for bad in ("", "non lo so", "{}", '{"decisioni": "LONG"}', "[1,2]"):
        assert not hybrid.parse_verdict(bad, b).valid
    assert not hybrid.consult(None, b).valid
    assert hybrid.consult(lambda system, text: 1 / 0, b).error.startswith("stratega_non_disponibile")


def test_confirm_contest_and_ai_setup_keep_the_deterministic_stop(world):
    frames, idx, rows, cand = world
    b = brief_of(world)
    regimes = {s: r for s, _, r in rows}
    say = lambda *calls: hybrid.parse_verdict(json.dumps({"decisioni": [
        {"mercato": m, "azione": a, "convinzione": c, "ingresso": "LIMIT_CLOSE"} for m, a, c in calls]}), b)
    # senza verdetto: i candidati del motore restano tali e quali
    assert hybrid.apply_verdict(hybrid.Verdict(), [cand], frames, idx, regimes) == [(cand, None, "quant")]
    out = hybrid.apply_verdict(say(("BTCUSDT", "LONG", 0.8)), [cand], frames, idx, regimes)
    assert [(c.stop_price, prof, src) for c, prof, src in out] == [(cand.stop_price, "OFFENSIVO", "ai_conferma")]
    assert hybrid.apply_verdict(say(("BTCUSDT", "NO_TRADE", 0.9)), [cand], frames, idx, regimes) == []
    assert hybrid.apply_verdict(say(("BTCUSDT", "SHORT", 0.9)), [cand], frames, idx, regimes) == []   # contestato
    out = hybrid.apply_verdict(say(("BTCUSDT", "LONG", 0.3), ("SOLUSDT", "SHORT", 0.6)), [cand], frames, idx, regimes)
    setup = next(c for c, _, src in out if src == "ai_setup")
    f, i = frames["SOLUSDT"], idx["SOLUSDT"]
    assert (setup.strategy, setup.side, setup.ref_price) == ("AI_SETUP", -1, f["c"][i])
    assert setup.stop_price > setup.ref_price and setup.stop_bp >= 40 - 1e-9          # stop del motore, non dell'AI
    assert [prof for _, prof, _ in out] == ["SELETTIVO", "DINAMICO"]


def test_ai_orients_the_profile_but_never_the_limits(world):
    cand = world[3]
    cfg = with_overrides(X2Config(), strategies=X2Config().strategies + ("AI_SETUP",))
    book = OutcomeBook()
    for k in range(80):                                                # il Ghost dice che questo candidato perde
        book.add("S1_PULLBACK", 1, "MIXED", LIMIT_CLOSE, cand.at_ms - (80 - k) * 3_600_000, True, -0.4)
    eng = X2Engine(cfg, book)
    eng.roll_day(cand.at_ms, 2000.0)
    pf = Portfolio(2000.0, 0.0, {1: 0.0, -1: 0.0}, 0, frozenset(), 0.0)
    assert eng.decide(cand, pf).code == "x2_ev_below_min"              # A: il motore quantitativo dice no
    d = eng.decide(cand, pf, profile_hint="OFFENSIVO")                 # B/C: lo stratega conferma con convinzione
    assert d.open and d.code == "x2_ai_open" and d.risk_fraction == pytest.approx(0.043)
    busy = Portfolio(2000.0, 200.0, {1: 180.0, -1: 20.0}, 3, frozenset(), -200.0)
    d = eng.decide(cand, busy, profile_hint="OFFENSIVO")
    assert d.open and d.risk_fraction == pytest.approx(0.01)           # stesso lato al 9 %: resta l'1 %, non il 4,3 %
    for _ in range(4):
        eng.on_realized(-10.0, -10.0)                                  # quattro perdite di fila: si rallenta comunque
    assert eng.decide(cand, pf, profile_hint="OFFENSIVO").profile == "SELETTIVO"
    with pytest.raises(ValueError):
        eng.decide(cand, pf, profile_hint="TUTTO")


def test_shadow_board_compares_configurations_on_the_same_points():
    sb = hybrid.ShadowBoard()
    for k in range(40):
        r = 1.0 if k % 2 else -1.0
        sb.add("A_QUANT", k, "BTCUSDT", 1, 0.0, r)                      # opera sempre: media 0
        sb.add("B_OPUS", k, "BTCUSDT", 1 if k % 2 else 0, 0.7, r if k % 2 else None)   # evita le perdenti
        sb.add("C_FABLE", k, "BTCUSDT", -1, 0.7, -r)                    # lato opposto
    s = sb.score()
    assert s["A_QUANT"]["R_medio"] == 0.0 and s["B_OPUS"] == {"decisioni": 40, "operazioni": 20, "R_medio": 1.0,
                                                               "t": None, "R_totale": 20.0, "no_trade": 20}
    p = sb.paired("A_QUANT", "B_OPUS")
    assert p["punti"] == 40 and p["differenza_R"] == 0.5 and p["t"] > 5
    assert sb.paired("A_QUANT", "C_FABLE")["differenza_R"] == 0.0
    with pytest.raises(ValueError):
        sb.add("Z", 0, "BTCUSDT", 1, 0.5, 0.0)


def test_cumulative_budget_blocks_before_authorization_and_at_every_ceiling():
    b = hybrid.AiBudget()
    assert b.allow("claude-opus-5-5", 0.03, 1) == (False, "spesa_non_autorizzata")
    b.authorized = True
    # una chiamata tipo: 1.300 token di istruzioni in cache + 1.200 di quadro, 1.000 in uscita (ragionamento compreso)
    opus = hybrid.call_cost("claude-opus-5-5", 2500, 1000, cached_in=1300)
    fable = hybrid.call_cost("claude-fable-5-2", 2500, 1500, cached_in=1300)
    assert opus == pytest.approx(0.02506) and fable == pytest.approx(0.06986)
    assert hybrid.call_cost("claude-fable-5-2", 2500, 1500, batch=True) == pytest.approx(0.04)
    assert b.allow("claude-opus-5-5", opus, 1) == (True, "ok")
    b.record("claude-opus-5-5", 3.99, 1)
    assert b.allow("claude-opus-5-5", 0.02, 1) == (False, "tetto_giornaliero_raggiunto")
    assert b.allow("claude-opus-5-5", 0.02, 2) == (True, "ok")
    b.record("claude-opus-5-5", 16.0, 2)
    assert b.allow("claude-opus-5-5", 0.02, 3) == (False, "tetto_del_modello_raggiunto")
    b.record("claude-fable-5-2", 21.9, 3); b.record("deepseek-flash", 1.9, 4)
    b.model_caps["claude-fable-5-2"] = 40.0
    b.record("claude-fable-5-2", 6.2, 5)
    assert b.total() == pytest.approx(49.99)
    assert b.allow("claude-fable-5-2", 0.07, 6) == (False, "tetto_cumulativo_raggiunto")
    assert b.allow("gpt", 0.01, 6) == (False, "modello_senza_listino")
    assert b.state()["residuo"] == pytest.approx(0.01)
