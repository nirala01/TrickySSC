import os
from PIL import Image, ImageOps
HERE=os.path.dirname(os.path.abspath(__file__))
im=Image.open(f'{HERE}/raw/shot.png').convert('L')
assert im.size==(1000,380), im.size
POS={"Q18_stem":[8,4,354,73],"Q18_opt1":[390,4,127,111],"Q18_opt2":[535,4,74,70],"Q18_opt3":[680,4,127,111],"Q18_opt4":[825,4,126,111],"Q19_stem":[8,130,342,69],"Q19_opt1":[390,130,126,111],"Q19_opt2":[535,130,126,111],"Q19_opt3":[680,130,128,111],"Q19_opt4":[825,130,127,111],"Q20_stem":[8,256,339,73],"Q20_opt1":[390,256,127,111],"Q20_opt2":[535,256,127,111],"Q20_opt3":[680,256,127,111],"Q20_opt4":[825,256,126,111]}
GREY={k for k in POS if k.startswith('Q19') or k.startswith('Q20') or k=='Q18_stem'}   # small hollow marks: greyscale, watermark only removed
os.makedirs(f'{HERE}/fig',exist_ok=True)
for k,(x,y,w,h) in POS.items():
    c=im.crop((x,y,x+w,y+h))
    c=c.point(lambda p:255 if p>215 else p) if k in GREY else c.point(lambda p:255 if p>200 else 0)
    c.save(f'{HERE}/fig/{k}.png')
# Q18 option 2 in the source is a 74x70 shrunken COPY of option 1 (same figure twice) -> replaced by option 1 mirrored left-right
# (filled pin on the left, hollow pin on the right, both sticks up): a distinct wrong option; key D unchanged
ImageOps.mirror(Image.open(f'{HERE}/fig/Q18_opt1.png')).save(f'{HERE}/fig/Q18_opt2.png')
print('cut',len(POS))
