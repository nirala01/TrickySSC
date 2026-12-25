#!/bin/bash
# usage: kit/pack.sh setNN PREFIX "docx title" OUTDIR  -> builds and checks everything, then one zip with 4 CSVs + the figures docx
set -e
cd "$(dirname "$0")/.."
python3 kit/checks_src.py "$1"
python3 kit/build_shift.py "$1" "$2"
python3 kit/checks.py "$1" "$2" | tee "$1/out/checks.log"
grep -q '^errors: none' "$1/out/checks.log"
python3 kit/figdocx.py "$1" "$2" "$3"
mkdir -p "$4"
(cd "$1/out" && zip -q "$4/$2.zip" "$2"-questions-en.csv "$2"-solutions-en.csv "$2"-questions-hi.csv "$2"-solutions-hi.csv "$2"-figures.docx)
unzip -l "$4/$2.zip"
