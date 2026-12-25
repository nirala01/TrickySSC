#!/usr/bin/env python3
"""Makes kit/plan.json and ../PLAN.md: chapter counts, units and level of every full mock (1-50) and every sectional test (1-25 per section),
counted from the 12 real papers of SSC CPO 2026 in pyq-kits/cpo2026.

  python3 kit/plan.py            writes both files (only before Mock 1; frozen after that, --force overrides)
  python3 kit/plan.py show m01   one paper in full (s01 = sectional set)"""
import sys; sys.dont_write_bytecode = True
import os, re, json, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
# ---- level (Ashish, 24 Dec 2026): full mocks 1-30 Selection level, 31-50 Topper level; sectional tests 1-15 Selection, 16-25 Topper. Easy / moderate / hard of 25 ----
LV = {'Selection': dict(R=(14, 9, 2), G=(13, 9, 3), M=(15, 7, 3), E=(13, 10, 2)),       # 55 / 35 / 10   (real papers 58 / 34 / 8)
      'Topper':    dict(R=(9, 11, 5), G=(8, 12, 5), M=(10, 10, 5), E=(8, 12, 5))}       # 35 / 45 / 20
SPLIT = {'full': 30, 'sectional': 15}      # last Selection paper
DROP = 0.12                                # a chapter seen in 1 of the 12 papers is left out
PASS = ('eng.cloze-test', 'eng.reading-comprehension')      # one passage of 5 questions a paper: cloze in odd numbers, comprehension in even numbers

def tables(rows):
    sets = sorted({r[0] for r in rows}); n = len(sets); T = {}
    for s in 'RGME':
        per = collections.defaultdict(lambda: [0] * n)
        for r in rows:
            if r[2] == s: per[r[3]][sets.index(r[0])] += 1
        T[s] = {c: dict(avg=sum(v) / n, lo=min(v), hi=max(v)) for c, v in sorted(per.items(), key=lambda x: -sum(x[1])) if sum(v) / n >= DROP}
        T[s + '_left_out'] = sorted(c for c in per if c not in T[s])
    return T, n

def spread(avg, sizes, lo, hi, start=0.5):
    """one row per entry of sizes; whole numbers that add up to it, and over the papers every key gets its average"""
    tot = sum(avg.values()); acc = {c: start * a for c, a in avg.items()}; out = []
    for size in sizes:
        for c in avg: acc[c] += avg[c] * size / tot
        got = {c: min(max(int(math.floor(acc[c])), lo[c]), hi[c]) for c in avg}
        while sum(got.values()) != size:
            if sum(got.values()) < size: c = max((c for c in avg if got[c] < hi[c]), key=lambda c: acc[c] - got[c]); got[c] += 1
            else: c = min((c for c in avg if got[c] > lo[c]), key=lambda c: acc[c] - got[c]); got[c] -= 1
        for c in avg: acc[c] -= got[c]
        out.append(got)
    return out
def bounds(t): return {c: max(v['lo'], int(v['avg']) - 1, 0) for c, v in t.items()}, {c: min(v['hi'], int(math.ceil(v['avg'])) + 1) for c, v in t.items()}

def papers(T, rows, count, start):
    """topics[s][i] and units[ch][i] of `count` papers"""
    top = {}
    for s in 'RGME':
        t = T[s]
        if s == 'R':       # first the drawings (7 or 8 a paper, as in the exam), then the rest
            F = {c: v for c, v in t.items() if c in FIGCH}; N = {c: v for c, v in t.items() if c not in FIGCH}
            f = [7 + (i % 2) for i in range(count)]
            a = spread({c: v['avg'] for c, v in F.items()}, f, *bounds(F), start); b = spread({c: v['avg'] for c, v in N.items()}, [25 - x for x in f], *bounds(N), start)
            top[s] = [{**y, **x} for x, y in zip(a, b)]
        elif s == 'E':
            N = {c: v for c, v in t.items() if c not in PASS}; b = spread({c: v['avg'] for c, v in N.items()}, [20] * count, *bounds(N), start)
            top[s] = [{**y, PASS[i % 2]: 5} for i, y in enumerate(b)]
        else: top[s] = spread({c: v['avg'] for c, v in t.items()}, [25] * count, *bounds(t), start)
        top[s] = [{c: x[c] for c in sorted(x, key=lambda c: -x[c]) if x[c]} for x in top[s]]
    un = {}
    for ch, names in UNITS.items():
        C = collections.Counter(unit_of(r[3], r[5]) for r in rows if r[3] == ch); s = next(k for k in PRE if PRE[k] == ch.split('.')[0])
        sizes = [x.get(ch, 0) for x in top[s]]
        if ch == 'ga.polity':      # one new-criminal-law question in two papers of every three, as in the exam (8 of 12)
            un[ch] = [{'constitution': z - (i % 3 != 2), 'BNS / BNSS': int(i % 3 != 2)} if z else {} for i, z in enumerate(sizes)]
        else: un[ch] = spread({u: C[u] for u in names}, sizes, {u: 0 for u in names}, {u: 3 if u == 'emotional intelligence' else 2 for u in names}, start)
        un[ch] = [{u: v for u, v in x.items() if v} for x in un[ch]]
    return top, un

def main():
    log = f'{BASE}/LOG.md'
    if os.path.exists(f'{KIT}/plan.json') and os.path.exists(log) and re.search(r'^\| *\d+ ', open(log, encoding='utf-8').read(), re.M) and '--force' not in sys.argv:
        sys.exit('plan.json is frozen: LOG.md shows a built mock. (--force only if Ashish asks for a new plan.)')
    rows = pyq_rows(); T, n = tables(rows)
    P = dict(source=f'{n} papers of SSC CPO 2026 Paper I (pyq-kits/cpo2026)', chapters={s: T[s] for s in 'RGME'}, left_out={s: T[s + '_left_out'] for s in 'RGME'}, full={}, sectional={})
    for key, count, start in (('full', NFULL, .5), ('sectional', NSET, .2)):
        top, un = papers(T, rows, count, start)
        for i in range(count):
            lv = 'Selection' if i < SPLIT[key] else 'Topper'
            P[key][str(i + 1)] = dict(level=lv, difficulty={s: LV[lv][s] for s in 'RGME'}, topics={s: top[s][i] for s in 'RGME'}, units={c: un[c][i] for c in un if un[c][i]})
    json.dump(P, open(f'{KIT}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    L = ['# SSC CPO mocks – plan of every paper', '', f'Made by `kit/plan.py` from {P["source"]}. Frozen once Mock 1 is built. `python3 kit/plan.py show m01` (or `s01`) prints one paper in full, with the units.', '',
         f'Levels, easy / moderate / hard of 25 (Reasoning, General Awareness, Quant, English):', '']
    for k, v in LV.items(): L.append(f'- **{k} level** ' + ', '.join('/'.join(map(str, v[s])) for s in 'RGME') + ' = ' + ' / '.join(str(sum(v[s][i] for s in 'RGME')) for i in range(3)))
    for key, h in (('full', '## Full mocks (100 questions: Reasoning Q1–25, General Awareness Q26–50, Quant Q51–75, English Q76–100)'), ('sectional', '## Sectional sets (set NN = Test NN of all four sections, 25 questions each)')):
        L += ['', h, '', '| No. | Level | Reasoning | General Awareness | Quant | English |', '|---|---|---|---|---|---|']
        for i, d in P[key].items(): L.append(f'| {i} | {d["level"]} | ' + ' | '.join(', '.join(f'{c.split(".", 1)[1]} {v}' for c, v in d['topics'][s].items()) for s in 'RGME') + ' |')
    open(f'{BASE}/PLAN.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('plan written from', n, 'papers:', NFULL, 'full mocks,', NSET, 'sectional sets')

def show(mid):
    sec, num = frame(mid); d = plan()['sectional' if sec else 'full'][str(num)]; print(f'{mid}: {d["level"]} level')
    for s in 'RGME':
        e, m, h = d['difficulty'][s]; x = f'  ({sum(v for c, v in d["topics"][s].items() if c in FIGCH)} from the figure chapters)' if s == 'R' else ''
        print(f'\n{SUBJ[s]}  Q{FR[s][0]}-{FR[s][1]}  easy {e} / moderate {m} / hard {h}{x}')
        for c, v in d['topics'][s].items():
            print(f'   {v}  {c}')
            for u, k in d['units'].get(c, {}).items(): print(f'        {k}  {u}')
if __name__ == '__main__': show(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == 'show' else main()
