#!/usr/bin/env python3
"""Strict dedup for the UP Police Constable mocks.

  python3 kit/dedup.py index            rebuild kit/index/bank.jsonl.gz from the question banks in the repo
  (mNN = full mock, sNN = sectional set: both go through the same index)
  python3 kit/dedup.py check mNN        compare mocks/mNN with the bank, with every mock already added, and with itself
  python3 kit/dedup.py add mNN          (only after a clean check) put mocks/mNN into kit/index/mocks.jsonl
  python3 kit/dedup.py check ch-KEY     the same for a chapter-test folder chapters/KEY (all its tests together); inside a chapter a LOOK
                                        pair is listed as "Qa/Qb" and needs a reason under that key in dedup_ok.json
  python3 kit/dedup.py find "text"      nearest questions in the bank to a piece of text (use it while writing)

Two levels:
  REPEAT  same text, same numbers asked the same way, same source word / series, or same fact with the same answer
          -> the question MUST be replaced (exit code 1)
  LOOK    close enough to need a human look -> replace it, or write the reason in mocks/mNN/dedup_ok.json
          {"<qNum>": "why it is a different question"}; a LOOK without a reason also fails
"""
import sys; sys.dont_write_bytecode = True
import os, re, json, gzip, glob, html, subprocess, ast, math, importlib.util
from collections import Counter, defaultdict
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); REPO = os.path.abspath(f'{BASE}/../..')
BANK, MOCKS = f'{KIT}/index/bank.jsonl.gz', f'{KIT}/index/mocks.jsonl'
SIMOCKS = f'{KIT}/index/si-mocks.jsonl'      # the UP SI mocks (private page "UPSI mock store"), read too when present
def folder(mid):      # ch-<key> = a chapter-test folder (chapters/<key>), else a mock or sectional set (mocks/<mid>)
    return f'{BASE}/chapters/{mid[3:]}' if mid.startswith('ch-') else f'{BASE}/mocks/{mid}'

# ---------- reading ----------
def clean(t):
    t = html.unescape(t or '')
    t = re.sub(r'<[^>]+>', ' ', t).replace('[BR]', ' ').replace('||', ' ').replace('[FIGURE-BASED]', ' ')
    t = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r' \1/\2 ', t)
    t = re.sub(r'\\(times|div|text|left|right|dfrac|frac|sqrt|pi|circ|quad|,|;|\(|\))', ' ', t).replace('{', ' ').replace('}', ' ').replace('\\', ' ')
    return re.sub(r'\s+', ' ', t).strip()

def parse_src(path):
    Q = {}
    for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(path, encoding='utf-8').read(), re.S | re.M):
        d = {}
        for line in m.group(2).strip('\n').split('\n'):
            k, s, v = line.partition(': ')
            if s and k in ('EN', 'HI', 'H', 'A', 'B', 'C', 'D', 'ANS', 'META'): d[k] = v.strip()
        Q[int(m.group(1))] = d
    return Q

def src_records(folder, tag):
    Q, M = {}, {}
    for f in sorted(glob.glob(f'{folder}/src_*.txt')): Q.update(parse_src(f))
    mp = f'{folder}/meta.py'
    if os.path.exists(mp):
        sp = importlib.util.spec_from_file_location('m' + re.sub(r'\W', '_', tag), mp); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); M = m.M
    out = []
    for n, d in sorted(Q.items()):
        ops = [d.get(L, '') for L in 'ABCD']; ans = d.get('ANS', '')
        ch = M[n][1] if n in M else (d.get('META', ';').split(';')[1].strip() if ';' in d.get('META', '') else '')
        t = d.get('H') or d.get('EN', ''); hi = '' if 'H' in d else d.get('HI', '')
        if 'H' in d and '@PASSAGE' in t: t = t.split('||')[-1]
        a = ops['ABCD'.index(ans)] if ans in ('A', 'B', 'C', 'D') else ''
        out.append(dict(id=f'{tag} Q{n}', ch=ch, t=clean(t), h=clean(hi), o=[clean(x) for x in ops], a=clean(a), **({'f': 1} if '[FIGURE-BASED]' in t else {})))
    return out

def build_index():
    R = []; P = f'{REPO}/pyq-kits'; count = Counter()
    def add(rs, key):
        R.extend(r for r in rs if len(r['t']) > 8); count[key] += len(rs)
    for d in sorted(glob.glob(f'{P}/upp2026/s*')): add(src_records(d, 'UPP2026/' + os.path.basename(d)), 'UPP 2026')
    for d in sorted(glob.glob(f'{P}/upp2024/s*')): add(src_records(d, 'UPP2024/' + os.path.basename(d)), 'UPP 2024')
    for d in sorted(glob.glob(f'{P}/upp2024/older-2018-2019/o*')): add(src_records(d, 'UPP2018-19/' + os.path.basename(d)), 'UPP 2018-19')
    for d in sorted(glob.glob(f'{P}/upsi/20*/s*')): add(src_records(d, 'UPSI' + '/'.join(d.split('/')[-2:])), 'UP SI')
    for f in sorted(glob.glob(f'{P}/mts2025/example-*/data.py')):     # T = {n: (text, [options])} and the answers
        tag = 'MTS2025/' + f.split('/')[-2][8:]
        try:
            sp = importlib.util.spec_from_file_location('mts_' + re.sub(r'\W', '_', tag), f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); T = m.T
        except Exception as e: print('skip', f, e); continue
        add([dict(id=f'{tag} Q{n}', ch='', t=clean(str(v[0])), h='', o=[clean(str(x)) for x in (v[1] if isinstance(v[1], (list, tuple)) else [])], a='') for n, v in T.items() if isinstance(v, (list, tuple)) and len(v) > 1], 'SSC MTS 2025')
    for f in sorted(glob.glob(f'{REPO}/mock-cache/gd/*_en.json')):
        add([dict(id=f'GDmock/{os.path.basename(f)[4:6]} Q{q["q"]}', ch='', t=clean(q['t']), h='', o=[clean(x) for x in q['o']], a='') for q in json.load(open(f, encoding='utf-8'))], 'SSC GD mocks')
    for f in sorted(glob.glob(f'{REPO}/mock-cache/gd/*_hi.json')):    # Part D of the Hindi paper = Hindi questions
        add([dict(id=f'GDmock/{os.path.basename(f)[4:6]}hi Q{q["q"]}', ch='', t=clean(q['t']), h='', o=[clean(x) for x in q['o']], a='') for q in json.load(open(f, encoding='utf-8')) if q['q'] > 60], 'SSC GD mocks')
    for f in sorted(glob.glob(f'{REPO}/mock-cache/chapter-tests/*.json')):   # maths and reasoning chapter tests (also shown in the UP Police courses)
        c = os.path.basename(f)[:-5]
        add([dict(id=f'CW {c} L{q["l"]} T{q["t"]} Q{q["q"]}', ch=c, t=clean(q['x']), h='', o=[clean(x) for x in q['o']], a='') for q in json.load(open(f, encoding='utf-8'))], 'Chapter tests (maths, reasoning)')
    for f in sorted(glob.glob(f'{REPO}/pyq/ssc-*.html')):          # UP Police pages there are already read from their src files
        s = open(f, encoding='utf-8').read(); tag = os.path.basename(f)[:-5]; rs = []
        for art in re.findall(r'<article class="pyq-q">(.*?)</article>', s, re.S):
            n = re.search(r'Q(\d+)', art); v = {}
            for L in ('en', 'hi'):
                m = re.search(rf'<div class="L {L}">(.*?)(?=<div class="L |\Z)', art, re.S)
                if m:
                    b = m.group(1); v[L] = clean(re.sub(r'<ol.*?</ol>', ' ', b, flags=re.S)); v[L + 'o'] = [clean(x) for x in re.findall(r'<li[^>]*>(.*?)</li>', b, re.S)]
            rs.append(dict(id=f'{tag} Q{n.group(1) if n else "?"}', ch='', t=v.get('en', '') or v.get('hi', ''), h=v.get('hi', ''), o=v.get('eno') or v.get('hio') or [], a=''))
        add(rs, 'SSC CGL papers (pyq/)')
    for f in sorted(glob.glob(f'{REPO}/*-questions.html')):           # solved examples on the chapter pages
        s = open(f, encoding='utf-8').read()
        add([dict(id=f'{os.path.basename(f)[:-5]} ex{i+1}', ch='', t=clean(re.sub(r'^\s*<b>Q\d+\.?</b>', '', x)), h='', o=[], a='') for i, x in enumerate(re.findall(r'<div class="q">(.*?)</div>', s, re.S))], 'chapter-page examples')
    for f in sorted(glob.glob(f'{P}/ntpc-*-src/*.pdf')):
        try: t = subprocess.run(['pdftotext', f, '-'], capture_output=True, text=True, timeout=120).stdout
        except Exception as e: print('skip', f, e); continue
        rs = []
        for i, b in enumerate(re.split(r'\nQ\.\d+\s*\n', t)[1:]):
            b = re.sub(r'^\s*Ans\s*\n', '', b); b = b.split('Question ID')[0]
            p = re.split(r'\n\s*[1-4]\.\s', b); rs.append(dict(id=f'{os.path.basename(f)[:-4]} #{i+1}', ch='', t=clean(p[0]), h='', o=[clean(x)[:120] for x in p[1:5]], a=''))
        add(rs, 'RRB NTPC papers (PDF)')
    os.makedirs(f'{KIT}/index', exist_ok=True)
    with gzip.GzipFile(BANK, 'wb', mtime=0) as g:
        for r in R: g.write((json.dumps(r, ensure_ascii=False) + '\n').encode('utf-8'))
    print('bank:', len(R), 'questions'); [print('  ', k, v) for k, v in count.items()]

# ---------- comparing ----------
STOP = set('''the a an of in is are was were to and or for on by with from at as it its be that this which what who whom when where how many much following
given find value if then will would than has have had he she they his her their each all one two most correct option select choose identify statement statements
word words number numbers letter letters series question answer below using same not any into out only after before between also been can does do did
है हैं का के की को में से पर और या ने यह वह इस उस जो तो ही भी एक किस कौन क्या कौन-सा कौन-सी कौन-से कौन सा सी से निम्नलिखित निम्न दिए गए गई गया शब्द वाक्य सही चयन कीजिए करें ज्ञात
लिए होता होती होते था थी थे किया जाता इनमें विकल्प रहा रही कितने कितनी कब कहाँ कि हो अर्थ नहीं'''.replace('\u0901', '\u0902').replace('\u093c', '').split())
def fold(t): return t.replace('\u0901', '\u0902').replace('\u093c', '')      # झाँसी / झांसी, पढ़ / पढ are one spelling
def toks(t): return [w for w in re.findall(r"[a-z]+|[\u0900-\u097F]+|\d+(?:\.\d+)?", fold(t.lower()).replace(',', '')) if w not in STOP]
def nums(t): return sorted(re.findall(r'\d+(?:\.\d+)?', re.sub(r'(?<=\d),(?=\d)', '', t)))
def norm(t): return re.sub(r'[\W_]+', '', fold(t.lower()))
def caps(t): return {w for w in re.findall(r'\b[A-Z]{4,}\b', t)} - {'NOTE', 'STATEMENTS', 'CANNOT', 'ONLY', 'CORRECT', 'NEITHER', 'EITHER', 'BOTH'}
def lists(t):
    """number / letter series inside a question: longest comma run"""
    r = max(re.findall(r'(?:[^\s,]{1,12},\s*){3,}[^\s,]{1,12}', t), key=len, default=''); return norm(r)

def load():
    B = [json.loads(x) for x in gzip.open(BANK, 'rt', encoding='utf-8')]
    if not os.path.exists(MOCKS): sys.exit('STOP: kit/index/mocks.jsonl is missing, so the earlier mocks would not be checked. Save it from the private page "UPP mock store" first (kit/README.md).')
    B += [json.loads(x) for x in open(MOCKS, encoding='utf-8') if x.strip()]
    if os.path.exists(SIMOCKS): B += [json.loads(x) for x in open(SIMOCKS, encoding='utf-8') if x.strip()]
    elif any(a.startswith('ch-') for a in sys.argv): sys.exit('STOP: kit/index/si-mocks.jsonl is missing (mocks.jsonl of the private page "UPSI mock store"); chapter tests are shared with SI, so they are checked against the SI mocks too.')
    for f in sorted(glob.glob(f'{KIT}/index/ext/*.jsonl')):   # other private stores (Group D, Station Master ...), read when present
        tag = os.path.basename(f)[:-6]
        for x in open(f, encoding='utf-8'):
            if x.strip(): r = json.loads(x); r['id'] = f'{tag}/{r["id"]}'; B.append(r)
    return B

class Index:
    def __init__(s, B):
        s.B = B; s.T = []; df = Counter(); s.inv = defaultdict(list)
        for r in B:
            e, h = set(toks(r['t'])), set(toks(r['h'])); s.T.append((e, h)); df.update(e | h)
        s.N = len(B); s.idf = lambda w: math.log((s.N + 1) / (df[w] + 1)) + .2
        s.len = [(sum(s.idf(w) ** 2 for w in e) ** .5 or 1, sum(s.idf(w) ** 2 for w in h) ** .5 or 1) for e, h in s.T]
        for i, (e, h) in enumerate(s.T):
            for w in e | h:
                if df[w] < s.N * .06: s.inv[w].append(i)
    def near(s, r, k=12):
        e, h = set(toks(r['t'])), set(toks(r['h'])); le = sum(s.idf(w) ** 2 for w in e) ** .5 or 1; lh = sum(s.idf(w) ** 2 for w in h) ** .5 or 1
        C = Counter(i for w in e | h for i in s.inv.get(w, ())); out = []
        for i in C:
            E, H = s.T[i]; a = sum(s.idf(w) ** 2 for w in e & E) / le / s.len[i][0]; b = sum(s.idf(w) ** 2 for w in h & H) / lh / s.len[i][1] if h and H else 0
            out.append((max(a, b), i))
        out.sort(reverse=True); return out[:k]

def verdict(r, b, sim):
    """-> ('REPEAT'|'LOOK', reason) or None"""
    if r.get('f') and r['ch'] == 'reason.counting-figures': return None      # the words of a counting question are the same in every paper: the figure is the question, compared by the chapter's own figure check
    if norm(r['t']) == norm(b['t']) or (r['h'] and norm(r['h']) == norm(b['h'])):
        if sorted(map(norm, r['o'])) == sorted(map(norm, b['o'])) or len(norm(r['t'])) > 30: return 'REPEAT', 'same text'
    ch = r['ch']; nr, nb = nums(r['t']), nums(b['t'])
    L, Lb = lists(r['t']), lists(b['t'])
    if len(L) > 9 and L == Lb: return 'REPEAT', 'same series / list'
    if ch == 'reason.direction-distance':      # the angles are dropped just below, so the turns themselves are compared here
        tr, tb = [re.findall(r'(\d+)° (clockwise|anticlockwise)', x['t']) for x in (r, b)]
        if len(tr) >= 2 and tr == tb: return 'REPEAT', 'same turns in the same order'
    if ch == 'reason.direction-distance': nr, nb = [[x for x in v if x not in ('45', '90', '135', '180', '360')] for v in (nr, nb)]      # turn angles are in every such question
    if ch == 'reason.word-formation': nr, nb = [], []                                        # 1. 2. 3. only number the words
    c = caps(r['t']) & caps(b['t'])
    if c and ch in ('reason.word-formation', 'reason.coding-decoding', 'reason.other') and sim > .3: return 'REPEAT', f'same source word {sorted(c)}'
    if ch.startswith('quant') or ch.startswith('reason'):
        same = sum((Counter(nr) & Counter(nb)).values())
        if len(nr) >= 2 and nr == nb and sim > .35: return 'REPEAT', 'same numbers, same kind of question'
        if len(nr) >= 3 and same >= len(nr) - 1 and len(nb) <= len(nr) + 1 and sim > .55: return 'LOOK', 'almost the same numbers'
        if sim > .86 and not (r.get('f') and ch == 'reason.counting-figures'): return 'LOOK', 'almost the same wording'      # a counting question's words are the same in every paper: the figure is the question (compared by chapters/counting-figures, never two alike)
        return None
    # GK and Hindi: the fact is the question
    parts = lambda x: {p for p in map(norm, x.split(' | ')) if p}                          # "Article 40 | अनुच्छेद 40" must also match a bank that has one language only
    so = [1 for x in r['o'] if parts(x) & {p for y in b['o'] for p in parts(y)}]
    ar, ab = parts(r['a']), parts(b['a']); ob = {p for y in b['o'] for p in parts(y)}
    has = bool(ar) and (bool(ar & ab) or (not b['a'] and (bool(ar & ob) or any(len(p) > 4 and p in q for p in ar for q in ob))))
    if has and sim > .62: return 'REPEAT', 'same fact, same answer'
    if sim > .80 or (has and sim > .40) or (len(so) >= 3 and sim > .35): return 'LOOK', 'close: ' + ('same answer' if has else 'same wording')
    return None

def check(mid, quiet=False):
    D = folder(mid); R = src_records(D, mid); ok = {}; CH = mid.startswith('ch-')
    if os.path.exists(f'{D}/dedup_ok.json'): ok = json.load(open(f'{D}/dedup_ok.json', encoding='utf-8'))
    B = [b for b in load() if not b['id'].startswith(mid + ' ')]; I = Index(B); bad = []; look = []
    for r in R:
        n = r['id'].split('Q')[-1]; hit = None
        for sim, i in I.near(r, 120):
            v = verdict(r, B[i], sim)
            if v and (hit is None or (v[0] == 'REPEAT' and hit[0] == 'LOOK')): hit = (*v, sim, B[i])
        if hit: (bad if hit[0] == 'REPEAT' else look).append((n, hit, r))
    J = Index(R)                                                       # inside the mock itself
    for k, r in enumerate(R):
        for sim, i in J.near(r, 5):
            if i > k:
                v = verdict(r, R[i], sim)
                if v and (v[0] == 'REPEAT') and r['ch'] != 'hindi.gadyansh': bad.append((r['id'].split('Q')[-1], (*v, sim, R[i]), r))
                elif v and CH and r['id'].split('Q')[-1] + '/' + R[i]['id'].split('Q')[-1] not in ok: look.append((r['id'].split('Q')[-1] + '/' + R[i]['id'].split('Q')[-1], (*v, sim, R[i]), r))      # a chapter asks no fact twice
    open_look = [x for x in look if x[0] not in ok]
    for name, L in (('REPEAT', bad), ('LOOK', open_look)):
        for n, (_, why, sim, b), r in L: print(f'{name} Q{n} [{why}, {sim:.2f}]\n   mock: {r["t"][:230]} => {r["a"][:60]}\n   {b["id"]}: {b["t"][:230]} => {(b["a"] or " / ".join(b["o"]))[:110]}')
    print(f'{mid}: {len(R)} questions against {len(B)} | repeats {len(bad)} | to look at {len(open_look)} | looked at and kept {len(look) - len(open_look)}')
    return not bad and not open_look

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'index': build_index()
    elif cmd == 'check': sys.exit(0 if check(sys.argv[2]) else 1)
    elif cmd == 'add':
        mid = sys.argv[2]
        if not check(mid): sys.exit('not added: clear the repeats first')
        old = [x for x in open(MOCKS, encoding='utf-8')] if os.path.exists(MOCKS) else []
        old = [x for x in old if x.strip() and not json.loads(x)['id'].startswith(mid + ' ')]
        new = src_records(folder(mid), mid)
        open(MOCKS, 'w', encoding='utf-8').writelines(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in [json.loads(x) for x in old if x.strip()] + new)   # no spaces: the store reads one text file only up to 11.53 MB
        print('added', mid, len(new), '| mock questions in the index:', len(old) + len(new))
    elif cmd == 'find':
        B = load(); I = Index(B)
        for q in sys.argv[2:]:
            print('##', q)
            for sim, i in I.near(dict(t=q, h=q), 6): print(f'  {sim:.2f} {B[i]["id"]}: {B[i]["t"][:170]} => {(B[i]["a"] or " / ".join(B[i]["o"]))[:90]}')
    else: print(__doc__)
