# Build the 4 CSVs for one SSC CPO 2024 Paper I shift (200 Qs, +1 / -0.25, four sections of 50 Q each, 2024 pattern: 200 Q).
# usage: python3 kit/build_shift.py <set_dir> <prefix>
# src_*.txt : [Qn] / EN / HI / A-D ("en | hi", or one text for both) / ANS / META: section;chapterId;difficulty;concept
#   section = R Reasoning (Q1-50), G GK (Q51-100), M Quant (Q101-150), E English (Q151-200, no HI line, options in English only)
#   || in a stem = new line. The site keeps only the first ||, so every later one is written as [BR].
#   a stem figure: EN and HI start with "[FIGURE-BASED] " and fig/Qn_stem.png exists
#   E questions on a passage: pass_151_155.txt (name = first and last question) is put before the stem.
# sol_*.txt : [Qn] then bilingual lines "en \u00a6 hi" (a line without \u00a6 is used in both languages)
#   R / M : "S step title" then its body lines, at least 3 steps, then "T trick"
#   G     : "- point" x3+, "F exam fact" x2+, "T trick"
#   E     : English only: "- context" x2+, then "A: note" .. "D: note" (why each option is right / wrong), "T trick"
# Never name an option by its letter in a R / G / M solution body; the verdict line is added here.
import re, csv, sys, os
D, PREFIX = sys.argv[1], sys.argv[2]
EXAM = 'ssc-cpo'
YEAR = re.search(r'-(20\d\d)-', PREFIX).group(1)
SUBJ = {'R': 'General Intelligence & Reasoning', 'G': 'General Knowledge & General Awareness', 'M': 'Quantitative Aptitude', 'E': 'English Comprehension'}
def sec_of(n): return 'RGME'[(n - 1) // 50]
NUMS = list(range(1, 201))
VALID = set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'valid_chapters.txt')).read().split())

def blocks(pat):
    out = {}
    for f in sorted(os.listdir(D)):
        if re.match(pat, f):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
                n = int(m.group(1)); assert n not in out, ('duplicate', f, n)
                out[n] = [l.strip() for l in m.group(2).split('\n') if l.strip()]
    return out
PASS = {}
for f in os.listdir(D):
    m = re.match(r'pass_(\d+)_(\d+)\.txt$', f)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        t = '[BR]'.join(l.strip() for l in open(f'{D}/{f}', encoding='utf-8').read().split('\n') if l.strip())
        for n in range(a, b + 1): PASS[n] = f'PASSAGE (Q{a}–Q{b}): {t}'
Q, M = {}, {}
for n, ls in blocks(r'src_.*\.txt$').items():
    d = {}
    for l in ls:
        k, _, v = l.partition(': ')
        assert k in ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META') and k not in d, (n, l[:50])
        d[k] = v.strip()
    M[n] = tuple(x.strip() for x in d.pop('META').split(';', 3)); Q[n] = d
    s = M[n][0]
    assert s == sec_of(n), (n, 'section', s)
    assert M[n][1] in VALID, (n, M[n][1])
    assert M[n][1].split('.')[0] == {'M': 'quant', 'R': 'reason', 'G': 'ga', 'E': 'eng'}[s], (n, 'chapter does not fit the section')
    if s == 'E': assert 'HI' not in d, (n, 'English stays in English'); d['HI'] = d['EN']
assert sorted(Q) == NUMS, ('questions', [n for n in NUMS if n not in Q])

def stem(n, t):
    if n in PASS: t = PASS[n] + '||' + t
    h, sep, r = t.partition('||')
    return h.strip() + sep + '[BR]'.join(x.strip() for x in r.split('||'))
def opts(n, lang):
    out = []
    for L in 'ABCD':
        v = Q[n][L]
        if ' | ' in v and M[n][0] != 'E':
            e, h = v.split(' | ', 1); out.append(e if lang == 'EN' else h)
        else: out.append(v)
    return out

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def bul(t): return f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(t)}</span></div>'
def plain_(t): return re.sub(r'</?u>', '', t)
def to_html(raw, letter, opt_text, lang):
    out = []
    for line in raw.strip('\n').split('\n'):
        line = line.strip()
        if not line: continue
        if re.match(r'^(Step|चरण) \d+:', line): out.append(f'<div class="sol-step"><strong>{esc(line)}</strong></div>')
        elif line.startswith('-> '): out.append(bul(line[3:]))
        elif line.startswith('## '): out.append(f'<div class="sol-section">{esc(line[3:])}</div>')
        else: out.append(f'<div class="sol-line">{esc(line)}</div>')
    plain = plain_(opt_text)
    show = len(plain) <= 60 and '\\(' not in plain and not plain.startswith('(figure')
    if lang == 'EN':
        v = f'Hence, option ({letter}) “{plain}” is the correct answer.' if show else f'Hence, option ({letter}) is the correct answer.'
    else:
        v = f'अतः विकल्प ({letter}) “{plain}” सही उत्तर है।' if show else f'अतः विकल्प ({letter}) सही उत्तर है।'
    out.append(f'<div class="sol-verdict"><span class="vmk">✓</span><span>{esc(v)}</span></div>')
    return ''.join(out)

def side(t, i):
    p = t.split(' \u00a6 ')
    assert len(p) in (1, 2), t
    return p[i if len(p) == 2 else 0]
SOL = blocks(r'sol_.*\.txt$')
assert sorted(SOL) == NUMS, ('solutions', [n for n in NUMS if n not in SOL])
def solve(n, i):
    raw, trick, step, fact, first = [], '', 0, False, True
    for l in SOL[n]:
        if l.startswith('S '):
            step += 1; raw.append(f'{("Step", "चरण")[i]} {step}: {side(l[2:], i)}')
        elif l.startswith('T '): trick = side(l[2:], i)
        elif l.startswith('- '): raw.append('-> ' + side(l[2:], i))
        elif l.startswith('F '):
            if not fact: raw.append('## ' + ('Exam Facts', 'परीक्षा तथ्य')[i]); fact = True
            raw.append('-> ' + side(l[2:], i))
        elif M[n][0] == 'E' and re.match(r'[A-D]: ', l):
            if first: raw.append('## Option by option'); first = False
            o = plain_(Q[n][l[0]])
            raw.append(f'-> Option ({l[0]}) “{o}” — {l[3:]}' if len(o) <= 60 else f'-> Option ({l[0]}) — {l[3:]}')
        else: raw.append(side(l, i))
    return '\n'.join(raw), trick

QH = ['qNum','subject','chapterId','exam','year','text','option_A','option_B','option_C','option_D','correct','difficulty']
SHD = ['qNum','explanation','trick','concept']
qe, qh, se, sh = [], [], [], []
for n in NUMS:
    d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; assert ans in ('A', 'B', 'C', 'D'), n
    oe, oh = opts(n, 'EN'), opts(n, 'HI'); j = 'ABCD'.index(ans)
    a = [n, SUBJ[s], ch, EXAM, YEAR, stem(n, d['EN']), *oe, ans, diff]
    re_, te_ = solve(n, 0); b = [n, to_html(re_, ans, oe[j], 'EN'), te_, con]
    qe.append(a); se.append(b)
    if s == 'E': qh.append(a); sh.append(b); continue          # English: the HI rows are the EN rows
    rh_, th_ = solve(n, 1)
    qh.append([n, SUBJ[s], ch, EXAM, YEAR, stem(n, d['HI']), *oh, ans, diff]); sh.append([n, to_html(rh_, ans, oh[j], 'HI'), th_, con])
os.makedirs(f'{D}/out', exist_ok=True)
def w(p, h, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f); c.writerow(h); c.writerows(rows)
w(f'{D}/out/{PREFIX}-questions-en.csv', QH, qe); w(f'{D}/out/{PREFIX}-questions-hi.csv', QH, qh)
w(f'{D}/out/{PREFIX}-solutions-en.csv', SHD, se); w(f'{D}/out/{PREFIX}-solutions-hi.csv', SHD, sh)
print('written', PREFIX, len(qe))
