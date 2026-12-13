# Figures for 31 Aug Shift 2 come from screenshots of the Testbook online test (shots/s1-s3.jpg, 1366 px wide).
from PIL import Image
import os
D = '/home/claude/upp24/s10'
os.makedirs(f'{D}/fig', exist_ok=True)
def cut(shot, box, name, pad=8):
    im = Image.open(f'{D}/shots/{shot}.jpg').convert('L').crop(box)
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).point(lambda p: 255 if p > 200 else (0 if p < 110 else p))
    bb = Image.eval(im, lambda p: 255 - p).getbbox()
    if bb: im = im.crop(bb)
    o = Image.new('L', (im.width + 2 * pad, im.height + 2 * pad), 255); o.paste(im, (pad, pad)); o.save(f'{D}/fig/{name}.png')
J = {}
def opts(q, s, boxes):
    for i, b in enumerate(boxes, 1): J[f'Q{q}_opt{i}'] = (s, b)
J['Q5_stem'] = ('s1', (12, 48, 264, 127)); opts(5, 's1', [(276, 48, 353, 112), (365, 48, 434, 111), (446, 48, 511, 114), (523, 48, 587, 116)])
J['Q10_stem'] = ('s1', (12, 190, 106, 290)); opts(10, 's1', [(118, 190, 184, 246), (196, 190, 257, 241), (269, 190, 331, 255)])
J['Q15_stem'] = ('s1', (12, 353, 399, 439))
J['Q43_stem'] = ('s1', (12, 502, 124, 578)); opts(43, 's1', [(136, 502, 208, 557), (220, 502, 279, 559), (291, 502, 351, 556)])
J['Q44_stem'] = ('s2', (12, 52, 387, 156)); opts(44, 's2', [(399, 52, 494, 132), (506, 52, 602, 138), (614, 52, 701, 140), (713, 52, 798, 144)])
J['Q50_stem'] = ('s2', (12, 220, 209, 377))
J['Q53_stem'] = ('s3', (12, 99, 203, 167))
J['Q54_stem'] = ('s3', (12, 231, 523, 337)); opts(54, 's3', [(535, 231, 620, 308), (632, 231, 717, 300), (729, 231, 808, 312), (820, 231, 911, 309)])
J['Q98_stem'] = ('s3', (12, 400, 388, 626))
for k, (s, b) in J.items(): cut(s, b, k)
