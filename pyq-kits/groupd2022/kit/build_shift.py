# Build the 4 CSVs for one RRB Group D shift (100 Qs, +1 / -1/3, 90 minutes). Paper order is kept as printed.
# usage: python3 kit/build_shift.py <set_dir> <prefix>
# src_*.txt : [Qn] / EN / HI / A-D ("en | hi", or one text for both) / ANS / META: section;chapterId;difficulty;concept
#   section = M Mathematics, R General Intelligence & Reasoning, S General Science, G General Awareness & Current Affairs
#   a stem figure: EN and HI start with "[FIGURE-BASED] " and fig/Qn_stem.png exists
# sol_*.txt : [Qn] then bilingual lines "en \u00a6 hi" (a line without \u00a6 is used in both languages)
#   M / R : "S step title" then its body lines, at least 3 steps, then "T trick"
#   S / G : "- point" x3+, "F exam fact" x2+, "T trick"
# Never name an option by its letter in a solution body; the verdict line is added here.
import re, csv, sys, os
D, PREFIX = sys.argv[1], sys.argv[2]
EXAM = 'rrb-group-d'
YEAR = re.search(r'-(20\d\d)-', PREFIX).group(1)
SUBJ = {'M': 'Mathematics', 'R': 'General Intelligence & Reasoning', 'S': 'General Science', 'G': 'General Awareness & Current Affairs'}
mp = f'{D}/missing.txt'
MISSING = {int(x) for x in open(mp).read().split()} if os.path.exists(mp) else set()
NUMS = [n for n in range(1, 101) if n not in MISSING]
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
        assert k in ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META'), (n, l[:50])
        d[k] = d[k] + '||' + v.strip() if k in ('EN', 'HI') and k in d else v.strip()   # a second EN/HI line = a new line of the stem
    M[n] = tuple(x.strip() for x in d.pop('META').split(';', 3)); Q[n] = d
    assert M[n][0] in SUBJ, (n, 'section', M[n][0])
    assert M[n][1] in VALID, (n, M[n][1])
    assert M[n][1].split('.')[0] == {'M': 'quant', 'R': 'reason', 'S': 'ga', 'G': 'ga'}[M[n][0]] or (M[n][0], M[n][1]) == ('R', 'quant.data-interpretation'), (n, 'chapter does not fit the section')   # 2022: the board counts graph / table questions in Reasoning
assert sorted(Q) == NUMS, ('questions', [n for n in NUMS if n not in Q])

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
    raw, trick, step, fact = [], '', 0, False
    for l in SOL[n]:
        if l.startswith('S '):
            step += 1; raw.append(f'{("Step", "चरण")[i]} {step}: {side(l[2:], i)}')
        elif l.startswith('T '): trick = side(l[2:], i)
        elif l.startswith('- '): raw.append('-> ' + side(l[2:], i))
        elif l.startswith('F '):
            if not fact: raw.append('## ' + ('Exam Facts', 'परीक्षा तथ्य')[i]); fact = True
            raw.append('-> ' + side(l[2:], i))
        else: raw.append(side(l, i))
    return '\n'.join(raw), trick

QH = ['qNum','subject','chapterId','exam','year','text','option_A','option_B','option_C','option_D','correct','difficulty']
SHD = ['qNum','explanation','trick','concept']
qe, qh, se, sh = [], [], [], []
for n in NUMS:
    d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; assert ans in 'ABCD'
    te, th = d['EN'], d['HI']; oe, oh = opts(d, 'EN'), opts(d, 'HI')
    qe.append([n, SUBJ[s], ch, EXAM, YEAR, te, *oe, ans, diff]); qh.append([n, SUBJ[s], ch, EXAM, YEAR, th, *oh, ans, diff])
    j = 'ABCD'.index(ans); (re_, te_), (rh_, th_) = solve(n, 0), solve(n, 1)
    se.append([n, to_html(re_, ans, oe[j], 'EN'), te_, con]); sh.append([n, to_html(rh_, ans, oh[j], 'HI'), th_, con])
os.makedirs(f'{D}/out', exist_ok=True)
def w(p, h, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f); c.writerow(h); c.writerows(rows)
w(f'{D}/out/{PREFIX}-questions-EN.csv', QH, qe); w(f'{D}/out/{PREFIX}-questions-HI.csv', QH, qh)
w(f'{D}/out/{PREFIX}-solutions-EN.csv', SHD, se); w(f'{D}/out/{PREFIX}-solutions-HI.csv', SHD, sh)
print('written', PREFIX, len(qe))
