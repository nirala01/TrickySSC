import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1000,380), im.size
POS={"Q18_stem":[8,4,346,73],"Q18_opt1":[390,4,127,111],"Q18_opt2":[535,4,127,111],"Q18_opt3":[680,4,127,111],"Q18_opt4":[825,4,126,111],"Q19_stem":[8,130,340,80],"Q19_opt1":[390,130,128,113],"Q19_opt2":[535,130,128,113],"Q19_opt3":[680,130,128,113],"Q19_opt4":[825,130,128,113],"Q20_stem":[8,256,356,75],"Q20_opt1":[390,256,128,114],"Q20_opt2":[535,256,128,114],"Q20_opt3":[680,256,128,114],"Q20_opt4":[825,256,128,113]}
GREY={'Q18_stem','Q19_stem','Q19_opt1','Q19_opt2','Q19_opt3','Q19_opt4','Q20_stem'}   # thin strokes / serif letters / small hollow triangles: greyscale, watermark only removed
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
