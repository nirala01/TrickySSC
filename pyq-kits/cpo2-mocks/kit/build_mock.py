#!/usr/bin/env python3
"""Build the upload files of one SSC CPO Paper II full mock or one sectional set.
  python3 kit/build_mock.py p07   ->  mocks/p07/out/ssc-cpo-2027-paper2-mock-07-{questions,solutions}-{EN,HI}.csv + -figures.docx
  python3 kit/build_mock.py q03   ->  mocks/q03/out/ssc-cpo-2027-paper2-sec-{reasoning,gk,maths,english}-mock-03-...   (4 tests, each renumbered from 1, each with its own docx)

Source files in mocks/<id> (format in README.md): src_*.txt, sol_*.txt, pass_A_B.txt, fig/. Section by question number: R 1-20, G 21-40, M 41-60, E 61-160 (the same in a sectional set).
Marks (+2, -0.50) and the clocks (20, 20, 20, 60 minutes) are set by the uploader and the test page, not in the CSVs."""
import sys; sys.dont_write_bytecode = True
import os, re, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
VALID = set(open(f'{KIT}/valid_chapters.txt').read().split())
KEYS = ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META', 'CA', 'UNIT')

def blocks(D, pat):
    out = {}
    for f in sorted(os.listdir(D)):
        if re.match(pat, f):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
                n = int(m.group(1)); assert n not in out, ('duplicate', f, n)
                out[n] = [l.strip() for l in m.group(2).split('\n') if l.strip()]
    return out

def passages(D):
    """{qNum: (first, last, text)} from every pass_A_B.txt"""
    P = {}
    for f in os.listdir(D):
        m = re.match(r'pass_(\d+)_(\d+)\.txt$', f)
        if m:
            a, b = int(m.group(1)), int(m.group(2)); assert 61 <= a < b <= TOT, (f, 'a passage belongs to English, Q61-160')
            t = '[BR]'.join(l.strip() for l in open(f'{D}/{f}', encoding='utf-8').read().split('\n') if l.strip())
            for n in range(a, b + 1): assert n not in P, (f, 'two passages for one question'); P[n] = (a, b, t)
    return P

def read(mid):
    frame(mid); D = f'{BASE}/mocks/{mid}'; Q, M = {}, {}
    for n, ls in blocks(D, r'src_.*\.txt$').items():
        d = {}
        for l in ls:
            k, _, v = l.partition(': '); assert k in KEYS and k not in d, (n, l[:50]); d[k] = v.strip()
        assert 1 <= n <= TOT, n
        for k in ('EN', 'A', 'B', 'C', 'D', 'ANS', 'META'): assert k in d, (n, k, 'missing')
        me = tuple(x.strip() for x in d.pop('META').split(';', 3)); M[n] = me; Q[n] = d; s = letter(n)
        assert len(me) == 4 and me[0] == s, (n, 'META: section;chapterId;difficulty;concept - section letter must be', s)
        assert me[1] in VALID, (n, 'chapterId', me[1]); assert me[1].split('.')[0] == PRE[s], (n, 'chapter does not fit the section')
        assert me[2] in ('easy', 'moderate', 'hard'), (n, 'difficulty'); assert d['ANS'] in tuple('ABCD'), (n, 'ANS')
        if s == 'E': assert 'HI' not in d, (n, 'English stays in English: no HI line'); d['HI'] = d['EN']
        else: assert 'HI' in d, (n, 'HI missing')
        if 'CA' in d: assert re.fullmatch(r'20\d\d-(0[1-9]|1[0-2])', d['CA']), (n, 'CA: YYYY-MM')
        if me[1] in UNITS: assert d.get('UNIT') in UNITS[me[1]], (n, 'UNIT line needed, one of', UNITS[me[1]])
        else: assert 'UNIT' not in d, (n, 'no UNIT line in this chapter')
    want = list(range(1, TOT + 1)); assert sorted(Q) == want, ('questions missing', [n for n in want if n not in Q])
    S = blocks(D, r'sol_.*\.txt$'); assert sorted(S) == want, ('solutions missing', [n for n in want if n not in S])
    return Q, M, S, passages(D)

def opts(d, L, s):
    out = []
    for x in 'ABCD':
        v = d[x]
        if ' | ' in v and s != 'E': e, h = v.split(' | ', 1); out.append((e if L == 'EN' else h).strip())
        else: out.append(v)
    return out
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def plain(t): return re.sub(r'</?u>', '', t)
def side(t, i):
    p = t.split(' \u00a6 '); assert len(p) in (1, 2), t
    return p[i if len(p) == 2 else 0].strip()
def solve(lines, i, d, s, opt):
    """lines of one solution -> (html, trick); i = 0 English, 1 Hindi"""
    out, trick, step, fact, first = [], '', 0, False, True; ans = d['ANS']
    bullet = lambda t: f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(t)}</span></div>'
    for l in lines:
        if l.startswith('S '): step += 1; out.append(f'<div class="sol-step"><strong>{("Step", "चरण")[i]} {step}: {esc(side(l[2:], i))}</strong></div>')
        elif l.startswith('T '): assert not trick, 'two T lines'; trick = side(l[2:], i)
        elif l.startswith('- '): out.append(bullet(side(l[2:], i)))
        elif l.startswith('F '):
            if not fact: out.append(f'<div class="sol-section">{("Exam Facts", "परीक्षा तथ्य")[i]}</div>'); fact = True
            out.append(bullet(side(l[2:], i)))
        elif s == 'E' and re.match(r'[A-D]: ', l):
            if first: out.append('<div class="sol-section">Option by option</div>'); first = False
            o = plain(d[l[0]]); out.append(bullet(f'Option ({l[0]}) “{o}” — {l[3:]}' if len(o) <= 60 else f'Option ({l[0]}) — {l[3:]}'))
        else: out.append(f'<div class="sol-line">{esc(side(l, i))}</div>')
    p = plain(opt); show = len(p) <= 60 and '\\(' not in p and not p.startswith('(figure')
    v = (f'Hence, option ({ans}) “{p}” is the correct answer.' if show else f'Hence, option ({ans}) is the correct answer.') if i == 0 else \
        (f'अतः विकल्प ({ans}) “{p}” सही उत्तर है।' if show else f'अतः विकल्प ({ans}) सही उत्तर है।')
    out.append(f'<div class="sol-verdict"><span class="vmk">✓</span><span>{esc(v)}</span></div>')
    return ''.join(out), trick

def parts(mid):
    """the tests a source folder makes: [(section or None, first question, last question)]"""
    return [(s, *FR[s]) for s in 'RGME'] if frame(mid)[0] else [(None, 1, TOT)]

def figdocx(D, P, T, a, b):
    """figures of questions a..b, numbered from 1: Qn_stem.png, Qn_opt1..4.png (question) and Qn_sol.png (solution). The uploader matches the docx by its file name."""
    from docx import Document
    from docx.shared import Inches
    from PIL import Image
    fd = f'{D}/fig'; F = os.listdir(fd) if os.path.isdir(fd) else []
    qs = sorted({int(m.group(1)) for f in F for m in [re.match(r'Q(\d+)_(stem|opt\d|sol)\.png$', f)] if m and a <= int(m.group(1)) <= b})
    if not qs: return []
    d = Document(); d.add_paragraph(T)
    def pic(p, maxw): w, h = Image.open(p).size; d.add_paragraph().add_run().add_picture(p, width=Inches(min(maxw, w / 160)))
    for q in qs:
        d.add_paragraph(f'Q.{q - a + 1}')
        if os.path.exists(f'{fd}/Q{q}_stem.png'): d.add_paragraph('[figure]'); pic(f'{fd}/Q{q}_stem.png', 4.5)
        if os.path.exists(f'{fd}/Q{q}_opt1.png'):
            for i in range(1, 5): d.add_paragraph(f'Figure {i}'); pic(f'{fd}/Q{q}_opt{i}.png', 1.4)
        if os.path.exists(f'{fd}/Q{q}_sol.png'): d.add_paragraph('Solution:'); pic(f'{fd}/Q{q}_sol.png', 4.5)      # the uploader puts the picture after "Solution:" into the solution
    d.save(f'{D}/out/{P}-figures.docx'); return [q - a + 1 for q in qs]

def build(mid):
    Q, M, SOL, PS = read(mid); D = f'{BASE}/mocks/{mid}'; os.makedirs(f'{D}/out', exist_ok=True)
    for f in os.listdir(f'{D}/out'): os.remove(f'{D}/out/{f}')
    QH = ['qNum', 'subject', 'chapterId', 'exam', 'year', 'text', 'option_A', 'option_B', 'option_C', 'option_D', 'correct', 'difficulty']; SH = ['qNum', 'explanation', 'trick', 'concept']
    for s0, a, b in parts(mid):
        P = prefix(mid, s0); qe, qh, se, sh = [], [], [], []
        for n in range(a, b + 1):
            d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; j = 'ABCD'.index(ans); oe, oh = opts(d, 'EN', s), opts(d, 'HI', s); k = n - a + 1
            def br(t):
                t = re.sub(r'\s*\|\|\s*', '[BR]', t)
                if n in PS: x, y, z = PS[n]; t = f'PASSAGE (Q{x - a + 1}–Q{y - a + 1}): {z}[BR][BR]{t}'
                return t
            qe.append([k, SUBJ[s], ch, EXAM, YEAR, br(d['EN']), *oe, ans, diff]); (xe, te) = solve(SOL[n], 0, d, s, oe[j]); se.append([k, xe, te, con])
            if s == 'E': qh.append(qe[-1]); sh.append(se[-1]); continue            # English: the HI rows are the EN rows
            qh.append([k, SUBJ[s], ch, EXAM, YEAR, br(d['HI']), *oh, ans, diff]); (xh, th) = solve(SOL[n], 1, d, s, oh[j]); sh.append([k, xh, th, con])
        for kname, h, rows in (('questions-EN', QH, qe), ('questions-HI', QH, qh), ('solutions-EN', SH, se), ('solutions-HI', SH, sh)):
            with open(f'{D}/out/{P}-{kname}.csv', 'w', encoding='utf-8-sig', newline='') as f: c = csv.writer(f); c.writerow(h); c.writerows(rows)
        print('written', P, len(qe), '| figures docx for Q', figdocx(D, P, title(mid, s0), a, b) or 'none')

if __name__ == '__main__': build(sys.argv[1])
