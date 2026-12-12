# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/23-aug-shift-1'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s1/fig'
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
 'Q3a': (1, (90, 887, 385, 1162)), 'Q3b': (1, (445, 893, 860, 1162)),
 'Q19_stem': (5, (60, 945, 560, 1125)),
 'Q41_stem': (8, (100, 862, 390, 1140)),
 'Q44_stem': (9, (50, 278, 240, 462)),
 'Q44_opt1': (9, (100, 482, 235, 607)), 'Q44_opt2': (9, (510, 500, 650, 625)),
 'Q44_opt3': (9, (100, 630, 240, 752)), 'Q44_opt4': (9, (515, 650, 655, 775)),
 'Q45_stem': (9, (100, 860, 300, 1060)),
 'Q48_stem': (10, (105, 498, 285, 662)),
 'Q48_opt1': (10, (145, 685, 240, 782)), 'Q48_opt2': (10, (330, 695, 425, 792)),
 'Q48_opt3': (10, (535, 700, 630, 797)), 'Q48_opt4': (10, (735, 710, 830, 807)),
 'Q50_opt1': (10, (135, 948, 245, 1006)), 'Q50_opt2': (10, (535, 945, 620, 1032)),
 'Q50_opt3': (10, (135, 1015, 250, 1102)), 'Q50_opt4': (10, (535, 1030, 620, 1112)),
 'Q108_stem': (17, (140, 712, 487, 1065)),
}
for k, (p, b) in J.items(): cut(p, b, k)

a = Image.open(f'{OUT}/Q3a.png'); b = Image.open(f'{OUT}/Q3b.png')
c = Image.new('L', (a.size[0] + b.size[0] + 60, max(a.size[1], b.size[1])), 255); c.paste(a, (0, 0)); c.paste(b, (a.size[0] + 60, 0))
c.save(f'{OUT}/Q3_stem.png'); os.remove(f'{OUT}/Q3a.png'); os.remove(f'{OUT}/Q3b.png')
