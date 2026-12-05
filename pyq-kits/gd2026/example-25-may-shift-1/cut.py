import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1000,380), im.size
POS={"Q18_stem":[8,4,345,69],"Q18_opt1":[383,4,126,112],"Q18_opt2":[527,4,126,111],"Q18_opt3":[671,4,126,111],"Q18_opt4":[815,4,127,111],"Q19_stem":[8,126,358,79],"Q19_opt1":[396,126,128,113],"Q19_opt2":[542,126,128,113],"Q19_opt3":[688,126,128,113],"Q19_opt4":[834,126,129,113],"Q20_stem":[8,249,345,76],"Q20_opt1":[383,249,128,113],"Q20_opt2":[529,249,128,113],"Q20_opt3":[675,249,90,77],"Q20_opt4":[783,249,83,82]}
# serif letters (Q19, Q20) and the small pins of the Q18 stem: greyscale with the watermark removed; Q18 options threshold 200
GREY={k for k in POS if not k.startswith('Q18_opt')}
# Q19: the official key is option 1, but the rule gives the source's option 3 (A C / K B D / H E) -> the two images are SWAPPED so key A is right
SWAP={'Q19_opt1':'Q19_opt3','Q19_opt3':'Q19_opt1'}
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{SWAP.get(k,k)}.png')
print('cut',len(POS))
