# Figures of set03 (3 October 2023 Shift 3): everything is redrawn.  python3 set03/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
T3_ = lambda *p: [*p, p[0]]
# ---- Q3 letters in a mirror
mirror(F, 3, 'Jm45ae', ([(c, -1, 1) for c in 'ea54mJ'], [('e', -1, 1), ('a', -1, 1), ('4', 1, 1), ('5', 1, 1), ('m', -1, 1), ('J', -1, 1)],
                        [('e', -1, -1), ('a', -1, 1), ('5', -1, 1), ('4', -1, 1), ('m', -1, -1), ('J', -1, 1)], [('e', -1, 1), ('a', -1, -1), ('5', -1, -1), ('4', -1, -1), ('m', -1, 1), ('J', -1, -1)]))
# ---- Q13 right-angled triangles
t1, t2, t3 = T3_((6, 24), (6, 109), (78, 109)), T3_((17, 42), (101, 42), (17, 109)), T3_((34, 7), (101, 7), (101, 92))
clk(F('13_stem'), 110, 116, [t1, t2, t3], k=40, size=(2.4, 2.5))
for i, S in enumerate(([T3_((8, 6), (73, 6), (73, 90)), T3_((105, 30), (105, 96), (20, 96))], [T3_((24, 18), (108, 18), (24, 87)), T3_((93, 8), (93, 76), (9, 76))], [T3_((6, 40), (98, 40), (6, 105)), T3_((30, 8), (87, 55), (35, 121))], [t1, t2])): clk(F(f'13_opt{i + 1}'), 116, 126, S, k=40, size=(2.2, 2.3))
# ---- Q17 signs in a box
def five(ax, x0, tl, top, mid, foot, br, rot=0):
    sq(ax, x0, 0, 2, 2, 1.7)
    for t, x, y in ((tl, .24, 1.72), (top, 1, 1.72), (mid, .98, 1), (foot, 1, .24), (br, 1.74, .24)):
        if t == 'o': circ(ax, (x0 + x, y), .13, lw=1.7)
        elif t == 't': L(ax, *T3_((x0 + x - .14, y - .12), (x0 + x + .14, y - .12), (x0 + x, y + .14)), lw=1.7)
        elif t == 'q': sq(ax, x0 + x - .13, y - .13, .26, .26, 1.7)
        else: ax.text(x0 + x, y, t, ha='center', va='center', fontsize=16, family='serif', rotation=90 if t == 'D' else 0)
fig, ax = new(8.6, 1.9); [five(ax, 2 * i, *s) for i, s in enumerate((('X', 'o', 'S', 'T', 't'), ('t', 'T', 'C', 'o', 'X'), ('X', 'o', 'q', 'T', 't'), ('t', 'T', 'D', 'o', 'X')))]; sq(ax, 8, 0, 2, 2, 1.7); note(ax, 9, 1, '?', 28); sv(fig, ax, '17_stem')
for i, s in enumerate((('X', 'o', 'D', 'T', 't'), ('t', 'o', 'P', 'T', 'X'), ('X', 'o', 'P', 'T', 't'), ('X', 'T', 'P', 'o', 't'))): fig, ax = new(2, 2); five(ax, 0, *s); sv(fig, ax, f'17_opt{i + 1}')
# ---- Q18 strip with a notch, picture coordinates
clk(F('18_stem'), 54, 80, [T3_((18, 6), (47, 54), (33, 54), (33, 74), (6, 27))], k=40, size=(1.2, 1.7))
B_ = [R(6, 6, 104, 104), [(39, 6), (8, 102)], [(39, 6), (102, 54)], [(73, 6), (30, 81), (8, 102)], [(6, 36), (102, 54)], [(8, 102), (102, 54)], [(45, 54), (59, 54), (59, 104)], [(30, 81), (92, 81)]]
c18 = B_ + [[(61, 27), (92, 81)], [(102, 54), (88, 54), (88, 104)]]; up = lambda S: [[(x, 110 - y) for x, y in p] for p in S]
for i, S in enumerate((B_ + [[(73, 6), (102, 54)], [(61, 27), (73, 48.6)], [(6, 6), (30, 81)], [(83, 64), (104, 104)], [(88, 61), (88, 81)], [(33, 89.5), (59, 104), (92, 81)]],
                       up(B_[:6]) + [[(45, 56), (59, 56), (59, 29)], [(30, 29), (92, 29), (61, 83)], [(73, 104), (102, 56)], [(102, 56), (88, 56), (88, 6)], [(30, 29), (87, 6)]], c18 + [[(73, 6), (78, 30), (80, 50)]], c18 + [[(73, 6), (102, 54)]])): clk(F(f'18_opt{i + 1}'), 110, 110, S, k=40, size=(2.5, 2.5), lw=1.7)
# ---- Q21 bent line with n short lines
def zed(ax, x0, n, up=False, turn=1, w=2.2, at=.4):                                    # turn = -1: turned over; at = place of the first short line
    sq(ax, x0, 0, w, 2.2, 1.6); c = (x0 + w / 2, 1.1)
    P = [(-.75, .45 * turn), (-.75, 0), (.75, 0), (.75, -.45 * turn)]; K = [[(-.75 + at + .13 * i, -.24), (-.75 + at + .13 * i, .24)] for i in range(n)]
    f = (lambda x, y: (c[0] - y, c[1] - x)) if up else (lambda x, y: (c[0] + x, c[1] + y))
    for q in [P] + K: L(ax, *[f(*p) for p in q], lw=1.6)
fig, ax = new(8, 2.1); [zed(ax, 2.2 * i, i + 1, i % 2 == 1, at=.68 if i == 0 else .4) for i in range(4)]; sv(fig, ax, '21_stem')
for i, (n, t) in enumerate(((5, 1), (5, -1), (4, 1), (4, -1))): fig, ax = new(2.1, 2.1); zed(ax, 0, n, turn=t, at=.5); sv(fig, ax, f'21_opt{i + 1}')
# ---- Q24 triangle with a band; blk = black corners: l, r, t
def tria(ax, blk, turn=1):
    H = 1.6; q = lambda x, y: (x, y if turn > 0 else H - y); poly(ax, [q(-1, 0), q(1, 0), q(0, H)], 'white', 1.6); f = lambda y: 1 - y / H
    for y in (.68, .92): L(ax, q(-f(y), y), q(f(y), y), lw=1.5)
    ax.add_patch(Polygon([q(-.17, .68), q(.17, .68), q(.17, .92), q(-.17, .92)], fc='black', ec='black')); e = .15
    for k in blk: ax.add_patch(Polygon([q(*p) for p in dict(l=[(-1, 0), (-1 + 2 * e, 0), (-1 + e, e * H)], r=[(1, 0), (1 - 2 * e, 0), (1 - e, e * H)], t=[(0, H), (-e, H - e * H), (e, H - e * H)])[k]], fc='black', ec='black'))
fig, ax = new(3.4, 2.6); tria(ax, 'r'); L(ax, (1.45, -.3), (1.45, 1.9)); note(ax, 1.65, 1.95, 'M', 14); note(ax, 1.65, -.3, 'N', 14); sv(fig, ax, '24_stem')
for i, (b, t) in enumerate((('lt', 1), ('l', 1), ('t', 1), ('l', -1))): fig, ax = new(2.2, 2); tria(ax, b, t); sv(fig, ax, f'24_opt{i + 1}')
# ---- Q33 picture coordinates; the right choice is cut out of the stem itself
S33 = [R(6, 6, 127, 149), [(66, 7), (38, 31), (49, 73), (84, 73), (95, 32), (66, 7)], R(56, 35, 107, 140), [(57, 56), (127, 21)], [(8, 58), (127, 127)], [(107, 57), (126, 85), (107, 114), (87, 85), (107, 57)], [(37, 60), (7, 148)], [(49, 73), (49, 128), (29, 128), (43, 149)], [(84, 73), (84, 128), (103, 128), (89, 149)], [(6, 56), (127, 56)]]
def cut(p, q, x0, y0, x1, y1):
    dx, dy = q[0] - p[0], q[1] - p[1]; a, b = 0, 1
    for d, e in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if d == 0:
            if e < 0: return
        elif d < 0: a = max(a, e / d)
        else: b = min(b, e / d)
    return [(p[0] + a * dx, p[1] + a * dy), (p[0] + b * dx, p[1] + b * dy)] if a < b else None
fat = lambda *Z: lambda ax, T: [L(ax, *T(z), lw=4) for z in Z]
clk(F('33_stem'), 132, 154, S33, [(23.5, 68, 14, 58, 0, 360)], k=40, size=(3.6, 4.2), lw=1.8, extra=fat([(6, 56), (127, 56)], [(49, 73), (84, 73)]))
W = (54, 52, 109, 107); C33 = [c for p in S33 for a, b in zip(p, p[1:]) for c in [cut(a, b, *W)] if c]; mv = lambda S: [[(x - 49, y - 47) for x, y in p] for p in S]
clk(F('33_opt2'), 64, 64, mv(C33), k=30, size=(2, 2), extra=fat(*mv([[(54, 56), (109, 56)], [(54, 73), (84, 73)]])))
clk(F('33_opt1'), 115, 42, [[(17, 14), (39, 14), (39, 9)], [(17, 14), (33, 37)], [(17, 37), (110, 37)], [(49, 9), (49, 26.5), (107.5, 26.5), (107.5, 9)], [(81, 9), (81, 14), (103, 14), (87, 37)]], [(24.5, 6, 18.5, 31, 180, 360)], k=30, size=(3.2, 1.4))
clk(F('33_opt3'), 53, 64, [[(4, 60), (4, 7), (48, 7), (31, 41), (27, 60)], [(8, 42), (8, 60)], [(32, 42), (32, 60)], [(4, 45), (49, 45)], [(8, 47), (33, 60)], [(31, 41), (48, 58)], [(48, 28), (48, 58)]], [(20, 42, 12, 32, 0, 180)], k=30, size=(1.8, 2))
clk(F('33_opt4'), 52, 82, [[(6, 8), (47, 8)], [(11, 6), (7, 22), (7, 71), (47, 71)], [(47, 5), (47, 73)], [(28, 5), (28, 73)], T3_((28, 8), (46, 33), (28, 57), (10, 33)), [(7, 58), (28, 58)], [(28, 57), (17, 79)]], k=30, size=(1.8, 2.6), extra=fat([(6, 8), (47, 8)]))
# ---- Q36 circles: b = black in the left column, w = white (column, row)
def cirs(ax, x0, b, w): sq(ax, x0, 0, 2.4, 2.2, 1.7); [circ(ax, (x0 + .34, 1.85 - .5 * r), .2, fc='black', lw=1.4) for r in b]; [circ(ax, (x0 + .34 + .56 * c, 1.85 - .5 * r), .2, lw=1.4) for c, r in w]
fig, ax = new(8.4, 2); [cirs(ax, 2.4 * i, range(n), w) for i, (n, w) in enumerate(((1, [(1, 0), (2, 0), (3, 0), (3, 1)]), (2, [(1, 0), (2, 0), (3, 0)]), (3, [(1, 0), (2, 0)])))]; sq(ax, 7.2, 0, 2.4, 2.2, 1.7); note(ax, 8.4, 1.1, '?', 28); sv(fig, ax, '36_stem')
for i, (b, w) in enumerate(((range(4), [(1, 0)]), ((1, 2, 3), [(0, 0), (1, 0)]), ((1, 2, 3), [(0, 0)]), (range(4), []))): fig, ax = new(2.3, 2.1); cirs(ax, 0, b, w); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q43 the four choices are one picture turned over
S43 = [R(2, 2, 93, 93), [(2, 47.5), (93, 47.5)], R(6, 12, 22, 29), [(22, 20), (28, 20), (28, 39), (10, 39), (10, 29)], [(47.5, 93), (47.5, 47.5), (62, 61), (62, 93)], [(62, 61), (93, 61)]]
clk(F('43_stem'), 76, 34, [[(25, 4), (70, 4)], T3_((10, 12), (28, 12), (28, 31), (22, 31), (22, 22), (10, 22))], [(47.5, 4, 22.5, 21, 180, 360)], k=40, size=(1.8, .9))
for i, (a, b) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))): clk(F(f'43_opt{i + 1}'), 95, 95, S43, [(47.5, 47.5, 22.5, 21, 0, 180), (47.5, 47.5, 22.5, 24, 180, 270)], sx=a, sy=b, k=40, size=(2.3, 2.3), lw=1.7)
# ---- Q45 circle with an arrow at the angle a; s = small circle on the side of the arrow (1) or away from it (-1)
def dart(ax, a, s=1, c=(0, 0)):
    sq(ax, -1, -.95, 2, 1.9, 1.7); r = .5; u, v = cp(a), cp(a + 90); g = lambda p, q: (c[0] + p * u[0] + q * v[0], c[1] + p * u[1] + q * v[1])
    circ(ax, c, r, lw=1.6); L(ax, g(0, r), g(0, -r), lw=1.5); circ(ax, g(.24 * s, 0), .11, lw=1.5); L(ax, g(r, 0), g(r + .24, 0), lw=1.5); L(ax, *T3_(g(r + .24, .16), g(r + .24, -.16), g(r + .5, 0)), lw=1.5)
fig, ax = new(3.4, 2.7); dart(ax, 142, c=(.12, -.05)); L(ax, (1.55, -1.1), (1.55, 1.1)); note(ax, 1.78, 1.05, 'M', 15); note(ax, 1.78, -1.05, 'N', 15); sv(fig, ax, '45_stem')
for i, (a, s, c) in enumerate(((142, -1, (.12, -.05)), (222, 1, (.12, .1)), (38, 1, (-.12, -.05)), (270, -1, (0, .3)))): fig, ax = new(2.1, 2); dart(ax, a, s, c); sv(fig, ax, f'45_opt{i + 1}')
# ---- Q48 square of triangles with a rectangle
S48 = [R(2, 2, 94, 94), [(48, 2), (48, 94)], [(48, 2), (2, 48), (48, 94)], R(32, 30, 48, 66), [(48, 48), (94, 48)], [(48, 48), (94, 2)], [(48, 48), (94, 94)], [(69, 27), (94, 48)], [(69, 69), (94, 48)]]; mp = lambda f: [[f(x, y) for x, y in p] for p in S48]
clk(F('48_stem'), 72, 74, [R(5, 30, 21, 66), [(21, 48), (67, 48), (42, 69), (21, 48)], [(67, 48), (42, 27), (67, 2), (67, 48)]], k=40, size=(1.8, 1.8))
for i, S in enumerate((mp(lambda x, y: (y, 96 - x)), S48, mp(lambda x, y: (y, x)), mp(lambda x, y: (96 - x, y)))): clk(F(f'48_opt{i + 1}'), 96, 96, S, k=40, size=(2.3, 2.3), lw=1.7)
# ---- data interpretation
tab(F('102_stem'), [['Firm', 2012, 2013, 2014, 2015, 2016], ['P', 50, 45, 49, 56, 57], ['Q', 46, 48, 50, 55, 62], ['R', 70, 65, 63, 68, 73], ['S', 38, 47, 56, 60, 69]], [1.1] + [1] * 5)
pie2(F('108_stem'), [('Saving', 15), ('Transport', 5), ('Education of children', 12), ('Housing', 15), ('Clothing', 10), ('Food', 23), ('Other', 20)], title='Expenditure and savings of a family in 2021', suf='%')
tab(F('113_stem'), [['Year', 'College A', 'College B', 'College C', 'College D'], [2019, 68, 78, 56, 78], [2020, 72, 86, 78, 82], [2021, 78, 91, 82, 85], [2022, 80, 87, 84, 87]], [1] + [1.55] * 4)
bars(F('115_stem'), list('ABCDE'), [('Number of boys', [80, 30, 95, 65, 60]), ('Number of girls', [70, 35, 45, 25, 55])], 100, 10, xl='Section', yl='Students', cols=('#c9c9c9', 'black'))
tab(F('118_stem'), [['Year', 'Rice', 'Wheat', 'Coarse grains', 'Pulses'], ['1960-62', 161, 62, 131, 61], ['1970-72', 197, 81, 116, 64], ['1980-82', 187, 116, 103, 46], ['1990-92', 189, 124, 101, 44], ['2000-02', 201, 137, 86, 64]], [1.4, 1.1, 1.2, 2.1, 1.2])
tab(F('122_stem'), [['Department', 'A', 'B', 'C', 'D', 'E'], ['HR', 1050, 1015, 976, 888, 1004], ['Finance', 1017, 960, 786, 1025, 963], ['Marketing', 1382, 1384, 1275, 1300, 1290], ['Production', 1542, 1545, 1550, 1570, 1580], ['Accounts', 786, 745, 801, 800, 735], ['Legal', 48, 54, 36, 30, 53], ['Total', 5825, 5703, 5424, 5613, 5625]], [1.8] + [1] * 5)
bars(F('141_stem'), ['Pen', 'Pencil', 'Notebook', 'Pages', 'Erasers', 'Charts', 'Geometry'], [('2020', [15, 16, 25, 20, 18, 27, 32]), ('2021', [18, 21, 35, 26, 24, 37, 44])], 50, 5, yl='Sales (in thousands)', size=(7.4, 3.8), cols=('white', '#8fa9d8'))
pie2(F('144_stem'), [('USA', 96), ('India', 55), ('UK', 125), ('Australia', 75), ('Spain', 9)], title='Total exports = ₹14,400 billion', names=True)
tab(F('146_stem'), [['Day', 'Printer A', 'Printer B', 'Printer C', 'Printer D'], ['Friday', 350, 451, 412, 206], ['Saturday', 420, 325, 365, 251], ['Sunday', 238, 198, 258, 326]], [1.5] + [1.5] * 4)
# ---- solution figures
walk(F('31_sol'), [(0, 0), (0, -9), (4, -9), (4, -13)], .28, ((-2, -4.5, 'X = 9 km'), (2, -10, 'Y = 4 km'), (5.8, -11, '4 km')), ((0, 0, -.9, .2, 'A'), (4, -13, 5, -13.2, 'D')), None, (6, -5), (3.4, 4.4))
walk(F('38_sol'), [(0, 0), (0, 3), (4, 3), (4, 0), (8, 0)], .5, ((-.9, 1.5, '15 m'), (2, 3.45, '20 m'), (4.9, 1.5, '15 m'), (6, -.5, '20 m')), ((0, 0, -.5, -.5, 'Start'),), ((0, 0), (8, 0), '40 m', 2.3, -.5), (8.4, 1.6), (5.2, 2.8))
fig, ax = new(6, 2.8)
for x, (a, b, c) in ((0, 'PQR'), (3.4, 'ABC')):
    A, B, C = (x, 0), (x + 1, 1.7), (x + 2.4, 0); poly(ax, [A, B, C]); L(ax, A, B, col=RED, lw=2.4); L(ax, A, C, col=BLUE, lw=2.4); ax.add_patch(Arc(A, .8, .8, theta1=0, theta2=math.degrees(math.atan2(1.7, 1)), lw=1.6)); labels(ax, [(A[0] - .15, -.18, a), (B[0], 1.92, b), (C[0] + .15, -.18, c)])
note(ax, 2.9, -.55, 'PR = AC (blue), ∠P = ∠A, PQ = AB (red): SAS', 12); sv(fig, ax, '107_sol')
def eqt(n, s, ar): fig, ax = new(3.2, 3); h = math.sqrt(3); poly(ax, [(0, 0), (2, 0), (1, h)]); [note(ax, x, y, s, 13, BLUE) for x, y in ((1, -.2), (.22, .95), (1.78, .95))]; note(ax, 1, .5, ar, 12, RED); sv(fig, ax, n)
eqt('112_sol', '4 cm', 'area 4√3 cm²'); eqt('133_sol', '20 cm', 'area 173.2 cm²')
fig, ax = new(3, 4.4); a, b = .75, 1.8; poly(ax, [(0, b), (a, 0), (0, -b), (-a, 0)]); L(ax, (0, b), (0, -b), col=RED); L(ax, (-a, 0), (a, 0), col=BLUE); rmark(ax, 0, 0, .13); note(ax, .42, -.2, '5', 13, BLUE); note(ax, -.2, .85, '12', 13, RED); note(ax, .68, 1.02, '13', 13); sv(fig, ax, '127_sol')
fig, ax = new(5.4, 4); k = .1; t = math.degrees(math.acos(-8 / 17)); P_ = cp(t, 7 * k); q = cp(t, 15 * k); Q_ = (17 * k + q[0], q[1]); circ(ax, (0, 0), 7 * k, lw=1.5); circ(ax, (17 * k, 0), 15 * k, lw=1.5); L(ax, (0, 0), (17 * k, 0), col=BLUE, ls=D); L(ax, (0, 0), P_); L(ax, (17 * k, 0), Q_); L(ax, P_, Q_, col=RED, lw=2.2); ax.plot([0, 17 * k], [0, 0], 'o', color='black', ms=4)
labels(ax, [(P_[0] - .16, P_[1] + .12, 'P'), (Q_[0] - .1, Q_[1] + .18, 'Q'), (-.1, -.18, 'O'), (17 * k + .14, -.18, 'O′')]); note(ax, -.33, .3, '7', 13); note(ax, (17 * k + Q_[0]) / 2 + .18, .72, '15', 13); note(ax, .85, -.17, '17', 13, BLUE); note(ax, .1, 1.12, '15', 13, RED); sv(fig, ax, '134_sol')
fig, ax = new(3.4, 3.2); circ(ax, (0, 0), 1.5, lw=1.2, ls=D); a = math.degrees(4.6 / 8); ax.add_patch(Wedge((0, 0), 1.5, 0, a, fc='#9cc3ea', ec='black', lw=1.5)); note(ax, .78, -.17, '8 cm', 12, BLUE); note(ax, 1.98, .5, '4.6 cm', 12, RED); sv(fig, ax, '140_sol')
fig, ax = new(5.6, 2.8); ball(ax, 0, 0, 1.3); note(ax, .52, .13, '12 cm', 12, BLUE); arr(ax, (1.55, 0), (2.15, 0)); [ax.add_patch(Wedge((2.75 + .95 * i, -.55 + .95 * j), .4, 180, 360, fc=FILL, ec='black', lw=1.3)) for i in range(3) for j in range(2)]; [ax.add_patch(Ellipse((2.75 + .95 * i, -.55 + .95 * j), .8, .2, fc='#eef4fc', ec='black', lw=1.2)) for i in range(3) for j in range(2)]; note(ax, 3.7, -1.25, '54 hemispheres, r = 4 cm', 12, RED); sv(fig, ax, '142_sol')
fig, ax = new(4.4, 2.8); hemi(ax, 0, 1.4, '7 cm', up=True); note(ax, 0, .75, 'CSA = 2πr² = 308', 12, RED); note(ax, 0, -.75, 'flat circle = πr² = 154', 12, BLUE); sv(fig, ax, '143_sol')
fig, ax = new(4.8, 3); ball(ax, 0, 0, .7); ball(ax, 2.7, 0, 1.4); note(ax, .35, .33, 'r', 12, BLUE); note(ax, 3.4, .14, '2r', 12, BLUE); note(ax, 0, -1.7, '4πr²', 13, RED); note(ax, 2.7, -1.7, '16πr²', 13, RED); sv(fig, ax, '145_sol')
