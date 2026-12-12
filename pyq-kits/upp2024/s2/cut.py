# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/24-aug-shift-1'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s2/fig'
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
 'Q45_stem': (8, (230, 615, 680, 872)),
 'Q48_stem': (9, (325, 722, 600, 1028)),
 'Q67_opt1': (12, (150, 232, 225, 300)), 'Q67_opt2': (12, (335, 230, 395, 295)),
 'Q67_opt3': (12, (512, 225, 590, 298)), 'Q67_opt4': (12, (690, 220, 782, 292)),
 'Q78_stem': (13, (115, 955, 270, 1087)),
 'Q80_stem': (14, (155, 272, 522, 372)),
 'Q80_opt1': (14, (165, 452, 240, 532)), 'Q80_opt2': (14, (335, 452, 410, 532)),
 'Q80_opt3': (14, (518, 450, 595, 532)), 'Q80_opt4': (14, (695, 445, 775, 527)),
 'Q81a': (14, (160, 620, 612, 720)), 'Q81b': (14, (160, 840, 612, 968)),
 'Q83_stem': (15, (130, 272, 365, 360)),
 'Q83_opt1': (15, (130, 365, 200, 438)), 'Q83_opt2': (15, (305, 365, 377, 442)),
 'Q83_opt3': (15, (490, 372, 560, 447)), 'Q83_opt4': (15, (668, 372, 737, 447)),
 'Q86_stem': (15, (110, 815, 520, 900)),
}
for k, (p, b) in J.items(): cut(p, b, k)
a = Image.open(f'{OUT}/Q81a.png'); b = Image.open(f'{OUT}/Q81b.png')
c = Image.new('L', (max(a.size[0], b.size[0]), a.size[1] + b.size[1] + 40), 255); c.paste(a, (0, 0)); c.paste(b, (0, a.size[1] + 40))
c.save(f'{OUT}/Q81_stem.png'); os.remove(f'{OUT}/Q81a.png'); os.remove(f'{OUT}/Q81b.png')
