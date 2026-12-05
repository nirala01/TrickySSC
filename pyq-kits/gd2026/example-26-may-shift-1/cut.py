import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1200,490), im.size
POS={"Q17_stem":[8,4,455,97],"Q17_opt1":[490,4,127,111],"Q17_opt2":[635,4,127,111],"Q17_opt3":[780,4,127,111],"Q17_opt4":[925,4,126,111],"Q18_stem":[8,124,450,94],"Q18_opt1":[490,124,94,93],"Q18_opt2":[635,124,99,96],"Q18_opt3":[780,124,128,113],"Q18_opt4":[925,124,129,113],"Q19_stem":[8,244,447,90],"Q19_opt1":[490,244,128,113],"Q19_opt2":[635,244,128,113],"Q19_opt3":[780,244,128,113],"Q19_opt4":[925,244,129,113],"Q20_stem":[8,364,448,91],"Q20_opt1":[490,364,128,114],"Q20_opt2":[635,364,128,114],"Q20_opt3":[780,364,93,92],"Q20_opt4":[925,364,129,114]}
# Q17 (thick symbols): threshold 200; Q18 (serif letters, small hollow squares), Q19 (small hollow triangles), Q20 (serif letters): greyscale with the watermark removed
GREY={k for k in POS if not k.startswith('Q17')}
SWAP={}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
