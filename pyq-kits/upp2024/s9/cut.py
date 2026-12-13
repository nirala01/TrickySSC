# Figures for 23 Aug Shift 2 come from screenshots of the Testbook online test (shots/s1-s5.jpg, 1366 px wide).
from PIL import Image
import os
D = '/home/claude/upp24/s9'
os.makedirs(f'{D}/fig', exist_ok=True)
def cut(shot, box, name, pad=8):
    im = Image.open(f'{D}/shots/{shot}.jpg').convert('L').crop(box)
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    o = Image.new('L', (im.width + 2 * pad, im.height + 2 * pad), 255); o.paste(im, (pad, pad)); o.save(f'{D}/fig/{name}.png')
J = {}
def opts(q, s, boxes):
    for i, b in enumerate(boxes, 1): J[f'Q{q}_opt{i}'] = (s, b)
J['Q1_stem'] = ('s1', (33, 25, 176, 168))
J['Q2_stem'] = ('s1', (33, 205, 490, 286)); opts(2, 's1', [(499, 205, 579, 286), (589, 205, 668, 286), (679, 205, 758, 286), (768, 205, 848, 286)])
J['Q3_stem'] = ('s1', (33, 323, 390, 404)); opts(3, 's1', [(400, 323, 479, 404), (489, 323, 568, 404), (579, 323, 658, 404), (668, 323, 748, 404)])
J['Q4_stem'] = ('s1', (33, 441, 191, 525))
J['Q12_stem'] = ('s5', (41, 33, 396, 113)); opts(12, 's5', [(405, 33, 486, 113), (495, 33, 576, 113), (584, 33, 665, 113), (674, 33, 755, 113)])
J['Q17_stem'] = ('s5', (41, 151, 151, 287)); opts(17, 's5', [(226, 151, 306, 231), (383, 151, 463, 231), (546, 151, 627, 232), (705, 151, 786, 232)])
J['Q59_stem'] = ('s2', (41, 204, 269, 411))
J['Q138_stem'] = ('s3', (49, 28, 446, 130)); opts(138, 's3', [(454, 28, 492, 76), (499, 28, 535, 73), (542, 28, 578, 76), (584, 28, 620, 74)])
J['Q140_stem'] = ('s3', (49, 167, 367, 268)); opts(140, 's3', [(376, 167, 456, 248), (466, 167, 546, 248), (556, 167, 636, 248), (646, 167, 726, 248)])
J['Q142_stem'] = ('s4', (49, 60, 201, 268))
opts(149, 's4', [(49, 304, 131, 385), (139, 304, 220, 385), (229, 304, 310, 385), (319, 304, 399, 385)])
J['Q150_stem'] = ('s4', (49, 422, 369, 630))
for k, (s, b) in J.items(): cut(s, b, k)
