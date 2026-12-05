import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1120,480), im.size
POS={"Q10_stem":[8,4,494,112],"Q10_opt1":[520,4,127,112],"Q10_opt2":[665,4,127,112],"Q10_opt3":[810,4,129,112],"Q10_opt4":[955,4,127,112],"Q11_stem":[8,124,498,117],"Q11_opt1":[520,124,111,107],"Q11_opt2":[665,124,128,113],"Q11_opt3":[810,124,129,113],"Q11_opt4":[955,124,128,113],"Q19_stem":[8,248,464,102],"Q19_opt1":[520,248,128,113],"Q19_opt2":[665,248,128,114],"Q19_opt3":[810,248,129,114],"Q19_opt4":[955,248,129,114],"Q20_stem":[8,366,472,102],"Q20_opt1":[520,366,127,111],"Q20_opt2":[665,366,126,111],"Q20_opt3":[810,366,126,111],"Q20_opt4":[955,366,127,111]}
TH={k:200 for k in POS}
# Q11/Q19 stems carry a darker watermark (~200-215) -> threshold 170
TH['Q11_stem']=170; TH['Q19_stem']=170
# Q20: the dots move one quadrant clockwise each step (lower-left, upper-left, upper-right, lower-right) and the line
# alternates \ / -> figure 5 = "\" with five dots lower-left, which sat in slot 3; official key B (en/hi/gu all B)
# -> option 2 and option 3 images swapped so the key letter stays B
SWAP={'Q20_opt2':'Q20_opt3','Q20_opt3':'Q20_opt2'}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
