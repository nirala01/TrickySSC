#!/usr/bin/env python3
"""Build the 4 upload CSVs and the figures docx of one UP Police SI full mock (mNN) or sectional set (sNN).
usage: python3 kit/build_mock.py mNN      ->  mocks/mNN/out/up-police-si-2026-mock-NN-*.csv + -figures.docx
       python3 kit/build_mock.py sNN      ->  mocks/sNN/out/up-police-si-2026-sec-set-NN-*.csv + -figures.docx (the uploader splits it into 4 tests)
Source format, columns and solution HTML are those of the PYQ kit: it runs pyq-kits/upsi/kit/build_shift.py on the mock folder.
Exam up-police-si, 160 questions, +2.5 / 0, 120 minutes (the marks and the time are set by the uploader, not in the CSVs)."""
import sys; sys.dont_write_bytecode = True
import os, re, subprocess
KIT = os.path.dirname(os.path.abspath(__file__)); PYQ = os.path.abspath(f'{KIT}/../../upsi/kit')
mid = sys.argv[1]; SEC = mid[0] == 's'; num = int(re.fullmatch(r'(?:m\d{2,3}|s\d{2})', mid).group()[1:])
D = os.path.abspath(f'{KIT}/../mocks/{mid}'); PREFIX = f'up-police-si-2026-{"sec-set" if SEC else "mock"}-{num:02d}'
def run(path, *a):
    r = subprocess.run([sys.executable, '-B', path, *a]); r.returncode and sys.exit(r.returncode)
o = subprocess.run([sys.executable, '-B', f'{PYQ}/checks_src.py', D], capture_output=True, text=True).stdout; print(o.strip())
if 'source errors: none' not in o: sys.exit('fix sol_*.txt first: a body line must not begin with "S ", "T ", "F " or "- "')      # e.g. "T = 20" would be read as the trick
run(f'{PYQ}/build_shift.py', D, PREFIX)
if os.path.isdir(f'{D}/fig'): run(f'{KIT}/figdocx.py', D, PREFIX, f'UP Police SI 2026 {"Sectional Set" if SEC else "Mock Test"} {num}')
