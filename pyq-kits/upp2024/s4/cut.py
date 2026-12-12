# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/25-aug-shift-1'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s4/fig'
os.makedirs(OUT, exist_ok=True)
def cut(pg, box, name, th=170, pad=8):
    im = Image.open(f'{SRC}/hi-{pg:02d}.png').convert('L')
    sx = im.size[0] / 910
    c = im.crop(tuple(int(v * sx) for v in box)).point(lambda p: 255 if p > th else 0)
    bb = Image.eval(c, lambda p: 255 - p).getbbox()
    if bb: c = c.crop(bb)
    w, h = c.size; o = Image.new('L', (w + 2 * pad, h + 2 * pad), 255); o.paste(c, (pad, pad))
    o.save(f'{OUT}/{name}.png'); print(name, o.size)
J = {
 'Q1_stem': (1, (163, 203, 412, 277)),
 'Q1_opt1': (1, (163, 313, 224, 370)), 'Q1_opt2': (1, (350, 316, 409, 377)),
 'Q1_opt3': (1, (546, 323, 607, 380)), 'Q1_opt4': (1, (738, 316, 800, 374)),
 'Q2_stem': (1, (163, 453, 412, 522)),
 'Q2_opt1': (1, (163, 561, 226, 622)), 'Q2_opt2': (1, (348, 563, 410, 624)),
 'Q2_opt3': (1, (543, 575, 605, 632)), 'Q2_opt4': (1, (735, 575, 802, 632)),
 'Q7_stem': (3, (88, 500, 458, 702)),
 'Q14_stem': (5, (63, 403, 436, 532)),
 'Q41a': (8, (120, 670, 335, 772)), 'Q41b': (8, (122, 778, 422, 870)),
 'Q46_stem': (9, (70, 850, 428, 947)),
 'Q50_stem': (10, (113, 518, 452, 602)),
 'Q50_opt1': (10, (158, 618, 247, 692)), 'Q50_opt2': (10, (338, 616, 422, 690)),
 'Q50_opt3': (10, (528, 610, 614, 678)), 'Q50_opt4': (10, (713, 598, 807, 677)),
 'Q51_stem': (10, (115, 755, 275, 868)),
 'Q53a': (11, (80, 193, 342, 252)), 'Q53b': (11, (78, 298, 560, 388)),
 'Q54a': (11, (68, 460, 552, 542)), 'Q54b': (11, (68, 603, 552, 702)),
}
for k, (p, b) in J.items(): cut(p, b, k)
def join(a, b, out):
    A = Image.open(f'{OUT}/{a}.png'); B = Image.open(f'{OUT}/{b}.png')
    c = Image.new('L', (max(A.size[0], B.size[0]), A.size[1] + B.size[1] + 40), 255); c.paste(A, (0, 0)); c.paste(B, (0, A.size[1] + 40))
    c.save(f'{OUT}/{out}.png'); os.remove(f'{OUT}/{a}.png'); os.remove(f'{OUT}/{b}.png')
join('Q41a', 'Q41b', 'Q41_stem'); join('Q53a', 'Q53b', 'Q53_stem'); join('Q54a', 'Q54b', 'Q54_stem')
