from docx import Document
from docx.shared import Inches
import os
HERE=os.path.dirname(os.path.abspath(__file__))
P='ssc-gd-2026-29-may-shift-3'
d=Document()
d.add_paragraph('SSC GD Constable 2026 – 29 May 2026 – Shift 3 – Figures')
for q in [10,11,19,20]:
    d.add_paragraph(f'Q.{q}')
    d.add_paragraph('[figure]'); d.add_paragraph().add_run().add_picture(f'{HERE}/fig/Q{q}_stem.png',width=Inches(4.5))
    for i in range(1,5):
        d.add_paragraph(f'Figure {i}'); d.add_paragraph().add_run().add_picture(f'{HERE}/fig/Q{q}_opt{i}.png',width=Inches(1.3))
# solution figures (uploader: a "Solution" line, then the picture -> solutionImage)
for q in [47]:
    d.add_paragraph(f'Q.{q}')
    d.add_paragraph('Solution'); d.add_paragraph().add_run().add_picture(f'{HERE}/fig/Q{q}_sol.png',width=Inches(3.6))
d.save(f'{HERE}/out/{P}-figures.docx'); print('ok')
