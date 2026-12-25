# Figures of set06 (11 Dec 2025 Shift 2): everything is redrawn, no pictures of the PDF are needed.  python3 set06/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig2 import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n))
C2, C3 = 'cm²', 'cm³'
# ---- Q7 three letters on a diagonal
fig, ax = new(7.6, 1.8)
for i, s in enumerate(('PSV', 'BEH', 'YUR', 'JMP', 'TWZ')):
    x = 1.2 * i; sq(ax, x, 0, 1.1, 1.1, 1.6); [note(ax, x + a, b, t, 15) for t, a, b in zip(s, (.22, .55, .88), (.88, .55, .22))]
sv(fig, ax, '7_stem')
for i, s in enumerate(('PSV', 'TWZ', 'YUR', 'JMP')): fig, ax = new(1.9, 1.9); sq(ax, 0, 0, 1.1, 1.1, 1.8); [note(ax, a, b, t, 17) for t, a, b in zip(s, (.22, .55, .88), (.88, .55, .22))]; sv(fig, ax, f'7_opt{i + 1}')
# ---- Q8 big figure with small copies
def star(ax, x, y, r, q=.36, lw=1.8): P = [(x + (r if k % 2 == 0 else r * q) * math.cos(math.radians(45 * k)), y + (r if k % 2 == 0 else r * q) * math.sin(math.radians(45 * k))) for k in range(9)]; L(ax, *P, lw=lw)
def reg(ax, x, y, r, n, a0=90, lw=1.8): L(ax, *[(x + r * math.cos(math.radians(a0 + 360 * k / n)), y + r * math.sin(math.radians(a0 + 360 * k / n))) for k in range(n + 1)], lw=lw)
fig, ax = new(2.4, 2.2); reg(ax, 0, 0, 1, 3, lw=2.2); [reg(ax, .56 * math.cos(math.radians(a)), .56 * math.sin(math.radians(a)), .17, 3) for a in (90, 210, 330)]; sv(fig, ax, '8_opt1')
fig, ax = new(2.4, 2.4); reg(ax, 0, 0, 1, 6, lw=2.2); [reg(ax, .62 * math.cos(math.radians(a)), .62 * math.sin(math.radians(a)), .16, 6) for a in range(30, 390, 60)]; sv(fig, ax, '8_opt2')
fig, ax = new(2.4, 2.4); star(ax, 0, 0, 1.15, .42, 2.2); [star(ax, .52 * math.cos(math.radians(a)), .52 * math.sin(math.radians(a)), .16, .36, 1.4) for a in (0, 90, 180, 270)]; sv(fig, ax, '8_opt3')
fig, ax = new(2.6, 1.9); sq(ax, 0, 0, 2, 1.3, 2.2); [sq(ax, x, y, .42, .26, 1.8) for x in (.16, 1.42) for y in (.14, .9)]; sv(fig, ax, '8_opt4')
# ---- Q20 sides and dots
def dots(ax, P, r=.075): [ax.add_patch(Circle(p, r, fc='black')) for p in P]
def house(ax, lw=2): L(ax, (0, 0), (1.1, 0), (1.1, .75), (.55, 1.25), (0, .75), (0, 0), lw=lw)
fig, ax = new(7.4, 1.9)
L(ax, (.62, 1), (0, 0), (1.1, 0), lw=2); dots(ax, [(.6, .32)])
L(ax, (1.8, 0), (2.9, 0), (2.35, 1.05), (1.8, 0), lw=2); dots(ax, [(2.16, .26), (2.54, .26)])
sq(ax, 3.6, 0, 1, 1, 2); dots(ax, [(3.88, .3), (4.32, .3), (4.1, .7)]); note(ax, 5.7, .5, '?', 32); sv(fig, ax, '20_stem')
fig, ax = new(2, 2.1); house(ax); dots(ax, [(a, b) for a in (.33, .77) for b in (.25, .66)]); sv(fig, ax, '20_opt1')
fig, ax = new(2.3, 1.7); sq(ax, 0, 0, 1.5, .95, 2); dots(ax, [(a, b) for a in (.45, 1.05) for b in (.27, .68)]); sv(fig, ax, '20_opt2')
fig, ax = new(2.3, 1.7); sq(ax, 0, 0, 1.5, .95, 2); dots(ax, [(.75 + .42 * math.cos(math.radians(90 + 72 * k)), .45 + .3 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]); sv(fig, ax, '20_opt3')
fig, ax = new(2, 2.1); house(ax); dots(ax, [(a, .42) for a in (.25, .55, .85)]); sv(fig, ax, '20_opt4')
# ---- Q21 upper half
def q21(ax, x, y, k, lw=1.8):
    if k == 'circle': circ(ax, (x, y), .34, lw=lw)
    if k == 'half': L(ax, *arcp(x, y, .34, .34, 0, 180), (x + .34, y), lw=lw)
    if k in (4, 2, 5): [sq(ax, x + .24 * (i - k / 2), y - .12, .24, .24, lw) for i in range(k)]
    if k == 'comb': L(ax, (x - .48, y + .12), (x + .48, y + .12), lw=lw); [L(ax, (x - .48 + .24 * i, y + .12), (x - .48 + .24 * i, y), lw=lw) for i in range(5)]
    if k == 'vcomb': L(ax, (x - .06, y - .48), (x - .06, y + .48), lw=lw); [L(ax, (x - .06, y - .48 + .24 * i), (x + .06, y - .48 + .24 * i), lw=lw) for i in range(5)]
    if k == '?': note(ax, x, y, '?', 30)
fig, ax = new(7.8, 2)
for i, k in enumerate(('circle', 'half', 4, '?')): sq(ax, 1.8 * i, 0, 1.3, 1.1, 1.3); q21(ax, 1.8 * i + .65, .55, k); note(ax, 1.8 * i + .65, -.2, str(i + 1), 13)
for x, t in ((1.55, ':'), (3.35, '::'), (5.15, ':')): note(ax, x, .55, t, 22)
sv(fig, ax, '21_stem')
for i, k in enumerate(('comb', 2, 'vcomb', 5)): fig, ax = new(2.1, 1.9); sq(ax, 0, 0, 1.4, 1.2, 1.4); q21(ax, .7, .6, k, 2); sv(fig, ax, f'21_opt{i + 1}')
# ---- Q23 rings and a dot
def q23(ax, x, dot, white):
    sq(ax, x, 0, 1.2, 1.1, 1.6); c = (x + .6, .5); g = [(.36, 'black'), (.27, 'white'), (.18, 'black'), (.09, 'white')] if white else [(.36, 'white'), (.27, 'black'), (.18, 'white'), (.09, 'black')]
    [ax.add_patch(Circle(c, r, fc=f, ec='black', lw=1.4)) for r, f in g]; ax.add_patch(Circle((x + (.13 if dot == 'l' else 1.07), .97), .07, fc='black'))
fig, ax = new(7.4, 1.8); [q23(ax, 1.4 * i, *q) for i, q in enumerate((('l', 0), ('r', 1), ('l', 0)))]; sq(ax, 4.2, 0, 1.2, 1.1, 1.6); note(ax, 4.8, .55, '?', 32); sv(fig, ax, '23_stem')
for i, q in enumerate((('l', 1), ('r', 0), ('l', 0), ('r', 1))): fig, ax = new(2.1, 1.9); q23(ax, 0, *q); sv(fig, ax, f'23_opt{i + 1}')
# ---- solution figures
fig, ax = new(5.2, 3.2); dx, dy = cub(ax, 4.4, 2.2, 2.2, '6 + 6 = 12 cm', '6 cm', '6 cm'); L(ax, (2.2, 0), (2.2, 2.2), (2.2 + dx, 2.2 + dy), col=RED, ls='--'); note(ax, 2.8, 2.2 + dy + .4, '10 faces × 36 = 360 ' + C2, 13, RED); sv(fig, ax, '104_sol')
fig, ax = new(5, 3); ball(ax, 0, 0, 1.6); ball(ax, 3.6, -.4, 1.2); note(ax, .1, .75, 'r = 4', 13, BLUE); note(ax, 3.65, .2, 'r = 3', 13, BLUE); note(ax, 1.7, -2.1, 'areas  4² : 3² = 16 : 9', 13, RED); sv(fig, ax, '105_sol')
fig, ax = new(5.2, 3.6); cyl(ax, 0, 1.2, 2.4, 'R', '2R'); hemi(ax, 3.7, 1.2, '', False); note(ax, 4.3, .5, 'R', 12, BLUE); note(ax, 0, -.7, '2πR³', 13, BLUE); note(ax, 3.7, -.75, '⅔πR³', 13, BLUE); note(ax, 1.9, -1.6, '2 : ⅔ = 3 : 1', 13, RED); sv(fig, ax, '106_sol')
fig, ax = new(4.8, 3.2); dx, dy = cub(ax, 4, 2.4, 1.9, '5x = 10 cm', '4x = 8 cm', '3x = 6 cm'); note(ax, 2.5, 1.9 + dy + .4, '60x³ = 480  →  x = 2', 13, RED); sv(fig, ax, '107_sol')
fig, ax = new(5, 3.6); dx, dy = cub(ax, 4.5, 3.6, 3, '15 cm', '12 cm', '10 cm')
for i in range(1, 15): L(ax, (.3 * i, 0), (.3 * i, 3), (.3 * i + dx, 3 + dy), lw=.4, col=BLUE)
for j in range(1, 10): L(ax, (0, .3 * j), (4.5, .3 * j), (4.5 + dx, .3 * j + dy), lw=.4, col=BLUE)
for k in range(1, 12): L(ax, (dx * k / 12, 3 + dy * k / 12), (4.5 + dx * k / 12, 3 + dy * k / 12), (4.5 + dx * k / 12, dy * k / 12), lw=.4, col=BLUE)
note(ax, 3.2, 3 + dy + .4, '15 × 12 × 10 = 1800 cubes', 13, RED); sv(fig, ax, '108_sol')
fig, ax = new(3.9, 3.8); frustum(ax, 2, 4.2, 2 / 3); note(ax, 0, 2.3, '8', 15); note(ax, 0, .8, '19', 14); dim(ax, 2.4, 0, 2.4, 1.4, '10 cm', (.65, 0)); dim(ax, 2.4, 1.4, 2.4, 4.2, '20 cm', (.65, 0)); note(ax, 0, -1, '(20/30)³ = 8/27 ≈ 29.6%', 12, RED); sv(fig, ax, '109_sol')
fig, ax = new(4, 3.8); pyr(ax, 2.6, 3.2, '6 cm', '', '8 cm'); note(ax, 1.8, -.8, '⅓ × 36 × 8 = 96 ' + C3, 12, RED); sv(fig, ax, '113_sol')
fig, ax = new(3.6, 3.8); ngon(ax, 8, 1.6, True); note(ax, 0, -1.95, '8 × 5 ÷ 2 = 20 diagonals', 13, RED); sv(fig, ax, '115_sol')
fig, ax = new(5.2, 4)
for x, h, t in ((0, 2, 'h'), (3.4, 3, '1.5h')):
    B = [(x, 0), (x + 1.7, 0), (x + 2.3, .5), (x + .6, .5)]; A = (x + 1.15, h + .25); poly(ax, B); poly(ax, [B[0], B[1], A]); poly(ax, [B[1], B[2], A], '#c7d9f1'); L(ax, A, (x + 1.15, .25), col=BLUE, ls='--'); note(ax, x + .85, -.3, '9 cm', 11, BLUE); txt(ax, x + 1.05, .8, t, 13, RED, 'right')
note(ax, 2.8, -.85, 'same base, height 1.5 times  →  volume +50%', 12, RED); sv(fig, ax, '116_sol')
fig, ax = new(3.4, 3.6); ax.add_patch(Circle((0, 0), 1.6, fc=FILL, ec='black', lw=1.5)); ax.add_patch(Wedge((0, 0), 1.6, 0, 90, fc=GOLD, ec='black', lw=1.5)); L(ax, (-1.6, 0), (1.6, 0)); L(ax, (0, -1.6), (0, 1.6)); note(ax, .8, -.2, '10 cm', 11, BLUE); note(ax, .62, .7, '25π', 14, RED); [note(ax, x, y, '25π', 13) for x, y in ((-.7, .7), (-.7, -.7), (.7, -.8))]; note(ax, 0, -2, '100π ÷ 4 = 25π ' + C2, 13, RED); sv(fig, ax, '119_sol')
fig, ax = new(5.4, 3.2); circ(ax, (0, 0), 1.3, lw=2.2); L(ax, (0, 0), (1.3, 0), col=BLUE); note(ax, .62, .2, '21 cm', 12, BLUE); arrow(ax, 1.7, 0, 2.7, 0); sq(ax, 3.1, -1.02, 2.04, 2.04, 2.2); note(ax, 4.12, -1.3, '33 cm', 12, BLUE); note(ax, 4.12, 0, '4a = 132', 12); note(ax, 2, -1.95, 'same wire: 2 × 22/7 × 21 = 132 cm', 12, RED); sv(fig, ax, '120_sol')
fig, ax = new(3.6, 3.7); ax.add_patch(Rectangle((0, 1.8), .6, .6, fc=GOLD, ec='none')); [L(ax, (0, .6 * i), (2.4, .6 * i), lw=1.4) for i in range(5)]; [L(ax, (.6 * i, 0), (.6 * i, 2.4), lw=1.4) for i in range(5)]; note(ax, .3, 2.55, '6 cm', 11, BLUE); note(ax, 1.2, -.2, '4 × 6 = 24 cm', 12, BLUE); note(ax, 1.2, -.5, '24² = 576 ' + C2, 13, RED); sv(fig, ax, '122_sol')
def trap(ax, a, b, h, s=.5, x=0, y=0, fc=FILL, up=None): up = (a - b) / 2 if up is None else up; P = [(x, y), (x + a, y), (x + up + b, y + h), (x + up, y + h)]; poly(ax, P, fc); return P
fig, ax = new(4.4, 2.8); trap(ax, 3.6, 2.4, 1.8); L(ax, (.6, 0), (.6, 1.8), col=BLUE, ls='--'); rmark(ax, .6, 0, .15); txt(ax, .7, .95, '6 cm', 12, BLUE); note(ax, 1.8, -.25, '12 cm', 12, BLUE); note(ax, 1.8, 2.02, '8 cm', 12, BLUE); note(ax, 2.2, .5, '½ × 20 × 6 = 60', 12, RED); sv(fig, ax, '123_sol')
fig, ax = new(4, 4.6); poly(ax, box(.6, 3, 0, 3), '#e3f1de'); P = [(.6, 3), (3, 3), (3.6, 4.8), (0, 4.8)]; poly(ax, P); L(ax, (.6, 3), (.6, 4.8), col=BLUE, ls='--'); txt(ax, .7, 3.9, '6 cm', 12, BLUE); note(ax, 1.8, 5.02, '12 cm', 12, BLUE); note(ax, 1.8, -.25, '8 cm', 12, BLUE); txt(ax, 3.12, 1.5, '10 cm', 12, BLUE); note(ax, 2.3, 3.9, '60', 15, RED); note(ax, 1.8, 1.5, '80', 15, RED); note(ax, 1.8, -.7, '60 + 80 = 140 ' + C2, 13, RED); sv(fig, ax, '124_sol')
fig, ax = new(3.6, 3.7); sq(ax, 0, 0, 2.5, 2.5, 1.8, fc=GOLD); sq(ax, 0, 0, 2, 2, 1.8, fc=FILL); note(ax, 1, 1, '20² = 400', 13); note(ax, 1, -.2, '20 m', 12, BLUE); note(ax, 2.25, -.2, '+5', 12, RED); txt(ax, 2.6, 1.25, '25 m', 12, BLUE); note(ax, 1.2, -.58, '25² = 625 m²', 13, RED); sv(fig, ax, '125_sol')
compl(F('130_sol'), 55, '55°', '35°')
compl(F('132_sol'), 72, '72°', '18°')
fig, ax = new(4, 4); a = 2.8; dx, dy = a * .4, a * .3; D = lambda x, z, y: (x + z * dx, y + z * dy)
for p, q in (((0, 0, 0), (0, 1, 0)), ((0, 1, 0), (a, 1, 0)), ((0, 1, 0), (0, 1, a))): L(ax, D(*p), D(*q), ls='--', lw=1)
cx = a / 2 + dx / 2; r = a / 2; ax.add_patch(Rectangle((cx - r, dy / 2), 2 * r, a, fc=GOLD, ec='none', alpha=.7)); [ax.add_patch(Ellipse((cx, dy / 2 + y), 2 * r, dy * .95, fc=c, ec='black', lw=1.2)) for y, c in ((0, GOLD), (a, '#fbefc8'))]; [L(ax, (cx + s, dy / 2), (cx + s, dy / 2 + a), lw=1.2) for s in (-r, r)]
L(ax, (0, 0), (a, 0), (a, a), (0, a), (0, 0), lw=1.6); L(ax, (0, a), D(0, 1, a), D(a, 1, a), (a, a), lw=1.6); L(ax, (a, 0), D(a, 1, 0), D(a, 1, a), lw=1.6)
note(ax, a / 2, -.25, '10 cm', 12, BLUE); note(ax, 2, -.7, '785 / 1000 = 78.5%', 13, RED); sv(fig, ax, '134_sol')
fig, ax = new(3.8, 3.6); cyl(ax, 0, 1.4, 1.4, '', 'r'); ax.add_patch(Wedge((0, 1.4), 1.4, 0, 180, fc=GOLD, ec='none')); L(ax, *arcp(0, 1.4, 1.4, 1.4, 0, 180), lw=1.3); L(ax, *arcp(0, 1.4, 1.4, .36, 180, 360), lw=1.2); L(ax, *arcp(0, 1.4, 1.4, .36, 0, 180), lw=.9, ls='--'); L(ax, (0, 1.4), (1.4, 1.4), col=BLUE); note(ax, .7, 1.57, 'r', 13, BLUE); note(ax, 0, 2.2, '2 parts', 13, RED); note(ax, 0, .45, '3 parts', 13); note(ax, 0, -.75, '⅔ : (⅔ + 1) = 2 : 5', 13, RED); sv(fig, ax, '135_sol')
def prism(ax, B, d, fc=FILL):                                          # base B in front, length along d
    Q = [(x + d[0], y + d[1]) for x, y in B]; n = len(B)
    for i in range(n): L(ax, B[i], Q[i], ls='--', lw=.9)
    L(ax, *Q, Q[0], ls='--', lw=.9); return Q
fig, ax = new(4.4, 3.6); B = [(0, 0), (2.4, 0), (1.2, 1.2 * s3)]; d = (1.9, .55); Q = prism(ax, B, d); poly(ax, [B[1], Q[1], Q[2], B[2]], '#c7d9f1'); poly(ax, B); note(ax, 1.2, -.25, '8 cm', 12, BLUE); txt(ax, .42, 1.15, '8 cm', 12, BLUE, 'right'); txt(ax, 3.45, .1, '10 cm', 12, BLUE); note(ax, 1.2, .6, '16√3', 13); note(ax, 1.9, -.75, '16√3 × 10 = 160√3 ' + C3, 13, RED); sv(fig, ax, '136_sol')
fig, ax = new(5, 3.4); B = [(0, 0), (2.5, 0), (2, 1.1), (.5, 1.1)]; d = (2.6, .8); Q = [(x + d[0], y + d[1]) for x, y in B]; poly(ax, [B[1], Q[1], Q[2], B[2]], '#c7d9f1'); poly(ax, [B[3], B[2], Q[2], Q[3]], '#eef4fc'); poly(ax, B); L(ax, (.5, 0), (.5, 1.1), col=BLUE, ls='--'); txt(ax, .58, .84, '4 cm', 11, BLUE); note(ax, 1.25, -.22, '10 cm', 12, BLUE); note(ax, .55, 1.42, '6 cm', 12, BLUE); txt(ax, 3.95, .25, '20 cm', 12, BLUE); note(ax, 1.4, .33, '32 ' + C2, 12); note(ax, 2.4, -.7, '32 × 20 = 640 ' + C3, 13, RED); sv(fig, ax, '137_sol')
fig, ax = new(3.7, 3.9); r = 1.6; circ(ax, (0, 0), r, lw=1.4); V = [cp(t, r) for t in (100, 205, 335)]; poly(ax, V); [L(ax, (0, 0), v, col=RED, ls='--') for v in V]; dots(ax, [(0, 0)], .05); [note(ax, *cp(t, r + .2), k, 13) for t, k in zip((100, 205, 335), 'ABC')]; txt(ax, .1, .15, 'O', 12); note(ax, .06, .85, 'R', 13, RED); note(ax, 0, -2, 'OA = OB = OC = R = 7 cm', 12, RED); sv(fig, ax, '138_sol')
fig, ax = new(4.4, 3.4); R, q = 2, 1.5; e = .24; ax.add_patch(Wedge((0, 0), R, 180, 360, fc=FILL, ec='none')); L(ax, *arcp(0, 0, R, R, 180, 360), lw=1.5); ax.add_patch(Ellipse((0, 0), 2 * R, 2 * R * e, fc=GOLD, ec='black', lw=1.4)); ax.add_patch(Ellipse((0, 0), 2 * q, 2 * q * e, fc='white', ec='black', lw=1.3)); L(ax, *arcp(0, 0, q, q, 180, 360), lw=1, ls='--'); L(ax, (0, 0), (q, 0), col=BLUE); note(ax, .8, .16, '7', 12, BLUE); L(ax, (0, 0), (-R, 0), col=RED); note(ax, -.9, .16, '8', 12, RED)
note(ax, 0, .85, 'ring: 64π − 49π = 15π', 12); note(ax, 0, -2.35, 'outer 128π + inner 98π + ring 15π = 241π', 11, RED); sv(fig, ax, '139_sol')
fig, ax = new(4.4, 3.8); cone_(ax, 0, 1.8, 2.7, 'r = 35 cm', ''); txt(ax, -.1, 1.1, '12 cm', 12, BLUE, 'right'); note(ax, 0, -1.3, '⅓ × 22/7 × 35² × 12 = 15400 ' + C3, 12, RED); sv(fig, ax, '140_sol')
fig, ax = new(4.6, 3.2); k = .16; A = (9 * k, 12 * k); poly(ax, [(0, 0), (25 * k, 0), A]); L(ax, A, (A[0], 0), col=RED, lw=1.6); rmark(ax, A[0], 0, .16); u = (-.6, -.8); v = (.8, -.6); s = .17; L(ax, (A[0] + s * u[0], A[1] + s * u[1]), (A[0] + s * (u[0] + v[0]), A[1] + s * (u[1] + v[1])), (A[0] + s * v[0], A[1] + s * v[1])); [note(ax, x, y, t, 13) for x, y, t in ((-.12, -.15, 'B'), (4.12, -.15, 'C'), (A[0], A[1] + .18, 'A'), (A[0], -.18, 'D'))]
txt(ax, .55, 1.12, '15 cm', 12, BLUE, 'right'); txt(ax, 2.85, 1.12, '20 cm', 12, BLUE); txt(ax, A[0] + .08, .75, '12 cm', 12, RED); note(ax, 2.9, -.2, '25 cm', 12, BLUE); note(ax, 2, -.65, 'AD = 15 × 20 ÷ 25', 12, RED); sv(fig, ax, '145_sol')
fig, ax = new(3.7, 3.8); r = 1.7; circ(ax, (0, 0), r, lw=1.6); A, B, C = (cp(t, r) for t in (90, 140, 40)); [L(ax, A, x, col=BLUE, lw=2.2) for x in (B, C)]; [L(ax, (0, 0), x, lw=1.2) for x in (A, B, C)]; angle(ax, (0, 0), .5, 90, 140, '50°', 1.6); angle(ax, (0, 0), .5, 40, 90, '50°', 1.6, col=RED); [note(ax, *cp(t, r + .2), k, 13) for t, k in ((90, 'A'), (140, 'B'), (40, 'C'))]; note(ax, 0, -.2, 'O', 12); note(ax, 0, -.9, 'AB = AC', 12, BLUE); sv(fig, ax, '147_sol')
fig, ax = new(4.4, 3.8); r = 1.5; q = r / math.sin(math.radians(60)); O, Pp = (0, 0), (q, 0); A, B = cp(30, r), cp(-30, r); circ(ax, O, r, lw=1.6)
for X in (A, B): L(ax, Pp, (Pp[0] + (X[0] - Pp[0]) * 1.75, X[1] * 1.75), lw=1.7); L(ax, O, X, col=BLUE, lw=1.5)
L(ax, O, Pp, col=RED, lw=1.6); note(ax, .55, .55, '10 cm', 11, BLUE); [note(ax, x, y, t, 13) for x, y, t in ((-.18, 0, 'O'), (q + .2, 0, 'P'), (A[0] + .22, A[1] + .1, 'A'), (B[0] + .22, B[1] - .1, 'B'))]
c, s = math.cos(math.radians(30)), math.sin(math.radians(30)); w = .15; L(ax, (A[0] - w * c, A[1] - w * s), (A[0] - w * c + w * s, A[1] - w * s - w * c), (A[0] + w * s, A[1] - w * c), lw=1.1)
angle(ax, Pp, .28, 120, 180); note(ax, q + .3, .42, '60°', 11, RED); ax.annotate('', (q - .17, .13), (q + .13, .38), arrowprops=dict(arrowstyle='->', color=RED, lw=.9)); note(ax, .4, -1.95, 'OP = 10 ÷ sin 60° ≈ 11.5 cm', 12, RED); sv(fig, ax, '148_sol')
