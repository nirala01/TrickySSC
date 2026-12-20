#!/usr/bin/env python3
"""Build the 4 upload CSVs and the figures docx of one RRB Station Master Topper mock.
usage: python3 kit/build_mock.py m101   ->  mocks/m101/out/rrb-station-master-2026-mock-101-*.csv + -figures.docx

Source files in mocks/mNNN (format in README.md):
  src_*.txt  [Qn] / EN: / HI: / A:-D: ("en | hi") / ANS: / META: subject;chapterId;difficulty;concept / FIG: n (set question that uses the figure of Q.n)
             subject letter: S science, M maths, D data interpretation, L logical reasoning, E reading comprehension (EN only), R mental reasoning
             a passage or caselet: "text || question" on its first question, "@SET question" on the others
  sol_*.txt  [Qn] then lines "English ¦ हिंदी":  "S step title", body lines, "- point", "F fact", "T trick"
Marks (+1, -1/3) and the 120 minutes are set by the uploader, not in the CSVs."""
import sys; sys.dont_write_bytecode = True
import os, re, csv, subprocess
KIT = os.path.dirname(os.path.abspath(__file__))
SUBJ = {'S': 'Basic Science', 'M': 'Mathematics', 'D': 'Data Analysis and Interpretation', 'L': 'Logical Reasoning', 'E': 'Reading Comprehension', 'R': 'Mental Reasoning'}
def letter(n): return 'S' if n <= 8 else 'M' if n <= 30 else 'D' if n <= 60 else 'L' if n <= 65 else 'E' if n <= 80 else 'R'
VALID = set(open(f'{KIT}/valid_chapters.txt').read().split())
NUMS = list(range(1, 101))

def blocks(D, pat):
    out = {}
    for f in sorted(os.listdir(D)):
        if re.match(pat, f):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
                n = int(m.group(1)); assert n not in out, ('duplicate', f, n)
                out[n] = [l.strip() for l in m.group(2).split('\n') if l.strip()]
    return out

def read(D):
    Q, M = {}, {}
    for n, ls in blocks(D, r'src_.*\.txt$').items():
        d = {}
        for l in ls:
            k, _, v = l.partition(': ')
            assert k in ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META', 'FIG'), (n, l[:50])
            d[k] = v.strip()
        M[n] = tuple(x.strip() for x in d.pop('META').split(';', 3)); Q[n] = d
        assert len(M[n]) == 4 and M[n][0] == letter(n), (n, 'subject letter must be', letter(n))
        assert M[n][1] in VALID, (n, 'chapterId', M[n][1]); assert M[n][2] in ('easy', 'moderate', 'hard'), (n, 'difficulty')
        assert d['ANS'] in tuple('ABCD'), (n, 'ANS')
        if M[n][0] == 'E': assert 'HI' not in d, (n, 'reading comprehension is English only'); d['HI'] = d['EN']
    assert sorted(Q) == NUMS, ('questions missing', [n for n in NUMS if n not in Q])
    for n in NUMS:                      # passages and caselets
        for L in ('EN', 'HI'):
            if '@SET' in Q[n][L]:
                k = n - 1
                while '||' not in Q[k][L]: k -= 1; assert k > 0 and M[k][0] == M[n][0], (n, 'no set text before this question')
                Q[n]['_set' + L] = Q[k][L].split('||')[0].strip(); Q[n]['_first'] = k
    return Q, M

def text(d, L):
    t = d[L]
    if '||' in t: p, q = (x.strip() for x in t.split('||', 1)); t = f'{p}[BR][BR]{q}'
    elif '@SET' in t: t = f"{d['_set' + L]}[BR][BR]{t.replace('@SET', '').strip()}"
    if 'FIG' in d:
        k = int(d['FIG']); t += f'[BR](Refer to the figure of Q.{k})' if L == 'EN' else f'[BR](प्र.{k} का चित्र देखें / Refer to the figure of Q.{k})'
    return t
def opts(d, L):
    out = []
    for x in 'ABCD':
        v = d[x]
        if ' | ' in v: e, h = v.split(' | ', 1); out.append(e if L == 'EN' else h)
        else: out.append(v)
    return out

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def side(t, i):
    p = t.split(' \u00a6 '); assert len(p) in (1, 2), t
    return p[i if len(p) == 2 else 0].strip()
def solve(lines, i, ans, opt):
    out, trick, step, fact = [], '', 0, False
    for l in lines:
        if l.startswith('S '):
            step += 1; out.append(f'<div class="sol-step"><strong>{esc(("Step", "चरण")[i])} {step}: {esc(side(l[2:], i))}</strong></div>')
        elif l.startswith('T '): assert not trick, 'two T lines'; trick = side(l[2:], i)
        elif l.startswith('- '): out.append(f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(side(l[2:], i))}</span></div>')
        elif l.startswith('F '):
            if not fact: out.append(f'<div class="sol-section">{("Formula and facts", "सूत्र और तथ्य")[i]}</div>'); fact = True
            out.append(f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(side(l[2:], i))}</span></div>')
        else: out.append(f'<div class="sol-line">{esc(side(l, i))}</div>')
    show = len(opt) <= 60 and '\\(' not in opt and not opt.startswith('(figure')
    v = (f'Hence, option ({ans}) “{opt}” is the correct answer.' if show else f'Hence, option ({ans}) is the correct answer.') if i == 0 else \
        (f'अतः विकल्प ({ans}) “{opt}” सही उत्तर है।' if show else f'अतः विकल्प ({ans}) सही उत्तर है।')
    out.append(f'<div class="sol-verdict"><span class="vmk">✓</span><span>{esc(v)}</span></div>')
    return ''.join(out), trick

def build(mid):
    num = int(re.fullmatch(r'm(\d{3})', mid).group(1)); D = os.path.abspath(f'{KIT}/../mocks/{mid}'); P = f'rrb-station-master-2026-mock-{num}'
    Q, M = read(D); SOL = blocks(D, r'sol_.*\.txt$'); assert sorted(SOL) == NUMS, ('solutions missing', [n for n in NUMS if n not in SOL])
    QH = ['qNum', 'subject', 'chapter', 'exam', 'year', 'text', 'option_A', 'option_B', 'option_C', 'option_D', 'correct', 'difficulty']; SH = ['qNum', 'explanation', 'trick', 'concept']
    qe, qh, se, sh = [], [], [], []
    for n in NUMS:
        d = Q[n]; s, ch, diff, con = M[n]; a = d['ANS']; j = 'ABCD'.index(a); oe, oh = opts(d, 'EN'), opts(d, 'HI')
        if s == 'E': oh = oe
        qe.append([n, SUBJ[s], ch, 'rrb-sm', '2026', text(d, 'EN'), *oe, a, diff]); qh.append([n, SUBJ[s], ch, 'rrb-sm', '2026', text(d, 'HI'), *oh, a, diff])
        (xe, te), (xh, th) = solve(SOL[n], 0, a, oe[j]), solve(SOL[n], 1 if s != 'E' else 0, a, oh[j])
        se.append([n, xe, te, con]); sh.append([n, xh, th, con])
    os.makedirs(f'{D}/out', exist_ok=True)
    for k, h, rows in (('questions-EN', QH, qe), ('questions-HI', QH, qh), ('solutions-EN', SH, se), ('solutions-HI', SH, sh)):
        with open(f'{D}/out/{P}-{k}.csv', 'w', encoding='utf-8-sig', newline='') as f: c = csv.writer(f); c.writerow(h); c.writerows(rows)
    print('written', P, len(qe))
    if os.path.isdir(f'{D}/fig'):
        r = subprocess.run([sys.executable, '-B', f'{KIT}/figdocx.py', D, P, f'RRB Station Master Mock Test {num}']); r.returncode and sys.exit(r.returncode)

if __name__ == '__main__': build(sys.argv[1])
