# usage: python3 kit/checks_src.py <shift_dir>  -> one trick per question and it is the last line; no body line mistaken for a marker
import re, sys, os
D = sys.argv[1]; bad = []
for f in sorted(os.listdir(D)):
    if not re.match(r'sol_.*\.txt$', f): continue
    for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)', open(f'{D}/{f}', encoding='utf-8').read(), re.S | re.M):
        n = int(m.group(1)); ls = [l for l in m.group(2).split('\n') if l.strip()]
        if [i for i, l in enumerate(ls) if l.startswith('T ')] != [len(ls) - 1]: bad.append((n, 'trick line'))
        if n > 80:
            k = [i for i, l in enumerate(ls) if l.startswith('S ')]
            if any(b - a < 2 for a, b in zip(k, k[1:] + [len(ls) - 1])): bad.append((n, 'step without body'))
            if any(' ¦ ' not in ls[i] for i in k if not re.fullmatch(r'S [\x00-\x7f]+', ls[i])): bad.append((n, 'step title'))
print('source errors:', bad or 'none')
