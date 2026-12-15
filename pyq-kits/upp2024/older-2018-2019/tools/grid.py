import sys
from PIL import Image, ImageDraw
d,p,side=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); y0,y1=float(sys.argv[4]),float(sys.argv[5])
im=Image.open(f'{d}/ocr/r-{p:02d}-{side}.png').convert('RGB'); w,h=im.size
c=im.crop((0,int(h*y0),w,int(h*y1))); dr=ImageDraw.Draw(c)
for i in range(1,20):
    x=int(w*i/20); dr.line([(x,0),(x,c.size[1])],fill=(255,0,0) if i%5==0 else (255,180,180),width=2)
    dr.text((x+3,3),f'{i/20:.2f}',fill=(255,0,0))
step=0.01
yy=y0
while yy<y1:
    y=int((yy-y0)*h); dr.line([(0,y),(w,y)],fill=(0,0,255) if round(yy*100)%5==0 else (180,180,255),width=1)
    if round(yy*100)%5==0: dr.text((3,y+2),f'{yy:.2f}',fill=(0,0,255))
    yy+=step
s=1400/max(c.size); c=c.resize((int(c.size[0]*s),int(c.size[1]*s))); c.save('/tmp/grid.png')
