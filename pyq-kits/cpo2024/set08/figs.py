# Figures of set08 (29 June 2024 Shift 2): everything is redrawn.  python3 set08/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0))
# ---- Q3 rows of arrows: u up, d down, . empty
def arows(ax, x0, S, k=1):
    for j, r in enumerate(S.split('/')):
        for i, c in enumerate(r):
            if c == '.': continue
            x, y = x0 + (.2 + .4 * i) * k, (1.35 - .55 * j) * k; a, b = (y - .15 * k, y + .15 * k)
            ax.add_patch(FancyArrowPatch((x, a if c == 'u' else b), (x, b if c == 'u' else a), arrowstyle='->', mutation_scale=9 * k + 2, lw=1.5, color='black', shrinkA=0, shrinkB=0))
fig, ax = boxed(5, size=(9.5, 2.1)); [arows(ax, 1.6 * i, s) for i, s in enumerate(('uuuu/uuuu/uuuu', 'uuuu/uuuu/uud.', 'uuuu/uuuu/d.d.', 'uuuu/uud./d.d.'))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '3_stem')
for i, s in enumerate(('uuuu/d.d./d.d.', 'uuuu/d.d./d...', 'uuuu/d.../ddd.', 'uuuu/d.../d.d.')): fig, ax = boxed(1, size=(1.9, 1.9)); arows(ax, 0, s); sv(fig, ax, f'3_opt{i + 1}')
# ---- Q7, Q10 transparent sheet 106 x 110 (picture coordinates)
def sheet(n, stem, O):
    k = .02; T = lambda p: (p[0] * k, 2.2 - p[1] * k)
    fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 2.12, 2.2); L(ax, (1.06, 0), (1.06, 2.2)); [arr(ax, T(a), T(b)) for a, b in stem]; sv(fig, ax, f'{n}_stem')
    for i, S in enumerate(O): fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 1.06, 2.2); L(ax, (1.06, 0), (2.12, 0), (2.12, 2.2), (1.06, 2.2), ls=D); [arr(ax, T(a), T(b)) for a, b in S]; sv(fig, ax, f'{n}_opt{i + 1}')
up = ((50, 71), (2, 12))
sheet(7, (up, ((56, 43), (104, 108))), ((up, ((50, 43), (2, 108))), (up, ((50, 105), (2, 46))), (up, ((3, 99), (50, 35))), (up, ((3, 46), (50, 107)))))
lf, dn = ((52, 109), (2, 60)), ((1, 57), (51, 107))
sheet(10, (lf, ((105, 109), (55, 2)), ((105, 109), (79, 2))), ((lf, ((1, 109), (51, 2)), ((1, 109), (27, 2))), (dn, ((1, 109), (51, 2)), ((1, 109), (27, 2))), (lf, ((1, 109), (51, 2)), ((26, 109), (52, 4))), (dn, ((51, 1), (2, 108)), ((51, 1), (27, 108)))))
# ---- Venn diagrams Q13, Q32, Q47
IN2 = [(0, 0, 1.3), (-.52, -.2, .38), (.52, -.2, .38)]; INX = [(0, 0, 1.3), (-.25, -.1, .4), (.25, -.1, .4)]
for i, S in enumerate((VCH(), IN2, INX, [(0, 0, 1), (0, 0, .5), (2.3, 0, .75)])): venn(F(f'13_opt{i + 1}'), *S)
CC = [(0, 0, 1.3), (0, 0, .85), (0, 0, .42)]
for i, (S, lab) in enumerate(((V3(), ((0, 0, 'C'), (2.2, 0, 'T'), (4.4, 0, 'F'))), (CC, ((0, 0, 'C'), (.63, 0, 'T'), (1.08, 0, 'F'))), ([(0, 0, 1), (1.5, 0, 1), (3, 0, 1)], ((-.1, 0, 'C'), (1.5, 0, 'T'), (3.1, 0, 'F'))), ([(0, 0, 1.3), (-.55, .28, .5), (.52, -.45, .5)], ((-.55, .28, 'T'), (.52, -.45, 'C'), (.42, .65, 'F'))))): venn(F(f'32_opt{i + 1}'), *S, lab=lab)
for i, S in enumerate((INX, CC, [(0, 0, 1), (1.25, 0, 1), (3.5, 0, 1)], [(0, 0, 1), (0, 0, .5), (1, 0, 1)])): venn(F(f'47_opt{i + 1}'), *S)
# ---- Q16 bar and arm (picture coordinates)
def emb(name, lines, circles=(), lab=None):
    X = [p[0] for l in lines for p in l]; Y = [p[1] for l in lines for p in l]; x0, y1 = min(X), max(Y); fig, ax = new(2.7, 2.7); T = lambda P: [((x - x0) / 95, (y1 - y) / 95) for x, y in P]
    [L(ax, *T(l), lw=1.6) for l in lines]; [circ(ax, T([(x, y)])[0], r / 95, lw=1.6) for x, y, r in circles]
    if lab: note(ax, *T([lab[:2]])[0], lab[2], 15)
    sv(fig, ax, name)
XX = [[(86, 114), (86, 22), (132, 22), (132, 114)], [(37, 114), (273, 114), (194, 158), (73, 158), (73, 190), (37, 237), (37, 114)], [(86, 158), (86, 247), (205, 247), (205, 195), (132, 195), (132, 158)]]
emb('16_stem', XX, lab=(131, 285, 'X'))
emb('16_opt1', [[(x + 174, y + 376) for x, y in l] for l in XX] + [[(302, 343), (486, 524), (302, 705), (120, 524), (302, 343)]], [(298, 518, 80)])
emb('16_opt2', [[(252, 749), (388, 883), (252, 1019), (115, 883), (252, 749)], [(249, 771), (350, 845), (309, 959), (192, 959), (152, 848), (249, 771)], [(184, 863), (343, 863), (284, 889), (207, 889), (207, 925), (184, 937), (184, 863)], [(267, 863), (267, 851), (220, 851), (220, 807), (297, 807), (297, 863)], [(269, 889), (269, 952), (297, 952), (297, 884)]])
emb('16_opt3', [[(248, 1064), (366, 1163), (328, 1322), (166, 1322), (115, 1163), (248, 1064)], [(206, 1157), (206, 1103), (248, 1103), (248, 1157)], [(157, 1157), (266, 1157), (222, 1191), (196, 1191), (196, 1225), (157, 1267), (157, 1157)], [(229, 1157), (229, 1114), (303, 1114), (303, 1148), (340, 1148), (340, 1254), (245, 1254), (245, 1173)],
                 [(207, 1191), (207, 1307), (315, 1307), (315, 1254)], [(196, 1225), (196, 1254), (229, 1254), (229, 1289), (303, 1289), (303, 1254)]])
emb('16_opt4', [RR(206, 1388, 256, 1411), [(126, 1411), (390, 1411), (300, 1459), (166, 1459), (166, 1515), (126, 1547), (126, 1411)], [(166, 1515), (166, 1600), (206, 1600)], [(166, 1485), (206, 1485)], [(256, 1459), (256, 1578), (337, 1578), (337, 1645), (206, 1645), (206, 1445), (289, 1445), (289, 1485), (329, 1485), (329, 1600), (289, 1600), (289, 1645)]], [(238, 1441, 82)])
# ---- mirror images Q23, Q33
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 23, 'NAm52', [Z('25mAN'), Z('52mAN', {'5': N, '2': N}), Z('25mAN', {'2': B, '5': B, 'A': B, 'N': N}), Z('25mAN', {'m': B})], gap=.85)
mirror(F, 33, 'E%y95A', [Z('A59y%E', {'A': B, 'E': N}), Z('A59y%E'), Z('A59y%E', {'A': B, '5': B}), Z('A59y%E', {'A': B, '5': B, '9': U, 'y': U, '%': N})], gap=.85)
# ---- five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def rows(n, S, O):
    sg = lambda ax, x, y, k: ax.text(x, y, k, ha='center', va='center', fontsize=17, fontweight='bold')
    fig, ax = boxed(5); [sg(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sg(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
rows(28, ('qcα%a', '%αqac', 'aq%cα', 'c%aαq'), ('%qαca', 'cα%aq', 'αacq%', 'αaq%c'))
rows(48, ('18072', '80217', '02781', '27108'), ('71802', '70128', '18072', '71820'))
dice(F('37_stem'), (5, 4, 2), (5, 2, 3), (5, 3, 1))
# ---- Q43 circuit in a box of 190
def mir(ax, x): L(ax, (x, 2.15), (x, -.25), lw=1.8); [L(ax, (x, 2 - .26 * i), (x + .26, 1.78 - .26 * i), lw=1.2) for i in range(9)]; note(ax, x, 2.38, 'M', 16); note(ax, x, -.5, 'N', 16)
def cell(ax, s, top, bot, let):                                                  # s = -1: turned; top / bot: +1 arrow to the right; let = -1: letters turned
    T = lambda a, b: ((a if s > 0 else 190 - a) / 100, 1.9 - b / 100); ln = lambda *P: L(ax, *[T(*p) for p in P], lw=1.6)
    sq(ax, 0, 0, 1.9, 1.9, 1.6); ln((58, 57), (58, 26), (125, 26), (125, 59)); ln((107, 59), (143, 59)); ln((116, 77), (135, 77)); ln((125, 77), (125, 168), (58, 168), (58, 117)); ln((58, 57), (37, 58), (58, 73), (37, 88), (58, 102), (37, 116), (58, 117))
    for y, d in ((26, top), (168, bot)): x, yy = T(91, y); ax.add_patch(Polygon([(x - .1 * d, yy + .1), (x - .1 * d, yy - .1), (x + .1 * d, yy)], fc='black', ec='none', zorder=5))
    for t, y in (('P', 39), ('N', 94)): x, yy = T(142 if t == 'P' else 144, y); glyph(ax, x + (.02 * s), yy, t, .24, sx=let, weight='normal')
fig, ax = new(3.2, 3.1); cell(ax, 1, 1, -1, 1); mir(ax, 2.2); sv(fig, ax, '43_stem')
for i, a in enumerate(((-1, 1, -1, -1), (-1, -1, 1, 1), (-1, -1, 1, -1), (-1, 1, -1, 1))): fig, ax = new(2, 2); cell(ax, *a); sv(fig, ax, f'43_opt{i + 1}')
# ---- Q44 six-sided figure with dark parts
H6 = dict(t=(0, .79), r=(.68, .4), R=(.68, -.38), b=(0, -.79), l=(-.68, -.38), u=(-.68, .4))       # top, upper right, lower right, bottom, lower left, upper left
def hexf(ax, tri, dark, line, sx=1):
    P = lambda q: (1.2 + sx * (H6[q] if isinstance(q, str) else q)[0], 1.2 + (H6[q] if isinstance(q, str) else q)[1]); sq(ax, 0, 0, 2.4, 2.4, 1.7)
    [ax.add_patch(Polygon([P(q) for q in d], fc='black', ec='black', lw=1)) for d in dark]; L(ax, *[P(q) for q in 'trRblut'], lw=1.6); L(ax, *[P(q) for q in tri + tri[0]], lw=1.6); L(ax, *[P(q) for q in line], lw=1.6)
A = ('tRl', (('u', 't', 'l'), ('R', (.25, -.38), (.46, 0))), ('r', (.35, .19)))
fig, ax = new(3.4, 3.4); hexf(ax, *A); L(ax, (2.75, 2.65), (2.75, -.2), lw=1.8); [L(ax, (2.75, 2.45 - .28 * i), (3.05, 2.2 - .28 * i), lw=1.2) for i in range(9)]; note(ax, 2.75, 2.9, 'M', 16); note(ax, 2.75, -.45, 'N', 16); sv(fig, ax, '44_stem')
for i, (a, s) in enumerate((((('urb'), (('u', 'l', 'b'), ('t', (0, .4), 'r')), ('R', (.31, -.27))), 1), (('tRl', (('t', 'r', 'R'), ('l', 'R', 'b')), ('u', (-.35, .19))), 1), (A, -1), (('urb', (('b', (.32, -.21), 'R'),), ('l', (-.33, -.2))), 1))):
    fig, ax = new(2.4, 2.4); hexf(ax, *a, sx=s); sv(fig, ax, f'44_opt{i + 1}')
# ---- directions
q = .7071; Q_ = [(0, 0), (12, 0), (12 + 8 * q, -8 * q), (12 + 15 * q, -q), (12 + 4 * q, 10 * q)]
fig, ax = new(6, 4.4); [arr(ax, a, b) for a, b in zip(Q_, Q_[1:])]; L(ax, (12, 0), (15.5, 0), ls=D, lw=1, col='#777'); note(ax, 6, .9, '12 km', 13); note(ax, 13.2, -4, '8 km', 13); note(ax, 21.8, -4.2, '7 km', 13); note(ax, 20.6, 4.2, '11 km', 13); note(ax, 16.2, -1.2, '45°', 12, RED); ax.plot(0, 0, 'o', color=BLUE); note(ax, -.2, -1.2, 'Office', 14, BLUE); arr(ax, (2.5, 4.2), (2.5, 6.6)); note(ax, 2.5, 7.4, 'N', 14); note(ax, 13.6, 8, 'north-west', 12, BLUE); sv(fig, ax, '1_sol')
fig, ax = new(6, 4.6); T = lambda a, b: (a / 6, b / 6); P_ = dict(A=(0, 0), B=(35, 0), C=(0, 26), D=(15, 26), E=(15, 13), F=(35, 13))
[arr(ax, T(*P_[a]), T(*P_[b])) for a, b in ('AB', 'AC', 'CD', 'DE', 'EF')]; L(ax, T(35, 13), T(35, 0), col=RED, ls=D); [note(ax, *T(x, y), s, 12, BLUE) for x, y, s in ((17, -2, '35 m'), (-3.6, 13, '26 m'), (7.5, 28, '15 m'), (18.6, 20, '13 m'), (25, 15, '20 m'))]
[note(ax, *T(x, y), s, 14) for s, x, y in (('A', -2, -2), ('B', 37, -1.5), ('C', -2, 28), ('D', 17, 28), ('E', 12.6, 12), ('F', 37, 14.5))]; arr(ax, T(31, 21), T(31, 27)); note(ax, *T(31, 29), 'N', 14); sv(fig, ax, '38_sol')
# ---- data interpretation
tab(F('117_stem'), [['Type', 1989, 1990, 1991, 1992, 1993, 1994, 'Total'], ['P', 8, 20, 16, 17, 21, 6, 88], ['Q', 16, 10, 14, 12, 12, 14, 78], ['R', 21, 17, 16, 15, 13, 8, 90], ['S', 4, 6, 10, 16, 20, 31, 87], ['T', 25, 18, 19, 30, 14, 27, 133], ['Total', 74, 71, 75, 90, 80, 86, 476]], [1.1] + [.95] * 7)
tab(F('125_stem'), [['Centre', 'Total number of\nregistered voters', 'Percentage of people who voted\n(out of the registered voters)'], ['A', 4600, '78%'], ['B', 5400, '70%'], ['C', 6500, '85%']], [1.2, 2.7, 4.6], h=.62)
tab(F('127_stem'), [['Year', 2016, 2017, 2018, 2019, 2020], ['Males', 1050, 1200, 1250, 1300, 1400], ['Females', 900, 1000, 1020, 1100, 1200], ['Educated males', 850, 1000, 1100, 1150, 1200], ['Educated females', 600, 820, 950, 980, 1000]], [2.4] + [1.05] * 5)
pie2(F('131_stem'), [('Health', 95), ('Salaries', 79.2), ('Infrastructure', 84.7), ('Others', 65.3), ('Interest\non loans', 35.8)], names=True, size=(5.2, 5.2))
R_ = [['Aata Tea', 540, 395, 450, 425, 320, 510, 440, 310], ['Kolgate', 34, 57, 60, 42, 25, 60, 20, 70], ['Jmbuja Cement', 150, 155, 120, 125, 160, 135, 145, 170]]
fig, ax = new(9.6, 2.7); w0, w, h = 2.5, 1.1, .5; X_ = [0] + [w0 + w * i for i in range(9)]; tx = lambda x, y, s, b=0: ax.text(x, y, str(s), ha='center', va='center', fontsize=12, fontweight='bold' if b else 'normal')
[L(ax, (0 if i != 1 else w0, -h * i), (X_[-1], -h * i), lw=1.1) for i in range(6)]; [L(ax, (x, 0 if i % 2 == 1 or i == 0 else -h), (x, -5 * h), lw=1.1) for i, x in enumerate(X_)]
tx(w0 / 2, -h, 'Company', 1); [tx(w0 + w * (2 * i + 1), -h / 2, s, 1) for i, s in enumerate(('Mumbai', 'Uttarakhand', 'Rajasthan', 'Uttar Pradesh'))]; [tx(w0 + w * (i + .5), -1.5 * h, ('High', 'Low')[i % 2], 1) for i in range(8)]
[tx((X_[j] + X_[j + 1]) / 2, -(i + 2.5) * h, s, j == 0) for i, q_ in enumerate(R_) for j, s in enumerate(q_)]; sv(fig, ax, '132_stem')
tab(F('139_stem'), [['Year', 'Gross turnover\n(in ₹ crore)'], [2015, 13], [2016, 20], [2017, 15], [2018, 23], [2019, 25]], [1.3, 2.4], h=.6)
tab(F('148_stem'), [['Factory', 1985, 1986, 1987, 1988, 1989], ['P', 20, 15, 24, 13, 17], ['Q', 16, 23, 41, 20, 15], ['R', 14, 21, 30, 16, 12], ['S', 25, 17, 15, 12, 22], ['T', 40, 32, 39, 41, 35], ['Total', 115, 108, 149, 102, 101]], [1.2] + [1] * 5, title='Yearly production (in thousands) of scooters')
# ---- solution figures
fig, ax = new(3.6, 3.2); cyl(ax, 0, 1.2, 1.6, '', '8 cm'); note(ax, 0, .02, '20 cm²', 13, BLUE); note(ax, 0, -.7, 'V = 20 × 8 = 160 cm³', 12); sv(fig, ax, '103_sol')
fig, ax = new(4.6, 3.2); r = 1.1; C = (-2.35, .0); th = 14.5; dx, dy = math.cos(math.radians(th)), math.sin(math.radians(th)); b = 2.35 * dx; h_ = math.sqrt(b * b - (2.35 ** 2 - r * r)); E_, D_ = [(C[0] + t * dx, C[1] + t * dy) for t in (b - h_, b + h_)]; f = math.degrees(math.acos(r / 2.35)); F_ = cp(180 + f, r)
circ(ax, (0, 0), r); L(ax, C, D_); L(ax, C, F_, col=BLUE); L(ax, E_, D_, col=RED, lw=2.4); L(ax, (0, 0), F_, ls=D, lw=1); labels(ax, [(C[0] - .15, 0, 'C'), (E_[0] - .1, E_[1] + .2, 'E'), (D_[0] + .15, D_[1] + .12, 'D'), (F_[0] - .1, F_[1] - .18, 'F')]); note(ax, -1.8, .36, '11.25', 12); note(ax, .05, .38, '8.75', 13, RED); note(ax, -1.65, -.62, '15', 13, BLUE); note(ax, 0, -1.4, '15² = CE × 20', 12); sv(fig, ax, '105_sol')
fig, ax = new(6.2, 3); ball(ax, 0, .8, 1.2, ' '); note(ax, .1, .22, 'R = 3', 12, BLUE); arr(ax, (1.5, .8), (2.1, .8)); cube(ax, 2.9, .2, .8, 'a'); note(ax, 3.45, -.75, '27 cubes', 12); note(ax, 4.55, .7, '+', 18); ball(ax, 5.4, .7, .45, ' '); note(ax, 5.4, -.1, 'r = 1', 12, BLUE); sv(fig, ax, '106_sol')
fig, ax = new(5.6, 3); cub(ax, 1.8, 1, .8, 'l', 'b', 'h'); arr(ax, (2.8, .6), (3.4, .6)); cub(ax, 1.53, .75, 1.28, '0.85 l', '0.75 b', '1.6 h', x=4.5); sv(fig, ax, '110_sol')
fig, ax = new(4.4, 3.4); a, b, c = (0, 0), (4, 0), (1.3, 2.6); la, lb, lc = math.dist(b, c), math.dist(a, c), math.dist(a, b); s_ = la + lb + lc; I = ((la * a[0] + lb * b[0] + lc * c[0]) / s_, (la * a[1] + lb * b[1] + lc * c[1]) / s_); r = lc * 2.6 / s_
poly(ax, [a, b, c]); circ(ax, I, r, col=BLUE); L(ax, I, (I[0], 0), col=RED); [L(ax, I, p, ls=D, lw=.9) for p in (a, b, c)]; note(ax, I[0] + .42, .42, '8 cm', 12, RED); note(ax, 2, -.35, 'area = ½ × 125 × 8 = 500 cm²', 12); sv(fig, ax, '114_sol')
fig, ax = new(4, 3.2); poly(ax, [(0, 0), (3.2, 0), (0, 2.4)]); rmark(ax, 0, 0); note(ax, 1.6, -.25, '4k = 36', 12, BLUE); note(ax, -.65, 1.2, '3k = 27', 12, BLUE); note(ax, 2.3, 1.4, '5k = 45', 12, RED); note(ax, 1.6, -.7, '27 + 36 + 45 = 108 cm', 12); sv(fig, ax, '123_sol')
fig, ax = new(4.6, 3.2); cub(ax, 3.3, 2.1, 1.2, '11 m', '7 m', '4 m'); note(ax, 1.9, -.85, '2 (77 + 28 + 44) = 298 m²', 12); sv(fig, ax, '138_sol')
fig, ax = new(3.6, 2.8); hemi(ax, 0, 1.4, 'r = 18 cm'); note(ax, 0, -1.75, 'V = ⅔ πr³', 13); sv(fig, ax, '140_sol')
fig, ax = new(3.6, 3.6); sector(ax, 0, 0, 1.6, 72, '35 cm', '', 'shaded area = 770 cm²'); note(ax, .55, .42, '72°', 13); sv(fig, ax, '144_sol')
fig, ax = new(6, 2.6)
for x, (p, q1, q2) in zip((0, 3.6), ((8, 2, 7), (8, 5, 7))):
    k = 2.6 / p; X = (p * p + q1 * q1 - q2 * q2) / (2 * p); Yh = math.sqrt(q1 * q1 - X * X); P_ = [(x, 0), (x + 2.6, 0), (x + X * k, Yh * k)]; poly(ax, P_); note(ax, x + 1.3, -.25, f'{p} cm', 12, BLUE); note(ax, (P_[0][0] + P_[2][0]) / 2 - .32, Yh * k / 2 + .1, f'{q1}', 12, BLUE); note(ax, (P_[1][0] + P_[2][0]) / 2 + .15, Yh * k / 2 + .22, f'{q2}', 12, BLUE)
sv(fig, ax, '146_sol')
