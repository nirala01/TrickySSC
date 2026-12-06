import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1100,370), im.size
# natural sizes (w, h) logged from the page; stem at x 8, options at x 520/665/810/955, row tops 4/124/244
ROWS={'Q8':(4,[488,127,127,129,127],[113,114,114,114,114]),'Q17':(124,[498,127,127,127,126],[106,111,111,111,111]),
      'Q18':(244,[461,128,128,128,129],[100,114,114,114,114])}
XS=[8,520,665,810,955]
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
