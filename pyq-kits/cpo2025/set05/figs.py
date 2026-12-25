# Figures of set05 (11 Dec 2025 Shift 1): everything is redrawn, no pictures of the PDF are needed.  python3 set05/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig2 import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n))
# ---- Q6 paper folding (y grows downwards in the lists)
def cut(ax, x, k, a, b, r=.062, lw=2.6):
    c = (x + a, 1 - b)
    if k == 'o': circ(ax, c, r * 1.05, lw=lw)
    if k == 's': sq(ax, c[0] - r, c[1] - r, 2 * r, 2 * r, lw)
    if k == 'd': L(ax, (c[0], c[1] + r * 1.4), (c[0] + r * 1.4, c[1]), (c[0], c[1] - r * 1.4), (c[0] - r * 1.4, c[1]), (c[0], c[1] + r * 1.4), lw=lw)
C0 = [('o', .32, .15), ('d', .65, .15), ('s', .48, .3)]
fig, ax = new(7, 2.4); da = (0, (5, 3))
for i in range(3):
    x = 1.3 * i; L(ax, (x, 0), (x + 1, 0), (x + 1, 1), ls=da, lw=1.8); L(ax, (x, 1), (x + 1, 1), lw=2.4)
    if i == 0: L(ax, (x, 1), (x, 0), (x + 1, 1), lw=2.4); ax.add_patch(FancyArrowPatch((x + .6, .4), (x + .32, .68), arrowstyle='-|>', mutation_scale=20, lw=2, color='black'))
    else: L(ax, (x, 1), (x, 0), (x + .5, .5), ls=da, lw=1.8); L(ax, (x, 1), (x + .5, .5), (x + 1, 1), lw=2.4)
    if i == 1: ax.add_patch(FancyArrowPatch((x + .27, .55), (x + .52, .82), arrowstyle='-|>', mutation_scale=20, lw=2, color='black'))
    if i == 2: [cut(ax, x, k, a, b, .05, 2) for k, a, b in C0]
sv(fig, ax, '6_stem')
O = [('o', .32, .15), ('o', .15, .32), ('o', .85, .68), ('o', .68, .85)]; DD = [(.65, .15), (.85, .35), (.15, .65), (.35, .85)]; SS = [(.48, .3), (.3, .48), (.7, .52), (.52, .7)]
mk = lambda k, P: [(k, *p) for p in P]
opts = [[('o', .16, .17), ('o', .85, .83)] + mk('d', DD) + mk('s', SS), O + mk('d', DD + SS), O + mk('d', DD) + mk('s', SS), O + mk('d', [DD[0], DD[2], SS[2], SS[3]]) + mk('s', [DD[1], DD[3], SS[0], SS[1]])]
for i, P in enumerate(opts): fig, ax = new(2.3, 2.3); sq(ax, 0, 0, 1, 1, 3); [cut(ax, 0, *p) for p in P]; sv(fig, ax, f'6_opt{i + 1}')
# ---- Q14 two matrices
fig, ax = new(8.4, 3.6)
table(ax, 0, 0, '01234', '01234', ['SJDWO', 'LDRGM', 'TSHIB', 'EBATR', 'NITHA'], title='Matrix I'); table(ax, 4.5, 0, '56789', '56789', ['YROKL', 'MSPNI', 'JARHB', 'UJKPE', 'TFQWC'], title='Matrix II'); sv(fig, ax, '14_stem')
# ---- Q15 dot and lines
def q15(ax, x, dot, lines, lw=1.6):
    sq(ax, x, 0, 1.15, 1, 1.6)
    if dot is None: note(ax, x + .575, .5, '?', 30); return
    ax.add_patch(Ellipse((x + dot[0], dot[1]), .15, .12, fc='black')); [L(ax, (x + a, .32), (x + a, .68), lw=lw) for a in lines]
fig, ax = new(7.4, 1.7)
for i, q in enumerate((((.13, .86), (.35, .53)), ((.99, .5), (.35, .53, .71)), ((.13, .14), (.62, .8)), (None, ()))): q15(ax, 1.4 * i, *q)
sv(fig, ax, '15_stem')
for i, q in enumerate((((.575, .86), (.395, .575, .755)), ((.575, .86), (.485, .665)), ((.13, .86), (.395, .575, .755)), ((1.02, .86), (.395, .575, .755)))): fig, ax = new(2.1, 1.9); q15(ax, 0, *q, lw=2); sv(fig, ax, f'15_opt{i + 1}')
# ---- Q16 half turn
def q16(ax, x, segs, lw=1.8):
    sq(ax, x, 0, 1.3, 1, 1.3)
    if segs is None: note(ax, x + .65, .5, '?', 30); return
    [L(ax, (x + a, b), (x + c, d), lw=lw) for a, b, c, d in segs]
one = [(.45, .92, .45, .08), (.45, .08, .98, .08), (.45, .47, .83, .47)]; two = [(1.3 - a, 1 - b, 1.3 - c, 1 - d) for a, b, c, d in one]; three = [(.46, .15, .88, .94), (.88, .94, .46, .84), (.69, .6, .48, .55)]
fig, ax = new(8, 1.9)
for i, q in enumerate((one, two, three, None)): q16(ax, 1.8 * i, q); note(ax, 1.8 * i + .65, -.2, str(i + 1), 12)
for x, t in ((1.55, ':'), (3.35, '::'), (5.15, ':')): note(ax, x, .5, t, 22)
sv(fig, ax, '16_stem')
RT = [(.63, .9, .63, .08), (.63, .08, .97, .35), (.63, .42, .8, .55)]; LT = [(1.3 - a, b, 1.3 - c, d) for a, b, c, d in RT]
for i, q in enumerate((RT, [(.65, .85, .65, .12), (.65, .12, .48, .34), (.65, .12, .82, .34)], LT, LT[:2])): fig, ax = new(2, 1.7); q16(ax, 0, q); sv(fig, ax, f'16_opt{i + 1}')
# ---- Q23 arcs: r / l / d / u = side to which the arc bulges
def q23(ax, x, s):
    sq(ax, x, 0, 1.15, 1, 1.6)
    if s == '?': note(ax, x + .575, .5, '?', 30); return
    for (a, b), k in zip(((.36, .68), (.79, .68), (.36, .32), (.79, .32)), s):
        c = {'r': 0, 'u': 90, 'l': 180, 'd': 270}[k]; m = cp(c, .15); L(ax, *arcp(x + a - m[0], b - m[1], .2, .2, c - 47, c + 47), lw=2)
fig, ax = new(7.4, 1.7); [q23(ax, 1.4 * i, s) for i, s in enumerate(('rllr', 'dddd', 'lrrl', '?'))]; sv(fig, ax, '23_stem')
for i, s in enumerate(('dddd', 'uuuu', 'rrrr', 'llll')): fig, ax = new(2.1, 1.9); q23(ax, 0, s); sv(fig, ax, f'23_opt{i + 1}')
# ---- Q24 circles with a line
fig, ax = new(6.4, 1.9)
for i, t in enumerate('PQRS'):
    x = 1.5 * i; sq(ax, x, 0, 1.2, 1, 1.4); c = (x + .6, .5); circ(ax, c, .38, lw=1.5); note(ax, x + .6, -.2, t, 13)
    if t == 'S': L(ax, (c[0] - .18, .5 + .335), (c[0] - .18, .5 - .335), lw=1.5)
    else: m = cp({'P': 140, 'Q': 90, 'R': 40}[t], .38); L(ax, (c[0] + m[0], c[1] + m[1]), (c[0] - m[0], c[1] - m[1]), lw=1.5)
sv(fig, ax, '24_stem')
# ---- Q31 triangle with a hook
def plus(ax, x, y, s=.17, lw=1.8): L(ax, (x - s, y), (x + s, y), lw=lw); L(ax, (x, y - s), (x, y + s), lw=lw)
def hook(ax, arm=1, bar=(-.35, .35), lw=1.8):
    L(ax, (0, 0), (-1, -1.4), (1, -1.4), (0, 0), lw=lw); L(ax, (bar[0], 0), (bar[1], 0), lw=lw); L(ax, (0, 0), (0, .9), lw=lw); plus(ax, 0, -.38)
    if arm == 1: L(ax, (0, .9), (.36, .9), lw=lw)
    if arm == -1: L(ax, (0, .9), (-.32, .56), lw=lw)
fig, ax = new(2.6, 2.8); hook(ax, lw=2.2); sv(fig, ax, '31_stem')
fig, ax = new(2.2, 2.2); hook(ax, 0); L(ax, (-1.2, 0), (-1.2, -1.4), (1.2, -1.4), (1.2, 0), (0, -1.4), (-1.2, 0), lw=1.8); sv(fig, ax, '31_opt1')
fig, ax = new(2.2, 2.2); L(ax, (.36, 2.4), (0, 2.4), (0, 0), (1.3, 1.4), (1.3, 0), (0, 1.4), lw=1.8); L(ax, (1.3, 1.4), (2, .7), (1.3, 0), lw=1.8); plus(ax, 1.6, .7); sv(fig, ax, '31_opt2')
fig, ax = new(2.2, 2.2); hook(ax, -1); sv(fig, ax, '31_opt3')
fig, ax = new(2.2, 2.2); hook(ax, 1, (-1, .35)); L(ax, (.36, .9), (-1, 0), (-1, -1.4), lw=1.8); sv(fig, ax, '31_opt4')
# ---- Q33 boat with a mast
fig, ax = new(2.6, 2.3); L(ax, (-1, 0), (1, 0), lw=2.2); L(ax, *arcp(0, .55, 1.14, 1.14, 180 + 28.8, 360 - 28.8), lw=2.2); L(ax, (0, 0), (0, 1.05), (-.52, 1.05), lw=2.2); sv(fig, ax, '33_stem')
W = 1.7; P = lambda ax, *p: L(ax, *p, lw=W)
def bowl(ax, x0, x1, y, d): c = (x1 - x0) / 2; R = (c * c + d * d) / (2 * d); t = math.degrees(math.asin(c / R)); B = arcp((x0 + x1) / 2, y - d + R, R, R, 270 - t, 270 + t); P(ax, *B); return B
fig, ax = new(2.2, 2.2); P(ax, (0, 1.38), (0, 1.02), (.5, 1.02), (.5, 0)); P(ax, (0, 1.38), (1.66, 1.38), (1.66, 1.02), (.83, 1.02), (.83, 0)); P(ax, (0, 1.02), (.5, 0)); P(ax, (0, .66), (.28, .14), (0, .14), (0, .66)); P(ax, (2, 1.38), (2, 0)); P(ax, (1.17, 0), (1.17, .85), (2, .85)); P(ax, (0, 0), (2, 0)); B = bowl(ax, 0, 2, 0, .55)
hp = Polygon(B, fc='none', ec='none'); ax.add_patch(hp)
for i in range(-3, 12): l, = ax.plot([.2 * i, .2 * i + .6], [-.6, 0], color='black', lw=1.1); l.set_clip_path(hp)
ax.set_xlim(-.1, 2.1); ax.set_ylim(-.65, 1.5); fig.savefig(F('33_opt1'), dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
fig, ax = new(2.2, 2.2); P(ax, *box(0, 2, -.72, 1.08), (0, -.72)); P(ax, (0, 0), (2, 0)); P(ax, (1, 0), (1, 1.08)); P(ax, (0, 1.08), (1, 0)); P(ax, (1, 1.08), (2, 0)); P(ax, (1.36, 1.08), (2, .39)); bowl(ax, 0, 2, 0, .52)
for x in (0, 1): P(ax, (x + .14, .72), (x + .14, .14), (x + .67, .14), (x + .14, .72))
P(ax, (.36, .94), (.88, .94), (.88, .38), (.36, .94)); P(ax, (.14, -.42), (.42, -.62)); P(ax, (1.86, -.42), (1.58, -.62)); sv(fig, ax, '33_opt2')
fig, ax = new(2.2, 2.2); P(ax, (0, 1.36), (2, 1.36)); B = arcp(1, 1.36 + .52 - 1.22, 1.22, 1.22, 35, 145); P(ax, (2, 1.36), *B, (0, 1.36)); P(ax, (0, 0), (1, 1.36), (2, 0), (0, 0)); P(ax, (1, 1.36), (1, .1)); ax.add_patch(Circle((1, 0), .095, fc='white', ec='black', lw=W, zorder=5))
for m in (lambda x: x, lambda x: 2 - x): P(ax, *[(m(a), b) for a, b in ((.82, .8), (.82, .14), (.34, .14), (.82, .8))]); P(ax, *[(m(a), b) for a, b in ((0, 1.14), (.52, 1.14), (0, .42), (0, 1.14))])
sv(fig, ax, '33_opt3')
fig, ax = new(2.2, 2.4); P(ax, (0, 0), (0, 1.35), (2, 1.35), (2, 0), (0, 0)); P(ax, *arcp(1, 0, 1, .8, 180, 360)); P(ax, (1, 0), (1, 1.03)); P(ax, *arcp(1, .43, .6, .6, 30, 150)); P(ax, (.18, -.16), (1.82, -.16)); bowl(ax, .18, 1.82, -.16, .45); P(ax, (.06, -.62), (.32, -.8)); P(ax, (1.94, -.62), (1.68, -.8))
for m in (lambda x: x, lambda x: 2 - x): P(ax, *[(m(a), b) for a, b in [(.14, .16), (.14, 1.03)] + arcp(.72, 1.33, .65, .65, 207, 270) + [(.72, .16), (.14, .16)]])
sv(fig, ax, '33_opt4')
# ---- Q34 triangles
def q34(ax, lw=2.2):
    for a in (((0, 6), (4, 6), (6, 4), (6, 0), (2, 0), (0, 2), (0, 6)), ((1, 5), (5, 5), (5, 1), (1, 1), (1, 5)), ((0, 6), (6, 0)), ((4, 6), (0, 2)), ((6, 4), (2, 0)), ((5, 5), (1, 1))): L(ax, *a, lw=lw)
fig, ax = new(3.4, 3.4); q34(ax); sv(fig, ax, '34_stem')
fig, ax = new(4.6, 4.6)
for p, c in ((((0, 6), (4, 6), (0, 2)), '#dbe7f7'), (((6, 0), (6, 4), (2, 0)), '#dbe7f7'), (((0, 2), (1, 3), (1, 1)), GOLD), (((2, 0), (3, 1), (1, 1)), GOLD), (((4, 6), (3, 5), (5, 5)), GOLD), (((6, 4), (5, 3), (5, 5)), GOLD), (((1, 5), (3, 5), (1, 3)), '#cfe8cf'), (((5, 1), (3, 1), (5, 3)), '#cfe8cf')): ax.add_patch(Polygon(p, fc=c, ec='none'))
q34(ax, 1.6); note(ax, .5, 4.1, '3', 14, BLUE); note(ax, 5.5, 1.9, '3', 14, BLUE); note(ax, 1.45, 4.1, '3', 13, 'green'); note(ax, 4.55, 1.9, '3', 13, 'green'); [note(ax, x, y, '1', 12, RED) for x, y in ((.68, 2), (2, .68), (4, 5.32), (5.32, 4))]
note(ax, 3, -.55, '4 × 1 + 3 + 3 + 3 + 3 = 16;  both diagonals of the square: 8', 11); note(ax, 3, -1.1, 'total = 16 + 8 = 24', 13, RED); sv(fig, ax, '34_sol')
# ---- Q35 parallelograms
fig, ax = new(3.4, 2.7); g = lambda c, r: (c + .45 * r, 3 - 1.45 * r / 1.0); [L(ax, g(0, r), g(3, r), lw=2) for r in range(3)]; [L(ax, g(c, 0), g(c, 2), lw=2) for c in range(4)]; sv(fig, ax, '35_stem')
# ---- Q36 missing first and last figure
def shape(ax, x, k, y=.55, a=.24, lw=1.8):
    S = lambda *p: L(ax, *[(x + u, y + v) for u, v in p], lw=lw); T = ((-a, -a), (a, -a), (0, a * 1.1))
    if k == '?': note(ax, x, y, '?', 28)
    if k == '[': S((a, a), (-a, a), (-a, -a), (a, -a))
    if k == 'tri': S(*T, T[0])
    if k == 'ang': S(T[2], T[0], T[1])
    if k == 'inv': S((-a, a), (a, a), (0, -a * 1.1), (-a, a))
    if k == 'rect': S(*box(-a * .5, a * .5, -a, a), (-a * .5, -a))
    if k == 'sq': S(*box(-a, a, -a, a), (-a, -a))
    if k == 'csq': circ(ax, (x, y), a * 1.3, lw=lw); q = a * 1.3 / 2 ** .5; S(*box(-q, q, -q, q), (-q, -q))
    if k == 'cinv': circ(ax, (x, y), a * 1.3, lw=lw); S(*[cp(t, a * 1.3) for t in (150, 30, 270, 150)])
fig, ax = new(6.4, 1.7); sq(ax, 0, 0, 4.6, 1, 1.5)
for i, k in enumerate(('?', '[', 'tri', '?')): shape(ax, .55 + 1.17 * i, k); note(ax, .55 + 1.17 * i, .12, ('I', 'II', 'III', 'IV')[i], 11)
for x, t in ((1.13, ':'), (2.3, '::'), (3.47, ':')): note(ax, x, .55, t, 20)
sv(fig, ax, '36_stem')
for i, (a, b) in enumerate((('rect', 'ang'), ('tri', 'inv'), ('sq', 'ang'), ('csq', 'cinv'))): fig, ax = new(2.4, 1.5); sq(ax, 0, 0, 1.8, 1, 1.4); shape(ax, .5, a); shape(ax, 1.3, b); note(ax, .5, .1, 'I', 10); note(ax, 1.3, .1, 'IV', 10); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q50 rotation and mirror image
def q50(ax, x, rot, flip=False, r=.44):
    f = -1 if flip else 1; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); Z = lambda P: [(x + .5 + a * c - f * b * s, .5 + a * s + f * b * c) for a, b in P]; sq(ax, x - .02, -.02, 1.04, 1.04, 1.8); circ(ax, (x + .5, .5), r, lw=1.6)
    N = 30; B = [(.17 * math.sin(math.pi * i / N) ** .8, -.1 + .535 * i / N) for i in range(N + 1)]; ax.add_patch(Polygon(Z(B), fc='black', ec='black', lw=1.2))
    W1 = [(-.085 * math.sin(math.pi * i / N), -.435 + .3 * i / N) for i in range(N + 1)]; L(ax, *Z(W1 + [(0, -.1)]), lw=1.3); L(ax, *Z([(0, -.435), (0, -.1)]), lw=1.3)
fig, ax = new(7.4, 1.9)
for i, (a, m) in enumerate(((135, False), (0, False), (225, False), (-45, False), (0, True))): q50(ax, 1.04 * i, a, m); note(ax, 1.04 * i + .5, -.2, str(i + 1), 13)
sv(fig, ax, '50_stem')
# ---- solution figures
fig, ax = new(5.4, 3.2); ball(ax, 0, 1.6, 1.5, '6 cm'); arrow(ax, 1.8, 1.6, 2.9, 1.6); cyl(ax, 4.6, 1, 3.4, '4 cm', '', y=-.1); dim(ax, 5.85, -.1, 5.85, 3.3, 'h = 18 cm', (.95, 0)); note(ax, 2.45, 2.15, 'same\nvolume', 11, RED); sv(fig, ax, '111_sol')
fig, ax = new(4.4, 3); dx, dy = cub(ax, 4.2, 1.8, 2.4, '7 cm', '3 cm', '4 cm'); note(ax, 2.1, 1.2, '7 × 4', 13); note(ax, 2.6, 2.4 + dy / 2, '7 × 3', 12); note(ax, 4.2 + dx / 2, 1.2 + dy / 2, '3 × 4', 11); note(ax, 2.6, 3.6, '2(28 + 21 + 12) = 122 cm²', 13, RED); sv(fig, ax, '112_sol')
fig, ax = new(3.6, 3.4); ball(ax, 0, 0, 1.6, 'r = 6 cm'); note(ax, 0, -2, 'V = 288π  →  A = 4π × 6² = 144π', 12, RED); sv(fig, ax, '113_sol')
def tank(n, l, b, h, ll, lb, lh, t, part=0):
    fig, ax = new(4.6, 3.2); dx, dy = cub(ax, l, b, h, ll, lb, lh, fc='white' if part else '#cfe3f7')
    if part: ax.add_patch(Rectangle((0, 0), l, h * part, fc='#9cc3ea', ec='none')); L(ax, (0, h * part), (l, h * part), col=BLUE, lw=1.2); L(ax, (0, 0), (l, 0), (l, h), (0, h), (0, 0)); note(ax, l / 2, h * part + .28, 'filled to 10%', 11, BLUE)
    note(ax, (l + dx) / 2, h + dy + .4, t, 12, RED); sv(fig, ax, n)
tank('114_sol', 4.5, 2.5, 2, '90 cm', '50 cm', '40 cm', '180000 cm³ = 180 litres')
fig, ax = new(4.8, 3.4); dx, dy = cub(ax, 4.2, 2.8, 2.1, '60 cm', '40 cm', '30 cm')
for i in range(1, 6): L(ax, (.7 * i, 0), (.7 * i, 2.1), (.7 * i + dx, 2.1 + dy), lw=.8, col=BLUE)
for j in range(1, 3): L(ax, (0, .7 * j), (4.2, .7 * j), (4.2 + dx, .7 * j + dy), lw=.8, col=BLUE)
for k in range(1, 4): L(ax, (dx * k / 4, 2.1 + dy * k / 4), (4.2 + dx * k / 4, 2.1 + dy * k / 4), (4.2 + dx * k / 4, dy * k / 4), lw=.8, col=BLUE)
note(ax, 2.9, 2.1 + dy + .35, '2(18 + 24 + 12) = 108 tiles', 13, RED); sv(fig, ax, '115_sol')
tank('116_sol', 3, 3, 2.3, '20 cm', '20 cm', '15 cm', '10% of 6 litres = 0.6 litre', .1)
def cutcone(n, t):
    fig, ax = new(3.6, 3.6); frustum(ax, 2, 4.2, 1 / 3); note(ax, 0, 3.1, '1', 13); note(ax, 0, 1.2, '26', 15); dim(ax, 2.4, 0, 2.4, 2.8, '2h/3', (.6, 0)); dim(ax, 2.4, 2.8, 2.4, 4.2, 'h/3', (.5, 0)); note(ax, 0, -1, t, 12, RED); sv(fig, ax, n)
cutcone('117_sol', '1³ : 3³ = 1 : 27')
fig, ax = new(3.8, 3.8); e = .28; ax.add_patch(Polygon([(-2.1, 0), (2.1, 0), (0, 4.5)], fc=FILL, ec='none')); ax.add_patch(Ellipse((0, 0), 4.2, 4.2 * e, fc=FILL, ec='black', lw=1.3))
for k, c in ((2, '#eadff5'), (1, GOLD)): r = .7 * k; y = 4.5 - 1.5 * k; ax.add_patch(Polygon([(-r, y), (r, y), (0, 4.5)], fc=c, ec='none')); ax.add_patch(Ellipse((0, y), 2 * r, 2 * r * e, fc=c, ec='black', lw=1.2))
L(ax, (-2.1, 0), (0, 4.5), (2.1, 0)); [note(ax, 0, y, t, 12) for y, t in ((3.42, '1'), (2.3, '7'), (.85, '19'))]; [dim(ax, 2.5, 1.5 * i, 2.5, 1.5 * i + 1.5, 'h/3', (.5, 0)) for i in range(3)]; note(ax, 0, -1, '1 : (8 − 1) : (27 − 8)', 13, RED); sv(fig, ax, '118_sol')
fig, ax = new(3.8, 4); dx, dy = cub(ax, 2.6, 2.6, 3.1, '10 cm', '10 cm', '12 cm'); note(ax, 1.3, 1.5, '10 × 12', 12); note(ax, 1.3 + dx / 2, 3.1 + dy / 2, '10 × 10', 12); note(ax, 2, 3.1 + dy + .4, '4 × 120 + 2 × 100 = 680 cm²', 12, RED); sv(fig, ax, '119_sol')
fig, ax = new(4, 4); pyr(ax, 3, 3.3, '10 cm', '13 cm', ''); note(ax, 2.1, -.75, '4 × ½ × 10 × 13 = 260 cm²', 12, RED); sv(fig, ax, '122_sol')
fig, ax = new(3.6, 3.8); ngon(ax, 11, 1.6, True); note(ax, 0, -1.95, '11 × 8 ÷ 2 = 44 diagonals', 13, RED); sv(fig, ax, '125_sol')
fig, ax = new(3.6, 3.6); Pq = box(0, 2.4, 0, 2.4); poly(ax, Pq)
for (x, y), (u, v), a in (((2.4, 0), (1, 0), 0), ((2.4, 2.4), (0, 1), 90), ((0, 2.4), (-1, 0), 180), ((0, 0), (0, -1), 270)): L(ax, (x, y), (x + .8 * u, y + .8 * v), ls='--', lw=1.2); angle(ax, (x, y), .38, a, a + 90); rmark(ax, x, y, .26, -1 if x else 1, -1 if y else 1)
note(ax, 1.2, 1.35, 'inside: 4 × 90° = 360°', 9, BLUE); note(ax, 1.2, .95, 'outside: 4 × 90° = 360°', 9, RED); sv(fig, ax, '126_sol')
fig, ax = new(3.8, 4); ngon(ax, 16, 1.7, True); note(ax, 0, -2.05, '16 × 13 ÷ 2 = 104 diagonals', 13, RED); sv(fig, ax, '127_sol')
fig, ax = new(4.8, 4.2); A, B, C, Dd = (0, 0), (2.4, 2.3), (4.6, 0), (1.6, -2.3); poly(ax, [A, B, C]); poly(ax, [A, Dd, C], '#f9e3c0'); L(ax, B, (2.4, 0), col=BLUE, ls='--'); L(ax, Dd, (1.6, 0), col=BLUE, ls='--'); rmark(ax, 2.4, 0, .18); rmark(ax, 1.6, 0, .18, 1, -1); note(ax, 3.6, .2, '13 cm', 12); txt(ax, 2.5, 1.2, '12 cm', 12, BLUE); txt(ax, 1.5, -1.1, '12 cm', 12, BLUE, 'right'); note(ax, 2.3, -2.7, '78 + 78 = 156 cm²', 13, RED); sv(fig, ax, '128_sol')
tank('130_sol', 4.6, 2.8, 1.2, '5 m', '3 m', '1.2 m', '18 m³ = 18,000 litres')
fig, ax = new(4.4, 3.4); T3 = [(0, 0), (3.6, 0), (1.5, 2.4)]; d = (.45, .3); poly(ax, [(x + d[0], y + d[1]) for x, y in T3], '#c7d9f1'); poly(ax, [T3[1], (3.6 + d[0], d[1]), (1.5 + d[0], 2.4 + d[1]), T3[2]], '#c7d9f1'); poly(ax, T3); L(ax, (1.5, 0), (1.5, 2.4), col=BLUE, ls='--'); txt(ax, 1.6, .9, '8 cm', 12, BLUE); note(ax, 1.8, -.3, '12 cm', 12, BLUE); txt(ax, 3.95, .05, '1 cm', 11, BLUE); note(ax, 1.9, 3.05, '48 cm³ × 7.8 = 374.4 g', 13, RED); sv(fig, ax, '131_sol')
fig, ax = new(5.4, 2.9); ball(ax, 0, 0, 1.8, '6 cm'); arrow(ax, 2.1, 0, 3.2, 0); [ax.add_patch(Circle((3.9 + .75 * i, .75 - .75 * j), .32, fc=GOLD, ec='black', lw=1.1)) for i in range(3) for j in range(3)]; note(ax, 4.65, -1.45, '2 cm each', 12, BLUE); note(ax, 4.65, 1.5, '3³ = 27', 13, RED); sv(fig, ax, '133_sol')
fig, ax = new(4.6, 2.8); poly(ax, [(0, 0), (4, 0), (2.9, 1.7), (.9, 1.7)]); L(ax, (.9, 0), (.9, 1.7), col=BLUE, ls='--'); rmark(ax, .9, 0, .16); txt(ax, 1, .85, '8 cm', 12, BLUE); note(ax, 2, -.28, '20 cm', 12, BLUE); note(ax, 1.9, 1.95, '10 cm', 12, BLUE); note(ax, 2.4, .5, '½ × 30 × 8 = 120', 12, RED); sv(fig, ax, '134_sol')
compl(F('140_sol'), 47.5, '47.5°', '42.5°')
fig, ax = new(3.6, 4.2); cyl(ax, 0, 1.75, 2.9, '', '10 cm', inner=1.25); e = .26; L(ax, (0, 2.9), (1.75, 2.9), col=BLUE, lw=1.3); note(ax, 0, 3.75, 'R = 7 cm, r = 5 cm', 12, BLUE); L(ax, (0, 2.9), (-1.2, 2.82), col=RED, lw=1.3); note(ax, -.55, 3.03, '5', 12, RED); note(ax, 1.5, 3.05, '7', 12, BLUE); note(ax, 0, -1, 'π(7² − 5²) × 10 = 240π', 12, RED); sv(fig, ax, '141_sol')
fig, ax = new(4.4, 4); prism3(ax, 2.8, '14 cm', '13 cm', '15 cm', '12 cm'); note(ax, 1.7, -1.15, '42 × 12 = 504 cm²', 13, RED); sv(fig, ax, '142_sol')
fig, ax = new(4.8, 3.2); sq(ax, 0, 0, 4.2, 2.5, 3, fc='#e3f1de'); note(ax, 2.1, -.3, '50 m', 12, BLUE); txt(ax, 4.35, 1.25, '30 m', 12, BLUE); note(ax, 2.1, 1.5, 'perimeter = 160 m', 13); note(ax, 2.1, .95, '160 × ₹200 = ₹32,000', 13, RED); sv(fig, ax, '143_sol')
fig, ax = new(3.8, 3.8); circ(ax, (0, 0), 1.8, lw=1.6); d, h = 1.1, math.sqrt(1.8 ** 2 - 1.1 ** 2)
for x, (p, q) in ((-d, 'AB'), (d, 'CD')): L(ax, (x, -h), (x, h), col=BLUE, lw=2.2); L(ax, (0, 0), (x, 0), ls='--', col=RED); rmark(ax, x, 0, .16, -1 if x > 0 else 1); s = 1.13 * 1.0; note(ax, x * 1.15, h + .16, p, 13); note(ax, x * 1.15, -h - .16, q, 13)
note(ax, 0, .22, 'O', 12); note(ax, -.55, -.2, 'd', 12, RED); note(ax, .55, -.2, 'd', 12, RED); txt(ax, -d + .1, .75, '12 cm', 11, BLUE); txt(ax, d - .1, .75, '12 cm', 11, BLUE, 'right'); sv(fig, ax, '145_sol')
fig, ax = new(3.6, 3); hemi(ax, 0, 1.7, 'r', True); note(ax, 0, -.75, '2πr² = 2772  →  r = 21 cm', 12, RED); sv(fig, ax, '146_sol')
cutcone('148_sol', 'heights 1 : 3  →  volumes 1 : 27')
fig, ax = new(4.4, 3.6); k = math.tan(math.radians(50)) * 1.5; poly(ax, [(0, 0), (3, 0), (1.5, k)]); L(ax, (0, 0), (-1.3, 0)); angle(ax, (0, 0), .45, 50, 180, '130°', 1.5); angle(ax, (0, 0), .5, 0, 50, '50°', 1.6, col=BLUE); angle(ax, (3, 0), .5, 130, 180, '50°', 1.6, col=BLUE); angle(ax, (1.5, k), .35, 230, 310, '80°', 1.8); [note(ax, x, y, t, 13) for x, y, t in ((0, -.22, 'B'), (3, -.22, 'C'), (1.5, k + .2, 'A'))]
for x in (.75, 2.25): sx = 1 if x < 1.5 else -1; L(ax, (x - .08, k / 2 + .07 * sx), (x + .08, k / 2 - .07 * sx), lw=1.6)
sv(fig, ax, '149_sol')
fig, ax = new(3.9, 4); r = 1.7; circ(ax, (0, 0), r, lw=1.6); A = (0, -r); B = cp(-30, r); L(ax, (-1.5, -r), (2.1, -r), lw=1.8); L(ax, A, (0, 0), B, A, lw=1.5); rmark(ax, 0, -r, .2, -1); angle(ax, A, .6, 0, 30); note(ax, 1.5, -1.47, '30°', 12, RED); angle(ax, (0, 0), .38, -90, -30, '60°', 1.75, col=BLUE); angle(ax, A, .42, 30, 90, '60°', 1.7, col=BLUE); [note(ax, x, y, t, 13) for x, y, t in ((0, .2, 'O'), (0, -r - .24, 'A'), (B[0] + .22, B[1], 'B'))]; sv(fig, ax, '150_sol')
