#!/bin/bash
# GL: drafted screens become live; drafts are then cleared. (Then publish canvas incl. deletions, and git push.)
set -e; cd "$(dirname "$0")/.."; P=sweetshop/project; R=/home/claude/poppys-menus
for d in $(ls $P/D[1-6]-*.dc.html 2>/dev/null); do m=$P/M${d#$P/D}; sed '0,/<title>Draft – /s//<title>/' "$d" > "$m"; echo "live: $(basename $m)"; rm "$d"; done
python3 -I tools/seasoncopies.py
i=1; for pair in "M1-IceCream|Ice Cream" "M2-Sundaes|Specialty Sundaes" "M3-Treats|Treats" "M4-Cakes|Ice Cream Cakes" "M5-HotFresh|Hot Stuff" "M6-Drinks|Drinks"; do
  f=${pair%%|*}; t=${pair#*|}; python3 -I tools/dc2tv.py $P/$f.dc.html $R/screen$i/index.html "Poppy's – $t (Screen $i)" >/dev/null; i=$((i+1)); done
tools/drafts.sh
