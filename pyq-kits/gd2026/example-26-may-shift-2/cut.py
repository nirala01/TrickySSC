import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1020,490), im.size
POS={"Q10_stem":[8,4,311,74],"Q10_opt1":[400,4,127,112],"Q10_opt2":[545,4,127,112],"Q10_opt3":[690,4,129,112],"Q10_opt4":[835,4,127,112],"Q11_stem":[8,124,320,68],"Q11_opt1":[400,124,128,113],"Q11_opt2":[545,124,128,113],"Q11_opt3":[690,124,129,113],"Q11_opt4":[835,124,128,113],"Q19_stem":[8,244,359,75],"Q19_opt1":[400,244,127,111],"Q19_opt2":[545,244,127,111],"Q19_opt3":[690,244,127,111],"Q19_opt4":[835,244,126,111],"Q20_stem":[8,364,364,77],"Q20_opt1":[400,364,128,114],"Q20_opt2":[545,364,128,114],"Q20_opt3":[690,364,128,114],"Q20_opt4":[835,364,129,114]}
# all figures: threshold 200; Q10 stem 235 (keeps the dots of the ÷ sign); Q19/Q20 stems 170 (their watermark is darker, up to ~215)
TH={k:200 for k in POS}; TH['Q10_stem']=235; TH['Q19_stem']=170; TH['Q20_stem']=170
SWAP={}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h)).point(lambda p,t=TH[k]:255 if p>t else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
