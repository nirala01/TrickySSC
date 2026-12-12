from PIL import Image, ImageDraw, ImageFont, ImageOps
import random
random.seed(3)
S = 4  # supersample
def pattern(kind, w, h):
    im = Image.new('L', (w, h), 255); d = ImageDraw.Draw(im)
    if kind == 'black': d.rectangle((0, 0, w, h), fill=0)
    elif kind == 'vlines':
        for x in range(0, w, 9*S//2): d.rectangle((x, 0, x+S, h), fill=0)
    elif kind == 'hlines':
        for y in range(0, h, 9*S//2): d.rectangle((0, y, w, y+S), fill=0)
    elif kind == 'grid':
        for x in range(0, w, 8*S//2): d.rectangle((x, 0, x+S, h), fill=0)
        for y in range(0, h, 8*S//2): d.rectangle((0, y, w, y+S), fill=0)
    elif kind == 'dots':
        for y in range(6*S, h, 11*S//2):
            for x in range(6*S + (y//(11*S//2)) % 2 * 3*S, w, 11*S//2):
                d.ellipse((x-S*1.3, y-S*1.3, x+S*1.3, y+S*1.3), fill=0)
    return im
def hexfig(q, vertical=True, W=110, H=230):
    """q = dict TL,TR,BL,BR patterns in final (vertical) orientation"""
    w, h = W*S, H*S
    pts = [(w/2, 2*S), (w-2*S, h*0.22), (w-2*S, h*0.78), (w/2, h-2*S), (2*S, h*0.78), (2*S, h*0.22)]
    canvas = Image.new('L', (w, h), 255)
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(pts, fill=255)
    for key, box in (('TL', (0, 0, w//2, h//2)), ('TR', (w//2, 0, w, h//2)), ('BL', (0, h//2, w//2, h)), ('BR', (w//2, h//2, w, h))):
        p = pattern(q[key], box[2]-box[0], box[3]-box[1])
        m = Image.new('L', (w, h), 0); m.paste(mask.crop(box), box)
        full = Image.new('L', (w, h), 255); full.paste(p, box)
        canvas.paste(full, (0, 0), m)
    d = ImageDraw.Draw(canvas)
    d.line(pts + [pts[0]], fill=0, width=3*S)
    d.line((w/2, 0, w/2, h), fill=0, width=2*S); d.line((0, h/2, w, h/2), fill=0, width=2*S)
    canvas = canvas.resize((W, H), Image.LANCZOS)
    if not vertical: canvas = canvas.rotate(90, expand=True)  # anticlockwise 90
    return ImageOps.expand(canvas, 8, 255)
# Q16 stem: horizontal hexagon TL vlines, TR grid, BL black, BR dots.
# Build it as the vertical figure that, turned 90 deg anticlockwise, gives that layout:
# vertical TL->horizontal BL, TR->TL, BR->TR, BL->BR
stem = hexfig(dict(TR='hlines', BR='grid', TL='black', BL='dots'), vertical=False)
stem.save('fig/Q16_stem.png')
# after 90 deg clockwise: TL black, TR hlines, BR grid, BL dots  (option B)
opts = [dict(TL='hlines', TR='black', BL='grid', BR='dots'),
        dict(TL='black', TR='hlines', BL='dots', BR='grid'),
        dict(TL='grid', TR='dots', BL='hlines', BR='black'),
        dict(TL='dots', TR='grid', BL='black', BR='hlines')]
for i, o in enumerate(opts, 1): hexfig(o).save(f'fig/Q16_opt{i}.png')

# Q12 water-image options
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
def glyph(c):
    im = Image.new('L', (34, 60), 255); ImageDraw.Draw(im).text((17, 30), c, font=F, fill=0, anchor='mm'); return im
def word(chars, mode):
    gs = []
    for c in chars:
        g = glyph(c)
        gs.append(ImageOps.flip(g) if mode == 'v' else g.rotate(180))
    out = Image.new('L', (34*len(gs)+16, 76), 255)
    for i, g in enumerate(gs): out.paste(g, (8+34*i, 8))
    return out
word('U4P15B7', 'r').save('fig/Q12_opt1.png')
word('U4P15B7', 'v').save('fig/Q12_opt2.png')
word('U51B4P7', 'v').save('fig/Q12_opt3.png')
word('1P4U5B7', 'r').save('fig/Q12_opt4.png')
st = Image.new('L', (34*7+16, 92), 255); 
for i, c in enumerate('U4P15B7'): st.paste(glyph(c), (8+34*i, 6))
d = ImageDraw.Draw(st); d.line((6, 72, 34*7+10, 72), fill=0, width=2)
for x in range(8, 34*7+10, 7): d.line((x, 74, x-6, 84), fill=0, width=1)
st.save('fig/Q12_stem.png')

# Q135 Venn options (clean redraw)
def venn(circles, W=200, H=150):
    im = Image.new('L', (W*S, H*S), 255); d = ImageDraw.Draw(im)
    for (x, y, r) in circles: d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), outline=0, width=3*S)
    return im.resize((W, H), Image.LANCZOS)
venn([(70, 55, 40), (125, 55, 40), (97, 100, 40)]).save('fig/Q135_opt1.png')
venn([(65, 45, 35), (130, 45, 35), (97, 115, 30)]).save('fig/Q135_opt2.png')
venn([(45, 75, 38), (100, 75, 38), (155, 75, 38)]).save('fig/Q135_opt3.png')
venn([(45, 75, 38), (100, 75, 38), (162, 75, 30)]).save('fig/Q135_opt4.png')

# Q127 bar chart
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
b = ['C1', 'C2', 'C3', 'C4', 'C5']; y24 = [50, 150, 25, 96, 35]; y25 = [100, 200, 100, 100, 50]
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=150); import numpy as np; x = np.arange(5)
r1 = ax.bar(x-0.18, y24, 0.34, color='white', edgecolor='black', label='2024')
r2 = ax.bar(x+0.18, y25, 0.34, color='black', edgecolor='black', label='2025')
for r, v in zip(list(r1)+list(r2), y24+y25): ax.text(r.get_x()+r.get_width()/2, v+4, str(v), ha='center', fontsize=9)
ax.set_xticks(x, b); ax.set_ylim(0, 250); ax.set_ylabel('Sales (in Lakhs)', fontsize=9); ax.set_xlabel('Branches', fontsize=9)
ax.legend(frameon=False); ax.spines[['top', 'right']].set_visible(False); fig.tight_layout(); fig.savefig('fig/Q127_stem.png'); print('ok')
