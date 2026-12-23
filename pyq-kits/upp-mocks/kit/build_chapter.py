#!/usr/bin/env python3
"""Build the upload files of one chapter (all its tests) for batch-uploader-chapter.html.
usage: python3 kit/build_chapter.py KEY      (folder chapters/KEY, format in kit/CHAPTERS.md)
  -> chapters/KEY/out/up-police-KEY-test-NN-EN.csv, -HI.csv (and -figures.docx when the test has figures)
One CSV per test and language, 25 rows, with the uploader's columns; the solution HTML is the one of the mock kit."""
import sys; sys.dont_write_bytecode = True
import os, re, csv, importlib.util, shutil, subprocess, tempfile
KIT = os.path.dirname(os.path.abspath(__file__)); KEY = sys.argv[1]; D = os.path.abspath(f'{KIT}/../chapters/{KEY}')
def load(name):
    sp = importlib.util.spec_from_file_location(name, f'{D}/{name}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
meta = load('meta'); M = meta.M; N = 25 * meta.TESTS
EXAM, TYPE, LEVEL, TIER = 'up-police', 'chapterwise', 1, 'tier1'

def parse(path):
    Q = {}
    for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(path, encoding='utf-8').read(), re.S | re.M):
        d = {}
        for line in m.group(2).strip('\n').split('\n'):
            if not line.strip(): continue
            k, _, v = line.partition(': '); assert k in ('EN', 'HI', 'H', 'A', 'B', 'C', 'D', 'ANS'), (m.group(1), line[:50]); d[k] = v.strip()
        Q[int(m.group(1))] = d
    return Q
Q = {}
for f in sorted(os.listdir(D)):
    if re.fullmatch(r'src_[a-z]\.txt', f): Q.update(parse(f'{D}/{f}'))
assert sorted(Q) == list(range(1, N + 1)), ('questions', [n for n in range(1, N + 1) if n not in Q])
assert sorted(M) == list(range(1, N + 1)), 'meta.M'
SE, SH = {}, {}
for f in sorted(os.listdir(D)):
    if re.fullmatch(r'sol_en_[a-z]\.py', f): SE.update(load(f[:-3]).S)
    if re.fullmatch(r'sol_hi_[a-z]\.py', f): SH.update(load(f[:-3]).S)
HN = load('hindi_sol').H if os.path.exists(f'{D}/hindi_sol.py') else {}
for n, (ctx, notes, trick, near) in HN.items():      # General Hindi: one solution for both papers, one note per option (as in the mocks) + the nearest wrong option
    d = Q[n]; assert 'H' in d and n not in SE and n not in SH, n
    texts = [d[L] for L in 'ABCD']; assert sorted(texts) == sorted(notes) and near in texts and near != d[d['ANS']], (n, 'option notes')
    line = lambda L, t: '-> ' + ('निकटतम गलत विकल्प ' if t == near else 'विकल्प ') + (f'({L}) “{t}” — {notes[t]}' if len(t) <= 60 else f'({L}) — {notes[t]}')
    SE[n] = SH[n] = dict(raw=ctx + '\n' + '\n'.join(line(L, t) for L, t in zip('ABCD', texts)), trick=trick)
assert sorted(SE) == sorted(SH) == list(range(1, N + 1)), 'solutions'

def opts(d, lang):
    return [(d[L].split(' | ', 1)[0 if lang == 'EN' else 1] if ' | ' in d[L] else d[L]) for L in 'ABCD']
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def to_html(raw, letter, opt_text, lang):          # the same HTML as pyq-kits/upp2026/kit/build_shift.py
    out = []
    for line in raw.strip('\n').split('\n'):
        line = line.strip()
        if not line: continue
        if re.match(r'^(Step|चरण) \d+:', line): out.append(f'<div class="sol-step"><strong>{esc(line)}</strong></div>')
        elif line.startswith('-> '): out.append(f'<div class="sol-bullet"><span class="sol-bullet-mk">—</span><span>{esc(line[3:])}</span></div>')
        elif line.startswith('## '): out.append(f'<div class="sol-section">{esc(line[3:])}</div>')
        else: out.append(f'<div class="sol-line">{esc(line)}</div>')
    plain = re.sub(r'</?u>', '', opt_text); show = len(plain) <= 60 and '\\(' not in plain
    v = (f'Hence, option ({letter}) “{plain}” is the correct answer.' if show else f'Hence, option ({letter}) is the correct answer.') if lang == 'EN' else \
        (f'अतः विकल्प ({letter}) “{plain}” सही उत्तर है।' if show else f'अतः विकल्प ({letter}) सही उत्तर है।')
    out.append(f'<div class="sol-verdict"><span class="vmk">✓</span><span>{esc(v)}</span></div>')
    return ''.join(out)

COLS = ['qNum', 'type', 'exam', 'tier', 'subject', 'chapterId', 'level', 'testNum', 'language', 'text', 'option_A', 'option_B', 'option_C', 'option_D', 'correct', 'difficulty', 'explanation', 'trick', 'concept']
OUT = f'{D}/out'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
for t in range(1, meta.TESTS + 1):
    P = f'up-police-{KEY}-test-{t:02d}'; rows = {'EN': [], 'HI': []}; figs = {}
    for q in range(1, 26):
        n = 25 * (t - 1) + q; d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; assert ans in 'ABCD', n
        for lang in ('EN', 'HI'):
            if 'H' in d: text, op, sl = d['H'], opts(d, 'HI'), 'HI'          # General Hindi: Hindi on both papers
            else: text, op, sl = d[lang], opts(d, lang), lang
            S = SE if lang == 'EN' else SH
            rows[lang].append([q, TYPE, EXAM, TIER, meta.SUBJECT, meta.CHAPTER, LEVEL, t, lang.lower(), text, *op, ans, diff,
                               to_html(S[n]['raw'], ans, op['ABCD'.index(ans)], sl), S[n]['trick'], con])
        for kind in ('stem', 'opt1', 'opt2', 'opt3', 'opt4', 'sol'):
            f = f'{D}/fig/Q{n}_{kind}.png'
            if os.path.exists(f): figs[f'Q{q}_{kind}.png'] = f
    for lang in ('EN', 'HI'):
        with open(f'{OUT}/{P}-{lang}.csv', 'w', encoding='utf-8-sig', newline='') as fh:
            w = csv.writer(fh); w.writerow(COLS); w.writerows(rows[lang])
    if figs:      # the mock kit's figdocx.py, run on a folder that holds this test's figures under their test numbers
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(f'{tmp}/fig')
            for k, f in figs.items(): shutil.copy(f, f'{tmp}/fig/{k}')
            r = subprocess.run([sys.executable, '-B', f'{KIT}/figdocx.py', tmp, P, f'UP Police {KEY.replace("-", " ").title()} Test {t}'], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
            shutil.move(f'{tmp}/out/{P}-figures.docx', f'{OUT}/{P}-figures.docx')
    print('written', P, '| figure files', len(figs))
