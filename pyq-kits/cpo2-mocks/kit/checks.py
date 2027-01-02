#!/usr/bin/env python3
"""Fails (exit 1) if a built mock or sectional set breaks BLUEPRINT.md or its row of the plan.   usage: python3 kit/checks.py p07 | q03   (after build_mock.py)"""
import sys; sys.dont_write_bytecode = True
import os, re, csv
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import build_mock as B
mid = sys.argv[1]; sec, num = frame(mid); D = f'{BASE}/mocks/{mid}'; Q, M, SOL, PS = B.read(mid)
PL = plan(); row = PL['sectional' if sec else 'full'][str(num)]; top = row['level'] == 'Topper'
err = []; warn = []; bad = lambda *a: err.append(' '.join(map(str, a)))
dev = re.compile(r'[\u0900-\u097F]'); F = set(os.listdir(f'{D}/fig')) if os.path.isdir(f'{D}/fig') else set()
isfig = lambda n: '[FIGURE-BASED]' in Q[n]['EN'] or Q[n]['A'].startswith('(figure')

for s in 'RGME':
    a, b = FR[s]; got = Counter(M[n][1] for n in range(a, b + 1)); want = row['topics'][s]
    # ---- 1. chapters: within one of the plan, never more than a real paper had, none from outside ----
    for c in sorted(set(got) | set(want)):
        if c not in PL['chapters'][s]: bad(SUBJ[s], ': chapter', c, 'is not in the blueprint'); continue
        if abs(got[c] - want.get(c, 0)) > (0 if c in PASS else 2 if want.get(c, 0) >= 6 else 1): bad(SUBJ[s], ':', c, got[c], '- the plan says', want.get(c, 0))
        if got[c] > PL['chapters'][s][c]['hi']: bad(SUBJ[s], ':', c, got[c], 'is more than the blueprint allows')
    # ---- 2. level, exactly ----
    d = Counter(M[n][2] for n in range(a, b + 1)); w = tuple(row['difficulty'][s])
    if (d['easy'], d['moderate'], d['hard']) != w: bad(SUBJ[s], ': easy/moderate/hard', (d['easy'], d['moderate'], d['hard']), '- the plan says', w)
    # ---- 3. answers: balanced inside every section ----
    key = Counter(Q[n]['ANS'] for n in range(a, b + 1)); ks = ''.join(Q[n]['ANS'] for n in range(a, b + 1))
    kl, kh = (20, 30) if s == 'E' else (3, 7)
    for L in 'ABCD':
        if not kl <= key[L] <= kh: bad(SUBJ[s], ': answer', L, 'used', key[L], f'times in {b - a + 1} ({kl} to {kh} wanted)')
    if re.search(r'(.)\1\1\1', ks): bad(SUBJ[s], ': the same answer four times in a row')

# ---- 4. what makes the paper an SSC CPO paper ----
for ch in UNITS:
    s = next(k for k in PRE if PRE[k] == ch.split('.')[0]); got = Counter(Q[n]['UNIT'] for n in Q if M[n][1] == ch); want = row['units'].get(ch, {})
    for u in UNITS[ch]:
        if abs(got[u] - want.get(u, 0)) > (0 if u == 'BNS / BNSS' else 1): bad(ch, 'unit', u, got[u], '- the plan says', want.get(u, 0))
judge = sum(1 for n in range(1, 21) if M[n][1] == 'reason.statement-conclusion' or Q[n].get('UNIT') == 'emotional intelligence')
if judge < 2: bad('only', judge, 'judgement / emotional intelligence questions in Reasoning (2 to 5 wanted)')
rf = sum(isfig(n) for n in range(1, 21))
if not 5 <= rf <= 7: bad('Reasoning has', rf, 'questions with a drawing (5 to 7 wanted: 30% of the section, as in the real papers)')
for n in range(1, 21):
    if M[n][1] in FIGCH and M[n][1] != 'reason.venn-diagram' and not isfig(n): bad(f'Q{n}', M[n][1], 'without a drawing')
form = Counter(kind(Q[n]['EN']) for n in range(21, 41)); st = 20 - form['direct']; lo, hi = (7, 10) if top else (4, 7)
if not lo <= st <= hi: bad('General Awareness has', st, f'statement / pairs / NOT questions ({lo} to {hi} wanted at {row["level"]} level)', dict(form))
di = [n for n in range(41, 61) if M[n][1] == 'quant.data-interpretation']
if di and not any(isfig(n) or '| ' in Q[n]['EN'] for n in di): warn.append('data interpretation without a chart or a table')
# from Full Mock 28 and Sectional Set 19 on: 2 drawings in Quant, at least one of them a drawn geometry / mensuration question
GEO = ('quant.geometry', 'quant.mensuration', 'quant.coordinate-geometry', 'quant.height-distance')
if int(mid[1:]) >= (28 if mid[0] == 'p' else 19):
    mf = [n for n in range(41, 61) if isfig(n)]; gf = [n for n in mf if M[n][1] in GEO]
    if not 2 <= len(mf) <= 3: bad('Quant has', len(mf), 'questions with a drawing (2 or 3 wanted)')
    if not 1 <= len(gf) <= 2: bad('Quant has', len(gf), 'drawn geometry / mensuration questions (1 or 2 wanted)')

# ---- 5. passages: 5 questions in a row each, one kind, the right length ----
pc = {n for n in range(61, 161) if M[n][1] in PASS}
if set(PS) != pc: bad('passage files and cloze / comprehension questions do not match:', sorted(set(PS) ^ pc))
for a, b, t in sorted(set(PS.values())):
    kinds = {M[n][1] for n in range(a, b + 1)}; wc = len(t.replace('[BR]', ' ').split())
    if b - a != 4 or len(kinds) != 1: bad(f'passage Q{a}-{b}: 5 questions of one kind wanted'); continue
    lo, hi = (150, 330) if kinds == {'eng.reading-comprehension'} else (90, 220)
    if not lo <= wc <= hi: bad(f'passage Q{a}-{b} has', wc, f'words ({lo} to {hi} wanted)')

# ---- 6. current affairs: month of every event ----
ca = {n: Q[n].get('CA') for n in Q if M[n][1] == 'ga.current-affairs'}
for n, m in ca.items():
    if not m: bad(n, 'current affairs question without its CA: YYYY-MM line')
mm = sorted(m for m in ca.values() if m); idx = lambda m: int(m[:4]) * 12 + int(m[5:])
if mm:
    if idx(mm[-1]) - idx(mm[0]) > 12: bad('current affairs spread over more than 12 months:', mm[0], 'to', mm[-1])
    if sum(1 for m in mm if idx(mm[-1]) - idx(m) <= 6) < 0.6 * len(mm): bad('less than 60% of the current affairs is from the latest 6 months')

# ---- 7. every question and solution, as built ----
def rd(P, k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
SOLCH = ('quant.mensuration', 'quant.geometry', 'quant.height-distance', 'reason.direction-distance', 'reason.paper-folding', 'reason.embedded-figure')      # these solutions always carry a figure
BRAND = re.compile(r'adda ?247|testbook|oliveboard|careerwill', re.I)
for s0, a, b in B.parts(mid):
    P = prefix(mid, s0); qe, qh, se, sh = (rd(P, k) for k in ('questions-EN', 'questions-HI', 'solutions-EN', 'solutions-HI'))
    for k, r in (('questions-EN', qe), ('questions-HI', qh), ('solutions-EN', se), ('solutions-HI', sh)):
        if [int(x['qNum']) for x in r] != list(range(1, b - a + 2)): bad(P, k, 'is not Q1-%d' % (b - a + 1))
    for e, h, x, y in zip(qe, qh, se, sh):
        n = int(e['qNum']) + a - 1; sub = M[n][0]; tag = f'Q{n}'
        if e['correct'] != h['correct'] or e['subject'] != h['subject'] or e['subject'] != SUBJ[sub]: bad(tag, 'key / subject differ between EN and HI')
        if BRAND.search(' '.join([*e.values(), *h.values(), *x.values(), *y.values()])): bad(tag, 'brand name')
        for r_, lang in ((e, 'EN'), (h, 'HI')):
            o = [r_['option_' + L] for L in 'ABCD']; t = r_['text']
            if len({v.strip() for v in o}) < 4 or any(not v.strip() for v in o) or not t.strip(): bad(tag, lang, 'options / text')
            if t.count('\\(') != t.count('\\)') or any(v.count('\\(') != v.count('\\)') for v in o): bad(tag, lang, 'katex in the question')
            if re.search(r'<(?!/?u>)[A-Za-z/]', t + ' '.join(o)): bad(tag, lang, 'html tag (only <u> is allowed)')
            if re.search(r'\bQ\.\s?\d+|question (?:no\.?|number) ?\d+|प्रश्न (?:सं\.?|संख्या|क्र\.?) ?\d+', t): bad(tag, lang, 'points to another question by number')
            if re.search(r'\bthe highlighted\b', t): bad(tag, lang, 'the word is underlined with <u>, not highlighted')
        if sub == 'E':
            if e != h or x != y: bad(tag, 'the English rows must be the same in the HI files')
            if re.search(r'underlin', e['text'], re.I) and '<u>' not in e['text']: bad(tag, 'says underlined, but no <u>')
        else:
            if not dev.search(h['text']): bad(tag, 'the Hindi question has no Hindi')
            if not dev.search(y['explanation']): bad(tag, 'the Hindi solution has no Hindi')
        if dev.search(e['text'] + ''.join(e['option_' + L] for L in 'ABCD') + x['explanation'] + x['trick']): bad(tag, 'Hindi inside the English rows')
        if sub == 'G':
            for L in 'ABCD':
                v = h['option_' + L]
                if re.search(r'[A-Za-z]{4,}', v) and not dev.search(v): warn.append(f'{tag}: Hindi option {L} is in English only ("{v[:30]}")')
        for z, lang in ((x, 'EN'), (y, 'HI')):
            ex = z['explanation']; raw = ex + z['trick']; stp, bu, sc = ex.count('sol-step'), ex.count('sol-bullet"'), ex.count('sol-section'); need = 3 if M[n][2] == 'easy' else 4
            if sub in 'MR' and stp < need: bad(tag, lang, 'solution has', stp, 'steps (%d wanted)' % need)
            if sub == 'G' and (bu < 5 or sc != 1): bad(tag, lang, 'solution needs 3 points + 2 exam facts; has', bu, 'lines')
            if sub == 'E' and (bu < 6 or not all(f'Option ({L})' in ex for L in 'ABCD')): bad(tag, lang, 'English solution: 2 lines of context and a note on every option; has', bu)
            if f"({e['correct']})" not in ex.split('sol-verdict')[-1]: bad(tag, lang, 'verdict letter')
            if sub != 'E' and re.search(r'\b(option|options|choice)\s*\(?[A-D]\)?(?![\w(])|विकल्प\s*\(?[A-D]\)?(?![\w(])', re.sub('<[^>]+>', ' ', ex.split('sol-verdict')[0] + z['trick'])): bad(tag, lang, 'the solution names an option by its letter')
            if raw.count('\\(') != raw.count('\\)') or '\\\\' in raw or '\t' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(tag, lang, 'katex / Rs (write ₹)')
            if '\u00a6' in raw: bad(tag, lang, 'a ¦ line was not split')
            if not z['trick'].strip() or not z['concept'].strip(): bad(tag, lang, 'trick / concept missing')
        for r_ in (e, h, x, y):
            if any(v.count('$') > 1 for v in r_.values()): bad(tag, 'two $ signs in one field')
        # ---- figures ----
        optfig = all(re.fullmatch(r'\(figure \d\)', e['option_' + L]) for L in 'ABCD')
        if optfig and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): bad(tag, 'option figures missing')
        if ('[FIGURE-BASED]' in e['text']) != (f'Q{n}_stem.png' in F) or ('[FIGURE-BASED]' in h['text']) != ('[FIGURE-BASED]' in e['text']): bad(tag, '[FIGURE-BASED] (EN and HI) and fig/Q%d_stem.png must go together' % n)
        if e['chapterId'] in SOLCH and f'Q{n}_sol.png' not in F: bad(tag, 'solution figure missing', e['chapterId'])
# ---- 8. dedup was run on exactly these questions ----
import dedup
if not dedup.stamp_ok(mid): bad('dedup: not passed, or a question changed after it. Run python3 kit/dedup.py check', mid)

d = Counter(M[n][2] for n in Q)
print(mid, '|', row['level'], 'level', dict(d), '| answers', dict(sorted(Counter(Q[n]['ANS'] for n in Q).items())), '| drawings R', rf, 'M', sum(isfig(n) for n in range(41, 61)), '| solution figures', len([f for f in F if f.endswith('_sol.png')]), '| GA forms', dict(form), '| current affairs', (mm[0] + ' to ' + mm[-1]) if mm else '-', len(mm))
[print('  note:', w) for w in warn]
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
