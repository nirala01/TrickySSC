# Build the 4 CSVs for one UP Police Constable 2024 shift folder.
# usage: python build_shift.py <shift_dir> <prefix>
import re, csv, sys, os, importlib
D, PREFIX = sys.argv[1], sys.argv[2]
sys.path.insert(0, D)
EXAM = 'up-police-constable'
YEAR = __import__('re').search(r'-(20\d\d)-', sys.argv[2]).group(1)
meta = importlib.import_module('meta'); M, SUBJ = meta.M, meta.SUBJ
MISSING = getattr(meta, 'MISSING', set()); NUMS = [n for n in range(1, 151) if n not in MISSING]

def parse(path):
    src = open(path, encoding='utf-8').read()
    Q = {}
    for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', src, re.S | re.M):
        n = int(m.group(1)); d = {}
        for line in m.group(2).strip('\n').split('\n'):
            if not line.strip(): continue
            k, _, v = line.partition(': ')
            assert k in ('EN', 'HI', 'H', 'A', 'B', 'C', 'D', 'ANS'), (n, line[:40])
            d[k] = v.strip()
        Q[n] = d
    return Q
Q = {}
for f in sorted(os.listdir(D)):
    if re.match(r'src_[a-z]\.txt$', f): Q.update(parse(os.path.join(D, f)))
assert sorted(Q) == NUMS, ([n for n in NUMS if n not in Q], [n for n in Q if n not in NUMS])
assert sorted(M) == NUMS
# passage substitution
for n, d in Q.items():
    if 'H' in d and '@PASSAGE' in d['H']:
        src_n = n - 1
        while '@PASSAGE' in Q[src_n]['H'] or '||' not in Q[src_n]['H']: src_n -= 1
        d['H'] = d['H'].replace('@PASSAGE', Q[src_n]['H'].split('||')[0])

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

SE, SH = {}, {}
for f in sorted(os.listdir(D)):
    if re.match(r'sol_en_[a-z]\.py$', f): SE.update(importlib.import_module(f[:-3]).S)
    if re.match(r'sol_hi_[a-z]\.py$', f): SH.update(importlib.import_module(f[:-3]).S)
H = importlib.import_module('hindi_sol').H
for n in NUMS:
    if M[n][0] == 'H':
        assert 'H' in Q[n] and n in H and n not in SE, n
        ctx, om, trick = H[n]; texts = opts(Q[n], 'HI')
        miss = [t for t in texts if t not in om]; extra = [k for k in om if k not in texts]
        assert not miss and not extra, (n, miss, extra)
        bl = '\n'.join(f'-> विकल्प ({L}) “{t}” — {om[t]}' if len(t) <= 60 else f'-> विकल्प ({L}) — {om[t]}' for L, t in zip('ABCD', texts))
        SE[n] = SH[n] = dict(raw=ctx + '\n' + bl, trick=trick, hindi=True)
    else:
        assert 'EN' in Q[n] and 'HI' in Q[n], n
assert sorted(SE) == NUMS, [n for n in NUMS if n not in SE]
assert sorted(SH) == NUMS, [n for n in NUMS if n not in SH]

QH = ['qNum','subject','chapterId','exam','year','text','option_A','option_B','option_C','option_D','correct','difficulty']
SHD = ['qNum','explanation','trick','concept']
qe, qh, se, sh = [], [], [], []
for n in NUMS:
    d = Q[n]; s, ch, diff, con = M[n]; ans = d['ANS']; assert ans in 'ABCD'
    if s == 'H':
        te = th = d['H']; oe = oh = opts(d, 'HI')
    else:
        te, th = d['EN'], d['HI']; oe, oh = opts(d, 'EN'), opts(d, 'HI')
    qe.append([n, SUBJ[s], ch, EXAM, YEAR, te, *oe, ans, diff])
    qh.append([n, SUBJ[s], ch, EXAM, YEAR, th, *oh, ans, diff])
    i = 'ABCD'.index(ans)
    le = 'HI' if s == 'H' else 'EN'
    se.append([n, to_html(SE[n]['raw'], ans, oe[i], le), SE[n]['trick'], con])
    sh.append([n, to_html(SH[n]['raw'], ans, oh[i], 'HI'), SH[n]['trick'], con])
os.makedirs(f'{D}/out', exist_ok=True)
def w(p, h, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f); c.writerow(h); c.writerows(rows)
w(f'{D}/out/{PREFIX}-questions-EN.csv', QH, qe); w(f'{D}/out/{PREFIX}-questions-HI.csv', QH, qh)
w(f'{D}/out/{PREFIX}-solutions-EN.csv', SHD, se); w(f'{D}/out/{PREFIX}-solutions-HI.csv', SHD, sh)
print('written', PREFIX)
