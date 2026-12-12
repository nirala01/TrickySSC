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
cut(5, (95, 290, 450, 497), 'fig/Q41_stem.png', erase=[(500,460,530,478),(95,480,300,494)])
cut(10, (96, 648, 284, 842), 'fig/Q65_stem.png', keep_frame=True)
cut(10, (128, 858, 196, 925), 'fig/Q65_opt1.png')
cut(10, (520, 845, 588, 912), 'fig/Q65_opt2.png')
cut(10, (132, 922, 196, 988), 'fig/Q65_opt3.png')
cut(11, (58, 576, 138, 658), 'fig/Q69_stem.png', erase=[(125,645,138,658)])
cut(11, (92, 648, 172, 728), 'fig/Q69_opt1.png')
cut(11, (483, 645, 560, 722), 'fig/Q69_opt2.png')
cut(11, (92, 732, 172, 812), 'fig/Q69_opt3.png')
cut(11, (486, 732, 562, 808), 'fig/Q69_opt4.png', erase=[(486,770,498,790)])
cut(11, (60, 1078, 295, 1124), 'fig/Q71_stem.png')
cut(11, (93, 1138, 262, 1166), 'fig/Q71_opt1.png')
cut(11, (480, 1140, 652, 1166), 'fig/Q71_opt2.png', thr=100)
cut(11, (93, 1164, 262, 1192), 'fig/Q71_opt3.png')
cut(11, (478, 1164, 652, 1192), 'fig/Q71_opt4.png')
cut(12, (103, 208, 262, 328), 'fig/Q72_stem.png')
