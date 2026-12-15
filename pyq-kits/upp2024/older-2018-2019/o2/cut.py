# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/uppold/src/o2'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/uppold/o2/fig'
os.makedirs(OUT, exist_ok=True)
def cut(pg, box, name, th=170, pad=8):
    im = Image.open(f'{SRC}/hi-{pg:02d}.png').convert('L')
    sx = im.size[0] / 935
    c = im.crop(tuple(int(v * sx) for v in box)).point(lambda p: 255 if p > th else 0)
    bb = Image.eval(c, lambda p: 255 - p).getbbox()
    if bb: c = c.crop(bb)
    w, h = c.size; o = Image.new('L', (w + 2 * pad, h + 2 * pad), 255); o.paste(c, (pad, pad))
    o.save(f'{OUT}/{name}.png'); print(name, o.size)
J = {
 'Q94_stem': (23, (110, 890, 400, 1090)),
 'Q97_stem': (25, (112, 380, 395, 570)),
 'Q99_stem': (26, (188, 268, 478, 357)),
 'Q100_stem': (26, (190, 553, 480, 645)),
 'Q101_stem': (26, (188, 835, 475, 918)),
 'Q105_stem': (27, (118, 640, 404, 735)),
 'Q106_stem': (27, (120, 895, 402, 990)),
 'Q107_stem': (27, (118, 1140, 402, 1232)),
 'Q108_stem': (28, (188, 278, 327, 402)),
 'Q109_stem': (28, (183, 558, 482, 645)),
 'Q110_stem': (28, (183, 873, 472, 950)),
 'Q111_stem': (28, (183, 1138, 278, 1248)),
 'Q112_stem': (29, (116, 318, 212, 432)),
 'Q113_stem': (29, (116, 663, 208, 775)),
}

for k, (p, b) in J.items(): cut(p, b, k)
