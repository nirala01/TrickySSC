from PIL import Image
import sys
def page(n): return Image.open(f'/home/claude/upp/s1/pg/p-{n:02d}.png')
def cut(n, box, out, th=150, pad=6):
    im = page(n); s = im.size[0]/1513
    x0,y0,x1,y1 = [int(v*s) for v in box]
    c = im.crop((x0,y0,x1,y1)).convert('L')
    c = c.point(lambda p: 255 if p > th else 0)
    # trim white border then pad
    bb = Image.eval(c, lambda p: 255-p).getbbox()
    if bb: c = c.crop(bb)
    w,h = c.size; o = Image.new('L',(w+2*pad,h+2*pad),255); o.paste(c,(pad,pad))
    o.save(f'/home/claude/upp/s1/fig/{out}.png'); print(out, o.size)
J = {
 'Q97_stem': (12,(330,410,555,655)),
 'Q101_stem':(12,(168,1470,280,1620)),
 'Q101_opt1':(12,(228,1625,372,1750)),'Q101_opt2':(12,(553,1618,683,1750)),
 'Q101_opt3':(12,(878,1618,1012,1755)),'Q101_opt4':(12,(1198,1620,1345,1755)),
 'Q120_opt1':(15,(162,1750,288,1875)),'Q120_opt2':(15,(492,1750,612,1875)),
 'Q120_opt3':(15,(822,1780,932,1845)),'Q120_opt4':(15,(1142,1750,1308,1875)),
 'Q132_stem':(18,(178,1040,1030,1548)),
 'Q135_stem':(19,(82,440,368,690)),
}
for k,(n,b) in J.items(): cut(n,b,k)
# Q111 from the q111 crop region: page 14 box (8%..92% width, 35%..53% height) -> preview coords
W=1513; H=page(14).size[1]*W/page(14).size[0]
ox, oy = 0.08*W, 0.35*H; sx = (0.84*W)/2576
def q(b): return (ox+b[0]*sx, oy+b[1]*sx, ox+b[2]*sx, oy+b[3]*sx)
for k,b in {'Q111_stem':(90,20,1312,400),'Q111_opt1':(195,455,525,840),'Q111_opt2':(855,455,1175,830),'Q111_opt3':(1500,455,1830,835),'Q111_opt4':(2160,445,2500,825)}.items():
    cut(14,q(b),k)
