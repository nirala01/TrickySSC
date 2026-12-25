# usage: readpdf.py N x.pdf WORKDIR  (N = a number for the shift, 1, 2, 3 ...)
# Reads an official 2023 response sheet: key from the green tick (picture 16 x 16; the red cross is 31 x 21), text with underlined words, and a picture of every question that has a figure.
# Writes WORKDIR/keyN.txt, qN.json, qN/<question>.png and prints the key.  zoom: readpdf.zoom(N, pdf, WORKDIR, question, out, dpi)
import pymupdf as fitz, re, json, os, sys
from PIL import Image
MARK = ((834, 719), (2022, 423), (464, 137))                                      # watermark pictures
TICK, CROSS = (16, 16), (31, 21)
def key(pdf):
    out, bad, qs = '', [], []
    for pi, p in enumerate(fitz.open(pdf)):
        L = []
        for im in p.get_image_info():
            s = (im['width'], im['height'])
            if s in (TICK, CROSS): L.append(((im['bbox'][1] + im['bbox'][3]) / 2, 'T' if s == TICK else 'X', ''))
        for w in p.get_text('words'):
            if re.fullmatch(r'Q\.\d+', w[4]) and w[0] < 80: L.append((w[1], 'Q', w[4]))
            if re.fullmatch(r'[1-4]\.', w[4]) and w[0] < 110: L.append(((w[1] + w[3]) / 2, 'O', w[4][0]))
        for y, k, v in sorted(L):
            if k == 'Q': qs.append(dict(o=[], t=[], n=v))
            elif qs: qs[-1]['o' if k == 'O' else 't' if k == 'T' else 'x'] = qs[-1].get('o' if k == 'O' else 't' if k == 'T' else 'x', []) + [(pi, y, v)]
    for i, q in enumerate(qs, 1):
        c = [a for a in q['o'] if q['t'] and a[0] == q['t'][0][0]]
        if len(q['t']) != 1 or not c: bad.append(i); out += '?'; continue
        out += min(c, key=lambda a: abs(a[1] - q['t'][0][1]))[2]
    return out, bad
def clean_doc(pdf):
    d = fitz.open(pdf)
    for p in d:
        for im in p.get_images(full=True):
            if (im[2], im[3]) in MARK: p.delete_image(im[0])
    return d
def extract(N, pdf, W):
    d = clean_doc(pdf); n = 0; Q = {}
    for pi, p in enumerate(d):
        words = p.get_text('words'); ul = [g['rect'] for g in p.get_drawings() if g['rect'].height < 1.6 and g['rect'].width > 4]
        st = sorted((w[1], w[4]) for w in words if re.fullmatch(r'Q\.\d+', w[4]) and w[0] < 80); B = [(0, None)] + st + [(p.rect.height, None)]
        for k in range(len(B) - 1):
            y0, y1 = B[k][0], B[k + 1][0]; n += k > 0
            if n == 0: continue
            q = Q.setdefault(n, dict(words=[], boxes=[], imgs=0)); ids = [w[1] for w in words if w[4] == 'Question' and y0 <= w[1] < y1]
            if k == 0 and q.get('done'): continue
            end = min([y for y in ids if y >= y0 - 1] or [y1])
            for w in words:
                if y0 - 2 <= w[1] < end - 1:
                    c = (w[0] + w[2]) / 2; u = any(r.x0 - 1 <= c <= r.x1 + 1 and w[3] - 4 <= r.y0 <= w[3] + 2.5 for r in ul); q['words'].append((pi, round(w[1], 1), w[0], w[4], u, w[5], w[6], w[3]))
            q['imgs'] += sum(1 for i in p.get_image_info() if (i['width'], i['height']) not in (TICK, CROSS) and y0 <= (i['bbox'][1] + i['bbox'][3]) / 2 < end); q['boxes'].append((pi, y0, end))
            if ids: q['done'] = 1
    json.dump(Q, open(f'{W}/q{N}.json', 'w')); os.makedirs(f'{W}/q{N}', exist_ok=True)
    for k, q in Q.items():
        if q['imgs']: shot(d, q['boxes'], 130).save(f'{W}/q{N}/{k}.png')
    return Q
def shot(d, boxes, dpi):
    P = []
    for pi, a, b in boxes:
        if b - a > 6: m = d[pi].get_pixmap(dpi=dpi, clip=fitz.Rect(45, max(0, a - 3), 550, b)); P.append(Image.frombytes('RGB', (m.width, m.height), m.samples))
    c = Image.new('RGB', (max(i.width for i in P), sum(i.height for i in P)), 'white'); y = 0
    for i in P: c.paste(i, (0, y)); y += i.height
    return c
def zoom(N, pdf, W, n, out, dpi=300): shot(clean_doc(pdf), json.load(open(f'{W}/q{N}.json'))[str(n)]['boxes'], dpi).save(out)
if __name__ == '__main__':
    N, pdf, W = sys.argv[1:4]; os.makedirs(W, exist_ok=True); k, bad = key(pdf); open(f'{W}/key{N}.txt', 'w').write(k); Q = extract(N, pdf, W)
    print(len(k), 'questions, no tick:', bad); [print(k[i:i + 50]) for i in range(0, len(k), 50)]; print('with pictures:', [n for n in Q if Q[n]['imgs']])
