"""X2 - livello strategico AI: tre configurazioni sullo STESSO motore, misurate sugli stessi punti di decisione.

    A  QUANT    nessun modello: decide ``X2Engine`` (valore atteso, profili, protezione dei profitti).
    B  OPUS     Opus riceve il quadro compatto del mercato e dei candidati e restituisce un verdetto strutturato.
    C  FABLE    come B, con Fable.                         R  DEEPSEEK  riferimento comparativo e ritorno.

Che cosa puo' fare lo stratega: confermare o contestare un candidato, scegliere LONG / SHORT / NO_TRADE, proporre un
ingresso su un mercato senza candidato, indicare la modalita' d'ingresso e una convinzione (0-1) che orienta il profilo
di rischio (Selettivo / Dinamico / Offensivo). Che cosa NON puo' fare: decidere stop, dimensione o leva, superare i
tetti, aggirare il RiskManager. Lo stop di un ingresso proposto dall'AI e' quello deterministico delle strategie.

Se il modello non risponde o risponde male il verdetto e' VUOTO: il motore quantitativo prosegue da solo con il proprio
rischio (nessun dimezzamento automatico). Il motore non dipende mai da una chiamata.

Questo modulo e' puro: costruisce il quadro, valida il verdetto, tiene il tabellone ombra (Ghost) e il budget
cumulativo. La chiamata al fornitore e' una funzione ``strategist(brief) -> testo`` iniettata da fuori (in laboratorio
uno stub; in PAPER il trasporto misurato del runner, solo dopo autorizzazione della spesa)."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from math import sqrt
from typing import Callable, Optional

from backend.v3.x2.strategies import ENTRY_MODES, LIMIT_CLOSE, PLAN_V3, Candidate, StrategyParams, stop_for

CONFIGS = {"A_QUANT": None, "B_OPUS": "claude-opus-5-5", "C_FABLE": "claude-fable-5-2", "R_DEEPSEEK": "deepseek-flash"}
ACTIONS = ("LONG", "SHORT", "NO_TRADE")
AI_SETUP = "AI_SETUP"

SYSTEM_PROMPT = """Sei lo stratega di un desk di trading su futures perpetui crypto, in modalita' PAPER.
Ricevi un quadro JSON: mercati (prezzi indicizzati e indicatori gia' calcolati su candele chiuse), candidati del motore
quantitativo con il loro valore atteso misurato, stato del portafoglio. Decidi per ciascun mercato elencato.

Regole:
- azione: LONG, SHORT oppure NO_TRADE. NO_TRADE e' una decisione valida quando non vedi un vantaggio; non e' la
  risposta predefinita.
- puoi contestare un candidato (NO_TRADE o lato opposto) e puoi proporre un ingresso su un mercato senza candidato.
- convinzione fra 0 e 1: e' la tua stima della qualita' dell'occasione, non un desiderio. Sotto 0,5 = rischio minimo.
- ingresso: MARKET, LIMIT_CLOSE (limite al prezzo attuale) o LIMIT_PULLBACK (limite su un piccolo ritracciamento).
- non decidi stop, dimensione o leva: li calcola il gestore del rischio. Non inseguire il prezzo.
- usa solo i dati del quadro. Non inventare notizie o numeri.

Rispondi SOLO con un oggetto JSON:
{"postura": "offensiva|normale|difensiva", "decisioni": [{"mercato": "...", "azione": "LONG|SHORT|NO_TRADE",
"convinzione": 0.0, "ingresso": "MARKET|LIMIT_CLOSE|LIMIT_PULLBACK", "motivo": "max 12 parole"}]}"""


# ----------------------------------------------------------------------------- quadro per lo stratega
def _r(v, nd=2):
    return None if v is None else round(float(v), nd)


def build_brief(at_ms: int, rows: list, candidates: list, estimates: dict, portfolio: dict, *,
                anonymous: bool = False) -> dict:
    """Quadro compatto e deterministico. ``rows`` = [(mercato, caratteristiche della candela chiusa, regime)].

    ``anonymous`` (prove storiche): mercati rinominati M1..Mn, nessuna data (solo ora e giorno della settimana),
    nessun prezzo assoluto: il modello non puo' riconoscere il periodo ne' ricordarne l'esito."""
    names = {sym: (f"M{k + 1}" if anonymous else sym) for k, (sym, _, _) in enumerate(rows)}
    markets = []
    for sym, f, regime in rows:
        markets.append({"mercato": names[sym], "regime": regime,
                        "rend_6h_bp": _r(f.get("ret6h"), 0), "rend_24h_bp": _r(f.get("ret24h"), 0),
                        "rend_7g_bp": _r(f.get("ret7d"), 0), "rend_14g_bp": _r(f.get("ret14d"), 0),
                        "tendenza_1h": f.get("trend1h"), "tendenza_4h": f.get("trend4h"),
                        "rsi_15m": _r(f.get("rsi15"), 0), "rsi_1h": _r(f.get("rsi1h"), 0), "adx_1h": _r(f.get("adx1h"), 0),
                        "atr_1h_bp": _r(f.get("atr1h_bp"), 0), "volatilita_rel": _r(f.get("atr_ratio")),
                        "volume_rel": _r(f.get("vol_ratio")), "distanza_ema50_atr": _r(f.get("ema50_gap")),
                        "forza_relativa_bp": _r(f.get("rs"), 0), "funding_bp": _r(f.get("funding_bp"))})
    cands = []
    for c in candidates:
        e = estimates.get((c.symbol, c.strategy, c.side))
        cands.append({"mercato": names.get(c.symbol, c.symbol), "strategia": c.strategy,
                      "lato": "LONG" if c.side == 1 else "SHORT", "stop_bp": _r(c.stop_bp, 0),
                      "valore_atteso_R": None if e is None else _r(e[0], 3),
                      "evidenza": None if e is None else _r(e[1], 0), "note": list(c.notes)})
    hour, dow = (at_ms // 3_600_000) % 24, (at_ms // 86_400_000 + 3) % 7
    brief = {"quando": {"ora_utc": int(hour), "giorno_settimana": int(dow)}, "mercati": markets, "candidati": cands,
             "portafoglio": portfolio}
    if not anonymous:
        brief["quando"]["ms"] = at_ms
    brief["_nomi"] = {v: k for k, v in names.items()}        # per rileggere il verdetto; NON va nel testo inviato
    return brief


def brief_text(brief: dict) -> str:
    return json.dumps({k: v for k, v in brief.items() if not k.startswith("_")}, ensure_ascii=False,
                      separators=(",", ":"), sort_keys=True)


# ----------------------------------------------------------------------------- verdetto
@dataclass(frozen=True)
class Call:
    symbol: str
    action: str
    conviction: float
    entry: str
    reason: str = ""


@dataclass(frozen=True)
class Verdict:
    posture: str = "normale"
    calls: tuple = ()
    valid: bool = False            # False = nessun verdetto utilizzabile: decide il motore quantitativo
    error: str = ""

    def for_symbol(self, symbol: str) -> Optional[Call]:
        return next((c for c in self.calls if c.symbol == symbol), None)


def parse_verdict(text: str, brief: dict) -> Verdict:
    """Valida in modo STRETTO: qualunque cosa non capita viene scartata, mai interpretata a favore di un'apertura."""
    try:
        a, b = text.index("{"), text.rindex("}")
        raw = json.loads(text[a:b + 1])
    except (ValueError, TypeError, AttributeError):
        return Verdict(error="json_non_valido")
    if not isinstance(raw, dict) or not isinstance(raw.get("decisioni"), list):
        return Verdict(error="schema_non_valido")
    names, seen, calls = brief.get("_nomi", {}), set(), []
    for d in raw["decisioni"][:40]:
        if not isinstance(d, dict):
            continue
        sym, act = names.get(d.get("mercato")), d.get("azione")
        conv, entry = d.get("convinzione"), d.get("ingresso", LIMIT_CLOSE)
        if sym is None or sym in seen or act not in ACTIONS:
            continue
        if isinstance(conv, bool) or not isinstance(conv, (int, float)) or not 0.0 <= conv <= 1.0:
            continue
        if entry not in ENTRY_MODES:
            entry = LIMIT_CLOSE
        seen.add(sym)
        calls.append(Call(sym, act, float(conv), entry, str(d.get("motivo", ""))[:120]))
    posture = raw.get("postura") if raw.get("postura") in ("offensiva", "normale", "difensiva") else "normale"
    return Verdict(posture, tuple(calls), True)


def profile_for(conviction: float) -> str:
    """La convinzione orienta il profilo; i tetti restano quelli del motore e del RiskManager."""
    return "OFFENSIVO" if conviction >= 0.75 else "DINAMICO" if conviction >= 0.5 else "SELETTIVO"


def apply_verdict(verdict: Verdict, candidates: list, frames: dict, idx: dict, regimes: dict,
                  params: Optional[StrategyParams] = None) -> list:
    """[(candidato, profilo suggerito | None, origine)] da passare al motore. Senza verdetto valido: i candidati
    quantitativi cosi' come sono (origine ``quant``). Con verdetto:
    * candidato confermato (stesso lato)           -> ``ai_conferma``, profilo dalla convinzione;
    * candidato contestato (NO_TRADE o lato opposto) -> scartato (resta nel Ghost come ogni candidato);
    * mercato senza candidato ma con LONG/SHORT     -> candidato ``AI_SETUP`` con lo stop deterministico."""
    if not verdict.valid:
        return [(c, None, "quant") for c in candidates]
    p, out, with_cand = params or StrategyParams(), [], set()
    for c in candidates:
        with_cand.add(c.symbol)
        call = verdict.for_symbol(c.symbol)
        if call is None:
            out.append((c, None, "quant"))                     # lo stratega non si e' espresso: vale il motore
        elif call.action != "NO_TRADE" and (1 if call.action == "LONG" else -1) == c.side:
            cand = Candidate(c.symbol, c.strategy, c.side, c.at_ms, c.ref_price, c.stop_price, c.stop_bp, c.plan,
                             call.entry, c.regime, c.atr15, c.notes + ("ai_conferma",), c.features)
            out.append((cand, profile_for(call.conviction), "ai_conferma"))
    for call in verdict.calls:
        if call.symbol in with_cand or call.action == "NO_TRADE" or call.symbol not in frames:
            continue
        f, i, side = frames[call.symbol], idx[call.symbol], 1 if call.action == "LONG" else -1
        st = stop_for(f, i, side, p)
        if st is None or not f["ok"][i]:
            continue
        cand = Candidate(call.symbol, AI_SETUP, side, f["T"][i], f["c"][i], st[0], st[1], PLAN_V3, call.entry,
                         regimes.get(call.symbol, "MIXED"), f["atr15"][i], ("ai_setup",), {})
        out.append((cand, profile_for(call.conviction), "ai_setup"))
    return out


def consult(strategist: Optional[Callable[[str, str], str]], brief: dict) -> Verdict:
    """Chiama lo stratega (se c'e') e valida. Ogni errore diventa un verdetto vuoto: il motore prosegue da solo."""
    if strategist is None:
        return Verdict(error="nessuno_stratega")
    try:
        return parse_verdict(strategist(SYSTEM_PROMPT, brief_text(brief)), brief)
    except Exception as exc:                                    # rete, tempo scaduto, risposta troncata...
        return Verdict(error=f"stratega_non_disponibile:{type(exc).__name__}")


# ----------------------------------------------------------------------------- tabellone ombra (Ghost)
@dataclass
class ShadowBoard:
    """Ogni configurazione decide sugli STESSI punti; l'esito di ogni decisione e' quello del simulatore (regole e
    costi veri), senza aprire nulla. Il confronto e' appaiato: stessa data, stesso mercato, stesso prezzo."""
    records: list = field(default_factory=list)      # (config, punto, mercato, lato | 0, convinzione, R | None)

    def add(self, config: str, point: int, symbol: str, side: int, conviction: float, r_net: Optional[float]) -> None:
        if config not in CONFIGS:
            raise ValueError("configurazione_sconosciuta")
        self.records.append((config, point, symbol, side, conviction, r_net))

    def score(self) -> dict:
        out = {}
        for cfg in CONFIGS:
            rs_ = [r for r in self.records if r[0] == cfg]
            taken = [r[5] for r in rs_ if r[3] != 0 and r[5] is not None]
            n = len(taken)
            mean = sum(taken) / n if n else None
            sd = sqrt(sum((x - mean) ** 2 for x in taken) / (n - 1)) if n > 1 else None
            out[cfg] = {"decisioni": len(rs_), "operazioni": n, "R_medio": None if mean is None else round(mean, 4),
                        "t": round(mean / (sd / sqrt(n)), 2) if sd else None,
                        "R_totale": round(sum(taken), 2) if n else 0.0,
                        "no_trade": sum(1 for r in rs_ if r[3] == 0)}
        return out

    def paired(self, a: str, b: str) -> dict:
        """Differenza appaiata b - a sui punti in cui entrambe hanno deciso (NO_TRADE vale 0 R: non operare e' una
        scelta con esito zero)."""
        da = {(r[1], r[2]): (r[5] or 0.0) if r[3] != 0 else 0.0 for r in self.records if r[0] == a}
        db = {(r[1], r[2]): (r[5] or 0.0) if r[3] != 0 else 0.0 for r in self.records if r[0] == b}
        per_point: dict = {}
        for k in set(da) & set(db):
            per_point[k[0]] = per_point.get(k[0], 0.0) + db[k] - da[k]     # un punto = una osservazione (mercati correlati)
        d = list(per_point.values())
        n = len(d)
        if n < 2:
            return {"punti": n, "differenza_R": None, "t": None}
        m = sum(d) / n
        sd = sqrt(sum((x - m) ** 2 for x in d) / (n - 1))
        return {"punti": n, "differenza_R": round(m, 4), "t": round(m / (sd / sqrt(n)), 2) if sd > 0 else None}


# ----------------------------------------------------------------------------- budget cumulativo
# USD per milione di token (listino pubblico al 02/12/2026; da riverificare in Console prima di spendere).
PRICES = {
    "claude-opus-5-5": {"in": 4.0, "out": 20.0, "cache_read": 0.20, "cache_write_1h": 8.0, "batch": 0.5},
    "claude-fable-5-2": {"in": 8.0, "out": 40.0, "cache_read": 0.20, "cache_write_1h": 16.0, "batch": 0.5},
    "deepseek-flash": {"in": 0.30, "out": 1.20, "cache_read": 0.30, "cache_write_1h": 0.30, "batch": 1.0},
}


def call_cost(model: str, in_tokens: int, out_tokens: int, *, cached_in: int = 0, batch: bool = False) -> float:
    """Costo in USD di una chiamata. I token di ragionamento sono token in uscita e vanno contati in ``out_tokens``."""
    p = PRICES[model]
    usd = ((in_tokens - cached_in) * p["in"] + cached_in * p["cache_read"] + out_tokens * p["out"]) / 1e6
    return usd * (p["batch"] if batch else 1.0)


@dataclass
class AiBudget:
    """Tetto CUMULATIVO dell'intero ciclo di sperimentazione (non solo giornaliero), per modello e in totale.
    Nel runner lo stato viene dal registro di spesa del Credit Guardian; qui e' un dizionario serializzabile.
    ``authorized`` resta False finche' il proprietario non autorizza la spesa: fino ad allora nessuna chiamata."""
    total_cap: float = 50.0
    model_caps: dict = field(default_factory=lambda: {"claude-opus-5-5": 20.0, "claude-fable-5-2": 22.0,
                                                      "deepseek-flash": 2.0})
    day_cap: float = 4.0
    authorized: bool = False
    spent: dict = field(default_factory=dict)        # modello -> USD
    by_day: dict = field(default_factory=dict)       # giorno -> USD

    def total(self) -> float:
        return sum(self.spent.values())

    def allow(self, model: str, est_usd: float, day: int) -> tuple:
        if not self.authorized:
            return False, "spesa_non_autorizzata"
        if model not in PRICES:
            return False, "modello_senza_listino"
        if self.total() + est_usd > self.total_cap:
            return False, "tetto_cumulativo_raggiunto"
        if self.spent.get(model, 0.0) + est_usd > self.model_caps.get(model, 0.0):
            return False, "tetto_del_modello_raggiunto"
        if self.by_day.get(day, 0.0) + est_usd > self.day_cap:
            return False, "tetto_giornaliero_raggiunto"
        return True, "ok"

    def record(self, model: str, usd: float, day: int) -> None:
        if usd < 0:
            raise ValueError("spesa_negativa")
        self.spent[model] = self.spent.get(model, 0.0) + usd
        self.by_day[day] = self.by_day.get(day, 0.0) + usd

    def state(self) -> dict:
        return {"total_cap": self.total_cap, "model_caps": dict(self.model_caps), "day_cap": self.day_cap,
                "authorized": self.authorized, "spent": dict(self.spent),
                "by_day": {str(k): v for k, v in self.by_day.items()}, "residuo": round(self.total_cap - self.total(), 4)}
