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
cut(7, (84, 826, 232, 958), 'fig/Q63_stem.png')
cut(8, (139, 863, 216, 938), 'fig/Q69_stem.png')
cut(8, (166, 940, 239, 1022), 'fig/Q69_opt1.png')
cut(8, (530, 942, 620, 1037), 'fig/Q69_opt2.png')
cut(8, (160, 1040, 262, 1132), 'fig/Q69_opt3.png')
cut(8, (527, 1041, 620, 1131), 'fig/Q69_opt4.png')
cut(9, (100, 224, 235, 374), 'fig/Q71_stem.png')
cut(9, (103, 510, 242, 632), 'fig/Q72_stem.png')
cut(9, (127, 634, 195, 698), 'fig/Q72_opt1.png')
cut(9, (316, 642, 382, 701), 'fig/Q72_opt2.png')
cut(9, (505, 650, 565, 713), 'fig/Q72_opt3.png')
cut(9, (680, 653, 742, 713), 'fig/Q72_opt4.png')
cut(17, (68, 403, 225, 533), 'fig/Q124_stem.png')
cut(19, (80, 299, 352, 454), 'fig/Q131_stem.png', erase=((280, 299, 352, 306),))
