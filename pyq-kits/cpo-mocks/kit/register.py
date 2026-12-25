#!/usr/bin/env python3
"""Makes ../REGISTER.md: what the real 2026 papers ask in every chapter (how often, how hard, which types), from pyq-kits/cpo2026.   python3 kit/register.py"""
import sys; sys.dont_write_bytecode = True
import os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
C = collections.Counter
rows = pyq_rows(); sets = sorted({r[0] for r in rows}); n = len(sets); d = collections.defaultdict(C)
for r in rows: d[r[0]][r[4]] += 1
avg = lambda k: sum(d[s][k] for s in sets) / n
L = ['# SSC CPO 2026 – type register', '', f'Counted by `kit/register.py` from the {n} real papers of 23 Nov – 2 Dec 2026 ({len(rows)} questions). Read the chapter you are writing before you write it: a mock question must be of a type listed here.',
     'The lines under a chapter are the concepts of real questions, not question text; the number in brackets is the set. For wording and length open `pyq-kits/cpo2026/setNN/src_*.txt`.', '',
     f'Whole paper: easy {avg("easy"):.0f} / moderate {avg("moderate"):.0f} / hard {avg("hard"):.0f} on average; easiest paper {max(d[s]["easy"] for s in sets)} easy, hardest paper {min(d[s]["easy"] for s in sets)} easy.', '']
for s in 'RGME':
    R = [r for r in rows if r[2] == s]; dd = C(r[4] for r in R); w = sorted(len(r[6].split()) for r in R)
    t = f'Level per paper: easy {dd["easy"] / n:.1f}, moderate {dd["moderate"] / n:.1f}, hard {dd["hard"] / n:.1f}. Half of the questions have {w[len(w) // 2]} words or fewer.'
    if s == 'G': t += ' Form per paper: ' + ', '.join(f'{k} {v / n:.1f}' for k, v in C(kind(r[6]) for r in R).most_common()) + '.'
    if s in 'RM': t += f' Questions with a drawing: {sum(r[7] for r in R) / n:.1f} a paper.'
    L += [f'## {SUBJ[s]} (25 questions)', '', t, '']
    per = collections.defaultdict(lambda: [0] * n)
    for r in R: per[r[3]][sets.index(r[0])] += 1
    for ch, v in sorted(per.items(), key=lambda x: -sum(x[1])):
        Q = [r for r in R if r[3] == ch]; dc = C(r[4] for r in Q)
        L += [f'### {ch} — {sum(v) / n:.2f} a paper (from {min(v)} to {max(v)}; in {sum(1 for x in v if x)} of {n} papers) — easy {dc["easy"]}, moderate {dc["moderate"]}, hard {dc["hard"]}', '']
        for u in UNITS.get(ch, [None]):
            q = [r for r in Q if u is None or unit_of(ch, r[5]) == u]
            if u: L.append(f'**{u}** ({len(q)} in {n} papers)\n')
            L += [f'- {r[5][:120]} ({r[4]}, {int(r[0][3:])})' for r in q] + ['']
open(f'{BASE}/REGISTER.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('register written:', n, 'papers,', len(rows), 'questions')
