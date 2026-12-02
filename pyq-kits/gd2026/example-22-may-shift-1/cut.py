import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1020,605), im.size
POS={"Q6_stem":[8,4,369,72],"Q6_opt1":[390,4,127,114],"Q6_opt2":[535,4,127,114],"Q6_opt3":[680,4,129,114],"Q6_opt4":[825,4,127,114],"Q7_stem":[8,124,349,69],"Q7_opt1":[390,124,128,114],"Q7_opt2":[535,124,89,70],"Q7_opt3":[680,124,129,114],"Q7_opt4":[825,124,77,76],"Q17_stem":[8,244,345,70],"Q17_opt1":[390,244,127,111],"Q17_opt2":[535,244,127,111],"Q17_opt3":[680,244,127,111],"Q17_opt4":[825,244,126,111],"Q18_stem":[8,364,335,76],"Q18_opt1":[390,364,127,111],"Q18_opt2":[535,364,127,111],"Q18_opt3":[680,364,127,111],"Q18_opt4":[825,364,126,111],"Q19_stem":[8,484,337,72],"Q19_opt1":[390,484,128,114],"Q19_opt2":[535,484,128,114],"Q19_opt3":[680,484,128,114],"Q19_opt4":[825,484,129,114]}
GREY={'Q7_stem','Q7_opt1','Q7_opt2','Q7_opt3','Q7_opt4','Q17_stem','Q18_stem','Q19_stem'}   # serif letters / small hollow marks: greyscale, watermark only removed
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
