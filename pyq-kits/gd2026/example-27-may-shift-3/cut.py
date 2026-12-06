import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1120,480), im.size
ROWS={'Q10':(4,[475,127,127,129,127],[115,114,114,114,114]),'Q11':(124,[493,128,128,129,128],[113,114,114,114,114]),
      'Q19':(244,[485,127,127,127,126],[108,111,111,111,111]),'Q20':(364,[480,128,128,128,129],[104,113,113,113,113])}
XS=[8,510,655,800,945]
POS={}
for q,(y,ws,hs) in ROWS.items():
    for i,(x,w,h) in enumerate(zip(XS,ws,hs)):
        POS[q+('_stem' if i==0 else f'_opt{i}')]=[x,y,w,h]
TH={k:200 for k in POS}
# stems carry a darker Testbook watermark (~200-230) -> threshold 170
for q in ROWS: TH[q+'_stem']=170
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
