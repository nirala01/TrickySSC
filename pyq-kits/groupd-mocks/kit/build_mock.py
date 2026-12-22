#!/usr/bin/env python3
"""Build the upload files of one RRB Group D full mock or one sectional set.
  python3 kit/build_mock.py m007   ->  mocks/m007/out/rrb-group-d-2027-mock-07-{questions,solutions}-{EN,HI}.csv + -figures.docx
  python3 kit/build_mock.py s03    ->  mocks/s03/out/rrb-group-d-2027-sec-{maths,reasoning,science,gk}-mock-03-...   (4 tests, each renumbered 1-25, each with its own docx)

Source files in mocks/<id> (format in README.md):
  src_*.txt  [Qn] / EN: / HI: (|| = new line in the stem) / A:-D: ("english | हिंदी", or one text for both) / ANS: / META: section;chapterId;difficulty;concept
             CA: YYYY-MM on every ga.current-affairs question (month of the event; not printed, used by checks.py and the log)
             section letter by question number - full mock (order of the real papers): S 1-25, M 26-50, R 51-80, G 81-100; sectional set: M 1-25, R 26-50, S 51-75, G 76-100
             a stem figure: EN and HI start with "[FIGURE-BASED] " and fig/Qn_stem.png exists; figure options are "(figure 1)" .. "(figure 4)" with fig/Qn_opt1..4.png
  sol_*.txt  [Qn] then lines "English ¦ हिंदी":  M / R: "S step title" + body lines (4 steps or more) + "T trick";  S / G: "- point" x3+, "F exam fact" x2+, "T trick"
Marks (+1, -1/3) and the time are set by the uploader, not in the CSVs."""
import sys; sys.dont_write_bytecode = True
import os, re, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
VALID = set(open(f'{KIT}/valid_chapters.txt').read().split())

def blocks(D, pat):
    out = {}
    for f in sorted(os.listdir(D)):
        if re.match(pat, f):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
                n = int(m.group(1)); assert n not in out, ('duplicate', f, n)
                out[n] = [l.strip() for l in m.group(2).split('\n') if l.strip()]
    return out

def read(mid):
    sec, num, fr = frame(mid); D = f'{BASE}/mocks/{mid}'; Q, M = {}, {}
    for n, ls in blocks(D, r'src_.*\.txt$').items():
        d = {}
        for l in ls:
            k, _, v = l.partition(': ')
            assert k in ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META', 'CA'), (n, l[:50])
            d[k] = d[k] + '||' + v.strip() if k in ('EN', 'HI') and k in d else v.strip()
        M[n] = tuple(x.strip() for x in d.pop('META').split(';', 3)); Q[n] = d
        assert 1 <= n <= 100 and len(M[n]) == 4 and M[n][0] == letter(n, fr), (n, 'section letter must be', letter(n, fr))
        assert M[n][1] in VALID, (n, 'chapterId', M[n][1]); assert M[n][2] in ('easy', 'moderate', 'hard'), (n, 'difficulty')
        assert M[n][1].split('.')[0] == {'M': 'quant', 'R': 'reason', 'S': 'ga', 'G': 'ga'}[M[n][0]], (n, 'chapter does not fit the section')
        assert d['ANS'] in tuple('ABCD'), (n, 'ANS'); assert 'EN' in d and 'HI' in d, (n, 'EN and HI')
        if 'CA' in d: assert re.fullmatch(r'20\d\d-(0[1-9]|1[0-2])', d['CA']), (n, 'CA: YYYY-MM')
    assert sorted(Q) == list(range(1, 101)), ('questions missing', [n for n in range(1, 101) if n not in Q])
    S = blocks(D, r'sol_.*\.txt$'); assert sorted(S) == list(range(1, 101)), ('solutions missing', [n for n in range(1, 101) if n not in S])
    return Q, M, S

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
    bullet = lambda t: f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(t)}</span></div>'
    for l in lines:
        if l.startswith('S '): step += 1; out.append(f'<div class="sol-step"><strong>{("Step", "चरण")[i]} {step}: {esc(side(l[2:], i))}</strong></div>')
        elif l.startswith('T '): assert not trick, 'two T lines'; trick = side(l[2:], i)
        elif l.startswith('- '): out.append(bullet(side(l[2:], i)))
        elif l.startswith('F '):
            if not fact: out.append(f'<div class="sol-section">{("Exam Facts", "परीक्षा तथ्य")[i]}</div>'); fact = True
            out.append(bullet(side(l[2:], i)))
        else: out.append(f'<div class="sol-line">{esc(side(l, i))}</div>')
    plain = re.sub(r'</?u>', '', opt); show = len(plain) <= 60 and '\\(' not in plain and not plain.startswith('(figure')
    v = (f'Hence, option ({ans}) “{plain}” is the correct answer.' if show else f'Hence, option ({ans}) is the correct answer.') if i == 0 else \
        (f'अतः विकल्प ({ans}) “{plain}” सही उत्तर है।' if show else f'अतः विकल्प ({ans}) सही उत्तर है।')
    out.append(f'<div class="sol-verdict"><span class="vmk">✓</span><span>{esc(v)}</span></div>')
    return ''.join(out), trick

def parts(mid):
    """the tests a source folder makes: [(section or None, first question, last question)]"""
    sec, num, fr = frame(mid); return [(s, *fr[s]) for s in 'MRSG'] if sec else [(None, 1, 100)]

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
    Q, M, SOL = read(mid); D = f'{BASE}/mocks/{mid}'; os.makedirs(f'{D}/out', exist_ok=True)
    for f in os.listdir(f'{D}/out'): os.remove(f'{D}/out/{f}')
    QH = ['qNum', 'subject', 'chapterId', 'exam', 'year', 'text', 'option_A', 'option_B', 'option_C', 'option_D', 'correct', 'difficulty']; SH = ['qNum', 'explanation', 'trick', 'concept']
    for s0, a, b in parts(mid):
        P = prefix(mid, s0); qe, qh, se, sh = [], [], [], []
        for n in range(a, b + 1):
            d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; j = 'ABCD'.index(ans); oe, oh = opts(d, 'EN'), opts(d, 'HI'); k = n - a + 1
            br = lambda t: t.replace('||', '[BR]')
            qe.append([k, SUBJ[s], ch, EXAM, YEAR, br(d['EN']), *oe, ans, diff]); qh.append([k, SUBJ[s], ch, EXAM, YEAR, br(d['HI']), *oh, ans, diff])
            (xe, te), (xh, th) = solve(SOL[n], 0, ans, oe[j]), solve(SOL[n], 1, ans, oh[j])
            se.append([k, xe, te, con]); sh.append([k, xh, th, con])
        for kname, h, rows in (('questions-EN', QH, qe), ('questions-HI', QH, qh), ('solutions-EN', SH, se), ('solutions-HI', SH, sh)):
            with open(f'{D}/out/{P}-{kname}.csv', 'w', encoding='utf-8-sig', newline='') as f: c = csv.writer(f); c.writerow(h); c.writerows(rows)
        print('written', P, len(qe), '| figures docx for Q', figdocx(D, P, title(mid, s0), a, b) or 'none')

if __name__ == '__main__': build(sys.argv[1])
