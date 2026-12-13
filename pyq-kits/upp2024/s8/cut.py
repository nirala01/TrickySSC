# Cut figures from the 220-dpi page renders; boxes are in 110-dpi preview coordinates (×2).
from PIL import Image
import sys, os
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/upp24/src/31-aug-shift-1'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/upp24/s8/fig'
os.makedirs(OUT, exist_ok=True)
def cut(pg, box, name, th=0.72, pad=8):
    import numpy as np, cv2
    rgb = np.array(Image.open(f'{SRC}/hi-{pg:02d}.png').convert('RGB')).astype(np.int16)
    sx = rgb.shape[1] / 910
    x0, y0, x1, y1 = (int(v * sx) for v in box)
    c = rgb[y0:y1, x0:x1]
    g = c.mean(axis=2)
    red = (c[..., 0] - c[..., 1] > 28) & (c[..., 0] - c[..., 2] > 28)
    g[red] = 255
    g = g.astype(np.uint8)
    bg = cv2.dilate(g, np.ones((25, 25), np.uint8))
    bg = cv2.GaussianBlur(bg, (0, 0), 15)
    n = g.astype(np.float32) / np.maximum(bg.astype(np.float32), 1)
    b = np.where(n > th, 255, 0).astype(np.uint8)
    im = Image.fromarray(b)
    bb = Image.eval(im, lambda p: 255 - p).getbbox()
    if bb: im = im.crop(bb)
    w, h = im.size; o = Image.new('L', (w + 2 * pad, h + 2 * pad), 255); o.paste(im, (pad, pad))
    o.save(f'{OUT}/{name}.png'); print(name, o.size)
def opts(q, p, boxes):
    for i, b in enumerate(boxes, 1): J[f'Q{q}_opt{i}'] = (p, b)
J = {
 'Q96_stem': (10, (148, 928, 275, 1062)),
 'Q98_stem': (10, (168, 383, 352, 545)),
 'Q103_stem': (6, (115, 262, 330, 335)),
 'Q113_stem': (9, (190, 912, 292, 1058)),
 'Q121_stem': (18, (150, 612, 378, 733)),
 'Q123_stem': (14, (118, 398, 692, 642)),
 'Q142_stem': (21, (148, 563, 380, 768)),
 'Q144_stem': (16, (158, 688, 442, 1007)),
}
opts(96, 10, [(188, 1072, 265, 1142), (352, 1082, 443, 1158), (538, 1088, 618, 1162), (712, 1082, 788, 1152)])
opts(103, 6, [(155, 357, 208, 410), (302, 344, 352, 402), (464, 334, 522, 392), (627, 312, 686, 378)])
opts(113, 9, [(229, 1059, 281, 1111), (372, 1062, 423, 1122), (527, 1077, 583, 1133), (692, 1088, 750, 1148)])
for k, (p, b) in J.items(): cut(p, b, k)
