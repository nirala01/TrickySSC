#!/usr/bin/env python3
"""Makes kit/plan.json and ../PLAN.md: chapter counts, units and level of every Paper II full mock (1-30) and every sectional test (1-30 per section).
Reasoning, General Awareness, Quant: counted from the 12 real papers of SSC CPO 2026 Paper I (the notification gives both papers one syllabus), scaled from 25 to 20 questions.
English: counted from the two latest real Paper II papers (EPYQ below; how they were read: ../PYP-NOTES.md).

  python3 kit/plan.py            writes both files (only before Mock 1; frozen after that, --force overrides)
  python3 kit/plan.py show p01   one paper in full (q01 = sectional set)"""
import sys; sys.dont_write_bytecode = True
import os, re, json, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
# ---- level: the notification says Paper II is harder than Paper I, so each level is one step above the same level of the Paper I mocks. Easy / moderate / hard of the section ----
LV = {'Selection': dict(R=(8, 9, 3), G=(7, 9, 4), M=(8, 8, 4), E=(42, 42, 16)),        # 65 / 68 / 27 of 160 = 41 / 42 / 17 %
      'Topper':    dict(R=(5, 10, 5), G=(4, 10, 6), M=(5, 9, 6), E=(28, 48, 24))}      # 42 / 77 / 41 of 160 = 26 / 48 / 26 %
SPLIT = {'full': 20, 'sectional': 20}      # last Selection paper
DROP = 0.12                                # a chapter seen in 1 of the 12 papers is left out
# ---- English: questions of 200 in the real Paper II of 28 Nov 2026 (latest, weight 3) and of 8 Mar 2025 (weight 1). para-jumbles: (parts of a sentence, sentences of a paragraph) ----
EPYQ = {'eng.reading-comprehension': (45, 25), 'eng.cloze-test': (15, 25), 'eng.narration': (15, 28), 'eng.active-passive': (14, 25), 'eng.para-jumbles': (23, 17), 'eng.spelling': (20, 3),
        'eng.sentence-improvement': (9, 22), 'eng.fill-blanks': (13, 9), 'eng.idioms-phrases': (10, 10), 'eng.error-spotting': (6, 20), 'eng.synonyms': (10, 6), 'eng.one-word': (8, 7),
        'eng.antonyms': (6, 3), 'eng.homonyms': (6, 0)}
JUMBLE = {'parts of a sentence': (13, 0), 'sentences of a paragraph': (10, 17)}
mix = lambda x: (3 * x[0] + x[1]) / 8       # of 100 questions
PASSAGES = [(20, 10), (25, 5), (20, 10), (20, 5)]      # comprehension, cloze: 5 or 6 passages a paper, by turns

def tables(rows):
    sets = sorted({r[0] for r in rows}); n = len(sets); T = {}
    for s in 'RGME':
        per = collections.defaultdict(lambda: [0] * n)
        for r in rows:
            if r[2] == s: per[r[3]][sets.index(r[0])] += 1
        T[s] = {c: dict(avg=.8 * sum(v) / n, lo=int(.8 * min(v)), hi=math.ceil(.8 * max(v))) for c, v in sorted(per.items(), key=lambda x: -sum(x[1])) if sum(v) / n >= DROP}
        if s == 'E': T[s] = {c: dict(avg=mix(v), lo=int(min(v) / 2), hi=math.ceil(max(v) / 2)) for c, v in sorted(EPYQ.items(), key=lambda x: -mix(x[1]))}
        if s == 'E':
            for c in PASS: T[s][c]['lo'], T[s][c]['hi'] = T[s][c]['lo'] // 5 * 5, -(-T[s][c]['hi'] // 5) * 5      # passages have 5 questions
        T[s + '_left_out'] = sorted(c for c in per if c not in T[s]) if s != 'E' else []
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
        if s == 'R':       # first the drawings (6 a paper: 30%, as in the exam), then the rest
            F = {c: v for c, v in t.items() if c in FIGCH}; N = {c: v for c, v in t.items() if c not in FIGCH}
            f = [6] * count
            a = spread({c: v['avg'] for c, v in F.items()}, f, *bounds(F), start); b = spread({c: v['avg'] for c, v in N.items()}, [20 - x for x in f], *bounds(N), start)
            top[s] = [{**y, **x} for x, y in zip(a, b)]
        elif s == 'E':
            N = {c: v for c, v in t.items() if c not in PASS}; b = spread({c: v['avg'] for c, v in N.items()}, [100 - sum(PASSAGES[i % 4]) for i in range(count)], *bounds(N), start)
            top[s] = [{**y, **dict(zip(PASS, PASSAGES[i % 4]))} for i, y in enumerate(b)]
        else: top[s] = spread({c: v['avg'] for c, v in t.items()}, [20] * count, *bounds(t), start)
        top[s] = [{c: x[c] for c in sorted(x, key=lambda c: -x[c]) if x[c]} for x in top[s]]
    un = {}      # units
    for ch, names in UNITS.items():
        C = collections.Counter(unit_of(r[3], r[5]) for r in rows if r[3] == ch); s = next(k for k in PRE if PRE[k] == ch.split('.')[0])
        sizes = [x.get(ch, 0) for x in top[s]]
        if ch == 'ga.polity':      # one new-criminal-law question in two papers of every three, as in the exam (8 of 12)
            un[ch] = [{'constitution': z - (i % 3 != 2), 'BNS / BNSS': int(i % 3 != 2)} if z else {} for i, z in enumerate(sizes)]
        elif s == 'E': un[ch] = spread({u: mix(JUMBLE[u]) for u in names}, sizes, {u: 3 for u in names}, {u: 9 for u in names}, start)
        else: un[ch] = spread({u: C[u] for u in names}, sizes, {u: 0 for u in names}, {u: 3 if u == 'emotional intelligence' else 2 for u in names}, start)
        un[ch] = [{u: v for u, v in x.items() if v} for x in un[ch]]
    return top, un

def main():
    log = f'{BASE}/LOG.md'
    if os.path.exists(f'{KIT}/plan.json') and os.path.exists(log) and re.search(r'^\| *\d+ ', open(log, encoding='utf-8').read(), re.M) and '--force' not in sys.argv:
        sys.exit('plan.json is frozen: LOG.md shows a built mock. (--force only if Ashish asks for a new plan.)')
    rows = pyq_rows(); T, n = tables(rows)
    P = dict(source=f'{n} papers of SSC CPO 2026 Paper I (pyq-kits/cpo2026) and, for English, the Paper II of 28 Nov 2026 and 8 Mar 2025', chapters={s: T[s] for s in 'RGME'}, left_out={s: T[s + '_left_out'] for s in 'RGME'}, full={}, sectional={})
    for key, count, start in (('full', NFULL, .5), ('sectional', NSET, .2)):
        top, un = papers(T, rows, count, start)
        for i in range(count):
            lv = 'Selection' if i < SPLIT[key] else 'Topper'
            P[key][str(i + 1)] = dict(level=lv, difficulty={s: LV[lv][s] for s in 'RGME'}, topics={s: top[s][i] for s in 'RGME'}, units={c: un[c][i] for c in un if un[c][i]})
    json.dump(P, open(f'{KIT}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    L = ['# SSC CPO Paper II mocks – plan of every paper', '', f'Made by `kit/plan.py` from {P["source"]}. Frozen once Mock 1 is built. `python3 kit/plan.py show p01` (or `q01`) prints one paper in full, with the units.', '',
         f'Levels, easy / moderate / hard (Reasoning of 20, General Awareness of 20, Quant of 20, English of 100):', '']
    for k, v in LV.items(): L.append(f'- **{k} level** ' + ', '.join('/'.join(map(str, v[s])) for s in 'RGME') + ' = ' + ' / '.join(str(sum(v[s][i] for s in 'RGME')) for i in range(3)))
    for key, h in (('full', '## Full mocks (160 questions: Reasoning Q1–20, General Awareness Q21–40, Quant Q41–60, English Q61–160)'), ('sectional', '## Sectional sets (set NN = Test NN of all four sections: 20, 20, 20 and 100 questions)')):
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
