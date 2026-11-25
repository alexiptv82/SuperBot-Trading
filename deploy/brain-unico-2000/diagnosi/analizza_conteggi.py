"""Analisi in SOLA LETTURA (root) dei conteggi di una run: perche' compare e trades possono dare numeri diversi.

Nessuna scrittura nella run, nessun servizio toccato. Il journal si copia con l'API di backup di SQLite (aperto in
``mode=ro``): snapshot CONSISTENTE; tutte le analisi lavorano sulla copia. Poi una prova di STABILITA' legge il journal
vivo piu' volte (sempre in sola lettura) per distinguere una differenza contabile reale da una lettura non atomica.

Per la run indicata riporta:
  1. catena del journal (conteggio, testa) e conteggio degli eventi per tipo;
  2. cronologia compatta per posizione: aperture (quote, versione di strategia), secondi ingressi, riduzioni, chiusure
     (motivo, prezzo, P&L, id evento, presenza di ``exit_meta``), stop spostati, uscite in ritardo;
  3. riepilogo (``build_summary``): chiusure, posizioni aperte, P&L realizzato;
  4. esiti (``extract_outcomes``): validi, SCARTATI con codice, posizione e campi dell'evento scartato, aperti;
  5. vista compare (``read_run``): trade distinti (``closed``), chiusure (``closes``), P&L, commissioni;
  6. confronto fra le quattro fonti (eventi, riepilogo, esiti, compare) con la somma del P&L e delle commissioni;
  7. stabilita': N letture del journal vivo (intervallo breve): valori distinti ed eccezioni.
Scrive un rapporto JSON (``--out``, permessi 600) e stampa un riepilogo senza importi di conti reali.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sqlite3
import sys
import tempfile
import time
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

D = Decimal


def iso(ms):
    return time.strftime("%d/%m %H:%M:%S", time.gmtime(int(ms) / 1000))


def snapshot(db: Path, dst: Path) -> None:
    src = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=30)
    out = sqlite3.connect(str(dst))
    with out:
        src.backup(out)
    src.close()
    out.close()


def raw_rows(db: Path) -> list[dict]:
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=30)
    try:
        rows = c.execute("SELECT seq, event_id, kind, occurred_at_ms, source, payload_json FROM v3_events "
                         "ORDER BY seq").fetchall()
    finally:
        c.close()
    return [{"seq": s, "id": i, "kind": k, "t": t, "src": so, "p": json.loads(pj)} for s, i, k, t, so, pj in rows]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--owner", default="")
    ap.add_argument("--samples", type=int, default=60)
    ap.add_argument("--interval", type=float, default=0.25)
    a = ap.parse_args(argv)
    from backend.v3.compare_view import RunRef, read_run
    from backend.v3.dashboard import build_summary
    from backend.v3.events import EventJournal
    from backend.v3.outcomes import extract_outcomes

    run = Path(a.run_dir)
    tmp = Path(tempfile.mkdtemp(prefix="analizza-"))
    rep: dict = {"run_id": a.run_id, "generated": iso(time.time() * 1000)}
    try:
        snap_dir = tmp / "snap"
        snap_dir.mkdir()
        snapshot(run / "journal.db", snap_dir / "journal.db")
        shutil.copy2(run / "runner_config.json", snap_dir / "runner_config.json")
        j = EventJournal(str(snap_dir / "journal.db"))
        count, head = j.verify_chain()
        rep["chain"] = {"count": count, "head": head}
        rows = raw_rows(snap_dir / "journal.db")
        rep["kinds"] = Counter(r["kind"] for r in rows).most_common()

        # 2. cronologia per posizione
        pos: dict = defaultdict(list)
        for r in rows:
            p = r["p"]
            if r["kind"] in ("paper_open", "paper_add", "paper_reduce", "paper_close", "stop_move", "exit_late"):
                line = {"seq": r["seq"], "time": iso(r["t"]), "kind": r["kind"], "event_id": r["id"],
                        "src": r["src"], "keys": sorted(p)}
                if r["kind"] == "paper_open":
                    line.update(symbol=p.get("symbol"), side=p.get("side"), qty=p.get("quantity"), leg=p.get("leg"),
                                decision=p.get("decision_event_id"), version=(p.get("strategy") or {}).get("version"),
                                margin=p.get("margin_used"), leverage=p.get("leverage"), stop=p.get("stop_price"))
                elif r["kind"] in ("paper_reduce", "paper_close"):
                    line.update(reason=p.get("reason"), stop_kind=p.get("stop_kind"), qty=p.get("quantity"),
                                entry=p.get("entry_price"), exit=p.get("exit_price"), gross=p.get("gross_pnl"),
                                fees=p.get("fees"), net=p.get("realized_pnl"), margin=p.get("margin_used"),
                                held_ms=p.get("held_ms"), exit_meta=p.get("exit_meta"),
                                decision=p.get("decision_event_id"))
                elif r["kind"] == "paper_add":
                    line.update(fill=p.get("fill_price"), qty=p.get("quantity"), new_qty=p.get("new_quantity"))
                else:
                    line.update(stop=p.get("stop_price"), reason=p.get("reason"), delay_ms=p.get("delay_ms"))
                pos[p.get("position_id")].append(line)
        rep["positions"] = {str(k)[:8]: v for k, v in pos.items()}

        # 3-5. riepilogo, esiti, compare
        s = build_summary(j, "brain", a.run_id)
        rep["summary"] = {"closed_trades": len(s.closed_trades), "open": len(s.open_positions),
                          "realized": str(s.realized_pnl),
                          "open_positions": [{"id": p.position_id[:8], "symbol": p.symbol, "version": p.strategy_version,
                                              "adds": p.adds, "reduces": p.reduces} for p in s.open_positions]}
        er = extract_outcomes(j, "brain", a.run_id)
        by_seq = {r["seq"]: r for r in rows}
        skipped = []
        evs = {e.event.event_id: e for e in j.list_run("brain", a.run_id)}
        for sk in er.skipped:
            hit = [e for e in evs.values() if e.event.payload.get("position_id") == sk.position_id
                   and e.event.kind in ("paper_open", "paper_close", "paper_reduce")]
            skipped.append({"position": sk.position_id[:8], "code": sk.code,
                            "events": [(h.seq, h.event.kind, h.event.event_id[:24],
                                        sorted(h.event.payload)) for h in hit]})
        rep["outcomes"] = {"valid": len(er.outcomes), "skipped": skipped, "open_ids": len(er.open_position_ids),
                           "net": str(sum((o.realized_pnl for o in er.outcomes), D(0))),
                           "fees": str(sum((o.fees for o in er.outcomes), D(0)))}
        v = read_run(RunRef("brain_scalp", "Brain", snap_dir, a.run_id), int(time.time() * 1000))
        rep["compare"] = {k: v.get(k) for k in ("available", "closed", "closes", "wins", "losses", "net_pnl", "fees",
                                                "settled_equity", "reason")}

        # 6. confronto delle fonti
        ev_closes = [r for r in rows if r["kind"] in ("paper_close", "paper_reduce")]
        rep["confronto"] = {
            "eventi_chiusura(close+reduce)": len(ev_closes),
            "eventi_close": sum(1 for r in ev_closes if r["kind"] == "paper_close"),
            "eventi_reduce": sum(1 for r in ev_closes if r["kind"] == "paper_reduce"),
            "riepilogo.closed_trades": len(s.closed_trades), "esiti_validi": len(er.outcomes),
            "esiti_scartati": len(er.skipped), "compare.closes": v.get("closes"), "compare.closed(trade distinti)": v.get("closed"),
            "pnl_eventi": str(sum((D(str(r["p"].get("realized_pnl", 0))) for r in ev_closes), D(0))),
            "pnl_riepilogo": str(s.realized_pnl), "pnl_esiti": rep["outcomes"]["net"], "pnl_compare": v.get("net_pnl"),
            "fees_eventi": str(sum((D(str(r["p"].get("fees", 0))) for r in ev_closes), D(0))),
            "fees_esiti": rep["outcomes"]["fees"], "fees_compare": v.get("fees")}
        c = rep["confronto"]
        rep["coerente"] = (c["eventi_chiusura(close+reduce)"] == c["riepilogo.closed_trades"] == c["esiti_validi"]
                           == c["compare.closes"] and c["esiti_scartati"] == 0)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # 7. stabilita' sul journal VIVO (sola lettura): l'ultimo conteggio puo' variare solo se la run scrive davvero
    live = EventJournal(str(run / "journal.db"))
    seen, errs, series = Counter(), Counter(), []
    for i in range(max(1, a.samples)):
        t0 = time.time()
        try:
            sm = build_summary(live, "brain", a.run_id)
            eo = extract_outcomes(live, "brain", a.run_id)
            key = (len(sm.closed_trades), len(eo.outcomes), len(eo.skipped))
            seen[key] += 1
            series.append((round(t0 % 1000, 2), key))
        except Exception as exc:                              # noqa: BLE001
            errs[type(exc).__name__ + ": " + str(exc)[:80]] += 1
        time.sleep(a.interval)
    rep["stabilita"] = {"letture": a.samples, "valori_distinti(chiusure_riepilogo, esiti, scartati)": seen.most_common(),
                        "errori": errs.most_common(),
                        "tutte_uguali": len(seen) == 1 and not errs,
                        "riepilogo_ed_esiti_sempre_uguali": all(k[0] == k[1] for k in seen)}
    out = Path(a.out)
    out.write_text(json.dumps(rep, indent=1, default=str))
    out.chmod(0o600)
    if a.owner:
        shutil.chown(out, a.owner, a.owner)
    c = rep["confronto"]
    print("ANALISI_CATENA=" + json.dumps(rep["chain"]))
    print("ANALISI_CONFRONTO=" + json.dumps(c))
    print("ANALISI_SCARTATI=" + json.dumps([(x["position"], x["code"]) for x in rep["outcomes"]["skipped"]]))
    print("ANALISI_COERENTE=" + str(rep["coerente"]))
    print("ANALISI_STABILITA=" + json.dumps(rep["stabilita"]))
    print("ANALISI_RAPPORTO=" + str(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
