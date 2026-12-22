"""Shared by the kit scripts: the frame of a full mock and of a sectional set, and the reader of the real papers."""
import os, re, glob, json, collections
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); PYQ = os.path.abspath(f'{BASE}/../groupd2025')
SUBJ = {'M': 'Mathematics', 'R': 'General Intelligence & Reasoning', 'S': 'General Science', 'G': 'General Awareness & Current Affairs'}
SEC = {'M': 'maths', 'R': 'reasoning', 'S': 'science', 'G': 'gk'}                      # file-name word of a sectional test (the uploader reads it)
SECNAME = {'M': 'Mathematics', 'R': 'Reasoning', 'S': 'General Science', 'G': 'General Awareness'}
FULL = {'S': (1, 25), 'M': (26, 50), 'R': (51, 80), 'G': (81, 100)}                    # question numbers of a full mock: the section order of the real papers (the test page shows sections in question order)
SET = {'M': (1, 25), 'R': (26, 50), 'S': (51, 75), 'G': (76, 100)}                     # a sectional set: 4 tests of 25, cut here and renumbered 1-25
YEAR, EXAM = '2027', 'rrb-group-d'

def frame(mid):
    """'m007' -> (False, 7, FULL)   's03' -> (True, 3, SET)"""
    m = re.fullmatch(r'm(\d{3})|s(\d{2})', mid); assert m, 'use mNNN (full mock, m001-m100) or sNN (sectional set, s01-s25)'
    sec = m.group(2) is not None; num = int(m.group(2) or m.group(1)); assert 1 <= num <= (25 if sec else 100), 'number out of range'
    return sec, num, (SET if sec else FULL)
def letter(n, fr): return next(s for s, (a, b) in fr.items() if a <= n <= b)
def prefix(mid, s=None):
    sec, num, _ = frame(mid); return f'rrb-group-d-{YEAR}-sec-{SEC[s]}-mock-{num:02d}' if sec else f'rrb-group-d-{YEAR}-mock-{num:02d}'
def title(mid, s=None):
    sec, num, _ = frame(mid); return f'RRB Group D {YEAR} {SECNAME[s]} Sectional Mock Test {num}' if sec else f'RRB Group D {YEAR} Mock Test {num}'

def pyq_rows():
    """Every question of the converted August 2026 shifts: (set, qNum, section, chapterId, difficulty, concept, english stem)"""
    rows = []
    for d in sorted(glob.glob(f'{PYQ}/set*')):
        for f in sorted(glob.glob(f'{d}/src_*.txt')):
            for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f, encoding='utf-8').read(), re.S | re.M):
                b = m.group(2); me = [x.strip() for x in re.search(r'^META: (.*)$', b, re.M).group(1).split(';', 3)]
                rows.append((os.path.basename(d), int(m.group(1)), *me, re.search(r'^EN: (.*)$', b, re.M).group(1)))
    return rows
def plan(): return json.load(open(f'{KIT}/plan.json', encoding='utf-8'))
