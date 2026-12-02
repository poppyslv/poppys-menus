#!/bin/bash
# Start a draft for screen N (copy of the live design), if not already drafted. usage: draft.sh N
set -e; cd "$(dirname "$0")/.."; P=sweetshop/project; n=$1
m=$(ls $P/M$n-*.dc.html); d=$P/D${m#$P/M}
[ -f "$d" ] || sed '0,/<title>/s//<title>Draft – /' "$m" > "$d"
python3 - "$d" "$n" <<'PY'
import json,sys,re; d=sys.argv[1]; n=sys.argv[2]; P='sweetshop/project/'
c=json.load(open(P+'canvas.json')); name=d.split('/')[-1]
t=c['boards']['M'+name[1:]]['title'].replace('TV %s – '%n,'')
c['boards'].setdefault(name,{})['title']='Draft – TV %s %s'%(n,t); json.dump(c,open(P+'canvas.json','w'),ensure_ascii=False,indent=1)
PY
python3 -I tools/seasoncopies.py >/dev/null; tools/drafts.sh; echo "draft $n ready: $d"
