# Figures of set07 (12 Dec 2025 Shift 1): everything is redrawn, no pictures of the PDF are needed.  python3 set07/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig2 import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n))
C2, C3 = 'cm²', 'cm³'
# ---- Q3 letters in a box
def q3(ax, x, s, w=1.5, h=1.3, z=15): sq(ax, x, 0, w, h, 1.8); [note(ax, x + a * w, b * h, t, z) for t, a, b in zip(s, (.14, .86, .5, .14, .86), (.86, .86, .55, .14, .14))]
fig, ax = new(7.6, 2); [q3(ax, 1.5 * i, s) for i, s in enumerate(('JKRWQ', 'KWJQR', 'WQKRJ'))]; sq(ax, 4.5, 0, 1.5, 1.3, 1.8); note(ax, 5.25, .65, '?', 26); sv(fig, ax, '3_stem')
for i, s in enumerate(('QRKJW', 'QRWJK', 'JRKQW', 'RQWJK')): fig, ax = new(2.2, 2); q3(ax, 0, s, z=18); sv(fig, ax, f'3_opt{i + 1}')
# ---- Q4 open cube
fig, ax = new(2.8, 4.2)
for x, y, t in ((0, 3, '41'), (1, 3, '24'), (0, 2, '35'), (0, 1, '68'), (-1, 0, '90'), (0, 0, '76')): sq(ax, x, y, 1, 1, 1.8); note(ax, x + .5, y + .5, t, 17)
sv(fig, ax, '4_stem')
# ---- Q12 groups of shapes in the corners
def grp(ax, x, y, k, n, s=.2):
    for i in range(n):
        a, b = x + (i % 2) * 1.25 * s, y - (i // 2) * 1.2 * s
        if k == 'c': circ(ax, (a, b), s * .42, lw=1.4)
        if k == 's': sq(ax, a - s * .4, b - s * .4, s * .8, s * .8, 1.4)
        if k == 't': L(ax, *star(a, b, 5, s * .52, s * .22), star(a, b, 5, s * .52, s * .22)[0], lw=1.2)
def q12(ax, x, tl=None, tr=None, br=None, bl=None, w=1.7, h=1.5):
    sq(ax, x, 0, w, h, 1.6); top = lambda n: h - .16; low = lambda n: .16 + ((n - 1) // 2) * .24
    for g, a, f in ((tl, .16, top), (tr, w - .41, top), (br, w - .41, low), (bl, .16, low)):
        if g: grp(ax, x + a, f(g[1]), *g)
fig, ax = new(8, 2); q12(ax, 0, ('c', 4), ('s', 2), None, ('t', 3)); q12(ax, 2, ('t', 4), ('c', 3), ('s', 3), None); q12(ax, 4, None, ('t', 5), ('c', 2), ('s', 4)); sq(ax, 6, 0, 1.7, 1.5, 1.6); note(ax, 6.85, .75, '?', 30); sv(fig, ax, '12_stem')
for i, (a, b, c) in enumerate(((5, 4, 2), (5, 6, 1), (4, 6, 1), (4, 6, 2))): fig, ax = new(2.4, 2.2); q12(ax, 0, ('s', a), None, ('t', b), ('c', c)); sv(fig, ax, f'12_opt{i + 1}')
# ---- Q13 two halves
fig, ax = new(7.8, 2); box13 = lambda ax, x: sq(ax, x, 0, 1.5, 1.2, 1.5)
[box13(ax, x) for x in (0, 2, 4, 6)]
L(ax, (.35, .95), (.62, .95), (.62, .25), (.35, .25)); L(ax, (1.15, .95), (.88, .95), (.88, .25), (1.15, .25)); sq(ax, 2.25, .25, 1, .7, 1.6)
L(ax, *arcp(4.3, .6, .32, .35, -90, 90)); L(ax, *arcp(5.2, .6, .32, .35, 90, 270)); note(ax, 6.75, .6, '?', 28)
for x, t in ((1.75, ':'), (3.75, '::'), (5.75, ':')): note(ax, x, .6, t, 22)
[note(ax, .75 + 2 * i, -.22, str(i + 1), 13) for i in range(4)]; sv(fig, ax, '13_stem')
def b13(k):
    fig, ax = new(2.3, 1.9); box13(ax, 0)
    if k == 1: circ(ax, (.75, .6), .4, lw=1.8)
    if k == 2: L(ax, *arcp(.33, .6, .42, .4, -80, 80), lw=1.8); L(ax, *arcp(1.17, .6, .42, .4, 100, 260), lw=1.8)
    if k == 3: L(ax, *arcp(.75, 1.05, .4, .45, 190, 350), lw=1.8); L(ax, *arcp(.75, .15, .4, .45, 10, 170), lw=1.8)
    if k == 4: L(ax, *arcp(.9, .6, .42, .4, 90, 270), (.9, 1.0), lw=1.8)
    sv(fig, ax, f'13_opt{k}')
[b13(k) for k in (1, 2, 3, 4)]
# ---- Q20 letters
for i, s in enumerate('OEVA'): fig, ax = new(1.8, 1.8); sq(ax, 0, 0, 1, 1, 1.8); note(ax, .5, .5, s, 34); sv(fig, ax, f'20_opt{i + 1}')
# ---- Q29 hidden figure
fig, ax = new(1.9, 2.6); L(ax, (0, 2), (1, 2), (1, 0), (0, 0), (1, 2), lw=2.2); L(ax, (0, 2), (.5, 1), lw=2.2); sv(fig, ax, '29_stem')
def fr(ax): sq(ax, 0, 0, 2, 2.2, 2); L(ax, (1, 0), (1, 2.2), lw=2); L(ax, (0, 1.1), (2, 1.1), lw=2)
o = [new(2.4, 2.6) for _ in range(4)]; [fr(a) for _, a in o]
for x in (0, 1):
    for y in (0, 1.1): L(o[0][1], (x, y), (x + 1, y + 1.1), lw=2); L(o[0][1], (x, y + 1.1), (x + 1, y), lw=2)
    L(o[2][1], (x, 0), (x + 1, 2.2), lw=2); L(o[2][1], (x, 2.2), (x + 1, 0), lw=2)
a = o[1][1]; [L(a, *P, lw=2) for P in (((0, 2.2), (1, 0), (2, 2.2)), ((0, 1.1), (.5, 2.2), (1, 1.1), (1.5, 2.2), (2, 1.1)), ((0, 1.1), (1, 0), (2, 1.1)))]; a.add_patch(Ellipse((.38, .36), .36, .42, fc='none', ec='black', lw=2))
a = o[3][1]; L(a, (1, 2.2), (0, 1.1), (1, 0), (2, 1.1), (1, 2.2), lw=2); L(a, (1, 2.2), (.36, .7), lw=2); L(a, (1, 2.2), (1.64, .7), lw=2)
[sv(f, a, f'29_opt{i + 1}') for i, (f, a) in enumerate(o)]
# ---- Q30 hidden figure
def tr30(size, *Q, k=100, lw=2.2):
    fig, ax = new(*size); [L(ax, *[(x / k, -y / k) for x, y in q], lw=lw) for q in Q]; return fig, ax
f, a = tr30((2.6, 2.1), [(48, 415), (100, 415), (100, 562), (260, 562), (260, 415), (312, 415)], [(158, 562), (158, 590)], [(203, 562), (203, 590)]); sv(f, a, '30_stem')
f, a = tr30((2.6, 2.8), [(355, 485), (408, 422), (600, 412), (600, 448), (478, 455), (478, 557), (420, 557), (420, 482), (355, 485)], [(478, 488), (602, 484), (602, 576), (564, 576)], [(478, 508), (562, 508), (562, 690)], [(451, 557), (451, 604), (483, 604), (483, 690)]); sv(f, a, '30_opt1')
f, a = tr30((2.6, 2.8), [(692, 480), (730, 480), (768, 407), (828, 407), (828, 450)], [(692, 523), (750, 523), (788, 451), (868, 451), (868, 633), (830, 633), (830, 678)], [(751, 523), (751, 633), (791, 633), (791, 678)], [(868, 518), (947, 518), (947, 607)], [(868, 563), (908, 563), (908, 607)]); sv(f, a, '30_opt2')
f, a = tr30((2.6, 2.8), [(1027, 460), (1152, 460), (1152, 420)], [(1027, 486), (1087, 486), (1087, 574), (1235, 574), (1235, 484), (1183, 484), (1183, 448), (1277, 448)], [(1153, 574), (1153, 608)], [(1186, 574), (1186, 608)], lw=2)
L(a, *arcp(11.7, -5.78, .82, .84, 0, -88), lw=2); a.add_patch(FancyArrowPatch((11.78, -6.62), (11.62, -6.63), arrowstyle='-|>', mutation_scale=16, lw=2, color='black')); a.add_patch(Ellipse((10.88, -6.64), .7, .42, fc='none', ec='black', lw=2)); L(a, (10.72, -6.64), (11.04, -6.64), lw=2); sv(f, a, '30_opt3')
f, a = tr30((2.6, 2.8), [(1367, 502), (1345, 476), (1555, 476), (1533, 502)], [(1390, 476), (1390, 594), (1512, 594), (1512, 476)], [(1432, 594), (1432, 646)], [(1472, 594), (1472, 646)], [(1385, 617), (1520, 617)], [(1350, 690), (1376, 690)], [(1530, 690), (1556, 690)])
circ(a, (14.5, -4.42), .34, lw=2.2); a.add_patch(Ellipse((14.52, -6.63), .86, .5, fc='white', ec='black', lw=2.2)); L(a, *arcp(13.85, -6.52, .34, .35, 90, 240), lw=2.2); L(a, *arcp(15.2, -6.52, .34, .35, 90, -60), lw=2.2); sv(f, a, '30_opt4')
# ---- Q32 rhombus, Q33 squares
fig, ax = new(4.2, 3); W, H = 2, 1.35; L(ax, (-W, 0), (0, H), (W, 0), (0, -H), (-W, 0), (W, 0), lw=1.8); L(ax, (0, H), (0, -H), lw=1.8)
for s in (-1, 1): L(ax, (s * W / 2, H / 2), (s * W / 2, -H / 2), lw=1.8); L(ax, (-W / 2, s * H / 2), (W / 2, -s * H / 2), lw=1.8)
sv(fig, ax, '32_stem')
fig, ax = new(4.8, 2.6); [L(ax, (x, 0), (x, 2), lw=1.7) for x in range(5)]; [L(ax, (0, y), (4, y), lw=1.7) for y in range(3)]
for x in range(4):
    for y in range(2): L(ax, (x, y), (x + 1, y + 1), lw=1.4); L(ax, (x, y + 1), (x + 1, y), lw=1.4)
sv(fig, ax, '33_stem')
# ---- Q34 halves
def half(ax, x, y, k, up=1, w=.9, a=.32, b=.36, lw=1.8):                 # flat side at height y, body grows upwards (up=1) or downwards
    top = arcp(x + w / 2, y + up * a, w / 2, b, 180, 0) if k == 'r' else [(x, y + up * a), (x + w / 2, y + up * (a + b)), (x + w, y + up * a)]
    if k == 'r' and up < 0: top = arcp(x + w / 2, y - a, w / 2, b, 180, 360)
    L(ax, (x, y), (x, y + up * a), *top, (x + w, y), (x, y), lw=lw)
fig, ax = new(7.6, 2.2); sq(ax, 0, -.9, 6.6, 1.9, 1.5); note(ax, .5, .05, '?', 30); note(ax, 1.15, .05, ':', 24); half(ax, 1.55, .72, 'r', -1); half(ax, 1.55, -.64, 'r'); note(ax, 3, .05, '::', 24)
half(ax, 3.6, .04, 'p'); half(ax, 3.6, .04, 'p', -1); note(ax, 5, .05, ':', 24); note(ax, 5.8, .05, '?', 30); [note(ax, x, -1.12, t, 13) for x, t in ((.5, 'I'), (2, 'II'), (4.05, 'III'), (5.8, 'IV'))]; sv(fig, ax, '34_stem')
def o34(k):
    fig, ax = new(3, 2.2); sq(ax, -.2, -.95, 2.8, 1.95, 1.4)
    if k == 1: [half(ax, 1.4 * i, y, s) for i, s in enumerate('rp') for y in (.12, -.62)]
    if k == 2: half(ax, 0, 0, 'r'); half(ax, 0, 0, 'r', -1); half(ax, 1.4, .7, 'p', -1); half(ax, 1.4, -.66, 'p')
    if k == 3: half(ax, 0, 0, 'r'); half(ax, 0, 0, 'r', -1); L(ax, (1.4, 0), (1.85, .8), (2.3, 0), (1.85, -.8), (1.4, 0), (2.3, 0), lw=1.8)
    if k == 4: half(ax, .3, -.3, 'r'); half(ax, 1.2, -.3, 'p')
    [note(ax, x, -1.15, t, 13) for x, t in (((.45, 'I'), (1.85, 'IV')) if k < 4 else ((.75, 'I'), (1.65, 'IV')))]; sv(fig, ax, f'34_opt{k}')
[o34(k) for k in (1, 2, 3, 4)]
# ---- Q39 cross with arrow, fork, circle and bar
def cross(ax, x, y, ar, ci, r=.62):
    p = lambda d, q=r: (x + q * math.cos(math.radians(d)), y + q * math.sin(math.radians(d)))
    L(ax, p(ar + 180, r * .72), p(ar, r * .8), lw=1.8); L(ax, p(ci, r * .72), p(ci + 180, r), lw=1.8)
    ax.add_patch(Polygon([p(ar), p(ar + 14, r * .68), p(ar - 14, r * .68)], fc='black', ec='black'))
    f = ar + 180; c = p(f, r * .92); L(ax, *arcp(c[0], c[1], r * .18, r * .18, f + 100, f + 260), lw=3)
    circ(ax, p(ci, r * .86), r * .13, lw=2, fc='white'); b = p(ci + 180); t = math.radians(ci + 90); L(ax, (b[0] - .13 * math.cos(t), b[1] - .13 * math.sin(t)), (b[0] + .13 * math.cos(t), b[1] + .13 * math.sin(t)), lw=2)
fig, ax = new(8, 2.2)
for i, (a, c) in enumerate(((0, 90), (45, 315), (270, 0), (315, 225), (180, 270))): sq(ax, 1.5 * i, 0, 1.5, 1.5, 1.5); cross(ax, 1.5 * i + .75, .75, a, c); note(ax, 1.5 * i + .75, -.2, 'ABCDE'[i], 14)
sv(fig, ax, '39_stem')
for i, (a, c) in enumerate(((225, 135), (45, 315), (225, 315), (135, 45))): fig, ax = new(2, 2); sq(ax, 0, 0, 1.5, 1.5, 1.6); cross(ax, .75, .75, a, c); sv(fig, ax, f'39_opt{i + 1}')
# ---- Q50 half circles inside (1) or outside (0): upper left, upper right, lower right, lower left
fig, ax = new(8, 2.1)
for i, s in enumerate(((1, 0, 1, 0), (0, 0, 1, 1), (1, 1, 0, 1), (1, 1, 0, 0), (0, 1, 0, 1))):
    x = 1.5 * i; sq(ax, x, 0, 1.5, 1.5, 1.5); a, b = x + .35, .35; sq(ax, a, b, .8, .8, 2.2); r = .13
    for v, (cx, cy, ang) in zip(s, ((a, b + .64, 0), (a + .64, b + .8, 270), (a + .8, b + .16, 180), (a + .16, b, 90))): g = ang if v else ang + 180; L(ax, *arcp(cx, cy, r, r, g - 90, g + 90), lw=2)
    note(ax, x + .75, -.22, str(i + 1), 14)
sv(fig, ax, '50_stem')
# ---- solution figures
fig, ax = new(4.4, 2.8); ax.add_patch(Circle((0, 0), 1, fc='#9cc3ea', ec='black', lw=1.4, alpha=.75)); ax.add_patch(Circle((1.15, 0), .85, fc='#f3c98b', ec='black', lw=1.4, alpha=.65)); note(ax, -.35, 0, '7', 17, RED); note(ax, .66, 0, '5', 15); note(ax, 1.5, 0, '3', 15); note(ax, -.2, 1.22, 'Football 12', 12); note(ax, 1.5, 1.08, 'Hockey 8', 12); sv(fig, ax, '15_sol')
fig, ax = new(5, 3); ball(ax, 0, 0, 1.1); ball(ax, 3.3, 0, 1.54); note(ax, .1, .55, 'd = 5', 13, BLUE); note(ax, 3.4, .7, 'd = 7', 13, BLUE); note(ax, 1.7, -2, 'areas  5² : 7² = 25 : 49', 13, RED); sv(fig, ax, '113_sol')
fig, ax = new(4.4, 4); dx, dy = cub(ax, 2.4, 1.6, 3.2, '3 cm', '2 cm', '4 cm'); note(ax, 1.6, 3.2 + dy + .45, '2(6 + 8 + 12) = 52 ' + C2, 13, RED); sv(fig, ax, '114_sol')
fig, ax = new(5.4, 3); cub(ax, 2.4, 1.4, 1.4, 'l', 'b', 'h'); cub(ax, 1.6, 1.6, 1.6, 'a', 'a', 'a', x=4.6); note(ax, 1.4, -.95, 'cuboid', 13); note(ax, 5.5, -.95, 'l = b = h  →  cube', 13, RED); sv(fig, ax, '115_sol')
fig, ax = new(5, 3.4); dx, dy = cub(ax, 4.2, 2.2, 2.3, '15 cm', '8 cm', 'h'); note(ax, 2.5, 2.3 + dy + .45, 'h = 1020 ÷ 120 = 8.5 cm', 13, RED); sv(fig, ax, '116_sol')
fig, ax = new(5, 3.4); ball(ax, 0, 0, 1.6); ball(ax, 3.3, -.8, .8); note(ax, .1, .8, '8 cm', 13, BLUE); note(ax, 3.35, .3, '4 cm', 13, BLUE); note(ax, 1.5, -2.1, 'volumes  2³ : 1³ = 8 : 1', 13, RED); sv(fig, ax, '117_sol')
fig, ax = new(6, 2.8); cub(ax, 1.8, 1.8, 1.4, 'l', 'b', 'h'); cub(ax, 3.6, .9, 1.4, '2l', 'b/2', 'h', x=4.2); note(ax, 3.9, -1, '2 × ½ = 1  →  same volume', 13, RED); sv(fig, ax, '118_sol')
fig, ax = new(5, 3.6); cone_(ax, 0, 1.3, 2.25, 'r', 'h = √3 r', ll='l = 2r'); hemi(ax, 3.9, 1.3, 'r', True); note(ax, 3.9, -.7, 'height = r', 12, BLUE); note(ax, 1.9, -1.35, 'heights  √3 : 1', 13, RED); sv(fig, ax, '119_sol')
fig, ax = new(4.6, 3.6); b = [(0, 0), (3.6, 0), (2.9, 1.2), (.9, 1.2)]; t = [(x + .5, y + 1.6) for x, y in b]; poly(ax, b); [L(ax, p, q, lw=1.2, ls='--') for p, q in zip(b, t)]; poly(ax, t, '#eef4fc'); note(ax, 1.8, -.28, '9 cm', 12, BLUE); note(ax, 2.45, 3.05, '5 cm', 12, BLUE); L(ax, (.9, 0), (.9, 1.2), col=RED, ls='--'); txt(ax, 1.0, .45, '6 cm', 12, RED); txt(ax, 4.05, .8, '18 cm', 12, BLUE); note(ax, 2, -.8, '42 × 18 = 756 ' + C3, 13, RED); sv(fig, ax, '120_sol')
fig, ax = new(4, 3.8); pyr(ax, 2.6, 3, '12 cm', '', ''); note(ax, 1.8, -.8, 'lateral = 576 − 12² = 432 ' + C2, 12, RED); sv(fig, ax, '123_sol')
fig, ax = new(3.6, 3.8); ngon(ax, 8, 1.6, True); note(ax, 0, -1.95, '8 × 5 ÷ 2 = 20 diagonals', 13, RED); sv(fig, ax, '126_sol')
def pang(n, k, ti, te, tx, out):                                           # regular polygon with one interior and one exterior angle
    fig, ax = new(4.4, 3.8); R = 1.5; P = [cp(-90 - 180 / n + 360 * i / n, R) for i in range(n)]; poly(ax, P); A, B = P[0], P[1]; e = 360 / n; L(ax, B, (B[0] + 1.3, B[1]), ls='--', col=BLUE)
    angle(ax, B, .34, e, 180, ti, 2, 12, RED); angle(ax, B, .6, 0, e, te, 1.55, 12, BLUE); note(ax, 0, -R - .35, tx, 13, RED); sv(fig, ax, out)
pang(6, 0, '120°', '60°', '120° − 60° = 60°', '127_sol'); pang(10, 0, '144°', '36°', '35 diagonals  →  10 sides', '128_sol')
fig, ax = new(3.2, 4); poly(ax, [(0, 0), (1.7, 0), (.6, 3.4)]); L(ax, (.6, 0), (.6, 3.4), col=RED, ls='--'); rmark(ax, .6, 0, .16); note(ax, .85, -.3, 'b = 10 m', 12, BLUE); txt(ax, 1.35, 2.2, '2b = 20 m', 12, RED); note(ax, .85, -.8, 'b² = 100', 13, RED); sv(fig, ax, '130_sol')
fig, ax = new(5.4, 3.2)
for x in (0, 3.6): poly(ax, [(x, 0), (x + 3, 0), (x + 1.5, 2.5)]); L(ax, (x + 1.5, 0), (x + 1.5, 2.5), col=RED, ls='--'); note(ax, x + 1.5, -.3, '6 m', 12, BLUE); txt(ax, x + 1.58, .8, '5 m', 12, RED)
note(ax, 3.3, -.85, '30 m² + 10% = 33 m²  →  ₹6600', 13, RED); sv(fig, ax, '131_sol')
fig, ax = new(3, 3.2); sq(ax, 0, 0, 2, 2, 1.6, fc=FILL); note(ax, 1, -.25, '6.25 cm', 12, BLUE); note(ax, 1, 1, '25 ÷ 4', 14, RED); sv(fig, ax, '132_sol')
def rhomb(out, a, b, la, lb, tx, k):
    fig, ax = new(4.6, 3.6); a, b = a * k / 2, b * k / 2; poly(ax, [(-a, 0), (0, b), (a, 0), (0, -b)]); L(ax, (-a, 0), (a, 0), col=BLUE, ls='--'); L(ax, (0, b), (0, -b), col=RED, ls='--'); rmark(ax, 0, 0, .16); note(ax, -a / 2, .2, la, 12, BLUE); txt(ax, .08, -b / 2, lb, 12, RED); note(ax, 0, -b - .35, tx, 13, RED); sv(fig, ax, out)
rhomb('133_sol', 16, 12, '16 cm', '12 cm', '½ × 12 × 16 = 96 ' + C2, .25); rhomb('134_sol', 24, 20, 'd₂ = 24 cm', '20 cm', '½ × 20 × d₂ = 240', .17)
fig, ax = new(3.8, 4); cyl(ax, 0, 1.3, 2.6, '', 'h', inner=.65); note(ax, 0, 3.2, 'R = 2 cm, r = 1 cm', 12, BLUE); note(ax, 0, -.75, '3π × h = 75π  →  h = 25 cm', 13, RED); sv(fig, ax, '135_sol')
fig, ax = new(4, 3.2); L(ax, (3, 0), (0, 0), (0, 2.8)); L(ax, (0, 0), cp(66.25, 2.9), col=BLUE); rmark(ax, 0, 0, .18); angle(ax, (0, 0), .9, 0, 66.25, 'x', 1.35); angle(ax, (0, 0), 1.5, 66.25, 90, ''); txt(ax, -.15, 1.75, '90° − x', 13, BLUE, 'right'); note(ax, 1.4, -.45, 'x = 3(90° − x) − 5°', 13, RED); sv(fig, ax, '139_sol')
fig, ax = new(3.8, 3.6); cyl(ax, 0, 1.5, 2.1, '7 cm', '10 cm'); note(ax, 0, -.8, '154 × 10 = 1540 ' + C3 + ' = 1.54 L', 12, RED); sv(fig, ax, '141_sol')
fig, ax = new(4.8, 3.6); dx, dy = cub(ax, 3.6, 2.1, 2.7, '10 cm', '6 cm', '8 cm'); note(ax, 2.2, 2.7 + dy + .45, '2(60 + 48 + 80) = 376 ' + C2, 13, RED); sv(fig, ax, '142_sol')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1.4, FILL); L(ax, (-1.4, 0), (1.4, 0), col=RED, lw=2); ax.plot(0, 0, 'ko', ms=4); note(ax, 0, .22, '3 + 3 = 6 cm', 13, RED); L(ax, (-1.1, -.866), (1.1, -.866), col=BLUE, ls='--'); note(ax, 0, -.66, 'shorter', 11, BLUE); sv(fig, ax, '144_sol')
fig, ax = new(4.2, 3); hemi(ax, 0, 1.6, '10 cm'); note(ax, 0, -1.05, '2πr²', 14, BLUE); note(ax, -.75, .02, 'πr²', 13, RED); note(ax, 0, -2, '3πr² = 3 × 314 = 942 ' + C2, 13, RED); sv(fig, ax, '145_sol')
fig, ax = new(4, 4); pyr(ax, 2.6, 3.2, '14 cm', '17 cm', 'h'); note(ax, 1.8, -.8, 'h² = 17² − 7² = 240', 13, RED); sv(fig, ax, '146_sol')
fig, ax = new(3.4, 4.2); cone_(ax, 0, .9, 3.4, '7 cm', 'h'); note(ax, 0, -1, '⅓ × 154 × h = 9856  →  h = 192 cm', 11, RED); sv(fig, ax, '147_sol')
fig, ax = new(3.6, 3.8); k = .13; circ(ax, (0, 0), 12.5 * k, FILL); circ(ax, (0, 0), 7.5 * k, 'white'); L(ax, (-10 * k, -7.5 * k), (10 * k, -7.5 * k), col=RED, lw=2); L(ax, (0, 0), (0, -7.5 * k), col=BLUE); L(ax, (0, 0), (10 * k, -7.5 * k), col=BLUE); rmark(ax, 0, -7.5 * k, .13); txt(ax, -.08, -.45, '7.5', 12, BLUE, 'right'); note(ax, .42, -.6, '12.5', 11, BLUE); note(ax, .6, -1.15, '10', 12, RED); note(ax, 0, -1.9, 'chord = 2 × 10 = 20 cm', 13, RED); sv(fig, ax, '149_sol')
fig, ax = new(4.6, 3); A = (0, 0); d = lambda p, a, r: (p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a)))
B = (4, 0); s = 4 / math.sin(math.radians(100)); q = d(A, 20, s * math.sin(math.radians(60))); poly(ax, [A, B, q]); angle(ax, A, .9, 0, 20, '20°', 1.35); angle(ax, B, .35, 120, 180, '60°', 1.9); note(ax, q[0] - .3, q[1] - .42, '100°', 11, RED); L(ax, A, (-1, 0), ls='--', col=BLUE); angle(ax, A, .4, 20, 180, '160° = 4x', 1.9, 12, BLUE); note(ax, 1.6, -.4, '9x = 360°  →  x = 40°', 13, RED); sv(fig, ax, '150_sol')
