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
def path(out, pts, lbls, start='A', end='P', back=None, sides=None, soff=(-3, 3), eoff=(-3, 3), boff=(3, 0, 'left'), bshift=(0, 0), rev=False):   # rev: the red arrow goes from the start to the end; bshift moves the red way-back arrow when it lies on a leg
    sides = sides or [1] * len(lbls)
    fig, ax = new(5.2, 4.6)
    xs, ys = zip(*pts)
    span0 = max(max(x for x, _ in pts) - min(x for x, _ in pts), max(y for _, y in pts) - min(y for _, y in pts)); k = 0.12 * span0
    for (x0, y0), (x1, y1), t, sg in zip(pts, pts[1:], lbls, sides):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=14, lw=1.6, color='black'))
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
        ax.text((x0 + x1) / 2 - sg * k * dy / L, (y0 + y1) / 2 + sg * k * dx / L, t, ha='center', va='center', fontsize=11)
    if back:
        ax.add_patch(FancyArrowPatch((pts[-1][0] + bshift[0], pts[-1][1] + bshift[1]), (pts[0][0] + bshift[0], pts[0][1] + bshift[1]), arrowstyle='<|-' if rev else '-|>', mutation_scale=14, lw=1.6, color='#c0392b', ls='--'))
        ax.text((pts[0][0] + pts[-1][0]) / 2 + boff[0], (pts[0][1] + pts[-1][1]) / 2 + boff[1], back, ha=boff[2], va='center', fontsize=11, color='#c0392b')
    for (x, y), t, o in ((pts[0], start, soff), (pts[-1], end, eoff)):
        ax.plot(x, y, 'o', color=BLUE); ax.text(x + o[0], y + o[1], t, fontsize=13, fontweight='bold', color=BLUE, ha='center', va='center')
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    nx, ny = max(xs) + 0.18 * span, max(ys) + 0.05 * span
    ax.add_patch(FancyArrowPatch((nx, ny - 0.12 * span), (nx, ny), arrowstyle='-|>', mutation_scale=12, lw=1.2, color='black'))
    ax.text(nx, ny + 0.04 * span, 'N', ha='center', fontsize=12)
    ax.set_xlim(min(xs) - 0.2 * span, max(xs) + 0.3 * span); ax.set_ylim(min(min(ys), min(ys) + bshift[1] * 1.5) - 0.12 * span, max(ys) + 0.2 * span)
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
def cuboid(ax, x, y, l, h, b, ll, hl, bl, title=''):   # front l x h, depth b drawn slanting; labels in blue
    d = 0.4 * b
    F = [(x, y), (x + l, y), (x + l, y + h), (x, y + h)]; T = [(x, y + h), (x + l, y + h), (x + l + d, y + h + d), (x + d, y + h + d)]; R = [(x + l, y), (x + l + d, y + d), (x + l + d, y + h + d), (x + l, y + h)]
    for p, c in ((F, FILL), (T, '#eef4fc'), (R, '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
    note(ax, x + l / 2, y - 0.3, ll, 11, BLUE); ax.text(x - 0.12, y + h / 2, hl, ha='right', va='center', fontsize=11, color=BLUE); ax.text(x + l + d / 2 + 0.15, y + d / 2 - 0.12, bl, ha='left', va='center', fontsize=11, color=BLUE)
    if title: note(ax, x + l / 2, y - 0.75, title, 11.5)
def right_tri(out, base, height, base_l, height_l, hyp_l, ang_l, foot='', top='', low='', w=5, h=4.4):   # wall / pole on the right, angle at the left foot
    fig, ax = new(w, h); r = 0.22 * max(base, height)
    ax.plot([-0.12 * base, 1.2 * base], [0, 0], 'k', lw=1.2); ax.plot([base, base], [0, height * 1.12], 'k', lw=2.6); ax.plot([0, base], [0, height], color=BLUE, lw=2)
    a = math.degrees(math.atan2(height, base)); ax.add_patch(matplotlib.patches.Arc((0, 0), 2 * r, 2 * r, theta1=0, theta2=a, color='#c0392b', lw=1.3)); u = math.radians(a / 2); ax.text(1.55 * r * math.cos(u), 1.55 * r * math.sin(u), ang_l, ha='center', va='center', fontsize=12, color='#c0392b')
    s = max(base, height); ax.text(base / 2, -0.09 * s, base_l, ha='center', va='center', fontsize=12); ax.text(base + 0.04 * s, height / 2, height_l, ha='left', va='center', fontsize=12); ax.text(base / 2 - 0.05 * s, height / 2 + 0.05 * s, hyp_l, ha='right', va='center', fontsize=12, color=BLUE)
    if foot: ax.text(-0.02 * s, -0.09 * s, foot, ha='center', va='center', fontsize=12)
    if low: ax.text(base / 2, -0.21 * s, low, ha='center', va='center', fontsize=12.5)
    save(fig, ax, out)
def bisect_quad(out, lines, names='PQRST'):   # quadrilateral PQRS, bisectors of R and S meeting at T (not to scale); names = other letters for P Q R S T
    P, Q, R, S = (0, 0), (6, 0), (4.6, 3.6), (1.3, 3.3)
    def bis(A, B, C):
        u = [(B[i] - A[i]) / math.dist(A, B) for i in (0, 1)]; v = [(C[i] - A[i]) / math.dist(A, C) for i in (0, 1)]; return u[0] + v[0], u[1] + v[1]
    a, b = bis(R, Q, S), bis(S, P, R); D = a[0] * -b[1] + a[1] * b[0]; t = ((S[0] - R[0]) * -b[1] + (S[1] - R[1]) * b[0]) / D; T = R[0] + t * a[0], R[1] + t * a[1]
    fig, ax = new(5.6, 5); ax.add_patch(Polygon([P, Q, R, S], fc=FILL, ec='black', lw=1.5))
    for X in (R, S): ax.plot(*zip(X, T), color='#c0392b', lw=1.5)
    for X, n, o in ((P, names[0], (-0.25, -0.1)), (Q, names[1], (0.25, -0.1)), (R, names[2], (0.2, 0.25)), (S, names[3], (-0.2, 0.25)), (T, names[4], (0, -0.28))): ax.text(X[0] + o[0], X[1] + o[1], n, fontsize=13, fontweight='bold', ha='center', va='center')
    for i, l in enumerate(lines): note(ax, 3, -0.75 - 0.45 * i, l, 12)
    save(fig, ax, out)
