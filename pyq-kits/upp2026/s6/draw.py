from PIL import Image, ImageDraw
S = 4
def circ(d, x, y, r, w=3): d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), outline=0, width=w*S)
def venn(cs, out, W=200, H=150):
    im = Image.new('L', (W*S, H*S), 255); d = ImageDraw.Draw(im)
    for c in cs: circ(d, *c)
    im.resize((W, H), Image.LANCZOS).save(out)
venn([(80, 75, 60), (55, 75, 20), (105, 75, 20)], 'fig/Q147_opt1.png')
venn([(65, 75, 55), (65, 75, 28), (162, 75, 28)], 'fig/Q147_opt2.png')
venn([(75, 60, 40), (125, 60, 40), (100, 100, 40)], 'fig/Q147_opt3.png')
venn([(100, 75, 65), (100, 75, 43), (100, 75, 21)], 'fig/Q147_opt4.png')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
x = ['0 cars', '1 car', '2 cars', '3 cars']; y = [14, 12, 13, 11]
fig, ax = plt.subplots(figsize=(5.6, 3.4), dpi=150)
ax.plot(x, y, color='black', marker='o')
for i, v in enumerate(y): ax.text(i, v+0.35, str(v), ha='center', fontsize=9)
ax.set_ylim(0, 16); ax.set_ylabel('Number of people'); ax.set_xlabel('Number of cars owned')
ax.spines[['top', 'right']].set_visible(False); fig.tight_layout(); fig.savefig('fig/Q125_stem.png'); print('ok')
from PIL import ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
def word(spec, out):
    tiles = []
    for ch, fl in spec:
        t = Image.new('L', (40, 56), 255); ImageDraw.Draw(t).text((20, 28), ch, font=F, fill=0, anchor='mm')
        tiles.append(t.transpose(Image.FLIP_LEFT_RIGHT) if fl else t)
    im = Image.new('L', (40*len(tiles)+16, 64), 255)
    for i, t in enumerate(tiles): im.paste(t, (8+40*i, 4))
    im.save(out)
word([('G',1),('R',1),('E',0),('E',0),('N',1)], 'fig/Q71_opt1.png')
word([('N',0),('E',1),('E',1),('R',0),('G',0)], 'fig/Q71_opt2.png')
word([('N',1),('E',1),('E',1),('R',1),('G',1)], 'fig/Q71_opt3.png')
word([('G',0),('R',0),('E',0),('E',0),('N',0)], 'fig/Q71_opt4.png')
