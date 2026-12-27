#!/usr/bin/env python3
"""SSC CPO Paper II. Pack / unpack a mock's source files for the private store (a private Claude page; see README).
Mock questions and answers are never committed to this public repo.

  python3 kit/store.py pack pNN        (qNN for a sectional set) mocks/pNN -> store/pNN.json (text files only; figures are redrawn by draw.py)
  python3 kit/store.py unpack FILE     store file pNN.json -> mocks/pNN/
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OKEXT = ('.txt', '.py', '.json')

def pack(m):
    d = f'{ROOT}/mocks/{m}'
    files = {f: open(f'{d}/{f}', encoding='utf-8').read() for f in sorted(os.listdir(d)) if f.endswith(OKEXT)}
    os.makedirs(f'{ROOT}/store', exist_ok=True)
    out = f'{ROOT}/store/{m}.json'
    json.dump(dict(mock=m, files=files), open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('packed', m, len(files), 'files', os.path.getsize(out) // 1024, 'KB ->', out)

def unpack(path):
    o = json.load(open(path, encoding='utf-8')); m = o['mock']
    assert m[0] in 'pq' and m[1:].isdigit(), 'bad mock name'
    d = f'{ROOT}/mocks/{m}'; os.makedirs(d, exist_ok=True)
    for f, t in o['files'].items():
        assert os.path.basename(f) == f and f.endswith(OKEXT), f
        open(f'{d}/{f}', 'w', encoding='utf-8').write(t)
    print('unpacked', m, len(o['files']), 'files ->', d, '| run draw.py there to redraw the figures')

if __name__ == '__main__':
    {'pack': pack, 'unpack': unpack}[sys.argv[1]](sys.argv[2])
