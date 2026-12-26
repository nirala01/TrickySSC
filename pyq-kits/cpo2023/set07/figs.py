# Figures of set07 (5 October 2023 Shift 1): everything is redrawn.  python3 set07/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
def net(ax, cells, s=.8, x0=0, y0=0): [(sq(ax, x0 + x * s, y0 - y * s, s, s, 1.7), note(ax, x0 + (x + .5) * s, y0 + (-y + .5) * s, t, 16)) for x, y, t in cells]
def cubes(ax, C, y=0, s=1.75, size=15): [(cab(ax, s * i, y, *c, size=size), note(ax, s * i + .55, y - .3, str(i + 1), 14)) for i, c in enumerate(C)]
# ---- Q2, Q11 nets with four cubes; Q10, Q38 dice
fig, ax = new(6, 5); net(ax, [(3, -1, '●'), (0, 0, '⊕'), (1, 0, ''), (2, 0, '+'), (3, 0, ''), (0, 1, '')], x0=1.6, y0=3.2); cubes(ax, [('+', '●', ''), ('●', '⊕', '+'), ('', '⊕', '●'), ('', '+', '⊕')], size=17); sv(fig, ax, '2_stem')
fig, ax = new(6, 5.4); net(ax, [(0, 0, '2'), (0, 1, '6'), (-1, 2, '3'), (0, 2, '1'), (0, 3, '5'), (1, 3, '4')], x0=2.9, y0=4.6); cubes(ax, [('6', '2', '1'), ('1', '6', '5'), ('5', '3', '4'), ('1', '3', '6')]); sv(fig, ax, '11_stem')
dice(F('10_stem'), (1, 4, 2), (5, 3, 4), (2, 6, 1)); dice(F('38_stem'), ('A', 2, 3), ('A', 'B', 'C'))
# ---- Q3 arrows (l r u d) and the mirror MN
AP = [(.42, 1.62), (1.3, 1.66), (2.25, 1.6), (1.35, 1), (.42, .38), (1.3, .36), (2.2, .36)]
def arrows(ax, k):
    sq(ax, 0, 0, 2.65, 2, 1.6)
    for c, (x, y) in zip(k, AP): dx, dy = dict(l=(-.27, 0), r=(.27, 0), u=(0, .27), d=(0, -.27))[c]; ax.annotate('', (x + dx, y + dy), (x - dx, y - dy), arrowprops=dict(arrowstyle='->', lw=1.7, mutation_scale=17, shrinkA=0, shrinkB=0))
def mir(ax, x, y0, y1, dots=False):
    L(ax, (x, y0), (x, y1), lw=2); note(ax, x, y1 + .25, 'M', 15); note(ax, x, y0 - .25, 'N', 15)
    if dots: ax.plot([x, x], [y0, y1], 'o', color='black', ms=5)
fig, ax = new(4, 3); arrows(ax, 'ludrulr'); mir(ax, 3.15, -.2, 2.2, True); sv(fig, ax, '3_stem')
for i, k in enumerate(('ddrllrd', 'durllru', 'udrllru', 'dullrru')): fig, ax = new(2.8, 2.2); arrows(ax, k); sv(fig, ax, f'3_opt{i + 1}')
# ---- Q6 signs in a box with diagonals: left, top, right, bottom
def xbox(ax, k):
    sq(ax, 0, 0, 2.6, 1.6, 1.8); L(ax, (0, 0), (2.6, 1.6), lw=1.8); L(ax, (0, 1.6), (2.6, 0), lw=1.8)
    for c, (x, y) in zip(k.split(), ((.55, .8), (1.3, 1.28), (2.05, .8), (1.3, .3))): shape(ax, c, x, y, .17, 1.7)
fig, ax = new(3.6, 2.4); xbox(ax, 'star5 circle square tri'); mir(ax, 3.1, -.2, 1.8); sv(fig, ax, '6_stem')
for i, k in enumerate(('star5 tri square circle', 'square circle star5 tri', 'circle tri square star5', 'square tri star5 circle')): fig, ax = new(2.6, 1.7); xbox(ax, k); sv(fig, ax, f'6_opt{i + 1}')
# ---- Q13 Venn diagrams
for i, S in enumerate((VCH(), VALL(), [(0, 0, 1), (0, 0, .5), (2.2, 0, 1)], [(0, 0, 1.4), (0, 0, .95), (0, 0, .45)])): venn(F(f'13_opt{i + 1}'), *S)
# ---- Q17 square with three lines, t = turns of 90 degrees clockwise
def comb(ax, x, y, t, short=True, flip=1, k=.0085):
    a = math.radians(-90 * t); T = lambda p: (x + k * (flip * p[0] * math.cos(a) - p[1] * math.sin(a)), y + k * (flip * p[0] * math.sin(a) + p[1] * math.cos(a)))
    L(ax, *[T(p) for p in ((0, 65), (65, 0), (0, -65), (-65, 0), (0, 65))], lw=1.8)
    for p, q in [((0, 65), (-55, 120)), ((-32.5, 32.5), (-67, 67))] + ([((-65, 0), (-85, 20))] if short else []): L(ax, T(p), T(q), lw=1.8)
fig, ax = new(7, 1.9)
for i in range(4):
    sq(ax, 2.1 * i, 0, 2.1, 2, 1.6)
    if i < 3: comb(ax, 2.1 * i + 1.05 + (.25, -.2, -.2)[i], (.85, .85, 1.2)[i], i)
note(ax, 7.35, 1, '?', 28); sv(fig, ax, '17_stem')
for i, (t, s) in enumerate(((3, False), (3, True), (1, True))): fig, ax = new(2.2, 2); sq(ax, 0, 0, 2.2, 2, 1.7); comb(ax, 1.25 if t == 3 else .85, 1.15 if t == 3 else .85, t, s); sv(fig, ax, f'17_opt{i + 1}')
fig, ax = new(2.2, 2); sq(ax, 0, 0, 2.2, 2, 1.7); k = .0085; T = lambda *P: [(1.3 + k * a, .8 + k * b) for a, b in P]; L(ax, *T((0, 65), (65, 0), (0, -65), (-65, 0), (0, 65)), lw=1.8); [L(ax, *T(*q), lw=1.8) for q in (((-65, 0), (-120, 55)), ((-32.5, 32.5), (-67, 67)), ((0, 65), (-20, 85)))]; sv(fig, ax, '17_opt4')
# ---- Q18 letters in a frame: (letter, sx) top, right, bottom, left
def frame(ax, k):
    sq(ax, 0, 0, 2.4, 2.4, 1.6); sq(ax, .82, .82, .76, .76, 1.5); [L(ax, a, b, lw=1.5) for a, b in (((0, 0), (.82, .82)), ((2.4, 0), (1.58, .82)), ((0, 2.4), (.82, 1.58)), ((2.4, 2.4), (1.58, 1.58)))]
    for (c, s), (x, y) in zip(k, ((1.2, 2), (2, 1.2), (1.2, .4), (.4, 1.2))): glyph(ax, x, y, c, .5, sx=s, weight='normal')
fig, ax = new(3.6, 3.2); frame(ax, [('O', 1), ('K', 1), ('P', 1), ('L', 1)]); mir(ax, 2.8, -.2, 2.6); [L(ax, (2.8, y), (3.02, y - .18), lw=1.2) for y in [2.6 - .28 * j for j in range(10)]]; sv(fig, ax, '18_stem')
for i, k in enumerate(([('O', 1), ('K', -1), ('P', 1), ('L', -1)], [('O', 1), ('L', -1), ('P', -1), ('K', -1)], [('O', 1), ('L', -1), ('P', 1), ('K', -1)], [('O', 1), ('L', -1), ('P', -1), ('K', 1)])): fig, ax = new(2.3, 2.3); frame(ax, k); sv(fig, ax, f'18_opt{i + 1}')
# ---- Q21 embedded figure, picture coordinates (y down); choice 1 is a window of the big figure
E21 = [[(160, 25), (513, 25), (513, 183), (160, 25)], R(98, 81, 264, 464), R(71, 113, 577, 214), R(64, 274, 581, 382), [(361, 113), (267, 381), (458, 381), (361, 113)]]
def big(ax, lw): [L(ax, *[(x / 100, -y / 100) for x, y in q], lw=lw) for q in E21]; L(ax, *[(x / 100, -y / 100) for x, y in elp(309, 252, 104, 89)], lw=lw); L(ax, *[(x / 100, -y / 100) for x, y in elp(506, 240, 43, 183)], lw=lw)
fig, ax = new(5, 4.4); big(ax, 2.4); sv(fig, ax, '21_stem')
fig, ax = new(2.9, 1.35); big(ax, 3); ax.set_xlim(2.55, 5.27); ax.set_ylim(-2.27, -1.05); sv(fig, ax, '21_opt1')
O2 = [[(177, 690), (417, 690)], [(417, 681), (417, 700)], [(244, 681), (244, 803)], [(320, 681), (320, 772)], [(177, 772), (326, 772)], [(177, 797), (417, 797)], [(283, 681), (246, 797)], [(379, 681), (414, 797)]]
O3 = [[(176, 859), (323, 859)], [(176, 906), (323, 906)], [(176, 988), (323, 988)], [(212, 850), (212, 999)], [(256, 850), (256, 988)], [(250, 850), (214, 988)], [(285, 850), (321, 988)]]
O4 = [[(193, 1040), (193, 1134), (176, 1134)], [(253, 1040), (253, 1132), (355, 1132), (355, 1040)], [(313, 1040), (285, 1085), (441, 1085), (441, 1040)]]
for i, (P, x0, y0, W, H, A) in enumerate(((O2, 177, 681, 240, 122, [(285, 681, 90, 75, 180, 360)]), (O3, 176, 850, 147, 149, [(239, 887, 59, 70, 148, 392)]), (O4, 176, 1040, 265, 94, [(176, 1082, 235, 31, -90, 90)]))):
    clk(F(f'21_opt{i + 2}'), W, H, [[(x - x0, y - y0) for x, y in q] for q in P], [(x - x0, y - y0, a, b, c, d) for x, y, a, b, c, d in A], size=(W / 95, H / 95 + .2), lw=3)
# ---- Q36 signs in the corners, letters in the middle row
def ser(ax, x0, top, mid, low, w=2.3):
    sq(ax, x0, 0, w, w, 1.7)
    for row, y in ((top, w - .36), (mid, w / 2), (low, .36)):
        for c, x in zip(row, (.36, w - .36) if len(row) == 2 else (.36, w / 2, w - .36)):
            x += x0
            if c == 'o': ax.add_patch(Circle((x, y), .15, fc='none', ec='black', lw=1.7))
            elif c == 's': sq(ax, x - .15, y - .15, .3, .3, 1.7)
            elif c == '^': L(ax, (x - .16, y - .15), (x + .16, y - .15), (x, y + .17), (x - .16, y - .15), lw=1.7)
            elif c == 'u': ax.annotate('', (x, y + .24), (x, y - .22), arrowprops=dict(arrowstyle='->', lw=1.7, mutation_scale=16, shrinkA=0, shrinkB=0))
            else: note(ax, x, y, c, 16)
fig, ax = new(9.6, 2); [ser(ax, 2.3 * i, *q) for i, q in enumerate((('ou', 'BT^', '2s'), ('s2', '^BT', 'uo'), ('2o', 'T^B', 'su'), ('us', 'BT^', 'o2')))]; sq(ax, 9.2, 0, 2.3, 2.3, 1.7); note(ax, 10.35, 1.15, '?', 28); sv(fig, ax, '36_stem')
for i, q in enumerate((('ou', 'BT^', '2s'), ('s2', '^BT', 'uo'), ('ou', '^BT', '2s'), ('s2', 'BT^', 'uo'))): fig, ax = new(2.2, 2.2); ser(ax, 0, *q); sv(fig, ax, f'36_opt{i + 1}')
# ---- Q45 M, S, + : (sign, sy) middle, upper right, lower right
def ms(ax, x0, k):
    sq(ax, x0, 0, 2, 2, 1.7)
    for (c, s), (x, y) in zip(k, ((.72, 1), (1.62, 1.62), (1.62, .38))): glyph(ax, x0 + x, y, c, .5, sy=s, weight='normal')
fig, ax = new(7.6, 2.3); [(ms(ax, 2 * i, k), note(ax, 2 * i + 1, -.3, str(i + 1), 14)) for i, k in enumerate(([('M', 1), ('+', 1), ('S', 1)], [('S', -1), ('M', -1), ('+', 1)], [('+', 1), ('S', 1), ('M', 1)], [('M', -1), ('+', 1), ('S', -1)]))]; sv(fig, ax, '45_stem')
for i, k in enumerate(([('M', 1), ('S', 1), ('+', 1)], [('S', 1), ('M', 1), ('+', 1)], [('M', 1), ('+', 1), ('S', 1)], [('S', 1), ('M', -1), ('+', 1)])): fig, ax = new(2, 2); ms(ax, 0, k); sv(fig, ax, f'45_opt{i + 1}')
# ---- data interpretation
tab(F('102_stem'), [['Village', 'Males : Females', 'Literates\n(% of population)', 'Number of\nilliterates'], ['P', '2 : 5', 45, 380], ['Q', '3 : 7', 65, 270], ['R', '1 : 3', 80, 150]], [1.2, 2.4, 2.5, 1.8], h=.62)
bars(F('106_stem'), [2010, 2011, 2012], [('Institute X', [320, 240, 180]), ('Institute Y', [270, 320, 200])], 350, 50, yl='Number of students', cols=('#8fa9d8', '#F4B183'))
tab(F('110_stem'), [['Seller', 'Total laptops sold', 'Brand 1 : Brand 2'], ['A', 4000, '3 : 1'], ['B', 6000, '2 : 1'], ['C', 8000, '5 : 3'], ['D', 5000, '1 : 4']], [1.1, 2.5, 2.5])
tab(F('114_stem'), [['School', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'], ['P', 152, 160, 145, 156, 147, 144], ['Q', 148, 166, 150, 155, 157, 143], ['R', 161, 152, 140, 145, 143, 165], ['S', 159, 142, 149, 140, 142, 168], ['T', 147, 144, 158, 163, 154, 150], ['U', 150, 160, 162, 160, 160, 140], ['Total', 917, 924, 904, 919, 903, 910]], [1.1] + [.9] * 6)
pie2(F('118_stem'), [('Football', 30), ('Cricket', 36), ('Hockey', 12), ('Volleyball', 17), ('Others', 5)], suf='%', title='Favourite games')
bars(F('121_stem'), ['Sunil', 'Hemanth', 'Rehman', 'Mohan'], [('Mid-I', [33, 30, 36, 21]), ('Mid-II', [30, 20, 35, 35])], 40, 5, xl='Students', yl='Marks', cols=('#c9c9c9', 'black'))
tab(F('122_stem'), [['Sector', 'Finance', 'Communication', 'Production', 'Sales', 'Transportation'], ['Amount (in lakh ₹)', 85, 60, 67, 115, 75]], [2.8, 1.3, 2.3, 1.7, 1.1, 2.2])
pie2(F('128_stem'), [('Mobile Phones', 20), ('Camera', 15), ('TVs', 15), ('Tablet', 20), ('Laptop', 30)], suf='%', title='Cost percentage distribution of different items')
pie2(F('136_stem'), [('Cricket', 20), ('Tennis', 15), ('Football', 10), ('Basketball', 12), ('Hockey', 13), ('Others', 30)], suf='%', title='Spending on sports')
# ---- solution figures
fig, ax = new(4.4, 3.4); G = dict(Q=(0, 0), P=(0, 1.4), T=(1.4, 0), S=(2.8, 1.4), R=(4.2, 2.8)); L(ax, G['Q'], G['P'], G['S'], ls=D, lw=1); L(ax, G['Q'], G['T'], ls=D, lw=1); L(ax, G['T'], G['S'], G['R'], ls=D, lw=1); arr(ax, G['Q'], G['R'], color=RED)
for k, (x, y) in G.items(): ax.plot(x, y, 'o', color=BLUE, ms=7); note(ax, x + (-.25 if k in 'PQ' else .25), y - (.2 if k != 'P' else -.15), k, 14)
arr(ax, (4.6, .3), (4.6, 1), 13); note(ax, 4.6, 1.2, 'N', 14); sv(fig, ax, '23_sol')
walk(F('40_sol'), [(0, 0), (4, 0), (4, -2), (7, -2), (7, -.12)], .8, ((2, -.4, '4 km'), (3.45, -1, '2 km'), (5.5, -2.35, '3 km'), (7.55, -1, '2 km')), ((0, 0, -.4, .1, 'A'), (7, 0, 7.4, .15, 'B')), ((7, .35), (0, .35), '7 km towards west', 3.5, .8), (8.2, -.4), (6.4, 3))
fig, ax = new(3.4, 3.2); circ(ax, (0, 0), 1.6); ax.add_patch(Wedge((0, 0), 1.6, 60, 120, fc=FILL, ec='black', lw=1.3)); L(ax, *[cp(a, 1.6) for a in range(60, 121, 3)], col=RED, lw=3); angle(ax, (0, 0), .4, 60, 120, '60°', 1.7); note(ax, .85, .55, '42 cm', 12, BLUE); note(ax, 0, 1.85, 'arc = 44 cm', 13, RED); sv(fig, ax, '103_sol')
fig, ax = new(3.6, 2.6); hemi(ax, 0, 1.6, 'r = 21 cm'); note(ax, 0, .75, 'curved 2πr² + flat πr² = 3πr²', 12, RED); sv(fig, ax, '107_sol')
fig, ax = new(4.4, 3.8); ax.add_patch(Rectangle((-1.6, 0), 3.2, 2.13, fc='#cfe3f7', ec='none')); ax.add_patch(Rectangle((-1.6, 2.13), 3.2, .9, fc='#9cc3ea', ec='none')); L(ax, (-1.6, 3.6), (-1.6, 0), (1.6, 0), (1.6, 3.6), lw=1.6); ball(ax, 0, 1.2, 1.2, 'r = 9 cm', GOLD); L(ax, (-1.6, 2.13), (1.6, 2.13), ls=D, col=BLUE); dim(ax, 1.85, 2.13, 1.85, 3.03, ''); txt(ax, 2.05, 2.58, 'h = 6.75 cm', 12, RED); note(ax, 0, -.28, 'R = 12 cm', 12, BLUE); sv(fig, ax, '131_sol')
fig, ax = new(5.6, 3.2); k = .16; d = 25 * k; r1, r2 = 6 * k, 9 * k; t = math.degrees(math.acos(15 / 25)); A, B = (0, 0), (d, 0); P, Q = cp(t, r1), (d - cp(t, r2)[0], -cp(t, r2)[1]); circ(ax, A, r1); circ(ax, B, r2); L(ax, A, B, col=BLUE); L(ax, P, Q, col=RED, lw=2); L(ax, A, P); L(ax, B, Q)
labels(ax, [(-.22, 0, 'A'), (d + .22, 0, 'B'), (P[0], P[1] + .22, 'P'), (Q[0], Q[1] - .24, 'Q')]); note(ax, .08, .52, '6', 12); note(ax, d - .16, -.7, '9', 12); note(ax, 1.25, .62, '20 cm', 12, RED); note(ax, 1.95, -.2, 'd', 13, BLUE); sv(fig, ax, '133_sol')
fig, ax = new(4.4, 3.2); B, C = (0, 0), (4, 0); b, c = 62, 48; A = (4 * math.tan(math.radians(c)) / (math.tan(math.radians(b)) + math.tan(math.radians(c))),) * 1; ay = A[0] * math.tan(math.radians(b)); O = 4 * math.tan(math.radians(c / 2)) / (math.tan(math.radians(b / 2)) + math.tan(math.radians(c / 2))); oy = O * math.tan(math.radians(b / 2)); A = (A[0], ay); O = (O, oy)
poly(ax, [A, B, C]); L(ax, B, O, C, col=BLUE); labels(ax, [(A[0], A[1] + .2, 'A'), (-.2, -.05, 'B'), (4.2, -.05, 'C'), (O[0], O[1] + .22, 'O')]); note(ax, O[0], O[1] - .3, '125°', 12, RED); note(ax, A[0], A[1] - .55, '70°', 12, RED); sv(fig, ax, '137_sol')
fig, ax = new(4.4, 3.2); pyr(ax, 3, 2.3, '24 cm', '13 cm', '5 cm'); sv(fig, ax, '140_sol')
fig, ax = new(4.4, 2.4); poly(ax, box(0, 4, 0, 1.5)); note(ax, 2, -.25, '8k = 72 cm', 13, BLUE); note(ax, -.75, .75, '3k = 27 cm', 12, BLUE); note(ax, 2, .75, '1944 cm²', 13, RED); sv(fig, ax, '141_sol')
fig, ax = new(3.4, 3.4); cone_(ax, 0, 1.1, 2.6, 'r = 5', 'h = 12', ll='l = 13'); sv(fig, ax, '144_sol')
fig, ax = new(3.6, 3.4); r = 1.6; circ(ax, (0, 0), r); A, B, C, D_ = cp(155, r), cp(-65, r), cp(205, r), cp(65, r); den = (A[0] - B[0]) * (C[1] - D_[1]) - (A[1] - B[1]) * (C[0] - D_[0]); u = ((A[0] - C[0]) * (C[1] - D_[1]) - (A[1] - C[1]) * (C[0] - D_[0])) / den; X = (A[0] + u * (B[0] - A[0]), A[1] + u * (B[1] - A[1]))
L(ax, A, B, col=BLUE); L(ax, C, D_, col=RED); labels(ax, [(A[0] - .2, A[1] + .1, 'B'), (B[0] + .1, B[1] - .2, 'A'), (C[0] - .2, C[1] - .1, 'D'), (D_[0] + .1, D_[1] + .2, 'C'), (X[0] + .25, X[1], 'E')]); note(ax, .28, .72, '13', 12, RED); note(ax, .28, -.72, '13', 12, BLUE); sv(fig, ax, '150_sol')
