# usage: python3 kit/checks.py <shift_dir> <prefix>  -> must print 'errors: none'
import csv, re, sys, os
D, P = sys.argv[1], sys.argv[2]
SEC = lambda n: 'HGNR'[(n - 1) // 40]
def rd(k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-EN'), rd('questions-HI'), rd('solutions-EN'), rd('solutions-HI')
err = []
MISSING = set(open(f'{D}/missing.txt').read().split()) if os.path.exists(f'{D}/missing.txt') else set()
assert len(qe) == len(qh) == len(se) == len(sh) == 160 - len(MISSING)
LV = {'easy', 'moderate', 'hard'}
for a, b, s, t in zip(qe, qh, se, sh):
    n = int(a['qNum']); sub = SEC(n)
    if a['correct'] != b['correct']: err.append((n, 'key mismatch'))
    if a['difficulty'] not in LV: err.append((n, 'difficulty'))
    for row, lang in ((a, 'EN'), (b, 'HI')):
        opts = [row['option_' + L] for L in 'ABCD']
        if len(set(opts)) < 4: err.append((n, lang, 'dup options'))
        if any(not o.strip() for o in opts) or not row['text'].strip(): err.append((n, lang, 'empty'))
    for x, lang in ((s, 'EN'), (t, 'HI')):
        e = x['explanation']; raw = e + x['trick']
        if '\\n' in raw.replace('\\neq', '') or '\t' in raw: err.append((n, lang, 'literal \\n / tab'))
        if re.search(r'\bRs\.?\s?\d', raw): err.append((n, lang, 'Rs'))
        if raw.count('\\(') != raw.count('\\)'): err.append((n, lang, 'katex unbalanced'))
        if '\\\\' in raw: err.append((n, lang, 'double backslash'))
        if 'sol-verdict' not in e: err.append((n, lang, 'no verdict'))
        steps = e.count('sol-step'); bul = e.count('sol-bullet"'); sec = e.count('sol-section')
        if sub in 'NR' and steps < 4: err.append((n, lang, f'steps {steps}'))
        if sub == 'G' and (bul < 7 or sec != 1): err.append((n, lang, f'gk bullets {bul} sec {sec}'))
        if sub == 'H' and any(e.count(f'\u0935\u093f\u0915\u0932\u094d\u092a ({L})') != 1 + (L == a['correct']) for L in 'ABCD'): err.append((n, lang, 'option note label'))
        if sub == 'H' and bul < 4: err.append((n, lang, f'hindi bullets {bul}'))
        L = a['correct']
        if f'({L})' not in e.split('sol-verdict')[1]: err.append((n, lang, 'verdict letter'))
        if not x['trick'].strip() or not x['concept'].strip(): err.append((n, lang, 'trick/concept'))
    f = f'{D}/fig/Q{n}'
    if '[FIGURE-BASED]' in a['text'] and not os.path.exists(f'{f}_stem.png'): err.append((n, 'stem figure missing'))
    if a['option_A'].startswith('(figure') and not all(os.path.exists(f'{f}_opt{i}.png') for i in range(1, 5)): err.append((n, 'option figure missing'))
    if sub != 'H' and re.search('[\u0900-\u097f]', a['text'] + s['explanation'] + s['trick']): err.append((n, 'Hindi text in EN'))
    if '\u00a6' in s['explanation'] + t['explanation'] + s['trick'] + t['trick']: err.append((n, 'unsplit bilingual line'))
    if '[FIGURE-BASED]' in a['text'] and not a['text'].startswith('[FIGURE-BASED] '): err.append((n, 'fig tag'))
print('errors:', err if err else 'none')
from collections import Counter
print(Counter(r['subject'] for r in qe)); print(Counter(r['difficulty'] for r in qe)); print(''.join(r['correct'] for r in qe))
