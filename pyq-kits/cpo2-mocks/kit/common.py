"""Shared by the kit scripts of SSC CPO Paper II: the frame of a full mock and of a sectional set, and the reader of the real SSC CPO papers."""
import os, re, glob, json
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); PYQ = os.path.abspath(f'{BASE}/../cpo2026'); PYQ25 = os.path.abspath(f'{BASE}/../cpo2025'); P1 = os.path.abspath(f'{BASE}/../cpo-mocks')
SUBJ = {'R': 'General Intelligence & Reasoning', 'G': 'General Knowledge & General Awareness', 'M': 'Quantitative Aptitude', 'E': 'English Comprehension'}
SEC = {'R': 'reasoning', 'G': 'gk', 'M': 'maths', 'E': 'english'}                      # file-name word of a sectional test (the uploader reads it)
SECNAME = {'R': 'Reasoning', 'G': 'General Awareness', 'M': 'Quantitative Aptitude', 'E': 'English'}
PRE = {'R': 'reason', 'G': 'ga', 'M': 'quant', 'E': 'eng'}
FR = {'R': (1, 20), 'G': (21, 40), 'M': (41, 60), 'E': (61, 160)}; TOT = 160            # the order of the real paper; a sectional set uses the same numbers and is cut into 4 tests (20, 20, 20, 100)
YEAR, EXAM = '2027', 'ssc-cpo'
NFULL, NSET = 30, 30

def frame(mid):
    """'p07' -> (False, 7)   'q03' -> (True, 3)   (p, q: the Paper I kit uses m and s, and both share one store)"""
    m = re.fullmatch(r'([pq])(\d{2})', mid); assert m, 'use pNN (full mock, p01-p30) or qNN (sectional set, q01-q30)'
    sec = m.group(1) == 'q'; num = int(m.group(2)); assert 1 <= num <= (NSET if sec else NFULL), 'number out of range'
    return sec, num
def letter(n): return next(s for s, (a, b) in FR.items() if a <= n <= b)
def prefix(mid, s=None):
    sec, num = frame(mid); return f'{EXAM}-{YEAR}-paper2-sec-{SEC[s]}-mock-{num:02d}' if sec else f'{EXAM}-{YEAR}-paper2-mock-{num:02d}'
def title(mid, s=None):
    sec, num = frame(mid); return f'SSC CPO {YEAR} Paper 2 {SECNAME[s]} Sectional Mock Test {num}' if sec else f'SSC CPO {YEAR} Paper 2 Mock Test {num}'
def paper_name(mid):
    sec, num = frame(mid); return f'SSC CPO {YEAR} Paper II ' + (f'Sectional Set {num}' if sec else f'Mock {num}')

# ---- question figures: reasoning chapters whose question is always a drawing ----
FIGCH = ['reason.figure-series', 'reason.figure-analogy', 'reason.paper-folding', 'reason.counting-figures', 'reason.dice', 'reason.figure-classification',
         'reason.embedded-figure', 'reason.mirror-image', 'reason.figure-completion', 'reason.venn-diagram']
# ---- units inside four broad chapters; a question of these chapters carries a line  UNIT: <name> ----
UNITS = {
 'reason.statement-conclusion': ['situation judgement', 'decision making', 'course of action', 'assumption', 'inference or conclusion', 'critical reasoning'],
 'reason.other': ['emotional intelligence', 'arithmetic reasoning', 'matching or conditions'],
 'ga.polity': ['constitution', 'BNS / BNSS'],
 'eng.para-jumbles': ['parts of a sentence', 'sentences of a paragraph']}
PASS = ('eng.reading-comprehension', 'eng.cloze-test')      # passages: always 5 questions in a row
def unit_of(ch, con):      # unit of a real question, read from its concept line
    c = con.lower()
    if ch == 'ga.polity': return 'BNS / BNSS' if re.search(r'\bbns', c) else 'constitution'
    if ch == 'reason.other':
        if re.search(r'emotional|inclusive|motivation', c): return 'emotional intelligence'
        return 'matching or conditions' if re.search(r'matching|conditions|columns|middle letter', c) else 'arithmetic reasoning'
    if ch == 'reason.statement-conclusion':
        for k, p in (('situation judgement', r'situation judg'), ('course of action', r'course of action'), ('assumption', r'assumption'), ('critical reasoning', r'critical'), ('decision making', r'decision|priority|applying a rule')):
            if re.search(p, c): return k
        return 'inference or conclusion'

def read_src(folder):
    """{qNum: {EN, HI, A-D, ANS, META, CA, UNIT}} of a folder with src_*.txt"""
    Q = {}
    for f in sorted(glob.glob(f'{folder}/src_*.txt')):
        for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f, encoding='utf-8').read(), re.S | re.M):
            d = {}
            for l in m.group(2).split('\n'):
                k, s, v = l.strip().partition(': ')
                if s and k in ('EN', 'HI', 'A', 'B', 'C', 'D', 'ANS', 'META', 'CA', 'UNIT'): d[k] = v.strip()
            Q[int(m.group(1))] = d
    return Q
def pyq_rows():
    """Every question of the 12 real papers of 2026: (set, qNum, section, chapterId, difficulty, concept, english stem, figure question?)"""
    rows = []
    for d in sorted(glob.glob(f'{PYQ}/set*')):
        for n, q in sorted(read_src(d).items()):
            me = [x.strip() for x in q['META'].split(';', 3)]
            rows.append((os.path.basename(d), n, *me, q['EN'], '[FIGURE-BASED]' in q['EN'] or q['A'].startswith('(figure')))
    return rows
def plan(): return json.load(open(f'{KIT}/plan.json', encoding='utf-8'))
def kind(t):      # form of a General Awareness question
    t = t.lower()
    if 'assertion' in t: return 'assertion-reason'
    if 'match' in t or 'pairs' in t: return 'match / pairs'
    if re.search(r'statement|consider the following|chronological', t): return 'statement-based'
    if re.search(r'\bnot\b|incorrect|except', t): return 'negative (NOT / incorrect)'
    return 'direct'
