import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1060,490), im.size
POS={"Q17_stem":[8,4,455,96],"Q17_opt1":[480,4,128,112],"Q17_opt2":[625,4,128,112],"Q17_opt3":[770,4,127,112],"Q17_opt4":[915,4,126,112],"Q18_stem":[8,124,450,89],"Q18_opt1":[480,124,128,113],"Q18_opt2":[625,124,128,113],"Q18_opt3":[770,124,128,113],"Q18_opt4":[915,124,129,113],"Q19_stem":[8,244,453,96],"Q19_opt1":[480,244,128,113],"Q19_opt2":[625,244,128,113],"Q19_opt3":[770,244,128,113],"Q19_opt4":[915,244,129,113],"Q20_stem":[8,364,452,93],"Q20_opt1":[480,364,128,113],"Q20_opt2":[625,364,128,113],"Q20_opt3":[770,364,128,113],"Q20_opt4":[915,364,129,113]}
TH={k:200 for k in POS}
# GREYSCALE with only the watermark removed (p > 215 -> white) where a hard threshold would break thin serif letters
GREY={'Q18_stem','Q18_opt1','Q18_opt2','Q18_opt3','Q18_opt4','Q20_stem','Q20_opt1','Q20_opt2','Q20_opt3','Q20_opt4'}
# Q18: the rule (shift down, reverse, shift down, reverse) gives L H / K J / F G, which was in slot 2; official key A
# (en/hi/gu all A) -> option 1 and option 2 images swapped so the key letter stays A
SWAP={'Q18_opt1':'Q18_opt2','Q18_opt2':'Q18_opt1'}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
