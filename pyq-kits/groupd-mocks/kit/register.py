#!/usr/bin/env python3
"""Makes ../REGISTER.md: what the real papers ask in every chapter (how often, how hard, which question types), counted from pyq-kits/groupd2025.
  python3 kit/register.py        run it again whenever more shifts are converted; it changes no plan."""
import sys; sys.dont_write_bytecode = True
import os, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
C = collections.Counter
rows = pyq_rows(); sets = sorted({r[0] for r in rows}); n = len(sets)
def kind(t):
    t = t.lower()
    if 'assertion' in t: return 'assertion-reason'
    if 'match' in t and ('column' in t or 'list' in t): return 'match the pairs'
    if re.search(r'statements?\b.*\b(correct|true|incorrect|false)|which of the following statements', t): return 'statement-based'
    if re.search(r'\bnot\b|incorrect|except', t): return 'negative (NOT / incorrect)'
    return 'direct'
sub = json.load(open(f'{KIT}/science_sub.json', encoding='utf-8'))
L = ['# RRB Group D – type register', '', f'Counted by `kit/register.py` from the {n} converted shifts of August 2026 ({len(rows)} questions). Read the chapter you are writing before you write it: a mock question must be of a type listed here.',
     'The lines under a chapter are the concepts of real questions (most frequent first), not question text. For the wording and length of a type, open a real shift in `pyq-kits/groupd2025/setNN/src_*.txt`.', '']
d = collections.defaultdict(C)
for r in rows: d[r[0]][r[4]] += 1
L += [f'Whole paper: easy {sum(d[s]["easy"] for s in sets) / n:.0f} / moderate {sum(d[s]["moderate"] for s in sets) / n:.0f} / hard {sum(d[s]["hard"] for s in sets) / n:.1f} on average; easiest shift {max(d[s]["easy"] for s in sets)} easy, hardest shift {min(d[s]["easy"] for s in sets)} easy.', '']
for s in 'MRSG':
    R = [r for r in rows if r[2] == s]; dd = C(r[4] for r in R); k = C(kind(r[6]) for r in R)
    L += [f'## {SUBJ[s]} ({len(R) // n} questions)', '', f'Level per paper: easy {dd["easy"] / n:.1f}, moderate {dd["moderate"] / n:.1f}, hard {dd["hard"] / n:.1f}. ' +
          ('Question form per paper: ' + ', '.join(f'{x} {v / n:.1f}' for x, v in k.most_common()) + '.' if s in 'SG' else ''), '']
    per = collections.defaultdict(lambda: [0] * n)
    for r in R: per[r[3]][sets.index(r[0])] += 1
    for ch, v in sorted(per.items(), key=lambda x: -sum(x[1])):
        Q = [r for r in R if r[3] == ch]; dc = C(r[4] for r in Q)
        L.append(f'### {ch} — {sum(v) / n:.2f} a paper (from {min(v)} to {max(v)}; in {sum(1 for x in v if x)} of {n} papers) — easy {dc["easy"]}, moderate {dc["moderate"]}, hard {dc["hard"]}')
        if ch in sub and s == 'S': L += [''] + [f'- unit: **{x}** about {a:.1f} a paper' for x, a in sub[ch].items()]
        cc = C(re.sub(r'\s+', ' ', r[5]).strip() for r in Q); seen = set(); out = []
        for c, _ in cc.most_common():      # most frequent first; near-copies of a line already listed are skipped
            key = re.sub(r'[^a-z0-9]+', ' ', c.lower())[:28]
            if key in seen: continue
            seen.add(key); out.append(c[:110] + (f' (×{cc[c]})' if cc[c] > 1 else ''))
            if len(out) == (40 if sum(v) / n >= 2 else 24): break
        L += [''] + [f'- {x}' for x in out] + ['']
open(f'{BASE}/REGISTER.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('register written:', n, 'shifts,', len(rows), 'questions')
