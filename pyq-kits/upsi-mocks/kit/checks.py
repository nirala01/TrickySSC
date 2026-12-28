#!/usr/bin/env python3
"""Fails (exit 1) if a built mock breaks BLUEPRINT.md.   usage: python3 kit/checks.py mNN (full mock)  |  sNN (sectional set)
python3 kit/checks.py --real   tests the topic ranges below on the four real March 2026 shifts (must print 'ok' four times)"""
import sys; sys.dont_write_bytecode = True
import csv, glob, os, re
from collections import Counter
KIT = os.path.dirname(os.path.abspath(__file__)); PYQ = os.path.abspath(f'{KIT}/../../upsi')
err = []; bad = lambda *a: err.append(' '.join(map(str, a)))
def meta(folder):
    M = {}
    for f in sorted(glob.glob(f'{folder}/src_*.txt')):
        for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f, encoding='utf-8').read(), re.S | re.M):
            M[int(m[1])] = [x.strip() for x in re.search(r'^META: (.*)$', m[2], re.M)[1].split(';', 3)]
    return M

# ---- topics (BLUEPRINT section 3): name: (chapter ids, min, max)
G = 'ga.'; L = 'law.'; H = 'hindi.'; Q = 'quant.'; RZ = 'reason.'
SEC = {
 1: ('H', {
  'Grammar': ([H + 'vyakaran'], 5, 12), 'Literature and kavya': ([H + 'other'], 7, 9), 'Gadyansh': ([H + 'gadyansh'], 4, 5), 'Muhavare': ([H + 'muhavare-lokoktiyan'], 3, 4),
  'Ek shabd': ([H + 'anek-shabd'], 3, 4), 'Vakya shuddhi': ([H + 'vakya-shuddhi'], 2, 4), 'Shabd-bhed': ([H + 'shabd-bhed'], 0, 7), 'Upsarg-pratyay': ([H + 'upsarg-pratyay'], 1, 3),
  'Paryayvachi': ([H + 'paryayvachi'], 0, 3), 'Anekarthi': ([H + 'anekarthi-shabd'], 0, 1), 'Sandhi': ([H + 'sandhi'], 0, 2), 'Samas': ([H + 'samas'], 0, 2), 'Vilom': ([H + 'vilom'], 0, 2), 'Vakya-bhed': ([H + 'vakya-bhed'], 0, 2),
  '* Grammar + shabd-bhed': ([H + 'vyakaran', H + 'shabd-bhed'], 10, 13), '* Sandhi/samas/vilom/vakya-bhed': ([H + 'sandhi', H + 'samas', H + 'vilom', H + 'vakya-bhed'], 0, 3)}),
 2: ('G', {
  'Constitution': ([L + 'constitution'], 12, 14), 'Special Acts': ([L + 'special-acts'], 5, 9), 'BNSS': ([L + 'bnss'], 0, 1), 'BNS / BSA': ([L + 'bns', L + 'bsa'], 0, 1), 'General law': ([L + 'general'], 0, 2),
  'Human rights / police Acts': ([L + 'human-rights', L + 'police-acts'], 0, 1), '* Law': ([L + x for x in ('constitution', 'special-acts', 'bnss', 'bns', 'bsa', 'general', 'human-rights', 'police-acts')], 22, 24),
  'Computer': ([G + 'computer'], 1, 4), 'Biology': ([G + 'biology'], 2, 4), 'Indian geography': ([G + 'geography-india'], 0, 4), 'World geography': ([G + 'geography-world'], 0, 3), 'Current affairs': ([G + 'current-affairs'], 1, 2),
  'Economy': ([G + 'economics'], 0, 2), 'Modern history': ([G + 'history-modern'], 0, 2), 'Polity': ([G + 'polity'], 0, 3), 'Art & culture': ([G + 'art-culture'], 0, 2),
  **{n: ([G + c], 0, 1) for n, c in (('Medieval history', 'history-medieval'), ('Chemistry', 'chemistry'), ('Physics', 'physics'), ('Schemes', 'static-schemes'), ('Organisations', 'static-organizations'), ('Books', 'static-books-authors'), ('Other GK', 'other'))}}),
 3: ('N', {
  'Percentage': ([Q + 'percentage'], 1, 3), 'LCM & HCF': ([Q + 'lcm-hcf'], 1, 3), 'Partnership': ([Q + 'partnership'], 1, 3), 'Discount': ([Q + 'discount'], 0, 3), 'Simplification': ([Q + 'simplification'], 0, 3), 'Mensuration': ([Q + 'mensuration'], 1, 2),
  'Simple interest': ([Q + 'simple-interest'], 1, 2), 'Decimals & fractions': ([Q + 'decimal-fraction'], 1, 2), 'TSD': ([Q + 'time-speed-distance'], 1, 2), 'Ratio': ([Q + 'ratio-proportion'], 1, 2), 'DI': ([Q + 'data-interpretation'], 0, 2),
  'Time & work': ([Q + 'time-work'], 0, 2), 'Number system': ([Q + 'number-system'], 0, 2), 'Profit & loss': ([Q + 'profit-loss'], 0, 2), 'Algebra': ([Q + 'algebra', Q + 'algebraic-formula'], 0, 3), 'Average': ([Q + 'average'], 0, 2), 'Compound interest': ([Q + 'compound-interest'], 0, 2),
  'Roots / divisibility / remainder': ([Q + 'square-cube-root', Q + 'divisibility', Q + 'remainder-theorem'], 0, 4), 'Ages / pipes / race': ([Q + 'ages', Q + 'pipe-cistern', Q + 'race'], 0, 1),
  'Venn': ([RZ + 'venn-diagram'], 4, 4), 'Word formation': ([RZ + 'word-formation'], 2, 3), 'Direction': ([RZ + 'direction-distance'], 1, 4), 'Math operations': ([RZ + 'mathematical-operations'], 1, 3), 'Series': ([RZ + 'series'], 1, 3),
  'Analogy': ([RZ + 'analogy-letter', RZ + 'analogy-mixed', RZ + 'analogy-number'], 0, 2), 'Statement-conclusion': ([RZ + 'statement-conclusion'], 0, 1), 'Ranking / calendar': ([RZ + 'ranking-arrangement', RZ + 'calendar-clock'], 0, 1),
  '* Maths': ('quant.', 24, 27), '* Reasoning': ('reason.', 13, 16)}),
 4: ('R', {
  'Series': ([RZ + 'series'], 4, 6), 'Coding': ([RZ + 'coding-decoding'], 3, 6), 'Blood relation': ([RZ + 'blood-relation'], 3, 5), 'Analogy number': ([RZ + 'analogy-number'], 1, 3), 'Analogy letter': ([RZ + 'analogy-letter'], 0, 2), 'Analogy mixed': ([RZ + 'analogy-mixed'], 1, 1),
  'Analogy number-set': ([RZ + 'analogy-number-set'], 0, 1), '* Analogy': ('reason.analogy', 3, 6), 'Classification': ('reason.classification', 2, 4), 'Direction': ([RZ + 'direction-distance'], 1, 5), 'Math operations': ([RZ + 'mathematical-operations'], 1, 2),
  'Ranking': ([RZ + 'ranking-arrangement'], 1, 2), 'Venn': ([RZ + 'venn-diagram'], 0, 2), 'Mirror image': ([RZ + 'mirror-image'], 1, 2), 'Water image': ([RZ + 'water-image'], 1, 1), 'Statement-conclusion': ([RZ + 'statement-conclusion'], 0, 1), 'Calendar-clock': ([RZ + 'calendar-clock'], 0, 1),
  'Rare (seating / folding / words / other)': ([RZ + 'seating-arrangement', RZ + 'paper-folding', RZ + 'word-formation', RZ + 'other'], 0, 2),
  'DI': ([Q + 'data-interpretation'], 2, 3), 'Percentage': ([Q + 'percentage'], 0, 2), 'Ratio': ([Q + 'ratio-proportion'], 0, 2),
  **{n: ([Q + c], 0, 1) for n, c in (('Simplification', 'simplification'), ('Partnership', 'partnership'), ('Average', 'average'), ('LCM-HCF', 'lcm-hcf'), ('Simple interest', 'simple-interest'), ('Compound interest', 'compound-interest'), ('Ages', 'ages'), ('Number system', 'number-system'), ('Time & work', 'time-work'), ('TSD', 'time-speed-distance'))},
  '* Reasoning': ('reason.', 31, 33), '* Maths and DI': ('quant.', 7, 9)})}
BANNED = ('apt.', 'quant.trigonometry', 'quant.geometry', 'quant.probability')
def topics(M):
    if sorted(M) != list(range(1, 161)): bad('questions are not Q1-160'); return
    for s, (letter, T) in SEC.items():
        rows = [M[n] for n in range(s * 40 - 39, s * 40 + 1)]; ch = Counter(r[1] for r in rows)
        if any(r[0] != letter for r in rows): bad('section', s, 'must be 40 questions of', letter)
        ids = {c for k, (v, *_ ) in T.items() if isinstance(v, list) for c in v}; pre = tuple(v for v, *_ in T.values() if isinstance(v, str) and v not in ('quant.', 'reason.'))
        for c in ch:
            if c not in ids and not (pre and c.startswith(pre)): bad('section', s, 'chapter not in the blueprint:', c)
            if c.startswith(BANNED): bad('section', s, 'topic never asked in March 2026:', c)
        for name, (v, lo, hi) in T.items():
            n = sum(k for c, k in ch.items() if (c.startswith(v) if isinstance(v, str) else c in v))
            if not lo <= n <= hi: bad('section', s, name, n, f'not in {lo}-{hi}')

if sys.argv[1] == '--real':
    for i in '1234':
        err.clear(); topics(meta(f'{PYQ}/2026/s{i}')); print(f'2026/s{i}:', err or 'ok')
    sys.exit()

mid = sys.argv[1]; num = int(mid[1:]); SET = mid[0] == 's'; D = os.path.abspath(f'{KIT}/../mocks/{mid}'); P = f'up-police-si-2026-{"sec-set" if SET else "mock"}-{num:02d}'; M = meta(D); topics(M)
def rd(k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-EN'), rd('questions-HI'), rd('solutions-EN'), rd('solutions-HI')
for k, r in (('questions-EN', qe), ('questions-HI', qh), ('solutions-EN', se), ('solutions-HI', sh)):
    if [int(x['qNum']) for x in r] != list(range(1, 161)): bad(k, 'is not Q1-160')
if [r['chapterId'] for r in qe] != [M[n][1] for n in sorted(M)]: bad('CSVs are older than the source: run build_mock.py again')

# ---- template: the real shift this mock copies ----
tpl = (num - 1) % 4 + 1; real = meta(f'{PYQ}/2026/s{tpl}')
same = [sum(M[n][1] == real[n][1] for n in range(s * 40 + 1, s * 40 + 41)) for s in range(4)]
for s, k in enumerate(same):      # a sectional set follows no template
    if k < 30 and not SET: bad(f'section {s + 1}: only {k} of 40 questions have the topic of the same place in T{tpl} (2026/s{tpl}); 30 wanted')

# ---- difficulty (BLUEPRINT section 4) ----
LEVEL = [(1, 9, 108, 44, 8), (10, 17, 104, 47, 9), (18, 25, 99, 51, 10), (26, 35, 90, 57, 13), (36, 50, 80, 64, 16),
         (51, 60, 104, 47, 9), (61, 70, 99, 51, 10), (71, 80, 90, 57, 13), (81, 100, 80, 64, 16)]      # full mocks 51-100: BLUEPRINT section 4
d = Counter(v[2] for v in M.values()); want = next(x[2:] for x in LEVEL if x[0] <= num <= x[1])
# a sectional set: each section is a test of its own, so each has its own level (README, "Sectional sets")   (Hindi, Law/GK, Numerical, Reasoning)
SETLEVEL = [(1, 8, (27, 11, 2), (25, 11, 4), (28, 12, 0), (28, 10, 2)), (9, 17, (26, 12, 2), (24, 11, 5), (27, 13, 0), (27, 11, 2)), (18, 25, (25, 13, 2), (23, 12, 5), (26, 13, 1), (25, 13, 2)),
            (26, 35, (23, 14, 3), (20, 14, 6), (24, 15, 1), (23, 14, 3)), (36, 50, (20, 16, 4), (19, 15, 6), (20, 18, 2), (21, 15, 4))]
if SET:
    for s, w in enumerate(next(x[2:] for x in SETLEVEL if x[0] <= num <= x[1])):
        c = Counter(M[n][2] for n in range(s * 40 + 1, s * 40 + 41)); c = (c['easy'], c['moderate'], c['hard'])
        if c != w: bad('section', s + 1, 'difficulty', c, 'expected easy/moderate/hard', w)
elif (d['easy'], d['moderate'], d['hard']) != want: bad('difficulty', dict(d), 'expected easy/moderate/hard', want)
hard = [sum(M[n][2] == 'hard' for n in range(s * 40 + 1, s * 40 + 41)) for s in range(4)]
if (num <= 25 or 51 <= num <= 70) and not SET and not (4 <= hard[1] <= 6 and 2 <= hard[0] <= 3 and hard[2] <= 1 and 1 <= hard[3] <= 2): bad('hard questions by section', hard, '(Hindi 2-3, Law/GK 4-6, Numerical 0-1, Reasoning 1-2)')

# ---- answers ----
ks = ''.join(r['correct'] for r in qe); key = Counter(ks)
for x in 'ABCD':
    if not 33 <= key[x] <= 47: bad('answer', x, 'used', key[x], 'times (33-47 wanted)')
    for s in range(4):
        if not 6 <= ks[s * 40:s * 40 + 40].count(x) <= 14: bad('answer', x, 'in section', s + 1, 'used', ks[s * 40:s * 40 + 40].count(x), 'times')
if any(re.search(r'(.)\1\1\1', ks[s * 40:s * 40 + 40]) for s in range(4)) or (not SET and re.search(r'(.)\1\1\1', ks)): bad('the same answer four times in a row')
if SET:
    for s in range(4):
        for x in 'ABCD':
            if not 9 <= ks[s * 40:s * 40 + 40].count(x) <= 11: bad('answer', x, 'in section', s + 1, 'used', ks[s * 40:s * 40 + 40].count(x), 'times (9-11 wanted in a sectional set)')
        for n in range(s * 40 + 1, s * 40 + 39):      # topics are mixed: never three of one chapter in a row (the passage stays together)
            if M[n][1] == M[n + 1][1] == M[n + 2][1] != 'hindi.gadyansh': bad(n, 'three questions of one chapter in a row', M[n][1])
    for k, rows in (('questions', qe + qh), ('solutions', se + sh)):      # the uploader numbers every test from Q1
        for r in rows:
            if re.search(r'\b(Q\.?\s?\d+|[Qq]uestion (no\.?\s?)?\d+)\b|प्रश्न (संख्या )?\d+|प्र\.\s?\d+', ' '.join(v for c, v in r.items() if c not in ('qNum',))): bad(r['qNum'], k, 'mentions a question number')

# ---- every row ----
dev = re.compile(r'[\u0900-\u097F]')
VALID = set(open(f'{PYQ}/kit/valid_chapters.txt').read().split())
for a, b, s, t in zip(qe, qh, se, sh):
    n = int(a['qNum']); sub = 'HGNR'[(n - 1) // 40]
    if a['correct'] != b['correct'] or a['correct'] not in tuple('ABCD'): bad(n, 'key')
    if a['exam'] != 'up-police-si' or a['year'] != '2026': bad(n, 'exam / year')
    if a['chapterId'] not in VALID: bad(n, 'chapterId', a['chapterId'])
    if a['difficulty'] not in ('easy', 'moderate', 'hard'): bad(n, 'difficulty')
    for row, lang in ((a, 'EN'), (b, 'HI')):
        o = [row['option_' + x] for x in 'ABCD']
        if len(set(o)) < 4 or any(not x.strip() for x in o) or not row['text'].strip(): bad(n, lang, 'options / text')
        if row['text'].count('\\(') != row['text'].count('\\)'): bad(n, lang, 'katex in the question')
        if '@PASSAGE' in row['text']: bad(n, lang, 'passage missing')
        if a['chapterId'] == 'hindi.gadyansh' and len(row['text']) < 300: bad(n, lang, 'passage missing: in src_a.txt the instruction and the passage must be one part, before the first ||')
    if not dev.search(b['text']): bad(n, 'question has no Hindi')
    if sub != 'H' and dev.search(a['text'] + ''.join(a['option_' + x] for x in 'ABCD')): bad(n, 'Hindi inside the English question')
    if sub == 'H' and a['text'] != b['text']: bad(n, 'General Hindi must be the same on both papers')
    if sub == 'G':      # a worded option must be translated
        for x in 'ABCD':
            if re.search(r'[A-Za-z]{4,}', b['option_' + x]) and not dev.search(b['option_' + x]): bad(n, 'option', x, 'has no Hindi')
    if sub == 'G' and re.search(r'\b(IPC|CrPC|Evidence Act|Indian Penal Code|Code of Criminal Procedure)\b', a['text']) and not re.search(r'\b(BNS|BNSS|BSA)\b', s['explanation']): bad(n, 'old criminal law without the new section in the solution')
    for x, lang in ((s, 'EN'), (t, 'HI')):
        e = x['explanation']; raw = e + x['trick']; st, bu, sc = e.count('sol-step'), e.count('sol-bullet"'), e.count('sol-section')
        if sub in 'NR' and st < 4: bad(n, lang, 'steps', st)
        if sub == 'G' and (bu < 7 or sc != 1): bad(n, lang, '5 points + 2 exam facts wanted', bu, sc)
        if sub == 'H':
            if bu < 5 or not x['trick'].startswith('याद रखें'): bad(n, lang, 'Hindi notes / याद रखें')
            if any(e.count(f'विकल्प ({x2})') != 1 + (x2 == a['correct']) for x2 in 'ABCD'): bad(n, lang, 'one note per option')
        if f"({a['correct']})" not in e.split('sol-verdict')[-1]: bad(n, lang, 'verdict letter')
        if raw.count('\\(') != raw.count('\\)') or '\\\\' in raw or '\t' in raw or '\u00a6' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(n, lang, 'katex / Rs / unsplit line')
        if not x['trick'].strip() or not x['concept'].strip(): bad(n, lang, 'trick / concept')
    if sub != 'H':
        if dev.search(s['explanation'] + s['trick']): bad(n, 'Hindi inside the English solution')
        if not dev.search(t['explanation']): bad(n, 'solution has no Hindi')
        if not dev.search(t['trick']) and re.search(r'[A-Za-z]{4,}', re.sub(r'\\\(.*?\\\)', '', t['trick'])): bad(n, 'trick has no Hindi')
for k, rows in (('questions', qe + qh), ('solutions', se + sh)):      # a pair of $ signs can be turned into maths by an uploader option
    for r in rows:
        if any(v.count('$') > 1 for v in r.values()): bad(r['qNum'], k, 'two $ signs in one field')

# ---- figures ----
fd = f'{D}/fig'; F = set(os.listdir(fd)) if os.path.isdir(fd) else set()
for r in qe:
    n = r['qNum']; optfig = all(re.fullmatch(r'\(figure \d\)', r['option_' + x]) for x in 'ABCD')
    if optfig and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): bad(n, 'option figures missing')
    if '[FIGURE-BASED]' in r['text'] and f'Q{n}_stem.png' not in F: bad(n, 'stem figure missing')
    if f'Q{n}_stem.png' in F and '[FIGURE-BASED]' not in r['text']: bad(n, 'has a figure but no [FIGURE-BASED] tag')
SOL = {f for f in F if f.endswith('_sol.png')}; QF = F - SOL; FQ = sorted({int(re.match(r'Q(\d+)_', f)[1]) for f in QF})
if not 19 <= len(QF) <= 27: bad('question images', len(QF), '(19-27 wanted)')
if not 10 <= len(FQ) <= 12: bad('questions with figures', len(FQ), '(10-12 wanted)')
SOLCH = ('quant.mensuration', 'reason.direction-distance', 'reason.venn-diagram', 'reason.ranking-arrangement', 'reason.seating-arrangement')   # these solutions always carry a figure
for r in qe:
    if r['chapterId'] in SOLCH and f"Q{r['qNum']}_sol.png" not in SOL: bad(r['qNum'], 'solution figure missing', r['chapterId'])
if not os.path.exists(f'{D}/out/{P}-figures.docx'): bad('figures docx missing')

print(mid, '| sectional set' if SET else f'| T{tpl}, same topic at the same place {same}', '| level', dict(d), 'hard by section', hard, '| answers', dict(sorted(key.items())), '| question images', len(QF), 'on', len(FQ), 'questions | solution figures', len(SOL))
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
