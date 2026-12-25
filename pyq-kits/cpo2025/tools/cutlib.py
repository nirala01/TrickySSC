# cut(page_png, (x0,y0,x1,y1) in 1250-px-wide page coordinates, out_png, erase=[boxes]) ; grid(opts, out) builds the labelled 2x2 grid
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def cut(page, box, out, erase=(), th=150, pad=8, width=None, rot=0):
    im = Image.open(page).convert('L'); s = im.width / 1250
    d = ImageDraw.Draw(im)
    for e in erase: d.rectangle([v * s for v in e], fill=255)
    c = im.crop([int(v * s) for v in box])
    if rot: c = c.rotate(rot, expand=True, fillcolor=255, resample=Image.BICUBIC)
    c = c.point(lambda p: 255 if p > th else int(p * .6))
    bb = Image.eval(c, lambda p: 255 if p < 128 else 0).getbbox(); c = c.crop(bb)
    if width: c = c.resize((width, round(c.height * width / c.width)), Image.LANCZOS)
    o = Image.new('L', (c.width + 2 * pad, c.height + 2 * pad), 255); o.paste(c, (pad, pad)); o.save(out); print(out, o.size)
def grid(stem, opts, out):
    f = ImageFont.truetype('DejaVuSans-Bold.ttf', 26); I = [Image.open(o).convert('L') for o in opts]
    w = max(i.width for i in I) + 60; h = max(i.height for i in I) + 24
    st = Image.open(stem).convert('L') if stem else None; top = st.height + 20 if st else 0
    c = Image.new('L', (max(2 * w, st.width if st else 0), top + 2 * h), 255); d = ImageDraw.Draw(c)
    if st: c.paste(st, (0, 0))
    for k, i in enumerate(I):
        x, y = (k % 2) * w, top + (k // 2) * h; d.text((x + 6, y + h // 2 - 16), f'{k+1}.', font=f, fill=0); c.paste(i, (x + 50, y + (h - i.height) // 2))
    c.save(out); print(out, c.size)
# pic(): cut a figure from a picture taken out of the PDF with `pdfimages -p -j` (these carry no watermark).
#   box in the picture's own pixels; up = enlargement; lines go to clean black on white; erase = boxes painted white
def pic(src, box, out, up=2, erase=(), lo=90, hi=190, pad=10, trim=True, blur=0):
    im = Image.open(src).convert('L'); d = ImageDraw.Draw(im)
    for e in erase: d.rectangle(e, fill=255)
    c = im.crop(box) if box else im
    c = c.resize((c.width * up, c.height * up), Image.LANCZOS)
    if blur: c = c.filter(ImageFilter.GaussianBlur(blur))      # smooths a rough scan
    c = c.point(lambda p: 0 if p < lo else 255 if p > hi else int((p - lo) * 255 / (hi - lo)))
    if trim:
        bb = Image.eval(c, lambda p: 255 if p < 128 else 0).getbbox(); c = c.crop(bb)
    o = Image.new('L', (c.width + 2 * pad, c.height + 2 * pad), 255); o.paste(c, (pad, pad))
    if out: o.save(out); print(out, o.size)
    return o
# stack(): pictures one below the other (left aligned) with optional labels [(x, y, text)] in final pixels
def stack(ims, out, gap=24, labels=(), size=30):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    c = Image.new('L', (w, h), 255); y = 0
    for i in ims: c.paste(i, (0, y)); y += i.height + gap
    d = ImageDraw.Draw(c); f = ImageFont.truetype('DejaVuSans.ttf', size)
    for x, y, t in labels: d.text((x, y), t, font=f, fill=0, anchor='mm')
    c.save(out); print(out, c.size)
