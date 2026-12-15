# OCR a scanned bilingual booklet: split each page into left (eng) / right (hin) columns
import sys, subprocess, os
from PIL import Image, ImageOps
import numpy as np
pdf, out, first, last = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(out, exist_ok=True)
for p in range(first, last + 1):
    base = f'{out}/r-{p:02d}'
    if not os.path.exists(base + '.png'):
        subprocess.run(['pdftoppm', '-r', '300', '-f', str(p), '-l', str(p), '-gray', '-png', '-singlefile', pdf, base], check=True)
    im = Image.open(base + '.png').convert('L'); a = np.array(im)
    h, w = a.shape
    dark = (a < 128)
    band = dark[int(h*0.08):int(h*0.93)]
    col = band.sum(0)
    lo, hi = int(w*0.38), int(w*0.62)
    seg = col[lo:hi]
    # smooth and take minimum
    k = 15; sm = np.convolve(seg, np.ones(k)/k, 'same')
    sp = lo + int(sm.argmin())
    for side, (x0, x1), lang in ((0, (0, sp), 'eng'), (1, (sp, w), 'hin+eng')):
        c = im.crop((x0, 0, x1, h))
        fn = f'{base}-{side}.png'; c.save(fn)
        r = subprocess.run(['tesseract', fn, '-', '-l', lang, '--psm', '4'], capture_output=True, text=True)
        open(f'{base}-{side}.txt', 'w').write(r.stdout)
    print(p, sp, w)
