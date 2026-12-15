# usage: figdocx.py <shift_dir> <prefix> "<title>" ; figures from <dir>/fig : Qn_stem.png, Qn_opt1..4.png
import sys, os, re
from docx import Document
from docx.shared import Inches
from PIL import Image
D, P, T = sys.argv[1:4]
fd = f'{D}/fig'; qs = sorted({int(re.match(r'Q(\d+)_', f).group(1)) for f in os.listdir(fd) if re.match(r'Q\d+_(stem|opt\d)\.png$', f)})
def pic(p, maxw):
    w, h = Image.open(p).size; d.add_paragraph().add_run().add_picture(p, width=Inches(min(maxw, w / 160)))
d = Document(); d.add_paragraph(T)
for q in qs:
    d.add_paragraph(f'Q.{q}')
    if os.path.exists(f'{fd}/Q{q}_stem.png'):
        d.add_paragraph('[figure]'); pic(f'{fd}/Q{q}_stem.png', 4.5)
    if os.path.exists(f'{fd}/Q{q}_opt1.png'):
        for i in range(1, 5):
            if os.path.exists(f'{fd}/Q{q}_opt{i}.png'):
                d.add_paragraph(f'Figure {i}'); pic(f'{fd}/Q{q}_opt{i}.png', 1.4)
os.makedirs(f'{D}/out', exist_ok=True); d.save(f'{D}/out/{P}-figures.docx'); print('docx', qs)
