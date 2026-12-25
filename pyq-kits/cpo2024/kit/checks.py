# usage: python3 kit/checks.py <set_dir> <prefix>  -> must print 'errors: none'
import csv, re, sys, os
from collections import Counter
D, P = sys.argv[1], sys.argv[2]
def rd(k): return list(csv.DictReader(open(f'{D}/out/{P}-{k}.csv', encoding='utf-8-sig')))
qe, qh, se, sh = rd('questions-en'), rd('questions-hi'), rd('solutions-en'), rd('solutions-hi')
err = []
assert len(qe) == len(qh) == len(se) == len(sh) == 200
LV = {'easy', 'moderate', 'hard'}      # 'hard' is the site's tag for difficult
SEC = {'General Intelligence & Reasoning': 'R', 'General Knowledge & General Awareness': 'G', 'Quantitative Aptitude': 'M', 'English Comprehension': 'E'}
LETTER = re.compile(r'\b(option|options|choice)\s*\(?[A-D]\)?(?![\w(])|विकल्प\s*\(?[A-Da-d]\)?(?![\w(])', re.I)
BRAND = re.compile(r'adda ?247|testbook|oliveboard|sscstudy|https?://|roll no|blackbook|careerwill|google play|download the', re.I)
DEV = re.compile('[\u0900-\u097f]')
fd = f'{D}/fig'; F = set(os.listdir(fd)) if os.path.isdir(fd) else set()
for i, (a, b, s, t) in enumerate(zip(qe, qh, se, sh), 1):
    n = int(a['qNum'])
    if not (n == i == int(b['qNum']) == int(s['qNum']) == int(t['qNum'])): err.append((n, 'order'))
    if a['subject'] not in SEC or a['subject'] != b['subject']: err.append((n, 'subject')); continue
    sub = SEC[a['subject']]
    if sub != 'RGME'[(n - 1) // 50]: err.append((n, 'section place'))
    if a['correct'] != b['correct'] or a['chapterId'] != b['chapterId'] or a['difficulty'] != b['difficulty']: err.append((n, 'EN/HI mismatch'))
    if a['difficulty'] not in LV: err.append((n, 'difficulty'))
    if a['exam'] != 'ssc-cpo' or a['year'] != "2024": err.append((n, 'exam/year'))
    if BRAND.search(' '.join([*a.values(), *b.values(), *s.values(), *t.values()])): err.append((n, 'brand name'))
    for row, lang in ((a, 'EN'), (b, 'HI')):
        opts = [row['option_' + L] for L in 'ABCD']
        if len(set(o.strip() for o in opts)) < 4: err.append((n, lang, 'dup options'))
        if any(not o.strip() for o in opts) or not row['text'].strip(): err.append((n, lang, 'empty'))
        if row['text'].count('||') > 1: err.append((n, lang, 'more than one ||'))
        if row['text'].count('\\(') != row['text'].count('\\)') or any(o.count('\\(') != o.count('\\)') for o in opts): err.append((n, lang, 'katex unbalanced in question'))
        for m in re.findall(r'\\\((.*?)\\\)', row['text'] + ' '.join(opts)):
            if '<' in m or DEV.search(m): err.append((n, lang, 'katex content', m))
        if re.search(r'<(?!/?u>)[A-Za-z/]', row['text'] + ' '.join(opts)): err.append((n, lang, 'html tag'))
    if sub == 'E':
        if a != b or s != t: err.append((n, 'English rows differ in the HI files'))
    elif not DEV.search(b['text']): err.append((n, 'HI text has no Hindi'))
    for x, lang in ((s, 'EN'), (t, 'HI')):
        e = x['explanation']; raw = e + x['trick']
        if '\\n' in raw.replace('\\neq', '').replace('\\nu', '') or '\t' in raw: err.append((n, lang, 'literal \\n / tab'))
        if re.search(r'\bRs\.?\s?\d', raw): err.append((n, lang, 'Rs'))
        if raw.count('\\(') != raw.count('\\)'): err.append((n, lang, 'katex unbalanced'))
        for m in re.findall(r'\\\((.*?)\\\)', raw):
            if DEV.search(m) and '\\text' not in m: err.append((n, lang, 'Hindi in katex', m))
            if m.count('{') != m.count('}'): err.append((n, lang, 'katex braces', m))
        if '\\\\' in raw: err.append((n, lang, 'double backslash'))
        if 'sol-verdict' not in e: err.append((n, lang, 'no verdict')); continue
        body = e.split('sol-verdict')[0] + x['trick']
        if sub != 'E' and LETTER.search(re.sub('<[^>]+>', ' ', body)): err.append((n, lang, 'option named by letter in the solution'))
        steps = e.count('sol-step'); bul = e.count('sol-bullet"'); sec = e.count('sol-section')
        if sub in 'MR' and steps < 3: err.append((n, lang, f'steps {steps}'))
        if sub == 'G' and (bul < 5 or sec != 1): err.append((n, lang, f'GK bullets {bul} sec {sec}'))
        if sub == 'E' and (bul < 6 or not all(f'Option ({L})' in e for L in 'ABCD')): err.append((n, lang, f'English bullets {bul}'))
        if f"({a['correct']})" not in e.split('sol-verdict')[1]: err.append((n, lang, 'verdict letter'))
        if not x['trick'].strip() or not x['concept'].strip(): err.append((n, lang, 'trick/concept'))
        if lang == 'HI' and sub != 'E' and any(not DEV.search(p) and re.search('[A-Za-z]{5,}', re.sub(r'\\\(.*?\\\)', '', p)) for p in re.findall(r'<div class="sol-line">(.*?)</div>', e)): err.append((n, 'English line in HI solution'))
    if '[FIGURE-BASED]' in a['text'] and f'Q{n}_stem.png' not in F: err.append((n, 'stem figure missing'))
    if f'Q{n}_stem.png' in F and '[FIGURE-BASED]' not in a['text']: err.append((n, 'stem figure not marked'))
    if a['option_A'].startswith('(figure') and not all(f'Q{n}_opt{i}.png' in F for i in range(1, 5)): err.append((n, 'option figure missing'))
    if a['chapterId'] in ('quant.mensuration', 'quant.geometry', 'reason.direction-distance') and f'Q{n}_sol.png' not in F: err.append((n, 'solution figure missing', a['chapterId']))
    if DEV.search(a['text'] + ''.join(a['option_' + L] for L in 'ABCD') + s['explanation'] + s['trick']): err.append((n, 'Hindi text in EN'))
    if '\u00a6' in s['explanation'] + t['explanation'] + s['trick'] + t['trick']: err.append((n, 'unsplit bilingual line'))
    for row in (a, b):
        if '[FIGURE-BASED]' in row['text'] and not row['text'].startswith('[FIGURE-BASED] '): err.append((n, 'fig tag'))
    if ('[FIGURE-BASED]' in a['text']) != ('[FIGURE-BASED]' in b['text']): err.append((n, 'fig tag EN/HI'))
# passages: every pass_a_b.txt sits before each question a..b, all of them English, and nowhere else
RNG = {}
for f in os.listdir(D):
    m = re.match(r'pass_(\d+)_(\d+)\.txt$', f)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if not 151 <= a <= b <= 200: err.append((f, 'passage range outside Q151-200'))
        for n in range(a, b + 1):
            if n in RNG: err.append((n, 'two passages'))
            RNG[n] = (a, b)
for r in qe:
    n = int(r['qNum']); m = re.match(r'PASSAGE \(Q(\d+)–Q(\d+)\): ', r['text'])
    if (tuple(map(int, m.groups())) if m else None) != RNG.get(n): err.append((n, 'passage'))
for f in F:
    m = re.match(r'Q(\d+)_(stem|opt[1-4]|sol)\.png$', f)
    if not m or not 1 <= int(m.group(1)) <= 200: err.append((f, 'figure name'))
    elif 'opt' in f and not qe[int(m.group(1)) - 1]['option_A'].startswith('(figure'): err.append((f, 'option figure not used'))
c = Counter(r['subject'] for r in qe)
if set(c.values()) != {50} or len(c) != 4: err.append(('sections', dict(c)))
print('errors:', err if err else 'none')
print(dict(c)); print(Counter(r['difficulty'] for r in qe)); print(Counter(r['correct'] for r in qe)); print(''.join(r['correct'] for r in qe))
print('figures:', sorted(F))
