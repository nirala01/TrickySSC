# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/30-aug-shift-1'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s6/fig'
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
 'Q11_stem': (3, (100, 505, 690, 900)),
 'Q14_stem': (4, (160, 742, 752, 1095)),
 'Q21_stem': (5, (105, 853, 452, 945)),
 'Q32_stem': (8, (128, 522, 470, 812)),
 'Q63_stem': (12, (122, 893, 568, 1002)),
 'Q66_stem': (13, (58, 418, 312, 502)),
 'Q67_stem': (13, (56, 712, 462, 797)),
 'Q68_stem': (13, (58, 955, 162, 1057)),
 'Q69_stem': (14, (130, 168, 462, 262)),
 'Q70_stem': (14, (170, 403, 340, 572)),
 'Q73_stem': (14, (138, 976, 418, 1062)),
}
opts(21, 5, [(146, 953, 222, 1028), (318, 953, 392, 1028), (498, 948, 574, 1028), (675, 953, 752, 1028)])
opts(63, 12, [(158, 1052, 267, 1158), (333, 1052, 442, 1158), (513, 1048, 622, 1158), (683, 1048, 787, 1162)])
opts(66, 13, [(98, 518, 187, 599), (270, 518, 347, 599), (455, 518, 534, 599), (630, 528, 717, 600)])
opts(67, 13, [(98, 823, 187, 907), (273, 823, 362, 907), (453, 828, 542, 897), (634, 828, 724, 897)])
opts(68, 13, [(98, 1081, 154, 1139), (276, 1081, 332, 1139), (456, 1081, 512, 1139), (641, 1081, 697, 1139)])
opts(69, 14, [(173, 260, 262, 347), (348, 260, 437, 347), (533, 260, 622, 347), (710, 260, 799, 347)])
opts(73, 14, [(180, 1091, 269, 1182), (355, 1091, 444, 1184), (543, 1088, 632, 1182), (720, 1091, 810, 1187)])
for k, (p, b) in J.items(): cut(p, b, k)
