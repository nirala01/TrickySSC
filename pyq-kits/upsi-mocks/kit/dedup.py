#!/usr/bin/env python3
"""Strict dedup for the UP Police SI mocks. Same method and same verdicts as the Constable kit (it runs pyq-kits/upp-mocks/kit/dedup.py).

  (mNN = full mock, sNN = sectional set: both go through the same index)
  python3 kit/dedup.py check mNN        compare mocks/mNN with everything below, and with itself
  python3 kit/dedup.py add mNN          (only after a clean check) put mocks/mNN into kit/index/mocks.jsonl
  python3 kit/dedup.py find "text" ...  nearest questions already used (use it while writing)
  python3 kit/dedup.py word "word" ...  every question that has this exact word in it (Hindi words, section numbers, names)
  python3 kit/dedup.py index            rebuild the shared bank (upp-mocks/kit/index/bank.jsonl.gz) when new papers are in the repo
                                        (that file is outside this folder: pushing it needs Ashish's yes)

Compared with:
  ../upp-mocks/kit/index/bank.jsonl.gz  in the repo: all UP Police SI and Constable PYQs and the other banks of the Constable kit
  kit/index/upp-mocks.jsonl             every Constable mock = "mocks.jsonl" of the private page "UPP mock store"   (private, not in the repo)
  kit/index/mocks.jsonl                 every SI mock and sectional set built so far = "mocks.jsonl" of the private page "UPSI mock store" (private, not in the repo)
  kit/index/ext/*.jsonl                 wider check, read when present: Group D, Station Master and other private stores (private, not in the repo)
  ../groupd2022, groupd2024, groupd2025 wider check, in the repo: the RRB Group D papers (read when kit/index/ext/ has a file)

REPEAT -> replace the question, always.   LOOK -> replace it, or write the reason in mocks/mNN/dedup_ok.json {"<qNum>": "why it is a different question"}.
"""
import sys; sys.dont_write_bytecode = True
import os, glob, json, gzip, importlib.util
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); UPP = os.path.abspath(f'{BASE}/../upp-mocks/kit')
sp = importlib.util.spec_from_file_location('upp_dedup', f'{UPP}/dedup.py'); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
MOCKS, UPPM = f'{KIT}/index/mocks.jsonl', f'{KIT}/index/upp-mocks.jsonl'

def load():
    B = [json.loads(x) for x in gzip.open(E.BANK, 'rt', encoding='utf-8')]
    have = {b['id'].split('/')[0] for b in B}
    for need in ('UPSI2021', 'UPSI2026', 'UPP2026', 'UPP2024', 'UPP2018-19'):
        if need not in have: sys.exit(f'STOP: {need} is missing from the bank')
    for path, page, tag in ((UPPM, 'UPP mock store', 'UPP-'), (MOCKS, 'UPSI mock store', '')):
        if not os.path.exists(path): sys.exit(f'STOP: {os.path.relpath(path, BASE)} is missing, so earlier mocks would not be checked. Save it from the private page "{page}" first (kit/README.md).')
        for x in open(path, encoding='utf-8'):
            if x.strip(): r = json.loads(x); r['id'] = tag + r['id']; B.append(r)        # UPP-m01 Q5 = Constable Mock 1
    ext = sorted(glob.glob(f'{KIT}/index/ext/*.jsonl'))
    for path in ext:
        for x in open(path, encoding='utf-8'):
            if x.strip():
                r = json.loads(x)
                if not r['id'].startswith(('UPPmock/', 'UPSImock/')): r['id'] = os.path.basename(path)[:-6] + '/' + r['id']; B.append(r)      # those two are already read above
    if ext:
        for k in ('groupd2022', 'groupd2024', 'groupd2025'):
            for d in sorted(glob.glob(f'{BASE}/../{k}/*/src_a.txt')): B += [r for r in E.src_records(os.path.dirname(d), f'{k}/{d.split("/")[-2]}') if len(r['t']) > 8]
    return B
class Index(E.Index):      # stems like 'कौन-सा शब्द तत्सम है?' have dozens of equal matches: look at all of them, not only the first 25
    def near(s, r, k=12): return super().near(r, 600 if k == 25 else k)
_verdict = E.verdict
def verdict(r, b, sim):      # 'Choose the option that does not belong to the group.' is a stem the real papers repeat: the question is in the options or the figure
    v = _verdict(r, b, sim)
    if v and v[1] == 'same text':
        parts = lambda o: {p for p in map(E.norm, o.split(' | ')) if p}; B = {p for y in b['o'] for p in parts(y)}
        fig = r['o'][0].startswith('(figure'); shared = sum(1 for x in r['o'] if parts(x) & B)
        if fig or not (parts(r['a']) & B or shared > 1): return 'LOOK', 'same stem, other ' + ('figure' if fig else 'options')
    return v
E.BASE, E.MOCKS, E.load, E.Index, E.verdict = BASE, MOCKS, load, Index, verdict

def word(ws):
    B = load(); n = lambda t: E.fold((t or '').lower())
    for w in ws:
        k = n(w); hit = [b for b in B if k in n(' '.join([b['t'], b['h'], *b['o']]))]; print(f'## {w}: {len(hit)}')
        for b in hit[:12]: print(f'   {b["id"]}: {b["t"][:150]} => {(b["a"] or " / ".join(b["o"]))[:80]}')

if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'index': E.build_index()
    elif cmd == 'check': sys.exit(0 if E.check(a[0]) else 1)
    elif cmd == 'add':
        if not E.check(a[0]): sys.exit('not added: clear the repeats first')
        old = [x for x in open(MOCKS, encoding='utf-8') if x.strip() and not json.loads(x)['id'].startswith(a[0] + ' ')]
        new = E.src_records(f'{BASE}/mocks/{a[0]}', a[0])
        open(MOCKS, 'w', encoding='utf-8').writelines(old + [json.dumps(r, ensure_ascii=False) + '\n' for r in new]); print('added', a[0], len(new), '| SI mock questions in the index:', len(old) + len(new))
    elif cmd == 'find':
        B = load(); I = Index(B)
        for q in a:
            print('##', q)
            for sim, i in I.near(dict(t=q, h=q), 6): print(f'  {sim:.2f} {B[i]["id"]}: {B[i]["t"][:170]} => {(B[i]["a"] or " / ".join(B[i]["o"]))[:90]}')
    elif cmd == 'word': word(a)
    else: print(__doc__)
