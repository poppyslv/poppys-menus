#!/bin/bash
# Rebuild preview pages: drafted screens show the draft, the rest show the live design.
set -e; cd "$(dirname "$0")/.."; P=sweetshop/project
for pair in "1|Ice Cream" "2|Specialty Sundaes" "3|Treats" "4|Ice Cream Cakes" "5|Hot Stuff" "6|Drinks"; do
  n=${pair%%|*}; t=${pair#*|}; src=$(ls $P/D$n-*.dc.html 2>/dev/null || ls $P/M$n-*.dc.html)
  python3 -I tools/preview.py $src $n "$t (Screen $n)" >/dev/null; done
