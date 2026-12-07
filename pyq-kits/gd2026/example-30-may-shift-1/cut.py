import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1220,490), im.size
# natural sizes (w, h) logged from the page; stem at x 8, options at x 560/705/850/995, row tops 4/124/244/364;
# the Q2 option B image (4x11 px digit "1") sat at x 1200, y 10 and is typed via OPT_FIX '#B'
ROWS={'Q10':(4,[501,127,127,129,127],[96,112,112,112,112]),'Q11':(124,[523,128,128,129,128],[105,113,113,113,113]),
      'Q19':(244,[502,126,126,126,127],[102,111,111,111,111]),'Q20':(364,[531,128,128,127,126],[115,111,111,111,111])}
XS=[8,560,705,850,995]
POS={}
for q,(y,ws,hs) in ROWS.items():
    for i,(x,w,h) in enumerate(zip(XS,ws,hs)):
        POS[q+('_stem' if i==0 else f'_opt{i}')]=[x,y,w,h]
# no image swap: all four official keys agree with the figures (Q10 C, Q11 A, Q19 C, Q20 D)
TH={k:200 for k in POS}
for q in ROWS: TH[q+'_stem']=170   # stems carry a darker Testbook watermark
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
