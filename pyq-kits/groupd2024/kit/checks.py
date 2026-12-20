# usage: python3 kit/checks.py <set_dir> <prefix>  -> must print 'errors: none'
import csv, re, sys, os
from collections import Counter
D, P = sys.argv[1], sys.argv[2]
def rd(k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-EN'), rd('questions-HI'), rd('solutions-EN'), rd('solutions-HI')
err = []
MISSING = set(open(f'{D}/missing.txt').read().split()) if os.path.exists(f'{D}/missing.txt') else set()
assert len(qe) == len(qh) == len(se) == len(sh) == 100 - len(MISSING)
LV = {'easy', 'moderate', 'hard'}
SEC = {'Mathematics': 'M', 'General Intelligence & Reasoning': 'R', 'General Science': 'S', 'General Awareness & Current Affairs': 'G'}
LETTER = re.compile(r'\b(option|options|choice)\s*\(?[A-D]\)?(?![\w(])|विकल्प\s*\(?[A-Da-d]\)?(?![\w(])', re.I)
fd = f'{D}/fig'; F = set(os.listdir(fd)) if os.path.isdir(fd) else set()
for a, b, s, t in zip(qe, qh, se, sh):
    n = int(a['qNum'])
    if a['subject'] not in SEC or a['subject'] != b['subject']: err.append((n, 'subject')); continue
    sub = SEC[a['subject']]
    if a['correct'] != b['correct'] or a['chapterId'] != b['chapterId'] or a['difficulty'] != b['difficulty']: err.append((n, 'EN/HI mismatch'))
    if a['difficulty'] not in LV: err.append((n, 'difficulty'))
    if a['exam'] != 'rrb-group-d' or a['year'] != '2024': err.append((n, 'exam/year'))
    for row, lang in ((a, 'EN'), (b, 'HI')):
        opts = [row['option_' + L] for L in 'ABCD']
        if len(set(opts)) < 4: err.append((n, lang, 'dup options'))
        if any(not o.strip() for o in opts) or not row['text'].strip(): err.append((n, lang, 'empty'))
        if row['text'].count('\\(') != row['text'].count('\\)') or any(o.count('\\(') != o.count('\\)') for o in opts): err.append((n, lang, 'katex unbalanced in question'))
    if not re.search('[\u0900-\u097f]', b['text']) and not b['text'].startswith('[FIGURE-BASED]'): err.append((n, 'HI text has no Hindi'))
    for x, lang in ((s, 'EN'), (t, 'HI')):
        e = x['explanation']; raw = e + x['trick']
        if '\\n' in raw.replace('\\neq', '').replace('\\nu', '') or '\t' in raw: err.append((n, lang, 'literal \\n / tab'))
        if re.search(r'\bRs\.?\s?\d', raw): err.append((n, lang, 'Rs'))
        if raw.count('\\(') != raw.count('\\)'): err.append((n, lang, 'katex unbalanced'))
        if '\\\\' in raw: err.append((n, lang, 'double backslash'))
        if 'sol-verdict' not in e: err.append((n, lang, 'no verdict')); continue
        body = e.split('sol-verdict')[0] + x['trick']
        if LETTER.search(re.sub('<[^>]+>', ' ', body)): err.append((n, lang, 'option named by letter in the solution'))
        steps = e.count('sol-step'); bul = e.count('sol-bullet"'); sec = e.count('sol-section')
        if sub in 'MR' and steps < 3: err.append((n, lang, f'steps {steps}'))
        if sub in 'SG' and (bul < 5 or sec != 1): err.append((n, lang, f'science/GK bullets {bul} sec {sec}'))
        if f"({a['correct']})" not in e.split('sol-verdict')[1]: err.append((n, lang, 'verdict letter'))
        if not x['trick'].strip() or not x['concept'].strip(): err.append((n, lang, 'trick/concept'))
    if '[FIGURE-BASED]' in a['text'] and f'Q{n}_stem.png' not in F: err.append((n, 'stem figure missing'))
    if a['option_A'].startswith('(figure') and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): err.append((n, 'option figure missing'))
    if a['chapterId'] in ('quant.mensuration', 'quant.geometry', 'reason.direction-distance') and f'Q{n}_sol.png' not in F: err.append((n, 'solution figure missing', a['chapterId']))
    if re.search('[\u0900-\u097f]', a['text'] + ''.join(a['option_' + L] for L in 'ABCD') + s['explanation'] + s['trick']): err.append((n, 'Hindi text in EN'))
    if '\u00a6' in s['explanation'] + t['explanation'] + s['trick'] + t['trick']: err.append((n, 'unsplit bilingual line'))
    for row in (a, b):
        if '[FIGURE-BASED]' in row['text'] and not row['text'].startswith('[FIGURE-BASED] '): err.append((n, 'fig tag'))
print('errors:', err if err else 'none')
print(Counter(r['subject'] for r in qe)); print(Counter(r['difficulty'] for r in qe)); print(Counter(r['correct'] for r in qe)); print(''.join(r['correct'] for r in qe))
print('figures:', sorted(F))
