#!/usr/bin/env python3
"""Pack / unpack a mock's source files for the private store (a private Claude page; see README).
Mock questions and answers are never committed to this public repo.

  python3 kit/store.py pack mNN        (sNN for a sectional set) mocks/mNN -> store/mNN.json (text files only; figures are redrawn by draw.py)
  python3 kit/store.py pack ch-KEY     chapter tests chapters/KEY -> store/ch-KEY.json (text files and fig/*.png)
  python3 kit/store.py unpack FILE     store file mNN.json -> mocks/mNN/
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OKEXT = ('.txt', '.py', '.json')

def folder(m):
    return f'{ROOT}/chapters/{m[3:]}' if m.startswith('ch-') else f'{ROOT}/mocks/{m}'

def pack(m):
    d = folder(m)
    files = {f: open(f'{d}/{f}', encoding='utf-8').read() for f in sorted(os.listdir(d)) if f.endswith(OKEXT)}
    if m.startswith('ch-') and os.path.isdir(f'{d}/fig'):
        import base64
        files.update({f'fig/{f}': 'b64:' + base64.b64encode(open(f'{d}/fig/{f}', 'rb').read()).decode()
                      for f in sorted(os.listdir(f'{d}/fig')) if f.endswith('.png')})
    os.makedirs(f'{ROOT}/store', exist_ok=True)
    out = f'{ROOT}/store/{m}.json'
    json.dump(dict(mock=m, files=files), open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('packed', m, len(files), 'files', os.path.getsize(out) // 1024, 'KB ->', out)

def unpack(path):
    o = json.load(open(path, encoding='utf-8')); m = o['mock']
    ok = (m[0] in 'ms' and m[1:].isdigit()) or (m.startswith('ch-') and m[3:].replace('-', '').isalnum())
    assert ok, 'bad mock name'
    d = folder(m); os.makedirs(d, exist_ok=True)
    for f, t in o['files'].items():
        if f.startswith('fig/') and t.startswith('b64:'):
            import base64
            g = f[4:]; assert os.path.basename(g) == g and g.endswith('.png'), f
            os.makedirs(f'{d}/fig', exist_ok=True); open(f'{d}/fig/{g}', 'wb').write(base64.b64decode(t[4:])); continue
        assert os.path.basename(f) == f and f.endswith(OKEXT), f
        open(f'{d}/{f}', 'w', encoding='utf-8').write(t)
    print('unpacked', m, len(o['files']), 'files ->', d, '| run draw.py there to redraw the figures')

if __name__ == '__main__':
    {'pack': pack, 'unpack': unpack}[sys.argv[1]](sys.argv[2])
