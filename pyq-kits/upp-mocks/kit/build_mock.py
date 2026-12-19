#!/usr/bin/env python3
"""Build the 4 upload CSVs (and the figures docx) of one UP Police Constable mock.
usage: python3 kit/build_mock.py mNN      ->  mocks/mNN/out/up-police-constable-2026-mock-NN-*.csv
Same source format, columns and solution HTML as the PYQ kit: it runs pyq-kits/upp2026/kit/build_shift.py on the mock folder."""
import sys; sys.dont_write_bytecode = True
import os, re, runpy, subprocess
KIT = os.path.dirname(os.path.abspath(__file__)); PYQ = os.path.abspath(f'{KIT}/../../upp2026/kit')
mid = sys.argv[1]; num = int(re.fullmatch(r'm(\d{2})', mid).group(1))
D = os.path.abspath(f'{KIT}/../mocks/{mid}'); PREFIX = f'up-police-constable-2026-mock-{num:02d}'
def run(script, *a):
    r = subprocess.run([sys.executable, '-B', f'{PYQ}/{script}', *a]); r.returncode and sys.exit(r.returncode)
run('build_shift.py', D, PREFIX)
if os.path.isdir(f'{D}/fig'):      # own copy of figdocx.py: it also carries the solution figures (Qn_sol.png)
    r = subprocess.run([sys.executable, '-B', f'{KIT}/figdocx.py', D, PREFIX, f'UP Police Constable 2026 Mock Test {num}']); r.returncode and sys.exit(r.returncode)
