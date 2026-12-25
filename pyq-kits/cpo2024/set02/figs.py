# Figures of set02 (27 June 2024 Shift 2): everything is redrawn.  python3 set02/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
C2, C3 = 'cm²', 'cm³'
# ---- directions
path(F('1_sol'), [(0, 0), (12, 0), (12, 5), (-18, 5), (-18, -15), (0, -15)], ['12 km', '5 km', '30 km', '20 km', '18 km'], start='A', end='Q', soff=(-1.8, -1.5), eoff=(1.6, -1.8), back='15 km', boff=(.8, 0, 'left'), sides=[-1, -1, -1, 1, -1])
path(F('25_sol'), [(0, 0), (0, -5), (5, -5), (5, -10), (-5, -10), (-5, 0)], ['5 km', '5 km', '5 km', '10 km', '10 km'], start='A', end='B', soff=(.8, .5), eoff=(-.8, .5), back='5 km', boff=(0, .6, 'center'), sides=[-1, 1, 1, -1, 1])
# ---- Venn diagrams
INX = [(0, 0, 1.3), (-.35, 0, .55), (.4, 0, .55)]
for n, S in ((2, ([(0, 0, 1.3), (-.6, -.05, .38), (.6, -.05, .38)], [(0, 0, 1), (-.07, 0, .62), (1.75, .05, 1)], VCH(), [(0, 0, 1), (1.25, 0, 1), (3.7, 0, 1)])), (5, (INX, [(0, 0, 1), (-.25, 0, .55), (2, 0, .55)], VCH(), VALL()))): [venn(F(f'{n}_opt{i + 1}'), *c) for i, c in enumerate(S)]
# ---- dice
dice(F('12_stem'), (9, 5, 7), (10, 8, 9)); dice(F('44_stem'), (8, 24, 20), (24, 4, 12))
# ---- mirror images with letters
M = lambda t, **k: [(c, *k.get(c, (-1, 1))) for c in t]; N, U = (1, 1), (-1, -1)
def Z(t, d): return [(c, *d.get(c, (-1, 1))) for c in t]                         # d may have digits as keys
mirror(F, 13, 'Rp37aw', [Z('wa73pR', {}), Z('wa37pR', {'3': N, '7': N}), Z('wa37pR', {'w': U, 'a': U, '3': N, '7': U, 'p': U, 'R': U}), Z('wa73pR', {'w': U, 'a': U, 'R': N})])
mirror(F, 17, '7GJ3de', [Z('ed3JG7', {'3': N}), Z('ed3JG7', {'e': U}), Z('ed3JG7', {'d': N}), Z('ed3JG7', {})])
mirror(F, 31, 'Jawpe3s', [Z('s3epwaJ', {'s': N, '3': N, 'e': U, 'p': U, 'a': U, 'J': (-1, -1)}), Z('s3epwaJ', {}), Z('s3epwaJ', {'3': N, 'w': U}), Z('s3peawJ', {'p': N, 'e': N, 'a': N})])
# ---- Q15 triangle and cylinder (picture coordinates)
cy = lambda xl, r, yt, yb, xr, rr: [arcl(xl, (yt + yb) / 2, r, (yb - yt) / 2), elp(xr, (yt + yb) / 2, rr, (yb - yt) / 2), [(xl, yt), (xr, yt)], [(xl, yb), (xr, yb)]]
X = [[(94, 213), (202, 65), (310, 213), (94, 213)]] + cy(172, 20, 110, 213, 400, 43)
fig, ax = pic((3.2, 1.9), X, lw=1.7); note(ax, 2.7, -2.5, 'X', 17); sv(fig, ax, '15_stem')
sv(*pic((3.6, 1.7), [arcl(222, 367, 33, 64), arcl(280, 367, 41, 64), elp(394, 367, 26, 64), elp(500, 367, 54, 64), [(222, 303), (500, 303)], [(222, 431), (612, 431)], [(352, 431), (484, 303), (612, 431)]], lw=1.7), '15_opt1')
k = 1.9; sv(*pic((3.3, 1.8), [[(x * k, y * k) for x, y in q] for q in ([(102, 995), (121, 933), (197, 933), (179, 995)], arcl(155, 968, 18, 27), elp(232, 968, 22, 27), [(155, 941), (232, 941)], [(102, 995), (275, 995)], [(184, 995), (229, 918), (275, 995)])], lw=1.7), '15_opt2')
sv(*pic((3.8, 1.7), [[(x * k, y * k) for x, y in q] for q in ([(108, 1094), (124, 1018), (187, 1018), (172, 1094)], [(99, 1094), (146, 1018), (192, 1094)], arcl(170, 1067, 17, 27), elp(234, 1067, 18, 27), arcl(238, 1067, 9, 27), elp(313, 1067, 17, 27), [(170, 1040), (313, 1040)], [(99, 1094), (313, 1094)])], lw=1.7), '15_opt3')
sv(*pic((3.2, 1.7), X + [RR(94, 65, 310, 213)], lw=1.7), '15_opt4')
# ---- Q20 robot
def robot(ax, left, right, arm, legs, s=1, x0=0):
    P = lambda x, y: (x0 + (x if s > 0 else 242 - x) / 100, -y / 100)
    sq(ax, x0, -2.42, 2.42, 2.42, 1.7); circ(ax, P(118, 74), .2, lw=1.6)
    for k, a, b in ((left, (110, 55), (97, 34)), (right, (126, 55), (143, 34))):
        L(ax, P(*a), P(*b), lw=1.6); c = P(b[0], b[1] - 2); ax.add_patch(Circle(c, .1, color='black') if k == 'o' else Polygon([(c[0] - .14, c[1] - .08), (c[0] + .14, c[1] - .08), (c[0], c[1] + .14)], color='black'))
    L(ax, P(86, 95), P(150, 95), P(150, 165), P(86, 165), P(86, 95), lw=1.7); L(ax, P(86, 132), P(63, 132), lw=1.6); L(ax, P(63, 119), P(63, 146), lw=1.6)
    if arm == 'down': L(ax, P(150, 128), P(182, 149), lw=1.6); L(ax, P(175, 159), P(188, 141), lw=1.6)
    else: L(ax, P(150, 132), P(182, 113), lw=1.6); L(ax, P(176, 103), P(189, 122), lw=1.6)
    if legs == 'out': L(ax, P(106, 165), P(106, 216), P(90, 216), lw=1.6); L(ax, P(126, 165), P(126, 216), P(142, 216), lw=1.6)
    else: L(ax, P(101, 165), P(101, 214), P(116, 214), lw=1.6); L(ax, P(136, 165), P(136, 214), P(120, 214), lw=1.6)
fig, ax = new(3.6, 3.2); robot(ax, 'o', 't', 'down', 'out'); L(ax, (2.8, .3), (2.8, -2.7), lw=2); [L(ax, (2.8, .05 - .28 * i), (3.12, -.2 - .28 * i), lw=1.2) for i in range(10)]; note(ax, 2.85, .55, 'M', 15); note(ax, 2.8, -2.95, 'N', 15); sv(fig, ax, '20_stem')
for i, a in enumerate((('o', 't', 'down', 'out', -1), ('t', 't', 'up', 'in', 1), ('t', 'o', 'down', 'out', 1), ('t', 'o', 'up', 'in', 1))): fig, ax = new(2.2, 2.2); robot(ax, *a); sv(fig, ax, f'20_opt{i + 1}')
# ---- Q22 small shape and large shape
def sh(ax, k, x, y, w, h):
    if k == 'tri': L(ax, (x - w, y - h), (x + w, y - h), (x, y + h), (x - w, y - h), lw=1.8)
    if k == 'rect': sq(ax, x - w, y - h, 2 * w, 2 * h, 1.8)
    if k == 'circ': circ(ax, (x, y), h, lw=1.8)
    if k == 'hex': L(ax, (x, y + h), (x + w, y + .55 * h), (x + w, y - .55 * h), (x, y - h), (x - w, y - .55 * h), (x - w, y + .55 * h), (x, y + h), lw=1.8)
    if k == 'dia': L(ax, (x, y + h), (x + w, y), (x, y - h), (x - w, y), (x, y + h), lw=1.8)
    if k == 'up': ax.add_patch(FancyArrowPatch((x, y - h), (x, y + h), arrowstyle='->', mutation_scale=18, lw=1.8, shrinkA=0, shrinkB=0))
    if k == 'cur': r = [(x + w - .45 * w * math.cos(t), y + h * t / (math.pi / 2)) for t in [math.pi / 2 * i / 12 for i in range(-12, 13)]]; L(ax, *r, *[(2 * x - a, b) for a, b in r[::-1]], r[0], lw=1.8)
SM = dict(tri=(.16, .13), rect=(.08, .16), cur=(.14, .18), hex=(.12, .22), dia=(.2, .2), up=(.1, .22), circ=(.17, .17)); BG = dict(circ=(.33, .33), tri=(.34, .3), rect=(.24, .4), cur=(.32, .43), hex=(.27, .5))
fig, ax = boxed(5)
for i, (a, b) in enumerate((('tri', 'circ'), ('rect', 'tri'), ('cur', 'rect'), ('hex', 'cur'))): sh(ax, a, 1.6 * i + .38, .8, *SM[a]); sh(ax, b, 1.6 * i + 1.1, .8, *BG[b])
note(ax, 7.2, .8, '?', 28); sv(fig, ax, '22_stem')
for i, (a, b) in enumerate((('dia', 0), (0, 'up'), (0, 'circ'), (0, 'tri'))):
    fig, ax = boxed(1, size=(1.9, 1.9)); sh(ax, a, .4, .8, *SM[a]) if a else sh(ax, 'hex', .5, .8, *BG['hex']); sh(ax, b, 1.2, .8, *SM[b]) if b else sh(ax, 'hex', 1.08, .8, *BG['hex']); sv(fig, ax, f'22_opt{i + 1}')
# ---- Q34 corners folded in
fig, ax = new(6, 2); sq(ax, 0, 0, 1.6, 1.6, 1.7); x = 2.1; sq(ax, x, 0, 1.6, 1.6, 1.7); c = .42
for a, b, s, t in ((x, 0, 1, 1), (x + 1.6, 0, -1, 1), (x, 1.6, 1, -1), (x + 1.6, 1.6, -1, -1)):
    L(ax, (a + s * c, b), (a, b + t * c), ls=D, lw=1.3); ax.add_patch(FancyArrowPatch((a + s * .08, b + t * .08), (a + s * .46, b + t * .46), arrowstyle='-|>', mutation_scale=12, lw=1.3, color='black', shrinkA=0, shrinkB=0))
x = 4.2; L(ax, (x + c, 0), (x + 1.6 - c, 0), lw=1.7); L(ax, (x + c, 1.6), (x + 1.6 - c, 1.6), lw=1.7); L(ax, (x, c), (x, 1.6 - c), lw=1.7); L(ax, (x + 1.6, c), (x + 1.6, 1.6 - c), lw=1.7)
for a, b, s, t in ((x, 0, 1, 1), (x + 1.6, 0, -1, 1), (x, 1.6, 1, -1), (x + 1.6, 1.6, -1, -1)): L(ax, (a + s * c, b), (a, b + t * c), ls=D, lw=1.5); circ(ax, (a + s * .38, b + t * .38), .09, lw=1.5)
sv(fig, ax, '34_stem')
for i, H in enumerate((((14, 15), (122, 15), (14, 122), (122, 122), (56, 56), (80, 56), (56, 80), (80, 80)), ((46, 50), (90, 50), (68, 68), (46, 86), (90, 86)), ((15, 15), (15, 41), (121, 15), (121, 41), (15, 95), (15, 121), (121, 95), (121, 121)), ((14, 14), (29, 32), (122, 14), (107, 32), (29, 104), (14, 122), (107, 104), (122, 122)))):
    fig, ax = new(2, 2); sq(ax, 0, 0, 1.36, 1.36, 1.8); [circ(ax, (a / 100, 1.36 - b / 100), .075, lw=1.6) for a, b in H]; sv(fig, ax, f'34_opt{i + 1}')
# ---- Q36, Q40 signs in the corners
PO = dict(tl=(.27, 1.33), tr=(1.33, 1.33), c=(.8, .8), bl=(.27, .27), br=(1.33, .27))
def signs(ax, x, **k):
    for p, t in k.items():
        a, b = x + PO[p][0], PO[p][1]
        if t in ('star4', 'star6'): shape(ax, t, a, b, .17)
        elif t == 'G': glyph(ax, a, b, 'G', .34, -1, 1)
        elif t == 'g': glyph(ax, a, b, 'g', .34)
        else: note(ax, a, b, t, 16)
S = [dict(tl='$', tr='+', c='O', bl='%'), dict(tl='+', c='O', bl='$', br='%'), dict(tr='%', c='O', bl='+', br='$'), dict(tl='%', tr='$', c='O', br='+')]
fig, ax = boxed(5); [signs(ax, 1.6 * i, **s) for i, s in enumerate(S)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '36_stem')
for i, s in enumerate((S[0], dict(tl='$', c='O', bl='%', br='+'), dict(tr='$', c='O', bl='+', br='%'), dict(tl='+', tr='$', c='O', br='%'))): fig, ax = boxed(1, size=(1.9, 1.9)); signs(ax, 0, **s); sv(fig, ax, f'36_opt{i + 1}')
q = lambda a, b, c, d, e: dict(tl=a, tr=b, c=c, bl=d, br=e); a4, a6 = 'star4', 'star6'
fig, ax = boxed(5); [signs(ax, 1.6 * i, **s) for i, s in enumerate((q('G', a6, 'g', '%', a4), q('%', 'g', 'G', a4, a6), q(a4, 'G', '%', a6, 'g'), q(a6, '%', a4, 'g', 'G')))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '40_stem')
for i, s in enumerate((q('%', 'G', 'g', a4, a6), q('g', a4, a6, 'G', '%'), q('G', a4, a6, 'g', '%'), q('g', '%', 'G', a4, a6))): fig, ax = boxed(1, size=(1.9, 1.9)); signs(ax, 0, **s); sv(fig, ax, f'40_opt{i + 1}')
# ---- Q63 naphthalene
fig, ax = new(3.2, 2); h = s3 / 2
for cx in (-h, h):
    P = ng(cx, 0, 6, 1); L(ax, *P, P[0], lw=2); I = ng(cx, 0, 6, .8)
    for j in ((5, 3) if cx < 0 else (5, 1, 3)):
        a, b = I[j], I[(j + 1) % 6]; L(ax, (a[0] * .93 + b[0] * .07, a[1] * .93 + b[1] * .07), (b[0] * .93 + a[0] * .07, b[1] * .93 + a[1] * .07), lw=1.8)
sv(fig, ax, '63_stem')
# ---- data interpretation
tab(F('106_stem'), [['Type / Month', 'Jan', 'Feb', 'Mar', 'April', 'May', 'June'], ['X', 25, 25, 18, 40, 20, 15], ['Y', 25, 27, 50, 45, 30, 20], ['Z', 25, 27, 15, 25, 30, 20], ['T', 25, 26, 25, 0, 30, 35], ['Total', 100, 105, 108, 110, 110, 90]], [1.85] + [.8] * 6)
pie2(F('110_stem'), [('Hockey', 94), ('Cricket', 135), ('Basketball', 40), ('Tennis', 35), ('Football', 42), ('Badminton', 14)], 'Amount of money (in ₹) spent (in degrees) on various\nsports by a school administration in a particular year')
tab(F('122_stem'), [['Factory', '1985', '1986', '1987', '1988', '1989'], ['P', 20, 15, 24, 13, 17], ['Q', 16, 23, 41, 20, 15], ['R', 14, 21, 30, 16, 12], ['S', 25, 17, 15, 12, 22], ['T', 40, 32, 39, 41, 35], ['Total', 115, 108, 149, 102, 101]], [1.1] + [.9] * 5, title='Yearly production (in thousands) of scooters')
fig, ax = new(7.4, 3.2); X4 = [0, .9, 3, 5.1, 7.2]; Y = [0, -.45, -.9, -1.35, -1.78, -2.21, -2.64, -3.07]
for y in (Y[0], *Y[3:]): L(ax, (0, y), (7.2, y), lw=1.1)
L(ax, (3, Y[1]), (7.2, Y[1]), lw=1.1); L(ax, (3, Y[2]), (7.2, Y[2]), lw=1.1); [L(ax, (a, 0 if a != 5.1 else Y[1]), (a, Y[-1]), lw=1.1) for a in X4]
B = dict(ha='center', va='center', fontsize=10, fontweight='bold'); ax.text(.45, -.67, 'State', **B); ax.text(1.95, -.67, 'Percentage of\npopulation below\npoverty line', **B); ax.text(5.1, -.22, 'Proportion of male to female', **B); ax.text(4.05, -.67, 'Below poverty line', **B); ax.text(6.15, -.67, 'Above poverty line', **B); note(ax, 4.05, -1.12, 'Male : Female'); note(ax, 6.15, -1.12, 'Male : Female')
for i, r in enumerate((('A', 36, '5 : 3', '3 : 4'), ('B', 27, '6 : 7', '4 : 7'), ('C', 46, '2 : 3', '3 : 1'), ('D', 32, '1 : 2', '2 : 7'))): [note(ax, (X4[j] + X4[j + 1]) / 2, (Y[i + 3] + Y[i + 4]) / 2, str(t)) for j, t in enumerate(r)]
sv(fig, ax, '132_stem')
tab(F('137_stem'), [['Student', 'English', 'Math', 'Physics', 'Chemistry', 'Information\nTechnology'], ['A', 94, 100, 97, 100, 100], ['B', 87, 93, 85, 96, 95], ['C', 92, 100, 98, 95, 100], ['D', 79, 92, 91, 76, 97], ['E', 77, 85, 94, 99, 98]], [1.2, 1.2, 1.1, 1.2, 1.5, 1.7], h=.55)
pie2(F('139_stem'), [('Food', 120), ('Infrastructure', 105), ('Savings', 60), ('Education', 30), ('Other', 45)], 'Monthly savings and expenditure of a family')
pie2(F('142_stem'), [('P', 25), ('Q', 14), ('R', 16), ('S', 34), ('T', 11)], 'Total number of books = 6500', '%', size=(4.2, 4), names=True)
# ---- solution figures
fig, ax = new(5.4, 3.6); A, C, E_ = (0, 0), (5, 0), (2, 0); Dd, Bb = (0, 1.35), (5, -2.03); circ(ax, Dd, 1.35); circ(ax, Bb, 2.03); L(ax, (-1, 0), (6.6, 0)); L(ax, Dd, Bb, col=BLUE); L(ax, Dd, A, col=RED); L(ax, Bb, C, col=RED); rmark(ax, 0, 0); rmark(ax, 5, 0, .22, -1, -1)
labels(ax, [(0, -.28, 'A'), (5, .28, 'C'), (2.1, .25, 'E'), (-.15, 1.6, 'D'), (5.2, -2.25, 'B')]); note(ax, -.4, .7, '8', 13, RED); note(ax, 5.35, -1, 'x', 14, RED); note(ax, 1, -.3, '12', 12, BLUE); note(ax, 3.4, .25, '18', 12, BLUE); sv(fig, ax, '101_sol')
fig, ax = new(3.6, 2.8); hemi(ax, 0, 1.6, 'r = 11 cm', lab='curved 2πr² + flat πr² = 3πr²'); sv(fig, ax, '103_sol')
def sect(n, a, rl, al, t):
    fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1.5); ax.add_patch(Wedge((0, 0), 1.5, 0, a, fc=FILL, ec='black', lw=1.4)); L(ax, *[cp(i * a / 30, 1.5) for i in range(31)], col=RED, lw=2.8); angle(ax, (0, 0), .35, 0, a, al, 1.9); note(ax, .8, -.2, rl, 12, BLUE); q = cp(a / 2, 1.62); txt(ax, q[0], q[1], t, 12, RED); sv(fig, ax, n)
sect('108_sol', 72, '35 cm', '72°', 'arc = 44 cm'); sect('125_sol', 90, '14 cm', '90°', 'arc = 22 cm')
fig, ax = new(4, 3.6); poly(ax, [(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)], 'white'); L(ax, (0, 2.4), (.8, 3), (3.2, 3), (2.4, 2.4)); L(ax, (3.2, 3), (3.2, .6), (2.4, 0)); L(ax, (0, 0), (.8, .6), (3.2, .6), ls=D, lw=1); L(ax, (.8, .6), (.8, 3), ls=D, lw=1); L(ax, (0, 0), (3.2, 3), col=RED, lw=1.8); ax.add_patch(Circle((1.6, 1.5), 1.2, fc='none', ec=BLUE, lw=1.6)); note(ax, 1.2, -.25, 'a = 42 m', 12, BLUE); txt(ax, 3.3, 2.6, 'rod = 42√3 m', 12, RED); txt(ax, 3.3, 1.4, 'r = 21 m', 12, BLUE); sv(fig, ax, '115_sol')
fig, ax = new(4.6, 2.8); ball(ax, 0, 0, .8, 'r = 8'); ball(ax, 3, .7, 1.5, 'r = 15'); note(ax, 0, -1.05, 'V = 512', 12); note(ax, 3, -1.05, 'V = 3375', 12); sv(fig, ax, '118_sol')
fig, ax = new(5.4, 2.2); ball(ax, 0, 0, 1, 'r = 6 cm'); arrow(ax, 1.25, 0, 2.1, 0); ax.add_patch(Rectangle((2.4, -.08), 4, .16, fc=GOLD, ec='black', lw=1.1)); ax.add_patch(Ellipse((6.4, 0), .1, .16, fc='white', ec='black')); note(ax, 4.4, .4, 'radius 0.2 cm', 12, BLUE); note(ax, 4.4, -.42, 'L = 7200 cm', 12, RED); sv(fig, ax, '123_sol')
fig, ax = new(6, 2.6); cub(ax, 1.6, 1.6, 1.6, '16', '16', '16'); cub(ax, 3.2, .8, .4, '32', '8', '4', x=4.1); note(ax, 1.2, 2.55, 'V = 4096', 12); note(ax, 5.9, 1.1, 'V = 1024', 12); sv(fig, ax, '144_sol')
fig, ax = new(4, 2.8); Xx, Yy, Zz = (1.4, 2.4), (0, 0), (4, 0); poly(ax, [Xx, Yy, (2, 0)], FILL); poly(ax, [Xx, (2, 0), Zz], '#f9e3c0'); labels(ax, [(1.4, 2.62, 'X'), (-.2, -.1, 'Y'), (4.2, -.1, 'Z'), (2, -.25, 'L')]); note(ax, 1.1, .7, '13', 14); note(ax, 2.4, .7, '13', 14); [L(ax, (a, -.1), (a, .1), lw=1.4) for a in (1, 3)]; sv(fig, ax, '146_sol')
