import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1000,605), im.size
POS={"Q6_stem":[8,4,360,69],"Q6_opt1":[390,4,127,112],"Q6_opt2":[535,4,127,112],"Q6_opt3":[680,4,129,112],"Q6_opt4":[825,4,127,112],"Q7_stem":[8,124,353,75],"Q7_opt1":[390,124,128,113],"Q7_opt2":[535,124,128,113],"Q7_opt3":[680,124,129,113],"Q7_opt4":[825,124,128,113],"Q17_stem":[8,244,346,68],"Q17_opt1":[390,244,127,111],"Q17_opt2":[535,244,127,111],"Q17_opt3":[680,244,127,111],"Q17_opt4":[825,244,126,111],"Q18_stem":[8,364,355,69],"Q18_opt1":[390,364,127,111],"Q18_opt2":[535,364,127,111],"Q18_opt3":[680,364,127,111],"Q18_opt4":[825,364,126,111],"Q19_stem":[8,484,352,74],"Q19_opt1":[390,484,127,112],"Q19_opt2":[535,484,78,68],"Q19_opt3":[680,484,126,112],"Q19_opt4":[825,484,128,112]}
# serif letters/digits (Q7), small hollow circles and arrow heads (Q17), thin small zigzags and dots of the colon marks in stems: greyscale, watermark only removed
GREY={'Q6_stem','Q7_stem','Q7_opt1','Q7_opt2','Q7_opt3','Q7_opt4','Q17_stem','Q17_opt1','Q17_opt2','Q17_opt3','Q17_opt4','Q18_stem','Q19_stem','Q19_opt2'}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
