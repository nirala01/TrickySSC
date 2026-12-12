from PIL import Image, ImageOps
import numpy as np
k = 200/110
def cut(page, box, out, thr=120, pad=10, keep_frame=False, erase=()):
    im = np.asarray(Image.open(f'hi/h-{page:02d}.png').convert('RGB')).astype(int)
    x0, y0, x1, y1 = (int(v*k) for v in box)
    a = im[y0:y1, x0:x1]
    dark = a.max(axis=2) < thr
    for (ex0, ey0, ex1, ey1) in erase:
        dark[max(0,int(ey0*k)-y0):max(0,int(ey1*k)-y0), max(0,int(ex0*k)-x0):max(0,int(ex1*k)-x0)] = False
    b = Image.fromarray(np.where(dark, 0, 255).astype('uint8'))
    bb = ImageOps.invert(b).getbbox(); b = b.crop(bb)
    ImageOps.expand(b, pad, 255).save(out)
cut(6, (110, 383, 318, 505), 'fig/Q19_stem.png')
cut(12, (78, 583, 172, 683), 'fig/Q47_stem.png')
cut(12, (76, 762, 162, 834), 'fig/Q48_stem.png')
cut(12, (124, 830, 166, 870), 'fig/Q48_opt1.png')
cut(12, (309, 826, 350, 870), 'fig/Q48_opt2.png')
cut(12, (492, 826, 538, 870), 'fig/Q48_opt3.png')
cut(12, (664, 824, 708, 868), 'fig/Q48_opt4.png')
cut(13, (110, 938, 197, 1004), 'fig/Q55_stem.png')
cut(13, (172, 1012, 246, 1100), 'fig/Q55_opt1.png')
cut(13, (340, 1020, 420, 1094), 'fig/Q55_opt2.png')
cut(13, (520, 1010, 603, 1094), 'fig/Q55_opt3.png', thr=90)
cut(13, (703, 1015, 784, 1094), 'fig/Q55_opt4.png')
