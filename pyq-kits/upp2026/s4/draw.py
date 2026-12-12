from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np
S = 4
def circ(d, x, y, r, w=3): d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), outline=0, width=w*S)
def venn(cs, out, W=200, H=150):
    im = Image.new('L', (W*S, H*S), 255); d = ImageDraw.Draw(im)
    for c in cs: circ(d, *c)
    im.resize((W, H), Image.LANCZOS).save(out)
venn([(50, 75, 35), (100, 75, 35), (150, 75, 35)], 'fig/Q22_opt1.png')
venn([(90, 75, 62), (90, 75, 42), (90, 75, 22)], 'fig/Q22_opt2.png')
venn([(100, 75, 60), (75, 75, 22), (125, 75, 22)], 'fig/Q22_opt3.png')
venn([(70, 75, 55), (70, 75, 30), (165, 75, 28)], 'fig/Q22_opt4.png')
FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
def word(txt):
    im = Image.new('L', (32*len(txt)+30, 64), 255); ImageDraw.Draw(im).text((10, 32), txt, font=FB, fill=0, anchor='lm')
    inv = ImageOps.invert(im); return ImageOps.invert(ImageOps.expand(inv.crop(inv.getbbox()), 10, 0))
def per_letter(txt, fn):
    parts = [fn(word(c)) for c in txt]; out = Image.new('L', (sum(p.width for p in parts), max(p.height for p in parts)), 255); x = 0
    for p in parts: out.paste(p, (x, 0)); x += p.width
    return out
t = '5Y6T6UI'
w = word(t)
st = Image.new('L', (w.width+90, 150), 255); st.paste(w, (0, 75-w.height//2)); d = ImageDraw.Draw(st)
x = w.width+25; d.line((x, 25, x, 125), fill=0, width=3)
for y in range(28, 124, 7): d.line((x, y, x+9, y+7), fill=0, width=1)
f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); d.text((x-6, 2), 'X', font=f2, fill=0); d.text((x-6, 128), 'Y', font=f2, fill=0)
d.text((x+30, 62), '?', font=FB, fill=0); st.save('fig/Q46_stem.png')
ImageOps.flip(w).save('fig/Q46_opt1.png')               # water image
per_letter(t, ImageOps.mirror).save('fig/Q46_opt2.png')  # letters mirrored, order kept
w.rotate(180).save('fig/Q46_opt3.png')                   # 180-degree turn
ImageOps.mirror(w).save('fig/Q46_opt4.png')              # true mirror image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
g = ['Teens\n(13-17)', 'Young Adults\n(18-24)', 'Middle-aged\nAdults (25-54)', 'Seniors\n(55+)']
st_ = [8.5, 7, 5.5, 4]; sl = [7, 6.5, 7.2, 7.5]; xx = np.arange(4)
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=150)
b1 = ax.bar(xx-0.18, st_, 0.34, color='black', label='Screen Time (Hours)')
b2 = ax.bar(xx+0.18, sl, 0.34, color='#777777', label='Night Sleep (Hours)')
for r, v in zip(list(b1)+list(b2), st_+sl): ax.text(r.get_x()+r.get_width()/2, v+0.15, f'{v:g}', ha='center', fontsize=9)
ax.set_xticks(xx, g, fontsize=8); ax.set_ylim(0, 10); ax.set_ylabel('Hours'); ax.set_xlabel('Age Groups')
ax.legend(frameon=False, fontsize=8, loc='upper right', ncol=2); ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout(); fig.savefig('fig/Q17_stem.png'); print('ok')
