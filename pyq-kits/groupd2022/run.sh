# usage: bash run.sh <set_dir> <prefix>   -> notes.txt to CSVs with all checks
set -e; cd "$(dirname "$0")"
python3 tools/adda/comp.py $1; python3 kit/checks_src.py $1; python3 kit/build_shift.py $1 $2; python3 kit/checks.py $1 $2
