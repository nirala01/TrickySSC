# Figures of set08 (5 October 2023 Shift 2): everything is redrawn.  python3 set08/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'; DA = (0, (3, 2))
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
cl = lambda *p: [*p, p[0]]
def mir(ax, x, y0, y1, hatch=False):
    L(ax, (x, y0), (x, y1), lw=2); note(ax, x, y1 + .22, 'M', 15); note(ax, x, y0 - .22, 'N', 15)
    if hatch: [L(ax, (x, y), (x + .2, y - .18), lw=1.2) for y in [y1 - (y1 - y0 - .2) * j / 9 for j in range(10)]]
dot = lambda ax, x, y, r=.17: ax.add_patch(Circle((x, y), r, fc='none', ec='black', lw=1.7))
# ---- Q1 triangle with two circles
def tri2(ax, *C): sq(ax, 0, 0, 2, 2.2, 1.7); L(ax, (1, 1.9), (.4, .4), (1.6, .4), (1, 1.9), lw=1.7); [dot(ax, x, y) for x, y in C]
fig, ax = new(3.2, 2.9); tri2(ax, (.68, 1.1), (1.06, .42)); mir(ax, 2.5, -.2, 2.4); sv(fig, ax, '1_stem')
for i, C in enumerate(([(.72, 1.2), (1.28, 1.2)], [(1.32, 1.1), (.94, .42)], [(1, 1.85), (.98, .42)], [(1, 1.85), (.42, .42)])): fig, ax = new(2.1, 2.3); tri2(ax, *C); sv(fig, ax, f'1_opt{i + 1}')
# ---- Q13 small square with a triangle, line and circle
def flag(ax, bx, by, c, p):
    sq(ax, 0, 0, 2.2, 2.2, 1.7); sq(ax, bx, by, .9, .8, 1.7); x, y = bx + .45, by + .38; L(ax, (x, y + .24), (x - .24, y - .18), (x + .24, y - .18), (x, y + .24), lw=1.7)
    d = math.hypot(c[0] - p[0], c[1] - p[1]); L(ax, p, (c[0] + (p[0] - c[0]) * .16 / d, c[1] + (p[1] - c[1]) * .16 / d), lw=1.7); dot(ax, *c, .16)
fig, ax = new(3.4, 2.9); flag(ax, .72, 1.18, (.35, .35), (.78, 1.18)); mir(ax, 2.7, -.1, 2.4); sv(fig, ax, '13_stem')
for i, a in enumerate(((.7, .35, (.35, 1.9), (.78, 1.15)), (.45, .5, (1.83, 1.88), (1.35, 1.3)), (.58, 1.18, (1.85, .35), (1.42, 1.18)), (.65, 1.05, (1.1, .32), (1.1, 1.05)))): fig, ax = new(2.3, 2.3); flag(ax, *a); sv(fig, ax, f'13_opt{i + 1}')
# ---- Q17 embedded figure, picture coordinates
M17 = [R(55, 18, 372, 289), [(55, 18), (160, 124)], [(55, 128), (213, 289), (372, 142)], [(372, 36), (282, 124)], [(110, 73), (110, 184)], [(158, 122), (158, 204)], [(349, 58), (349, 163)], [(282, 124), (282, 204)], [(158, 124), (282, 124)], [(130, 204), (305, 204)], R(189, 63, 256, 124), [(189, 63), (256, 124)], [(256, 63), (189, 124)]] + [[(x, 124), (x, 204)] for x in (207, 220, 232)] + [[(82, 155), (82, 289)], [(130, 204), (130, 289)], [(305, 204), (305, 289)], [(337, 174), (337, 289)]]
clk(F('17_stem'), 420, 300, M17, k=80, size=(4.4, 3.8), lw=3)
sh = lambda x0, y0, *Ls: [[(x - x0, y - y0) for x, y in q] for q in Ls]; kw = dict(k=80, lw=3.4)
three = lambda a, b, *X: [[(x, a), (x, b)] for x in X]
O17 = [sh(190, 340, [(190, 340), (190, 444), (264, 520), (438, 520), (503, 464), (503, 352), (413, 440), (292, 440), (190, 340)], *three(393, 497, 244), *three(428, 520, 280), *three(440, 520, 292, 340, 352, 364, 414), *three(427, 520, 426), *three(375, 484, 480)),
       sh(185, 575, R(216, 575, 341, 653), *three(575, 653, 266, 278, 291), R(185, 653, 360, 738), [(185, 653), (272, 736), (360, 653)], [(217, 683), (328, 683)]),
       sh(110, 63, [(110, 73), (160, 124), (282, 124), (282, 204)], [(110, 73), (110, 184), (213, 289), (305, 204), (130, 204)], [(158, 122), (158, 204)], R(189, 63, 256, 124), *three(124, 204, 207, 220, 232)),
       sh(179, 1074, R(179, 1144, 303, 1226), *three(1144, 1226, 228, 241, 254), R(210, 1083, 277, 1144), [(210, 1083), (277, 1144)], [(277, 1083), (210, 1144)], [(303, 1144), (371, 1074), (371, 1185), (329, 1226), (303, 1226)], [(303, 1190), (371, 1129)])]
for i, (q, w, h) in enumerate(zip(O17, (313, 175, 195, 192), (180, 163, 226, 152))): clk(F(f'17_opt{i + 1}'), w, h, q, size=(w / 85, h / 85), **kw)
# ---- Q18 circles in a grid (column, row)
def grid(ax, *C): [(L(ax, (0, i * .7), (2.1, i * .7), lw=1.5), L(ax, (i * .7, 0), (i * .7, 2.1), lw=1.5)) for i in range(4)]; [dot(ax, .35 + .7 * c, 1.75 - .7 * r, .15) for c, r in C]
fig, ax = new(3.2, 2.8); grid(ax, (0, 0), (1, 1), (2, 2)); mir(ax, 2.6, -.2, 2.3); sv(fig, ax, '18_stem')
for i, C in enumerate(([(0, 0), (2, 0), (0, 1), (2, 1)], [(2, 0), (0, 1), (2, 2)], [(1, 0), (0, 1), (2, 1)], [(2, 0), (1, 1), (0, 2)])): fig, ax = new(2.2, 2.2); grid(ax, *C); sv(fig, ax, f'18_opt{i + 1}')
# ---- Q24 digits in a frame: top, right, bottom, left, middle; sx = -1: reversed
def fr(ax, k):
    sq(ax, 0, 0, 2.4, 2.4, 1.6); r = .38; q = r * math.cos(math.pi / 4); ax.add_patch(Circle((1.2, 1.2), r, fc='none', ec='black', lw=1.5))
    [L(ax, (1.2 + a * 1.2, 1.2 + b * 1.2), (1.2 + a * q, 1.2 + b * q), lw=1.5) for a in (1, -1) for b in (1, -1)]
    for (c, s), (x, y) in zip(k, ((1.2, 2.02), (2.02, 1.2), (1.2, .38), (.38, 1.2), (1.2, 1.2))): glyph(ax, x, y, c, .48, sx=s, weight='normal')
fig, ax = new(3.6, 3.2); fr(ax, [('3', 1), ('2', 1), ('4', 1), ('1', 1), ('N', 1)]); mir(ax, 2.8, -.2, 2.6, True); sv(fig, ax, '24_stem')
for i, k in enumerate(([('3', -1), ('1', -1), ('4', -1), ('2', -1), ('N', -1)], [('3', -1), ('2', -1), ('4', -1), ('1', -1), ('N', -1)], [('3', 1), ('1', 1), ('4', 1), ('2', 1), ('N', 1)], [('3', -1), ('1', -1), ('4', -1), ('2', -1), ('N', 1)])): fig, ax = new(2.4, 2.4); fr(ax, k); sv(fig, ax, f'24_opt{i + 1}')
# ---- Q27 signs in a square with diagonals: left, top, right, bottom ('.' = empty)
def xb(ax, x0, k, w=2):
    sq(ax, x0, 0, w, w, 1.6); L(ax, (x0, 0), (x0 + w, w), lw=1.4); L(ax, (x0, w), (x0 + w, 0), lw=1.4)
    for c, (x, y) in zip(k, ((.4, 1), (1, 1.62), (1.6, 1), (1, .38))):
        x += x0
        if c == '*': [L(ax, (x - .18 * math.cos(a), y - .18 * math.sin(a)), (x + .18 * math.cos(a), y + .18 * math.sin(a)), lw=1.5) for a in [math.pi * j / 4 for j in range(4)]]
        elif c == '+': L(ax, (x - .14, y), (x + .14, y), lw=2.6); L(ax, (x, y - .14), (x, y + .14), lw=2.6)
        elif c != '.': note(ax, x, y, c, 16)
fig, ax = new(7.4, 2.2); [(xb(ax, 2 * i, k), note(ax, 2 * i + 1, -.28, str(i + 1), 14)) for i, k in enumerate(('*.T+', '.*+T', 'T+*.', '+T.*'))]; sv(fig, ax, '27_stem')
for i, k in enumerate(('*.T+', '+.*T', '*.+T', 'T.*+')): fig, ax = new(2.1, 2.1); xb(ax, 0, k); sv(fig, ax, f'27_opt{i + 1}')
# ---- Q33 paper folded twice: s star, d diamond, q square, l triangle with the right angle at the lower left (r lower right, L upper left, R upper right)
def g(ax, k, x, y, r):
    if k == 's': P = star(x, y, 6, r * 1.15, r * .66)
    elif k == 'd': P = [(x, y + 1.2 * r), (x + 1.1 * r, y), (x, y - 1.2 * r), (x - 1.1 * r, y)]
    elif k == 'q': P = box(x - r, x + r, y - r, y + r)
    else: sx, sy = {'l': (-1, -1), 'r': (1, -1), 'L': (-1, 1), 'R': (1, 1)}[k]; P = [(x + sx * r, y + sy * r), (x - sx * r, y + sy * r), (x + sx * r, y - sy * r)]
    ax.add_patch(Polygon(P, fc='none', ec='black', lw=1.5, joinstyle='round'))
fig, ax = new(9, 2.2); sq(ax, 0, 0, 2, 2, 2); sq(ax, 2.5, 0, 2, 2, 2); L(ax, (2.5, 1), (4.5, 1), lw=1.6, ls=DA); arr(ax, (4.2, .75), (4.2, 1.35))
for x in (5, 7.5): sq(ax, x, 1, 1, 1, 2); L(ax, (x + 1, 2), (x + 2, 2), (x + 2, 0), (x, 0), (x, 1), lw=1.6, ls=DA); L(ax, (x + 1, 1), (x + 2, 1), lw=1.6, ls=DA)
arr(ax, (6.2, 1.5), (5.65, 1.5)); [g(ax, k, 7.5 + x, 2 - y, .12) for k, x, y in (('s', .25, .28), ('d', .72, .28), ('l', .28, .72), ('q', .72, .72))]; sv(fig, ax, '33_stem')
for i, t in enumerate(('sdds lqqr LqqR sdds', 'sdds qrqr LqqR sdsd', 'sdsd lqqr Lqqs sddr', 'sqds ldlq LqqR sdds')):
    fig, ax = new(2.6, 2.6); sq(ax, 0, 0, 2, 2, 2.2); [g(ax, k, .27 + .487 * x, 1.73 - .487 * y, .12) for y, row in enumerate(t.split()) for x, k in enumerate(row)]; sv(fig, ax, f'33_opt{i + 1}')
# ---- Q36 half black shapes, side = the black half
S36 = dict(hexa=[(0, .6), (.52, .3), (.52, -.3), (0, -.6), (-.52, -.3), (-.52, .3)], penta=[(0, .55), (.56, .13), (.35, -.5), (-.35, -.5), (-.56, .13)], rect=[(.55, .2), (.55, -.2), (-.55, -.2), (-.55, .2)], dia=[(0, .6), (.6, 0), (0, -.6), (-.6, 0)], tri=[(0, .6), (.6, -.55), (-.6, -.55)])
def half(ax, k, x, y, side):
    P = S36[k]; H = sorted([(a, b) for a, b in P if a * side > 0] + {'hexa': [(0, .6), (0, -.6)], 'penta': [(0, .55), (0, -.5)], 'rect': [(0, .2), (0, -.2)], 'dia': [(0, .6), (0, -.6)], 'tri': [(0, .6), (0, -.55)]}[k], key=lambda p: math.atan2(p[1], p[0] - side * .2))
    ax.add_patch(Polygon([(x + a, y + b) for a, b in H], fc='black', ec='black')); L(ax, *[(x + a, y + b) for a, b in cl(*P)], lw=1.7)
fig, ax = new(7, 2); [(sq(ax, 1.9 * i, 0, 1.9, 1.7, 1.6), half(ax, k, 1.9 * i + .95, .85, s)) for i, (k, s) in enumerate((('hexa', -1), ('penta', 1), ('rect', -1)))]; sq(ax, 5.7, 0, 1.9, 1.7, 1.6); note(ax, 6.65, .85, '?', 28); sv(fig, ax, '36_stem')
for i, (k, s) in enumerate((('dia', -1), ('dia', 1), ('tri', 1), ('tri', -1))): fig, ax = new(2.1, 1.9); sq(ax, 0, 0, 1.9, 1.7, 1.7); half(ax, k, .95, .85, s); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q40 four corners folded to the centre, picture coordinates
def curl(ax, T, P, rad): a, b = T(P); ax.add_patch(FancyArrowPatch(a, b, arrowstyle='->', mutation_scale=15, lw=1.5, connectionstyle=f'arc3,rad={rad}', color='black'))
def ex(ax, T):
    [curl(ax, T, P, r) for P, r in (([(14, 38), (68, 108)], -.45), ([(246, 38), (192, 108)], .45), ([(44, 243), (103, 172)], -.45), ([(226, 243), (165, 172)], .45))]
    L(ax, *T(R(342, 0, 612, 270)), lw=1.4, ls=DA)
x0, y0 = 419, 42; c = lambda *P: [(x - x0 + 342, y - y0) for x, y in P]
cutp = c((555, 42), (609, 96), (609, 118), (631, 118), (689, 177), (643, 223), (602, 226), (623, 243), (555, 312), (494, 251), (494, 234), (477, 234), (420, 177), (487, 110), (500, 122), (501, 96), (555, 42))
clk(F('40_stem'), 612, 270, [R(0, 0, 270, 270), cl((135, 0), (270, 135), (135, 270), (0, 135)), [(135, 0), (135, 270)], [(0, 135), (270, 135)], cutp, c((555, 42), (555, 312)), c((420, 177), (689, 177))], [(x - x0 + 342, y - y0, 15, 15, 0, 360) for x, y in ((523, 143), (585, 143), (523, 207), (585, 207))], k=90, size=(6.8, 3.2), lw=1.8, extra=ex)
tr_, sq_ = (lambda x, y: cl((x, y), (x + 41, y), (x + 36, y + 41))), (lambda x, y: cl((x, y), (x + 36, y), (x + 36, y + 36), (x, y + 36)))
OUT = [(27, 28), (278, 28), (27, 278), (278, 278)]; IN = [(118, 118), (187, 118), (118, 187), (187, 187)]
tl = lambda x, y: cl((x + 38, y), (x, y + 38), (x + 42, y + 42))      # triangle pointing up right
tr2 = lambda x, y: cl((x + 4, y), (x, y + 42), (x + 42, y + 38))
bl = lambda x, y: cl((x, y + 3), (x + 44, y), (x + 38, y + 45))
br = lambda x, y: cl((x, y), (x + 43, y + 3), (x + 5, y + 45))
for i, (S, C) in enumerate((([tl(34, 34), tr2(225, 40), bl(30, 226), br(231, 227)], IN + [(152, 152)]), ([sq_(54, 52), tr2(228, 42), bl(45, 222), sq_(214, 214)], IN), ([tr_(54, 50), sq_(216, 52), sq_(50, 216), tr_(211, 206)], IN), ([sq_(54, 52), sq_(216, 52), sq_(50, 216), sq_(214, 214)], IN))):
    clk(F(f'40_opt{i + 1}'), 306, 306, [R(0, 0, 306, 306)] + S, [(x, y, 16, 16, 0, 360) for x, y in OUT + C], k=110, size=(2.6, 2.6), lw=1.8)
# ---- Q42 two folds, corners cut in squares
def ex2(ax, T): curl(ax, T, [(143, 205), (146, 110)], .5); curl(ax, T, [(562, 65), (472, 65)], -.55); L(ax, *T([(868, 0), (1020, 0), (1020, 305), (712, 305), (712, 150)]), lw=1.5, ls=DA); L(ax, *T([(868, 150), (1020, 150)]), lw=1.5, ls=DA)
qz = [(738, 0), (844, 0), (844, 25), (868, 25), (868, 150), (738, 150), (738, 133), (712, 133), (712, 25), (738, 25), (738, 0)]
clk(F('42_stem'), 1020, 310, [R(0, 0, 300, 308), [(0, 154), (300, 154)], R(364, 0, 664, 308), [(364, 156), (664, 156)], [(514, 0), (514, 156)], qz], [(x, y, 14, 14, 0, 360) for x, y in ((764, 50), (790, 77), (815, 103))], k=120, size=(8, 2.8), lw=1.8, extra=ex2)
def star4(notch, C, w=306, a=26, b=20):
    n = dict(v=[(w / 2 - b, 0), (w / 2, a), (w / 2 + b, 0)], s=[(w / 2 - b, 0), (w / 2 - b, a), (w / 2 + b, a), (w / 2 + b, 0)], n=[])[notch]; top = [(a, a), (a, 0)] + n + [(w - a, 0), (w - a, a)]; P = []
    for t in range(4):
        for x, y in top:
            for _ in range(t): x, y = w - y, x
            P.append((x, y))
    return [cl(*P)], [(x, y, 14, 14, 0, 360) for p, q in C for x, y in ((p, q), (w - p, q), (p, w - q), (w - p, w - q))]
T3 = [(52, 50), (78, 77), (104, 103)]
for i, (k, C) in enumerate((('v', T3), ('s', T3), ('n', T3), ('v', [(58, 56), (98, 98)]))): P, A = star4(k, C); clk(F(f'42_opt{i + 1}'), 306, 306, P, A, k=110, size=(2.6, 2.6), lw=1.8)
# ---- Q44 five signs: top, left, middle, right, bottom (o circle, s square, t / v triangle up / down, d diamond)
def five(ax, x0, k, w=2):
    sq(ax, x0, 0, w, w, 1.6)
    for c, (x, y) in zip(k, ((1, 1.68), (.32, 1), (1, 1), (1.68, 1), (1, .32))):
        x += x0; r = .15; P = dict(s=box(x - r, x + r, y - r, y + r), d=[(x, y + .8 * r), (x + 1.4 * r, y), (x, y - .8 * r), (x - 1.4 * r, y)], t=[(x, y + r), (x + 1.1 * r, y - r), (x - 1.1 * r, y - r)], v=[(x, y - r), (x + 1.1 * r, y + r), (x - 1.1 * r, y + r)])
        dot(ax, x, y, r) if c == 'o' else ax.add_patch(Polygon(P[c], fc='none', ec='black', lw=1.6))
fig, ax = new(8.6, 1.9); [five(ax, 2 * i, k) for i, k in enumerate(('sdotv', 'vtsod', 'dovst', 'tsdvo'))]; sq(ax, 8, 0, 2, 2, 1.6); note(ax, 9, 1, '?', 28); sv(fig, ax, '44_stem')
for i, k in enumerate(('ovtds', 'dtosv', 'svtod', 'svodv')): fig, ax = new(2.1, 2.1); five(ax, 0, k); sv(fig, ax, f'44_opt{i + 1}')
# ---- data interpretation
pie2(F('101_stem'), [('Food items', 25), ('Travel', 8), ('Education', 17), ('Rent', 20), ('Savings', 20), ('Others', 10)], suf='%', title='Total estimated yearly expenses: ₹300000')
tab(F('134_stem'), [['Vehicle owned', 'Men', 'Women'], ['Only scooter', 30, 20], ['Only car', 25, 10], ['Both', 15, 5], ['Do not own a vehicle', 50, 45]], [2.9, 1.1, 1.1])
tab(F('135_stem'), [['School', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'], ['P', 152, 160, 145, 156, 147, 144], ['Q', 148, 166, 150, 155, 157, 143], ['R', 161, 152, 140, 145, 143, 165], ['S', 159, 142, 149, 140, 142, 168], ['T', 147, 144, 158, 163, 154, 150], ['U', 150, 160, 162, 160, 161, 140], ['Total', 917, 924, 904, 919, 904, 910]], [1.1] + [.9] * 6)
tab(F('136_stem'), [['Manufacturer', 2010, 2011, 2012, 2013, 2014, 2015], ['A', 560000, 580000, 600000, 620000, 650000, 680000], ['B', 540000, 590000, 570000, 630000, 710000, 550000], ['C', 610000, 580000, 620000, 680000, 690000, 630000], ['D', 630000, 570000, 700000, 690000, 700000, 640000]], [1.9] + [1.05] * 6)
tab(F('138_stem'), [['Student', 'Hindi', 'English', 'Maths', 'Science', 'Social'], ['Ravi', 78, 84, 88, 75, 79], ['Abhishek', 84, 86, 78, 89, 80], ['Ayush', 88, 80, 90, 82, 85], ['Rohit', 72, 85, 88, 89, 78], ['Aryan', 86, 88, 77, 79, 89]], [1.4, 1, 1.1, 1, 1.15, 1])
tab(F('140_stem'), [['Department', 'A', 'B', 'C', 'D', 'E'], ['HR', 1050, 1015, 976, 888, 1004], ['Finance', 1017, 960, 786, 1025, 963], ['Marketing', 1382, 1384, 1275, 1300, 1290], ['Production', 1542, 1545, 1550, 1570, 1580], ['Accounts', 786, 745, 801, 800, 735], ['Legal', 48, 54, 36, 30, 53], ['Total', 5825, 5703, 5424, 5613, 5625]], [1.8] + [1] * 5)
tab(F('144_stem'), [['', 'Boys', 'Girls'], ['Enrolled in Science', 25, 20], ['Not enrolled in Science', 20, 30]], [3, 1.1, 1.1])
pie2(F('145_stem'), [('Banana', 30), ('Grapes', 10), ('Apple', 25), ('Orange', 15), ('Others', 20)], suf='%', title='Sale of fruits in a day')
tab(F('146_stem'), [['Organisation', 2019, 2020, 2021, 2022], ['A', 4000, 7800, 2600, 5200], ['B', 3800, 9200, 9100, 7300], ['C', 4500, 5500, 7800, 3250], ['D', 7000, 3800, 8000, 4650], ['E', 6600, 6200, 7600, 2880]], [1.8] + [1] * 4)
# ---- solution figures
fig, ax = new(5.6, 3); G = dict(Barcelona=(1.8, 1.6), Munich=(0, 0), Amsterdam=(1.8, 0), Detroit=(4, 0), Toronto=(4, -1.2)); L(ax, G['Barcelona'], G['Amsterdam'], ls=D, lw=1); L(ax, G['Munich'], G['Detroit'], ls=D, lw=1); L(ax, G['Detroit'], G['Toronto'], ls=D, lw=1); arr(ax, G['Detroit'], (1.95, 0), color=RED)
[(ax.plot(x, y, 'o', color=BLUE, ms=7), note(ax, x, y + (.28 if k != 'Toronto' and k != 'Amsterdam' else -.28), k, 13)) for k, (x, y) in G.items()]; arr(ax, (5.2, .5), (5.2, 1.2), 13); note(ax, 5.2, 1.4, 'N', 14); sv(fig, ax, '9_sol')
walk(F('43_sol'), [(0, 0), (0, 8), (8, 8), (8, 4), (0.25, 4)], .4, ((-1.2, 6.2, '8 km'), (4, 8.7, '8 km'), (9.1, 6, '4 km'), (4, 3.2, '8 km')), ((0, 0, -.8, -.3, 'A'), (0, 4, -.8, 4, 'B')), ((.35, 3.7), (.35, .15), '4 km south', 2.4, 1.6), (11, 1.5), (4.6, 3.6))
fig, ax = new(5.4, 2.6); ball(ax, 0, 0, 1.04, 'R'); hemi(ax, 3.2, 1.2, 'r'); note(ax, 0, -1.4, '4πR²', 13, RED); note(ax, 3.2, -1.5, '3πr²', 13, RED); note(ax, 1.55, 0, '=', 18); sv(fig, ax, '106_sol')
fig, ax = new(3.4, 3.2); cyl(ax, 0, 1, 2.1, 'r = 7 cm', '15 cm'); note(ax, 0, 1, '2πrh = 660', 12, RED); sv(fig, ax, '107_sol')
fig, ax = new(3.8, 3.2); cone_(ax, 0, 1.4, 1.87, 'r = 3 cm', 'h = 4 cm', ll='l = 5 cm'); sv(fig, ax, '108_sol')
fig, ax = new(3.8, 3.6); k = .3; circ(ax, (0, 0), 6 * k); circ(ax, (2 * k, 0), 4 * k, col=BLUE); h = 35 ** .5 * k; L(ax, (k, h), (k, -h), col=RED, lw=2); L(ax, (0, 0), (2 * k, 0)); L(ax, (0, 0), (k, h), col=BLUE); ax.plot([0, 2 * k], [0, 0], 'o', color='black', ms=4); labels(ax, [(-.2, -.12, 'P'), (2 * k + .2, -.12, 'Q'), (k, h + .2, 'A'), (k, -h - .2, 'B')]); note(ax, -.1, .85, '6', 13, BLUE); note(ax, k + .32, .7, '√35', 13, RED); note(ax, k / 2, -.14, '1', 11); sv(fig, ax, '119_sol')
fig, ax = new(4.4, 2.8); ball(ax, 0, 0, 1.5); ball(ax, 2.6, 0, .375); note(ax, .7, .2, '2d', 13, BLUE); note(ax, 0, -1.8, 'P (diameter 4d)', 13); note(ax, 2.6, -1.8, 'Q (diameter d)', 13); note(ax, 2.6, .6, 'd/2', 13, BLUE); sv(fig, ax, '129_sol')
fig, ax = new(3.4, 3.4); k = .3; circ(ax, (0, 0), 6 * k); r = 11 ** .5 * k; circ(ax, (0, 0), r, col=BLUE); L(ax, (-5 * k, -r), (5 * k, -r), col=RED, lw=2); L(ax, (0, 0), (0, -r)); L(ax, (0, 0), (5 * k, -r), ls=D); rmark(ax, 0, -r, .15); ax.plot(0, 0, 'o', color='black', ms=4); labels(ax, [(0, .22, 'O'), (-5 * k - .2, -r - .1, 'P'), (5 * k + .22, -r - .1, 'Q')]); note(ax, -.18, -.5, 'r', 13, BLUE); note(ax, .9, -.38, '6', 13); note(ax, .75, -r - .2, '5', 13, RED); sv(fig, ax, '131_sol')
fig, ax = new(4.6, 3.4); k = .2; A, C, B, E = (0, 0), (20 * k, 0), (8 * k, 12 * k), (12 * k, -18 * k * .75); poly(ax, [A, B, C, E]); L(ax, A, C, col=RED, lw=2); L(ax, B, (B[0], 0), ls=D); L(ax, E, (E[0], 0), ls=D); rmark(ax, B[0], 0, .16); rmark(ax, E[0], 0, .16, sy=-1); note(ax, B[0] + .6, 1.1, '12 m', 12, BLUE); note(ax, E[0] - .6, -1.3, '18 m', 12, BLUE); note(ax, 3.1, .2, '20 m', 12, RED); sv(fig, ax, '133_sol')
fig, ax = new(4.8, 3.2); a = math.radians(55); r1 = 1; r2 = r1 / math.tan(a) ** 2 * 1.0; r2 = r1 * math.tan(math.radians(90 - 35)) ** 2; k = 1 / 1.2; d = 2 * math.sqrt(r1 * r2)
A, B = (0, 0), (d, 0); O1, O2 = (0, r1), (d, r2); C = (O1[0] + (O2[0] - O1[0]) * r1 / (r1 + r2), O1[1] + (O2[1] - O1[1]) * r1 / (r1 + r2)); circ(ax, O1, r1); circ(ax, O2, r2); L(ax, (-.6, 0), (d + .8, 0), lw=1.6); L(ax, A, C, B, col=RED, lw=2); L(ax, C, (d / 2, 0), col=BLUE, ls=D)
labels(ax, [(0, -.25, 'A'), (d, -.25, 'B'), (C[0] + .05, C[1] + .3, 'C'), (d / 2, -.25, 'T')]); ang1 = math.degrees(math.atan2(C[1], C[0])); note(ax, .55, .18, f'{ang1:.0f}°', 11); note(ax, d - .75, .17, f'{90 - ang1:.0f}°', 11); sv(fig, ax, '143_sol')
fig, ax = new(4, 3.6); k = .36; P, Q, R_ = (4.5 * k, 9 * k * s3 / 2), (0, 0), (9 * k, 0); S_ = (3 * k, 0); poly(ax, [P, Q, R_]); L(ax, P, S_, col=RED, lw=2); labels(ax, [(P[0], P[1] + .2, 'P'), (-.2, -.1, 'Q'), (R_[0] + .2, -.1, 'R'), (S_[0], -.22, 'S')]); note(ax, .5, 1.55, '9', 13, BLUE); note(ax, .5, -.2, '3', 13, BLUE); note(ax, 2.2, -.2, '6', 13, BLUE); note(ax, .42, .2, '60°', 11); note(ax, 1.65, 1.1, '√63', 13, RED); sv(fig, ax, '148_sol')
