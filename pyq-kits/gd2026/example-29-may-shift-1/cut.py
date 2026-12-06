import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1100,480), im.size
# natural sizes (w, h) logged from the page; stem at x 8, options at x 510/655/800/945, row tops 4/124/244/364
ROWS={'Q17':(4,[473,126,109,128,127],[103,111,99,111,111]),'Q18':(124,[466,126,126,126,127],[110,111,111,111,111]),
      'Q19':(244,[492,128,128,128,129],[99,114,114,114,114]),'Q20':(364,[471,128,128,128,129],[111,114,114,114,114])}
XS=[8,510,655,800,945]
POS={}
for q,(y,ws,hs) in ROWS.items():
    for i,(x,w,h) in enumerate(zip(XS,ws,hs)):
        POS[q+('_stem' if i==0 else f'_opt{i}')]=[x,y,w,h]
TH={k:200 for k in POS}
for q in ROWS: TH[q+'_stem']=170   # stems carry a darker Testbook watermark
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
