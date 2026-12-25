# Figures of set06 (28 June 2024 Shift 3): everything is redrawn.  python3 set06/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0))
def smooth(P, m=10):                                                             # Catmull-Rom curve through the points
    P = [P[0]] + list(P) + [P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i - 1:i + 3]
        for j in range(m):
            t = j / m; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * t ** 2 + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * t ** 3) for k in (0, 1)))
    return o + [P[-1]]
# ---- Q1, Q44 five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def sign(ax, x, y, k):
    if k == 'down': L(ax, *[(x + a, y + b) for a, b in ((-.06, .22), (.06, .22), (.06, -.04), (.14, -.04), (0, -.23), (-.14, -.04), (-.06, -.04), (-.06, .22))], lw=1.6)
    elif k == 'rib':                                                             # ribbon with a loop and a zigzag tail
        L(ax, *[(x + a, y + b) for a, b in smooth([(-.02, .06), (-.1, .16), (-.06, .25), (.03, .26), (.07, .18), (.03, .08), (-.04, -.02), (.02, -.12), (.1, -.22)])], lw=3)
        L(ax, *[(x + a, y + b) for a, b in ((.03, .08), (.0, -.03), (-.06, -.2), (-.1, -.06), (-.2, -.2))], lw=2.2)
    elif k == 'flo':                                                             # flower of eight bent petals
        for i in range(8):
            t = 45 * i; c = cp(t, .13); L(ax, *arcp(x + c[0], y + c[1], .085, .085, t - 110, t + 110), lw=1.6)
            L(ax, *[(x + r * math.cos(math.radians(t + q)), y + r * math.sin(math.radians(t + q))) for r, q in ((.02, -60), (.07, -25), (.12, 0), (.16, 22))], lw=1.4)
    else: note(ax, x, y, k, 18)
def rows(n, S, O):
    fig, ax = boxed(5); [sign(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sign(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
d, r, f = 'down', 'rib', 'flo'
rows(1, ((d, r, f, '&', 's'), ('&', f, d, 's', r), ('s', d, '&', r, f), (r, '&', 's', f, d)), ((f, '&', d, 's', r), (f, 's', r, d, '&'), ('&', d, f, 's', r), (d, r, 's', f, '&')))
rows(44, ('A8YRP', 'RA8PY', 'PRAY8', 'YPR8A'), ('Y8PAR', '8YARP', '8YPAR', 'A8YRP'))
# ---- Q4 Venn diagrams
for i, S in enumerate((VCH(), VALL(), [(0, 0, 1.3), (-.35, 0, .52), (.35, 0, .52)], [(0, 0, 1), (1.2, 0, 1), (3.4, 0, 1)])): venn(F(f'4_opt{i + 1}'), *S)
# ---- directions
path(F('5_sol'), [(0, 0), (0, 8), (2, 8), (2, -3), (-3, -3), (-3, 0)], ['8 km', '2 km', '11 km', '5 km', '3 km'], start='A', end='P', soff=(.6, -.1), eoff=(-.6, .1), back='3 km', boff=(0, .6, 'center'))
fig, ax = new(4.8, 4.2); k = .05; T = lambda x, y: (x * k, y * k); P = dict(B=(-35, 0), A=(0, 0), C=(0, 48), D=(23, 48), E=(23, 34), F=(-25, 34))
for a, b in ('BA', 'AC', 'CD', 'DE', 'EF'): arr(ax, T(*P[a]), T(*P[b]), 14)
L(ax, T(0, 0), T(-25, 34), col=RED, ls=D); [note(ax, *T(x, y), s, 12, BLUE) for x, y, s in ((-17, -4, '35 m'), (6, 17, '48 m'), (11, 51.5, '23 m'), (29, 41, '14 m'), (-11, 37, '48 m'))]
[note(ax, *T(x, y), s, 14) for s, x, y in (('B', -39, 0), ('A', 4, -2), ('C', -3, 51), ('D', 27, 50), ('E', 27, 32), ('F', -29, 34))]
arr(ax, T(42, 12), T(42, 28)); note(ax, *T(42, 32), 'N', 14); sv(fig, ax, '7_sol')
# ---- Q14 folded paper: quarter 63 x 105 (picture coordinates of the lower left quarter)
K = .0127; W, H = 63 * K, 105 * K
def quarter(ax, X0, Y0, side=1, up=0, cross=(0, 0), lines=0):                    # side = -1: right half (turned left-right); up = 1: upper half; cross = extra turn (left-right, upside down); lines = 1: thick lines not turned over
    U = lambda a, b, fl: (X0 + (a if side > 0 else 63 - a) * K, Y0 + (b if fl else 105 - b) * K)
    def cr(a, b): a = 56 - a if cross[0] else a; return U(a, (b + 27) if (up and cross[1]) else b, up and not cross[1])
    ln = lambda a, b: U(a, b - 55 if (up and lines) else b, up and not lines)
    for a1, b1, a2, b2 in ((10, 29, 46, 39), (19, 24, 30, 54)): L(ax, cr(a1, b1), cr(a2, b1), cr(a2, b2), cr(a1, b2), cr(a1, b1), lw=1.3)
    L(ax, ln(18, 65), ln(40, 88), lw=5.5); L(ax, ln(9, 71), ln(34, 96), lw=1.3); [ax.add_patch(Circle(ln(*q), .034, color='black')) for q in ((14, 91), (46, 94))]
fig, ax = new(6, 3.6); sq(ax, 0, 0, 2 * W, 2 * H, 1.6); X = 2.1; sq(ax, X, 0, W, 2 * H, 1.6); L(ax, (X + W, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4)
ax.add_patch(FancyArrowPatch((X + 1.35 * W, 1.4), (X + .6 * W, 1.4), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=15, lw=1.4, color='black'))
X = 4.2; sq(ax, X, 0, W, H, 1.6); L(ax, (X, H), (X, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4); L(ax, (X + W, H), (X + W, 2 * H), ls=D, lw=1.1)
ax.add_patch(FancyArrowPatch((X + .7 * W, H + .45), (X + .8 * W, H - .2), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black')); quarter(ax, X, 0); sv(fig, ax, '14_stem')
for i, o in enumerate(({}, dict(cross=(1, 0)), dict(lines=1), dict(cross=(0, 1)))):
    fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); [quarter(ax, x, 0, s) for x, s in ((0, 1), (W, -1))]; [quarter(ax, x, H, s, 1, **o) for x, s in ((0, 1), (W, -1))]; sv(fig, ax, f'14_opt{i + 1}')
# ---- dice
dice(F('19_stem'), ('V', 'R', 'M'), ('S', 'T', 'M')); dice(F('24_stem'), (3, 6, 2), (3, 2, 5), (3, 5, 4)); dice(F('27_stem'), ('B', 'T', 'C'), ('B', 'D', 'S')); dice(F('42_stem'), ('δ', 'θ', 'ε'), ('ε', 'η', 'ω'))
# ---- Q25 signs in a box, mirror below
def glyph(ax, x, y, t, sx=1, sy=1, rot=0, size=.36):
    p = TextPath((0, 0), t, size=size, prop=FontProperties(family='DejaVu Sans')); b = p.get_extents()
    ax.add_patch(PathPatch(p.transformed(Affine2D().translate(-(b.x0 + b.x1) / 2, -(b.y0 + b.y1) / 2).rotate_deg(rot).scale(sx, sy).translate(x, y)), fc='black', ec='black', lw=.3))
def box25(ax, S, up):                                                            # S = signs of the four corners: (sign, sx, sy)
    sq(ax, 0, 0, 2, 2, 1.6); s = 1 if up else -1; L(ax, *[(1 + a, 1 + s * b) for a, b in ((-.08, -.28), (-.08, .06), (-.17, .06), (0, .28), (.17, .06), (.08, .06), (.08, -.28), (-.08, -.28))], lw=1.4)
    for (x, y), (k, sx, sy) in zip(((.3, 1.68), (1.7, 1.68), (.3, .3), (1.7, .3)), S):
        if k == 'tri': L(ax, (x - .17, y - .14 * sy), (x + .17, y - .14 * sy), (x, y + .17 * sy), (x - .17, y - .14 * sy), lw=1.4)
        else: glyph(ax, x, y, k, sx, sy, 90 if k == 'B' else 0)
fig, ax = new(2.7, 3); box25(ax, (('tri', 1, 1), ('2', 1, 1), ('P', 1, 1), ('B', 1, 1)), 1); L(ax, (-.2, -.3), (2.2, -.3), lw=1.6); [L(ax, (-.2 + .2 * i, -.48), (.02 + .2 * i, -.3), lw=1) for i in range(12)]; note(ax, -.42, -.32, 'M', 15); note(ax, 2.42, -.32, 'N', 15); sv(fig, ax, '25_stem')
for i, (S, u) in enumerate((((('P', 1, -1), ('B', 1, -1), ('tri', 1, -1), ('2', 1, -1)), 0), ((('2', -1, 1), ('tri', 1, 1), ('P', -1, 1), ('B', 1, 1)), 1), ((('P', 1, -1), ('B', 1, -1), ('tri', 1, 1), ('2', 1, 1)), 0), ((('2', -1, 1), ('tri', 1, 1), ('B', 1, 1), ('P', -1, 1)), 1))):
    fig, ax = new(2.1, 2.1); box25(ax, S, u); sv(fig, ax, f'25_opt{i + 1}')
# ---- Q33 mirror image
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 33, 'Merga52', [Z('25argeM', {c: U for c in '25argeM'}), Z('52agreM', {'5': N, '2': N, 'M': U}), Z('25argeM', {'r': N, 'g': N}), Z('25agreM')], gap=.8)
# ---- Q36 rows of signs
def plus(ax, x0, S, z=1):
    for n, k, y, fs in zip(S, '+o*', (1.35, .8, .2), (15, 14, 19)): [note(ax, x0 + .16 + .182 * i, y, k, fs * z) for i in range(n)]
fig, ax = boxed(5, size=(9.5, 2.1)); [plus(ax, 1.6 * i, s, .85) for i, s in enumerate(((1, 1, 1), (3, 1, 1), (3, 4, 1), (3, 4, 5)))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '36_stem')
for i, s in enumerate(((5, 3, 5), (4, 4, 3), (8, 4, 5), (6, 4, 5))): fig, ax = boxed(1, size=(1.9, 1.9)); plus(ax, 0, s); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q37 five-sided figure with two forks, mirror on the right side
def fork(ax, body=1, tri=1, turned=0):                                           # +1 = point to the right; turned: lines of the forks go the other way
    sq(ax, 0, 0, 2.1, 2.1, 1.6); X = lambda a, s=body: 1.05 + s * a
    L(ax, (X(-.36), .64), (X(.24), .64), (X(.6), 1.05), (X(.24), 1.46), (X(-.36), 1.46), (X(-.36), .64), lw=1.6); L(ax, (X(-.11, tri), .86), (X(-.11, tri), 1.24), (X(.2, tri), 1.05), (X(-.11, tri), .86), lw=1.6)
    for s in (1, -1):
        Y = lambda b: 1.05 + s * b; L(ax, (X(.05), Y(.41)), (X(.05), Y(.83)), (X(-.36), Y(.83)), lw=1.6); bb = (.6, .73, .86) if turned else (.63, .8, .97); L(ax, (X(-.36), Y(bb[0])), (X(-.36), Y(bb[2])), lw=1.6); q = .08 if turned else -.08
        [L(ax, (X(-.36), Y(b)), (X(-.5), Y(b + q)), lw=1.6) for b in bb]
fig, ax = new(3.2, 3); fork(ax); L(ax, (2.45, 2.35), (2.45, -.25), lw=1.8); [L(ax, (2.45, 2.2 - .27 * i), (2.75, 1.95 - .27 * i), lw=1.2) for i in range(9)]; note(ax, 2.47, 2.58, 'M', 16); note(ax, 2.45, -.48, 'N', 16); sv(fig, ax, '37_stem')
for i, o in enumerate(((-1, -1), (-1, 1), (1, -1), (-1, -1, 1))): fig, ax = new(2.1, 2.1); fork(ax, *o); sv(fig, ax, f'37_opt{i + 1}')
# ---- data interpretation
tab(F('102_stem'), [['Student', 'Hindi\n(150)', 'English\n(100)', 'Geography\n(175)', 'Mathematics\n(120)', 'Physics\n(75)'], ['P', 85, 56, 65, 82, 90], ['Q', 76, 84, 52, 84, 76], ['R', 89, 98, 67, 60, 56], ['S', 82, 64, 56, 70, 80], ['T', 58, 68, 78, 68, 71], ['U', 64, 75, 94, 64, 60]], [1.2, 1.1, 1.2, 1.7, 2, 1.2], h=.54)
tab(F('109_stem'), [['Year', 'Hyderabad', 'Punjab', 'Pune', 'Kolkata', 'Delhi'], [2016, 520, 325, 152, 425, 545], [2017, 680, 475, 250, 765, 645], [2018, 874, 850, 179, 857, 820], [2019, 745, 780, 375, 856, 765], [2020, 954, 822, 425, 880, 923]], [.9, 1.7, 1.2, 1, 1.25, 1])
tab(F('121_stem'), [['Centre', 'Total number of\nregistered voters', 'Percentage of\npeople who voted'], ['Centre 1', 26000, '70%'], ['Centre 2', 28000, '60%'], ['Centre 3', 25000, '80%'], ['Centre 4', 30000, '76%']], [1.4, 2.6, 2.6], h=.58)
tab(F('128_stem'), [['Result', 'Section A', 'Section B', 'Section C', 'Section D'], ['Failed in both exams', 25, 22, 18, 20], ['Failed in half-yearly but\npassed in annual exam', 20, 25, 24, 12], ['Passed in half-yearly but\nfailed in annual exam', 12, 15, 8, 10], ['Passed in both exams', 15, 20, 22, 18]], [3.5, 1.45, 1.45, 1.45, 1.45], h=.6, title='Number of students')
tab(F('136_stem'), [['Factory', 1985, 1986, 1987, 1988, 1989], ['P', 20, 15, 24, 13, 17], ['Q', 16, 23, 41, 20, 15], ['R', 14, 21, 30, 16, 12], ['S', 25, 17, 15, 12, 22], ['T', 40, 32, 39, 41, 35], ['Total', 115, 108, 149, 102, 101]], [1.2] + [1] * 5, title='Yearly production (in thousands) of scooters')
tab(F('140_stem'), [['Activity / City', 'B', 'C', 'D', 'K'], ['P', 45, 30, 25, 35], ['Q', 25, 30, 35, 30], ['R', 30, 40, 40, 35]], [1.9, 1, 1, 1, 1], title='Activities (in % of the total of the city)')
R = [['', 'Professor', 'Assistant\nProfessor', 'Associate\nProfessor', 'Peon'], [2018, 80, '-', 100, '-', 90, '-', 60, '-'], [2019, 100, 60, 150, 40, 110, 30, 80, 10], [2020, 150, 40, 160, 30, 140, 40, 70, 20], [2021, 180, 60, 200, 50, 190, 50, 80, 30], [2022, 200, 80, 220, 60, 220, 60, 90, 40]]
fig, ax = new(7.4, 3.9); w, h, w0 = .85, .44, .95; X = [0] + [w0 + w * i for i in range(9)]; Y = [0, -.62] + [-.62 - h * i for i in range(1, 7)]; txt_ = lambda x, y, s, b=0: ax.text(x, y, str(s), ha='center', va='center', fontsize=12, fontweight='bold' if b else 'normal')
[L(ax, (0 if i != 1 else w0, y), (X[-1], y), lw=1.1) for i, y in enumerate(Y)]; [L(ax, (x, 0 if i % 2 == 1 or i == 0 else Y[1]), (x, Y[-1]), lw=1.1) for i, x in enumerate(X)]
txt_(w0 / 2, Y[2] / 2, 'Year', 1); [txt_(w0 + w * (2 * i + 1), -.31, s, 1) for i, s in enumerate(R[0][1:])]; [txt_(w0 + w * (i + .5), (Y[1] + Y[2]) / 2, ('New', 'Left')[i % 2], 1) for i in range(8)]
[txt_((X[j] + X[j + 1]) / 2, (Y[i + 1] + Y[i + 2]) / 2, s, j == 0) for i, q in enumerate(R[1:], 1) for j, s in enumerate(q)]; sv(fig, ax, '144_stem')
# ---- solution figures
fig, ax = new(3.6, 2.6); q = [(0, 0), (3, 0), (1, 1.8)]; poly(ax, q); L(ax, (0, 0), (3, 0), col=RED); labels(ax, [(-.18, -.05, 'A'), (3.18, -.05, 'C'), (1, 2, 'B')]); note(ax, 1.5, -.4, 'AB + BC > AC', 13, BLUE); sv(fig, ax, '101_sol')
fig, ax = new(6.8, 4.1); cyl(ax, 0, .9, 1.9, '7 cm', '12 cm'); arr(ax, (1.75, 1), (2.35, 1)); cone_(ax, 3.5, .8, 1.9, '7 cm', ''); cone_(ax, 5.9, 1.13, 1.9, '7√2 cm', ''); note(ax, 0, -1.15, '2 circles: 98π', 12); note(ax, 3.5, -1.15, 'circle: 49π', 12); note(ax, 5.9, -1.15, 'circle: 98π', 12); note(ax, 4.7, -1.6, 'together 147π', 12); sv(fig, ax, '103_sol')
fig, ax = new(4.2, 2.3); poly(ax, [(0, 0), (3.6, 0), (0, 1.5)]); rmark(ax, 0, 0, .16); note(ax, 1.8, -.22, '12 cm', 13, BLUE); note(ax, -.4, .75, '5 cm', 13, BLUE); note(ax, 2.15, .95, '13 cm', 13, BLUE); note(ax, 1.8, -.6, '13 + 12 + 5 = 30 cm', 12); sv(fig, ax, '104_sol')
fig, ax = new(4.2, 2.6); poly(ax, [(0, 0), (3.6, 0), (2.8, 1.5), (.7, 1.5)]); L(ax, (1.2, 0), (1.2, 1.5), col=RED, ls=D); rmark(ax, 1.2, 0, .14); note(ax, 1.62, .75, '18 cm', 13, RED); note(ax, 1.75, 1.7, 'a', 14, BLUE); note(ax, 1.8, -.22, 'b', 14, BLUE); note(ax, 1.8, -.6, 'a + b = 2 × 1188 ÷ 18 = 132 cm', 12); sv(fig, ax, '106_sol')
fig, ax = new(4, 3.9); C = [(-1, 0), (1, 0), (0, math.sqrt(3))]
ax.add_patch(Polygon(arcp(-1, 0, 1, 1, 60, 0) + arcp(1, 0, 1, 1, 180, 120) + arcp(0, math.sqrt(3), 1, 1, 300, 240), fc='#f4b183', ec='none')); [circ(ax, c, 1, lw=1.6) for c in C]; L(ax, *C, C[0], col=BLUE); [ax.add_patch(Circle(c, .035, color='black')) for c in C]
note(ax, -.5, -.17, '5', 13); note(ax, .5, -.17, '5', 13); [note(ax, *q, '60°', 11) for q in ((-.62, .2), (.62, .2), (0, 1.34))]; note(ax, 0, -1.28, 'side of the triangle = 10 cm', 12); sv(fig, ax, '118_sol')
fig, ax = new(3.4, 3.4); cone_(ax, 0, .8, 2.4, 'r = 5 cm', '18 cm', ll='l'); note(ax, 0, -1, 'l² = 5² + 18² = 349', 12); sv(fig, ax, '126_sol')
fig, ax = new(3.4, 3.4); cone_(ax, 0, .75, 2.4, 'r', '', ll='28 cm'); note(ax, 0, -1, 'CSA = 308 cm²', 12); sv(fig, ax, '127_sol')
fig, ax = new(3.8, 3.4); cone_(ax, 0, 1.35, 1.9, '15 ft', '20 ft', ll='25 ft'); note(ax, 0, -1.1, 'circumference = 30π ft', 12); sv(fig, ax, '149_sol')
