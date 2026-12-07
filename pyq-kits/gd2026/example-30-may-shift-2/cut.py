import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1080,370), im.size
# natural sizes (w, h) logged from the page; stem at x 8, options at x 510/655/800/945, row tops 4/124/244
ROWS={'Q8':(4,[481,127,127,129,127],[106,114,114,114,114]),'Q17':(124,[485,127,127,127,126],[98,111,111,111,111]),
      'Q18':(244,[466,126,126,128,127],[101,111,111,111,111])}
XS=[8,510,655,800,945]
POS={}
for q,(y,ws,hs) in ROWS.items():
    for i,(x,w,h) in enumerate(zip(XS,ws,hs)):
        POS[q+('_stem' if i==0 else f'_opt{i}')]=[x,y,w,h]
# no image swap: all three official keys agree with the figures (Q8 C, Q17 B, Q18 D)
TH={k:200 for k in POS}
for q in ROWS: TH[q+'_stem']=170   # stems carry a darker Testbook watermark
TH['Q18_stem']=140   # watermark specks sat on the bottom border of the ? box at 170
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
