# solution figure for Q45 (path inside a square): drawn here, shipped in the figures docx under "Solution"
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
W,H=640,480
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
f=font(18); fs=font(15)
x0,y0,S=80,30,320          # outer square 9 cm -> 320 px
w=round(S*0.5/9*2.2)        # path drawn wider than scale so it is visible (marked "0.5 cm")
d.rectangle([x0,y0,x0+S,y0+S],fill=(200,200,200),outline='black',width=3)
d.rectangle([x0+w,y0+w,x0+S-w,y0+S-w],fill='white',outline='black',width=2)
d.text((x0+S/2-60,y0+S/2-28),'Inner square',fill='black',font=f)
d.text((x0+S/2-62,y0+S/2-4),'side 9 − 1 = 8 cm',fill='black',font=fs)
d.text((x0+S/2-62,y0+S/2+18),'area 8 × 8 = 64',fill='black',font=fs)
# outer side label
d.line([x0,y0+S+22,x0+S,y0+S+22],fill='black',width=2)
for xx in (x0,x0+S): d.line([xx,y0+S+14,xx,y0+S+30],fill='black',width=2)
d.text((x0+S/2-30,y0+S+30),'9 cm',fill='black',font=f)
# path width label
d.line([x0+S-w//2,y0+w//2+30,x0+S+40,y0+60],fill='black',width=1)
d.text((x0+S+44,y0+50),'path 0.5 cm wide',fill='black',font=fs)
d.text((x0+S+44,y0+70),'(shaded)',fill='black',font=fs)
d.text((14,y0+S/2-10),'9 cm',fill='black',font=f)
d.text((x0,H-50),'Path area = 81 − 64 = 17 sq cm',fill='black',font=f)
os.makedirs(f'{HERE}/fig',exist_ok=True)
im.save(f'{HERE}/fig/Q45_sol.png'); print('solfig ok')
