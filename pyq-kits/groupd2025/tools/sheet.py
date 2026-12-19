# contact sheet of a shift's figures for a visual check: sheet.py <fig dir> <out.png>
import sys, glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/*.png'), key=lambda f: (int(os.path.basename(f)[1:].split('_')[0]), f)); x = y = rh = 0; W = 1500
I = [(os.path.basename(f), Image.open(f).convert('RGB')) for f in fs]; I = [(n, i.resize((int(i.width * min(1, 480 / i.width)), int(i.height * min(1, 480 / i.width))))) for n, i in I]
pos = []
for n, i in I:
    if x + i.width + 12 > W: x, y, rh = 0, y + rh + 30, 0
    pos.append((x, y)); x += i.width + 12; rh = max(rh, i.height)
c = Image.new('RGB', (W, y + rh + 30), '#cde'); d = ImageDraw.Draw(c)
for (n, i), (a, b) in zip(I, pos): d.text((a, b), n, fill='red'); c.paste(i, (a, b + 14))
c.save(sys.argv[2])
