# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/25-aug-shift-2'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s5/fig'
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
 'Q100_stem': (14, (123, 230, 232, 347)),
 'Q109_stem': (15, (83, 828, 407, 1042)),
 'Q132_stem': (19, (71, 223, 457, 314)),
 'Q138_stem': (20, (126, 213, 217, 267)),
 'Q142_stem': (20, (126, 943, 272, 1042)),
 'Q146_stem': (21, (73, 593, 272, 772)),
 'Q147_stem': (21, (73, 860, 312, 937)),
}
opts(100, 14, [(168, 350, 227, 404), (348, 350, 407, 404), (531, 350, 589, 402), (716, 341, 774, 397)])
opts(108, 15, [(123, 518, 224, 592), (298, 518, 382, 592), (483, 523, 552, 577), (663, 518, 772, 592)])
opts(132, 19, [(113, 328, 195, 402), (293, 316, 376, 397), (470, 316, 554, 397), (653, 313, 737, 394)])
opts(136, 19, [(123, 943, 207, 1022), (300, 943, 384, 1022), (478, 938, 562, 1022), (658, 938, 742, 1022)])
opts(138, 20, [(173, 286, 262, 336), (353, 286, 440, 336), (531, 288, 620, 338), (714, 274, 807, 329)])
opts(142, 20, [(170, 1066, 252, 1144), (348, 1066, 432, 1144), (523, 1070, 607, 1148), (703, 1074, 787, 1154)])
opts(147, 21, [(116, 938, 217, 1012), (298, 938, 367, 1014), (478, 933, 552, 1014), (653, 938, 717, 1014)])
opts(148, 21, [(118, 1080, 204, 1154), (298, 1080, 382, 1154), (480, 1080, 562, 1154), (653, 1076, 737, 1152)])
for k, (p, b) in J.items(): cut(p, b, k)
