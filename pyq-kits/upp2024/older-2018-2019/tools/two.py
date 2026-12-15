import sys
from PIL import Image
d=sys.argv[1]; specs=sys.argv[2:]  # page:side
ims=[]
for sp in specs:
    p,s=map(int,sp.split(':'))
    im=Image.open(f'{d}/ocr/r-{p:02d}-{s}.png'); w,h=im.size
    im=im.crop((0,int(h*0.09),w,int(h*0.93)))
    # trim blank margins
    from PIL import ImageOps
    bb=ImageOps.invert(im.convert('L')).point(lambda v:255 if v>80 else 0).getbbox()
    if bb: im=im.crop((max(bb[0]-10,0),0,min(bb[2]+10,w),im.size[1]))
    sc=1550/im.size[1]; ims.append(im.resize((int(im.size[0]*sc),1550)))
W=sum(i.size[0] for i in ims)+10*len(ims); c=Image.new('L',(W,1550),255); x=0
for i in ims: c.paste(i,(x,0)); x+=i.size[0]+10
c.save('/tmp/two.png'); print(c.size)
