"""V3 unified PAPER dashboard with authenticated manual-close request channel.

Only POST /brain/close can write a close_request.json, atomically. No journal
updates, live execution authority or schema initialization. EventJournal uses
SQLite mode=ro; the budget ledger uses a read-only SQLite connection.
"""
from __future__ import annotations

import asyncio
import fcntl
import json
import os
import re
import sqlite3
import threading
import tempfile
import time
from dataclasses import dataclass
from contextlib import closing
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Callable

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response

import desk_view as dv
from backend.v3.budget import BudgetLedger
from backend.v3.brain_view.params import load_default_params
from backend.v3.brain_view.view import build_scoreboard
from backend.v3.dashboard import build_summary
from backend.v3.brain_accounting import brain_book_metrics
from backend.v3.events import EventJournal
from backend.v3.outcomes import REGIMES, extract_outcomes
from backend.v3.runner.config import load_default_config
from backend.v3.runner.exit_service import exit_service_healthy
from backend.v3.cutover_gate import brain_single_close_enabled
from backend.v3.close_bridge import send_single_close, CloseBridgeError
from backend.v3.observability.classic_stop_health import classic_stop_health
from backend.v3.observability.classic_running_stop_health import running_stop_health

_MICRO_DOLLAR = Decimal('1000000')
_HEARTBEAT_STALE_MS = 3 * 900 * 1000  # UI freshness, NOT trading/strategy limits
_CODE_RE = re.compile(r'^[A-Za-z0-9_.:-]{1,96}$')
_POSITION_RE = re.compile(r'^[A-Za-z0-9_.:-]{1,64}$')
_CLOSE_RESULT_MAX_AGE_MS = 600_000
_CLOSE_RESULT_STATUSES = frozenset({'done', 'expired', 'invalid_request'})
_CLOSE_LOCK = threading.Lock()


@dataclass(frozen=True)
class V3Paths:
    journal_path: str | None
    run_id: str
    budget_db_path: str | None
    heartbeat_path: str | None
    pause_flag_path: str | None
    falco_data_dir: str
    toro_data_dir: str
    close_request_path: str | None = None
    close_result_path: str | None = None
    brain_config_path: str | None = None

    def __post_init__(self):
        """Default command files live beside the configured heartbeat, never /opt."""
        if self.heartbeat_path:
            home = Path(self.heartbeat_path).parent
            if self.close_request_path is None:
                object.__setattr__(self, 'close_request_path', str(home / 'close_request.json'))
            if self.close_result_path is None:
                object.__setattr__(self, 'close_result_path', str(home / 'close_result.json'))

    @classmethod
    def from_env(cls, falco_data_dir: str, toro_data_dir: str) -> 'V3Paths':
        """No guessed /opt paths: release owner provides V3_* environment variables."""
        return cls(
            journal_path=os.environ.get('V3_JOURNAL_PATH'),
            run_id=os.environ.get('V3_RUN_ID', ''),
            budget_db_path=os.environ.get('V3_BUDGET_DB_PATH'),
            heartbeat_path=os.environ.get('V3_HEARTBEAT_PATH'),
            pause_flag_path=os.environ.get('V3_PAUSE_FLAG_PATH'),
            falco_data_dir=falco_data_dir, toro_data_dir=toro_data_dir,
            close_request_path=os.environ.get('V3_CLOSE_REQUEST_PATH'),
            close_result_path=os.environ.get('V3_CLOSE_RESULT_PATH'),
            brain_config_path=os.environ.get('V3_RUNNER_CONFIG_PATH'),
        )


def _exists(path: str | None) -> bool:
    return bool(path and Path(path).is_file())


def _manual_learning_label(is_manual: bool, net) -> str | None:
    """Learning evidence only: not a trading rule or verified exit strategy."""
    if not is_manual:
        return None
    try:
        value = Decimal(str(net))
        if not value.is_finite():
            return None
        return ('profit_protection_example' if value > 0 else
                'loss_reduction_example' if value < 0 else 'break_even_example')
    except (TypeError, ValueError, InvalidOperation):
        return None


def _safe_decimal(value, default='0') -> str:
    try:
        number = Decimal(str(value))
        return str(number) if number.is_finite() else default
    except (ValueError, TypeError, InvalidOperation):
        return default


def _json_read(path: str | None) -> dict | None:
    if not _exists(path):
        return None
    try:
        with open(path, 'r', encoding='utf-8') as handle:
            obj = json.load(handle)
        return obj if type(obj) is dict else None
    except (OSError, ValueError, UnicodeError):
        return None


def _heartbeat(paths: V3Paths) -> dict | None:
    obj = _json_read(paths.heartbeat_path)
    if obj is None or type(obj.get('ts_ms')) is not int or obj['ts_ms'] <= 0:
        return None
    if type(obj.get('cycle')) is not int or obj['cycle'] < 0:
        return None
    if obj.get('state') not in ('running', 'paused', 'halted'):
        return None
    if type(obj.get('run_id')) is not str:
        return None
    raw = obj.get('last_error')
    # Only closed error tokens, never arbitrary provider text in a UI.
    codes = [s for s in raw.split(';') if _CODE_RE.fullmatch(s)] if type(raw) is str else []
    return {'ts_ms': obj['ts_ms'], 'cycle': obj['cycle'], 'state': obj['state'],
            'last_error': ';'.join(codes) if codes else None, 'run_id': obj['run_id'],
            # valori grezzi della perdita giornaliera: filtrati (livelli fissi, numero) in _brain_status
            'daily_loss_level': obj.get('daily_loss_level'), 'daily_loss_pct': obj.get('daily_loss_pct')}


def _brain_state(paths: V3Paths, hb: dict | None, now_ms: int) -> str:
    if hb is None:
        return 'not_started'
    if hb['state'] == 'halted':
        return 'halted'
    if hb['state'] == 'paused' or _exists(paths.pause_flag_path):
        return 'paused'
    if now_ms - hb['ts_ms'] > _HEARTBEAT_STALE_MS:
        return 'stale'
    return 'running'


def _journal(paths: V3Paths) -> EventJournal | None:
    if not paths.run_id or not _exists(paths.journal_path):
        return None
    return EventJournal(paths.journal_path)


def _summary(paths: V3Paths):
    journal = _journal(paths)
    if journal is None:
        return None
    try:
        return build_summary(journal, 'brain', paths.run_id)
    except (ValueError, sqlite3.Error, OSError):
        return None


def _events(paths: V3Paths):
    journal = _journal(paths)
    if journal is None:
        return []
    try:
        return journal.list_run('brain', paths.run_id)
    except (ValueError, sqlite3.Error, OSError):
        return []


def _outcomes(paths: V3Paths):
    journal = _journal(paths)
    if journal is None:
        return ()
    try:
        return extract_outcomes(journal, 'brain', paths.run_id).outcomes
    except (ValueError, sqlite3.Error, OSError, RuntimeError):
        return ()


def _outcome_report(paths: V3Paths):
    """``(esiti, scartati, errore)``: come ``_outcomes`` ma SENZA nascondere nulla. ``scartati`` = ``(posizione, codice)``
    dei record che l'estrattore non ha potuto verificare; ``errore`` = codice breve se la lettura e' fallita (gli esiti
    sono allora vuoti per una ragione dichiarata, non perche' non ci siano chiusure)."""
    journal = _journal(paths)
    if journal is None:
        return (), (), 'journal_non_disponibile'
    try:
        rep = extract_outcomes(journal, 'brain', paths.run_id)
    except (ValueError, sqlite3.Error, OSError, RuntimeError) as exc:
        return (), (), (str(exc) if isinstance(exc, RuntimeError) and _CODE_RE.match(str(exc)) else type(exc).__name__)
    return rep.outcomes, tuple((s.position_id, s.code) for s in rep.skipped), None


def _spend(paths: V3Paths) -> dict | None:
    """Uses BudgetLedger's public read methods against a query-only connection.

    The normal constructor creates tables and enables WAL, so it is forbidden
    here. session_spend is process-local and cannot be recovered from disk;
    day/month use the persisted ledger only.
    """
    if not _exists(paths.budget_db_path):
        return None
    try:
        uri = Path(paths.budget_db_path).resolve().as_uri().replace('file://', 'file:') + '?mode=ro'
        with closing(sqlite3.connect(uri, uri=True)) as db:
            db.execute('PRAGMA query_only=ON')
            ledger = BudgetLedger.__new__(BudgetLedger)
            ledger._lock = threading.Lock()
            ledger._conn = db
            ledger._session_spend = {}  # not a real, persisted measurement
            day = ledger.daily_spend('deepseek')
            records = ledger.all_spend('deepseek')
            month_prefix = datetime.now(timezone.utc).strftime('%Y-%m')
            month = sum(r['units'] for r in records
                        if type(r.get('units')) is int and str(r.get('occurred_at', '')).startswith(month_prefix))
        limit = None
        try:
            limit = str(Decimal(load_default_config().daily_cap_units) / _MICRO_DOLLAR)
        except (ValueError, OSError):
            pass
        return {'day': str(Decimal(day) / _MICRO_DOLLAR),
                'day_limit': limit,
                'month': str(Decimal(month) / _MICRO_DOLLAR)}
    except (sqlite3.Error, OSError, TypeError, ValueError, KeyError):
        return None


_SYMBOL_RE = re.compile(r'^[A-Za-z0-9]{1,16}$')
_RECON_HB_MAX_AGE_S = 120
_RECON_MAX_SYMBOLS = 8


def _claim_reconciliation(state: dict, hb: dict | None) -> dict:
    """Sola lettura: stato SANITIZZATO dei claim di chiusura PAPER (nessun record grezzo, id o importo).

    ok = nessun claim irrisolto; pending = riconciliazione in corso; conflict = serve un intervento umano;
    unknown = dati non verificabili. Chiusura 'checkpointed' = nel conto ma non ancora provata nei registri.
    """
    out = {'state': 'unknown', 'pending_count': 0, 'conflict_count': 0, 'affected_symbols': [],
           'checkpointed_not_final': False}
    if not isinstance(state, dict) or not state:
        return out
    raw = state.get('paper_close_claims')
    if raw is None:
        raw = []
    if type(raw) is not list or any(not isinstance(c, dict) for c in raw):
        return out
    conflict = sum(1 for c in raw if c.get('status') == 'conflict')
    pending = len(raw) - conflict
    symbols = set()
    for c in raw:
        rec = c.get('rec')
        sym = rec.get('symbol') if isinstance(rec, dict) else None
        if type(sym) is str and _SYMBOL_RE.fullmatch(sym):
            symbols.add(sym.upper())
    # Il runner annota in heartbeat gli esiti dell'ultimo tentativo (un conflitto puo' non essere ancora su disco).
    claims_hb = hb.get('paper_close_claims') if isinstance(hb, dict) else None
    fresh = isinstance(hb, dict) and type(hb.get('age_s')) in (int, float) and hb['age_s'] < _RECON_HB_MAX_AGE_S
    if fresh and isinstance(claims_hb, dict):
        hb_conflict = claims_hb.get('conflict')
        if type(hb_conflict) is list:
            conflict = max(conflict, min(len(hb_conflict), 10_000))
    hb_pending = claims_hb.get('pending') if fresh and isinstance(claims_hb, dict) else None
    out['conflict_count'] = conflict
    out['pending_count'] = max(0, pending)
    out['affected_symbols'] = sorted(symbols)[:_RECON_MAX_SYMBOLS]
    out['checkpointed_not_final'] = bool(pending or conflict)
    out['state'] = 'conflict' if conflict else ('pending' if pending else 'ok')
    # Snapshot divergenti: l'heartbeat fresco dichiara claim in attesa ma lo stato su disco non ne mostra.
    # Non e' dimostrabile che sia tutto riconciliato: mai 'ok'.
    if out['state'] == 'ok' and type(hb_pending) is int and hb_pending > 0:
        out['state'] = 'unknown'
    return out


def _classic(portfolio_id: str, data_dir: str, now_s: float) -> dict:
    """Reuse desk_view's state, heartbeat, pause and performance readers."""
    state = dv.read_state(data_dir)
    hb = dv.read_heartbeat(data_dir, now=now_s)
    paused = dv.pause_requested(data_dir)
    main = state.get('main') or {}
    positions = main.get('positions') or {}
    if not isinstance(positions, dict):
        positions = {}
    margin = sum((Decimal(_safe_decimal((p or {}).get('total_margin', (p or {}).get('margin'))))
                  for p in positions.values() if isinstance(p, dict)), Decimal('0'))
    latest = state.get('last_prices_ms')
    last_ms = latest if type(latest) is int and latest > 0 else None
    if hb and hb.get('ts') is not None:
        try:
            hb_ms = int(Decimal(str(hb['ts'])) * 1000)
            last_ms = max(last_ms or 0, hb_ms) or None
        except (ValueError, TypeError, InvalidOperation):
            pass
    age = int(hb['age_s']) if hb and hb.get('age_s') is not None else None
    if not state and hb is None:
        mode = 'not_started'
    elif state.get('halt') is True or (hb or {}).get('halted') is True:
        mode = 'halted'
    elif paused:
        mode = 'paused'
    elif hb is None or not hb.get('age_s', float('inf')) < dv.HEARTBEAT_FRESH_S:
        mode = 'stale'
    else:
        mode = 'running'
    perf = dv.build_performance(data_dir, portfolio_id) if state else None
    # Desk's existing view is the authority for open positions / close capability.
    detail = dv.build_status(data_dir, 'hawk' if portfolio_id == 'falco' else 'bull', now=now_s)
    classic_positions = [
        {'symbol': p['symbol'], 'side': p.get('side'), 'leverage': p.get('leverage'),
         'entry': _safe_decimal(p.get('entry')), 'stop': _safe_decimal(p.get('sl')) if p.get('sl') is not None else None,
         'price': (_safe_decimal(p.get('price')) if p.get('price_source') != 'entry' else None),
         'price_source': p.get('price_source') if p.get('price_source') in ('live', 'bot', 'entry') else None,
         'margin': _safe_decimal(p.get('margin')), 'quantity': _safe_decimal(p.get('qty')),
         'take_profit': _safe_decimal(p.get('tp')) if p.get('tp') is not None else None,
         'liquidation': _safe_decimal(p.get('liq')) if p.get('liq') is not None else None,
         'trade_type': p.get('trade_type'), 'opened_at_ms': p.get('open_ms'),
         'unrealized_pnl': _safe_decimal(p.get('pnl')),
         'roi_pct': _safe_decimal(p.get('pnl_pct'))}
        for p in detail.get('positions', ()) if type(p) is dict and type(p.get('symbol')) is str
    ]
    # Keep the new page aligned with the existing classic trade history.
    recent = dv.build_trades(data_dir, limit=20) if state else []
    closed = [
        {'symbol': t.get('symbol'), 'side': t.get('side'), 'leverage': t.get('leverage'),
         'entry': _safe_decimal(t.get('entry_price')) if t.get('entry_price') is not None else None,
         'exit': _safe_decimal(t.get('exit_price')) if t.get('exit_price') is not None else None,
         'margin': _safe_decimal(t.get('margin')) if t.get('margin') is not None else None,
         'realized_pnl': _safe_decimal(t.get('pnl')) if t.get('pnl') is not None else None,
         'closed_at_ms': t.get('close_ms'), 'close_reason': str(t.get('close_reason') or '')[:120],
         'trade_type': t.get('trade_type'), 'partial': t.get('partial') is True,
         'closed_by': t.get('closed_by'),
         'manual_learning': (
             t.get('manual_learning')
             if t.get('manual_learning') in (
                 'profit_protection_example', 'loss_reduction_example', 'break_even_example')
             else _manual_learning_label(t.get('closed_by') == 'utente', t.get('pnl')))}

        for t in recent if type(t) is dict
    ]
    classic_name = 'hawk' if portfolio_id == 'falco' else 'bull'
    close_mode = detail.get('close_worker_mode', 'offline')
    # The maintenance sidecar and the running trading engine have unrelated stop monitors.
    # Never display the maintenance 1m model for a live 15m OHLC runner.
    if close_mode != 'exit_only' and (
            close_mode == 'classic_runner' or
            (hb is not None and (hb.get('stop_feed') is not None
                                 or hb.get('mode') in ('running', 'draining'))) or
            (not paused and bool(positions))):
        stop_health = running_stop_health(
            hb, classic_name, list(positions), now_s=now_s)
    else:
        stop_health = classic_stop_health(
            data_dir, classic_name, now_s=now_s,
            open_positions=len(positions), worker_mode=close_mode)
    return {'id': portfolio_id, 'kind': 'classic', 'state': mode,
            'stop_health': stop_health,
            'close_reconciliation': _claim_reconciliation(state, hb),
            'positions': classic_positions, 'closed_trades': closed,
            'can_close_position': detail.get('can_close_position') is True,
            'close_worker_mode': detail.get('close_worker_mode', 'offline'),
            'close_pending': detail.get('close_position_pending') or [],
            'close_all_pending': detail.get('close_all_pending') is True,
            'last_action': detail.get('last_action'),
            'open_positions': len(positions),
            'realized_pnl': _safe_decimal(perf['total_pnl'] if perf and perf.get('available') else 0),
            'margin_in_use': str(margin), 'last_event_ms': last_ms,
            'heartbeat_age_s': age,
            'equity': _safe_decimal(detail.get('equity')) if detail.get('available') else None,
            'cash': _safe_decimal(detail.get('cash')) if detail.get('available') else None,
            'day_pnl': _safe_decimal(detail.get('day_pnl')) if detail.get('available') else None,
            'unrealized_pnl': _safe_decimal(detail.get('unrealized_pnl')) if detail.get('available') else None,
            'start_equity': _safe_decimal(detail.get('start_equity')) if detail.get('available') else None,
            'total_closed': detail.get('total_closed', 0),
            'win_rate': _safe_decimal(perf.get('win_rate')) if perf and perf.get('available') else None}


def _public_brain_config(paths: V3Paths) -> dict:
    """Only a fixed, nonsecret whitelist from THIS run's RC84 config. Never mutate."""
    cfg = _json_read(paths.brain_config_path)
    if not isinstance(cfg, dict) or not isinstance(cfg.get('risk_policy'), dict):
        return {'available': False}
    risk = cfg['risk_policy']

    def finite_number(value):
        if value is None or isinstance(value, bool):
            return None
        try:
            number = Decimal(str(value))
            return str(number) if number.is_finite() else None
        except (InvalidOperation, TypeError, ValueError):
            return None

    def safe_int(value):
        return value if type(value) is int and 0 <= value <= 100000 else None

    return {
        'available': True,
        'run_id': paths.run_id,
        'initial_equity': finite_number(cfg.get('initial_equity')),
        'daily_cap_usd': finite_number(cfg.get('daily_cap_usd')),
        'cycle_minutes': safe_int(cfg.get('cycle_minutes')),
        'model': cfg.get('model') if cfg.get('model') in ('deepseek-flash', 'deepseek-chat', 'deepseek-reasoner') else None,
        'risk': {
            'minimum_equity': finite_number(risk.get('minimum_equity')),
            'min_leverage': safe_int(risk.get('min_leverage')),
            'max_leverage': safe_int(risk.get('max_leverage')),
            'max_position_margin_fraction': finite_number(risk.get('max_position_margin_fraction')),
            'max_total_margin_fraction': finite_number(risk.get('max_total_margin_fraction')),
            'max_open_risk_fraction': finite_number(risk.get('max_open_risk_fraction')),
            'max_loss_margin_fraction': finite_number(risk.get('max_loss_margin_fraction')),
        },
    }


def _brain_status(paths: V3Paths, now_ms: int) -> dict:
    hb = _heartbeat(paths)
    state = _brain_state(paths, hb, now_ms)
    events = _events(paths)
    decisions = [e for e in events if e.event.kind == 'brain_decision']
    last = decisions[-1] if decisions else None
    last_decision = None
    if last is not None:
        p = last.event.payload
        sources = p.get('sources') if type(p.get('sources')) is list else []
        # Include only fixed provenance tags from the last journaled decision.
        # This is not a forecast nor evidence of a profitable strategy.
        peer_used = [
            name for name, tag in (
                ('falco', 'falco:paper_position_observation'),
                ('toro', 'toro:paper_position_observation'))
            if tag in sources]
        last_decision = {
            'kind': p.get('kind'), 'status': p.get('status'), 'symbol': p.get('symbol'),
            'regime': p.get('regime'), 'strategy_id': p.get('strategy_id'),
            'ts_ms': last.event.occurred_at_ms,
            'peer_observations_used': peer_used}
    return {'state': state, 'run_id': paths.run_id or None,
            'heartbeat': ({k: hb[k] for k in ('ts_ms', 'cycle', 'state', 'last_error')}
                          if hb is not None else None),
            # perdita giornaliera dal battito del runner (livelli fissi ok/warn/halt/unknown; percentuale numerica)
            'daily_loss': ({'level': hb.get('daily_loss_level') if hb.get('daily_loss_level') in ('ok', 'warn', 'halt', 'unknown') else None,
                            'pct': hb.get('daily_loss_pct') if isinstance(hb.get('daily_loss_pct'), str)
                            and re.fullmatch(r'[0-9]{1,4}(\.[0-9])?', hb.get('daily_loss_pct')) else None}
                           if hb is not None else None),
            'paused': _exists(paths.pause_flag_path),
            'regime': last_decision['regime'] if last_decision else None,
            'last_decision': last_decision, 'spend': _spend(paths)}


# Soglie dell'Issue #113 (decisione del proprietario): raccolta per lo SHADOW e per valutare una promozione.
# Mostrate come avanzamento della RACCOLTA: la verifica dei dati avviene nel Dataset Builder, non qui.
SHADOW_THRESHOLD = {'examples': 300, 'days': 20}
PROMOTION_REVIEW_THRESHOLD = {'examples': 1000, 'days': 45}
_MEMORY_CACHE: dict = {}
_MEMORY_RECENT = 12


def _cycle_ms(paths: V3Paths):
    """Durata dello slot del runner (stessa di wiring.run_cycle), dalla sua configurazione; None se non leggibile."""
    from backend.v3.runner.config import load_runner_config
    if not paths.brain_config_path:
        return None
    try:
        with open(paths.brain_config_path, 'rb') as f:
            ms = load_runner_config(f.read()).cycle_ms
    except (OSError, ValueError, TypeError, KeyError):
        return None
    return ms if type(ms) is int and ms > 0 else None


def _duplicate_slot_decisions(decisions, cycle_ms):
    """Decisioni IN PIU' per (simbolo, slot): 0 atteso (deduplicazione per slot). None se lo slot non e' noto:
    mai un falso zero."""
    if cycle_ms is None:
        return None
    seen: dict = {}
    for r in decisions:
        k = (r.event.payload.get('symbol'), r.event.occurred_at_ms // cycle_ms)
        seen[k] = seen.get(k, 0) + 1
    return sum(n - 1 for n in seen.values() if n > 1)


def _memory(paths: V3Paths, now_ms: int) -> dict:
    """Memoria e apprendimento del Brain, in sola lettura dal journal. Nessun segreto, nessun testo del modello."""
    from backend.v3.decision_snapshot_v2 import SNAPSHOT_KIND
    from backend.v3.runner.decision_trace import trace_coverage
    journal = _journal(paths)
    if journal is None:
        return {'state': 'not_started', 'run_id': paths.run_id or None}
    try:
        key = (paths.journal_path, paths.run_id, journal.last_seq('brain', paths.run_id), paths.brain_config_path)
        if _MEMORY_CACHE.get('key') == key:
            return _MEMORY_CACHE['value']
        cov = trace_coverage(journal, paths.run_id)
        rows = journal.list_run('brain', paths.run_id)
        cycle_ms = _cycle_ms(paths)
    except (ValueError, sqlite3.Error, OSError):
        return {'state': 'unavailable', 'run_id': paths.run_id}
    verdict = dict(cov.invalid)
    verdict.update({d: 'missing' for d in cov.missing})
    snaps = {}
    for r in rows:
        if r.event.kind == SNAPSHOT_KIND and isinstance(r.event.payload, dict):
            snaps.setdefault(r.event.payload.get('decision_event_id'), r.event.payload)
    decisions = [r for r in rows if r.event.kind == 'brain_decision' and isinstance(r.event.payload, dict)]
    valid_days = {r.event.occurred_at_ms // 86_400_000 for r in decisions
                  if r.event.event_id not in verdict and cov.chain_ok is not False}
    theses = [p['thesis'] for p in snaps.values() if isinstance(p.get('thesis'), dict)]
    reentry = [p['anti_reentry'] for p in snaps.values() if isinstance(p.get('anti_reentry'), dict)]
    rules: dict = {}
    for a in reentry:
        if a.get('would_block') is True and isinstance(a.get('rule'), str):
            rules[a['rule']] = rules.get(a['rule'], 0) + 1
    recent = []
    for r in decisions[-_MEMORY_RECENT:][::-1]:
        p, sp = r.event.payload, snaps.get(r.event.event_id) or {}
        th = sp.get('thesis') if isinstance(sp.get('thesis'), dict) else None
        recent.append({'ts_ms': r.event.occurred_at_ms, 'symbol': p.get('symbol'), 'kind': p.get('kind'),
                       'status': p.get('status'), 'rationale': p.get('rationale'),
                       'link': 'chain_broken' if cov.chain_ok is False else verdict.get(r.event.event_id, 'valid'),
                       'reentry_index': th.get('reentry_index') if th else None,
                       'would_block': (sp.get('anti_reentry') or {}).get('would_block') if th else None})
    value = {
        'state': 'ok', 'run_id': paths.run_id, 'generated_at_ms': now_ms,
        'memory': {'decisions': cov.decisions, 'valid_links': cov.valid, 'coverage_pct': str(
                       (cov.ratio * 100).quantize(Decimal('0.1'))) if cov.decisions else None,
                   'chain_ok': cov.chain_ok, 'missing': len(cov.missing), 'invalid': len(cov.invalid),
                   'verdicts': dict(cov.verdicts), 'untraced_opens': len(cov.untraced_opens),
                   'no_trade': sum(1 for r in decisions if r.event.payload.get('kind') == 'NO_TRADE'),
                   # collaudo PAPER: decisioni duplicate nello stesso slot = 0 (None = durata dello slot non nota)
                   'duplicate_slot_decisions': _duplicate_slot_decisions(decisions, cycle_ms),
                   'slot_minutes': cycle_ms // 60_000 if cycle_ms else None,
                   # chiusure dell'operatore conservate come interventi, distinte dalle uscite automatiche
                   'manual_closes': sum(1 for r in rows if r.event.kind == 'paper_close'
                                        and isinstance(r.event.payload, dict) and r.event.payload.get('reason') == 'manual'),
                   'automatic_closes': sum(1 for r in rows if r.event.kind == 'paper_close'
                                           and isinstance(r.event.payload, dict)
                                           and r.event.payload.get('reason') not in (None, 'manual'))},
        'theses': {'mode': reentry[-1].get('mode') if reentry else None, 'enforce_active': any(
                       a.get('mode') == 'enforce' for a in reentry),
                   'opens_with_thesis': len(theses), 'distinct_theses': len({t.get('thesis_id') for t in theses}),
                   'reentries': sum(1 for t in theses if (t.get('reentry_index') or 1) > 1),
                   'would_block': sum(rules.values()), 'rules': rules},
        'learning': {'valid_examples_collected': cov.valid if cov.chain_ok is not False else 0,
                     'distinct_days': len(valid_days), 'shadow_threshold': SHADOW_THRESHOLD,
                     'promotion_review_threshold': PROMOTION_REVIEW_THRESHOLD,
                     'inputs_verified': 0, 'verification': 'dataset_builder',
                     'training_authorized': False, 'model_active': False},
        'recent': recent,
    }
    _MEMORY_CACHE.update(key=key, value=value)
    return value


def _overview(paths: V3Paths, now_ms: int) -> dict:
    now_s = now_ms / 1000
    entries = [_classic('falco', paths.falco_data_dir, now_s),
               _classic('toro', paths.toro_data_dir, now_s)]
    s = _summary(paths)
    hb = _heartbeat(paths)
    state = _brain_state(paths, hb, now_ms)
    n_closed = len(s.closed_trades) if s is not None else 0
    wins = sum(1 for t in s.closed_trades if t.realized_pnl > 0) if s is not None else 0
    # The journal cannot mark open positions; show settled book equity separately.
    book = brain_book_metrics(
        journal=_journal(paths), summary=s, run_id=paths.run_id,
        config_path=paths.brain_config_path, now_ms=now_ms)
    # Sanitize peer data for visual inspection only: NEVER issue trading instructions
    # or pretend this is already wired into the Brain analyst prompt.
    peers = [
        {'portfolio_id': p['id'], 'state': p['state'],
         'open_positions': p['open_positions'],
         'day_pnl': p.get('day_pnl'),
         'last_event_ms': p.get('last_event_ms')}
        for p in entries
    ]
    entries.append({'id': 'brain', 'kind': 'brain', 'state': state,
                    'open_positions': len(s.open_positions) if s is not None else 0,
                    'realized_pnl': str(s.realized_pnl) if s is not None else '0',
                    'margin_in_use': str(s.margin_in_use) if s is not None else '0',
                    'total_closed': n_closed,
                    'win_rate': str((Decimal(wins) * 100 / n_closed).quantize(Decimal('0.1'))) if n_closed else None,
                    'last_event_ms': s.last_event_ms if s is not None else None,
                    'heartbeat_age_s': max(0, (now_ms - hb['ts_ms']) // 1000) if hb else None,
                    'equity': book['equity'],
                    'settled_equity': book['settled_equity'],
                    'start_equity': book['start_equity'],
                    'equity_basis': book['equity_basis'],
                    'day_pnl': book['day_pnl'],
                    'pnl_day_timezone': book['pnl_day_timezone'],
                    'peer_observations': peers,
                    'peer_observations_mode': 'display_only_not_ai_input',
                    'manual_close_allowed': _brain_single_close_ready(paths, now_ms)})
    from backend.v3.cutover_gate import classic_single_close_enabled
    return {'generated_at_ms': now_ms, 'portfolios': entries,
            'cutover_readonly': os.environ.get('V3_CUTOVER_READONLY', '0') == '1',
            'classic_single_close_allowed': classic_single_close_enabled(os.environ),
            'brain_single_close_allowed': _brain_single_close_ready(paths, now_ms)}


def _scoreboard(paths: V3Paths, now_ms: int) -> dict:
    outcomes = list(_outcomes(paths))
    scores = []
    for regime in sorted({o.decision_regime for o in outcomes if o.decision_regime in REGIMES}):
        scores.append(build_scoreboard(outcomes, regime=regime, params=load_default_params()))
    return {'generated_at_ms': now_ms, 'regimes': scores}


async def _ticker_mark(get_ticker, pos):
    """Return a real price mark and unrealized PnL together, or two unknowns.

    In particular NEVER pass off entry price as the latest traded price.
    """
    if get_ticker is None:
        return None, None
    try:
        result = get_ticker(pos.symbol)
        if asyncio.iscoroutine(result):
            result = await asyncio.wait_for(result, timeout=4)
        last = Decimal(str(result['price']))
        if not last.is_finite() or last <= 0:
            return None, None
        return str(last), str((last - pos.fill_price) * pos.quantity * pos.side)
    except Exception:
        return None, None


async def _ticker_pnl(get_ticker, pos):
    """Keep the existing private PnL helper available to other callers."""
    return (await _ticker_mark(get_ticker, pos))[1]


async def _trades(paths: V3Paths, limit: int, get_ticker, offset: int = 0) -> dict:
    raw_outcomes, skipped, outcomes_error = _outcome_report(paths)
    all_outcomes = sorted(raw_outcomes, key=lambda o: o.closed_at_ms, reverse=True)
    if type(offset) is not int or offset < 0:
        raise ValueError('invalid_trade_history_offset')
    total_closed = len(all_outcomes)
    win_count = sum(o.realized_pnl > 0 for o in all_outcomes)
    loss_count = sum(o.realized_pnl < 0 for o in all_outcomes)
    outcomes = all_outcomes[offset:offset + limit]
    closed = [{'position_id': o.position_id, 'symbol': o.symbol, 'side': o.side,
               'strategy_id': o.strategy_id or None, 'strategy_origin': o.strategy_origin or None,
               'regime': o.decision_regime or None, 'net_bp': str(o.net_bp),
               'exit_reason': o.exit_reason, 'hold_ms': o.hold_ms,
               'leverage': o.leverage, 'margin': str(o.margin_used),
               'entry': str(o.entry_price), 'exit': str(o.exit_price),
               'fees': str(o.fees), 'realized_pnl': str(o.realized_pnl),
               'manual_learning': _manual_learning_label(o.is_manual, o.realized_pnl),
               'closed_at_ms': o.closed_at_ms} for o in outcomes]
    summary = _summary(paths)
    events = _events(paths)
    decisions = {s.event.event_id: s.event.payload for s in events if s.event.kind == 'brain_decision'}
    labels = {}
    for s in events:
        if s.event.kind == 'paper_open':
            p = s.event.payload
            d = decisions.get(p.get('decision_event_id'), {})
            labels[p.get('position_id')] = d.get('strategy_id')
    opened = []
    for pos in summary.open_positions if summary is not None else ():
        mark, pnl = await _ticker_mark(get_ticker, pos)
        roi = (str(Decimal(pnl) / pos.margin_used * 100)
               if pnl is not None and pos.margin_used > 0 else None)
        opened.append({'position_id': pos.position_id, 'symbol': pos.symbol, 'side': pos.side,
                       'entry': str(pos.fill_price), 'stop': str(pos.stop_price),
                       'price': mark, 'price_source': 'ticker' if mark is not None else None,
                       'margin': str(pos.margin_used), 'quantity': str(pos.quantity),
                       'opened_at_ms': pos.opened_at_ms,
                       'leverage': pos.leverage, 'strategy_id': labels.get(pos.position_id),
                       'unrealized_pnl': pnl, 'roi_pct': roi})
    return {'open_positions': opened, 'closed_trades': closed,
            'total_closed': total_closed, 'win_count': win_count,
            'loss_count': loss_count, 'break_even_count': total_closed - win_count - loss_count,
            'offset': offset, 'has_more': offset + len(closed) < total_closed,
            # esiti NON verificati: un record scartato o un errore di lettura non diventano mai "nessuna chiusura"
            'outcomes_skipped': [{'position_id': p, 'code': c} for p, c in skipped],
            'outcomes_error': outcomes_error,
            'close_pending': _close_inflight(paths)}


def _brain_single_close_ready(paths: V3Paths, now_ms: int) -> bool:
    """Fail closed until a genuine Brain PAPER exit-sidecar owns this exact run.

    The main Brain AI heartbeat is *not* sufficient. In particular, the
    currently prepared Brain run has no owner and remains safely disabled.
    """
    if (not brain_single_close_enabled(os.environ) or type(now_ms) is not int
            or now_ms <= 0 or not paths.run_id or not paths.journal_path
            or not paths.close_request_path or not paths.close_result_path
            or not paths.pause_flag_path or not paths.brain_config_path):
        return False
    try:
        root = Path(paths.journal_path).parent
        if not root.is_absolute() or root.is_symlink() or not root.is_dir():
            return False
        expected = (
            (paths.journal_path, "journal.db"),
            (paths.close_request_path, "close_request.json"),
            (paths.close_result_path, "close_result.json"),
            (paths.pause_flag_path, "pause.flag"),
            (paths.brain_config_path, "runner_config.json"),
        )
        if any(Path(value) != root / name for value, name in expected):
            return False
        if any((root / name).is_symlink() for name in ("journal.db", "runner_config.json")):
            return False
        if not (root / "journal.db").is_file() or not (root / "runner_config.json").is_file():
            return False
        return exit_service_healthy(data_dir=root, run_id=paths.run_id, now_ms=now_ms)
    except (OSError, TypeError, ValueError):
        return False


def _close_error(status: int, code: str, message: str) -> HTTPException:
    """Stable machine code + clear Italian message; never leak server paths."""
    return HTTPException(status_code=status, detail={'code': code, 'message': message},
                         headers={'Cache-Control': 'no-store'})


def _close_body(body: object) -> tuple[str | None, bool]:
    """Only one exact shape: {'position_id': id} OR {'all': true}."""
    if type(body) is not dict:
        raise _close_error(422, 'richiesta_non_valida', 'Richiesta di chiusura non valida.')
    if set(body) == {'all'} and body['all'] is True:
        return None, True
    if (set(body) == {'position_id'} and type(body['position_id']) is str
            and _POSITION_RE.fullmatch(body['position_id'])):
        return body['position_id'], False
    raise _close_error(422, 'richiesta_non_valida', 'Indica una posizione valida o conferma Chiudi tutte.')


def _close_request(paths: V3Paths, body: object, now_ms: int) -> dict:
    """Validate first; atomically publish one PAPER-only command file.

    A directory flock serializes requests from multiple backend workers without
    creating a second persistent control file. The runner consumes the request.
    """
    position_id, close_all = _close_body(body)
    if brain_single_close_enabled(os.environ):
        if close_all:
            raise _close_error(423, 'solo_chiusura_singola',
                               'In modalità PAPER puoi chiudere una posizione Brain alla volta.')
        if not _brain_single_close_ready(paths, now_ms):
            raise _close_error(409, 'servizio_uscita_non_pronto',
                               'Il servizio di uscita PAPER del Brain non è pronto.')
    else:
        # Existing runner-owned protocol outside the limited cutover.
        # The AI heartbeat alone never unlocks the PAPER cutover flag.
        hb = _heartbeat(paths)
        if (hb is None or not paths.journal_path or not paths.run_id or
                not _exists(paths.journal_path) or now_ms - hb['ts_ms'] > _HEARTBEAT_STALE_MS
                or hb['ts_ms'] > now_ms + _CLOSE_RESULT_MAX_AGE_MS
                or hb['run_id'] != paths.run_id):
            raise _close_error(409, 'brain_non_risponde',
                               'Il Brain non risponde: riprova quando è collegato.')
    summary = _summary(paths)
    if summary is None:
        raise _close_error(409, 'brain_non_risponde', 'Il registro del Brain non è disponibile.')
    open_ids = {p.position_id for p in summary.open_positions}
    if close_all:
        if not open_ids:
            raise _close_error(409, 'nessuna_posizione', 'Non ci sono posizioni aperte da chiudere.')
    elif position_id not in open_ids:
        raise _close_error(404, 'posizione_non_aperta', 'La posizione non è più aperta.')
    if not paths.close_request_path:
        raise _close_error(409, 'brain_non_risponde', 'Il canale di chiusura del Brain non è configurato.')
    target = Path(paths.close_request_path)
    payload = {'ts_ms': now_ms, 'all': True} if close_all else {'ts_ms': now_ms, 'position_ids': [position_id]}
    tmp_name = None
    try:
        with _CLOSE_LOCK:
            # A lock on the existing directory (Linux) also coordinates distinct uvicorn workers.
            dirfd = os.open(str(target.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
            try:
                fcntl.flock(dirfd, fcntl.LOCK_EX)
                if target.exists() or (target.parent / '.close_request.work').exists():
                    raise _close_error(409, 'richiesta_in_corso', 'Una chiusura è già in corso.')
                fd, tmp_name = tempfile.mkstemp(prefix='.close_request.', suffix='.tmp', dir=target.parent)
                with os.fdopen(fd, 'w', encoding='utf-8') as writer:
                    json.dump(payload, writer, sort_keys=True)
                    writer.flush()
                    os.fsync(writer.fileno())
                os.replace(tmp_name, target)
                tmp_name = None
            finally:
                fcntl.flock(dirfd, fcntl.LOCK_UN)
                os.close(dirfd)
    except HTTPException:
        raise
    except OSError:
        raise _close_error(409, 'brain_non_risponde', 'Impossibile inviare la richiesta al Brain.') from None
    finally:
        if tmp_name is not None:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
    return {'ok': True, 'pending': True, 'ts_ms': now_ms}



def _close_inflight(paths: V3Paths) -> bool:
    if not paths.close_request_path:
        return False
    target = Path(paths.close_request_path)
    return target.is_file() or (target.parent / '.close_request.work').is_file()


def _close_result(paths: V3Paths, now_ms: int) -> dict:
    """Display only recent sanitized engine results; do not echo arbitrary file text."""
    raw = _json_read(paths.close_result_path)
    result = None
    if raw is not None:
        req_ts, done_ms = raw.get('request_ts_ms'), raw.get('done_ms')
        closed, failed, status = raw.get('closed'), raw.get('failed'), raw.get('status')
        valid = (type(req_ts) is int and 0 < req_ts <= now_ms + _CLOSE_RESULT_MAX_AGE_MS
                 and now_ms - req_ts <= _CLOSE_RESULT_MAX_AGE_MS
                 and type(done_ms) is int and done_ms >= 0
                 and type(status) is str and status in _CLOSE_RESULT_STATUSES
                 and type(closed) is list and type(failed) is list
                 and all(type(i) is str and _POSITION_RE.fullmatch(i) for i in closed)
                 and all(type(pair) is list and len(pair) == 2
                         and type(pair[0]) is str and (pair[0] == '*' or _POSITION_RE.fullmatch(pair[0]))
                         and type(pair[1]) is str and _CODE_RE.fullmatch(pair[1]) for pair in failed))
        if valid:
            result = {'request_ts_ms': req_ts, 'done_ms': done_ms, 'status': status,
                      'closed': closed, 'failed': failed}
    return {'result': result, 'pending': _close_inflight(paths)}


COMPARE_CLOSE_WALLETS = ('falco_evoluto', 'brain_scalp')   # stessi nomi del bridge (close_bridge_server.EXTRA_WALLETS)


def _compare_run_paths(name: str) -> V3Paths | None:
    """Percorsi della run ``name`` del confronto (solo i portafogli con chiusura manuale prevista)."""
    if name not in COMPARE_CLOSE_WALLETS:
        return None
    from backend.v3.compare_view import runs_from_env
    ref = next((r for r in runs_from_env(os.environ) or [] if r.name == name), None)
    if ref is None:
        return None
    root = ref.dir
    return V3Paths(journal_path=str(root / 'journal.db'), run_id=ref.run_id, budget_db_path=str(root / 'budget.db'),
                   heartbeat_path=str(root / 'heartbeat.json'), pause_flag_path=str(root / 'pause.flag'),
                   falco_data_dir='', toro_data_dir='', close_request_path=str(root / 'close_request.json'),
                   close_result_path=str(root / 'close_result.json'),
                   brain_config_path=str(root / 'runner_config.json'))


def make_router(require_session: Callable, paths: V3Paths, get_ticker=None) -> APIRouter:
    """Create session-gated dashboard and PAPER-only manual-close endpoints."""
    if type(paths) is not V3Paths:
        raise ValueError('invalid_paths')
    router = APIRouter(prefix='/api/v3')

    # Storico Arena (codice di lettura copiato dal ramo dell'Arena @ 3dd6aa5, invariato). Opt-in, sessione obbligatoria,
    # solo GET: nessun servizio avviato, nessun ordine, nessuna scrittura. La chiusura manuale dell'Arena NON e' portata.
    arena_day = os.environ.get('V3_ARENA_TRIAL_DAY', '')
    if (os.environ.get('V3_ARENA_READONLY_ENABLED') == '1'
            and os.environ.get('DESK_MODE') == 'paper'
            and os.environ.get('TRADING_MODE') == 'paper'
            and re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', arena_day)):
        from backend.v3.arena.trial_plan import build_trial_plan
        from backend.v3.arena.read_router import make_arena_router
        try:
            arena_date = datetime.strptime(arena_day, '%Y-%m-%d').date()
        except ValueError:
            arena_date = None
        if arena_date is not None:
            router.include_router(make_arena_router(
                require_session, build_trial_plan(arena_date, root=Path(os.environ.get('V3_ARENA_ROOT') or '/opt/superbot-ai-arena-paper')),
                enabled=True, nested=True))

    @router.get('/overview')
    def overview(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _overview(paths, int(time.time() * 1000))

    @router.get('/brain/config')
    def brain_config(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _public_brain_config(paths)

    @router.get('/compare')
    def compare_runs(response: Response, session=Depends(require_session)):
        # Confronto PAPER Falco Evoluto / Brain Scalp: sola lettura delle run in V3_COMPARE_RUNS (assente = non disponibile)
        response.headers['Cache-Control'] = 'no-store'
        from backend.v3.compare_view import compare
        return compare(os.environ, int(time.time() * 1000))

    @router.post('/compare/{name}/close')
    async def compare_close(name: str, request: Request, response: Response, session=Depends(require_session)):
        # Chiusura manuale SINGOLA di una posizione della run ``name`` (Falco Evoluto o Brain Scalp), mai globale.
        response.headers['Cache-Control'] = 'no-store'
        run_paths = _compare_run_paths(name)
        if run_paths is None:
            raise _close_error(404, 'portafoglio_sconosciuto', 'Portafoglio non disponibile.')
        try:
            body = await request.json()
        except (ValueError, UnicodeError):
            body = None
        position_id, close_all = _close_body(body)
        if close_all:
            raise _close_error(423, 'solo_chiusura_singola', 'Puoi chiudere una sola posizione PAPER alla volta.')
        now = int(time.time() * 1000)
        if os.environ.get('V3_CUTOVER_READONLY') == '1':
            if not brain_single_close_enabled(os.environ):
                raise _close_error(423, 'solo_lettura', 'Chiusura PAPER non abilitata.')
            if not _brain_single_close_ready(run_paths, now):
                raise _close_error(409, 'servizio_uscita_non_pronto',
                                   'Il servizio di uscita PAPER di questo portafoglio non è pronto.')
            try:
                return send_single_close(name, position_id)
            except CloseBridgeError as error:
                raise _close_error(error.status, 'bridge_non_disponibile', error.message) from None
        return _close_request(run_paths, body, now)

    # App PAPER (Trade, Performance, Archivio): SOLO GET, sessione obbligatoria, ogni dato dal journal della SUA run.
    @router.get('/compare/{name}/trades')
    async def compare_trades(name: str, response: Response, limit: int = Query(100, ge=1, le=500),
                             offset: int = Query(0, ge=0, le=1000000), session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        run_paths = _compare_run_paths(name)
        if run_paths is None:
            raise HTTPException(status_code=404, detail='portafoglio_sconosciuto')
        from backend.v3.paper_app_view import enrich_trades
        data = await _trades(run_paths, limit, get_ticker, offset)
        return dict(enrich_trades(data, Path(run_paths.journal_path).parent, run_paths.run_id),
                    name=name, run_id=run_paths.run_id, generated_at_ms=int(time.time() * 1000))

    @router.get('/compare/{name}/performance')
    def compare_performance(name: str, response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        run_paths = _compare_run_paths(name)
        if run_paths is None:
            raise HTTPException(status_code=404, detail='portafoglio_sconosciuto')
        from backend.v3.paper_app_view import performance
        return dict(performance(Path(run_paths.journal_path).parent, run_paths.run_id, int(time.time() * 1000)),
                    name=name)

    @router.get('/paper-archive')
    def paper_archive(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        from backend.v3.paper_app_view import archive_index
        return archive_index(os.environ, int(time.time() * 1000))

    @router.get('/paper-archive/{key}')
    def paper_archive_run(key: str, response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        from backend.v3.paper_app_view import archive_detail
        data = archive_detail(os.environ, key, int(time.time() * 1000))
        if data is None:
            raise HTTPException(status_code=404, detail='run_archiviata_sconosciuta')
        return data

    @router.get('/compare/{name}/close-result')
    def compare_close_result(name: str, response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        run_paths = _compare_run_paths(name)
        if run_paths is None:
            raise _close_error(404, 'portafoglio_sconosciuto', 'Portafoglio non disponibile.')
        return _close_result(run_paths, int(time.time() * 1000))

    @router.get('/brain/status')
    def brain_status(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _brain_status(paths, int(time.time() * 1000))

    @router.get('/brain/scoreboard')
    def brain_scoreboard(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _scoreboard(paths, int(time.time() * 1000))

    @router.get('/brain/memory')
    def brain_memory(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _memory(paths, int(time.time() * 1000))

    @router.get('/brain/trades')
    async def brain_trades(response: Response, limit: int = Query(50, ge=1, le=200),
                           offset: int = Query(0, ge=0, le=1000000),
                           session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return await _trades(paths, limit, get_ticker, offset)

    @router.post('/brain/close')
    async def brain_close(request: Request, response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        try:
            body = await request.json()
        except (ValueError, UnicodeError):
            body = None
        if os.environ.get('V3_CUTOVER_READONLY') == '1':
            if not brain_single_close_enabled(os.environ):
                raise _close_error(423, 'solo_lettura',
                                   'Chiusura PAPER non abilitata.')
            # Bulk closes must remain forbidden even if a frontend is changed.
            position_id, close_all = _close_body(body)
            if close_all:
                raise _close_error(423, 'solo_chiusura_singola',
                                   'Puoi chiudere una sola posizione PAPER alla volta.')
            try:
                return send_single_close('brain', position_id)
            except CloseBridgeError as error:
                raise _close_error(error.status, 'bridge_non_disponibile',
                                   error.message) from None
        return _close_request(paths, body, int(time.time() * 1000))

    @router.get('/brain/close-result')
    def brain_close_result(response: Response, session=Depends(require_session)):
        response.headers['Cache-Control'] = 'no-store'
        return _close_result(paths, int(time.time() * 1000))

    return router
