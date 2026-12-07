# solution figure for Q46 (rhombus with its diagonals): drawn here, shipped in the figures docx under "Solution"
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
cx,cy=300,200; k=10.0                      # 1 cm -> 10 px; half-diagonals 16 cm (horizontal) and 12 cm (vertical)
A=(cx-16*k,cy); C=(cx+16*k,cy); B=(cx,cy-12*k); D=(cx,cy+12*k)
d.polygon([A,B,C,D],outline='black',fill=(235,235,235))
for p,q in [(A,B),(B,C),(C,D),(D,A)]: d.line([p,q],fill='black',width=3)
d.line([A,C],fill='black',width=2); d.line([B,D],fill='black',width=2)
s=12; d.line([(cx+s,cy),(cx+s,cy-s),(cx,cy-s)],fill='black',width=2)   # right-angle mark at O
d.text((A[0]-22,A[1]-10),'A',fill='black',font=f); d.text((C[0]+8,C[1]-10),'C',fill='black',font=f)
d.text((B[0]-6,B[1]-24),'B',fill='black',font=f); d.text((D[0]-6,D[1]+4),'D',fill='black',font=f)
d.text((cx-22,cy+4),'O',fill='black',font=f)
d.text((cx+30,cy+8),'OC = 16 cm',fill='black',font=fs)
d.text((cx-96,cy-42),'OB = 12 cm',fill='black',font=fs)
d.text((cx+95,cy-95),'side BC = 20 cm',fill='black',font=fs)
d.text((30,H-135),'Diagonals: BD = 24 cm (given), AC = 32 cm',fill='black',font=fs)
d.text((30,H-100),'Area = ½ × d1 × d2  →  384 = ½ × 24 × d2  →  d2 = 32 cm',fill='black',font=fs)
d.text((30,H-70),'Halves: 24 ÷ 2 = 12 cm and 32 ÷ 2 = 16 cm',fill='black',font=fs)
d.text((30,H-42),'Side = √(12² + 16²) = √400 = 20 cm',fill='black',font=f)
os.makedirs(f'{HERE}/fig',exist_ok=True)
im.save(f'{HERE}/fig/Q46_sol.png'); print('solfig ok')
