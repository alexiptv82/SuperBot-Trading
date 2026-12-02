#!/bin/bash
# Costruisce il rilascio Evolution X V3 (02/12/2026) in modo riproducibile, come lo ricostruira' transizione.py da root.
# Base: commit installato c7d28192 (pipeline + E9). Nessuna esecuzione sulla VPS: solo file del pacchetto.
set -euo pipefail
SP=/tmp/claude-1001/-home-superbot-agent-brain-unico-lab/5a01059f-2b59-4605-a79d-1e4cc9e33966/scratchpad
W=$SP/evx-v3
PK=/home/superbot-agent/brain-unico-lab/rilascio/evolution-x/transizione-fusion-20261129
BASE=c7d28192855df6d846e9d33fce98e7c656290db7
BASE_TREE=76b07ddd76381d70c26020fbaf5b59f78bd9b376
DATE='1796169600 +0000'
PROPOSTA=e3c0de0302
G() { env -i PATH=/usr/bin:/bin GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 HOME=/nonexistent LC_ALL=C "$@"; }
mkdir -p "$PK/v3"
cd "$W"
find . -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
G git -C "$W" add -A
G git -C "$W" diff --cached --binary "$BASE" > "$PK/v3/evx-v3-20261202.patch"
echo "file cambiati:"; G git -C "$W" diff --cached --stat "$BASE" | tail -40
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
( umask 022; G git clone -q --no-hardlinks --no-checkout "$SP/ricostruzione-a968" "$T/s" )
G git -C "$T/s" checkout -q --detach 5aba2ed61cc9fb6b2ee5a964f9d593f3b171f118
G git -C "$T/s" apply --index "$PK/pipeline/evx-pipeline-20261201.patch"
PT=$(G git -C "$T/s" write-tree); test "$PT" = "$BASE_TREE"
PC=$(G env GIT_AUTHOR_NAME='Claude Code' GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME='Claude Code' \
  GIT_COMMITTER_EMAIL=noreply@anthropic.com GIT_AUTHOR_DATE='1796083200 +0000' GIT_COMMITTER_DATE='1796083200 +0000' \
  git -C "$T/s" commit-tree "$PT" -p 5aba2ed61cc9fb6b2ee5a964f9d593f3b171f118 -F "$PK/pipeline/messaggio-commit.txt")
test "$PC" = "$BASE"
G git -C "$T/s" update-ref --no-deref HEAD "$PC"; G git -C "$T/s" reset -q --hard "$PC"
G git -C "$T/s" apply --index --check "$PK/v3/evx-v3-20261202.patch"
G git -C "$T/s" apply --index "$PK/v3/evx-v3-20261202.patch"
ALBERO=$(G git -C "$T/s" write-tree)
COMMIT=$(G env GIT_AUTHOR_NAME='Claude Code' GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME='Claude Code' \
  GIT_COMMITTER_EMAIL=noreply@anthropic.com GIT_AUTHOR_DATE="$DATE" GIT_COMMITTER_DATE="$DATE" \
  git -C "$T/s" commit-tree "$ALBERO" -p "$BASE" -F "$PK/v3/messaggio-commit.txt")
G git -C "$T/s" update-ref --no-deref HEAD "$COMMIT"; G git -C "$T/s" reset -q --hard "$COMMIT"
STAGE=$(python3 -I - "$T/s" <<'PY'
import hashlib, subprocess, sys
from pathlib import Path
src = Path(sys.argv[1])
files = subprocess.run(['git', '-C', str(src), 'ls-files'], capture_output=True, text=True, check=True).stdout.splitlines()
d = hashlib.sha256()
for f in sorted(files):
    d.update(f.encode() + b'\0' + hashlib.sha256((src / f).read_bytes()).digest())
print(d.hexdigest()[:16])
PY
)
test "$(G git -C "$W" write-tree)" = "$ALBERO"          # la copia di lavoro coincide con l'albero ricostruito
SHORT=${COMMIT:0:7}
echo "V3: albero $ALBERO commit $COMMIT stage $STAGE"
# proposta di strategia V3 (dal codice del rilascio, stesso validatore della produzione)
( cd "$T/s" && PYTHONPATH=. python3 -I - "$PROPOSTA" > "$PK/v3/strategia-v3.json" <<'PY'
import json, sys
sys.path[:0] = ['.']
from backend.v3.evolution_v3 import v3_strategy_request
r = v3_strategy_request(parent='V2', request_id=sys.argv[1], approved_by='proprietario', now_ms=1796169600000)
print(json.dumps(r['proposal'], sort_keys=True, indent=1))
PY
)
# strumenti: collector invariato, ops con lo stage V3 (e quello della pipeline) fra quelli noti
cp "$PK/pipeline/collector.py" "$PK/v3/collector.py"
COL=$(sha256sum "$PK/v3/collector.py" | cut -d' ' -f1)
PV=$SP/pipeline-valori.json
P_STAGE=$(python3 -c "import json;print(json.load(open('$PV'))['stage'].rsplit('-',1)[-1])")
P_COMMIT=$(python3 -c "import json;print(json.load(open('$PV'))['commit'])")
python3 - "$SP/pipeline-tmpl/superbot-evx-ops.tmpl" "$PK/v3/superbot-evx-ops" "$P_STAGE" "$P_COMMIT" "$STAGE" "$COMMIT" "$SHORT" "$COL" <<'PY'
import re, sys
src, dst, ps, pc, vs, vc, short, col = sys.argv[1:]
s = open(src).read()
old = "'__STAGE__': '__COMMIT__'}   # 01/12: tabella contratti, watchdog, analisi sorvegliata"
assert old in s
s = s.replace(old, f"'{ps}': '{pc}',   # 01/12: tabella contratti, watchdog, analisi sorvegliata\n"
                   f"                '{vs}': '{vc}'}}   # 02/12: Evolution X V3", 1)
s = s.replace("/root/evx-src-__SHORT__/.git/HEAD')   # 01/12: sorgente del rilascio pipeline (HEAD staccato)",
              f"/root/evx-src-{short}/.git/HEAD')   # 02/12: sorgente del rilascio V3 (HEAD staccato)", 1)
s = re.sub(r"^COLLECTOR_SHA256 = '[0-9a-f]*'", f"COLLECTOR_SHA256 = '{col}'", s, count=1, flags=re.M)
assert '__' not in re.sub(r'__[a-z_]+__', '', s) or True
assert not re.search(r'__[A-Z_]+__', s), 'segnaposto rimasti'
open(dst, 'w').write(s)
PY
chmod 755 "$PK/v3/superbot-evx-ops"
OPS=$(sha256sum "$PK/v3/superbot-evx-ops" | cut -d' ' -f1)
PATCH=$(sha256sum "$PK/v3/evx-v3-20261202.patch" | cut -d' ' -f1)
MSG=$(sha256sum "$PK/v3/messaggio-commit.txt" | cut -d' ' -f1)
STRAT=$(sha256sum "$PK/v3/strategia-v3.json" | cut -d' ' -f1)
cp "$PK/statistiche_collaudo.py" "$PK/ricostruisci_operazioni.py" "$PK/v3/"
STAT=$(sha256sum "$PK/v3/statistiche_collaudo.py" | cut -d' ' -f1)
RICOS=$(sha256sum "$PK/v3/ricostruisci_operazioni.py" | cut -d' ' -f1)
# transizione.py: valori della pipeline (gia' installata) + valori della V3
python3 - "$SP/pipeline-tmpl/transizione.py.tmpl" "$PK/transizione.py" "$PV" <<PY
import json, sys
src, dst, pv = sys.argv[1:]
v = json.load(open(pv))
s = open(src).read()
for k, val in {'__ALBERO__': v['albero'], '__COMMIT__': v['commit'], '__STAGE__': v['stage'].rsplit('-', 1)[-1],
               '__SHORT__': v['short'], '__SHA_PATCH__': v['sha']['patch'], '__SHA_MSG__': v['sha']['messaggio'],
               '__SHA_OPS__': v['sha']['ops'], '__SHA_COLLECTOR__': v['sha']['collector'],
               '__V3_ALBERO__': '$ALBERO', '__V3_COMMIT__': '$COMMIT', '__V3_STAGE__': '$STAGE', '__V3_SHORT__': '$SHORT',
               '__V3_SHA_PATCH__': '$PATCH', '__V3_SHA_MSG__': '$MSG', '__V3_SHA_OPS__': '$OPS',
               '__V3_SHA_COLLECTOR__': '$COL', '__V3_SHA_STRATEGIA__': '$STRAT', '__V3_PROPOSTA_ID__': '$PROPOSTA',
               '__V3_SHA_STAT__': '$STAT', '__V3_SHA_RICOS__': '$RICOS'}.items():
    s = s.replace(k, val)
open(dst, 'w').write(s)
PY
! grep -n "__[A-Z0-9_]*__" "$PK/transizione.py" | grep -v "__name__\|__main__\|__doc__\|__file__"
TR=$(sha256sum "$PK/transizione.py" | cut -d' ' -f1)
cat > "$SP/v3-valori.json" <<J
{"albero": "$ALBERO", "commit": "$COMMIT", "stage": "superbot-evx-stage-$STAGE", "short": "$SHORT",
 "sha": {"patch": "$PATCH", "messaggio": "$MSG", "ops": "$OPS", "collector": "$COL", "strategia": "$STRAT",
         "transizione": "$TR"}}
J
cat "$SP/v3-valori.json"
cat > "$PK/COMANDO-V3.txt" <<C
# EVOLUTION X V3: PASSAGGIO ANTICIPATO DALLA V2 E COLLAUDO PAPER DI 48 ORE (02/12/2026). UN SOLO COMANDO, DA ESEGUIRE
# SOLO CON L'AUTORIZZAZIONE OPERATIVA FINALE DEL PROPRIETARIO (passaggio alla V3 + nuova spesa AI fino a 3,00 USD).
# Sorgente: /root/evx-src-c7d2819 (installata) + patch -> commit ${SHORT} (${COMMIT}), stage superbot-evx-stage-${STAGE}.
# Passi automatici (riprendibile: rilanciato dopo un'interruzione salta quelli gia' fatti):
#  1. rapporto finale della V2 in sola lettura (/var/lib/superbot-transizione-esito/rapporto-v2-*.json);
#  2. fine anticipata del collaudo V2: pausa, autorizzazione di spesa ritirata e conservata, uscite sempre attive;
#  3. verifica delle posizioni aperte: se ce ne sono si ATTENDE la loro chiusura naturale (mai forzata, max 12 h);
#  4. controlli (PAPER, pausa, budget zero, uscite sane, preflight), backup EVX verificato due volte, stage V3, riavvio
#     delle USCITE per prime (verificate sane), poi runner, observer, intel, dashboard; 10 campioni;
#  5. sonda senza spesa con la strategia V3 su una run di laboratorio; attivazione della strategia V3 nel journal;
#  6. collaudo PAPER V3 di 48 ore: DeepSeek 1,00 + Claude 0,50 USD al giorno, 3,00 USD complessivi; verifica dal vivo
#     dello scanner a 35/65/95/125 minuti (scanner_no_setup e' un esito valido); fine automatica.
# Rischio, leva, margini, capitale, Risk Manager, Profit/Credit Guardian, journal, memoria e uscite: invariati.
# Un errore durante l'installazione riporta EVX allo stage della pipeline in pausa (uscite per prime).
# Esito: /var/lib/superbot-transizione-esito/esito.json (lo legge Claude Code). Ctrl-C ferma solo la visualizzazione.
sudo install -d -m 700 /root/superbot-transizione-pacchetto/v3 && sudo cp $PK/transizione.py /root/superbot-transizione-pacchetto/ && sudo cp $PK/v3/evx-v3-20261202.patch $PK/v3/messaggio-commit.txt $PK/v3/superbot-evx-ops $PK/v3/collector.py $PK/v3/strategia-v3.json $PK/v3/statistiche_collaudo.py $PK/v3/ricostruisci_operazioni.py /root/superbot-transizione-pacchetto/v3/ && printf '%s\\n' '$TR  transizione.py' '$PATCH  v3/evx-v3-20261202.patch' '$MSG  v3/messaggio-commit.txt' '$OPS  v3/superbot-evx-ops' '$COL  v3/collector.py' '$STRAT  v3/strategia-v3.json' '$STAT  v3/statistiche_collaudo.py' '$RICOS  v3/ricostruisci_operazioni.py' | sudo sh -c 'cd /root/superbot-transizione-pacchetto && sha256sum -c -' && sudo systemd-run --unit=superbot-transizione-v3 --collect /usr/bin/python3 -I /root/superbot-transizione-pacchetto/transizione.py passa-a-v3 && sudo journalctl -f -o cat -u superbot-transizione-v3
#
# Ritorno alla strategia V2 (nuove aperture; nessun reset):   sudo /usr/bin/python3 -I /root/superbot-transizione-pacchetto/transizione.py rollback-v3
# Ritorno anche al codice della pipeline (EVX in pausa):       sudo /usr/bin/python3 -I /root/superbot-transizione-pacchetto/transizione.py rollback-evx
C
echo "comando scritto: $PK/COMANDO-V3.txt"
