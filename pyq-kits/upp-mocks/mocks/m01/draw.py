# Figures of Mock 1. Run from anywhere: python3 draw.py  -> fig/
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy import ndimage
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(F, exist_ok=True)
S = 3                                        # drawn 3x, saved smooth
font = lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', z * S)
def new(w, h): im = Image.new('L', (w * S, h * S), 255); return im, ImageDraw.Draw(im)
def save(im, name): im.resize((im.width // S, im.height // S), Image.LANCZOS).save(f'{F}/{name}.png')
P = lambda *v: tuple(x * S for x in v)

# Q99 bar graph
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
a, b = [120, 150, 90, 180, 110], [160, 140, 130, 210, 150]; x = np.arange(5)
fig, ax = plt.subplots(figsize=(7, 4), dpi=150); ax.set_axisbelow(True); ax.yaxis.grid(True, color='#bbb')
for off, v, c, l in ((-.19, a, '#222', '2025'), (.19, b, '#aaa', '2026')):
    for r in ax.bar(x + off, v, .36, color=c, edgecolor='#222', label=l): ax.text(r.get_x() + .18, r.get_height() + 3, str(int(r.get_height())), ha='center', fontsize=9)
ax.set_xticks(x, list('PQRST')); ax.set_ylim(0, 250); ax.set_xlabel('Schools'); ax.set_ylabel('Number of saplings'); ax.legend(loc='upper left', ncol=2)
fig.tight_layout(); fig.savefig(f'{F}/Q99_stem.png'); plt.close()

# Q104 water image of FRONT64: correct = option 3 (upside down)
def word(t='FRONT64'): im, d = new(330, 76); d.text(P(165, 38), t, font=font(58), fill=0, anchor='mm'); return im
w = word(); st, d = new(350, 130); st.paste(w, P(10, 4)); d.line(P(10, 88, 340, 88), fill=0, width=4 * S)
for i in range(14, 326, 18): d.line(P(i, 104, i + 10, 91), fill=0, width=2 * S)
save(st, 'Q104_stem')
half = ImageOps.flip(w); g = np.array(w).min(0) < 128; gaps = [i for i in range(1, len(g)) if g[i] and not g[i-1]]; cut = gaps[-2] - 3 * S
half.paste(w.crop((cut, 0, w.width, w.height)), (cut, 0))      # only the letters are turned, 64 is not
for k, im in {1: ImageOps.mirror(w), 2: w.rotate(180), 3: ImageOps.flip(w), 4: half}.items(): save(im, f'Q104_opt{k}')

# Q116 Venn: rectangle Doctors, circle Swimmers, triangle Dancers
W, H = 520, 420; shapes = {'D': ('r', (30, 50, 330, 270)), 'S': ('c', (375, 180, 125)), 'T': ('t', ((90, 400), (490, 400), (265, 90)))}
def outline(d, s, **k):
    t, v = s
    if t == 'r': d.rectangle(P(*v), **k)
    elif t == 'c': d.ellipse(P(v[0] - v[2], v[1] - v[2], v[0] + v[2], v[1] + v[2]), **k)
    else: d.polygon([P(*p) for p in v], **k)
mask = {}
for k, s in shapes.items(): m, dd = new(W, H); outline(dd, s, fill=0); mask[k] = np.array(m) == 0
im, d = new(W, H)
for s in shapes.values(): outline(d, s, outline=0, width=4 * S)
num = {'D': 15, 'S': 12, 'T': 10, 'DS': 6, 'DT': 9, 'ST': 7, 'DST': 4}
for k, v in num.items():
    r = np.ones_like(mask['D'])
    for q in 'DST': r &= mask[q] if q in k else ~mask[q]
    dt = ndimage.distance_transform_edt(r); y0, x0 = np.unravel_index(dt.argmax(), dt.shape); assert dt.max() > 14 * S, (k, dt.max() / S)
    d.text((x0, y0), str(v), font=font(20), fill=0, anchor='mm')
for t, p in (('Doctors', (90, 32)), ('Swimmers', (440, 24)), ('Dancers', (58, 345))): d.text(P(*p), t, font=font(16), fill=0, anchor='mm')
save(im, 'Q116_stem')

# Q120 Venn options: correct = option 1 (three circles crossing each other)
def circles(cs, name):
    im, d = new(200, 180)
    for x, y, r in cs: d.ellipse(P(x - r, y - r, x + r, y + r), outline=0, width=4 * S)
    save(im, name)
circles([(75, 65, 50), (125, 65, 50), (100, 112, 50)], 'Q120_opt1'); circles([(100, 90, 80), (100, 98, 54), (100, 106, 28)], 'Q120_opt2')
circles([(66, 70, 56), (66, 78, 28), (156, 120, 36)], 'Q120_opt3'); circles([(100, 90, 82), (64, 92, 32), (138, 92, 32)], 'Q120_opt4')

# Q124 rotation 135 degrees clockwise: correct = option 2
def flag():
    im, d = new(220, 220); d.line(P(110, 190, 110, 40), fill=0, width=6 * S); d.polygon([P(110, 30), P(94, 58), P(126, 58)], fill=0)
    d.polygon([P(113, 72), P(168, 72), P(168, 108), P(113, 108)], outline=0, width=5 * S); d.line(P(113, 108, 168, 72), fill=0, width=4 * S)
    d.ellipse(P(66, 130, 94, 158), fill=0); return im
f = flag(); save(f, 'Q124_stem'); rot = lambda im, cw: im.rotate(-cw, resample=Image.BICUBIC, fillcolor=255)
for k, im in {1: rot(f, 90), 2: rot(f, 135), 3: rot(f, 225), 4: rot(ImageOps.mirror(f), 135)}.items(): save(im, f'Q124_opt{k}')

# Q136 figure completion: the lower-right quarter is missing; correct = option 4
def full(corner=True):
    im, d = new(320, 320); e = 8; m = 160; L = 312
    d.rectangle(P(e, e, L, L), outline=0, width=4 * S); d.polygon([P(m, e), P(L, m), P(m, L), P(e, m)], outline=0, width=4 * S)
    d.ellipse(P(m - 56, m - 56, m + 56, m + 56), outline=0, width=4 * S); d.ellipse(P(m - 22, m - 22, m + 22, m + 22), fill=0)
    if corner:
        for cx, cy, sx, sy in ((e, e, 1, 1), (L, e, -1, 1), (e, L, 1, -1), (L, L, -1, -1)): d.polygon([P(cx, cy), P(cx + 56 * sx, cy), P(cx, cy + 56 * sy)], fill=0)
    return im
q = full(); st = q.copy(); d = ImageDraw.Draw(st); d.rectangle(P(160, 160, 320, 320), fill=255); d.rectangle(P(160, 160, 312, 312), outline=0, width=3 * S)
d.text(P(236, 236), '?', font=font(60), fill=0, anchor='mm'); save(st, 'Q136_stem')
def quarter(im, box):
    c = im.crop(P(*box)); dd = ImageDraw.Draw(c); dd.rectangle((0, 0, c.width - 1, c.height - 1), outline=0, width=3 * S); return c
opts = {1: quarter(q, (8, 8, 160, 160)), 2: quarter(full(False), (160, 160, 312, 312)), 3: quarter(q, (160, 8, 312, 160)), 4: quarter(q, (160, 160, 312, 312))}
for k, im in opts.items(): save(im, f'Q136_opt{k}')

# Q148 net: P opposite R
im, d = new(260, 340); z = 78; x0, y0 = 91, 14
for (cx, cy), t in {(0, 0): 'P', (0, 1): 'Q', (0, 2): 'R', (0, 3): 'S', (-1, 1): 'T', (1, 2): 'U'}.items():
    X, Y = x0 + cx * z, y0 + cy * z; d.rectangle(P(X, Y, X + z, Y + z), outline=0, width=4 * S); d.text(P(X + z / 2, Y + z / 2), t, font=font(34), fill=0, anchor='mm')
save(im, 'Q148_stem'); print(len(os.listdir(F)), 'figures')
