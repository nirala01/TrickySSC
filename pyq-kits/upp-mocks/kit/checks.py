#!/usr/bin/env python3
"""Fails (exit 1) if a built mock breaks BLUEPRINT.md.   usage: python3 kit/checks.py mNN  (full mock)  |  sNN  (sectional set)"""
import sys; sys.dont_write_bytecode = True
import csv, os, re, importlib.util
from collections import Counter
KIT = os.path.dirname(os.path.abspath(__file__)); mid = sys.argv[1]; num = int(mid[1:]); SEC = mid[0] == 's'
D = os.path.abspath(f'{KIT}/../mocks/{mid}'); P = f'up-police-constable-2026-{"sec-set" if SEC else "mock"}-{num:02d}'
sp = importlib.util.spec_from_file_location('meta', f'{D}/meta.py'); meta = importlib.util.module_from_spec(sp); sp.loader.exec_module(meta); M = meta.M
err = []; bad = lambda *a: err.append(' '.join(map(str, a)))
def rd(k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-EN'), rd('questions-HI'), rd('solutions-EN'), rd('solutions-HI')

# ---- 1. frame ----
for k, r in (('questions-EN', qe), ('questions-HI', qh), ('solutions-EN', se), ('solutions-HI', sh)):
    if [int(x['qNum']) for x in r] != list(range(1, 151)): bad(k, 'is not Q1-150')
sec = Counter(v[0] for v in M.values())
SETQ = {'G': (1, 38), 'H': (39, 75), 'N': (76, 109), 'R': (110, 150)}      # a sectional set: one block per subject, the uploader cuts it here
for s, lo, hi in (('G', 38, 38), ('H', 37, 37), ('N', 34, 34), ('R', 41, 41)) if SEC else (('G', 38, 38), ('H', 37, 37), ('N', 32, 35), ('R', 40, 43)):
    if not lo <= sec[s] <= hi: bad('section', s, sec[s], f'not in {lo}-{hi}')

# ---- 2. topics (BLUEPRINT section 3) ----
T = {  # name: (chapter ids, min, max)
 'Current affairs': (['ga.current-affairs'], 6, 7), 'Indian geography': (['ga.geography-india'], 4, 5), 'Economy': (['ga.economics'], 3, 4),
 'World geography': (['ga.geography-world'], 3, 3), 'Art & culture': (['ga.art-culture'], 3, 3), 'Polity': (['ga.polity'], 2, 2),
 'Organisations': (['ga.static-organizations'], 2, 2), 'Important days': (['ga.static-days-events'], 2, 2), 'Awards': (['ga.static-awards'], 2, 2),
 'Books & authors': (['ga.static-books-authors'], 2, 2), 'Modern history': (['ga.history-modern'], 1, 2), 'Ancient history': (['ga.history-ancient'], 1, 1),
 'Medieval history': (['ga.history-medieval'], 0, 1), 'Physics': (['ga.physics'], 1, 1), 'Biology': (['ga.biology'], 1, 1), 'Chemistry': (['ga.chemistry'], 0, 1),
 'Static misc': (['ga.static-misc'], 1, 2), 'Computer': (['ga.computer'], 0, 1), 'Sports': (['ga.static-sports'], 0, 1), 'Schemes': (['ga.static-schemes'], 0, 1),
 'Hindi literature': (['hindi.other'], 7, 7), 'Grammar + viram chinh': (['hindi.vyakaran', 'hindi.vakya-bhed'], 6, 8), 'Shabd-bhed': (['hindi.shabd-bhed'], 2, 4),
 'Muhavare': (['hindi.muhavare-lokoktiyan'], 4, 4), 'Ek shabd': (['hindi.anek-shabd'], 4, 4), 'Gadyansh': (['hindi.gadyansh'], 3, 3),
 'Upsarg-pratyay': (['hindi.upsarg-pratyay'], 2, 2), 'Samas': (['hindi.samas'], 1, 2), 'Paryayvachi': (['hindi.paryayvachi'], 1, 2), 'Vilom': (['hindi.vilom'], 1, 1),
 'Sandhi': (['hindi.sandhi'], 1, 1), 'Anekarthi': (['hindi.anekarthi-shabd'], 0, 1),
 'LCM & HCF': (['quant.lcm-hcf'], 3, 3), 'Data interpretation': (['quant.data-interpretation'], 2, 3), 'Percentage': (['quant.percentage'], 2, 3),
 'Fractions & decimals': (['quant.decimal-fraction'], 2, 3), 'Number system': (['quant.number-system'], 2, 2), 'Mensuration': (['quant.mensuration'], 2, 2),
 'Probability / P&C': (['quant.probability', 'quant.other'], 2, 2), 'TSD': (['quant.time-speed-distance'], 1, 2), 'Average': (['quant.average'], 1, 2),
 'Ratio': (['quant.ratio-proportion'], 1, 2), 'Simplification': (['quant.simplification'], 1, 2), 'Profit & loss': (['quant.profit-loss'], 1, 2),
 'Time & work': (['quant.time-work'], 1, 2), 'Partnership': (['quant.partnership'], 1, 1), 'CI': (['quant.compound-interest'], 1, 1), 'SI': (['quant.simple-interest'], 1, 1),
 'Ages': (['quant.ages'], 1, 1), 'Algebra': (['quant.algebra'], 0, 1), 'Mixture': (['quant.mixture-alligation'], 0, 1), 'Discount': (['quant.discount'], 0, 1),
 'Rare (pipes/statistics/geometry)': (['quant.pipe-cistern', 'quant.statistics', 'quant.geometry'], 0, 1),
 'Word formation / dictionary': (['reason.word-formation'], 6, 7), 'Series': (['reason.series'], 5, 6), 'Direction': (['reason.direction-distance'], 5, 6),
 'Coding': (['reason.coding-decoding'], 4, 4), 'Ranking': (['reason.ranking-arrangement'], 2, 3), 'Venn': (['reason.venn-diagram'], 2, 3), 'Calendar & clock': (['reason.calendar-clock'], 2, 3),
 'Math operations': (['reason.mathematical-operations'], 1, 2), 'Statement-conclusion': (['reason.statement-conclusion'], 1, 1), 'Seating': (['reason.seating-arrangement'], 1, 1),
 'Blood relation': (['reason.blood-relation'], 1, 1), 'Syllogism': (['reason.syllogism'], 1, 1),
 'Mirror / water / rotation (reason.other)': (['reason.mirror-image', 'reason.water-image', 'reason.other'], 1, 2), 'Figure completion / counting': (['reason.figure-completion', 'reason.counting-figures', 'reason.figure-series'], 1, 1),
 'Puzzle / dice / analogy': (['reason.puzzle', 'reason.dice', 'reason.analogy', 'reason.analogy-letter'], 0, 1)}
ch = Counter(v[1] for v in M.values()); known = {c for v in T.values() for c in v[0]}
for c in ch:
    if c not in known: bad('chapter not in the blueprint:', c)
for name, (ids, lo, hi) in T.items():
    n = sum(ch[i] for i in ids)
    if not lo <= n <= hi: bad('topic', name, n, f'not in {lo}-{hi}')
for nm, lo, hi in (('UP_GK', 1, 3), ('CYBER_GST', 1, 2), ('CA_SCITECH', 1, 1), ('CA_DEFENCE', 0, 1), ('VIRAM', 1, 2)):
    if not lo <= len(getattr(meta, nm)) <= hi: bad(nm, len(getattr(meta, nm)), f'not in {lo}-{hi}')

if SEC:
    for s, (a, b) in SETQ.items():
        off = [n for n in range(a, b + 1) if M[n][0] != s]
        if off: bad('set: not', s, 'inside its block', a, b, off)

# ---- 3. section order of the template ----  C = the 19-question numerical core, X = mixed maths + reasoning
ORDER = {'T1': 'CGHX', 'T2': 'XHGCX', 'T3': 'GXHC', 'T4': 'XHGC', 'T5': 'HXGCX', 'T6': 'HCXGX'}
tpl = f'T{(num - 1) % 6 + 1}'
if not SEC and getattr(meta, 'TEMPLATE', tpl) != tpl: bad('template should be', tpl)
runs = []
for n in range(1, 151):
    s = M[n][0]
    if runs and runs[-1][0] == s: runs[-1][1] += 1
    else: runs.append([s, 1])
blocks = []; i = 0; core = 0
while i < len(runs):
    s, k = runs[i]
    if s in 'GH': blocks.append((s, k))
    elif s == 'N' and k >= 17: blocks.append(('C', k)); core += 1      # the pure-maths block (a neighbouring mixed question may touch it)
    else:
        if blocks and blocks[-1][0] == 'X': blocks[-1] = ('X', blocks[-1][1] + k)
        else: blocks.append(('X', k))
    i += 1
if SEC: blocks = 'GHNR grouped'
elif ''.join(b[0] for b in blocks) != ORDER[tpl]: bad('section order', blocks, 'expected', ORDER[tpl])
if not SEC and (core != 1 or not 19 <= max((b[1] for b in blocks if b[0] == 'C'), default=0) <= 21): bad('numerical core is not one block of 19', blocks)
if not SEC and (sum(b[1] for b in blocks if b[0] == 'G') != 38 or sum(b[1] for b in blocks if b[0] == 'H') != 37): bad('GK or Hindi is split', blocks)

# ---- 4. difficulty ---- Band A averages exactly 98/46/6 over mocks 1-25 and rises in three steps, as BLUEPRINT section 4 asks
LEVEL = [(1, 8, 105, 41, 4), (9, 17, 98, 46, 6), (18, 25, 91, 51, 8), (26, 35, 80, 58, 12), (36, 50, 70, 64, 16),
         (51, 60, 98, 46, 6), (61, 70, 91, 51, 8), (71, 80, 80, 58, 12), (81, 100, 70, 64, 16)]      # full mocks 51-100: BLUEPRINT section 4
d = Counter(v[2] for v in M.values()); want = next(x[2:] for x in LEVEL if x[0] <= num <= x[1])
if (d['easy'], d['moderate'], d['hard']) != want: bad('difficulty', dict(d), 'expected easy/moderate/hard', want)

# a sectional set: the same totals, shared out between the four subjects (README, "Sectional sets")
SETLEVEL = [(1, 8, dict(G=(27, 10, 1), H=(26, 10, 1), N=(24, 9, 1), R=(28, 12, 1))), (9, 17, dict(G=(25, 12, 1), H=(24, 11, 2), N=(22, 11, 1), R=(27, 12, 2))),
            (18, 25, dict(G=(23, 13, 2), H=(22, 13, 2), N=(21, 11, 2), R=(25, 14, 2))), (26, 35, dict(G=(20, 15, 3), H=(20, 14, 3), N=(18, 13, 3), R=(22, 16, 3))),
            (36, 50, dict(G=(18, 16, 4), H=(17, 16, 4), N=(16, 14, 4), R=(19, 18, 4)))]
if SEC:
    for s, w in next(x[2] for x in SETLEVEL if x[0] <= num <= x[1]).items():
        c = Counter(v[2] for v in M.values() if v[0] == s)
        if (c['easy'], c['moderate'], c['hard']) != w: bad('difficulty of', s, dict(c), 'expected', w)

# ---- 5. answers ----
key = Counter(r['correct'] for r in qe)
for L in 'ABCD':
    if not 30 <= key[L] <= 45: bad('answer', L, 'used', key[L], 'times (30-45 wanted)')
ks = ''.join(r['correct'] for r in qe)
if SEC:      # every subject is a test of its own
    for s, (a, b) in SETQ.items():
        c = Counter(ks[a - 1:b])
        for L in 'ABCD':
            if not 6 <= c[L] <= 14: bad('answers of', s, L, c[L], 'times (6-14 wanted)')
    for r in qe:      # questions are renumbered on upload, so none may point to another one
        if re.search(r'\bQ\.?\s?\d+|question (?:no\.?|number) ?\d+|प्रश्न (?:सं\.?|संख्या) ?\d+', r['text']): bad(r['qNum'], 'points to another question by number')
if re.search(r'(.)\1\1\1', ks): bad('the same answer four times in a row')

# ---- 6. every row ----
dev = re.compile(r'[\u0900-\u097F]')
for a, b, s, t in zip(qe, qh, se, sh):
    n = int(a['qNum']); sub = M[n][0]
    if a['correct'] != b['correct'] or a['correct'] not in 'ABCD': bad(n, 'key')
    if a['exam'] != 'up-police-constable': bad(n, 'exam')
    if a['chapterId'] not in {x.strip() for x in open(f'{KIT}/../../upp2026/kit/valid_chapters.txt')}: bad(n, 'chapterId', a['chapterId'])
    for row, lang in ((a, 'EN'), (b, 'HI')):
        o = [row['option_' + L] for L in 'ABCD']
        if len(set(o)) < 4 or any(not x.strip() for x in o) or not row['text'].strip(): bad(n, lang, 'options / text')
        if row['text'].count('\\(') != row['text'].count('\\)'): bad(n, lang, 'katex in the question')
    if not dev.search(b['text']): bad(n, 'question has no Hindi')
    if sub != 'H' and dev.search(a['text'] + ''.join(a['option_' + L] for L in 'ABCD')): bad(n, 'Hindi inside the English question')
    if sub == 'H' and a['text'] != b['text']: bad(n, 'General Hindi must be the same on both papers')
    if a['chapterId'] == 'hindi.gadyansh' and len(a['text'].split('||')[0]) < 250: bad(n, 'the passage itself is missing in a gadyansh question')
    if sub == 'G':      # a worded option must be translated
        for L in 'ABCD':
            if re.search(r'[A-Za-z]{4,}', b['option_' + L]) and not dev.search(b['option_' + L]): bad(n, 'option', L, 'has no Hindi')
    for x, lang in ((s, 'EN'), (t, 'HI')):
        e = x['explanation']; raw = e + x['trick']; st, bu, sc = e.count('sol-step'), e.count('sol-bullet"'), e.count('sol-section')
        if sub in 'NR' and st < 4: bad(n, lang, 'steps', st)
        if sub == 'G' and (bu < 7 or sc != 1): bad(n, lang, 'GK points', bu, sc)
        if sub == 'H' and (bu < 5 or not x['trick'].startswith('याद रखें')): bad(n, lang, 'Hindi notes / याद रखें')
        if f"({a['correct']})" not in e.split('sol-verdict')[-1]: bad(n, lang, 'verdict letter')
        if raw.count('\\(') != raw.count('\\)') or '\\\\' in raw or '\t' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(n, lang, 'katex / Rs')
        if not x['trick'].strip() or not x['concept'].strip(): bad(n, lang, 'trick / concept')
    if sub != 'H':
        if dev.search(s['explanation'] + s['trick']): bad(n, 'Hindi inside the English solution')
        if not dev.search(t['explanation']): bad(n, 'solution has no Hindi')

for k, rows in (('questions', qe + qh), ('solutions', se + sh)):      # a pair of $ signs can be turned into maths by an uploader option
    for r in rows:
        if any(v.count('$') > 1 for v in r.values()): bad(r['qNum'], k, 'two $ signs in one field')

# ---- 7. figures ----
fd = f'{D}/fig'; F = set(os.listdir(fd)) if os.path.isdir(fd) else set()
for r in qe:
    n = r['qNum']; optfig = all(re.fullmatch(r'\(figure \d\)', r['option_' + L]) for L in 'ABCD')
    if optfig and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): bad(n, 'option figures missing')
    if '[FIGURE-BASED]' in r['text'] and f'Q{n}_stem.png' not in F: bad(n, 'stem figure missing')
SOL = {f for f in F if f.endswith('_sol.png')}; QF = F - SOL
if not 16 <= len(QF) <= 28: bad('question figures', len(QF), '(about 22 wanted)')
SOLCH = ('quant.mensuration', 'quant.geometry', 'reason.direction-distance', 'reason.seating-arrangement')   # these solutions always carry a figure
for r in qe:
    if r['chapterId'] in SOLCH and f"Q{r['qNum']}_sol.png" not in SOL: bad(r['qNum'], 'solution figure missing', r['chapterId'])

print(mid, '| sections', dict(sec), '| level', dict(d), '| answers', dict(sorted(key.items())), '| question figures', len(QF), '| solution figures', len(SOL), '| blocks', blocks)
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
