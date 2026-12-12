from PIL import Image, ImageDraw
import numpy as np
S = 4
def circ(d, x, y, r, w=3): d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), outline=0, width=w*S)
def venn(cs, out, W=200, H=150):
    im = Image.new('L', (W*S, H*S), 255); d = ImageDraw.Draw(im)
    for c in cs: circ(d, *c)
    im.resize((W, H), Image.LANCZOS).save(out)
venn([(90, 75, 62), (90, 75, 42), (90, 75, 22)], 'fig/Q144_opt1.png')
venn([(40, 75, 30), (100, 75, 30), (160, 75, 30)], 'fig/Q144_opt2.png')
venn([(100, 75, 60), (75, 75, 22), (125, 75, 22)], 'fig/Q144_opt3.png')
venn([(70, 75, 50), (70, 75, 28), (160, 75, 28)], 'fig/Q144_opt4.png')
# Q65 option 4: square frame with a horizontally striped triangle
W = 120; im = Image.new('L', (W*S, W*S), 255); d = ImageDraw.Draw(im)
d.rectangle((4*S, 4*S, (W-4)*S, (W-4)*S), outline=0, width=3*S)
tri = [(60, 18), (20, 102), (100, 102)]
d.polygon([(x*S, y*S) for x, y in tri], outline=0, width=3*S)
for y in range(30, 102, 9):
    # x-range of triangle at height y
    t = (y - 18) / 84; xl = 60 - 40*t; xr = 60 + 40*t
    d.line((xl*S, y*S, xr*S, y*S), fill=0, width=2*S)
im.resize((W, W), Image.LANCZOS).save('fig/Q65_opt4.png')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
yrs = ['2019', '2020', '2021', '2022', '2023', '2024']
c1 = [120, 110, 160, 180, 200, 175]; c2 = [100, 140, 150, 170, 190, 200]; x = np.arange(6)
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=150)
b1 = ax.bar(x-0.18, c1, 0.34, color='white', edgecolor='black', label='Company 1')
b2 = ax.bar(x+0.18, c2, 0.34, color='black', label='Company 2')
for r, v in zip(list(b1)+list(b2), c1+c2): ax.text(r.get_x()+r.get_width()/2, v+3, str(v), ha='center', fontsize=8)
ax.set_xticks(x, yrs); ax.set_ylim(0, 250); ax.set_ylabel('Sales of Pencils'); ax.set_xlabel('Year')
ax.legend(frameon=False, fontsize=8, loc='upper left', ncol=2); ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout(); fig.savefig('fig/Q44_stem.png'); print('ok')
