#!/usr/bin/env python3
"""Makes kit/plan.json and ../PLAN.md: the topic counts and the level of every full mock (1-100) and every sectional test (1-25 per subject).
Counted from the real papers in pyq-kits/groupd2025 (the August 2026 shifts), so every mock has the topic mix of a real shift and,
over the series, every topic comes as often as it came in the exam.

  python3 kit/plan.py            writes both files
RUN IT ONLY BEFORE MOCK 1 IS BUILT. After that the plan is frozen (a new plan would not fit the mocks already built); it refuses when LOG.md has a row for a built mock, unless --force."""
import sys; sys.dont_write_bytecode = True
import os, re, json, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
C = collections.Counter

# ---- level of each paper: easy / moderate / hard per subject (real shifts: 57-86 easy, average 73 / 25 / 2) ----
LEVELS = {   # name: (mocks from-to, M, R, S, G)
 'A1': ((1, 10),   (18, 7, 0),  (26, 4, 0),  (23, 2, 0), (11, 8, 1)),     # 78 / 21 / 1   like the easier real shifts
 'A2': ((11, 20),  (17, 7, 1),  (24, 6, 0),  (22, 3, 0), (10, 9, 1)),     # 73 / 25 / 2   the average real shift
 'A3': ((21, 30),  (15, 9, 1),  (22, 8, 0),  (20, 5, 0), (9, 9, 2)),      # 66 / 31 / 3   like the hardest real shifts (14 Aug 2026)
 'B1': ((31, 50),  (13, 10, 2), (20, 9, 1),  (19, 6, 0), (8, 10, 2)),     # 60 / 35 / 5   one notch above
 'B2': ((51, 75),  (12, 11, 2), (18, 10, 2), (18, 6, 1), (7, 11, 2)),     # 55 / 38 / 7
 'C':  ((76, 100), (10, 12, 3), (16, 11, 3), (16, 7, 2), (6, 12, 2))}     # 48 / 42 / 10  topper level
SLEVELS = {  # sectional tests, 25 questions each: (tests from-to, M, R, S, G)
 'A': ((1, 8),   (17, 7, 1),  (20, 5, 0), (22, 3, 0), (12, 12, 1)),       # real-paper level
 'B': ((9, 18),  (13, 10, 2), (16, 8, 1), (19, 6, 0), (10, 12, 3)),       # one notch above
 'C': ((19, 25), (10, 12, 3), (13, 9, 3), (16, 7, 2), (8, 13, 4))}        # topper level
DROP = 0.12        # a chapter seen less than once in 8 papers is left out of the plan

def tables(rows):
    sets = sorted({r[0] for r in rows}); n = len(sets); T = {}
    for s in 'MRSG':
        per = collections.defaultdict(lambda: [0] * n)
        for r in rows:
            if r[2] == s: per[r[3]][sets.index(r[0])] += 1
        keep = {c: v for c, v in per.items() if sum(v) / n >= DROP}
        size = FULL[s][1] - FULL[s][0] + 1; tot = sum(sum(v) for v in keep.values()) / n
        T[s] = {c: dict(avg=sum(v) / n * size / tot, lo=min(v), hi=max(v)) for c, v in sorted(keep.items(), key=lambda x: -sum(x[1]))}
        T[s + '_left_out'] = sorted(c for c in per if c not in keep)
    return T, n

def spread(avg, size, count, lo, hi, start=0.5):
    """count papers; each gets whole numbers adding up to size, and over the papers every topic gets its average"""
    acc = {c: start * a for c, a in avg.items()}; out = []
    for _ in range(count):
        for c in avg: acc[c] += avg[c]
        got = {c: min(max(int(math.floor(acc[c])), lo[c]), hi[c]) for c in avg}
        while sum(got.values()) != size:
            if sum(got.values()) < size: c = max((c for c in avg if got[c] < hi[c]), key=lambda c: acc[c] - got[c]); got[c] += 1
            else: c = min((c for c in avg if got[c] > lo[c]), key=lambda c: acc[c] - got[c]); got[c] -= 1
        for c in avg: acc[c] -= got[c]
        out.append({c: v for c, v in got.items() if v})
    return out

def bounds(t, scale=1.0):      # a mock stays near a typical paper: never outside what the real shifts showed, and within about one of the average
    lo = {c: max(int(math.floor(v['lo'] * scale)), int(math.floor(v['avg'] * scale)) - 1, 0) for c, v in t.items()}
    hi = {c: min(int(math.ceil(v['hi'] * scale)), int(math.ceil(v['avg'] * scale)) + 1) for c, v in t.items()}
    return lo, hi

def main():
    log = f'{BASE}/LOG.md'
    if os.path.exists(f'{KIT}/plan.json') and os.path.exists(log) and re.search(r'^\| *\d+ *\|', open(log, encoding='utf-8').read(), re.M) and '--force' not in sys.argv:
        sys.exit('plan.json is frozen: LOG.md shows a built mock. (--force only if Ashish asks for a new plan.)')
    rows = pyq_rows(); T, n = tables(rows); sub = json.load(open(f'{KIT}/science_sub.json', encoding='utf-8'))
    P = dict(source=f'{n} shifts of August 2026 (pyq-kits/groupd2025)', chapters={s: T[s] for s in 'MRSG'}, left_out={s: T[s + '_left_out'] for s in 'MRSG'}, full={}, sectional={})
    per = {}
    for s in 'MRSG':
        lo, hi = bounds(T[s]); per[s] = spread({c: v['avg'] for c, v in T[s].items()}, FULL[s][1] - FULL[s][0] + 1, 100, lo, hi)
    def science(topics, seed):      # the Class 9-10 units inside Physics / Chemistry / Biology, shared out the same way
        out = {}
        for ch in ('ga.physics', 'ga.chemistry', 'ga.biology'):
            k = topics.get(ch, 0)
            if not k: continue
            a = sub[ch]; tot = sum(a.values()); avg = {x: v * k / tot for x, v in a.items()}
            seed[ch] = seed.get(ch) or {x: 0.5 * v for x, v in avg.items()}
            for x in avg: seed[ch][x] += avg[x]
            got = {x: int(seed[ch][x]) for x in avg}
            while sum(got.values()) < k: x = max(avg, key=lambda x: seed[ch][x] - got[x]); got[x] += 1
            while sum(got.values()) > k: x = min((x for x in avg if got[x]), key=lambda x: seed[ch][x] - got[x]); got[x] -= 1
            for x in avg: seed[ch][x] -= got[x]
            out[ch] = {x: v for x, v in got.items() if v}
        return out
    seed = {}
    for m in range(1, 101):
        name, lv = next((k, v) for k, v in LEVELS.items() if v[0][0] <= m <= v[0][1])
        P['full'][str(m)] = dict(level=name, difficulty={s: list(lv[1 + 'MRSG'.index(s)]) for s in 'MRSG'}, topics={s: per[s][m - 1] for s in 'MRSG'}, science=science(per['S'][m - 1], seed))
    sper = {}
    for s in 'MRSG':      # a sectional test is 25 questions of one subject: Reasoning scaled from 30, General Awareness from 20
        k = 25 / (FULL[s][1] - FULL[s][0] + 1); lo, hi = bounds(T[s], k)
        sper[s] = spread({c: v['avg'] * k for c, v in T[s].items()}, 25, 25, lo, hi, start=0.15)
    seed = {}
    for t in range(1, 26):
        name, lv = next((k, v) for k, v in SLEVELS.items() if v[0][0] <= t <= v[0][1])
        P['sectional'][str(t)] = dict(level=name, difficulty={s: list(lv[1 + 'MRSG'.index(s)]) for s in 'MRSG'}, topics={s: sper[s][t - 1] for s in 'MRSG'}, science=science(sper['S'][t - 1], seed))
    json.dump(P, open(f'{KIT}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    # ---- PLAN.md ----
    L = ['# RRB Group D mocks – plan of every paper', '', f'Made by `kit/plan.py` from {P["source"]}. Frozen once Mock 1 is built. `python3 kit/plan.py show m001` (or `s01`) prints one paper in full, with the Science units.', '',
         '## Full mocks (100 questions, in the order of the real papers: Science Q1–25, Maths Q26–50, Reasoning Q51–80, General Awareness Q81–100)', '']
    sh = lambda c: c.split('.', 1)[1]
    for name, lv in LEVELS.items():
        e, mo, h = (sum(x[i] for x in lv[1:]) for i in range(3)); L.append(f'- **{name}** Mock {lv[0][0]}–{lv[0][1]}: easy {e} / moderate {mo} / hard {h} (Maths {"/".join(map(str, lv[1]))}, Reasoning {"/".join(map(str, lv[2]))}, Science {"/".join(map(str, lv[3]))}, GA {"/".join(map(str, lv[4]))})')
    L += ['', '| Mock | Level | Maths | Reasoning | Science | General Awareness |', '|---|---|---|---|---|---|']
    row = lambda d: ' | '.join(', '.join(f'{sh(c)} {v}' for c, v in d['topics'][s].items()) for s in 'MRSG')
    for m in range(1, 101): d = P['full'][str(m)]; L.append(f'| {m} | {d["level"]} | {row(d)} |')
    L += ['', '## Sectional tests (25 questions each; set NN = Test NN of all four subjects)', '']
    for name, lv in SLEVELS.items(): L.append(f'- **{name}** Test {lv[0][0]}–{lv[0][1]}: Maths {"/".join(map(str, lv[1]))}, Reasoning {"/".join(map(str, lv[2]))}, Science {"/".join(map(str, lv[3]))}, GA {"/".join(map(str, lv[4]))} (easy/moderate/hard)')
    L += ['', '| Test | Level | Maths | Reasoning | Science | General Awareness |', '|---|---|---|---|---|---|']
    for t in range(1, 26): d = P['sectional'][str(t)]; L.append(f'| {t} | {d["level"]} | {row(d)} |')
    open(f'{BASE}/PLAN.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('plan written:', n, 'shifts ->', 100, 'full mocks,', 25, 'sectional sets')

def show(mid):
    sec, num, fr = frame(mid); d = plan()['sectional' if sec else 'full'][str(num)]
    print(f'{mid}: level {d["level"]}')
    for s in sorted('MRSG', key=lambda s: fr[s][0]):
        e, m, h = d['difficulty'][s]; print(f'\n{SUBJ[s]}  Q{fr[s][0]}-{fr[s][1]}  easy {e} / moderate {m} / hard {h}')
        for c, v in d['topics'][s].items():
            print(f'   {v}  {c}')
            for x, k in d['science'].get(c, {}).items(): print(f'        {k}  {x}')

if __name__ == '__main__':
    show(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == 'show' else main()
