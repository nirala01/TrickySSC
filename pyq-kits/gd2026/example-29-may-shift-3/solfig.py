# solution figure for Q47 (rhombus with its diagonals): drawn here, shipped in the figures docx under "Solution"
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
W,H=640,500
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
f=font(18); fs=font(15)
cx,cy=300,215; k=9.0                       # 1 cm -> 9 px; half-diagonals 20 cm (horizontal) and 21 cm (vertical)
A=(cx-20*k,cy); C=(cx+20*k,cy); B=(cx,cy-21*k); D=(cx,cy+21*k)
d.polygon([A,B,C,D],outline='black',fill=(235,235,235))
for p,q in [(A,B),(B,C),(C,D),(D,A)]: d.line([p,q],fill='black',width=3)
d.line([A,C],fill='black',width=2); d.line([B,D],fill='black',width=2)
s=12; d.line([(cx+s,cy),(cx+s,cy-s),(cx,cy-s)],fill='black',width=2)   # right-angle mark at O
d.text((A[0]-22,A[1]-10),'A',fill='black',font=f); d.text((C[0]+8,C[1]-10),'C',fill='black',font=f)
d.text((B[0]-6,B[1]-24),'B',fill='black',font=f); d.text((D[0]-6,D[1]+4),'D',fill='black',font=f)
d.text((cx-22,cy+4),'O',fill='black',font=f)
d.text((cx+50,cy+8),'OC = 20 cm',fill='black',font=fs)
d.text((cx+8,cy-70),'OB = 21 cm',fill='black',font=fs)
d.text((cx+100,cy-125),'side BC = 29 cm',fill='black',font=fs)
d.text((cx-140,cy+8),'AC = 40 cm',fill='black',font=fs)
d.text((30,H-70),'Side = 116 ÷ 4 = 29 cm;  OB = √(29² − 20²) = 21 cm;  BD = 42 cm',fill='black',font=fs)
d.text((30,H-42),'Area = ½ × 40 × 42 = 840 sq cm',fill='black',font=f)
os.makedirs(f'{HERE}/fig',exist_ok=True)
im.save(f'{HERE}/fig/Q47_sol.png'); print('solfig ok')
