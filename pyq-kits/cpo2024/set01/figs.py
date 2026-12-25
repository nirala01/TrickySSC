# Figures of set01 (27 June 2024 Shift 1): everything is redrawn.  python3 set01/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n))
D = '--'
# ---- Q1 folded paper; quarter 40 x 68
def quarter(ax, x, y, sx, sy, k=.02):                                            # (x, y) = lower left corner of the quarter
    T = lambda a, b: (x + (a if sx > 0 else 40 - a) * k, y + ((68 - b) if sy > 0 else b) * k)
    P = [T(a, b) for a, b in ((14, 11), (23, 21), (14, 31), (5, 21))]; L(ax, *P, P[0], lw=1.5)
    circ(ax, T(29, 34), 6.5 * k, lw=1.5)
    for a, b in ((5, 46), (12, 40)): L(ax, T(a, b), T(a + 16, b + 17), lw=4)
fig, ax = new(6, 2.9); W, H = .8, 1.36; sq(ax, 0, 0, 2 * W, 2 * H, 1.6)
x = 2.1; sq(ax, x, 0, W, 2 * H, 1.6); L(ax, (x + W, 2 * H), (x + 2 * W, 2 * H), (x + 2 * W, 0), (x + W, 0), ls=D, lw=1.4)
ax.add_patch(FancyArrowPatch((x + 1.1 * W, 1.4), (x + .5 * W, 1.4), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=15, lw=1.4, color='black'))
x = 4.2; sq(ax, x, 0, W, H, 1.6); L(ax, (x, H), (x, 2 * H), (x + 2 * W, 2 * H), (x + 2 * W, 0), (x + W, 0), ls=D, lw=1.4); L(ax, (x + W, H), (x + W, 2 * H), ls=D, lw=1.1)
ax.add_patch(FancyArrowPatch((x + .75 * W, 1.95), (x + .62 * W, 1.2), connectionstyle='arc3,rad=.4', arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black')); quarter(ax, x, 0, 1, 1); sv(fig, ax, '1_stem')
for i, (tl, tr) in enumerate((((1, 1), (-1, 1)), ((1, -1), (1, -1)), ((-1, -1), (-1, -1)), ((1, -1), (-1, -1)))):
    fig, ax = new(1.9, 2.9); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1, 1); quarter(ax, W, 0, -1, 1); quarter(ax, 0, H, *tl); quarter(ax, W, H, *tr); sv(fig, ax, f'1_opt{i + 1}')
# ---- Q2 triangles around a circle
def sun(ax, x, c):
    y = .8; circ(ax, (x, y), .24, lw=1.6)
    for k, f in enumerate(c):
        a = 72 * k; r = lambda q, off: (x + q * math.sin(math.radians(a)) + off * math.cos(math.radians(a)), y + q * math.cos(math.radians(a)) - off * math.sin(math.radians(a)))
        ax.add_patch(Polygon([r(.27, 0), r(.56, .17), r(.56, -.17)], fc='black' if f == 'b' else 'white', ec='black', lw=1.5))
fig, ax = boxed(5); [sun(ax, 1.6 * i + .8, 'wbwb'[:i + 1]) for i in range(4)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '2_stem')
for i, c in enumerate(('wbwbw', 'wbwbb', 'wbwww', 'bbwbw')): fig, ax = boxed(1, size=(1.9, 1.9)); sun(ax, .8, c); sv(fig, ax, f'2_opt{i + 1}')
# ---- Venn diagrams Q3, Q17, Q19, Q50
IN2 = [(0, 0, 1.3), (-.5, -.25, .38), (.5, -.25, .38)]; ONE = [(0, 0, 1), (.15, -.1, .5), (2, 0, .75)]; INX = [(0, 0, 1.3), (-.35, 0, .55), (.4, 0, .55)]; NEST = [(0, 0, 1.3), (0, -.15, .8), (-.05, -.2, .5)]
for n, S in ((3, (IN2, ONE, INX, V3())), (17, (VCH(), VALL(), [(0, 0, 1), (-.25, 0, .55), (2, 0, .55)], INX)), (19, (VCH(), V3(), NEST, VALL()))): [venn(F(f'{n}_opt{i + 1}'), *c) for i, c in enumerate(S)]
venn(F('50_opt1'), (0, 0, 1.5), (-.45, .1, 1.02), (-.5, .1, .5), lab=((-.5, .1, 'L'), (.27, 0, 'D'), (1, .2, 'C')))
venn(F('50_opt2'), (0, 0, 1.2), (-.35, 0, .6), (2.1, 0, .65), lab=((-.35, 0, 'L'), (.7, 0, 'D'), (2.1, 0, 'C')))
venn(F('50_opt3'), *[(1.45 * i, 0, 1) for i in range(3)], lab=((-.1, 0, 'L'), (1.45, 0, 'D'), (3, 0, 'C')))
venn(F('50_opt4'), (0, 0, 1.4), (-.55, .2, .78), (1.1, -1.35, .78), lab=((-.55, .2, 'D'), (.5, .95, 'C'), (1.15, -1.45, 'L')))
# ---- Q6 embedded figure
B6 = [RR(0, 0, 227, 227), [(113, 0), (113, 47)], RR(94, 47, 126, 112), [(0, 112), (227, 112)], [(115, 112), (115, 227)], RR(142, 31, 190, 80), [(169, 0), (169, 31)], [(126, 59), (142, 59)], [(115, 160), (227, 58)], [(115, 227), (227, 114)], RR(30, 171, 84, 202), [(50, 112), (50, 171)], [(0, 171), (30, 171)]]
sv(*pic((1.1, 1.5), [RR(94, 115, 126, 180), [(126, 168), (142, 168), (142, 196), (169, 196), (169, 227), (113, 227), (113, 180)]], lw=2.2), '6_stem')
[sv(*pic((2.2, 2.2), B6, W=227, H=227, sx=a, sy=b), f'6_opt{i + 1}') for i, (a, b) in enumerate(((-1, 1), (1, -1), (1, 1), (-1, -1)))]
# ---- Q33 embedded figure
B33 = [RR(0, 0, 226, 226), [(0, 0), (226, 226)], [(226, 0), (93, 133)], RR(158, 68, 201, 118), [(201, 87), (226, 87)], [(172, 118), (172, 143), (226, 143)], RR(27, 133, 93, 199), [(0, 175), (27, 175)], [(52, 199), (52, 226)]]
sv(*pic((1.5, 1.9), [RR(158, 68, 201, 118), [(158, 68), (113, 113), (226, 226), (226, 143), (172, 143), (172, 118)]], lw=2.2), '33_stem')
[sv(*pic((2.2, 2.2), B33, [(81, 41, 27), (138, 176, 27)], sx=a, sy=b), f'33_opt{i + 1}') for i, (a, b) in enumerate(((-1, 1), (1, -1), (1, 1), (-1, -1)))]
# ---- dice
dice(F('14_stem'), (6, 2, 3), (6, 4, 5)); dice(F('37_stem'), (40, 60, 30), (20, 10, 60)); dice(F('48_stem'), (5, 3, 7), (6, 2, 7))
# ---- Q22, Q49 five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def five(ax, x, s, txt=False):
    for (a, b), k in zip(PO, s): note(ax, x + a, b, k, 17) if txt else shape(ax, k, x + a, b, .17)
o, d, m, s4, s6 = 'circle', 'down', 'diamond', 'star4', 'star6'
fig, ax = boxed(5); [five(ax, 1.6 * i, s) for i, s in enumerate(((o, d, m, s4, s6), (o, s4, d, m, s6), (s6, s4, o, m, d), (s6, m, s4, o, d)))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '22_stem')
for i, s in enumerate(((o, d, m, s4, s6), (o, s4, d, m, s6), (d, o, s6, m, s4), (d, m, s6, o, s4))): fig, ax = boxed(1, size=(1.9, 1.9)); five(ax, 0, s); sv(fig, ax, f'22_opt{i + 1}')
E_ = 'Ǣ'
fig, ax = boxed(5); [five(ax, 1.6 * i, s, True) for i, s in enumerate(((E_, '@', 'A', '::', 'E'), ('::', 'A', E_, 'E', '@'), ('E', E_, '::', '@', 'A'), ('@', '::', 'E', 'A', E_)))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '49_stem')
for i, s in enumerate(((E_, 'E', '@', 'A', '::'), ('A', 'E', '@', E_, '::'), ('::', E_, 'A', '@', 'E'), ('A', '::', E_, '@', 'E'))): fig, ax = boxed(1, size=(1.9, 1.9)); five(ax, 0, s, True); sv(fig, ax, f'49_opt{i + 1}')
# ---- mirror images Q23, Q44
M = lambda t, **k: [(c, *k.get(c, (-1, 1))) for c in t]; N, U = (1, 1), (-1, -1)
mirror(F, 23, 'RkgEyw', [M('ywEgkR', y=N, R=N), M('wyEgkR'), M('wyEgkR', y=U, E=N, g=U, R=U), M('wyEgkR', w=U, E=N)])
q = M('feA27L'); q[3] = ('2', 1, 1); q[4] = ('7', 1, 1)
mirror(F, 44, 'L27Aef', [M('feA72L', A=U), q, [(c, *(U if c != 'A' else N)) for c in 'feA72L'], M('feA72L')])
# ---- directions
path(F('16_sol'), [(0, 0), (0, 7), (10, 7), (10, 2)], ['7 km', '10 km', '5 km'], start='School', end='Last stop', soff=(0, -.7), eoff=(1.9, -.4), back=None)
path(F('25_sol'), [(0, 7), (0, 0), (9, 0), (9, 7)], ['7 km', '9 km', '7 km'], start='A', end='B', soff=(-.5, .5), eoff=(.5, .5), back='9 km', boff=(0, .5, 'center'), sides=[-1, -1, -1])
# ---- Q69 changes of state
fig, ax = new(8.4, 5.6)
def tri(x, y, k, *side):
    S, Lq, G = (x + .5, y), (x + 2.4, y + 2.1), (x + 4.3, y); note(ax, x + .1, y + 2.2, k, 18)
    for (p, q, rot), (t1, d1, t2, d2) in zip(((S, Lq, 48), (Lq, G, -48), (S, G, 0)), side):
        ux, uy = q[0] - p[0], q[1] - p[1]; l = math.hypot(ux, uy); ux, uy = ux / l, uy / l; nx, ny = -uy, ux
        for off, t, dr in ((.1, t1, d1), (-.1, t2, d2)):
            u, v = (p[0] + ux * .6 + nx * off, p[1] + uy * .6 + ny * off), (q[0] - ux * .6 + nx * off, q[1] - uy * .6 + ny * off)
            ax.add_patch(FancyArrowPatch(*((u, v) if dr > 0 else (v, u)), arrowstyle='-|>', mutation_scale=13, lw=1.3, color='black', shrinkA=0, shrinkB=0)); z = 2.0 if off > 0 else -2.0
            ax.text((u[0] + v[0]) / 2 + nx * z * .1, (u[1] + v[1]) / 2 + ny * z * .1, t, rotation=rot, ha='center', va='center', fontsize=10)
    for p, t, col in ((S, 'Solid', '#b9d98b'), (Lq, 'Liquid', '#9fd8cb'), (G, 'Gas', '#f0a899')): ax.add_patch(Ellipse(p, 1.15, .52, fc=col, ec='black', lw=.9)); note(ax, *p, t, 12)
tri(0, 3.5, 'a', ('Vaporisation', 1, 'Solidification', 1), ('Fusion', -1, 'Condensation', -1), ('Sublimation', 1, 'Deposition', -1))
tri(5.4, 3.5, 'b', ('Fusion', 1, 'Solidification', -1), ('Vaporisation', 1, 'Condensation', -1), ('Sublimation', 1, 'Deposition', -1))
tri(0, 0, 'c', ('Vaporisation', 1, 'Deposition', -1), ('Fusion', 1, 'Condensation', -1), ('Sublimation', -1, 'Solidification', -1))
tri(5.4, 0, 'd', ('Vaporisation', 1, 'Condensation', 1), ('Fusion', -1, 'Deposition', -1), ('Sublimation', -1, 'Solidification', -1)); sv(fig, ax, '69_stem')
# ---- Q94 four shapes of the periodic table: filled cells of every row
fig, ax = new(7.6, 5); RM = ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX')
for (x, y), k, n, rows in zip(((0, 3), (4.6, 3), (0, 0), (4.6, 0)), 'abcd', (7, 6, 8, 9), ((1, 7, 7, 7, 7, 6), (1, 6, 6, 6, 6, 6), (1, 7, 7, 8, 8, 6.8), (1, 7, 7, 8, 8, 9))):
    note(ax, x - .5, y + 2.5, k, 18); note(ax, x + .2 * n, y + 2.45, 'Groups', 12); ax.text(x - .5, y + .9, 'Periods', rotation=90, ha='center', va='center', fontsize=12)
    for j in range(n): note(ax, x + (j + .5) * .4, y + 2.12, RM[j], 10)
    for i, r in enumerate(rows):
        note(ax, x - .18, y + 1.77 - i * .33, str(i + 1), 11)
        for j in ([0, 1, 2, 3, 4, 5, 7] if r == 6.8 else range(int(r))): sq(ax, x + j * .4, y + 1.6 - i * .33, .4, .33, 1.1)
sv(fig, ax, '94_stem')
# ---- data interpretation
tab(F('101_stem'), [['School', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'], ['P', 152, 160, 145, 156, 147, 144], ['Q', 148, 166, 150, 155, 157, 143], ['R', 161, 152, 140, 145, 143, 165], ['S', 159, 142, 149, 140, 142, 168], ['T', 147, 144, 158, 163, 154, 150], ['U', 150, 160, 162, 160, 161, 140], ['Total', 917, 924, 904, 919, 904, 910]], [.95] + [.8] * 6)
bars(F('108_stem'), ['2015', '2016', '2017', '2018'], [('Sales', [1033, 2057, 2036, 2421]), ('Profit', [930, 847, 935, 1562])], 3000, 500, w=.3, yl='₹ crore')
pie(F('117_stem'), [('Avon', 21), ('Cooper', 20), ('Dunlop', 15), ('Good year', 12), ('Firestone', 14), ('Hankook', 7), ('Continental', 11)], title='Sale of tyres')
fig, ax = new(6.2, 3.3); R = (('IV', 6), ('V', 2), ('VI', 8), ('VII', 4), ('VIII', 3)); h = .62
def face(x, y, r=.23): circ(ax, (x, y), r, lw=1.4); [ax.add_patch(Circle((x + s * .08, y + .07), .025, color='black')) for s in (1, -1)]; L(ax, *arcp(x, y, .13, .12, 200, 340), lw=1.4)
for i in range(7): L(ax, (0, -i * h), (6.6, -i * h), lw=1.1)
[L(ax, (a, 0), (a, -6 * h), lw=1.1) for a in (0, 1.6, 6.6)]; note(ax, .8, -.31, 'Class', 13); face(3.1, -.31); txt(ax, 3.45, -.31, '= 15 scouts', 13)
for i, (c, n) in enumerate(R): note(ax, .8, -(i + 1.5) * h, c, 13); [face(1.95 + .6 * j, -(i + 1.5) * h) for j in range(n)]
sv(fig, ax, '123_stem')
bars(F('129_stem'), ['2018', '2019', '2020', '2021', '2022'], [('', [15, 20, 22, 25, 35])], 40, 5, xl='Years', yl='Number of employees (in lakhs)', title='Strength of employees in a company\nduring five different years')
fig, ax = new(7.6, 2.9); X = [0, 1.7, 2.8, 3.9, 5, 6.1, 7.2]; Y = [0, -.42, -1.1, -1.55, -2, -2.65]
[L(ax, (0, y), (7.2, y), lw=1.1) for y in Y]; [L(ax, (a, 0 if a in (0, 1.7, 7.2) else Y[1]), (a, Y[-1]), lw=1.1) for a in X]; ax.text(4.45, -.21, 'Marks out of 100', ha='center', va='center', fontsize=12, fontweight='bold'); ax.text(.85, -.55, 'Subjects', ha='center', va='center', fontsize=12, fontweight='bold')
for j, t in enumerate(('80 and\nabove', '60 and\nabove', '40 and\nabove', '20 and\nabove', '0 and\nabove')): note(ax, X[j + 1] + .55, -.76, t, 11)
for i, r in enumerate((('Maths', 12, 35, 80, 94, 100), ('Science', 16, 43, 76, 88, 100), ('Average\n(Aggregate)', 14, 39, 78, 91, 100))):
    for j, t in enumerate(r): note(ax, (X[j] + X[j + 1]) / 2, (Y[i + 2] + Y[i + 3]) / 2, str(t), 12)
sv(fig, ax, '132_stem')
tab(F('143_stem'), [['Partners', 'Present % share'], ['Singh', 10], ['Pandey', 5], ['Anil', 15], ['Sunil', 25], ['Varma', 30], ['Rajesh', 15]], [1.7, 2.1])
# ---- solution figures
def e110(ax, P, Q, A): angle(ax, P, .3, -90, -50); note(ax, 1.42, .82, '40°', 11, RED); angle(ax, (0, 0), .28, -40, 40); note(ax, .55, 0, '80°', 11, RED); angle(ax, A, .16, 130, 230); note(ax, 1.12, 0, '100°', 11, RED)
tangents(F('110_sol'), 50, '', extra=e110)
fig, ax = new(4.6, 2.6); poly(ax, [(0, 0), (4, 0), (5, 2), (1, 2)]); L(ax, (1, 0), (1, 2), col=RED, ls=D); rmark(ax, 1, 0); note(ax, 2.2, -.3, '2h = 26 cm', 13, BLUE); txt(ax, 1.15, 1, 'h = 13 cm', 13, RED); note(ax, 3.3, 1.45, 'Area = 338 cm²', 12); sv(fig, ax, '111_sol')
fig, ax = new(3, 3); ball(ax, 0, 0, 1.4, 'r = 2.1 cm'); sv(fig, ax, '122_sol')
fig, ax = new(3.4, 3.2); cone_(ax, 0, 1, 2.8, 'r/4', '', ll='4l'); sv(fig, ax, '133_sol')
fig, ax = new(4, 3.4); cone_(ax, 0, 1.6, 2.13, '21 m', '', ll='35 m'); ax.text(-.1, .9, '28 m', ha='right', fontsize=12, color=BLUE); sv(fig, ax, '134_sol')
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1.5); A, B = cp(60, 1.5), cp(120, 1.5); poly(ax, [(0, 0), A, B]); L(ax, *[cp(t, 1.5) for t in range(60, 121, 3)], col=RED, lw=2.6); angle(ax, (0, 0), .35, 60, 120, '60°', 1.75); note(ax, .62, .5, '21', 12, BLUE); note(ax, -.62, .5, '21', 12, BLUE); note(ax, 0, 1.13, '21', 12, BLUE); note(ax, 0, 1.72, 'arc = 22', 12, RED); note(ax, 0, -.2, 'O', 13); sv(fig, ax, '138_sol')
fig, ax = new(5, 2.4); hemi(ax, 0, 1.6, 'R = 14 cm', lab='bowl'); hemi(ax, 2.9, .4, '', lab='glass'); note(ax, 2.9, .4, 'r = 3.5 cm', 12, BLUE); sv(fig, ax, '141_sol')
A, B, C = (2.3, 3.2), (0, 0), (4.6, 0); k = 3 / 7; P = (B[0] + (A[0] - B[0]) * k, B[1] + (A[1] - B[1]) * k); Q = (C[0] * k, 0)
def foot(p, a, b): t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / math.dist(a, b) ** 2; return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
fig, ax = new(5.2, 3.6); L(ax, A, B, C, A); L(ax, P, C); L(ax, P, Q); R, S = foot(A, P, C), foot(Q, P, C); L(ax, A, R, col=RED, ls=D); L(ax, Q, S, col=RED, ls=D)
labels(ax, [(2.3, 3.42, 'A'), (-.2, -.1, 'B'), (4.8, -.1, 'C'), (P[0] - .25, P[1], 'P'), (Q[0], -.25, 'Q'), (R[0] - .1, R[1] - .22, 'R'), (S[0] + .1, S[1] + .24, 'S')]); txt(ax, S[0] - .2, S[1] / 2, '9', 12, RED, 'right'); txt(ax, (A[0] + R[0]) / 2 + .1, 1.9, '21', 12, RED); sv(fig, ax, '145_sol')
B, C = (0, 0), (4.5, 0); A = (3.6, 2.2); r = 2; DD = (3, 0); A = (4.0, 0) 
th = math.radians(65); A = (6 - 0, 0); cx, R = 6.0, 3.0; A = (cx - R * math.cos(math.radians(48)), R * math.sin(math.radians(48)))
fig, ax = new(4.8, 3.2); L(ax, A, B, C, A); L(ax, A, DD, col=RED); labels(ax, [(A[0], A[1] + .22, 'A'), (-.2, -.1, 'B'), (4.7, -.1, 'C'), (3, -.25, 'D')]); note(ax, 1.5, -.27, '5 cm', 12, BLUE); note(ax, 3.75, -.27, '2.5 cm', 12, BLUE); note(ax, 1.6, 1.35, 'AB', 12); note(ax, 4.55, 1.2, 'AC', 12); sv(fig, ax, '148_sol')
