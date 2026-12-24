#!/usr/bin/env python3
"""Fails (exit 1) if a built chapter breaks kit/CHAPTERS.md.   usage: python3 kit/chapter_checks.py KEY"""
import sys; sys.dont_write_bytecode = True
import os, re, csv, importlib.util, zipfile
from collections import Counter
KIT = os.path.dirname(os.path.abspath(__file__)); KEY = sys.argv[1]; D = os.path.abspath(f'{KIT}/../chapters/{KEY}')
sp = importlib.util.spec_from_file_location('meta', f'{D}/meta.py'); meta = importlib.util.module_from_spec(sp); sp.loader.exec_module(meta); M = meta.M
err = []; bad = lambda *a: err.append(' '.join(map(str, a)))
T = meta.TESTS; VALID = {x.strip() for x in open(f'{KIT}/valid_chapters.txt') if x.strip()}
if meta.CHAPTER not in VALID: bad('chapterId', meta.CHAPTER, 'is not in kit/valid_chapters.txt')
if meta.SUBJECT not in ('reasoning', 'gk', 'quant', 'english', 'hindi'): bad('subject', meta.SUBJECT)
if T not in (4, 6, 10): bad('tests', T, '(4, 6 or 10 wanted)')
LV = {4: {4: (15, 8, 2)}, 6: {5: (15, 8, 2), 6: (14, 9, 2)}, 10: {7: (15, 8, 2), 8: (15, 8, 2), 9: (14, 9, 2), 10: (14, 9, 2)}}[T] if T in (4, 6, 10) else {}
dev = re.compile(r'[\u0900-\u097F]'); allkey = ''
GAP = Counter((n - 1) // 25 + 1 for n in getattr(meta, 'NOTES_GAP', {}))
for t in range(1, T + 1):
    P = f'{D}/out/up-police-{KEY}-test-{t:02d}'
    try: en, hi = [list(csv.DictReader(open(f'{P}-{l}.csv', encoding='utf-8-sig'))) for l in ('EN', 'HI')]
    except FileNotFoundError: bad('test', t, 'CSV missing'); continue
    for rows, l in ((en, 'EN'), (hi, 'HI')):
        if [int(r['qNum']) for r in rows] != list(range(1, 26)): bad(t, l, 'is not Q1-25')
        for r in rows:
            if (r['type'], r['exam'], r['level'], r['testNum'], r['chapterId'], r['subject'], r['language']) != ('chapterwise', 'up-police', '1', str(t), meta.CHAPTER, meta.SUBJECT, l.lower()): bad(t, l, r['qNum'], 'row fields')
    key = ''.join(r['correct'] for r in en); allkey += key
    c = Counter(key)
    if sorted(c.values()) != [6, 6, 6, 7] or set(c) != set('ABCD'): bad('test', t, 'answer letters', dict(c), '(6/6/6/7 wanted)')
    want = LV.get(t, (18, 6, 1)); d = Counter(r['difficulty'] for r in en)
    if (d['easy'], d['moderate'], d['hard']) != want: bad('test', t, 'level', dict(d), 'wanted', want)
    if GAP[t] > 5: bad('test', t, GAP[t], 'questions outside the notes (at most 5 of 25)')
    figq = []
    for a, b in zip(en, hi):
        q = int(a['qNum']); n = 25 * (t - 1) + q; s = M[n][0]; tag = f'T{t} Q{q}'
        if a['correct'] != b['correct'] or a['correct'] not in 'ABCD': bad(tag, 'key')
        for r, l in ((a, 'EN'), (b, 'HI')):
            o = [r['option_' + L] for L in 'ABCD']
            if len(set(o)) < 4 or any(not x.strip() for x in o) or not r['text'].strip(): bad(tag, l, 'options / text')
            if re.search(r'\bQ\.?\s?\d+|question (?:no\.?|number) ?\d+|प्रश्न (?:सं\.?|संख्या) ?\d+', r['text']): bad(tag, l, 'points to another question')
            e = r['explanation']; raw = e + r['trick']
            if f"({r['correct']})" not in e.split('sol-verdict')[-1]: bad(tag, l, 'verdict letter')
            if not r['trick'].strip() or not r['concept'].strip(): bad(tag, l, 'trick / concept')
            if raw.count('\\(') != raw.count('\\)') or '\t' in raw or re.search(r'\bRs\.?\s?\d', raw): bad(tag, l, 'katex / tab / Rs')
            if any(v.count('$') > 1 for v in r.values()): bad(tag, l, 'two $ signs in one field')
            if s in 'NR' and e.count('sol-step') < 4: bad(tag, l, 'steps', e.count('sol-step'))
            if s == 'G' and e.count('sol-bullet"') < 5: bad(tag, l, 'GK points', e.count('sol-bullet"'))
            if s == 'H' and (e.count('sol-bullet"') < 5 or not r['trick'].startswith('याद रखें')): bad(tag, l, 'Hindi notes / याद रखें')
            if ('Nearest wrong option' if l == 'EN' and s != 'H' else 'निकटतम गलत विकल्प') not in e: bad(tag, l, 'no line on the nearest wrong option')
        if s == 'H' and any(a[k] != b[k] for k in ('text', 'option_A', 'option_B', 'option_C', 'option_D', 'explanation')): bad(tag, 'General Hindi must be the same on both papers')
        if s == 'H' and 'नियम' not in b['explanation']: bad(tag, 'the grammar rule is not named')
        if not dev.search(b['text']): bad(tag, 'question has no Hindi')
        if s != 'H' and dev.search(a['text'] + ''.join(a['option_' + L] for L in 'ABCD') + a['explanation'] + a['trick']): bad(tag, 'Hindi inside the English question or solution')
        if s == 'G':
            for L in 'ABCD':
                if re.search(r'[A-Za-z]{4,}', b['option_' + L]) and not dev.search(b['option_' + L]) and not re.fullmatch(r'[A-Z0-9 .&()/-]+', b['option_' + L]): bad(tag, 'option', L, 'has no Hindi')
            if n not in getattr(meta, 'SRC', {}): bad(tag, 'no source for the fact (meta.SRC)')
            if M[n][1].startswith('law.'):      # law chapters (SI): the section is named in both solutions, and an old IPC / CrPC section never stands without the new law
                for r, l, sec, new in ((a, 'EN', 'Section', r'BNS|BNSS|BSA|Bharatiya|Act'), (b, 'HI', 'धारा', r'BNS|BNSS|BSA|भारतीय|अधिनियम')):
                    e = r['explanation'] + r['concept']
                    if M[n][1] == 'law.constitution':      # Constitution chapters: an Article, Part, Schedule or Amendment is named in place of a section
                        if not re.search(r'Article|Part [IVX]|Schedule|Amendment' if l == 'EN' else r'अनुच्छेद|भाग [IVX]|अनुसूची|संशोधन', r['explanation']): bad(tag, l, 'law: no Article, Part, Schedule or Amendment named in the solution')
                    elif M[n][1] == 'law.human-rights' and not re.search('Protection of Human Rights Act' if l == 'EN' else 'मानव अधिकार संरक्षण अधिनियम', r['text']):      # UN texts and history have no section: the Article, Covenant, Convention, Declaration, Charter, Rules or the UN body is named instead
                        if not re.search(r'Section|Article|Covenant|Convention|Declaration|Charter|Rules|Protocol|Assembly|Council|Bill of Rights' if l == 'EN' else r'धारा|अनुच्छेद|प्रसंविदा|अभिसमय|घोषणा|चार्टर|नियम|प्रोटोकॉल|महासभा|परिषद|अधिकार पत्र', e + r['text']): bad(tag, l, 'law: no section and no UN text or body named in the solution')
                    elif M[n][1] == 'law.police-acts' and not re.search(r'\bAct\b' if l == 'EN' else 'अधिनियम', r['text']): pass      # police history, committees, cases, ranks and forces have no section; when the question names an Act, the section must be named (next line)
                    elif sec not in e and sec + 's' not in e and 'Chapter' not in e and 'अध्याय' not in e: bad(tag, l, 'law: no section named in the solution')
                    if re.search(r'IPC|CrPC', r['text'] + e) and not re.search(new, r['text'] + e): bad(tag, l, 'law: old section without the new one')
        if '[FIGURE-BASED]' in a['text']: figq.append(q)
    if figq:
        dx = f'{P}-figures.docx'
        if not os.path.exists(dx): bad('test', t, 'figures docx missing')
        else:
            x = zipfile.ZipFile(dx).read('word/document.xml').decode('utf-8')
            got = {int(v) for v in re.findall(r'<w:t[^>]*>Q\.(\d+)</w:t>', x)}
            if set(figq) - got: bad('test', t, 'docx has no figure for Q', sorted(set(figq) - got))
            if meta.CHAPTER == 'reason.counting-figures':
                sols = len(re.findall(r'>Solution:<', x)); want_s = sum(1 for q in figq if os.path.exists(f'{D}/fig/Q{25 * (t - 1) + q}_sol.png'))
                if sols != want_s: bad('test', t, 'solution figures', sols, 'in docx,', want_s, 'drawn')
if re.search(r'(.)\1\1\1', allkey): bad('the same answer four times in a row')
print(KEY, '| tests', T, '| answers', dict(sorted(Counter(allkey).items())), '| notes gaps', sum(GAP.values()))
print('ERRORS:' if err else 'checks: none failed'); [print('  -', e) for e in err]; sys.exit(1 if err else 0)
