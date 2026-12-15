# Cut figures from 300-dpi left-column renders (src/o3/ocr/r-NN-0.png); boxes are fractions of that image.
from PIL import Image
import sys, os
SRC = '/home/claude/uppold/src/o4/ocr'
OUT = '/home/claude/uppold/o4/fig'
os.makedirs(OUT, exist_ok=True)
def cut(pg, box, name, th=165, pad=8):
    im = Image.open(f'{SRC}/r-{pg:02d}-0.png').convert('L'); w, h = im.size
    c = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h))).point(lambda p: 255 if p > th else 0)
    bb = Image.eval(c, lambda p: 255 - p).getbbox()
    if bb: c = c.crop(bb)
    W, H = c.size; o = Image.new('L', (W + 2*pad, H + 2*pad), 255); o.paste(c, (pad, pad))
    o.save(f'{OUT}/{name}.png'); print(name, o.size)
def opts(q, pg, boxes):
    for i, b in enumerate(boxes, 1): cut(pg, b, f'Q{q}_opt{i}')
J = {
 'Q89_stem': (19, (0.53, 0.293, 0.91, 0.375)),
 'Q90_stem': (19, (0.53, 0.465, 0.995, 0.600)),
 'Q91_stem': (19, (0.55, 0.705, 0.96, 0.764)),
 'Q92_stem': (20, (0.515, 0.290, 0.95, 0.358)),
 'Q93_stem': (20, (0.50, 0.560, 0.995, 0.651)),
 'Q96_stem': (21, (0.46, 0.250, 0.92, 0.370)),
 'Q97_stem': (21, (0.51, 0.425, 0.96, 0.548)),
 'Q100_stem': (22, (0.45, 0.236, 0.99, 0.412)),
 'Q101_stem': (22, (0.47, 0.468, 0.70, 0.763)),
 'Q102_stem': (23, (0.52, 0.253, 0.83, 0.468)),
 'Q103_stem': (23, (0.51, 0.545, 0.92, 0.700)),
 'Q107_stem': (25, (0.51, 0.623, 0.92, 0.778)),
 'Q108_stem': (26, (0.50, 0.262, 0.96, 0.416)),
 'Q109_stem': (26, (0.52, 0.468, 0.73, 0.538)),
 'Q110_stem': (26, (0.52, 0.625, 0.99, 0.785)),
 'Q111_stem': (27, (0.40, 0.268, 0.99, 0.455)),
}
for k, (p, b) in J.items(): cut(p, b, k)
