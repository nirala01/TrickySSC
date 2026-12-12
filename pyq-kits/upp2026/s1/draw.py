from PIL import Image, ImageDraw, ImageFont
import math
F='/home/claude/upp/s1/fig/'
LW=10
def panel(lines, hatch, size=300, frame=True):
    im=Image.new('L',(size,size),255); d=ImageDraw.Draw(im)
    if frame: d.rectangle((4,4,size-5,size-5),outline=0,width=LW)
    # triangle: right angle bottom-left
    tx0,ty0,tx1,ty1=30,140,270,270
    d.line((tx0,ty0,tx0,ty1),fill=0,width=LW); d.line((tx0,ty1,tx1,ty1),fill=0,width=LW); d.line((tx0,ty0,tx1,ty1),fill=0,width=LW)
    for i in range(hatch):
        x=tx0+22+i*24; y=ty0+(x-tx0)*(ty1-ty0)/(tx1-tx0)
        d.line((x,y+6,x,ty1),fill=0,width=6)
    # watch at cx
    cx,cy,r=200,105,38
    d.rectangle((cx-17,20,cx+17,cy-r+4),outline=0,width=LW)
    d.rectangle((cx-17,cy+r-4,cx+17,190),outline=0,width=LW)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255,outline=0,width=LW)
    L=58
    for a in lines:
        dx,dy=L*math.cos(math.radians(a)),L*math.sin(math.radians(a))
        d.line((cx-dx,cy-dy,cx+dx,cy+dy),fill=0,width=8)
    return im
# angles in image coords: 45 = '\' (top-left to bottom-right), -45 = '/', 0 = horizontal
seq=[([],5),([45],4),None,([45,-45,0],2)]
W=300; S=Image.new('L',(4*W+10,W+10),255); d=ImageDraw.Draw(S)
for i,s in enumerate(seq):
    x=5+i*W
    if s: S.paste(panel(*s,frame=False),(x,5))
    else:
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',90); d.text((x+120,95),'?',font=f,fill=0)
    d.rectangle((x,5,x+W,5+W),outline=0,width=LW)
S.save(F+'Q111_stem.png')
for k,s in {1:([45,-45],3),2:([45,-45,0],0),3:([0],3),4:([45,-45],4)}.items():
    panel(*s).save(F+f'Q111_opt{k}.png')
# Q106 water image
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',64)
def word(t):
    im=Image.new('L',(330,90),255); ImageDraw.Draw(im).text((10,5),t,font=f,fill=0); return im
base=word('10MOON8')
st=Image.new('L',(340,170),255); st.paste(base,(5,0)); dd=ImageDraw.Draw(st)
dd.line((10,88,330,88),fill=0,width=5)
for x in range(15,330,22): dd.line((x,108,x+12,90),fill=0,width=3)
dd.text((150,110),'?',font=f,fill=0); st.save(F+'Q106_stem.png')
from PIL import ImageOps
one=word('1').crop((0,0,60,90))
optD=Image.new('L',(330,90),255); optD.paste(base,(0,0))
# D: only the '1' flipped upside down
w1=ImageOps.flip(base.crop((10,0,48,90))); optD.paste(w1,(10,0))
opts={1:ImageOps.mirror(base),2:ImageOps.flip(base),3:base.rotate(180),4:optD}
for k,im in opts.items(): im.save(F+f'Q106_opt{k}.png')
# Q101 opt4: remove the answer-sheet square
im=Image.open(F+'Q101_opt4.png'); dr=ImageDraw.Draw(im)
for b in [(168,426,302,444),(168,538,302,556),(168,426,186,556),(286,426,302,556)]: dr.rectangle(b,fill=255)
im.save(F+'Q101_opt4.png')
# Q132 chart
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
acts=['Office\ntime','Sleeping','Travel','Exercises','Family\ntime','Personal\ntime','Others']; v=[9,7,2,1,2,1,2]
fig,ax=plt.subplots(figsize=(7,4),dpi=150)
b=ax.bar(acts,v,color='#222',width=0.35); ax.set_ylim(0,10); ax.set_yticks(range(11)); ax.yaxis.grid(True,color='#999'); ax.set_axisbelow(True)
for r,val in zip(b,v): ax.text(r.get_x()+r.get_width()/2,val+0.15,str(val),ha='center',fontsize=10)
ax.set_ylabel('Hours'); ax.set_xlabel('Activities'); fig.tight_layout(); fig.savefig(F+'Q132_stem.png'); print('done')
