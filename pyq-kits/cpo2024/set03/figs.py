# Figures of set03 (27 June 2024 Shift 3): everything is redrawn.  python3 set03/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
from matplotlib.path import Path as MP
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
# ---- five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def sign(ax, x, y, k):
    if k == 'one': circ(ax, (x, y), .17, lw=1.6); note(ax, x, y - .01, '1', 13)
    elif k == 'two': ax.add_patch(Circle((x, y), .18, color='black')); note(ax, x, y - .01, '2', 13, 'white')
    elif k == 'dot': circ(ax, (x, y), .17, lw=1.6); ax.add_patch(Circle((x, y), .045, color='black'))
    elif k in ('circle', 'hexa', 'penta', 'diamond', 'star4', 'star6'): shape(ax, k, x, y, .17)
    else: note(ax, x, y, k, 19)
def rows(n, S, O):
    fig, ax = boxed(5); [sign(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sign(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
p, o, t, e, d = 'penta', 'one', 'two', 'dot', 'diamond'
rows(1, ((p, o, e, t, d), (t, e, p, d, o), (d, p, t, o, e), (o, t, d, e, p)), ((o, e, t, p, d), (t, p, e, d, o), (e, d, o, p, t), (p, o, d, e, t)))
h, q, g, r, w = 'Ƕ', '=', '≥', '¿', '↔'
rows(13, ((h, q, g, r, w), (w, q, h, r, g), (w, r, q, h, g), (g, r, w, h, q)), ((q, r, g, h, w), (w, g, q, r, h), (h, w, r, g, q), (g, h, r, w, q)))
c, x, a4, a6 = 'circle', 'hexa', 'star4', 'star6'
rows(38, ((c, x, d, a4, a6), (x, c, d, a4, a6), (a4, c, d, x, a6), (a4, c, d, a6, x)), ((a4, x, d, a6, c), (x, c, d, a4, a6), (a4, c, d, x, a6), (a4, a6, d, x, c)))
# ---- Q2 mirror image of letters
N, U, B = (1, 1), (-1, -1), (1, -1)
Z = lambda s, v: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 2, 'GwB74A', [Z('A47BwG', {'A': B, '4': B}), Z('A4B7wG', {'B': N, '7': N}), Z('A4B7wG', {'A': B, '4': B, 'B': N, '7': U, 'w': B}), Z('A47BwG', {})])
# ---- Q8, Q42 folded papers: quarter 63 x 105 (picture coordinates of the lower left quarter)
K = .0127; W, H = 63 * K, 105 * K
def quarter(ax, X0, Y0, sx, sy, n, v=''):
    T = lambda a, b: (X0 + (a if sx > 0 else 63 - a) * K, Y0 + ((105 - b) if sy > 0 else b) * K)
    ln = lambda *P: L(ax, *[T(*k) for k in P], lw=1.6)
    if n == 8:
        ar, di, ci = v or (17, 45, 0)
        ln((ar - 4, 15), (ar + 4, 15), (ar + 4, 32), (ar + 10, 32), (ar, 46), (ar - 10, 32), (ar - 4, 32), (ar - 4, 15))
        ax.add_patch(Polygon([T(di, 42), T(di + 10, 53), T(di, 64), T(di - 10, 53)], color='black')); u, z = (32, 22) if not ci else (17, 27)
        ax.add_patch(Circle(T(z, 86), 9 * K, fc='white', ec='black', lw=1.3)); ax.add_patch(Circle(T(u, 86), 9 * K, color='black'))
    else:
        ln((9, 50), (28, 50), (28, 28), (9, 50)); ln(*(((43, 28), (56, 41), (43, 54)) if v != 'out' else ((56, 28), (43, 41), (56, 54))))
        ln(*(((14, 81), (33, 71), (52, 81), (33, 91), (14, 81)) if v != 'tall' else ((23, 81), (33, 63), (43, 81), (33, 99), (23, 81))))
def fold(n):
    fig, ax = new(6, 3.6); sq(ax, 0, 0, 2 * W, 2 * H, 1.6); X = 2.1
    sq(ax, X, 0, W, 2 * H, 1.6); L(ax, (X + W, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4)
    ax.add_patch(FancyArrowPatch((X + 1.35 * W, 1.4), (X + .6 * W, 1.4), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=15, lw=1.4, color='black'))
    X = 4.2; sq(ax, X, 0, W, H, 1.6); L(ax, (X, H), (X, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4); L(ax, (X + W, H), (X + W, 2 * H), ls=D, lw=1.1)
    ax.add_patch(FancyArrowPatch((X + .7 * W, H + .4), (X + .72 * W, H - .28), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black')); quarter(ax, X, 0, 1, 1, n); sv(fig, ax, f'{n}_stem')
fold(8); fold(42)
def full(n, i, sy, va=''):                                                       # sy = -1: the upper half is turned over, as it should be
    fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1, 1, n); quarter(ax, W, 0, -1, 1, n); va = va if isinstance(va, list) else [va, va]
    quarter(ax, 0, H, 1, sy, n, va[0]); quarter(ax, W, H, -1, sy, n, va[1]); sv(fig, ax, f'{n}_opt{i}')
full(8, 1, -1); full(8, 3, -1, [(17, 45, 1)] * 2); full(8, 4, -1, [(45, 17, 0), ''])
fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1, 1, 8); quarter(ax, W, 0, -1, 1, 8)     # choice 2: circles on top, arrows down
for s, X0 in ((1, 0), (-1, W)):
    T = lambda a, b: (X0 + (a if s > 0 else 63 - a) * K, H + b * K); y = [T(*k) for k in ((13, 46), (21, 46), (21, 29), (27, 29), (17, 15), (7, 29), (13, 29), (13, 46))]; L(ax, *y, lw=1.6)
    ax.add_patch(Polygon([T(45, 42), T(55, 53), T(45, 64), T(35, 53)], color='black')); ax.add_patch(Circle(T(22, 86), 9 * K, fc='white', ec='black', lw=1.3)); ax.add_patch(Circle(T(32, 86), 9 * K, color='black'))
sv(fig, ax, '8_opt2')
full(42, 1, -1, 'out'); full(42, 3, -1); full(42, 4, -1, 'tall')
fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1, 1, 42); quarter(ax, W, 0, -1, 1, 42)    # choice 2: triangles not turned over
for s, X0 in ((1, 0), (-1, W)):
    T = lambda a, b: (X0 + (a if s > 0 else 63 - a) * K, H + b * K); [L(ax, *[T(*k) for k in P], lw=1.6) for P in (((9, 30), (28, 30), (28, 52), (9, 30)), ((43, 28), (56, 41), (43, 54)), ((14, 81), (33, 71), (52, 81), (33, 91), (14, 81)))]
sv(fig, ax, '42_opt2')
# ---- Venn diagrams Q11, Q19, Q48
IN2 = [(0, 0, 1.3), (-.55, -.25, .38), (.62, -.25, .38)]; ONE = [(0, 0, 1), (0, 0, .5), (2.3, 0, .75)]; INX = [(0, 0, 1.3), (-.22, -.1, .45), (.32, -.1, .45)]
for n, S in ((11, ([(0, 0, 1), (-.35, 0, .32), (2.2, 0, 1)], VCH(), [(0, 0, 1), (2.3, 0, 1), (3.5, 0, 1)], V3())), (19, (IN2, ONE, VCH(), INX)), (48, (INX, [(0, 0, 1), (1.15, 0, 1), (3.4, 0, 1)], IN2, [(0, 0, 1.3), (0, .05, .8), (0, .05, .3)]))): [venn(F(f'{n}_opt{i + 1}'), *s) for i, s in enumerate(S)]
# ---- Q22 embedded figure
TT = [[(69, 22), (104, 60), (82, 82), (47, 42), (69, 22)], [(87, 41), (122, 5), (140, 24), (104, 60)]]
sv(*pic((2, 1), TT + [[(117, 0), (226, 0), (172, 57), (117, 0)]], lw=2.2), '22_stem')
B22 = [RR(0, 0, 226, 226), [(0, 113), (226, 113)], [(117, 0), (226, 113)], [(226, 0), (117, 113), (226, 226)], [(226, 113), (113, 226), (0, 113)]] + TT
[sv(*pic((2.2, 2.2), B22, sx=a, sy=b), f'22_opt{i + 1}') for i, (a, b) in enumerate(((-1, -1), (-1, 1), (1, 1), (1, -1)))]
# ---- Q32 embedded figure with circle
fig, ax = pic((2.8, 2), [RR(68, 1292, 197, 1387), elp(150, 1339.5, 47, 47.5), [(197, 1387), (243, 1387), (197, 1292), (153, 1387)]], lw=1.8); note(ax, 1.5, -14.15, 'X', 16); sv(fig, ax, '32_stem')
sv(*pic((3.4, 1.6), [RR(111, 166, 213, 239), elp(177, 202.5, 36, 36.5), [(213, 239), (245, 166), (276, 239), (213, 239)]], lw=1.8), '32_opt1')
sv(*pic((2.6, 1.7), [[(110, 353), (110, 264), (206, 264)], [(110, 353), (246, 353), (206, 264), (167, 353)], [(206, 264), (206, 353)], [(130, 264), (116, 353)], [(158, 264), (145, 353)], elp(206, 308.5, 44, 44.5)], lw=1.8), '32_opt2')
sv(*pic((3.4, 1.6), [RR(124, 380, 282, 453), elp(143, 416.5, 35, 36.5), elp(202, 416.5, 35, 36.5), [(282, 453), (243, 380), (206, 453)]], lw=1.8), '32_opt3')
sv(*pic((2.8, 2.2), [[(111, 591), (127, 524), (225, 524)], [(111, 591), (259, 591), (225, 524), (193, 591)], [(146, 591), (146, 524), (186, 475), (225, 524), (225, 591)], [(164, 524), (151, 591)], elp(191.5, 557.5, 33, 33.5)], lw=1.8), '32_opt4')
# ---- Q40 curve with arrow and dot (Catmull-Rom through the points)
C40 = [(131, 39), (105, 46), (83, 59), (79, 75), (92, 90), (113, 99), (131, 98), (138, 90), (132, 80), (116, 79), (98, 86), (84, 100), (78, 117), (82, 131), (98, 141), (122, 148), (141, 150), (146, 142), (141, 130), (127, 126), (110, 131), (100, 142), (104, 152), (122, 159), (136, 167), (137, 178), (124, 187), (98, 190)]
def smooth(P, m=8):
    P = [P[0]] + P + [P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c_, e_ = P[i - 1:i + 3]
        for j in range(m):
            t_ = j / m; o.append(tuple(.5 * (2 * b[k] + (c_[k] - a[k]) * t_ + (2 * a[k] - 5 * b[k] + 4 * c_[k] - e_[k]) * t_ ** 2 + (3 * b[k] - a[k] - 3 * c_[k] + e_[k]) * t_ ** 3) for k in (0, 1)))
    return o + [P[-1]]
def curve(ax, f):
    R = lambda P: [(a / 100, -b / 100) for a, b in map(f, P)]
    L(ax, *R(RR(0, 0, 232, 232)), lw=1.8); L(ax, *R(smooth(C40)), lw=1.7); ax.add_patch(Polygon(R([(140, 39), (127, 33), (127, 46)]), color='black')); ax.add_patch(Circle(R([(98, 190)])[0], .07, color='black'))
fig, ax = new(3.4, 3); curve(ax, lambda k: k); L(ax, (2.7, .3), (2.7, -2.6), lw=2); [L(ax, (2.7, .1 - .28 * i), (3.02, -.15 - .28 * i), lw=1.2) for i in range(10)]; note(ax, 2.72, .52, 'M', 15); note(ax, 2.7, -2.85, 'N', 15); sv(fig, ax, '40_stem')
for i, f in enumerate((lambda k: (k[0], 232 - k[1]), lambda k: (232 - k[0], 232 - k[1]), lambda k: (232 - k[0], k[1]), lambda k: (k[1], k[0]))): fig, ax = new(2.2, 2.2); curve(ax, f); sv(fig, ax, f'40_opt{i + 1}')
# ---- dice
dice(F('44_stem'), (1, 2, 3), (1, 3, 4), (1, 4, 5)); dice(F('49_stem'), (2, 10, 12), (2, 8, 6))
# ---- directions
fig, ax = new(6.4, 4.8); Q = [(0, 0), (-38, 0), (-38, 19), (-13, 19), (-13, 40), (-51, 40), (-51, 15)]
[ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=15, lw=1.7, color='black', shrinkA=0, shrinkB=0)) for a, b in zip(Q, Q[1:])]
L(ax, (-51, 15), (0, 15), col=RED, ls=D, lw=1.6); [ax.add_patch(Circle(k, .7, color=z)) for k, z in (((0, 0), 'black'), ((-51, 15), 'black'), ((0, 15), RED))]
for X0, Y0, s in ((-19, -2.2, '38 m'), (-42, 8, '19 m'), (-25, 21.2, '25 m'), (-9, 30, '21 m'), (-32, 42.2, '38 m'), (-55.2, 28, '25 m')): note(ax, X0, Y0, s, 12, BLUE)
note(ax, 3.5, 7.5, '15 m', 12, RED); L(ax, (0, 0), (0, 15), col=RED, ls=D, lw=1.2); note(ax, 1, -2.4, 'House', 12); note(ax, 4.2, 16.4, 'Pole', 12); note(ax, -53.6, 14, 'X', 13); note(ax, -21, 12.8, '51 m', 12, RED)
ax.add_patch(FancyArrowPatch((4, 33), (4, 41), arrowstyle='-|>', mutation_scale=15, lw=1.5, color='black')); note(ax, 4, 43, 'N', 13); sv(fig, ax, '39_sol')
path(F('41_sol'), [(0, 0), (0, -20), (5, -20), (5, 10), (13, 10), (13, 0)], ['20 km', '5 km', '30 km', '8 km', '10 km'], start='A', end='Q', soff=(-1.4, 1), eoff=(1.4, -1), back='13 km', boff=(2.6, 1.4, 'center'), sides=[-1, -1, -1, 1, 1])
# ---- data interpretation
T5 = [['City', 'MBA', 'Science', 'Engineering', 'Medicine', 'MCA', 'Total'], ['A', 1200, 2560, 4520, 1100, 960, 10340], ['B', 1350, 2650, 5100, 1050, 850, 11000], ['C', 1250, 2640, 4580, 1120, 750, 10340], ['D', 1960, 1250, 3500, 1850, 1600, 10160], ['E', 1200, 2100, 3500, 1960, 1540, 10300], ['Total', 6960, 11200, 21200, 7080, 5700, 52140]]
for n in (105, 126): tab(F(f'{n}_stem'), T5, [.9, .95, 1.25, 1.75, 1.45, .95, 1])
bars(F('110_stem'), ['2015', '2016', '2017', '2018', '2019', '2020'], [('', [1200, 600, 500, 1000, 1400, 700])], 1600, 200, w=.45, title='No. of employees')
tab(F('122_stem'), [['Year', 'Emazon', 'Clipkart', 'Twiggy', 'Tomato', 'Pyntra'], ['2016', '2.4', '4.5', '1.2', '0.9', '4.2'], ['2017', '1.8', '5.4', '1.5', '1.2', '5.6'], ['2018', '3.2', '7.2', '2.4', '2.1', '6.3'], ['2019', '3.9', '5.6', '2.8', '2.7', '6.5'], ['2020', '4.2', '6.4', '3.2', '3.3', '7.0'], ['2021', '5.0', '7.2', '3.6', '3.6', '7.2']], [.9] + [1.15] * 5, title='Number of delivery partners (in thousands)')
tab(F('143_stem'), [['Colleges', 'Male\nteachers', '% of trained\nmale teachers', 'Female\nteachers', '% of trained\nfemale teachers'], ['A', 225, 44, 175, 40], ['B', 250, 30, 128, 25], ['C', 290, 55, 100, 45], ['D', 350, 60, 150, 30]], [1.3, 1.3, 2, 1.3, 2.1], h=.62)
tab(F('147_stem'), [['Type of car', '1989', '1990', '1991', '1992', '1993', '1994', 'Total'], ['P', 8, 20, 16, 17, 21, 6, 88], ['Q', 16, 10, 14, 12, 12, 14, 78], ['R', 21, 17, 16, 15, 13, 8, 90], ['S', 4, 6, 10, 16, 20, 31, 87], ['T', 25, 18, 19, 30, 14, 27, 133], ['Total', 74, 71, 75, 90, 80, 86, 476]], [1.5] + [.8] * 7)
pie2(F('148_stem'), [('Food', 120), ('Infrastructure', 105), ('Savings', 60), ('Education', 30), ('Other', 45)], 'Monthly savings and expenditure of a family')
# ---- solution figures
fig, ax = new(5.6, 2.8)
for X0, k, A_, B_, C_, s, ar in ((0, .8, 'X', 'Y', 'Z', '2.4 cm', '16 cm²'), (3, 1, 'L', 'M', 'N', '? = 3 cm', '25 cm²')):
    V = [(X0 + 1.1 * k, 2.1 * k), (X0, 0), (X0 + 2.6 * k, 0)]; poly(ax, V); labels(ax, [(V[0][0], V[0][1] + .2, A_), (X0 - .18, -.1, B_), (V[2][0] + .18, -.1, C_)]); note(ax, X0 + 1.3 * k, -.28, s, 12, BLUE); note(ax, X0 + 1.2 * k, .7 * k, ar, 12)
sv(fig, ax, '101_sol')
fig, ax = new(5, 3.2); R_, r_ = 1.75, 1.25; l_ = 2 * math.sqrt(R_ * r_); circ(ax, (0, R_), R_); circ(ax, (l_, r_), r_); L(ax, (-1.4, 0), (l_ + 1.3, 0)); L(ax, (0, 0), (0, R_), (l_, r_), (l_, 0), col=RED); rmark(ax, 0, 0); rmark(ax, l_, 0, .2, -1); note(ax, -.35, .9, '35', 12, RED); note(ax, l_ + .32, .62, '25', 12, RED); note(ax, l_ / 2, 1.75, '60', 12, RED); note(ax, l_ / 2, -.3, '10√35 = 59.16 cm', 12, BLUE); sv(fig, ax, '113_sol')
rtri(F('124_sol'), 5, 12 * .45, 'BC = 5 cm', 'AB = 12 cm', 'AC = 13 cm')
fig, ax = new(3.6, 3.2); s_ = math.sqrt(3); poly(ax, [(0, 0), (2, 0), (1, s_)]); L(ax, (1, 0), (1, s_), col=RED, lw=1.8); rmark(ax, 1, 0, .14); labels(ax, [(-.12, -.06, 'D'), (2.12, -.06, 'E'), (1, s_ + .12, 'F'), (1, -.14, 'G')]); note(ax, .5, -.14, '6', 12, BLUE); note(ax, 1.5, -.14, '6', 12, BLUE); note(ax, .36, .95, '12', 12, BLUE); txt(ax, 1.06, .75, '6√3', 13, RED); sv(fig, ax, '140_sol')
fig, ax = new(6.6, 2.8); sq(ax, 0, 0, 3.6, 1.5); [ax.add_patch(Rectangle(k, .3, .3, fc='#f3b6a8', ec='black', lw=1.1)) for k in ((0, 0), (3.3, 0), (0, 1.2), (3.3, 1.2))]; L(ax, (.3, .3), (3.3, .3), (3.3, 1.2), (.3, 1.2), (.3, .3), ls=D, lw=1.1); note(ax, 1.8, .75, '50 × 15', 13); note(ax, 1.8, -.2, '60 cm', 12, BLUE); note(ax, -.35, .75, '25', 12, BLUE); note(ax, .15, 1.65, '5', 12, RED); cub(ax, 3, .9, .3, '50 cm', '15', '5', x=4.6, y=.4); sv(fig, ax, '108_sol')
fig, ax = new(3, 3); ball(ax, 0, 0, 1.4, ' '); note(ax, .1, -.75, 'r = 14 cm', 13, BLUE); sv(fig, ax, '118_sol')
fig, ax = new(4.8, 2.9); ball(ax, 0, 0, 1, ' '); ball(ax, 3, .4, 1.4, ' '); note(ax, 0, -.55, 'r', 13, BLUE); note(ax, 3, -.35, '1.4 r', 13, BLUE); note(ax, 0, -1.25, 'area = 1', 12); note(ax, 3, -1.25, 'area = 1.96', 12); sv(fig, ax, '130_sol')
fig, ax = new(3.4, 3.4); cyl(ax, 0, 1.4, 2.6, '', '42 cm', inner=.8); note(ax, 0, -.75, 'R = 7 cm, r = 4 cm', 12, BLUE); sv(fig, ax, '145_sol')
fig, ax = new(4.6, 2.9); ball(ax, 0, 0, .6, ' '); ball(ax, 2.7, .8, 1.4, ' '); note(ax, 0, -.36, 'r = 3', 11, BLUE); note(ax, 2.7, .05, 'r = 7', 13, BLUE); note(ax, 0, -.85, 'V = 27', 12); note(ax, 2.7, -.85, 'V = 343', 12); sv(fig, ax, '149_sol')
