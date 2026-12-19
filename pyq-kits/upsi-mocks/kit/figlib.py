"""Drawing helpers for draw.py of a mock (no question content here). Everything is SVG / HTML rendered by Chrome, as in the PYQ kit (pyq-kits/upsi/tools/tables.py).

  from figlib import *          (draw.py adds kit/ to sys.path)
  add(html_or_svg, 'Q101_stem') ...  ; flush()         -> fig/Q101_stem.png
  table(rows, head) and venn7() come from the PYQ kit.  text_figs(...) makes mirror / water image questions.
Needs: playwright, google-chrome, pillow, numpy, scipy and the Devanagari web font (npm pack @fontsource/noto-sans-devanagari; fetched by itself the first time)."""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/../../upsi/tools')
FD = os.environ.setdefault('DEVA_FONT_DIR', os.path.expanduser('~/.cache/upsi-font/package/files'))
if not os.path.isdir(FD):
    d = os.path.dirname(os.path.dirname(FD)); os.makedirs(d, exist_ok=True)
    subprocess.run('npm pack @fontsource/noto-sans-devanagari && tar xzf fontsource-noto-sans-devanagari-*.tgz', shell=True, cwd=d, check=True, capture_output=True)
from tables import table, render, venn7
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont, ImageOps
K, B, R, G, Y, LB, LR = '#1e293b', '#1d4ed8', '#dc2626', '#15803d', '#64748b', '#dbeafe', '#fee2e2'
ITEMS, OUT = [], [None]
def start(mock_dir): OUT[0] = f'{mock_dir}/fig'; os.makedirs(OUT[0], exist_ok=True)
def add(html, name): ITEMS.append((html, f'{OUT[0]}/{name}.png'))
def flush(): render(ITEMS); ITEMS.clear()

# ---- svg pieces ----
def svg(w, h, *parts): return f'<svg width={w} height={h} fill=none stroke-linecap=round>{"".join(parts)}</svg>'
def line(p, q, c=B, w=3, dash=0): return f'<line x1={p[0]} y1={p[1]} x2={q[0]} y2={q[1]} stroke="{c}" stroke-width={w} {"stroke-dasharray=%s" % f"{dash},{dash}" if dash else ""} />'
def arrow(p, q, c=B, w=3, dash=0, h=12):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); e = (q[0] - h * .8 * math.cos(a), q[1] - h * .8 * math.sin(a))
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in [q] + [(q[0] - h * math.cos(a + k), q[1] - h * math.sin(a + k)) for k in (.45, -.45)])
    return line(p, e, c, w, dash) + f'<polygon points="{pts}" fill="{c}" />'
def t(x, y, s, z=17, c=K, a='middle', b=600): return f'<text x={x} y={y} font-size={z} font-weight={b} fill="{c}" text-anchor={a} dominant-baseline=central>{s}</text>'
def two(x, y, en, hi, c=K, z=15): return t(x, y, en, z, c) + t(x, y + z + 5, hi, z, c)
def dot(x, y, c=K, r=6): return f'<circle cx={x} cy={y} r={r} fill="{c}" />'
def circ(x, y, r, f='none', c=K, w=3): return f'<circle cx={x} cy={y} r={r} fill="{f}" stroke="{c}" stroke-width={w} />'
def box(x, y, u, v, f='none', c=K, w=3, rx=0): return f'<rect x={x} y={y} width={u - x} height={v - y} rx={rx} fill="{f}" stroke="{c}" stroke-width={w} />'
def poly(pts, f='none', c=K, w=3): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" stroke="{c}" stroke-width={w} />'
def right(x, y, dx, dy, n=12): return line((x + dx * n, y), (x + dx * n, y + dy * n), K, 2) + line((x + dx * n, y + dy * n), (x, y + dy * n), K, 2)
def compass(x, y, r=24): return arrow((x, y + r), (x, y - r), Y, 2, h=8) + line((x - r, y), (x + r, y), Y, 2) + ''.join(t(x + a, y + b, v, 13, Y) for v, a, b in (('N', 0, -r - 10), ('S', 0, r + 10), ('E', r + 11, 0), ('W', -r - 12, 0)))
def dim(p, q, s, c=K, off=(0, -13)): return arrow(p, q, c, 2, h=8) + arrow(q, p, c, 2, h=8) + t((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], s, 15, c)
def bearing(O, b, r): return O[0] + r * math.sin(math.radians(b)), O[1] - r * math.cos(math.radians(b))      # b = degrees clockwise from North
def arc(O, a, b, r, c=B, w=3):
    q = [bearing(O, a + (b - a) * i / 48, r) for i in range(49)]
    return ''.join(line(q[i], q[i + 1], c, w) for i in range(45)) + arrow(q[44], q[48], c, w, h=10)

# ---- Venn diagrams: shapes -> every region with a safe place for its number ----
def inside(sh, X, Yy):
    k, v = sh
    if k == 'c': return (X - v[0]) ** 2 + (Yy - v[1]) ** 2 < v[2] ** 2
    if k == 'r': return (X > v[0]) & (X < v[2]) & (Yy > v[1]) & (Yy < v[3])
    s = np.ones(X.shape, bool) if len(v) else None; sg = []
    for (x1, y1), (x2, y2) in zip(v, v[1:] + v[:1]): sg.append((x2 - x1) * (Yy - y1) - (y2 - y1) * (X - x1))      # convex polygon
    return np.all([g > 0 for g in sg], 0) | np.all([g < 0 for g in sg], 0)
def regions(shapes, w, h):
    """shapes {'S': ('c',(x,y,r)) | ('r',(x1,y1,x2,y2)) | ('p',[points])} -> {'ST': [(x, y, clearance), ...]}; more than one entry = the region is in pieces"""
    X, Yy = np.meshgrid(np.arange(w), np.arange(h)); code = np.zeros((h, w), int); ks = list(shapes)
    for i, k in enumerate(ks): code |= inside(shapes[k], X, Yy).astype(int) << i
    out = {}
    for v in np.unique(code):
        if not v: continue
        lab, n = ndimage.label(code == v)
        for j in range(1, n + 1):
            m = np.pad(lab == j, 1); dt = ndimage.distance_transform_edt(m)[1:-1, 1:-1]; ys, xs = np.nonzero(dt >= .93 * dt.max()); cy, cx = ndimage.center_of_mass(lab == j); i0 = ((ys - cy) ** 2 + (xs - cx) ** 2).argmin(); y, x = ys[i0], xs[i0]
            if dt.max() > 2: out.setdefault(''.join(k for i, k in enumerate(ks) if v >> i & 1), []).append((int(x), int(y), float(dt.max())))
    return out
def shape_svg(sh, c='#000', w=2, f='none'):
    k, v = sh
    return circ(*v, f, c, w) if k == 'c' else box(*v, f, c, w) if k == 'r' else poly(v, f, c, w)

# ---- mirror / water image questions ----
def text_figs(q, s, kind, correct, odd, z=64):
    """kind 'water' (line below) or 'mirror' (line XY on the right); odd = {option number: 'rot' | 'mirror' | 'water' | 'reverse' | 'partial'}"""
    F = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', z)
    def word(x, sp=10):
        ws = [F.getbbox(ch)[2] for ch in x]; im = Image.new('L', (sum(ws) + sp * (len(x) - 1) + 8, z + 4), 255); d = ImageDraw.Draw(im); u = 4
        for ch, a in zip(x, ws): d.text((u, -F.getbbox('H')[1] + 8), ch, font=F, fill=0); u += a + sp
        bb = ImageOps.invert(im).getbbox(); return im.crop((0, bb[1], im.width, bb[3]))
    W = word(s); fl, mi = ImageOps.flip(W), ImageOps.mirror(W)
    V = {'water': fl, 'mirror': mi, 'rot': W.rotate(180), 'reverse': word(s[::-1])}
    def partial():       # image of every letter taken alone, but the letters stay in / change the wrong order
        cells = [ImageOps.flip(word(c)) if kind == 'mirror' else ImageOps.mirror(word(c)) for c in s]; H = max(c.height for c in cells); im = Image.new('L', (sum(c.width + 6 for c in cells), H), 255); u = 0
        for c in cells: im.paste(c, (u, H - c.height)); u += c.width + 6
        return im
    V['partial'] = partial()
    def save(im, n, sc=.62): p = ImageOps.expand(im, 14, 255); p.resize((round(p.width * sc), round(p.height * sc)), Image.LANCZOS).save(f'{OUT[0]}/{n}.png')
    for i, k in {**odd, correct: kind}.items(): save(V[k], f'Q{q}_opt{i}')
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 60)
    def stem(answer=None):
        if kind == 'water':
            im = Image.new('L', (W.width + 60, 250), 255); d = ImageDraw.Draw(im); im.paste(W, (30, 20)); y = W.height + 42; d.line([10, y, im.width - 10, y], fill=0, width=5)
            for x in range(20, im.width - 10, 26): d.line([x, y, x - 10, y + 22], fill=0, width=4)
            if answer is None: d.text((im.width / 2, y + 70), '?', font=f2, fill=0, anchor='mm')
            else: im.paste(answer, (30, y + 42))
        else:
            im = Image.new('L', ((W.width if answer is not None else 70) + W.width + 130, W.height + 190), 255); d = ImageDraw.Draw(im); im.paste(W, (14, 96)); x = W.width + 44
            d.line([x, 52, x, im.height - 50], fill=0, width=5); d.text((x, 26), 'X', font=f2, fill=0, anchor='mm'); d.text((x, im.height - 24), 'Y', font=f2, fill=0, anchor='mm')
            for y in range(60, im.height - 56, 18): d.line([x, y + 12, x + 18, y], fill=0, width=4)
            if answer is None: d.text((x + 66, 96 + W.height / 2), '?', font=f2, fill=0, anchor='mm')
            else: im.paste(answer, (x + 30, 96))
        return im
    save(stem(), f'Q{q}_stem'); save(stem(V[kind]), f'Q{q}_sol')
