#!/bin/zsh
# build block, check, bbox gate, optional snapshots: ./snap.sh bNN ["t1,t2"]
cd "${0:A:h}"
export DO_NOT_TRACK=1
S="${TMPDIR:-/tmp}/alper-kit"; mkdir -p "$S"
if [ "$1" = a1 ]; then cp a1.html ../../../hf/index.html; else python3 build.py $1 || exit 1; fi
cd ../../../hf
npx hyperframes check --json </dev/null >/dev/null 2>&1
python3 -c "
import json,glob,os;f=max(glob.glob('.hyperframes/artifacts/checks/*.json'),key=os.path.getmtime);d=json.load(open(f));print('check',d.get('ok'))
for x in d.get('findings',[]) or []:
  if x.get('severity')=='error': print('  ERR',x.get('code'),str(x.get('message'))[:160])"
node ../arastirma/hf/v6/bbox.mjs ../arastirma/hf/v6/$1.bbox.json 0.1 2>&1 | grep -v CONSOLE | head -30
if [ -n "$2" ]; then rm -rf $S/snap_$1; npx hyperframes snapshot --at "$2" --no-end -o $S/snap_$1 </dev/null >/dev/null 2>&1; ls $S/snap_$1 | grep contact; fi
