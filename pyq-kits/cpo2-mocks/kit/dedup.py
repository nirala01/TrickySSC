#!/usr/bin/env python3
"""Strict dedup for the SSC CPO Paper II mocks: no question may repeat in any mock, any sectional test, the real papers or another exam (Ashish, 15 Dec 2026).

  python3 kit/dedup.py check p07        compare mocks/p07 (or q03) with everything below and with itself; a clean result writes mocks/p07/dedup.stamp
  python3 kit/dedup.py add p07          after a clean check: puts it into kit/index/p2-mocks.jsonl and into live_bank_added.txt (code r207; sectional set 3 = r303)
  python3 kit/dedup.py find "text" ...  nearest questions already used (use it while writing)
  python3 kit/dedup.py word "word" ...  every question that has this word in it (a GK fact, an idiom, a vocabulary word)

Same two comparisons as the Paper I kit (../cpo-mocks/kit/dedup.py), and the private files are the same ones, in ../cpo-mocks/kit/index/. Only p2-mocks.jsonl is extra (kit/index/ here).
  A. the UP Police kit's engine for Reasoning (not the drawings), General Awareness and Quant, against the repo's papers and chapter tests, the real CPO papers of 2026 and 2025,
     every Paper I and Paper II mock so far, and the RRB Group D, UP SI and UP Police mocks
  B. the gate that every TrickySSC paper must pass (crosscheck.py), all four sections, against all live mocks of the site, the papers added since, the real CPO papers and every CPO mock
Then: each passage against every CPO passage and against the other passages of the paper, and every question figure against every CPO figure.
NOT covered: the real Paper II papers (2025, 2026 sittings) are not converted, so their questions are not in the bank. Never reuse a sentence or word list you remember from them.

REPEAT / HARD -> write a new question, always.   LOOK -> write a new question, or the reason in mocks/<id>/dedup_ok.json {"<qNum>": "why it is a different question"}.
"""
import sys; sys.dont_write_bytecode = True
import os, re, json, gzip, glob, hashlib, subprocess, tempfile, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
IDX = f'{P1}/kit/index'; MINE = f'{KIT}/index/p2-mocks.jsonl'; MOCKS, OWN = f'{IDX}/mocks.jsonl', f'{IDX}/bank-cpo.jsonl.gz'      # MOCKS = Paper I mocks, MINE = Paper II mocks
EXT = ('groupd', 'upsi', 'upp', 'upp-old')
GATE = f'{IDX}/crosscheck.py'; REFS = ('live_bank.part1.txt', 'live_bank.part2.txt', 'live_bank_added.txt', 'cgl_live_fixes.txt', 'chsl_live_fixes.txt', 'other_exams_live_fixes.txt')
MOVED = ('m26', 'm27', 'm28')      # Paper I Mocks 26-28 were never uploaded: their questions go into Paper II Mocks 1-3 (Ashish, 27 Dec 2026), so they do not count as used. Once in pNN they count there.
def bank_added(to):      # live_bank_added.txt without the papers in MOVED (codes r26-r28); the real file stays as it is
    skip = {f'@r{int(m[1:])}' for m in MOVED}; keep = True; out = []
    for l in open(f'{IDX}/live_bank_added.txt', encoding='utf-8'):
        if l.startswith('@'): keep = l.strip() not in skip
        if keep: out.append(l)
    open(to, 'w', encoding='utf-8').writelines(out); return to
def engine():
    sp = importlib.util.spec_from_file_location('upp_dedup', os.path.abspath(f'{BASE}/../upp-mocks/kit/dedup.py')); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E); return E

# ---------- records ----------
def ink(path):
    """a figure as 24 x 24 cells of ink, cut to its drawing: 72 hex letters + proportions"""
    from PIL import Image
    im = Image.open(path).convert('L').point(lambda v: 255 if v < 200 else 0); bb = im.getbbox()
    if not bb: return ''
    im = im.crop(bb); w, h = im.size; g = im.resize((24, 24), Image.BOX); return ''.join('%02x' % (v >> 2 << 2) for v in g.tobytes()) + f'/{w / h:.2f}'
def far(a, b):
    """share of ink that differs, 0 = the same drawing"""
    (x, r), (y, q) = a.split('/'), b.split('/')
    if max(float(r), float(q)) > 1.15 * min(float(r), float(q)): return 1
    A = bytes.fromhex(x); B = bytes.fromhex(y); return sum(abs(i - j) for i, j in zip(A, B)) / max(1, sum(A) + sum(B))
def cells(t):
    """a letter table (word coding by row and column): its row and column numbers are the same in every such question, so they are left out"""
    c = re.split(r'\s*\|\|?\s*', t); return ' '.join(x for x in c if not re.fullmatch(r'\d{1,2}|Row', x)) if sum(bool(re.fullmatch('[A-Z]', x)) for x in c) >= 10 else t
def records(folder, tag, E):
    """all questions of a folder: the engine's fields + g (text for the gate), fs (figures), p (passage)"""
    R = E.src_records(folder, tag); Q = read_src(folder)
    for r in R:
        n = int(r['id'].split('Q')[-1]); q = Q[n]; s = r['ch'].split('.')[0]; one = lambda t: re.sub(r'\s*\|\|\s*', '[BR]', cells(t))
        r['t'] = E.clean(cells(q['EN']))
        if r['ch'].startswith('reason.classification'): r['t'] += ' ' + ' '.join(E.clean(q[L].split(' | ')[0]) for L in 'ABCD'); r['h'] = ''      # "find the odd one out": the choices are the question
        o = {L: (q[L].split(' | ')[0] if s != 'eng' else q[L]) for L in 'ABCD'}; h, sep, t = q['EN'].partition('||')
        text = f'{h}||{one(t)}' if sep and s in ('eng', 'reason') and re.search(r'\b(select|choose|identify|given|following|sentence|figure)\b', h, re.I) else one(q['EN'])
        name = next(SUBJ[k] for k in PRE if PRE[k] == s); r['g'] = dict(TEXT=text, **o, ANSWER=q['ANS'], SUBJECT=name)
        fs = [ink(p) for p in sorted(glob.glob(f'{folder}/fig/Q{n}_stem.png') + glob.glob(f'{folder}/fig/Q{n}_opt[1-4].png'))]
        if fs: r['fs'] = fs
    for f in glob.glob(f'{folder}/pass_*_*.txt'):
        a = int(re.search(r'pass_(\d+)_', f).group(1)); next(r for r in R if r['id'].endswith(f'Q{a}'))['p'] = open(f, encoding='utf-8').read()
    return R
def rows(path): return [json.loads(x) for x in (gzip.open(path, 'rt', encoding='utf-8') if path.endswith('.gz') else open(path, encoding='utf-8')) if x.strip()]
def need(path, what):
    if not os.path.exists(path): sys.exit(f'STOP: {os.path.relpath(path, BASE)} is missing, so {what} would not be checked. Save it from the private pages first (README.md, "Before writing").')
def own(): need(MOCKS, 'the Paper I mocks'); need(MINE, 'the earlier Paper II mocks'); return rows(OWN) + [r for r in rows(MOCKS) if r['id'].split(' ')[0] not in MOVED] + rows(MINE)
def everything(E):
    B = rows(E.BANK) + own()
    for x in EXT:
        need(f'{IDX}/ext/{x}.jsonl', f'the {x} mocks')
        for r in rows(f'{IDX}/ext/{x}.jsonl'): r['id'] = f'{x}/{r["id"]}'; B.append(r)
    return B

# ---------- check ----------
def gate_text(name, recs):
    out = [f'# TRICKYSSC QUESTIONS\nPAPER: {name}\n']
    for r in recs: out.append(f'[Q{r["id"].split("Q")[-1]}]\n' + '\n'.join(f'{k}: {v}' for k, v in r['g'].items()) + '\n')
    return '\n'.join(out) + '\n'
def pname(tag):
    if re.fullmatch(r'[pq]\d\d', tag): return paper_name(tag)
    return f'SSC CPO {YEAR} ' + ('Mock ' if tag[0] == 'm' else 'Sectional Set ') + str(int(tag[1:])) if re.fullmatch(r'[ms]\d\d', tag) else 'SSC CPO paper ' + tag
def gate(mid, R, ok, tmp):
    need(GATE, 'the live mocks of the other exams'); refs = []
    for f in REFS: need(f'{IDX}/{f}', 'the live mocks of the other exams'); refs.append(bank_added(f'{tmp}/live_bank_added.txt') if f == 'live_bank_added.txt' else f'{IDX}/{f}')
    paper = f'{tmp}/{mid}.txt'; open(paper, 'w', encoding='utf-8').write(gate_text(paper_name(mid), R)); by = {}
    for r in own():
        t = r['id'].split(' ')[0]
        if t != mid: by.setdefault(t, []).append(r)
    ref = f'{tmp}/cpo.txt'; open(ref, 'w', encoding='utf-8').write(''.join(gate_text(pname(t), v) for t, v in by.items()))
    a = [sys.executable, '-B', GATE, 'gate', paper, *refs, ref] + (['--read', ','.join('Q' + k for k in ok)] if ok else [])
    p = subprocess.run(a, capture_output=True, text=True); print(p.stdout.strip() + ('\n' + p.stderr.strip() if p.stderr.strip() else '')); return p.returncode == 0, paper
def passage_and_figures(mid, R, ok):
    old = [r for r in own() if not r['id'].startswith(mid + ' ')]; good = True
    sh = lambda t: {tuple(w[i:i + 5]) for w in [re.findall(r'[a-z]+', t.lower())] for i in range(len(w) - 4)}
    for r in R:
        if 'p' in r:
            for b in old + R:
                if 'p' in b and b is not r and len(sh(r['p']) & sh(b['p'])) >= 8: print('REPEAT passage of', r['id'], '<>', b['id']); good = False
    O = [(b['id'], f) for b in old for f in b.get('fs', []) if f]
    for i, r in enumerate(R):
        n = r['id'].split('Q')[-1]; hit = {x for x, f in O for g in r.get('fs', []) if g and far(g, f) < .06} | {q['id'] for q in R[:i] for f in q.get('fs', []) for g in r.get('fs', []) if f and g and far(g, f) < .06}
        if hit and n not in ok: print(f'LOOK figure Q{n}: nearly the same drawing as', ', '.join(sorted(hit)[:4]), '- draw another, or give the reason'); good = False
    return good
def digest(mid):
    h = hashlib.sha256()
    for f in sorted(glob.glob(f'{BASE}/mocks/{mid}/src_*.txt') + glob.glob(f'{BASE}/mocks/{mid}/pass_*.txt') + glob.glob(f'{BASE}/mocks/{mid}/fig/Q*_stem.png') + glob.glob(f'{BASE}/mocks/{mid}/fig/Q*_opt*.png')): h.update(open(f, 'rb').read())
    return h.hexdigest()
def stamp_ok(mid):
    p = f'{BASE}/mocks/{mid}/dedup.stamp'; return os.path.exists(p) and open(p).read().strip() == digest(mid)
def check(mid):
    frame(mid); D = f'{BASE}/mocks/{mid}'; E = engine(); R = records(D, mid, E); assert len(R) == TOT, (len(R), f'questions read, {TOT} wanted'); ok = {}; st = f'{D}/dedup.stamp'
    if os.path.exists(st): os.remove(st)
    if os.path.exists(f'{D}/dedup_ok.json'): ok = json.load(open(f'{D}/dedup_ok.json', encoding='utf-8'))
    E.BASE, E.load = BASE, lambda: everything(E); E.src_records = lambda d, t: [r for r in R if not r['ch'].startswith('eng.') and not (r.get('f') and r['ch'].startswith('reason.'))]
    print('=== A. papers, chapter tests, police and railway mocks'); a = E.check(mid)
    with tempfile.TemporaryDirectory() as tmp: print('\n=== B. all live mocks of the site'); b, _ = gate(mid, R, ok, tmp)
    print('\n=== C. passage and figures'); c = passage_and_figures(mid, R, ok); print('ok' if c else '')
    if a and b and c: open(st, 'w').write(digest(mid)); print(f'\nDEDUP CLEAN: {mid} (stamp written)'); return True
    print(f'\nDEDUP NOT CLEAN: {mid}'); return False
def add(mid):
    if not check(mid): sys.exit('not added: clear the repeats first')
    E = engine(); R = records(f'{BASE}/mocks/{mid}', mid, E); old = [x for x in open(MINE, encoding='utf-8') if x.strip() and not json.loads(x)['id'].startswith(mid + ' ')]
    open(MINE, 'w', encoding='utf-8').writelines(old + [json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in R]); print('added', mid, len(R), '| Paper II questions in the index:', len(old) + len(R))
    sec, num = frame(mid)
    with tempfile.TemporaryDirectory() as tmp:
        g, paper = gate(mid, R, json.load(open(f'{BASE}/mocks/{mid}/dedup_ok.json', encoding='utf-8')) if os.path.exists(f'{BASE}/mocks/{mid}/dedup_ok.json') else {}, tmp)
        p = subprocess.run([sys.executable, '-B', GATE, 'addbank', paper, f'r{200 + num + 100 * sec}', f'{IDX}/live_bank_added.txt'], capture_output=True, text=True); print(p.stdout.strip().split('\n')[-1], p.stderr.strip())
def show(b): return f'{b["id"]}: {b["t"][:160]} => {(b["a"] or " / ".join(b["o"]))[:80]}'
def live():      # the live bank as plain records, for find / word
    m = importlib.util.spec_from_file_location('cc', GATE); cc = importlib.util.module_from_spec(m); m.loader.exec_module(cc)
    with tempfile.TemporaryDirectory() as tmp:
        return [dict(id=u['ref'].replace('|', ' '), t=u['raw'], h='', o=[], a=' '.join(u['ans'] or [])) for u in cc.reference_units([f'{IDX}/{REFS[0]}', f'{IDX}/{REFS[1]}', bank_added(f'{tmp}/live_bank_added.txt')], '')]
if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'check': sys.exit(0 if check(a[0]) else 1)
    elif cmd == 'add': add(a[0])
    elif cmd in ('find', 'word'):
        E = engine(); need(GATE, 'the live mocks'); B = everything(E) + live()
        if cmd == 'find':
            I = E.Index(B)
            for q in a:
                print('##', q); [print(f'  {sim:.2f} {show(B[i])}') for sim, i in I.near(dict(t=q, h=q), 8)]
        else:
            f = lambda t: E.fold((t or '').lower())
            for w in a:
                rx = re.compile(r'(?<![a-z])' + re.escape(f(w)) + r'(?![a-z])'); hit = [b for b in B if rx.search(f(' '.join([b['t'], b['h'], b['a'], *b['o']])))]; print(f'## {w}: {len(hit)}'); [print('  ', show(b)) for b in hit[:12]]
    else: print(__doc__)
