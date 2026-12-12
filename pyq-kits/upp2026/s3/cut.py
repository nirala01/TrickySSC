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
cut(13, (128, 288, 378, 468), 'fig/Q70_stem.png', erase=[(335, 280, 380, 324), (128, 280, 150, 296)])
cut(15, (68, 305, 205, 378), 'fig/Q79_stem.png')
cut(15, (98, 385, 228, 470), 'fig/Q79_opt1.png')
cut(15, (292, 378, 400, 500), 'fig/Q79_opt2.png', erase=[(292, 486, 400, 500)])
cut(15, (470, 380, 568, 482), 'fig/Q79_opt3.png')
cut(15, (648, 380, 748, 478), 'fig/Q79_opt4.png')
cut(16, (148, 545, 285, 683), 'fig/Q86_stem.png')
cut(16, (183, 680, 252, 755), 'fig/Q86_opt1.png')
cut(16, (368, 678, 442, 752), 'fig/Q86_opt2.png')
cut(16, (563, 676, 637, 750), 'fig/Q86_opt3.png')
cut(16, (763, 673, 838, 748), 'fig/Q86_opt4.png')
