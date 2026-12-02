import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1090,380), im.size
POS={"Q18_stem":[8,4,366,81],"Q18_opt1":[510,4,127,112],"Q18_opt2":[655,4,127,112],"Q18_opt3":[800,4,127,112],"Q18_opt4":[945,4,126,112],"Q19_stem":[8,130,348,68],"Q19_opt1":[510,130,126,112],"Q19_opt2":[655,130,126,112],"Q19_opt3":[800,130,128,112],"Q19_opt4":[945,130,127,112],"Q20_stem":[8,256,487,106],"Q20_opt1":[510,256,128,113],"Q20_opt2":[655,256,128,113],"Q20_opt3":[800,256,128,113],"Q20_opt4":[945,256,129,113]}
GREY={'Q18_stem'}   # small corner marks in a 366x81 stem: greyscale, watermark only removed
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{k}.png')
print('cut',len(POS))
