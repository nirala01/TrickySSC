import sys
from PIL import Image
d,p,side=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
im=Image.open(f'{d}/ocr/r-{p:02d}-{side}.png')
w,h=im.size; im=im.crop((0,int(h*0.07),w,int(h*0.95)))
s=1500/im.size[1]; im=im.resize((int(im.size[0]*s),1500)); im.save('/tmp/half.png')
