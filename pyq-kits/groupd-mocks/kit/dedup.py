#!/usr/bin/env python3
"""Strict dedup for the RRB Group D mocks: no question may repeat in any mock, any sectional test, the real papers or another exam.
Same method and verdicts as the UP Police kit (it runs pyq-kits/upp-mocks/kit/dedup.py).

  python3 kit/dedup.py check m007       compare mocks/m007 (or s03) with everything below, and with itself
  python3 kit/dedup.py add m007         (only after a clean check) put it into kit/index/mocks.jsonl
  python3 kit/dedup.py find "text" ...  nearest questions already used (use it while writing)
  python3 kit/dedup.py word "word" ...  every question that has this exact word in it
  python3 kit/dedup.py index            rebuild kit/index/bank-groupd.jsonl.gz from the real Group D papers (after more shifts are converted)

Compared with:
  ../upp-mocks/kit/index/bank.jsonl.gz   in the repo: other exams' papers, SSC GD mocks, chapter tests, NTPC papers
  kit/index/bank-groupd.jsonl.gz         in the repo: every converted RRB Group D paper (pyq-kits/groupd2025 and groupd2024)
  kit/index/mocks.jsonl                  private: every Group D mock and sectional set built so far = "mocks.jsonl" of the page "Group D mock store"
  kit/index/others.jsonl                 private: mocks of the other exams that are not in the repo = "others.jsonl" of the same page

REPEAT -> replace the question, always.   LOOK -> replace it, or write the reason in mocks/<id>/dedup_ok.json {"<qNum>": "why it is a different question"}.
"""
import sys; sys.dont_write_bytecode = True
import os, json, gzip, glob, importlib.util
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); UPP = os.path.abspath(f'{BASE}/../upp-mocks/kit')
sp = importlib.util.spec_from_file_location('upp_dedup', f'{UPP}/dedup.py'); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
MOCKS, OTHERS, OWN = f'{KIT}/index/mocks.jsonl', f'{KIT}/index/others.jsonl', f'{KIT}/index/bank-groupd.jsonl.gz'

def load():
    B = [json.loads(x) for x in gzip.open(E.BANK, 'rt', encoding='utf-8')] + [json.loads(x) for x in gzip.open(OWN, 'rt', encoding='utf-8')]
    for path, what in ((OTHERS, 'the mocks of the other exams would not be checked'), (MOCKS, 'the earlier Group D mocks would not be checked')):
        if not os.path.exists(path): sys.exit(f'STOP: {os.path.relpath(path, BASE)} is missing, so {what}. Save it from the private page "Group D mock store" first (kit/README.md).')
        B += [json.loads(x) for x in open(path, encoding='utf-8') if x.strip()]
    return B
E.BASE, E.MOCKS, E.load = BASE, MOCKS, load

def index():
    R = []
    for kit in ('groupd2025', 'groupd2024'):
        for d in sorted(glob.glob(f'{BASE}/../{kit}/set*')): R += [r for r in E.src_records(d, f'{kit}/{os.path.basename(d)}') if len(r['t']) > 8]
    with gzip.GzipFile(OWN, 'wb', mtime=0) as g:
        for r in R: g.write((json.dumps(r, ensure_ascii=False) + '\n').encode('utf-8'))
    print('bank-groupd:', len(R), 'questions of the real Group D papers')

if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'check': sys.exit(0 if E.check(a[0]) else 1)
    elif cmd == 'add':
        if not E.check(a[0]): sys.exit('not added: clear the repeats first')
        old = [x for x in open(MOCKS, encoding='utf-8') if x.strip() and not json.loads(x)['id'].startswith(a[0] + ' ')]
        new = E.src_records(f'{BASE}/mocks/{a[0]}', a[0])
        open(MOCKS, 'w', encoding='utf-8').writelines(old + [json.dumps(r, ensure_ascii=False) + '\n' for r in new]); print('added', a[0], len(new), '| Group D mock questions in the index:', len(old) + len(new))
    elif cmd == 'find':
        B = load(); I = E.Index(B)
        for q in a:
            print('##', q)
            for sim, i in I.near(dict(t=q, h=q), 6): print(f'  {sim:.2f} {B[i]["id"]}: {B[i]["t"][:170]} => {(B[i]["a"] or " / ".join(B[i]["o"]))[:90]}')
    elif cmd == 'word':
        B = load(); n = lambda t: E.fold((t or '').lower())
        for w in a:
            k = n(w); hit = [b for b in B if k in n(' '.join([b['t'], b['h'], *b['o']]))]; print(f'## {w}: {len(hit)}')
            for b in hit[:12]: print(f'   {b["id"]}: {b["t"][:150]} => {(b["a"] or " / ".join(b["o"]))[:80]}')
    elif cmd == 'index': index()
    else: print(__doc__)
