# Helpers for the CPO 2023 sets (dice, Venn circles, mirrored words, tables, bar charts): from cpofig import * gives solfig2 and solfig too
from solfig2 import *
from matplotlib.font_manager import FontProperties
def flip(P, sx, sy, W, H): return [((W - x) if sx < 0 else x, (H - y) if sy < 0 else y) for x, y in P]      # y goes down, as in a picture
def pic(size, lines, circles=(), W=226, H=226, sx=1, sy=1, lw=2):                 # line figure in picture coordinates
    fig, ax = new(*size)
    for q in lines: L(ax, *[(x / 100, -y / 100) for x, y in flip(q, sx, sy, W, H)], lw=lw)
    for x, y, r in circles: (a, b), = flip([(x, y)], sx, sy, W, H); circ(ax, (a / 100, -b / 100), r / 100, lw=lw)
    return fig, ax
RR = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
def die(ax, x, y, top, left, right, s=1, size=17):                                # dice seen from a corner
    h = s * .5; w = s * .9; T, A, B, C = (x, y + 2 * h), (x - w, y + h), (x, y), (x + w, y + h)
    poly(ax, [T, A, B, C], 'white', 1.6); poly(ax, [A, B, (x, y - 1.05 * s), (x - w, y + h - 1.05 * s)], 'white', 1.6); poly(ax, [C, B, (x, y - 1.05 * s), (x + w, y + h - 1.05 * s)], 'white', 1.6)
    note(ax, x, y + h, str(top), size); note(ax, x - w / 2, y + h / 2 - .52 * s, str(left), size); note(ax, x + w / 2, y + h / 2 - .52 * s, str(right), size)
def dice(out, *D, gap=2.5):
    fig, ax = new(2.1 * len(D), 2.2); [die(ax, i * gap, 0, *d) for i, d in enumerate(D)]; save(fig, ax, out)
def venn(out, *C, size=(2.6, 2), lab=()):                                         # circles (x, y, r)
    fig, ax = new(*size); [circ(ax, (x, y), r, lw=1.7) for x, y, r in C]; [note(ax, x, y, t, 15) for x, y, t in lab]; save(fig, ax, out)
V3 = lambda: [(0, 0, 1), (2.2, 0, 1), (4.4, 0, 1)]
VCH = lambda: [(0, 0, 1), (1.25, 0, 1), (2.5, 0, 1)]
VALL = lambda: [(0, 0, 1), (1.1, 0, 1), (.55, .95, 1)]
def word(ax, x, y, items, size=.8, gap=.72, weight='bold'):                       # items: (letter, sx, sy); all letters stand on one line
    fp = FontProperties(family='DejaVu Sans', weight=weight)
    for t, sx, sy in items:
        p = TextPath((0, 0), t, size=size, prop=fp); b = p.get_extents()
        ax.add_patch(PathPatch(p.transformed(Affine2D().translate(-(b.x0 + b.x1) / 2, -.3 * size).scale(sx, sy).translate(x, y)), fc='black', ec='none')); x += gap
    return x
def mirror(F, n, text, opts, side='r', gap=.72):                                  # stem with the mirror MN (side r / l) and the four choices
    fig, ax = new(4.2, 2.3); x = word(ax, 0, 0, [(c, 1, 1) for c in text], gap=gap); m = x - gap + .75 if side == 'r' else -.75
    L(ax, (m, -1), (m, 1), lw=2.2); note(ax, m, 1.25, 'M', 15); note(ax, m, -1.25, 'N', 15); save(fig, ax, F(f'{n}_stem'))
    for i, o in enumerate(opts):
        fig, ax = new(3, .9); e = word(ax, 0, 0, o, gap=gap); ax.plot([-.5, e - gap + .5], [-.55, .6], alpha=0); save(fig, ax, F(f'{n}_opt{i + 1}'))
def tab(out, rows, w=None, h=.42, size=12, head=1, title='', bold0=True):         # plain table, w = widths of the columns (None: from the longest text)
    w = w or [max(.95, .148 * max(len(str(r[j])) for r in rows) + .25) for j in range(len(rows[0]))]
    X = [0]; [X.append(X[-1] + a) for a in w]; n = len(rows); fig, ax = new(X[-1] * 1.05, n * h * 1.15 + (.4 if title else 0))
    for i in range(n + 1): L(ax, (0, -i * h), (X[-1], -i * h), lw=1.1)
    for a in X: L(ax, (a, 0), (a, -n * h), lw=1.1)
    for i, r in enumerate(rows):
        for j, t in enumerate(r): ax.text((X[j] + X[j + 1]) / 2, -(i + .5) * h, str(t), ha='center', va='center', fontsize=size, fontweight='bold' if i < head or (bold0 and j == 0) else 'normal')
    if title: ax.text(X[-1] / 2, .18, title, ha='center', fontsize=size + 1, fontweight='bold')
    save(fig, ax, out)
def bars(out, cats, series, ymax, step, xl='', yl='', title='', size=(6.4, 3.8), w=.34, lab=True, cols=('white', 'black', '#8fa9d8', '#c9c9c9')):
    fig, ax = plt.subplots(figsize=size); k = len(series)
    for s, (nm, v) in enumerate(series):
        b = ax.bar([i + (s - (k - 1) / 2) * w for i in range(len(cats))], v, w, color=cols[s] if k > 1 else '#4472c4', edgecolor='black', lw=1, label=nm)
        if lab: [ax.text(r.get_x() + r.get_width() / 2, q + ymax * .012, f'{q}', ha='center', va='bottom', fontsize=10) for r, q in zip(b, v)]
    ax.set_xticks(range(len(cats))); ax.set_xticklabels(cats); ax.set_ylim(0, ymax); ax.set_yticks(range(0, ymax + 1, step)); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True)
    [ax.spines[s].set_visible(False) for s in ('top', 'right')]; ax.set_xlabel(xl); ax.set_ylabel(yl)
    if title: ax.set_title(title, fontsize=12, fontweight='bold')
    if k > 1: ax.legend(loc='upper center', bbox_to_anchor=(.5, -.14 if not xl else -.2), ncol=k, frameon=False)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig); print(out)
def boxed(n, w=1.6, size=None):                                                   # row of n square boxes
    fig, ax = new(*(size or (1.45 * n, 1.7))); [sq(ax, i * w, 0, w, w, 1.7) for i in range(n)]; return fig, ax
def shape(ax, k, x, y, r=.22, lw=1.6, fc='none'):
    P = dict(diamond=lambda: ng(x, y, 4, r * 1.1), square=lambda: ng(x, y, 4, r * 1.2, 45), tri=lambda: ng(x, y - r * .2, 3, r * 1.2), star4=lambda: star(x, y, 4, r * 1.25, r * .42), star6=lambda: star(x, y, 6, r * 1.2, r * .66), star5=lambda: star(x, y, 5, r * 1.25, r * .5), penta=lambda: ng(x, y, 5, r * 1.1), hexa=lambda: ng(x, y, 6, r * 1.1),
             down=lambda: [(x - r * .5, y + r * 1.2), (x + r * .5, y + r * 1.2), (x + r * .5, y - r * .1), (x + r * .95, y - r * .1), (x, y - r * 1.2), (x - r * .95, y - r * .1), (x - r * .5, y - r * .1)])
    if k == 'circle': ax.add_patch(Circle((x, y), r, fc=fc, ec='black', lw=lw)); return
    p = P[k](); ax.add_patch(Polygon(p, fc=fc, ec='black', lw=lw, joinstyle='round'))
def tangents(out, half, lp, lq='', la='', lo='', extra=None):                    # A outside, tangents AP and AQ, half = half of the angle at A
    fig, ax = new(4.4, 3.2); r = 1.2; d = r / math.sin(math.radians(half)); a = 90 - half; P, Q = cp(a, r), cp(-a, r); A = (d, 0)
    circ(ax, (0, 0), r); L(ax, (0, 0), P, A, Q, (0, 0)); L(ax, P, Q, col=BLUE); labels(ax, [(-.2, 0, 'O'), (P[0], P[1] + .2, 'P'), (Q[0], Q[1] - .22, 'Q'), (d + .2, 0, 'A')])
    if extra: extra(ax, P, Q, A)
    save(fig, ax, out)
def pie2(out, parts, title='', suf='°', cols=None, size=(6.4, 3.8), names=False):      # pie clockwise from the top; suf = sign after the number
    cols = cols or ['#8EA9DB', '#F4B183', '#BFBFBF', '#FFD966', '#9DC3E6', '#A9D18E', '#C9A0DC', '#F8CBAD']
    fig, ax = plt.subplots(figsize=size); w, _ = ax.pie([v for _, v in parts], startangle=90, counterclock=False, colors=cols[:len(parts)], wedgeprops=dict(edgecolor='white', lw=1.2)); t = 0; T = sum(v for _, v in parts)
    for n, v in parts:
        a = math.radians(90 - (t + v / 2) / T * 360); t += v; r = .7 if v / T > .05 else 1.13
        ax.text(r * math.cos(a), r * math.sin(a), (n + '\n' if names else '') + f'{v}{suf}', ha='center', va='center', fontsize=11)
    if not names: ax.legend(w, [n for n, _ in parts], loc='center left', bbox_to_anchor=(1.02, .5), frameon=False, fontsize=11)
    ax.set_aspect('equal'); ax.set_title(title, fontsize=12, fontweight='bold'); fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig); print(out)
def arcl(xc, yc, rx, ry): return [(xc + rx * math.cos(math.radians(t)), yc + ry * math.sin(math.radians(t))) for t in range(90, 271, 5)]      # left half of an ellipse, picture coordinates
def elp(xc, yc, rx, ry): return [(xc + rx * math.cos(math.radians(t)), yc + ry * math.sin(math.radians(t))) for t in range(0, 361, 5)]
# ---- helpers added for CPO 2023
def clk(fig_ax_out, W, H, lines, arcs=(), dots=(), fills=(), sx=1, sy=1, lw=2, size=(2.6, 2.3), k=100, extra=None):      # picture coordinates (y down), can be mirrored: sx / sy = -1
    fig, ax = new(*size); T = lambda P: [(x / k, -y / k) for x, y in flip(P, sx, sy, W, H)]
    for P in fills: ax.add_patch(Polygon(T(P), fc='black', ec='black', lw=lw, joinstyle='round'))
    for P in lines: L(ax, *T(P), lw=lw)
    for x, y, rx, ry, a, b in arcs: L(ax, *T([(x + rx * math.cos(math.radians(a + (b - a) * i / 40)), y - ry * math.sin(math.radians(a + (b - a) * i / 40))) for i in range(41)]), lw=lw)      # angles anticlockwise as on paper
    for x, y, r in dots: (a, b), = T([(x, y)]); circ(ax, (a, b), r / k, fc='black')
    if extra: extra(ax, T)
    save(fig, ax, fig_ax_out)
def cab(ax, x, y, front, top, right, s=1.0, size=15, d=.42, shade=False):          # cube seen from the front: front, top and right face
    poly(ax, [(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 'white', 1.5); poly(ax, [(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], 'white', 1.5); poly(ax, [(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], '#dddddd' if shade else 'white', 1.5)
    note(ax, x + s / 2, y + s / 2, str(front), size); note(ax, x + s / 2 + d / 2, y + s + d / 2, str(top), size); note(ax, x + s + d / 2, y + s / 2 + d / 2, str(right), size)
def arr(ax, a, b, ms=15, lw=1.6, **k): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color=k.pop('color', 'black'), shrinkA=0, shrinkB=0, **k))
def walk(out, P, k, lab, pts, net, north, size):                                   # path of a direction question; net = (from, to, text, x, y)
    T = lambda x, y: (x * k, y * k); fig, ax = new(*size); [arr(ax, T(*a), T(*b)) for a, b in zip(P, P[1:])]; [note(ax, *T(x, y), s, 12, BLUE) for x, y, s in lab]
    if net: a, b, t, x, y = net; arr(ax, T(*a), T(*b), color=RED, ls='--'); note(ax, *T(x, y), t, 12, RED)
    [(ax.plot(*T(px, py), 'o', color=BLUE, ms=6), note(ax, *T(x, y), s, 14)) for px, py, x, y, s in pts]
    n = T(*north); arr(ax, n, (n[0], n[1] + .7), 13); note(ax, n[0], n[1] + .9, 'N', 14); save(fig, ax, out)
