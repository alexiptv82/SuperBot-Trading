"""02/12/2026: il messaggio Telegram d'apertura mostra le regole EFFETTIVE della posizione (fotografia Live Evolution)."""
from decimal import Decimal
from types import SimpleNamespace

from backend.v3.runner.telegram_feed import JournalNotifier


def _open(**extra):
    p = {"position_id": "p1", "decision_event_id": "d1", "symbol": "BTCUSDT", "side": -1, "fill_price": "100",
         "stop_price": "101", "leverage": 20, "margin_used": "50"}
    p.update(extra)
    return SimpleNamespace(kind="paper_open", payload=p)


def _msg(event, default="3.5"):
    return JournalNotifier._opens(SimpleNamespace(default_tp_r=Decimal(default)), [event])[0]


def test_take_profit_comes_from_the_position_snapshot_not_from_the_base():
    v3 = {"version": "V3", "exit_policy": {"take_profit_r": "2", "be_at_r": "1"},
          "partial_take_profit": {"fraction": "0.35", "at_r": "1"}}
    m = _msg(_open(strategy=v3))
    assert "TP 2R a 98" in m and "3.5R" not in m                  # SHORT da 100 con stop 101: 2 R = 98
    assert "regole V3, parziale 35 % a 1R" in m


def test_setup_target_and_missing_snapshot_keep_working():
    assert "TP 1.8R a 98.2" in _msg(_open(strategy={"version": "V3", "exit_policy": {"take_profit_r": "1.8"}}))
    base = _msg(_open())                                          # posizione senza fotografia: politica di base
    assert "TP 3.5R a 96.5" in base and "regole" not in base
    assert "TP 2R a 98" in _msg(_open(take_profit_r="2", strategy={"exit_policy": {"take_profit_r": "9"}}))
    assert "TP 3.5R" in _msg(_open(strategy={"version": "V9", "exit_policy": "rotto"}))
