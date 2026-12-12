from PIL import Image, ImageOps
import numpy as np
k = 200/110
def cut(page, box, out, thr=120, pad=10, keep_frame=False):
    im = np.asarray(Image.open(f'hi/h-{page:02d}.png').convert('RGB')).astype(int)
    x0, y0, x1, y1 = (int(v*k) for v in box)
    a = im[y0:y1, x0:x1]
    dark = a.max(axis=2) < thr
    b = Image.fromarray(np.where(dark, 0, 255).astype('uint8'))
    bb = ImageOps.invert(b).getbbox(); b = b.crop(bb)
    ImageOps.expand(b, pad, 255).save(out)
cut(3, (50, 178, 242, 346), 'fig/Q8_stem.png')
cut(3, (113, 343, 193, 428), 'fig/Q8_opt1.png')
cut(3, (288, 347, 370, 428), 'fig/Q8_opt2.png')
cut(3, (468, 349, 552, 431), 'fig/Q8_opt3.png')
cut(3, (655, 343, 741, 423), 'fig/Q8_opt4.png')
cut(3, (55, 665, 218, 790), 'fig/Q10_stem.png')
cut(15, (168, 722, 425, 862), 'fig/Q122_stem.png')
