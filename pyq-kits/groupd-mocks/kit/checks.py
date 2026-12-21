#!/usr/bin/env python3
"""Fails (exit 1) if a built mock or sectional set breaks BLUEPRINT.md or its row of the plan.   usage: python3 kit/checks.py m007 | s03   (after build_mock.py)"""
import sys; sys.dont_write_bytecode = True
import os, re, csv
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import build_mock as B
mid = sys.argv[1]; sec, num, fr = frame(mid); D = f'{BASE}/mocks/{mid}'; Q, M, SOL = B.read(mid)
PL = plan(); row = PL['sectional' if sec else 'full'][str(num)]
err = []; warn = []; bad = lambda *a: err.append(' '.join(map(str, a)))
dev = re.compile(r'[\u0900-\u097F]'); F = set(os.listdir(f'{D}/fig')) if os.path.isdir(f'{D}/fig') else set()

# ---- 1. topics: every chapter within one of the plan, never outside what the real papers showed, none from outside the plan ----
for s in 'MRSG':
    a, b = fr[s]; got = Counter(M[n][1] for n in range(a, b + 1)); want = row['topics'][s]; k = (b - a + 1) / (FULL[s][1] - FULL[s][0] + 1)
    for c in sorted(set(got) | set(want)):
        if c not in PL['chapters'][s]: bad(SUBJ[s], ': chapter', c, 'is not in the blueprint'); continue
        if abs(got[c] - want.get(c, 0)) > 1: bad(SUBJ[s], ':', c, got[c], '- the plan says', want.get(c, 0), '(one more or less is allowed)')
        if got[c] > max(1, -(-PL['chapters'][s][c]['hi'] * k // 1)): bad(SUBJ[s], ':', c, got[c], 'is more than any real paper had')
    # ---- 2. level ----
    d = Counter(M[n][2] for n in range(a, b + 1)); w = tuple(row['difficulty'][s])
    if (d['easy'], d['moderate'], d['hard']) != w: bad(SUBJ[s], ': easy/moderate/hard', (d['easy'], d['moderate'], d['hard']), '- the plan says', w)
    # ---- 3. answers: each subject is balanced by itself ----
    key = Counter(Q[n]['ANS'] for n in range(a, b + 1)); size = b - a + 1
    for L in 'ABCD':
        if not size / 4 - 2.5 <= key[L] <= size / 4 + 2.5: bad(SUBJ[s], ': answer', L, 'used', key[L], 'times in', size)
    ks = ''.join(Q[n]['ANS'] for n in range(a, b + 1))
    if re.search(r'(.)\1\1\1', ks): bad(SUBJ[s], ': the same answer four times in a row')

# ---- 4. current affairs: month of every event, none older than 12 months before the newest ----
ca = {n: Q[n].get('CA') for n in range(1, 101) if M[n][1] == 'ga.current-affairs'}
for n, m in ca.items():
    if not m: bad(n, 'current affairs question without its CA: YYYY-MM line')
mm = sorted(m for m in ca.values() if m); idx = lambda m: int(m[:4]) * 12 + int(m[5:])
if mm:
    if idx(mm[-1]) - idx(mm[0]) > 12: bad('current affairs spread over more than 12 months:', mm[0], 'to', mm[-1])
    if sum(1 for m in mm if idx(mm[-1]) - idx(m) <= 6) < 0.6 * len(mm): bad('less than 60% of the current affairs is from the latest 6 months')

# ---- 5. every question and solution, as built ----
def rd(P, k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
SOLCH = ('quant.mensuration', 'quant.geometry', 'quant.height-distance', 'reason.direction-distance', 'reason.seating-arrangement')      # these solutions always carry a figure
figq = 0
for s0, a, b in B.parts(mid):
    P = prefix(mid, s0); qe, qh, se, sh = (rd(P, k) for k in ('questions-EN', 'questions-HI', 'solutions-EN', 'solutions-HI'))
    for k, r in (('questions-EN', qe), ('questions-HI', qh), ('solutions-EN', se), ('solutions-HI', sh)):
        if [int(x['qNum']) for x in r] != list(range(1, b - a + 2)): bad(P, k, 'is not Q1-%d' % (b - a + 1))
    for e, h, x, y in zip(qe, qh, se, sh):
        n = int(e['qNum']) + a - 1; sub = M[n][0]; tag = f'Q{n}'
        if e['correct'] != h['correct'] or e['subject'] != h['subject'] or e['subject'] != SUBJ[sub]: bad(tag, 'key / subject differ between EN and HI')
        for r_, lang in ((e, 'EN'), (h, 'HI')):
            o = [r_['option_' + L] for L in 'ABCD']
            if len(set(o)) < 4 or any(not v.strip() for v in o) or not r_['text'].strip(): bad(tag, lang, 'options / text')
            if r_['text'].count('\\(') != r_['text'].count('\\)'): bad(tag, lang, 'katex in the question')
            if re.search(r'\bQ\.\s?\d+|question (?:no\.?|number) ?\d+|प्रश्न (?:सं\.?|संख्या|क्र\.?) ?\d+|Refer to the (?:figure|passage) of', r_['text']): bad(tag, lang, 'points to another question by number')
            if re.search(r'\b(all|none) of the above\b|उपर्युक्त (सभी|में से कोई नहीं)', ' '.join(o), re.I) and sub in 'MR': warn.append(f'{tag} {lang}: "all / none of the above" as an option')
        if not dev.search(h['text']): bad(tag, 'the Hindi question has no Hindi')
        if dev.search(e['text'] + ''.join(e['option_' + L] for L in 'ABCD')): bad(tag, 'Hindi inside the English question')
        if sub in 'SG':
            for L in 'ABCD':
                if re.search(r'[A-Za-z]{4,}', h['option_' + L]) and not dev.search(h['option_' + L]) and not re.search(r'[₀-₉]|[A-Z][a-z]?\d|^[A-Z0-9 ()+\-→=.,/]+$', h['option_' + L]): warn.append(f'{tag}: Hindi option {L} is in English only ("{h["option_" + L][:30]}")')
        for z, lang in ((x, 'EN'), (y, 'HI')):
            ex = z['explanation']; raw = ex + z['trick']; st, bu, sc = ex.count('sol-step'), ex.count('sol-bullet"'), ex.count('sol-section')
            need = 3 if M[n][2] == 'easy' else 4
            if sub in 'MR' and st < need: bad(tag, lang, 'solution has', st, 'steps (%d wanted)' % need)
            if sub in 'SG' and (bu < 5 or sc != 1): bad(tag, lang, 'solution needs 3 points + 2 exam facts; has', bu, 'lines')
            if f"({e['correct']})" not in ex.split('sol-verdict')[-1]: bad(tag, lang, 'verdict letter')
            if re.search(r'\boption [A-D]\b|\boption \([A-D]\)|विकल्प \(?[A-D]\)?', ex.split('sol-verdict')[0]): bad(tag, lang, 'the solution names an option by its letter')
            if raw.count('\\(') != raw.count('\\)') or '\\\\' in raw or '\t' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(tag, lang, 'katex / Rs (write ₹)')
            if not z['trick'].strip() or not z['concept'].strip(): bad(tag, lang, 'trick / concept missing')
        if dev.search(x['explanation'] + x['trick']): bad(tag, 'Hindi inside the English solution')
        if not dev.search(y['explanation']): bad(tag, 'the Hindi solution has no Hindi')
        for r_ in (e, h, x, y):
            if any(v.count('$') > 1 for v in r_.values()): bad(tag, 'two $ signs in one field')
        # ---- 6. figures ----
        optfig = all(re.fullmatch(r'\(figure \d\)', e['option_' + L]) for L in 'ABCD')
        if optfig and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): bad(tag, 'option figures missing')
        if ('[FIGURE-BASED]' in e['text']) != (f'Q{n}_stem.png' in F): bad(tag, '[FIGURE-BASED] and fig/Q%d_stem.png must go together' % n)
        if '[FIGURE-BASED]' in e['text'] or optfig: figq += 1
        if e['chapterId'] in SOLCH and f'Q{n}_sol.png' not in F: bad(tag, 'solution figure missing', e['chapterId'])
dim = [n for n in range(1, 101) if M[n][1] == 'quant.data-interpretation']
if dim and not any(f'Q{n}_stem.png' in F for n in dim) and num % 2: warn.append('data interpretation without a chart: every second paper should have a bar graph or pie chart drawn, as the real papers do')

d = Counter(M[n][2] for n in range(1, 101)); key = Counter(Q[n]['ANS'] for n in range(1, 101))
print(mid, '| level', row['level'], dict(d), '| answers', dict(sorted(key.items())), '| question figures', figq, '| solution figures', len([f for f in F if f.endswith('_sol.png')]), '| current affairs', (mm[0] + ' to ' + mm[-1]) if mm else '-', len(mm))
[print('  note:', w) for w in warn]
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
