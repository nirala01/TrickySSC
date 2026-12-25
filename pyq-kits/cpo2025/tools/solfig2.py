# Second set of figure helpers (added with batch 3): from solfig2 import *  gives everything of solfig.py too.  use(__file__) returns F: name -> path in <set>/fig
from solfig import *
import os
s3 = 3 ** .5
def use(f):
    D = os.path.join(os.path.dirname(os.path.abspath(f)), 'fig'); os.makedirs(D, exist_ok=True); return lambda n: f'{D}/Q{n}.png'
box = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def sq(ax, x, y, w, h, lw=1.5, ls='-', fc='none'): ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec='black', lw=lw, ls=ls))
def txt(ax, x, y, t, size=12, col='black', ha='left', va='center', bg=False): ax.text(x, y, t, fontsize=size, color=col, ha=ha, va=va, bbox=dict(fc='white', ec='none', pad=1.2) if bg else None)
def arcp(x, y, rx, ry, a, b, n=60): return [(x + rx * math.cos(math.radians(a + (b - a) * i / n)), y + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
def cub(ax, l, b, h, ll='', lb='', lh='', x=0, y=0, fc=FILL):                   # box in space, front lower left corner at (x, y)
    dx, dy = b * .55, b * .4; T = lambda P: [(x + a, y + c) for a, c in P]
    poly(ax, T(box(0, l, 0, h)), fc); poly(ax, T([(0, h), (l, h), (l + dx, h + dy), (dx, h + dy)]), '#eef4fc'); poly(ax, T([(l, 0), (l + dx, dy), (l + dx, h + dy), (l, h)]), '#c7d9f1')
    note(ax, x + l / 2, y - .35, ll, 12, BLUE); txt(ax, x + l + dx / 2 + .15, y + dy / 2 - .1, lb, 12, BLUE, va='top'); txt(ax, x - .15, y + h / 2, lh, 12, BLUE, 'right'); return dx, dy
def cone_(ax, x, r, h, lr='', lh='', f=FILL, ll=''):
    ax.add_patch(Polygon([(x - r, 0), (x + r, 0), (x, h)], fc=f, ec='none')); ax.add_patch(Ellipse((x, 0), 2 * r, .5 * r, fc=f, ec='black', lw=1.3)); L(ax, (x - r, 0), (x, h), (x + r, 0), lw=1.3); L(ax, (x, h), (x, 0), (x + r, 0), col=BLUE, lw=1.2, ls='--')
    note(ax, x + r / 2, -.25 * r - .3, lr, 12, BLUE); txt(ax, x - r * .75 - .1, h * .55, lh, 12, BLUE, 'right'); txt(ax, x + r * .6 + .1, h * .55, ll, 12, RED)
def cyl(ax, x, r, h, lr='', lh='', y=0, f=FILL, inner=0):                       # upright cylinder, inner > 0: hollow
    e = .26; ax.add_patch(Rectangle((x - r, y), 2 * r, h, fc=f, ec='none')); ax.add_patch(Ellipse((x, y), 2 * r, 2 * e * r, fc=f, ec='black', lw=1.3)); ax.add_patch(Rectangle((x - r, y), 2 * r, h, fc=f, ec='none'))
    L(ax, *arcp(x, y, r, e * r, 180, 360), lw=1.3); ax.add_patch(Ellipse((x, y + h), 2 * r, 2 * e * r, fc='#eef4fc', ec='black', lw=1.3)); L(ax, (x - r, y), (x - r, y + h), lw=1.3); L(ax, (x + r, y), (x + r, y + h), lw=1.3)
    if inner: ax.add_patch(Ellipse((x, y + h), 2 * inner, 2 * e * inner, fc='white', ec='black', lw=1.2)); L(ax, (x - inner, y + h), (x - inner, y), ls='--', lw=.9); L(ax, (x + inner, y + h), (x + inner, y), ls='--', lw=.9)
    if lr: L(ax, (x, y + h), (x + r, y + h), col=BLUE, lw=1.3); note(ax, x + r / 2, y + h + e * r + .25, lr, 12, BLUE)
    if lh: dim(ax, x - r - .25, y, x - r - .25, y + h, ''); txt(ax, x - r - .4, y + h / 2, lh, 12, BLUE, 'right')
def ball(ax, x, y, r, t='', fc=FILL):
    ax.add_patch(Circle((x, y), r, fc=fc, ec='black', lw=1.3)); ax.add_patch(Ellipse((x, y), 2 * r, .5 * r, fc='none', ec='black', lw=.8, ls='--')); L(ax, (x, y), (x + r, y), col=BLUE, lw=1.3)
    if t: note(ax, x + r / 2, y + .28, t, 12, BLUE)
def table(ax, x, y, head, side, rows, w=.62, h=.5, title='', size=13):           # table with its upper left corner at (x, y)
    nr, nc = len(rows), len(rows[0])
    for i in range(nr + 2): L(ax, (x, y - i * h), (x + (nc + 1) * w, y - i * h), lw=1.1)
    for j in range(nc + 2): L(ax, (x + j * w, y), (x + j * w, y - (nr + 1) * h), lw=1.1)
    for j, t in enumerate(head): ax.text(x + (j + 1.5) * w, y - .5 * h, t, ha='center', va='center', fontsize=size, fontweight='bold')
    for i, t in enumerate(side): ax.text(x + .5 * w, y - (i + 1.5) * h, t, ha='center', va='center', fontsize=size, fontweight='bold')
    for i, r in enumerate(rows):
        for j, t in enumerate(r): ax.text(x + (j + 1.5) * w, y - (i + 1.5) * h, t, ha='center', va='center', fontsize=size)
    if title: ax.text(x + (nc + 1) * w / 2, y + .28, title, ha='center', fontsize=size, fontweight='bold')
def ngon(ax, n, r=1.6, diag=False, x=0, y=0):
    P = ng(x, y, n, r); poly(ax, P)
    if diag: [L(ax, P[i], P[j], lw=.6, col=BLUE) for i in range(n) for j in range(i + 2, n) if (i, j) != (0, n - 1)]
    return P
