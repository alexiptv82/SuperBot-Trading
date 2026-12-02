#!/bin/bash
# Rilascio dashboard (02/12/2026) sopra la V3 installata a136309. Solo file del pacchetto: nulla sulla VPS.
set -euo pipefail
SP=/tmp/claude-1001/-home-superbot-agent-brain-unico-lab/5a01059f-2b59-4605-a79d-1e4cc9e33966/scratchpad
W=$SP/evx-dash
PK=/home/superbot-agent/brain-unico-lab/rilascio/evolution-x/transizione-fusion-20261129
BASE=a136309796b47a86241a2bb71ca46dfccd9f03b9
DATE='1796227200 +0000'
G() { env -i PATH=/usr/bin:/bin GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 HOME=/nonexistent LC_ALL=C "$@"; }
find "$W" -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
G git -C "$W" add -A
G git -C "$W" diff --cached --binary "$BASE" > "$PK/dash/evx-dash-20261202.patch"
echo "file cambiati:"; G git -C "$W" diff --cached --stat "$BASE" | tail -12
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
( umask 022; G git clone -q --no-hardlinks --no-checkout "$W" "$T/s" )
G git -C "$T/s" checkout -q --detach "$BASE"
test "$(G git -C "$T/s" rev-parse HEAD^{tree})" = d478239a25572a5f8e062e2ad3a127504d0123a5
G git -C "$T/s" apply --index --check "$PK/dash/evx-dash-20261202.patch"
G git -C "$T/s" apply --index "$PK/dash/evx-dash-20261202.patch"
ALBERO=$(G git -C "$T/s" write-tree)
COMMIT=$(G env GIT_AUTHOR_NAME='Claude Code' GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME='Claude Code' \
  GIT_COMMITTER_EMAIL=noreply@anthropic.com GIT_AUTHOR_DATE="$DATE" GIT_COMMITTER_DATE="$DATE" \
  git -C "$T/s" commit-tree "$ALBERO" -p "$BASE" -F "$PK/dash/messaggio-commit.txt")
G git -C "$T/s" update-ref --no-deref HEAD "$COMMIT"; G git -C "$T/s" reset -q --hard "$COMMIT"
CAMBI=$(G git -C "$T/s" diff --name-only "$BASE" HEAD)
echo "$CAMBI" | python3 -c "import re,sys; f=[l for l in sys.stdin.read().split() if l]; bad=[x for x in f if not re.fullmatch(r'evolution-x/(evx_dashboard_[a-z_]+|intel_marks|evx_intel_service|test_[a-z0-9_]+)\.py',x)]; assert f and not bad, bad"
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
SHORT=${COMMIT:0:7}
echo "DASH: albero $ALBERO commit $COMMIT stage $STAGE"
cp "$PK/v3/collector.py" "$PK/dash/collector.py"
COL=$(sha256sum "$PK/dash/collector.py" | cut -d' ' -f1)
python3 - "$SP" "$PK" "$STAGE" "$COMMIT" "$SHORT" "$COL" <<'PY'
import json, re, sys
sp, pk, ds, dc, short, col = sys.argv[1:]
pv = json.load(open(sp + '/pipeline-valori.json')); vv = json.load(open(sp + '/v3-valori.json'))
s = open(sp + '/pipeline-tmpl/superbot-evx-ops.tmpl').read()
old = "'__STAGE__': '__COMMIT__'}   # 01/12: tabella contratti, watchdog, analisi sorvegliata"
assert old in s
s = s.replace(old, f"'{pv['stage'].rsplit('-',1)[-1]}': '{pv['commit']}',   # 01/12: tabella contratti, watchdog, analisi sorvegliata\n"
                   f"                '{vv['stage'].rsplit('-',1)[-1]}': '{vv['commit']}',   # 02/12: Evolution X V3\n"
                   f"                '{ds}': '{dc}'}}   # 02/12: dashboard (prezzi correnti, V2/V3, Fusion)", 1)
s = s.replace("/root/evx-src-__SHORT__/.git/HEAD')   # 01/12: sorgente del rilascio pipeline (HEAD staccato)",
              f"/root/evx-src-{short}/.git/HEAD')   # 02/12: sorgente del rilascio dashboard (HEAD staccato)", 1)
s = re.sub(r"^COLLECTOR_SHA256 = '[0-9a-f]*'", f"COLLECTOR_SHA256 = '{col}'", s, count=1, flags=re.M)
assert not re.search(r'__[A-Z_]+__', s)
open(pk + '/dash/superbot-evx-ops', 'w').write(s)
PY
chmod 755 "$PK/dash/superbot-evx-ops"
OPS=$(sha256sum "$PK/dash/superbot-evx-ops" | cut -d' ' -f1)
PATCH=$(sha256sum "$PK/dash/evx-dash-20261202.patch" | cut -d' ' -f1)
MSG=$(sha256sum "$PK/dash/messaggio-commit.txt" | cut -d' ' -f1)
python3 - "$SP" "$PK" "$ALBERO" "$COMMIT" "$STAGE" "$SHORT" "$PATCH" "$MSG" "$OPS" "$COL" <<'PY'
import hashlib, json, sys
sp, pk, al, co, st, sh, pa, ms, op, cl = sys.argv[1:]
pv = json.load(open(sp + '/pipeline-valori.json')); vv = json.load(open(sp + '/v3-valori.json'))
h = lambda f: hashlib.sha256(open(pk + '/' + f, 'rb').read()).hexdigest()
s = open(sp + '/pipeline-tmpl/transizione.py.tmpl').read()
rep = {'__ALBERO__': pv['albero'], '__COMMIT__': pv['commit'], '__STAGE__': pv['stage'].rsplit('-', 1)[-1],
       '__SHORT__': pv['short'], '__SHA_PATCH__': pv['sha']['patch'], '__SHA_MSG__': pv['sha']['messaggio'],
       '__SHA_OPS__': pv['sha']['ops'], '__SHA_COLLECTOR__': pv['sha']['collector'],
       '__V3_ALBERO__': vv['albero'], '__V3_COMMIT__': vv['commit'], '__V3_STAGE__': vv['stage'].rsplit('-', 1)[-1],
       '__V3_SHORT__': vv['short'], '__V3_SHA_PATCH__': h('v3/evx-v3-20261202.patch'),
       '__V3_SHA_MSG__': h('v3/messaggio-commit.txt'), '__V3_SHA_OPS__': h('v3/superbot-evx-ops'),
       '__V3_SHA_COLLECTOR__': h('v3/collector.py'), '__V3_SHA_STRATEGIA__': h('v3/strategia-v3.json'),
       '__V3_PROPOSTA_ID__': 'e3c0de0302', '__V3_SHA_STAT__': h('v3/statistiche_collaudo.py'),
       '__V3_SHA_RICOS__': h('v3/ricostruisci_operazioni.py'),
       '__DASH_ALBERO__': al, '__DASH_COMMIT__': co, '__DASH_STAGE__': st, '__DASH_SHORT__': sh,
       '__DASH_SHA_PATCH__': pa, '__DASH_SHA_MSG__': ms, '__DASH_SHA_OPS__': op, '__DASH_SHA_COLLECTOR__': cl}
for k, v in rep.items():
    s = s.replace(k, v)
open(pk + '/transizione.py', 'w').write(s)
json.dump({'albero': al, 'commit': co, 'stage': 'superbot-evx-stage-' + st, 'short': sh,
           'sha': {'patch': pa, 'messaggio': ms, 'ops': op, 'collector': cl,
                   'transizione': hashlib.sha256(s.encode()).hexdigest()}}, open(sp + '/dash-valori.json', 'w'))
PY
! grep -n "__[A-Z0-9_]*__" "$PK/transizione.py" | grep -v "__name__\|__main__\|__doc__\|__file__"
cat "$SP/dash-valori.json"; echo
