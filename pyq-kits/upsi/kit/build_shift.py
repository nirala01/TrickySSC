# Build the 4 CSVs for one UP Police SI shift (160 Qs, 4 x 40, 2.5 marks, no negative marking).
# usage: python3 kit/build_shift.py <shift_dir> <prefix>
# src_*.txt : [Qn] / EN / HI / H / A-D ("en | hi") / ANS / META: key;chapterId;difficulty;concept
# sol_*.txt : [Qn] then bilingual lines "en \u00a6 hi" (a line without \u00a6 is used in both languages)
#   maths/reasoning: "S title", body lines ..., "T trick"      GK/law: "- point" x5, "F exam fact" x2+, "T trick"
#   Hindi: "C context" lines, "A note" .. "D note", "T trick" (Hindi only)
import re, csv, sys, os
D, PREFIX = sys.argv[1], sys.argv[2]
EXAM = 'up-police-si'
YEAR = re.search(r'-(20\d\d)-', PREFIX).group(1)
SUBJ = {'H': 'General Hindi', 'G': 'Basic Law, Constitution & General Knowledge', 'N': 'Numerical & Mental Ability', 'R': 'Mental Aptitude, IQ & Reasoning'}
mp = f'{D}/missing.txt'
MISSING = {int(x) for x in open(mp).read().split()} if os.path.exists(mp) else set()
NUMS = [n for n in range(1, 161) if n not in MISSING]
VALID = set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'valid_chapters.txt')).read().split())

def blocks(pat):
    out = {}
    for f in sorted(os.listdir(D)):
        if re.match(pat, f):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
                n = int(m.group(1)); assert n not in out, ('duplicate', f, n)
                out[n] = [l.strip() for l in m.group(2).split('\n') if l.strip()]
    return out
Q, M = {}, {}
for n, ls in blocks(r'src_.*\.txt$').items():
    d = {}
    for l in ls:
        k, _, v = l.partition(': ')
        assert k in ('EN', 'HI', 'H', 'A', 'B', 'C', 'D', 'ANS', 'META'), (n, l[:50])
        d[k] = v.strip()
    M[n] = tuple(x.strip() for x in d.pop('META').split(';', 3)); Q[n] = d
    assert M[n][1] in VALID, (n, M[n][1])
    assert M[n][0] == 'HGNR'[(n - 1) // 40], (n, 'section')
assert sorted(Q) == NUMS, ('questions', [n for n in NUMS if n not in Q])
for n in NUMS:
    if '@PASSAGE' in Q[n].get('H', ''):
        k = n - 1
        while '@PASSAGE' in Q[k]['H'] or '||' not in Q[k]['H']: k -= 1
        Q[n]['H'] = Q[n]['H'].replace('@PASSAGE', Q[k]['H'].split('||')[0])

def opts(d, lang):
    out = []
    for L in 'ABCD':
        v = d[L]
        if ' | ' in v:
            e, h = v.split(' | ', 1); out.append(e if lang == 'EN' else h)
        else: out.append(v)
    return out

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def to_html(raw, letter, opt_text, lang):
    out = []
    for line in raw.strip('\n').split('\n'):
        line = line.strip()
        if not line: continue
        if re.match(r'^(Step|चरण) \d+:', line):
            out.append(f'<div class="sol-step"><strong>{esc(line)}</strong></div>')
        elif line.startswith('-> '):
            out.append(f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(line[3:])}</span></div>')
        elif line.startswith('## '):
            out.append(f'<div class="sol-section">{esc(line[3:])}</div>')
        else:
            out.append(f'<div class="sol-line">{esc(line)}</div>')
    plain = re.sub(r'</?u>', '', opt_text)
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
    s = M[n][0]; raw, trick, step, fact = [], '', 0, False
    if s == 'H':
        tx = opts(Q[n], 'HI'); seen = False   # 'C' before the 'A' note = context, after it = option (C)
        for l in SOL[n]:
            k, v = l[0], l[2:]
            seen = seen or k == 'A'
            if k == 'C' and not seen: raw.append('-> ' + v)
            elif k in 'ABCD':
                t = tx['ABCD'.index(k)]
                raw.append(f'-> \u0935\u093f\u0915\u0932\u094d\u092a ({k}) \u201c{t}\u201d \u2014 {v}' if len(t) <= 60 else f'-> \u0935\u093f\u0915\u0932\u094d\u092a ({k}) \u2014 {v}')
            elif k == 'T': trick = '\u092f\u093e\u0926 \u0930\u0916\u0947\u0902: ' + v
            else: raise ValueError((n, l))
        return '\n'.join(raw), trick
    for l in SOL[n]:
        if l.startswith('S '):
            step += 1; raw.append(f'{("Step", "\u091a\u0930\u0923")[i]} {step}: {side(l[2:], i)}')
        elif l.startswith('T '): trick = side(l[2:], i)
        elif l.startswith('- '): raw.append('-> ' + side(l[2:], i))
        elif l.startswith('F '):
            if not fact: raw.append('## ' + ('Exam Facts', '\u092a\u0930\u0940\u0915\u094d\u0937\u093e \u0924\u0925\u094d\u092f')[i]); fact = True
            raw.append('-> ' + side(l[2:], i))
        else: raw.append(side(l, i))
    return '\n'.join(raw), trick

QH = ['qNum','subject','chapterId','exam','year','text','option_A','option_B','option_C','option_D','correct','difficulty']
SHD = ['qNum','explanation','trick','concept']
qe, qh, se, sh = [], [], [], []
for n in NUMS:
    d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; assert ans in 'ABCD'
    if s == 'H': te = th = d['H']; oe = oh = opts(d, 'HI')
    else: te, th = d['EN'], d['HI']; oe, oh = opts(d, 'EN'), opts(d, 'HI')
    qe.append([n, SUBJ[s], ch, EXAM, YEAR, te, *oe, ans, diff]); qh.append([n, SUBJ[s], ch, EXAM, YEAR, th, *oh, ans, diff])
    j = 'ABCD'.index(ans); (re_, te_), (rh_, th_) = solve(n, 0), solve(n, 1)
    se.append([n, to_html(re_, ans, oe[j], 'HI' if s == 'H' else 'EN'), te_, con]); sh.append([n, to_html(rh_, ans, oh[j], 'HI'), th_, con])
os.makedirs(f'{D}/out', exist_ok=True)
def w(p, h, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f); c.writerow(h); c.writerows(rows)
w(f'{D}/out/{PREFIX}-questions-EN.csv', QH, qe); w(f'{D}/out/{PREFIX}-questions-HI.csv', QH, qh)
w(f'{D}/out/{PREFIX}-solutions-EN.csv', SHD, se); w(f'{D}/out/{PREFIX}-solutions-HI.csv', SHD, sh)
print('written', PREFIX, len(qe))
