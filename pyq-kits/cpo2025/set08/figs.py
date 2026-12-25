# Figures of set08 (12 Dec 2025 Shift 2): everything is redrawn, no pictures of the PDF are needed.  python3 set08/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig2 import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n))
C2, C3, D = 'cm²', 'cm³', '--'
def arr(ax, *P, lw=1.8, m=16):                                                 # line with an arrow head at its last point
    if len(P) > 2: L(ax, *P[:-1], lw=lw)
    ax.add_patch(FancyArrowPatch(P[-2], P[-1], arrowstyle='-|>', mutation_scale=m, lw=lw, color='black', shrinkA=0, shrinkB=0))
def at(r, a): return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
def rm3(ax, v, a, b, s=.2):                                                     # right angle mark at v between the directions of a and b
    u = lambda p: ((p[0] - v[0]) / math.dist(p, v) * s, (p[1] - v[1]) / math.dist(p, v) * s); i, j = u(a), u(b)
    L(ax, (v[0] + i[0], v[1] + i[1]), (v[0] + i[0] + j[0], v[1] + i[1] + j[1]), (v[0] + j[0], v[1] + j[1]), lw=1.1)
def row(n, w=1.6, h=1.5, size=None, lab=None, gap=0):
    fig, ax = new(*(size or (1.45 * n, 1.9))); [sq(ax, i * (w + gap), 0, w, h, 1.6) for i in range(n)]
    if lab: [note(ax, i * (w + gap) + w / 2, -.25, t, 13) for i, t in enumerate(lab)]
    return fig, ax
# ---- Q3 folded paper with a cut
M3 = [[(0, .92), (0, 0), (.92, 0), (0, .92)], [(.45, .44), (.43, 1.37), (1.38, .44), (.45, .44)], [(.74, .7), (.74, 1.52), (1.57, .7), (.74, .7)], [(0, 0), (1.155, 1.11)]]
def mot(ax, x, y, sx=1, sy=1, k=1, lw=2): [L(ax, *[(x + sx * a * k, y + sy * b * k) for a, b in P], lw=lw) for P in M3]
fig, ax = new(7.4, 2.4)
sq(ax, 0, 1, 2, 1, 1.8); L(ax, (0, 1), (0, 0), (2, 0), (2, 1), ls=D, lw=1.3); arr(ax, (.95, .75), (.95, 1.35))
for x in (2.8, 5.6): L(ax, (x + 1, 2), (x, 2), (x, 0), (x + 2, 0), (x + 2, 1), ls=D, lw=1.3); L(ax, (x, 1), (x + 1, 1), ls=D, lw=1.3); sq(ax, x + 1, 1, 1, 1, 1.8)
arr(ax, (3.5, 1.5), (4.15, 1.5)); mot(ax, 6.73, 1.12, k=.5, lw=1.4); sv(fig, ax, '3_stem')
for i, (tl, tr, bl, br) in enumerate((((1, 1), (1, 1), (1, -1), (-1, -1)), ((1, 1), (1, 1), (1, -1), (1, -1)), ((-1, 1), (1, 1), (-1, -1), (1, -1)), ((-1, 1), (1, 1), (1, -1), (-1, -1)))):
    fig, ax = new(2.8, 2.6); sq(ax, 0, 0, 4.4, 3.9, 2.6)
    for (sx, sy), x, y in ((tl, .3, 2.12), (tr, 2.45, 2.12), (bl, .3, .24), (br, 2.45, .24)): mot(ax, x if sx > 0 else x + 1.57, y if sy > 0 else y + 1.52, sx, sy)
    sv(fig, ax, f'3_opt{i + 1}')
# ---- Q4 ovals in the corners
def q4(ax, x, dark, mid=None, w=1.7, h=1.7):
    sq(ax, x, 0, w, h, 1.6); ov = dict(tl=(.25, h - .3), tr=(w - .25, h - .3), br=(w - .25, .3), bl=(.25, .3))
    for k, (a, b) in ov.items(): ax.add_patch(Ellipse((x + a, b), .24, .4, fc='black' if k == dark else 'white', ec='black', lw=1.4))
    c, d = x + w / 2, h / 2
    if mid in (3, 4, 5, 6): P = ng(c, d - (.06 if mid == 3 else 0), mid, .38) if mid != 4 else [(c - .28, d - .28), (c + .28, d - .28), (c + .28, d + .28), (c - .28, d + .28)]; L(ax, *P, P[0], lw=1.6)
    if mid == 'v-': L(ax, (c - .22, d + .35), (c - .22, d - .35), lw=1.8); L(ax, (c - .05, d), (c + .4, d), lw=1.8)
    if mid == '-v': L(ax, (c + .22, d + .35), (c + .22, d - .35), lw=1.8); L(ax, (c + .05, d), (c - .4, d), lw=1.8)
fig, ax = new(8, 1.9); [q4(ax, 1.7 * i, k, m) for i, (k, m) in enumerate((('tl', 6), ('tr', 5), ('br', 4), ('bl', 3)))]; sq(ax, 6.8, 0, 1.7, 1.7, 1.6); note(ax, 7.65, .85, '?', 30); sv(fig, ax, '4_stem')
for i, (k, m) in enumerate((('tl', 'v-'), ('tr', '-v'), ('br', '-v'), ('bl', 'v-'))): fig, ax = new(2.1, 2.1); q4(ax, 0, k, m); sv(fig, ax, f'4_opt{i + 1}')
# ---- Q8 embedded figure
def px(size, *Q, k=100, lw=2.2):
    fig, ax = new(*size); [L(ax, *[(x / k, -y / k) for x, y in q], lw=lw) for q in Q]; return fig, ax
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
sv(*px((3.4, 3.4), [(245, 30), (47, 368), (438, 368), (245, 30)], [(105, 272), (382, 272)], [(245, 30), (543, 321), (320, 540)], [(124, 368), (350, 137)], R(222, 197, 543, 445), [(124, 368), (124, 540), (318, 540), (318, 368)], lw=1.8), '8_stem')
fr = [R(15, 0, 550, 410), [(215, 0), (380, 282), (15, 282)], [(15, 125), (288, 125)], [(340, 0), (550, 203), (345, 410)], [(125, 0), (15, 108)]]
sv(*px((3, 2.6), *fr, [(125, 0), (125, 282)], lw=2.6), '8_opt1')
sv(*px((3, 2.8), [(227, 40), (18, 445), (440, 445), (227, 40)], [(227, 40), (547, 352), (378, 520)], [(110, 445), (110, 520), (547, 520), (547, 185), (152, 185), (428, 462)], lw=2.6), '8_opt2')
sv(*px((3, 2.6), *fr, [(175, 282), (175, 410)], lw=2.6), '8_opt3')
sv(*px((3, 2.8), [(286, 0), (18, 210), (120, 558), (455, 558), (555, 210), (286, 0)], [(177, 558), (177, 195), (536, 195)], [(275, 195), (177, 290)], [(177, 305), (405, 305)], [(177, 443), (487, 443)], [(350, 195), (489, 440)], lw=2.6), '8_opt4')
# ---- Q11, Q12 two circles
def venn(n, a, b, na, nb, nc, out=''):
    fig, ax = new(4.4, 2.9); ax.add_patch(Circle((-.75, 0), 1.35, fc=FILL, ec='black', lw=1.5, alpha=.75)); ax.add_patch(Circle((.75, 0), 1.35, fc='none', ec='black', lw=1.5)); circ(ax, (-.75, 0), 1.35, lw=1.5)
    note(ax, -1.35, 1.6, a, 13); note(ax, 1.35, 1.6, b, 13); note(ax, -1.3, 0, na, 16, RED); note(ax, 0, 0, nb, 16); note(ax, 1.3, 0, nc, 16)
    if out: note(ax, 0, -1.65, out, 12)
    sv(fig, ax, n)
venn('11_sol', 'A = 200', 'B = 150', '150', '50', '100'); venn('12_sol', 'Drawing = 40', 'Painting = 35', '25', '15', '20', 'neither: 10')
# ---- Q15 star, rings, L
def q15(s, n):
    fig, ax = new(2.1, 2.1); sq(ax, 0, 0, 2, 2, 1.8)
    for k, (a, b) in zip(s, ((.45, 1.55), (1.55, 1.55), (.45, .45), (1.55, .45))):
        if k == 's': P = star(a, b, 5, .33, .14); L(ax, *P, P[0], lw=1.6)
        if k == 'o': circ(ax, (a, b), .28, lw=1.8); circ(ax, (a, b), .16, lw=1.4)
        if k == 'L': L(ax, (a - .16, b + .3), (a - .16, b - .28), (a + .22, b - .28), lw=2.6)
    sv(fig, ax, f'15_opt{n}')
[q15(s, i + 1) for i, s in enumerate(('sooL', 'Loos', 'oLos', 'osLo'))]
# ---- Q24 hidden Y
fig, ax = new(1.7, 2.2); L(ax, (0, 0), (0, 1.1), (-.62, 1.75), lw=2.4); L(ax, (0, 1.1), (.62, 1.75), lw=2.4); sv(fig, ax, '24_stem')
fig, ax = new(2.1, 2.6); L(ax, (0, 0), (0, 1.1), (-.62, 1.75), (-.62, .6), (0, 0), (.62, .6), (.62, 1.75), (0, 1.1), lw=2); L(ax, (-.62, 1.75), (0, 2.35), (.62, 1.75), lw=2)
[ax.add_patch(Circle(p, .065, color='black')) for p in ((0, 1.73), (-.46, 1.25), (-.31, .88), (-.16, .5), (.16, 1.0), (.46, 1.27), (.16, .42), (.46, .7))]; sv(fig, ax, '24_opt1')
fig, ax = new(2.3, 2.7); L(ax, (0, 0), (0, 1.05), (-.5, 1.5), (-.5, .55), (0, 0), (.62, .75), (.62, 1.9), (0, 1.35), (0, 1.05), lw=2); L(ax, (-.5, 1.5), (.1, 2.1), (.35, 1.68), lw=2)
[L(ax, (-.85 + d, .5 - d * .5), (-.25 + d, -.1 - d * .5), lw=1.6) for d in (0, .1, .2)]; L(ax, (.3, -.1), (.9, .55), (.9, 1.5), lw=1.6); sv(fig, ax, '24_opt2')
fig, ax = new(2.6, 2.3); L(ax, (-.65, 0), (-.65, 1.2), (0, .72), (.65, 1.2), (.65, 0), (-.65, 0), lw=2); L(ax, (-.65, 1.2), (.65, 1.2), lw=2)
for s in (1, -1): L(ax, (s * .65, 1.2), (s * .95, .95), (s * .95, .55), (s * .8, .4), (s * .8, .02), lw=1.8); L(ax, (s * .2, 1.5), (s * .7, 1.5), lw=1.8); arr(ax, (s * .7, 1.5), (s * 1.15, 1.5), (s * 1.15, 1.1), m=13)
sv(fig, ax, '24_opt3')
fig, ax = new(2.1, 2.8); L(ax, (-.7, 1.75), (.7, 1.75), (-.45, .3), (.45, .3), (-.7, 1.75), lw=2); [L(ax, (-.7, y), (.7, y), lw=1.7) for y in (1.9, 2.05)]; [L(ax, (-.45, y), (.45, y), lw=1.7) for y in (.15, 0)]
for s in (1, -1):
    for d in (0, .14): L(ax, (s * (.28 + d), 1.12), (s * (.52 + d), .87), (s * (.28 + d), .62), lw=1.6)
sv(fig, ax, '24_opt4')
# ---- Q27 hidden figure
fig, ax = new(2.1, 2.1); L(ax, (0, 2), (2, 2), (2, 0), (0, 0), (1, 1), (0, 2), lw=2.2); L(ax, (1, 1), (2, 1), lw=2.2); sv(fig, ax, '27_stem')
def q27(n, *Q): fig, ax = new(2.1, 2.1); sq(ax, 0, 0, 2, 2, 2); [L(ax, *q, lw=2) for q in Q]; sv(fig, ax, f'27_opt{n}')
q27(1, [(1, 2), (1, 0)], [(0, 0), (1, 1), (2, 2)], [(0, 1), (1, .55)], [(0, 1.75), (2, 1)], [(1, 0), (2, 1)])
q27(2, [(0, 0), (2, 2)], [(0, 2), (2, 0)], [(0, 1), (2, 1)]); q27(3, [(0, 0), (2, 2)], [(1, 0), (1, 2)], [(0, 1), (2, 1)]); q27(4, [(0, 0), (2, 2)], [(0, 2), (2, 0)])
# ---- Q28, Q30 counting
fig, ax = new(3.6, 2.5); A, B, C, E = (0, 2), (3, 2), (3, 0), (0, 0); P = (2.25, .5); L(ax, A, B, C, E, A, lw=1.8); L(ax, A, C, lw=1.8); L(ax, B, E, lw=1.8); L(ax, B, P, E, lw=1.8); sv(fig, ax, '28_stem')
fig, ax = new(2.9, 2.9); circ(ax, (0, 0), 1.5, lw=2); q = {k: at(1.5, a) for k, a in dict(TL=110, TR=68, L=180, R=-2, BL=228, BR=-48).items()}
[L(ax, q[a], q[b], lw=1.8) for a, b in (('TL', 'BL'), ('TL', 'BR'), ('TR', 'BL'), ('TR', 'BR'), ('L', 'R'), ('L', 'BR'), ('R', 'BL'))]; sv(fig, ax, '30_stem')
# ---- Q29 five pairs
fig, ax = new(9.4, 1.9); W = 1.3
for i in range(10):
    x = i * W + (i // 2) * .18; sq(ax, x, 0, W, W, 1.5); note(ax, x + W / 2, -.18, 'I' if i % 2 == 0 else 'II', 10)
    if i % 2 == 0: note(ax, x + W, -.48, str(i // 2 + 1), 14)
X = lambda i: i * W + (i // 2) * .18 + W / 2
c = W / 2; lw = 1.4
def starh(x0, s, r=.46, n=16):                                                  # right (s=1) or left (s=-1) half of a four-point star with hollow sides
    up = [(r - r * math.cos(math.pi / 2 * k / n), r - r * math.sin(math.pi / 2 * k / n)) for k in range(n + 1)]
    return [(x0 + s * a, c + b) for a, b in up] + [(x0 + s * a, c - b) for a, b in up[::-1]]
def cl(P, x): L(ax, *P, P[0], lw=lw)
x = X(0); circ(ax, (x, c), .46, lw=lw); [cl(starh(x, s), x) for s in (1, -1)]
x = X(1); cl(starh(x - .55, 1), x); cl(starh(x + .55, -1), x); circ(ax, (x, c), .09, lw=lw)
def bow(x0, s, r=.17, w=.36, h=.46): return [(x0, c + h), (x0 + s * w, c + h)] + [(x0 + s * (w - r * math.cos(t)), c + h * math.sin(t)) for t in [math.pi / 2 - math.pi * k / 20 for k in range(21)]] + [(x0 + s * w, c - h), (x0, c - h)]
x = X(2); sq(ax, x - .36, c - .46, .72, .92, lw); [cl(bow(x, s), x) for s in (1, -1)]
x = X(3); cl(bow(x - .55, 1), x); cl(bow(x + .55, -1), x); sq(ax, x - .06, c - .1, .12, .2, lw)
x = X(4); sq(ax, x - .36, c - .46, .72, .92, lw); L(ax, (x - .36, c + .46), (x, c - .46), (x + .36, c + .46), lw=lw); L(ax, (x, c + .46), (x, c - .46), lw=lw)
x = X(5); [cl([(x + s * .16, c + .46), (x + s * .16, c - .46), (x + s * .52, c + .46)], x) for s in (1, -1)]; sq(ax, x - .06, c - .1, .12, .2, lw)
x = X(6); sq(ax, x - .46, c - .46, .92, .92, lw); circ(ax, (x, c), .32, lw=lw); L(ax, (x, c + .32), (x, c - .32), lw=lw)
x = X(7); L(ax, *arcp(x - .53, c, .4, .4, -90, 90), (x - .53, c - .4), lw=lw); L(ax, *arcp(x + .53, c, .4, .4, 90, 270), (x + .53, c + .4), lw=lw); sq(ax, x - .07, c - .07, .14, .14, lw)
x = X(8); sq(ax, x - .46, c - .46, .92, .92, lw); L(ax, (x - .46, c - .46), (x, c + .46), (x + .46, c - .46), lw=lw); L(ax, (x, c + .46), (x, c - .46), lw=lw)
x = X(9); [cl([(x + s * .54, c + .46), (x + s * .54, c - .46), (x + s * .1, c - .46)], x) for s in (1, -1)]; sq(ax, x - .07, c + .12, .14, .14, lw)
sv(fig, ax, '29_stem')
# ---- Q32 curve and angle with three lines
def g32(ax, x, y, k, d, s=1):                                                   # k: 'a' angle, 'c' curve; d = 1 opens to the left with lines on the left, -1 mirror image
    if k == 'a': L(ax, (x + d * .1 * s, y + .45 * s), (x + d * .5 * s, y), (x + d * .1 * s, y - .45 * s), lw=1.8)
    else: L(ax, *[(x + d * (.1 + .4 * math.cos(math.radians(t))) * s, y + .45 * math.sin(math.radians(t)) * s) for t in range(-90, 91, 6)], lw=1.8)
    for b, e, a in ((.27, .17, -.45), (0, .32, -.25), (-.27, .17, -.45)): L(ax, (x + d * a * s, y + b * s), (x + d * e * s, y + b * s), lw=1.6)
fig, ax = new(6.4, 1.7); sq(ax, 0, 0, 6.6, 1.5, 1.8)
for x, t in ((.7, '?'), (1.4, ':'), (3.3, '::'), (5.2, ':'), (5.9, '?')): note(ax, x, .85, t, 24)
g32(ax, 2.35, .85, 'c', -1); g32(ax, 4.25, .85, 'a', 1); [note(ax, x, .2, t, 11) for x, t in ((.7, 'I'), (2.35, 'II'), (4.25, 'III'), (5.9, 'IV'))]; sv(fig, ax, '32_stem')
for n in (1, 2, 3, 4):
    fig, ax = new(3, 1.7); sq(ax, 0, 0, 2.8, 1.5, 1.8); L(ax, (1.4, 0), (1.4, 1.5), lw=1.2); note(ax, .7, .18, 'I', 11); note(ax, 2.1, .18, 'IV', 11); y = .87
    if n == 1: g32(ax, .7, y, 'a', 1); g32(ax, 2.1, y, 'c', -1)
    if n == 2: g32(ax, .7, y, 'a', 1); g32(ax, 2.1, y, 'c', 1)
    if n == 3: circ(ax, (.7, y), .4, lw=1.8); L(ax, (1.6, y), (1.82, y + .35), (2.38, y + .35), (2.6, y), (2.38, y - .35), (1.82, y - .35), (1.6, y), lw=1.8)
    if n == 4: t = math.degrees(math.acos(.6)); L(ax, *arcp(.7 - .3, y, .5, .5, -53, 53), lw=1.8); L(ax, *arcp(.7 + .3, y, .5, .5, 127, 233), lw=1.8); L(ax, (2.1, y + .45), (2.5, y), (2.1, y - .45), (1.7, y), (2.1, y + .45), lw=1.8)
    sv(fig, ax, f'32_opt{n}')
# ---- Q33 arrow and slant shape
def z33(ax, x, y, w, h, ra, tick, s):                                           # ra: corner of the right angle, slant s = '/' or '\\', tick from corner a to corner b (short)
    K = dict(tl=(x, y + h), tr=(x + w, y + h), bl=(x, y), br=(x + w, y)); e = ('bl', 'tr') if s == '/' else ('tl', 'br'); L(ax, K[ra], K[e[0]], K[e[1]], K[ra], lw=1.8)
    a, b = K[tick[0]], K[tick[1]]; L(ax, a, b, lw=1.8)
def ln(ax, *P): arr(ax, *P, lw=1.8, m=14)
fig, ax = row(5, 1.8, 1.8, (8, 2.3), 'ABCDE'); o = [1.8 * i for i in range(5)]
ln(ax, (.25, .3), (.25, 1.5), (.72, 1.5)); z33(ax, 1.05, .3, .5, 1.2, 'tl', ('bl', 'br'), '/')
x = o[1]; ln(ax, (x + 1.45, 1.2), (x + .35, 1.2), (x + .35, 1.65)); z33(ax, x + .35, .2, 1.1, .6, 'tl', ('tr', 'br'), '/')
x = o[2]; ln(ax, (x + .35, 1.55), (x + 1.45, 1.55), (x + 1.45, 1.08)); z33(ax, x + .35, .2, 1.1, .6, 'br', ('bl', 'tl'), '/')
x = o[3]; z33(ax, x + .25, .3, .5, 1.2, 'tl', ('bl', 'br'), '/'); ln(ax, (x + 1.1, .3), (x + 1.1, 1.5), (x + 1.58, 1.5))
x = o[4]; z33(ax, x + .25, .3, .5, 1.2, 'br', ('tr', 'tl'), '/'); ln(ax, (x + 1.5, 1.5), (x + 1.5, .3), (x + 1.02, .3)); sv(fig, ax, '33_stem')
rd, ld = ((.35, .72), (1.45, .72), (1.45, .22)), ((1.45, .72), (.35, .72), (.35, .22))
for i, (z, a) in enumerate(((('br', ('bl', 'tl'), '/'), rd), (('bl', ('br', 'tr'), '\\'), ld), (('bl', ('br', 'tr'), '\\'), rd), (('tr', ('tl', 'bl'), '\\'), rd))):
    fig, ax = row(1, 1.8, 1.8, (2.1, 2.1)); z33(ax, .35, 1.02, 1.1, .56, *z); ln(ax, *a); sv(fig, ax, f'33_opt{i + 1}')
# ---- Q35 symbols
def sy(ax, x, y, k, s):
    if k == '*':
        for a in (90, 30, 150): d = (math.cos(math.radians(a)) * s, math.sin(math.radians(a)) * s); L(ax, (x - d[0], y - d[1]), (x + d[0], y + d[1]), lw=1.8)
    if k in 'CS': ax.text(x, y, k, ha='center', va='center', fontsize=70 * s, fontname='DejaVu Sans')
    if k == '=': [L(ax, (x - s * .8, y + e * s * .35), (x + s * .8, y + e * s * .35), lw=1.8) for e in (1, -1)]
    if k == 'u': arr(ax, (x, y - s), (x, y + s), lw=1.6, m=10 + 12 * s)
    if k == 'q': sq(ax, x - s * .8, y - s * .8, 1.6 * s, 1.6 * s, 1.6)
    if k == 'r': sq(ax, x - s, y - s * .6, 2 * s, 1.2 * s, 1.6)
    if k == 't': L(ax, (x - s, y - s * .8), (x + s, y - s * .8), (x, y + s), (x - s, y - s * .8), lw=1.6)
    if k == 'o': circ(ax, (x, y), s * .9, lw=1.6)
    if k == 'p': ax.add_patch(Circle((x, y + s * .5), s * .5, color='black')); L(ax, (x, y), (x, y - s), lw=2)
fig, ax = row(5, 1.6, 1.6, (8, 2.2), 'ABCDE')
Q = [('r', 1.3, 1.38, .15), ('*', .8, .8, .38), ('u', .25, .3, .2)], [('C', .8, 1.38, .2), ('u', .8, .78, .33), ('*', .8, .2, .14)], [('u', .25, .8, .22), ('C', .8, .8, .52), ('q', 1.35, .8, .17)], [('C', 1.36, 1.36, .2), ('q', .8, .8, .42), ('t', .25, .25, .17)], [('S', .25, 1.36, .2), ('t', .8, .8, .4), ('q', 1.36, .24, .17)]
for i, q in enumerate(Q): [sy(ax, 1.6 * i + a, b, k, s) for k, a, b, s in q]
sv(fig, ax, '35_stem')
for i, (a, b, d) in enumerate((('S', 'q', 'p'), ('t', 'S', 'q'), ('=', 'q', 't'), ('t', 'S', 'o'))):
    fig, ax = row(1, 1.6, 1.6, (2, 2)); sy(ax, .25, .8, a, .2 if a == 'S' else .17); sy(ax, .8, .8, b, .52 if b == 'S' else .38); sy(ax, 1.36, .8, d, .17); sv(fig, ax, f'35_opt{i + 1}')
# ---- Q50 arrows on the sides
fig, ax = row(5, 1.8, 1.8, (8, 2.2), '12345'); ln(ax, (.65, 1.4), (.15, 1.4)); L(ax, (.65, 1.4), (.65, .4), (1.25, .4), (.65, 1.4), lw=1.8); ln(ax, (1.25, .4), (1.68, .4))
x = 1.8; sq(ax, x + .5, .55, .75, .75, 1.8); ln(ax, (x + 1.25, 1.3), (x + 1.25, 1.72)); ln(ax, (x + .5, .55), (x + .5, .12))
x = 3.6; L(ax, (x + .45, .55), (x + 1.3, .55), (x + .875, 1.35), (x + .45, .55), lw=1.8); ln(ax, (x + 1.3, .55), (x + 1.7, .55)); ln(ax, (x + .45, .55), (x + .24, .155))
x = 5.4; L(ax, (x + .9, 1.45), (x + 1.35, .9), (x + .9, .35), (x + .45, .9), (x + .9, 1.45), lw=1.8); ln(ax, (x + 1.35, .9), (x + 1.7, 1.328)); ln(ax, (x + .45, .9), (x + .1, .472))
x = 7.2; L(ax, (x + .55, .35), (x + 1.3, .35), (x + 1.3, .95), (x + .925, 1.3), (x + .55, .95), (x + .55, .35), lw=1.8); ln(ax, (x + 1.3, .95), (x + 1.3, 1.6)); ln(ax, (x + .55, .95), (x + .16, .586)); sv(fig, ax, '50_stem')
# ================= solution figures =================
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1.8, lw=1.6); ax.patches[-1].set_facecolor(FILL); ax.add_patch(Circle((0, 0), 1.5, fc='white', ec='black', lw=1.4)); L(ax, (0, 0), (1.5, 0), col=BLUE); L(ax, (0, 0), at(1.8, 125), col=RED); note(ax, .75, -.25, 'r = 8 cm', 12, BLUE); note(ax, .45, .85, 'R = 9 cm', 12, RED); sv(fig, ax, '113_sol')
fig, ax = new(4, 3); cub(ax, 3, 2.4, 1.8, '5 cm', '4 cm', '3 cm'); sv(fig, ax, '114_sol')
def wire(n, cols):
    fig, ax = new(3.8, 3); l, h, dx, dy = 3, 1.8, 1.2, .9; T = lambda a, b, c: (a * l + b * dx, c * h + b * dy); k = 0
    for c in (0, 1):
        for p, q in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))): L(ax, T(*p, c), T(*q, c), col=cols[c], lw=2.2, ls=D if c == 0 and (0, 1) in (p, q) else '-')
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)): L(ax, T(a, b, 0), T(a, b, 1), col=cols[2], lw=2.2, ls=D if (a, b) == (0, 1) else '-')
    return fig, ax
fig, ax = wire(115, (BLUE, RED, '#2e7d32')); txt(ax, 4.45, 2.3, 'top: 4', 13, RED); txt(ax, 4.45, 1.75, 'upright: 4', 13, '#2e7d32'); txt(ax, 4.45, 1.2, 'bottom: 4', 13, BLUE); sv(fig, ax, '115_sol')
fig, ax = new(4, 3.6); dx, dy = cub(ax, 2.6, 2, 2.4, '', '', '10 cm'); poly(ax, [(0, 0), (2.6, 0), (2.6 + dx, dy), (dx, dy)], '#ffe9a8'); L(ax, (2.6, 0), (2.6, 2.4), lw=1.5); note(ax, 1.85, .4, 'base 30 ' + C2, 12); sv(fig, ax, '116_sol')
fig, ax = new(4.2, 3); cub(ax, 3.4, 2, 1.7, 'l = 8 cm', 'b = 4 cm', 'h = ?'); sv(fig, ax, '117_sol')
fig, ax = new(3.4, 3.4); sq(ax, -1.5, -1.5, 3, 3, 1.6); ball(ax, 0, 0, 1.5); txt(ax, .45, .16, 'r = 5', 12, BLUE); L(ax, (-1.5, -1.5), (1.5, -1.5), lw=1.6); note(ax, 0, -1.8, 'edge = 10 cm = diameter', 12, BLUE); sv(fig, ax, '118_sol')
def cut(n, a, b):
    fig, ax = new(3.8, 3.8); cone_(ax, 0, 1.5, 3.2, '', ''); ax.add_patch(Ellipse((0, 1.6), 1.5, .375, fc='#ffe9a8', ec=RED, lw=1.5)); note(ax, .22, 2.05, a, 17, RED); note(ax, .5, .75, b, 17, RED)
    dim(ax, 1.9, 1.6, 1.9, 3.2, ''); dim(ax, 1.9, 0, 1.9, 1.6, ''); txt(ax, 2.05, 2.4, 'h', 13, BLUE); txt(ax, 2.05, .8, 'h', 13, BLUE); sv(fig, ax, n)
cut('119_sol', '1', '7'); cut('146_sol', '1', '7')
fig, ax = new(4.6, 3.2); H = [(1.3 * math.cos(math.radians(60 * k)), .55 * math.sin(math.radians(60 * k))) for k in range(6)]; up = [(a, b + 2.3) for a, b in H]
poly(ax, [H[3], H[4], H[5], H[0], up[0], up[5], up[4], up[3]]); poly(ax, up, '#ffe9a8'); [L(ax, H[k], up[k], lw=1.4) for k in (3, 4, 5, 0)]; [L(ax, H[k], H[(k + 1) % 6], ls=D, lw=1) for k in (0, 1, 2)]; [L(ax, H[k], (H[k][0], up[4][1]), ls=D, lw=1) for k in (1, 2)]
note(ax, 0, 2.3, 'area 80 ' + C2, 10); dim(ax, -1.65, 0, -1.65, 2.3, ''); txt(ax, -1.8, 1.15, '12 cm', 12, BLUE, 'right'); note(ax, 0, -.8, 'a ≈ 5.55 cm', 12, BLUE); sv(fig, ax, '120_sol')
fig, ax = new(3, 2.8); sq(ax, 0, 0, 2, 2, 1.8, fc=FILL); L(ax, (2, 0), (3, 0), ls=D, lw=1.2); rm3(ax, (2, 0), (0, 0), (2, 2), .22); rm3(ax, (2, 0), (3, 0), (2, 2), .22); note(ax, 1.5, .42, '90°', 12, BLUE); note(ax, 2.5, .42, '90°', 12, RED); sv(fig, ax, '124_sol')
fig, ax = new(3.6, 3.6); ngon(ax, 10, 1.7, True); note(ax, 0, -2, '10 sides, 35 diagonals', 12); sv(fig, ax, '126_sol')
fig, ax = new(5.4, 3); ngon(ax, 12, 1.2); ngon(ax, 9, 1.2, x=3.2); note(ax, 0, .1, '12 sides', 12); note(ax, 0, -.25, 'exterior 30°', 11, BLUE); note(ax, 3.2, .1, '9 sides', 12); note(ax, 3.2, -.25, 'exterior 40°', 11, BLUE); sv(fig, ax, '127_sol')
fig, ax = new(4.2, 3.4); L(ax, (0, 0), (11, 0), lw=.9); L(ax, (0, 0), (0, 9), lw=.9); poly(ax, [(1, 2), (5, 8), (10, 3)]); note(ax, 1, 1.35, '(1, 2)', 12); note(ax, 5, 8.6, '(5, 8)', 12); note(ax, 10.2, 2.35, '(10, 3)', 12); note(ax, 5.3, 4.4, '25', 16, RED); sv(fig, ax, '129_sol')
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1.6, lw=1.5); T = [at(1.6, a) for a in (90, 210, 330)]; poly(ax, T); L(ax, (0, 0), T[2], col=RED); note(ax, 0, -1.02, '24 cm', 12, BLUE); note(ax, .5, .02, 'R', 14, RED); note(ax, -.12, .12, 'O', 12); sv(fig, ax, '130_sol')
fig, ax = new(3.6, 3); P = [(1.875, 0), (0, 1.5), (-1.875, 0), (0, -1.5)]; poly(ax, P); L(ax, P[0], P[2], col=BLUE); L(ax, P[1], P[3], col=RED); rm3(ax, (0, 0), (1, 0), (0, 1), .18); note(ax, .8, -.2, '15 cm', 12, BLUE); txt(ax, -.1, .5, '12 cm', 12, RED, 'right'); sv(fig, ax, '131_sol')
fig, ax = new(3.6, 2.2); sq(ax, 0, 0, 3, 1.5, 1.8, fc=FILL); note(ax, 1.5, -.25, '20 cm', 12, BLUE); txt(ax, 3.12, .75, 'b = ?', 12, RED); note(ax, 1.5, .75, 'perimeter 60 cm', 12); sv(fig, ax, '132_sol')
fig, ax = new(5.6, 3); cone_(ax, 0, 1.2, 1.6 * 1.2, '6 cm', '8 cm'); arrow(ax, 1.6, .7, 2.4, .7)
for i in range(9): ax.add_patch(Circle((3 + .85 * (i % 3), 1.55 - .85 * (i // 3)), .38, fc=FILL, ec='black', lw=1.2))
note(ax, 3.85, -.85, '9 spheres, r = 2 cm', 12, BLUE); sv(fig, ax, '133_sol')
fig, ax = new(3.8, 2.4); poly(ax, [(0, 0), (3.2, 0), (4, 2.26), (.8, 2.26)]); note(ax, 1.6, -.28, '4x = 24 cm', 12, RED); txt(ax, .25, 1.2, '3x', 12, BLUE, 'right'); sv(fig, ax, '135_sol')
fig, ax = new(5, 3.4); cyl(ax, 0, .7, 2.4, '2', '3'); cyl(ax, 3.9, 1.75, 1.6, '5', '2'); sv(fig, ax, '139_sol')
fig, ax = new(4, 3.4); cub(ax, 2.5, 1.7, 2.4, '', '', '12 cm'); note(ax, 1.6, -.4, 'perimeter of the base = 28 cm', 12, BLUE); sv(fig, ax, '140_sol')
fig, ax = new(3.4, 2.4); L(ax, *arcp(0, 0, 1.6, 1.6, 180, 360), lw=1.5); ax.add_patch(Polygon(arcp(0, 0, 1.6, 1.6, 180, 360), fc=FILL, ec='none')); ax.add_patch(Ellipse((0, 0), 3.2, .8, fc='#eef4fc', ec='black', lw=1.4)); L(ax, (0, 0), (1.6, 0), col=BLUE); note(ax, .7, .19, '7 cm', 12, BLUE); sv(fig, ax, '142_sol')
fig, ax = new(3.2, 3.6); cone_(ax, 0, 1.25, 3, '5 cm', '12 cm'); sv(fig, ax, '143_sol')
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1.75, lw=1.6); a, b, m = (-1.4, -1.05), (1.4, -1.05), (0, -1.05); L(ax, a, b, lw=1.8); L(ax, (0, 0), m, col=BLUE); L(ax, (0, 0), b, col=RED); rm3(ax, m, (1, -1.05), (0, 0), .18); txt(ax, -.1, -.5, '3', 14, BLUE, 'right'); note(ax, .7, -1.27, '4', 14, BLUE); note(ax, .85, -.4, '5', 14, RED); note(ax, 0, .2, 'O', 13); sv(fig, ax, '144_sol')
fig, ax = new(3.6, 2.8); A, B, C = (0, 0), (3.2, 0), (0, 2.2); poly(ax, [A, B, C]); rm3(ax, A, B, C, .24); t = 2.2 ** 2 / (3.2 ** 2 + 2.2 ** 2); f = (3.2 * t, 2.2 - 2.2 * t); L(ax, A, f, col=BLUE, ls=D); rm3(ax, f, B, A, .18); ax.add_patch(Circle(A, .08, color=RED)); note(ax, -.1, -.3, 'orthocentre', 12, RED); sv(fig, ax, '145_sol')
fig, ax = new(4.6, 3.2); cone_(ax, 0, 1, 2.2, 'r', 'h'); cyl(ax, 3.2, 1, 2.2, 'r', 'h'); note(ax, 0, -.95, '1', 17, RED); note(ax, 3.2, -.95, '3', 17, RED); sv(fig, ax, '147_sol')
fig, ax = new(4.4, 3); circ(ax, (0, 0), 1.44, lw=1.6); p = (1.8, 0); th = math.degrees(math.acos(12 / 15)); t = at(1.44, th); L(ax, (0, 0), p, col=BLUE); L(ax, (0, 0), t, col=BLUE); L(ax, t, p, lw=2, col=RED); rm3(ax, t, (0, 0), p, .14); note(ax, .8, -.18, '15', 13, BLUE); note(ax, .42, .55, '12', 13, BLUE); note(ax, 1.68, .55, '9', 14, RED); note(ax, -.12, -.12, 'O', 12); note(ax, 1.95, 0, 'P', 12); sv(fig, ax, '148_sol')
fig, ax = new(3.2, 3.2); P = ngon(ax, 6, 1.6); poly(ax, [P[0], P[2], P[3]], '#ffe9a8'); [ax.add_patch(Circle(p, .07, color='black')) for p in P]; [note(ax, p[0] * 1.17, p[1] * 1.17, t, 13) for p, t in zip(P, 'ABCDEF')]; sv(fig, ax, '149_sol')
fig, ax = new(2.8, 3.2); poly(ax, [(0, 0), (1.8, 0), (1.8, 2.4)]); rm3(ax, (1.8, 0), (0, 0), (1.8, 2.4), .2); note(ax, .9, -.25, '3', 14); note(ax, 2.0, 1.2, '4', 14, RED); note(ax, .72, 1.35, '5', 14); note(ax, .42, .2, 'θ', 14, BLUE); sv(fig, ax, '150_sol')
