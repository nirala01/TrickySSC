# Figures of set02 (3 October 2023 Shift 2): everything is redrawn.  python3 set02/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
# ---- Q4 circle in three parts; unit circle, m = -1: turned left-right, rot = turned anticlockwise (degrees)
def cir3(ax, m, items, tri, rot=0):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); T = lambda x, y: (m * x * c - y * s, m * x * s + y * c)
    P, A, B, C = (.14, -.1), (.74, .67), (-.45, -.89), (.76, -.65); circ(ax, (0, 0), 1, lw=1.5); L(ax, T(*A), T(*B), lw=1.4); L(ax, T(*P), T(*C), lw=1.4)
    d = (A[0] - B[0], A[1] - B[1]); n = math.hypot(*d); d = (d[0] / n, d[1] / n)
    for i in range(1, 13):                                                         # lines parallel to AB inside the lower part
        q = (P[0] + (C[0] - P[0]) * i / 13, P[1] + (C[1] - P[1]) * i / 13); b = q[0] * d[0] + q[1] * d[1]; t = b + math.sqrt(max(0, b * b - (q[0] ** 2 + q[1] ** 2 - 1))); L(ax, T(*q), T(q[0] - d[0] * t, q[1] - d[1] * t), lw=1)
    for t, x, y, sx in items: glyph(ax, x, y, t, .27, sx=sx, weight='normal')
    x, y = tri; L(ax, (x - .16, y + .1), (x + .16, y + .1), (x, y - .1), (x - .16, y + .1), lw=1.2)
fig, ax = new(3.6, 2.7); cir3(ax, 1, [('S', 0, .62, 1), ('C', .72, .3, 1), ('C', .4, -.13, -1), ('V', .8, -.24, 1)], (0, .28)); L(ax, (1.4, -.95), (1.4, .95)); ax.plot([1.4, 1.4], [-.95, .95], 'o', color='black', ms=6); note(ax, 1.65, 1, 'M', 14); note(ax, 1.65, -1, 'N', 14); sv(fig, ax, '4_stem')
for i, (m, it, tr, ro) in enumerate(((-1, [('S', 0, .62, -1), ('C', -.72, .3, -1), ('C', -.4, -.13, 1), ('V', -.8, -.24, 1)], (0, .28), 0), (-1, [('S', -.7, .3, -1), ('C', 0, .68, -1), ('V', .08, .12, 1), ('C', .62, .14, 1)], (-.67, .0), 0),
                                    (1, [('S', .72, .28, 1), ('C', 0, .68, 1), ('V', -.07, .13, 1), ('C', -.64, .23, -1)], (.72, -.06), 0), (-1, [('C', -.12, .76, 1), ('V', -.55, .5, 1), ('C', -.22, .34, -1), ('S', .42, .32, -1)], (.38, -.1), -68))):
    fig, ax = new(2.3, 2.3); cir3(ax, m, it, tr, ro); sv(fig, ax, f'4_opt{i + 1}')
# ---- Q9 Venn diagrams
for i, S in enumerate(([(0, 0, 1), (1.2, 0, 1), (3.4, 0, 1)], [(0, 0, 1), (0, 0, .5), (2.3, 0, 1)], [(0, 0, 1.4), (-.62, 0, .47), (.62, 0, .47)], VALL())): venn(F(f'9_opt{i + 1}'), *S)
# ---- Q10 paper 2 x 2, quarter (0..1) with oval, triangle and arrow; u = 1: right half, -1: left half; v = 1: up, -1: turned over
def q10(ax, u, v, X=1, Y=1, da=None, dv=None):
    T = lambda x, y: (X + u * x, Y + v * y); ax.add_patch(Ellipse(T(.26, .72), .34, .26, fc='none', ec='black', lw=1.5)); w = dv or v; b = T(.68, .66); L(ax, (b[0] - .2, b[1] - .22 * w), (b[0] + .2, b[1] - .22 * w), (b[0], b[1] + .22 * w), (b[0] - .2, b[1] - .22 * w), lw=1.5)
    a, c = T(.15, .22), T(.75, .22); a, c = (a, c) if (da or u) == u else (c, a); arr(ax, a, c, 13, 1.5)
fig, ax = new(6.4, 2.2); sq(ax, 0, 0, 2, 2, 1.8); L(ax, (1, 0), (1, 2), ls=D); arr(ax, (.55, 1), (1.45, 1)); X = 2.6; L(ax, (X + 1, 2), (X, 2), (X, 0), (X + 1, 0), ls=D); sq(ax, X + 1, 0, 1, 2, 1.8); L(ax, (X + 1, 1), (X + 2, 1), ls=D); arr(ax, (X + 1.5, .6), (X + 1.5, 1.45))
X = 5.2; L(ax, (X + 1, 2), (X, 2), (X, 0), (X + 2, 0), (X + 2, 1), ls=D); L(ax, (X, 1), (X + 1, 1), ls=D, lw=1); L(ax, (X + 1, 0), (X + 1, 1), ls=D, lw=1); sq(ax, X + 1, 1, 1, 1, 1.8); q10(ax, 1, 1, X + 1); sv(fig, ax, '10_stem')
for i in range(4):
    fig, ax = new(2.3, 2.3); sq(ax, 0, 0, 2, 2, 1.8); q10(ax, 1, 1); q10(ax, -1, 1, da=1 if i == 3 else None)
    if i == 0: q10(ax, 1, 1, Y=0); q10(ax, -1, 1, Y=0)
    if i == 1: q10(ax, 1, -1); q10(ax, -1, -1)
    if i == 2: q10(ax, 1, -1, dv=1); q10(ax, -1, -1)
    if i == 3: q10(ax, 1, -1); q10(ax, -1, -1, da=1)
    sv(fig, ax, f'10_opt{i + 1}')
dice(F('11_stem'), (5, 6, 3), (3, 6, 2), (4, 1, 2))
# ---- Q14 net of lines, box (6,6)-(145,121)
def cross(a, b, c, d):
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d; q = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4); u, v = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4; return ((u * (x3 - x4) - (x1 - x2) * v) / q, (u * (y3 - y4) - (y1 - y2) * v) / q)
W1, W2, W3, W4, W5, W6 = (66, 57), (80, 31), (112, 59), (131, 81), (23, 93), (52, 29); K1 = cross(W1, W4, W5, W3); K2 = cross(W1, W2, W6, W3)
C0 = [R(6, 6, 145, 121), [(6, 6), W6, W3], [W6, (73, 6), W2], [W6, (145, 6)], [W2, (131, 31), W4, (145, 121)], [(131, 57), (145, 6)], [W2, W3], [W3, (131, 57)], [(6, 6), (80, 87), (145, 121)], [(6, 6), W5], [(6, 60), W5], [(6, 60), (80, 87)], [W5, (6, 121)], [W5, (37, 121), (80, 87)], [W5, (145, 121)], [W5, (80, 87), W4], [W5, W1]]
clk(F('14_stem'), 150, 126, [[W1, W2, W3, K1, W1]], k=40, size=(1.5, 1.3))
for i, S in enumerate(([[W1, W2], [W1, W4], [W5, K1], [W3, (97, 110)]], [[W1, K2], [W1, W4], [W5, W3]], [[W1, W2], [W1, W4], [W5, W3]], [[W1, W2], [W6, W1], [W1, W3], [K2, (92, 67)], [(92, 67), W4], [W5, W3]])): clk(F(f'14_opt{i + 1}'), 150, 126, C0 + S, k=40, size=(3.3, 2.8), lw=1.2)
# ---- Q15 circles and triangles
def ct(ax, x0, cs, ts, w=2.4):
    sq(ax, x0, 0, w, 2.3, 1.7); [circ(ax, (x0 + .3 + .56 * a, 2 - .52 * b), .19, lw=1.5) for a, b in cs]
    for a, b in ts: x, y = x0 + .3 + .56 * a, 2 - .52 * b; L(ax, (x - .2, y - .17), (x + .2, y - .17), (x, y + .19), (x - .2, y - .17), lw=1.5)
fig, ax = new(8, 2.1); [ct(ax, 2.25 * i, c, t, 2.25) for i, (c, t) in enumerate((([(0, 0), (1, 0), (2, 0), (3, 0)], [(3, 1), (3, 2), (3, 3)]), ([(0, 0), (1, 0), (2, 0), (0, 1)], [(3, 0), (3, 1), (3, 2)]), ([(0, 0), (1, 0), (0, 1), (0, 2)], [(2, 0), (3, 0), (3, 1)])))]; sq(ax, 6.75, 0, 2.25, 2.3, 1.7); note(ax, 7.9, 1.15, '?', 28); sv(fig, ax, '15_stem')
c4 = [(0, i) for i in range(4)]; t3 = [(1, 0), (2, 0), (3, 0)]
for i, (c, t) in enumerate(((c4, [(2, 0), (3, 0), (3, 1)]), (c4[1:], t3), (c4[1:] + [(1, 3)], t3), (c4, t3))): fig, ax = new(2.2, 2.1); ct(ax, 0, c, t, 2.25); sv(fig, ax, f'15_opt{i + 1}')
# ---- Q19 capsule, box 110 x 110, picture coordinates; d = way of the black triangle (l, r, u)
def cap(ax, m, d, ver=False):
    def T(x, y):                                                                    # x from the left, y from the top; ver: turned a quarter so that the shaded end is on top
        X, Y = (x - 55) * m, 55 - y
        if ver: X, Y = 55 - y, 55 - x
        return X / 45, Y / 45
    L(ax, *[T(*p) for p in R(0, 0, 110, 110)], lw=1.8); L(ax, T(0, 54), T(15, 54)); L(ax, T(75, 54), T(110, 54)); L(ax, *[T(*p) for p in [(69, 40), (15, 40), (15, 68), (69, 68)] + [(69 + 6 * math.cos(math.radians(a)), 54 + 14 * math.sin(math.radians(a))) for a in range(90, -91, -6)]])
    L(ax, *[T(15 + 16 * math.cos(math.radians(a)), 54 + 14 * math.sin(math.radians(a))) for a in range(90, -91, -6)])
    for i in range(-3, 5):                                                          # hatching going up to the right, inside the half ellipse
        P = [(15 + t, 58 + 6 * i - t) for t in [j / 4 for j in range(0, 70)] if (t / 16) ** 2 + ((4 + 6 * i - t) / 14) ** 2 <= 1]
        if len(P) > 2: L(ax, T(*P[0]), T(*P[-1]), lw=1.1)
    c = T(54, 54); r = .16; Q = dict(l=[(-r, 0), (r, r), (r, -r)], r=[(r, 0), (-r, r), (-r, -r)], u=[(0, r), (r, -r), (-r, -r)])[d]; ax.add_patch(Polygon([(c[0] + a, c[1] + b) for a, b in Q], fc='black', ec='black'))
fig, ax = new(3.7, 3); cap(ax, 1, 'l'); L(ax, (1.7, -1.35), (1.7, 1.35), lw=1.8); [L(ax, (1.7, 1.25 - .3 * i), (1.95, .97 - .3 * i), lw=1.2) for i in range(9)]; note(ax, 1.7, 1.6, 'M', 15); note(ax, 1.7, -1.6, 'N', 15); sv(fig, ax, '19_stem')
for i, (m, d, v) in enumerate(((-1, 'r', 0), (-1, 'l', 0), (1, 'u', 1), (-1, 'u', 0))): fig, ax = new(2.3, 2.3); cap(ax, m, d, v); sv(fig, ax, f'19_opt{i + 1}')
# ---- Q22 column of signs: p = plus, u / d = arrow up / down, o = circle
def sgn(ax, k, x, y, r=.085, a=0):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); T = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    if k == 'p': L(ax, T(-r * .7, 0), T(r * .7, 0), lw=1.5); L(ax, T(0, -r * .7), T(0, r * .7), lw=1.5)
    if k == 'o': circ(ax, (x, y), r * .75, lw=2)
    if k in 'ud': q = 1 if k == 'u' else -1; L(ax, T(0, -q * r), T(0, q * r), lw=1.4); L(ax, T(-r * .95, -q * r * .1), T(0, q * r), T(r * .95, -q * r * .1), lw=1.4)
def colm(ax, x, s, h=2, a=0): n = len(s); [sgn(ax, k, x, h - (i + .5) * h / n) for i, k in enumerate(s)]
A_, B_ = 'pupuodpdp', 'upupopdpd'
fig, ax = new(8.4, 2.1); sq(ax, 0, 0, 2, 2, 1.8); sq(ax, 2.4, 0, 2, 2, 1.8); L(ax, (3.4, 0), (3.4, 2), ls=D); arr(ax, (3, 1), (3.8, 1)); X = 4.8; L(ax, (X + 1, 2), (X, 2), (X, 0), (X + 1, 0), ls=D); sq(ax, X + 1, 0, 1, 2, 1.8); L(ax, (X + 1.5, 0), (X + 1.5, 2), ls=D); arr(ax, (X + 1.2, 1), (X + 1.85, 1)); X = 7.2; L(ax, (X + 1.5, 2), (X, 2), (X, 0), (X + 1.5, 0), ls=D); L(ax, (X + 1, 0), (X + 1, 2), ls=D); sq(ax, X + 1.5, 0, .5, 2, 1.8); colm(ax, X + 1.75, A_); sv(fig, ax, '22_stem')
for i in range(4):
    fig, ax = new(2.3, 2.3); sq(ax, 0, 0, 2, 2, 1.8)
    if i == 0: colm(ax, .22, A_); colm(ax, 1.78, A_)
    if i == 1: [colm(ax, .25 + .5 * j, B_ if j % 2 == 0 else A_) for j in range(4)]
    if i == 2: [colm(ax, .25 + .5 * j, A_) for j in range(4)]
    if i == 3: [sgn(ax, k, 1 + e + (4 - j) * .19, 1 - e + (4 - j) * .19, a=-45) for e in (-.1, .1) for j, k in enumerate(A_)]
    sv(fig, ax, f'22_opt{i + 1}')
# ---- Q36 nine signs in a box: q = square, o = circle, * = star
def nine(ax, x0, s):
    sq(ax, x0, 0, 1.9, 1.9, 1.7)
    for i, k in enumerate(s):
        x, y = x0 + .35 + .6 * (i % 3), 1.55 - .6 * (i // 3)
        if k in 'qo*': shape(ax, dict(q='square', o='circle').get(k, 'star5'), x, y, .16)
        else: note(ax, x, y, k, 16)
fig, ax = new(8.4, 1.9); [nine(ax, 1.9 * i, s) for i, s in enumerate(('R3AoF9q*S', 'q9R3F*SoA', '3F*SoAq9R', 'qA3Fo9RS*'))]; sq(ax, 7.6, 0, 1.9, 1.9, 1.7); note(ax, 8.55, .95, '?', 28); sv(fig, ax, '36_stem')
for i, s in enumerate(('FS9RA*qo3', 'RS*qA3Fo9', 'Fo9RS*qA3', 'R9qAoS*F3')): fig, ax = new(2, 2); nine(ax, 0, s); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q46 three triangles along one side; dk = the black one (0, 1, 2) from the left or from the top
def tri3(ax, x0, side, dk):
    sq(ax, x0, 0, 2.2, 2.1, 1.7)
    for j in range(3): x, y = dict(l=(.32, 1.8 - .72 * j), r=(1.88, 1.8 - .72 * j), t=(.32 + .78 * j, 1.8), b=(.32 + .78 * j, .36))[side]; x += x0; ax.add_patch(Polygon([(x - .17, y - .17), (x + .17, y - .17), (x, y + .17)], fc='black' if j == dk else 'white', ec='black', lw=1.5))
fig, ax = new(8, 2.2); [(tri3(ax, 2.2 * i, *s), note(ax, 2.2 * i + 1.1, -.35, str(i + 1), 14)) for i, s in enumerate((('l', 1), ('t', 2), ('r', 0), ('b', 1)))]; sv(fig, ax, '46_stem')
for i, s in enumerate((('b', 2), ('l', 2), ('l', 0), ('b', 0))): fig, ax = new(2.1, 2); tri3(ax, 0, *s); sv(fig, ax, f'46_opt{i + 1}')
# ---- Q48 square, diamond and bar
def sdb(ax, S, Q, B, k=2):
    for x, y in S: sq(ax, x * k - .1, y * k - .1, .2, .2, 1.4)
    for x, y in Q: L(ax, *ng(x * k, y * k, 4, .13), (x * k, y * k + .13), lw=1.4)
    for x, y in B: sq(ax, x * k - .16, y * k - .07, .32, .14, 1.4)
q = [(.11, .89)], [(.4, .88)], [(.26, .72)]; mr = lambda P: [(a if u else 1 - a, b if v else 1 - b) for a, b in P for u in (1, 0) for v in (1, 0)]
fig, ax = new(8.4, 2.1); sq(ax, 0, 0, 2, 2, 1.7); sq(ax, 2.4, 0, 2, 2, 1.7); L(ax, (2.4, 1), (4.4, 1), ls=D); arr(ax, (3.4, .7), (3.4, 1.35)); X = 4.8; L(ax, (X, 1), (X, 0), (X + 2, 0), (X + 2, 2), (X + 1, 2), ls=D); L(ax, (X + 1, 1), (X + 2, 1), ls=D); sq(ax, X, 1, 1, 1, 1.7); arr(ax, (X + 1.35, 1.5), (X + .7, 1.5)); X = 7.2; L(ax, (X, 1), (X, 0), (X + 2, 0), (X + 2, 2), (X + 1, 2), ls=D); L(ax, (X + 1, 1), (X + 2, 1), ls=D); sq(ax, X, 1, 1, 1, 1.7); sdb(ax, *[[(a + X / 2, b) for a, b in P] for P in q]); sv(fig, ax, '48_stem')
for i, P in enumerate(((mr(q[0]), mr(q[1]), mr(q[2])), (mr(q[0]), mr([(.1, .59)]), mr([(.39, .59)])), ([(.11, .89), (.11, .11)], [(.89, .89), (.89, .11)], mr([(.35, .69)])), (mr(q[0]), mr(q[1]), mr([(.39, .575)])))): fig, ax = new(2.3, 2.3); sq(ax, 0, 0, 2, 2, 1.8); sdb(ax, *P); sv(fig, ax, f'48_opt{i + 1}')
# ---- Q49 circle, rectangles, triangle; picture coordinates 153 x 150
clk(F('49_stem'), 153, 150, [R(72, 6, 148, 144), [(106, 44), (106, 13), (133, 13), (133, 139), (106, 139), (106, 107)], [(112, 69), (112, 44), (6, 44), (6, 107), (112, 107), (112, 87)], R(102, 69, 120, 87), [(31, 44), (31, 107)], R(10, 51, 28, 69), R(10, 82, 28, 100), [(31, 77), (102, 77)], [(63, 82), (63, 144), (32, 144), (63, 82)]], [(72, 45.5, 27, 31.5, 0, 360)], k=45, size=(3.6, 3.5), lw=1.8)
clk(F('49_opt1'), 153, 150, [[(6, 79), (6, 44), (73, 44)], [(31, 44), (31, 79)], [(31, 77), (73, 77)], [(72, 44), (72, 79)], R(10, 51, 28, 69), [(35, 77), (45, 61), (45, 77)]], [(72, 45.5, 27, 31.5, 180, 270)], k=45, size=(1.9, 1.2))
clk(F('49_opt2'), 60, 60, [[(8, 6), (45, 6), (45, 56)], [(10, 36), (10, 12), (33, 12), (33, 56)], [(7, 36), (15, 36)], [(15, 36), (15, 56)], [(8, 56), (21, 56)]], [(8, 25, 14, 17, -90, 90)], k=35, size=(1.4, 1.7))
clk(F('49_opt3'), 60, 45, [[(58, 6), (7, 6), (7, 36), (40, 36)], [(35, 36), (35, 12), (58, 12), (58, 36)], [(35, 28), (58, 28)]], [(7, 36, 24, 24, 0, 90)], k=35, size=(1.8, 1.2))
clk(F('49_opt4'), 153, 150, [[(47, 77), (102, 77), (102, 87), (112, 87), (112, 107), (47, 107)], [(72, 77), (72, 107)], [(50.5, 107), (63, 82), (63, 107)]], k=45, size=(1.9, 1.1))
# ---- data interpretation
pie2(F('105_stem'), [('Steel', 55), ('Labour', 65), ('Bricks', 90), ('Cement', 70), ('Timber', 45), ('Tiles', 35)], title='Expenditure on a flat', names=True)
tab(F('116_stem'), [['Day', 'A', 'B', 'C', 'D'], ['Monday', 1000, 800, '-', 750], ['Tuesday', 500, '-', 900, 650], ['Wednesday', 800, 1000, 700, '-'], ['Thursday', '-', 1200, 800, 900]], [1.7, 1, 1, 1, 1])
cars = [['Type', 1989, 1990, 1991, 1992, 1993, 1994, 'Total'], ['P', 8, 20, 16, 17, 21, 6, 88], ['Q', 16, 10, 14, 12, 12, 14, 78], ['R', 21, 17, 16, 15, 13, 8, 90], ['S', 4, 6, 10, 16, 20, 31, 87], ['T', 25, 18, 19, 30, 14, 27, 133], ['Total', 74, 71, 75, 90, 80, 86, 476]]
for n in (119, 134): tab(F(f'{n}_stem'), cars, [1.1] + [.95] * 7)
tab(F('127_stem'), [['City', 'MBA', 'MCA', 'M.Sc.', 'M.Com.', 'M.A.', 'Total'], ['Ahmedabad', 1234, 1384, 1440, 1289, 1332, 6679], ['Bengaluru', 1156, 1783, 1874, 1003, 1340, 7156], ['Bhopal', 1187, 1347, 1532, 1321, 1486, 6873], ['Chennai', 1342, 1473, 1129, 1765, 1666, 7375], ['New Delhi', 1230, 1098, 1128, 1865, 1777, 7098], ['Hyderabad', 1456, 1234, 1556, 1653, 1789, 7688], ['Kolkata', 1239, 1785, 1865, 1504, 1762, 8155]], [1.7] + [1.05] * 6)
tab(F('129_stem'), [['Bakery', 'August', 'September', 'October', 'November'], ['P', 250, 241, 213, 168], ['Q', 175, 189, 201, 122], ['R', 164, 145, 129, 168], ['S', 224, 154, 184, 209]], [1.2, 1.2, 1.7, 1.3, 1.6])
tab(F('143_stem'), [['Student', 'Maths\n(100)', 'English\n(100)', 'Science\n(100)', 'Hindi\n(100)'], ['A', 75, 80, 75, 85], ['B', 80, 70, 70, 80], ['C', 70, 85, 85, 75], ['D', 85, 75, 80, 70]], [1.4, 1.2, 1.2, 1.2, 1.2], h=.52)
pie2(F('147_stem'), [('Military', 62), ('Interest on debt', 6), ('International', 12), ('Others', 20)], title='Percentage distribution', suf='%')
pie2(F('150_stem'), [('Cooking', 22), ('Drama', 13), ('Stitching', 11), ('Painting', 15), ('Dancing', 21), ('Singing', 18)], title='Students in hobby classes', suf='%')
# ---- solution figures
walk(F('7_sol'), [(0, 0), (0, 4), (6, 4), (6, 0), (9, 0)], .5, ((-.9, 2, '40 km'), (3, 4.5, '60 km'), (6.9, 2, '40 km'), (7.5, -.5, '30 km')), ((0, 0, -.5, -.4, 'Home'), ), ((0, 0), (9, 0), '90 km', 3.4, -.5), (9.3, 2.4), (5.6, 3.2))
walk(F('20_sol'), [(3, 0), (3, 2), (0, 2), (0, 4), (3, 4)], .6, (), ((3, 0, 3.4, 0, 'P'), (3, 2, 3.4, 2, 'Q'), (0, 2, -.4, 2, 'R'), (0, 4, -.4, 4, 'S'), (3, 4, 3.4, 4, 'T')), ((0, 2), (3, 4), 'north-east', 2.2, 2.75), (4.6, 2.2), (4, 3.4))
fig, ax = new(3.6, 3); cone_(ax, 0, 1.5, 1.2, 'r = 21 cm', '', ll='l = 25 cm'); sv(fig, ax, '107_sol')
fig, ax = new(4.2, 2.6); hemi(ax, 0, 1.4, '2 cm', up=True); note(ax, 0, -.75, 'flat circle = π × 2² = 4π cm²', 12, RED); sv(fig, ax, '111_sol')
fig, ax = new(2.8, 4); cyl(ax, 0, .5, 3, '3.5 m', '30 m'); sv(fig, ax, '113_sol')
fig, ax = new(5.4, 3.4); k = .22; r1, r2, d = 6 * k, 4 * k, 14 * k; t = math.degrees(math.acos(10 / 14)); P_ = cp(t, r1); q_ = cp(t + 180, r2); Q_ = (d + q_[0], q_[1]); circ(ax, (0, 0), r1, lw=1.5); circ(ax, (d, 0), r2, lw=1.5); L(ax, (0, 0), (d, 0), col=BLUE, ls=D); L(ax, (0, 0), P_); L(ax, (d, 0), Q_); L(ax, P_, Q_, col=RED, lw=2); ax.plot([0, d], [0, 0], 'o', color='black', ms=4); note(ax, P_[0] * .5 - .16, P_[1] * .5 + .12, '6', 13); note(ax, (d + Q_[0]) / 2 + .16, Q_[1] / 2 - .1, '4', 13); note(ax, d * .27, -.2, '14', 13, BLUE); note(ax, P_[0] + .55, P_[1] - .1, '4√6', 13, RED); sv(fig, ax, '114_sol')
fig, ax = new(3.6, 3.2); cone_(ax, 0, 1.2, 1.4, 'r = 7 cm', '', ll='l = 10 cm'); sv(fig, ax, '123_sol')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1.5, lw=1.2, ls=D); ax.add_patch(Wedge((0, 0), 1.5, 0, 45, fc='#9cc3ea', ec='black', lw=1.4)); note(ax, .62, .24, '45°', 13, RED); note(ax, .8, -.18, '28 cm', 12, BLUE); note(ax, 1.85, .72, '22 cm', 12, RED); sv(fig, ax, '124_sol')
fig, ax = new(3.2, 3.8); cone_(ax, 0, 1.2, 2.2, '7 cm', '12 cm'); sv(fig, ax, '130_sol')
fig, ax = new(3.8, 3.8); a = math.degrees(6); ax.add_patch(Wedge((0, 0), 1.4, 0, a, fc='#9cc3ea', ec='black', lw=1.5)); note(ax, .7, .16, '3 cm', 12, BLUE); note(ax, .75, -.42, '3 cm', 12, BLUE); note(ax, -1.2, 1.35, 'arc 18 cm', 12, RED); sv(fig, ax, '133_sol')
fig, ax = new(4.4, 3.4); A, B, C = (1.6, 3), (0, 0), (4.4, 0); f = 1 / 6; D_, E_ = [(A[0] + (P[0] - A[0]) * f, A[1] + (P[1] - A[1]) * f) for P in (B, C)]; poly(ax, [A, B, C]); L(ax, D_, E_, col=RED, lw=2.2); labels(ax, [(1.6, 3.22, 'A'), (-.2, -.1, 'B'), (4.6, -.1, 'C'), (D_[0] - .25, D_[1], 'D'), (E_[0] + .28, E_[1] + .05, 'E')]); note(ax, 2.2, -.28, '22 cm', 13, BLUE); note(ax, 3.2, 2.5, 'DE = 3.67 cm', 12, RED); sv(fig, ax, '141_sol')
