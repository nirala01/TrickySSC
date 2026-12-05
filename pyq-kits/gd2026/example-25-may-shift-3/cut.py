import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1200,380), im.size
POS={"Q18_stem":[8,4,368,81],"Q18_opt1":[490,4,127,111],"Q18_opt2":[635,4,127,111],"Q18_opt3":[780,4,127,111],"Q18_opt4":[925,4,126,111],"Q19_stem":[8,130,361,77],"Q19_opt1":[490,130,128,113],"Q19_opt2":[635,130,99,92],"Q19_opt3":[780,130,128,113],"Q19_opt4":[925,130,129,113],"Q20_stem":[8,256,460,94],"Q20_opt1":[490,256,128,114],"Q20_opt2":[635,256,128,114],"Q20_opt3":[780,256,128,114],"Q20_opt4":[925,256,129,114]}
# Q18 options: threshold 200; Q18 stem (small pins), all of Q19 (serif letters) and Q20: greyscale with the watermark removed
GREY={k for k in POS if not k.startswith('Q18_opt')}
SWAP={}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
