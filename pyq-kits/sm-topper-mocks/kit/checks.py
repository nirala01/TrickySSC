#!/usr/bin/env python3
"""Fails (exit 1) if a built mock breaks BLUEPRINT.md.   usage: python3 kit/checks.py m101"""
import sys; sys.dont_write_bytecode = True
import csv, os, re
from collections import Counter
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT)
import build_mock as B
err = []; bad = lambda *a: err.append(' '.join(map(str, a)))
mid = sys.argv[1]; num = int(mid[1:]); D = os.path.abspath(f'{KIT}/../mocks/{mid}'); P = f'rrb-station-master-2026-mock-{num}'
if not 101 <= num <= 125: bad('Topper mocks are 101-125')
Q, M = B.read(D); ch = lambda a, b: Counter(M[n][1] for n in range(a, b + 1))
def rng(c, name, ids, lo, hi):
    k = sum(v for x, v in c.items() if x in ids or (isinstance(ids, str) and x.startswith(ids)))
    if not lo <= k <= hi: bad(name, k, f'not in {lo}-{hi}')

# ---- topics (BLUEPRINT section 2) ----
c = ch(1, 8)
for name, i, lo, hi in (('Units', 'sci.units-measurement', 1, 1), ('Mass, weight, density', 'sci.mass-weight-density', 1, 1), ('Work, power, energy', 'sci.work-power-energy', 1, 2), ('Friction', 'sci.friction', 0, 1),
                        ('Speed, velocity', 'sci.speed-velocity', 1, 1), ('Heat', 'sci.heat-temperature', 1, 1), ('Electricity', 'sci.electricity', 1, 2), ('Simple machines', 'sci.simple-machines', 1, 1)): rng(c, name, [i], lo, hi)
c = ch(9, 30); q = 'quant.'
for name, i, lo, hi in (('Number system', ['number-system'], 1, 2), ('LCM-HCF', ['lcm-hcf'], 1, 1), ('Ratio', ['ratio-proportion'], 1, 2), ('Average', ['average'], 1, 1), ('Percentage', ['percentage'], 1, 2),
                        ('Profit, loss, discount', ['profit-loss', 'discount'], 2, 2), ('TSD', ['time-speed-distance'], 2, 2), ('Time and work', ['time-work'], 1, 2), ('Algebra', ['algebra'], 2, 3), ('AP', ['series-ap-gp'], 1, 1),
                        ('Geometry', ['geometry'], 2, 2), ('Trigonometry', ['trigonometry', 'height-distance'], 2, 2), ('Mensuration', ['mensuration'], 2, 3), ('Probability', ['probability'], 1, 1), ('Statistics', ['statistics'], 1, 1)):
    rng(c, name, [q + x for x in i], lo, hi)
if set(ch(31, 60)) != {'quant.data-interpretation'}: bad('Q31-60 must all be quant.data-interpretation')
LOG = ['reason.syllogism', 'reason.statement-conclusion', 'reason.blood-relation', 'reason.calendar-clock', 'reason.puzzle']
if [M[n][1] for n in range(61, 66)] != LOG: bad('Q61-65 must be', LOG)
if set(ch(66, 80)) != {'eng.reading-comprehension'}: bad('Q66-80 must be reading comprehension')
for a, name, pre in ((81, 'analogy', ('reason.analogy',)), (86, 'series', ('reason.series',)), (91, 'coding-decoding', ('reason.coding-decoding',)), (96, 'ranking and arrangement', ('reason.ranking-arrangement', 'reason.seating-arrangement'))):
    if not all(M[n][1].startswith(pre) for n in range(a, a + 5)): bad(f'Q{a}-{a + 4} must be', name)

# ---- sets ----
for a in (66, 71, 76):
    if '||' not in Q[a]['EN'] or not all('@SET' in Q[n]['EN'] for n in range(a + 1, a + 5)): bad(f'passage of Q{a}-{a + 4}: "passage || question" on Q{a}, "@SET question" on the rest')
    else:
        w = len(Q[a]['EN'].split('||')[0].split())
        if not 280 <= w <= 380: bad(f'passage of Q{a} has {w} words (280-380 wanted)')
for a in (31, 36, 41, 46, 51):
    if '[FIGURE-BASED]' not in Q[a]['EN'] or not all(Q[n].get('FIG') == str(a) for n in range(a + 1, a + 5)): bad(f'DI set Q{a}-{a + 4}: [FIGURE-BASED] on Q{a} and "FIG: {a}" on the other four')

# ---- difficulty (BLUEPRINT section 3) ----
d = Counter(v[2] for v in M.values())      # the same level in all 25 mocks
if (d['easy'], d['moderate'], d['hard']) != (9, 52, 39): bad('difficulty', dict(d), 'expected easy 9, moderate 52, hard 39')
PARTS = ((1, 30, 3, 12, 'Science + Maths'), (31, 60, 2, 12, 'DI'), (61, 80, 2, 7, 'Logical Capability'), (81, 100, 2, 8, 'Mental Reasoning'))
hard = [sum(M[n][2] == 'hard' for n in range(a, b + 1)) for a, b, *_ in PARTS]
for (a, b, e, h, name), got in zip(PARTS, hard):
    ez = sum(M[n][2] == 'easy' for n in range(a, b + 1))
    if abs(got - h) > 1: bad('hard questions in', name, got, f'({h} wanted, one more or less allowed)')
    if abs(ez - e) > 1: bad('easy questions in', name, ez, f'({e} wanted, one more or less allowed)')

# ---- CSVs ----
def rd(k):
    p = f'{D}/out/{P}-{k}.csv'
    if not os.path.exists(p): bad('missing', k, '(run build_mock.py)'); return []
    return list(csv.DictReader(open(p, encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-EN'), rd('questions-HI'), rd('solutions-EN'), rd('solutions-HI')
if all(len(x) == 100 for x in (qe, qh, se, sh)):
    if [r['chapter'] for r in qe] != [M[n][1] for n in B.NUMS] or [r['correct'] for r in qe] != [Q[n]['ANS'] for n in B.NUMS]: bad('CSVs are older than the source: run build_mock.py again')
    ks = ''.join(r['correct'] for r in qe); key = Counter(ks)
    for x in 'ABCD':
        if not 21 <= key[x] <= 29: bad('answer', x, 'used', key[x], 'times (21-29 wanted)')
    if re.search(r'(.)\1\1\1', ks): bad('the same answer four times in a row')
    dev = re.compile(r'[\u0900-\u097F]')
    for a, b, s, t in zip(qe, qh, se, sh):
        n = int(a['qNum']); sub = B.letter(n)
        if a['subject'] != B.SUBJ[sub] or b['subject'] != a['subject'] or a['correct'] != b['correct']: bad(n, 'subject / key differ')
        for row, lang in ((a, 'EN'), (b, 'HI')):
            o = [row['option_' + x] for x in 'ABCD']
            if len(set(o)) < 4 or any(not x.strip() for x in o) or not row['text'].strip(): bad(n, lang, 'options / text')
            if row['text'].count('\\(') != row['text'].count('\\)') or '@SET' in row['text'] or '||' in row['text']: bad(n, lang, 'katex or set text in the question')
        if sub == 'E':
            if any(a[k] != b[k] for k in ('text', 'option_A', 'option_B', 'option_C', 'option_D')): bad(n, 'reading comprehension must be the same on both papers')
        else:
            if not dev.search(b['text']): bad(n, 'question has no Hindi')
            if dev.search(a['text'] + ''.join(a['option_' + x] for x in 'ABCD') + s['explanation'] + s['trick']): bad(n, 'Hindi inside the English paper')
            if not dev.search(t['explanation']): bad(n, 'solution has no Hindi')
        for x, lang in ((s, 'EN'), (t, 'HI')):
            e = x['explanation']; raw = e + x['trick']
            if sub in 'MDLR' and e.count('sol-step') < 4: bad(n, lang, 'steps', e.count('sol-step'), '(4 wanted)')
            if sub == 'S' and (e.count('sol-bullet"') < 5 or e.count('sol-section') != 1): bad(n, lang, '4 points + the formula wanted')
            if sub == 'E' and e.count('sol-bullet"') + e.count('sol-line') < 2: bad(n, lang, 'the proving line of the passage + the reason wanted')
            if not x['trick'].strip() or not x['concept'].strip(): bad(n, lang, 'trick / concept')
            if raw.count('\\(') != raw.count('\\)') or '\t' in raw or '\u00a6' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(n, lang, 'katex / Rs / unsplit line')
    for r in qe + qh + se + sh:      # a pair of $ signs can be turned into maths by an uploader option
        if any(v.count('$') > 1 for v in r.values()): bad(r['qNum'], 'two $ signs in one field')
    # ---- figures ----
    fd = f'{D}/fig'; F = set(os.listdir(fd)) if os.path.isdir(fd) else set()
    for r in qe:
        n = r['qNum']; optfig = all(re.fullmatch(r'\(figure \d\)', r['option_' + x]) for x in 'ABCD')
        if optfig and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): bad(n, 'option figures missing')
        if '[FIGURE-BASED]' in r['text'] and f'Q{n}_stem.png' not in F: bad(n, 'stem figure missing')
        if f'Q{n}_stem.png' in F and '[FIGURE-BASED]' not in r['text']: bad(n, 'has a figure but no [FIGURE-BASED] tag')
        need = r['chapter'] in ('quant.mensuration', 'quant.geometry', 'quant.trigonometry', 'quant.height-distance', 'reason.ranking-arrangement', 'reason.seating-arrangement') or 31 <= int(n) <= 55
        if need and f'Q{n}_sol.png' not in F: bad(n, 'solution figure missing', r['chapter'])
    if not os.path.exists(f'{D}/out/{P}-figures.docx'): bad('figures docx missing')
    print(mid, '| level', dict(d), 'hard by part', hard, '| answers', dict(sorted(key.items())), '| question images', len([f for f in F if not f.endswith('_sol.png')]), '| solution figures', len([f for f in F if f.endswith('_sol.png')]))
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
