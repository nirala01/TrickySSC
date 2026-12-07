import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1290,510), im.size
# natural sizes (w, h) logged from the page; stem at x 8, options at x 690/835/980/1125, row tops 4/124/244/390
# (wider layout than before: the Q19 stem is 662x138 and the Q11 stem 528 px wide); the Q3 option C image (7x10 px "R") sat at x 1270
ROWS={'Q10':(4,[497,127,127,129,127],[114,114,114,114,114]),'Q11':(124,[528,128,128,129,128],[102,114,114,114,114]),
      'Q19':(244,[662,126,126,126,127],[138,112,112,112,112]),'Q20':(390,[481,128,128,128,129],[104,114,114,114,114])}
XS=[8,690,835,980,1125]
POS={}
for q,(y,ws,hs) in ROWS.items():
    for i,(x,w,h) in enumerate(zip(XS,ws,hs)):
        POS[q+('_stem' if i==0 else f'_opt{i}')]=[x,y,w,h]
# Q11: the rule (every letter-number pair swaps places) gives U5 / 8 over X / V over 6 / 7W, which sat in option slot 3; the official
# key (en/hi/gu) is B, so the option 2 and 3 images are swapped and the key stays B
POS['Q11_opt2'],POS['Q11_opt3']=POS['Q11_opt3'],POS['Q11_opt2']
TH={k:200 for k in POS}
for q in ROWS: TH[q+'_stem']=170   # stems carry a darker Testbook watermark
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
