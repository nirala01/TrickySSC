#!/usr/bin/env python3
"""Strict dedup for the Station Master Topper mocks. Same method and verdicts as the UP Police kit (it runs pyq-kits/upp-mocks/kit/dedup.py).

  python3 kit/dedup.py check m101       compare mocks/m101 with everything below, and with itself
  python3 kit/dedup.py add m101         (only after a clean check) put mocks/m101 into kit/index/mocks.jsonl
  python3 kit/dedup.py find "text" ...  nearest questions already used (use it while writing)
  python3 kit/dedup.py word "word" ...  every question that has this exact word in it
  python3 kit/dedup.py live FILE.json   make kit/index/sm-live.jsonl from a Firestore export (README: "The live mocks")

Compared with:
  ../upp-mocks/kit/index/bank.jsonl.gz  in the repo: the other exams' PYQs and mocks
  kit/index/sm-live.jsonl               the 100 live Station Master mocks + the Section Controller PYQs (private, not in the repo)
  kit/index/mocks.jsonl                 every Topper mock built so far = "mocks.jsonl" of the private page "SM Topper mock store"

REPEAT -> replace the question, always.   LOOK -> replace it, or write the reason in mocks/mNNN/dedup_ok.json {"<qNum>": "why it is a different question"}.
"""
import sys; sys.dont_write_bytecode = True
import os, json, gzip, importlib.util
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(KIT); UPP = os.path.abspath(f'{BASE}/../upp-mocks/kit')
sp = importlib.util.spec_from_file_location('upp_dedup', f'{UPP}/dedup.py'); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
MOCKS, LIVE = f'{KIT}/index/mocks.jsonl', f'{KIT}/index/sm-live.jsonl'

def load():
    B = [json.loads(x) for x in gzip.open(E.BANK, 'rt', encoding='utf-8')]
    for path, what in ((LIVE, 'the live Station Master mocks would not be checked. Make it first (README: "The live mocks")'), (MOCKS, 'earlier Topper mocks would not be checked. Save it from the private page "SM Topper mock store" (for Mock 101: an empty file)')):
        if not os.path.exists(path): sys.exit(f'STOP: {os.path.relpath(path, BASE)} is missing, so {what}.')
        B += [json.loads(x) for x in open(path, encoding='utf-8') if x.strip()]
    return B
E.BASE, E.MOCKS, E.load = BASE, MOCKS, load

def live(path):      # [{mockId, qNum, text, options:{A..D} or option_A.., correct, chapter}] in English, any number of mocks and PYQ papers
    rows = json.load(open(path, encoding='utf-8')); out = []
    for r in rows:
        o = r.get('options') or {x: r.get('option_' + x, '') for x in 'ABCD'}; ops = [E.clean(str(o.get(x, ''))) for x in 'ABCD']; a = r.get('correct', '')
        out.append(dict(id=f"SMlive/{r['mockId']} Q{r['qNum']}", ch=r.get('chapter', ''), t=E.clean(r.get('text', '')), h='', o=ops, a=ops['ABCD'.index(a)] if a in tuple('ABCD') else ''))
    old = [x for x in open(LIVE, encoding='utf-8')] if os.path.exists(LIVE) else []; have = {json.loads(x)['id'] for x in old}
    new = [json.dumps(r, ensure_ascii=False) + '\n' for r in out if r['id'] not in have and len(r['t']) > 8]
    open(LIVE, 'w', encoding='utf-8').writelines(old + new); print('live index:', len(old) + len(new), 'questions (+%d)' % len(new))

if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'check': sys.exit(0 if E.check(a[0]) else 1)
    elif cmd == 'add':
        if not E.check(a[0]): sys.exit('not added: clear the repeats first')
        old = [x for x in open(MOCKS, encoding='utf-8') if x.strip() and not json.loads(x)['id'].startswith(a[0] + ' ')]
        new = E.src_records(f'{BASE}/mocks/{a[0]}', a[0])
        open(MOCKS, 'w', encoding='utf-8').writelines(old + [json.dumps(r, ensure_ascii=False) + '\n' for r in new]); print('added', a[0], len(new), '| Topper mock questions in the index:', len(old) + len(new))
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
    elif cmd == 'live': live(a[0])
    else: print(__doc__)
