import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1000,380), im.size
POS={"Q18_stem":[8,4,337,77],"Q18_opt1":[365,4,127,111],"Q18_opt2":[506,4,127,111],"Q18_opt3":[647,4,127,111],"Q18_opt4":[788,4,126,111],"Q19_stem":[8,127,409,90],"Q19_opt1":[437,127,87,89],"Q19_opt2":[538,127,86,88],"Q19_opt3":[638,127,85,85],"Q19_opt4":[737,127,88,87],"Q20_stem":[8,229,405,86],"Q20_opt1":[433,229,91,92],"Q20_opt2":[538,229,128,114],"Q20_opt3":[680,229,128,114],"Q20_opt4":[822,229,87,86]}
# Q18 options: threshold 200; small marks (Q18 stem, all of Q19) and serif letters (Q20): greyscale with the watermark removed
GREY={k for k in POS if not k.startswith('Q18_opt')}
SWAP={}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
