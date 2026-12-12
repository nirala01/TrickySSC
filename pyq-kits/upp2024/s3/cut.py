# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/24-aug-shift-2'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s3/fig'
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
 'Q7_stem': (1, (205, 1040, 280, 1118)),
 'Q7_opt1': (1, (168, 1122, 202, 1197)), 'Q7_opt2': (1, (352, 1122, 388, 1200)),
 'Q7_opt3': (1, (552, 1165, 595, 1213)), 'Q7_opt4': (1, (733, 1133, 805, 1206)),
 'Q8_opt1': (3, (120, 183, 220, 272)), 'Q8_opt2': (3, (308, 183, 405, 272)),
 'Q8_opt3': (3, (512, 183, 607, 272)), 'Q8_opt4': (3, (703, 183, 797, 272)),
 'Q12a': (3, (75, 618, 595, 705)), 'Q12b': (3, (78, 795, 600, 905)),
 'Q13_stem': (3, (85, 1018, 395, 1087)),
 'Q13_opt1': (3, (128, 1118, 207, 1187)), 'Q13_opt2': (3, (323, 1108, 393, 1183)),
 'Q13_opt3': (3, (533, 1108, 604, 1184)), 'Q13_opt4': (3, (728, 1103, 806, 1174)),
 'Q18_stem': (4, (140, 887, 690, 1000)),
 'Q73_stem': (10, (222, 733, 772, 1106)),
 'Q142_opt1': (20, (158, 1152, 242, 1227)), 'Q142_opt2': (20, (333, 1146, 417, 1222)),
 'Q142_opt3': (20, (523, 1146, 652, 1217)), 'Q142_opt4': (20, (708, 1148, 842, 1222)),
 'Q143_stem': (21, (88, 448, 562, 643)),
 'Q144_stem': (21, (85, 960, 425, 1147)),
}
for k, (p, b) in J.items(): cut(p, b, k)
a = Image.open(f'{OUT}/Q12a.png'); b = Image.open(f'{OUT}/Q12b.png')
c = Image.new('L', (max(a.size[0], b.size[0]), a.size[1] + b.size[1] + 40), 255); c.paste(a, (0, 0)); c.paste(b, (0, a.size[1] + 40))
c.save(f'{OUT}/Q12_stem.png'); os.remove(f'{OUT}/Q12a.png'); os.remove(f'{OUT}/Q12b.png')
# Q15: the scan has pen marks inside the figure, so redraw it cleanly
from PIL import ImageDraw
im = Image.new('L', (520, 280), 255); d = ImageDraw.Draw(im)
x0, y0, s = 10, 10, 250
d.rectangle([x0, y0, x0 + 2 * s, y0 + s], outline=0, width=4); d.line([x0 + s, y0, x0 + s, y0 + s], fill=0, width=4)
for k in (0, 1):
    a = x0 + k * s
    d.line([a, y0, a + s, y0 + s], fill=0, width=4); d.line([a, y0 + s, a + s, y0], fill=0, width=4)
im.save(f'{OUT}/Q15_stem.png'); print('Q15_stem', im.size)
