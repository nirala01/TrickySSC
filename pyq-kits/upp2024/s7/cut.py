# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/30-aug-shift-2'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s7/fig'
os.makedirs(OUT, exist_ok=True)
def cut(pg, box, name, th=170, pad=8):
    im = Image.open(f'{SRC}/hi-{pg:02d}.png').convert('L')
    sx = im.size[0] / 910
    c = im.crop(tuple(int(v * sx) for v in box)).point(lambda p: 255 if p > th else 0)
    bb = Image.eval(c, lambda p: 255 - p).getbbox()
    if bb: c = c.crop(bb)
    w, h = c.size; o = Image.new('L', (w + 2 * pad, h + 2 * pad), 255); o.paste(c, (pad, pad))
    o.save(f'{OUT}/{name}.png'); print(name, o.size)
def opts(q, p, boxes):
    for i, b in enumerate(boxes, 1): J[f'Q{q}_opt{i}'] = (p, b)
J = {
 'Q98_stem': (14, (120, 840, 470, 1058)),
 'Q99_stem': (15, (126, 158, 420, 247)),
 'Q101_stem': (15, (124, 530, 520, 812)),
 'Q108_stem': (16, (125, 931, 347, 1060)),
 'Q134_stem': (20, (136, 930, 552, 1014)),
 'Q136_stem': (21, (126, 412, 238, 502)),
 'Q140_stem': (22, (112, 208, 258, 356)),
 'Q141_stem': (22, (120, 472, 280, 637)),
}
opts(95, 14, [(160, 192, 262, 292), (478, 202, 552, 278), (162, 322, 262, 372), (478, 278, 612, 372)])
opts(99, 15, [(170, 256, 254, 342), (340, 251, 417, 337), (511, 253, 592, 340), (688, 250, 772, 337)])
opts(134, 20, [(178, 1078, 257, 1162), (343, 1078, 422, 1162), (511, 1076, 592, 1164), (680, 1086, 762, 1172)])
opts(136, 21, [(170, 506, 252, 587), (328, 498, 412, 580), (498, 498, 582, 580), (671, 496, 754, 572)])
opts(141, 22, [(168, 643, 252, 727), (338, 638, 420, 722), (506, 633, 590, 724), (678, 630, 762, 717)])
for k, (p, b) in J.items(): cut(p, b, k)
for k, (p, b) in J.items():
    if k.startswith('Q141'): cut(p, b, k, th=110)
