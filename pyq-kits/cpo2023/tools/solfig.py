# Small drawing helpers for question and solution figures (matplotlib, white background, black lines).
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle, Polygon, Wedge, Circle, FancyArrowPatch
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans'})
BLUE, FILL = '#1f4e9c', '#dbe7f7'

def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect('equal'); ax.axis('off'); return fig, ax
def save(fig, ax, out, dpi=150):
    ax.autoscale_view(); fig.savefig(out, dpi=dpi, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig); print(out)
def note(ax, x, y, t, size=12, color='black'):
    ax.text(x, y, t, ha='center', va='center', fontsize=size, color=color)
def arrow(ax, x0, y0, x1, y1, t=''):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=18, lw=1.5, color='black'))
    if t: note(ax, (x0 + x1) / 2, y0 + 0.45, t, 10)
def dim(ax, x0, y0, x1, y1, t, off=(0, 0), size=11):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='<->', mutation_scale=12, lw=1, color=BLUE))
    note(ax, (x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], t, size, BLUE)

def pie(out, parts, title=None, cols=None):
    cols = cols or ['#8EA9DB', '#F4B183', '#BFBFBF', '#FFD966', '#9DC3E6', '#A9D18E', '#C9A0DC', '#F8CBAD']
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    w, _ = ax.pie([v for _, v in parts], colors=cols[:len(parts)], startangle=90, counterclock=False,
                  wedgeprops={'edgecolor': 'white', 'linewidth': 1})
    for wd, (_, v) in zip(w, parts):
        a = math.radians((wd.theta1 + wd.theta2) / 2)
        ax.text(0.72 * math.cos(a), 0.72 * math.sin(a), f'{v}%', ha='center', va='center', fontsize=11)
    ax.legend(w, [n for n, _ in parts], loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False, fontsize=11)
    ax.set_aspect('equal')
    if title: ax.set_title(title, fontsize=11)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig); print(out)

def cylinder(ax, x, y, r, h, rl, hl):
    e = 0.28 * r
    ax.add_patch(Rectangle((x, y), 2 * r, h, fc=FILL, ec='none'))
    ax.add_patch(Ellipse((x + r, y), 2 * r, 2 * e, fc=FILL, ec='black', lw=1.3))
    ax.add_patch(Ellipse((x + r, y + h), 2 * r, 2 * e, fc='#eef4fc', ec='black', lw=1.3))
    ax.plot([x, x], [y, y + h], 'k', lw=1.3); ax.plot([x + 2 * r, x + 2 * r], [y, y + h], 'k', lw=1.3)
    ax.plot([x + r, x + 2 * r], [y + h, y + h], color=BLUE, lw=1.2); note(ax, x + 1.5 * r, y + h + e + 0.2, rl, 11, BLUE)
    dim(ax, x - 0.25, y, x - 0.25, y + h, hl, off=(-0.95, 0))
def sphere(ax, cx, cy, R, rl):
    ax.add_patch(Circle((cx, cy), R, fc=FILL, ec='black', lw=1.3))
    ax.add_patch(Ellipse((cx, cy), 2 * R, 0.5 * R, fc='none', ec='black', lw=0.8, ls='--'))
    ax.plot([cx, cx + R], [cy, cy], color=BLUE, lw=1.2); note(ax, cx + R / 2, cy - 0.6, rl, 11, BLUE)
def cube(ax, x, y, a, lbl):
    d = 0.45 * a
    front = [(x, y), (x + a, y), (x + a, y + a), (x, y + a)]
    top = [(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)]
    side = [(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)]
    for p, c in ((front, FILL), (top, '#eef4fc'), (side, '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
    dim(ax, x, y - 0.25, x + a, y - 0.25, lbl, off=(0, -0.25))
def vessel(ax, x, y, w, h, water, rise, cube_side, base, cube_lbl, rise_lbl):
    ax.add_patch(Rectangle((x, y), w, water, fc='#cfe3f7', ec='none'))
    ax.add_patch(Rectangle((x, y + water), w, rise, fc='#9cc3ea', ec='none', hatch='//'))
    ax.plot([x, x, x + w, x + w], [y + h, y, y, y + h], 'k', lw=1.5)
    ax.plot([x, x + w], [y + water, y + water], color=BLUE, lw=1, ls='--')
    cx = x + (w - cube_side) / 2
    ax.add_patch(Rectangle((cx, y), cube_side, cube_side, fc='#f3c98b', ec='black', lw=1.3))
    note(ax, cx + cube_side / 2, y + cube_side / 2, cube_lbl, 11)
    dim(ax, x + w + 0.2, y + water, x + w + 0.2, y + water + rise, rise_lbl, off=(1.55, 0), size=10)
    note(ax, x + w / 2, y - 0.3, 'base ' + base, 11)
def sector(ax, cx, cy, r, ang, rl, al, area):
    ax.add_patch(Circle((cx, cy), r, fc='none', ec='black', lw=1.3))
    ax.add_patch(Wedge((cx, cy), r, 0, ang, fc='#9cc3ea', ec='black', lw=1.3))
    ax.plot([cx, cx - r], [cy, cy], color=BLUE, lw=1.2); note(ax, cx - r / 2, cy - 0.22, rl, 11, BLUE)
    note(ax, cx + 0.55 * r, cy + 0.14 * r, al, 11)
    note(ax, cx, cy - r - 0.4, area, 12)
def path(out, pts, lbls, start='A', end='P', back=None, sides=None, soff=(-3, 3), eoff=(-3, 3), boff=(3, 0, 'left')):
    sides = sides or [1] * len(lbls)
    fig, ax = new(5.2, 4.6)
    xs, ys = zip(*pts)
    span0 = max(max(x for x, _ in pts) - min(x for x, _ in pts), max(y for _, y in pts) - min(y for _, y in pts)); k = 0.12 * span0
    for (x0, y0), (x1, y1), t, sg in zip(pts, pts[1:], lbls, sides):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=14, lw=1.6, color='black'))
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
        ax.text((x0 + x1) / 2 - sg * k * dy / L, (y0 + y1) / 2 + sg * k * dx / L, t, ha='center', va='center', fontsize=11)
    if back:
        ax.add_patch(FancyArrowPatch(pts[-1], pts[0], arrowstyle='-|>', mutation_scale=14, lw=1.6, color='#c0392b', ls='--'))
        ax.text((pts[0][0] + pts[-1][0]) / 2 + boff[0], (pts[0][1] + pts[-1][1]) / 2 + boff[1], back, ha=boff[2], va='center', fontsize=11, color='#c0392b')
    for (x, y), t, o in ((pts[0], start, soff), (pts[-1], end, eoff)):
        ax.plot(x, y, 'o', color=BLUE); ax.text(x + o[0], y + o[1], t, fontsize=13, fontweight='bold', color=BLUE, ha='center', va='center')
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    nx, ny = max(xs) + 0.18 * span, max(ys) + 0.05 * span
    ax.add_patch(FancyArrowPatch((nx, ny - 0.12 * span), (nx, ny), arrowstyle='-|>', mutation_scale=12, lw=1.2, color='black'))
    ax.text(nx, ny + 0.04 * span, 'N', ha='center', fontsize=12)
    ax.set_xlim(min(xs) - 0.2 * span, max(xs) + 0.3 * span); ax.set_ylim(min(ys) - 0.12 * span, max(ys) + 0.2 * span)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig); print(out)

def hbar(out, labels, values, title, xmax=60, step=20):
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    b = ax.barh(labels, values, color='#4f81bd', height=0.45)
    for r, v in zip(b, values): ax.text(v + 1, r.get_y() + r.get_height() / 2, str(v), va='center', fontsize=10)
    ax.set_xlim(0, xmax); ax.set_xticks(range(0, xmax + 1, step)); ax.grid(axis='x', color='#999', lw=0.6); ax.set_axisbelow(True)
    ax.set_title(title, fontsize=13, fontweight='bold')
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig); print(out)
def cone(ax, x, r, h, rl, ll, hl=None):
    e = 0.3 * r
    ax.add_patch(Polygon([(x - r, 0), (x + r, 0), (x, h)], fc=FILL, ec='none'))
    ax.add_patch(Ellipse((x, 0), 2 * r, 2 * e, fc=FILL, ec='black', lw=1.3))
    ax.plot([x - r, x, x + r], [0, h, 0], 'k', lw=1.3)
    ax.plot([x, x + r], [0, 0], color=BLUE, lw=1.2); note(ax, x + r / 2, -0.25, rl, 11, BLUE)
    note(ax, x + r / 2 + 0.55, h / 2 + 0.1, ll, 11, BLUE)
    if hl: ax.plot([x, x], [0, h], color=BLUE, lw=1, ls='--'); note(ax, x - 0.35, h / 2, hl, 11, BLUE)
def tower(ax, H, d1, d2, s, a1, a2, hl, dl):
    ax.plot([-0.3, d2 * s + 0.5], [0, 0], 'k', lw=1.2)
    ax.add_patch(Rectangle((-0.25, 0), 0.25, H * s, fc='#e8e8e8', ec='black'))
    for d, a in ((d1, a1), (d2, a2)):
        ax.plot([0, d * s], [H * s, 0], color=BLUE, lw=1.1); ax.plot(d * s, 0, 'o', color='#c0392b')
        note(ax, d * s, -0.3, a, 10)
    ax.plot([0, d2 * s + 0.3], [H * s, H * s], 'k', lw=0.8, ls='--')
    note(ax, -1.3, H * s / 2, hl, 11, BLUE); dim(ax, d1 * s, -0.75, d2 * s, -0.75, dl, off=(0, -0.3))

# ---- helpers added with batch 2 (sets 03-05)
RED = '#c0392b'
def seg(ax, p, q, col='black', lw=1.4, ls='-'): ax.plot([p[0], q[0]], [p[1], q[1]], color=col, lw=lw, ls=ls)
def poly(ax, pts, fc=FILL, lw=1.4): ax.add_patch(Polygon(pts, fc=fc, ec='black', lw=lw))
def circ(ax, c, r, fc='none', lw=1.3, col='black', ls='-'): ax.add_patch(Circle(c, r, fc=fc, ec=col, lw=lw, ls=ls))
def labels(ax, items, size=13, color='black'):
    for x, y, t in items: note(ax, x, y, t, size, color)
def rtri(out, b, h, lb, lh, lhyp, size=(4.4, 3.4), ang=None):      # right triangle, right angle at the lower left corner
    fig, ax = new(*size); k = 4 / max(b, h); b, h = b * k, h * k; poly(ax, [(0, 0), (b, 0), (0, h)])
    ax.add_patch(Rectangle((0, 0), .25, .25, fc='none', ec='black')); note(ax, b / 2, -.32, lb, 13, BLUE); ax.text(-.15, h / 2, lh, ha='right', va='center', fontsize=13, color=BLUE)
    ax.text(b / 2 + .15, h / 2 + .15, lhyp, ha='left', va='bottom', fontsize=13, color=RED)
    if ang: note(ax, b - .75, .18, ang, 12)
    save(fig, ax, out)
def cuboid(out, l, b, h, ll, lb, lh, size=(4.8, 3.6), title=None):
    fig, ax = new(*size); k = 4 / l; l, b, h = l * k, b * k * .45, h * k; dx, dy = b * .9, b * .7
    poly(ax, [(0, 0), (l, 0), (l, h), (0, h)]); poly(ax, [(0, h), (l, h), (l + dx, h + dy), (dx, h + dy)], '#eef4fc'); poly(ax, [(l, 0), (l + dx, dy), (l + dx, h + dy), (l, h)], '#c7d9f1')
    note(ax, l / 2, -.28, ll, 13, BLUE); ax.text(l + dx / 2 + .15, dy / 2 - .12, lb, fontsize=13, color=BLUE, ha='left', va='top'); ax.text(-.15, h / 2, lh, fontsize=13, color=BLUE, ha='right', va='center')
    if title: note(ax, (l + dx) / 2, h + dy + .35, title, 12)
    save(fig, ax, out)
def numline(out, a, b, marks, closed=(), openp=(), size=(6, 1.4)):
    fig, ax = plt.subplots(figsize=size); ax.axis('off'); ax.plot([a, b], [0, 0], 'k', lw=1.3)
    for m in marks: ax.plot([m, m], [-.1, .1], 'k', lw=1); ax.text(m, -.35, str(m).replace('-', '−'), ha='center', fontsize=11)
    ax.plot(closed, [0] * len(closed), 'o', color=RED); ax.plot(openp, [0] * len(openp), 'o', mfc='white', mec=RED); ax.set_ylim(-.6, .4); fig.savefig(out, dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig); print(out)

# ---- helpers added for CPO 2025 (solution figures that come up again and again)
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D
from matplotlib.patches import PathPatch, Arc
GOLD = '#f3c98b'
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
def L(ax, *P, lw=1.6, ls='-', col='black'): ax.plot([p[0] for p in P], [p[1] for p in P], color=col, lw=lw, ls=ls, solid_joinstyle='round', solid_capstyle='round')
def ng(x, y, n, r, a=0): return [(x + r * math.sin(math.radians(a + 360 * k / n)), y + r * math.cos(math.radians(a + 360 * k / n))) for k in range(n)]
def star(x, y, n, R, r, a=0): return [(x + q * math.sin(math.radians(a + 180 * k / n)), y + q * math.cos(math.radians(a + 180 * k / n))) for k in range(2 * n) for q in [R if k % 2 == 0 else r]]
def glyph(ax, x, y, t, size=.8, sx=1, sy=1, col='black', rot=0, weight='bold'):      # letter that can be mirrored: sx = -1 left-right, sy = -1 top-bottom
    from matplotlib.font_manager import FontProperties
    p = TextPath((0, 0), t, size=size, prop=FontProperties(family='DejaVu Sans', weight=weight)); b = p.get_extents(); cx, cy = (b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2
    ax.add_patch(PathPatch(p.transformed(Affine2D().translate(-cx, -cy).scale(sx, sy).rotate_deg(rot).translate(x, y)), fc=col, ec='none'))
def rmark(ax, x, y, s=.22, sx=1, sy=1): L(ax, (x + s * sx, y), (x + s * sx, y + s * sy), (x, y + s * sy), lw=1.1)      # right angle mark
def angle(ax, c, r, a, b, t='', k=1.45, size=12, col=RED):
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=a, theta2=b, color=col, lw=1.4))
    if t: m = cp((a + b) / 2, r * k); note(ax, c[0] + m[0], c[1] + m[1], t, size, col)
def hemi(ax, x, r, rl, up=False, lab=''):                                          # hemisphere, flat side on top (up=True: dome)
    s = 1 if up else -1
    ax.add_patch(Wedge((x, 0), r, 0 if up else 180, 180 if up else 360, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((x, 0), 2 * r, .5 * r, fc='#eef4fc', ec='black', lw=1.2))
    L(ax, (x, 0), (x + r, 0), col=BLUE, lw=1.3); note(ax, x + r / 2, .16 * -s, rl, 12, BLUE)
    if lab: note(ax, x, s * (r + .35), lab, 12)
def compl(out, a, la, lb):                                                          # two complementary angles, a = the first one from the base line
    fig, ax = new(3.4, 3.2); L(ax, (3, 0), (0, 0), (0, 3)); L(ax, (0, 0), cp(a, 3), col=BLUE); rmark(ax, 0, 0, .18)
    angle(ax, (0, 0), .9, 0, a, la, 1.6); angle(ax, (0, 0), 1.15, a, 90, lb, 1.5, col=BLUE); save(fig, ax, out)
def frustum(ax, r, h, f):                                                           # cone cut at the fraction f of the height from the top
    e = .28; y = h * (1 - f); q = r * f
    ax.add_patch(Polygon([(-r, 0), (r, 0), (q, y), (-q, y)], fc=FILL, ec='none')); ax.add_patch(Polygon([(-q, y), (q, y), (0, h)], fc=GOLD, ec='none')); ax.add_patch(Ellipse((0, 0), 2 * r, 2 * e * r, fc=FILL, ec='black', lw=1.3))
    ax.add_patch(Ellipse((0, y), 2 * q, 2 * e * q, fc='#f9e3c0', ec='black', lw=1.2)); L(ax, (-r, 0), (0, h), (r, 0))
def pyr(ax, a, h, la, ll, lh):                                                      # square pyramid with height, half side and slant height
    P = [(0, 0), (a, 0), (a * 1.42, a * .4), (a * .42, a * .4)]; c = (a * .71, a * .2); T = (c[0], c[1] + h); m = (a * 1.21, a * .2)
    poly(ax, P); L(ax, *[q for p in P[:3] for q in (p, T)][0:2]); L(ax, P[1], T); L(ax, P[2], T); L(ax, P[3], T, ls='--', lw=1); L(ax, c, T, col=RED, ls='--'); L(ax, c, m, col=BLUE, ls='--'); L(ax, m, T, col=BLUE)
    note(ax, a / 2, -.25, la, 12, BLUE); ax.text(T[0] - .1, c[1] + h * .45, lh, ha='right', fontsize=12, color=RED, bbox=dict(fc='white', ec='none', pad=1.5)); ax.text(m[0] + .12, c[1] + h * .55, ll, fontsize=12, color=BLUE)
def prism3(ax, h, la, lb, lc, lh):                                                  # triangular prism
    b = [(0, 0), (3, -.5), (3.6, .8)]; t = [(x, y + h) for x, y in b]; poly(ax, [b[0], b[1], t[1], t[0]]); poly(ax, [b[1], b[2], t[2], t[1]], '#c7d9f1'); poly(ax, t, '#eef4fc'); L(ax, b[0], b[2], ls='--', lw=1)
    note(ax, 1.4, -.6, la, 12, BLUE); note(ax, 3.75, 0, lb, 12, BLUE); note(ax, 1.6, h + .75, lc, 12, BLUE); note(ax, -.55, h / 2, lh, 12, RED)
