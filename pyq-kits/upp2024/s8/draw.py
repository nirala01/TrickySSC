# Redraw figures whose scans are spoiled by the watermark (Q97 series, Q125 main figure).
from PIL import Image, ImageDraw, ImageFont
import os
OUT = '/home/claude/upp24/s8/fig'
os.makedirs(OUT, exist_ok=True)
S = 160
def box(d, x, y, circle=None, tri=None):
    d.rectangle([x, y, x + S, y + S], outline=0, width=5)
    if circle == 'L': d.ellipse([x + 10, y + 10, x + 42, y + 42], outline=0, width=6)
    if circle == 'R': d.ellipse([x + S - 42, y + 10, x + S - 10, y + 42], outline=0, width=6)
    if tri == 'up': d.polygon([(x + 45, y + S - 6), (x + S - 45, y + S - 6), (x + S / 2, y + 70)], fill=0)
    if tri == 'right': d.polygon([(x + 55, y + 60), (x + 55, y + S - 15), (x + S - 30, y + 102)], fill=0)
def save(img, n): img.save(f'{OUT}/{n}.png')
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 30)
seq = [('L', 'up'), ('R', 'right'), ('L', 'up'), ('R', 'right'), ('L', 'up')]
img = Image.new('L', (6 * (S + 40) + 20, S + 70), 255); d = ImageDraw.Draw(img)
for i, (c, t) in enumerate(seq):
    x = 20 + i * (S + 40); box(d, x, 10, c, t)
    d.text((x + S / 2 - 15, S + 22), ['I', 'II', 'III', 'IV', 'V'][i], font=f, fill=0)
d.text((20 + 5 * (S + 40) + S / 2 - 10, S / 2 - 10), '?', font=f, fill=0)
save(img, 'Q97_stem')
for i, (c, t) in enumerate([('R', 'up'), ('L', 'up'), ('R', 'right'), (None, 'right')], 1):
    img = Image.new('L', (S + 20, S + 20), 255); box(ImageDraw.Draw(img), 10, 10, c, t); save(img, f'Q97_opt{i}')
# Q125: 2x2 grid, double frame, each cell diagonal top-left -> bottom-right; top-right cell missing
def cell(d, x, y, s, top=False, right=False, bottom=False, left=False, diag='\\', corner=False):
    d.rectangle([x, y, x + s, y + s], outline=0, width=4)
    g = 14
    if top: d.line([x, y + g, x + s, y + g], fill=0, width=4)
    if bottom: d.line([x, y + s - g, x + s, y + s - g], fill=0, width=4)
    if left: d.line([x + g, y, x + g, y + s], fill=0, width=4)
    if right: d.line([x + s - g, y, x + s - g, y + s], fill=0, width=4)
    if '\\' in diag: d.line([x, y, x + s, y + s], fill=0, width=4)
    if '/' in diag: d.line([x, y + s, x + s, y], fill=0, width=4)
    if corner: d.line([x + s - 30, y + 30, x + s, y], fill=0, width=4)
s = 150
img = Image.new('L', (2 * s + 40, 2 * s + 40), 255); d = ImageDraw.Draw(img)
cell(d, 20, 20, s, top=True, left=True)
cell(d, 20, 20 + s, s, bottom=True, left=True)
cell(d, 20 + s, 20 + s, s, bottom=True, right=True)
d.rectangle([20 + s, 20, 20 + 2 * s, 20 + s], outline=0, width=4)
d.text((20 + s + s / 2 - 10, 20 + s / 2 - 20), '?', font=f, fill=0)
save(img, 'Q125_stem')
for i, kw in enumerate([dict(top=True, right=True), dict(top=True, right=True, diag='/'),
                        dict(diag='\\', corner=True), dict(top=True, right=True, diag='\\/')], 1):
    img = Image.new('L', (s + 20, s + 20), 255); cell(ImageDraw.Draw(img), 10, 10, s, **kw); save(img, f'Q125_opt{i}')
