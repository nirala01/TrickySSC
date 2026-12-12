from PIL import Image, ImageDraw, ImageFont, ImageOps
S = 4
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def canvas(W, H): return Image.new('L', (W*S, H*S), 255)
def done(im, W, H, out): im.resize((W, H), Image.LANCZOS).save(out)
def circ(d, x, y, r, w=3): d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), outline=0, width=w*S)
# Q51 Venn options
opts = [[(70, 75, 55), (70, 75, 28), (165, 75, 22)],
        [(100, 75, 60), (75, 75, 22), (125, 75, 22)],
        [(100, 75, 62), (100, 75, 42), (100, 75, 22)],
        [(55, 75, 32), (100, 75, 32), (145, 75, 32)]]
for i, cs in enumerate(opts, 1):
    W, H = 200, 150; im = canvas(W, H); d = ImageDraw.Draw(im)
    for c in cs: circ(d, *c)
    done(im, W, H, f'fig/Q51_opt{i}.png')
# Q58 triangle PQR with altitude PO
W, H = 260, 220; im = canvas(W, H); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 18*S)
P, R, Q, O = (130, 25), (30, 180), (230, 180), (130, 180)
d.line([tuple(v*S for v in P), tuple(v*S for v in R), tuple(v*S for v in Q), tuple(v*S for v in P)], fill=0, width=3*S)
d.line([P[0]*S, P[1]*S, O[0]*S, O[1]*S], fill=0, width=2*S)
d.line([(O[0]+12)*S, O[1]*S, (O[0]+12)*S, (O[1]-12)*S, O[0]*S, (O[1]-12)*S], fill=0, width=2*S)
for t, (x, y) in (('P', (124, 0)), ('R', (14, 184)), ('Q', (234, 184)), ('O', (124, 186))): d.text((x*S, y*S), t, font=f, fill=0)
done(im, W, H, 'fig/Q58_stem.png')
# Q88 7x7 grid
W = H = 230; im = canvas(W, H); d = ImageDraw.Draw(im); g = 30
for i in range(8):
    d.line([(10+i*g)*S, 10*S, (10+i*g)*S, (10+7*g)*S], fill=0, width=2*S)
    d.line([10*S, (10+i*g)*S, (10+7*g)*S, (10+i*g)*S], fill=0, width=2*S)
done(im, W, H, 'fig/Q88_stem.png')
# Q92 mirror: stem and options
FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
def word(txt):
    im = Image.new('L', (40*len(txt)+20, 64), 255); ImageDraw.Draw(im).text((10+0, 32), txt, font=FB, fill=0, anchor='lm')
    return ImageOps.invert(ImageOps.expand(ImageOps.invert(im).crop(ImageOps.invert(im).getbbox()), 10, 0))
w = word('FUN')
st = Image.new('L', (w.width+90, 150), 255); st.paste(w, (0, 75-w.height//2)); d = ImageDraw.Draw(st)
x = w.width+25; d.line((x, 25, x, 125), fill=0, width=3)
for y in range(28, 124, 7): d.line((x, y, x+9, y+7), fill=0, width=1)
f2 = ImageFont.truetype(F, 18); d.text((x-6, 2), 'X', font=f2, fill=0); d.text((x-6, 128), 'Y', font=f2, fill=0)
d.text((x+30, 62), '?', font=FB, fill=0); st.save('fig/Q92_stem.png')
def per_letter_mirror(txt):
    parts = [ImageOps.mirror(word(c)) for c in txt]; Wd = sum(p.width for p in parts)
    out = Image.new('L', (Wd, max(p.height for p in parts)), 255); x = 0
    for p in parts: out.paste(p, (x, 0)); x += p.width
    return out
per_letter_mirror('FUN').save('fig/Q92_opt1.png')       # letters mirrored, order kept
word('FUN').save('fig/Q92_opt2.png')                    # unchanged
ImageOps.mirror(word('FUN')).save('fig/Q92_opt3.png')   # true mirror image
ImageOps.flip(word('FUN')).save('fig/Q92_opt4.png')     # water image
print('ok')
