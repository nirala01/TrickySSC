# Figures of set05 (28 June 2024 Shift 2): everything is redrawn.  python3 set05/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0))
# ---- Venn diagrams Q5, Q21
IN2 = [(0, 0, 1.3), (-.52, -.2, .38), (.52, -.2, .38)]; INX = [(0, 0, 1.3), (-.25, -.1, .4), (.25, -.1, .4)]
for n, S in ((5, (INX, VCH(), IN2, V3())), (21, (INX, IN2, VCH(), VALL()))): [venn(F(f'{n}_opt{i + 1}'), *s) for i, s in enumerate(S)]
# ---- mirror images Q6, Q31
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 6, 'MaGe4', [Z('4eGaM', {'G': U}), Z('4eGaM'), Z('4eGaM', {'4': U, 'e': U, 'a': U, 'M': B}), Z('e4GaM', {'e': N, '4': N})], gap=.8)
mirror(F, 31, 'MdF37A', [Z('A73FdM'), Z('A73FdM', {'A': B, '7': B, 'F': U, 'd': U}), Z('A73FdM', {'7': N, 'M': B}), Z('7A3FdM', {'7': N, 'F': N, 'M': B})], gap=.8)
# ---- dice
dice(F('10_stem'), (9, 5, 3), (9, 2, 4)); dice(F('30_stem'), ('C', 'A', 'B'), ('R', 'A', 'S'))
# ---- five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def sign(ax, x, y, k):
    if k in ('..', '::'): [ax.add_patch(Circle((x + a, y + b), .042, color='black')) for a in (-.09, .09) for b in ((0,) if k == '..' else (-.09, .09))]
    elif k == 'tri': ax.add_patch(Polygon([(x - .19, y + .17), (x - .19, y - .17), (x + .21, y - .17)], fc='none', ec='black', lw=1.6))
    elif k == 'oval': ax.add_patch(Ellipse((x, y), .46, .33, fc='none', ec='black', lw=1.6))
    elif k in ('star5', 'penta', 'diamond'): shape(ax, k, x, y, .2)
    elif k == 'one': circ(ax, (x, y), .16, lw=1.5); note(ax, x, y - .01, '1', 12)
    else: note(ax, x, y, k, 18)
def rows(n, S, O):
    fig, ax = boxed(5); [sign(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sign(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
b, z = '{{', 'ʓ'
rows(12, ((b, '::', '..', 'α', z), ('α', '..', b, z, '::'), (z, b, 'α', '::', '..'), ('::', 'α', z, '..', b)), (('..', z, '::', b, 'α'), ('α', '::', '..', b, z), (z, '::', b, 'α', '..'), ('..', b, '::', z, 'α')))
s, p, d, t, o = 'star5', 'penta', 'diamond', 'tri', 'oval'
rows(35, ((s, p, d, t, o), (p, s, d, t, o), (t, s, d, p, o), (t, s, d, o, p)), ((s, t, d, o, p), (s, p, d, t, o), (p, s, d, t, o), (t, p, d, o, s)))
P_, e, m, c = 'Π', '‼', '‰', '₵'
rows(47, ((P_, 'one', e, m, c), (c, 'one', P_, m, e), (c, m, 'one', P_, e), (e, m, c, P_, 'one')), (('one', m, e, P_, c), (e, P_, m, c, 'one'), (P_, c, m, e, 'one'), (c, e, 'one', m, P_)))
# ---- Q14 embedded figure
def emb(name, x0, y0, lines, circles=(), arcs=(), lab=''):
    fig, ax = new(2.4, 2.4 + (.3 if lab else 0)); T = lambda P: [((x - x0) / 100, -(y - y0) / 100) for x, y in P]; L(ax, *T([(x0, y0), (x0 + 241, y0), (x0 + 241, y0 + 241), (x0, y0 + 241), (x0, y0)]), lw=1.7)
    [L(ax, *T(q), lw=1.6) for q in lines]; [circ(ax, T([(x, y)])[0], r / 100, lw=1.6) for x, y, r in circles]; [L(ax, *arcp(*T([(x, y)])[0], r / 100, r / 100, a, b_), lw=1.6) for x, y, r, a, b_ in arcs]
    if lab: note(ax, 1.2, -2.62, lab, 15)
    sv(fig, ax, name)
emb('14_stem', 783, 14, [[(867, 158), (867, 63), (898, 94), (929, 63), (929, 158)]], lab='X')
emb('14_opt1', 851, 293, [[(881, 340), (1055, 340), (968, 490), (881, 340)], [(937, 437), (937, 341), (968, 373), (999, 341), (999, 437)], [(873, 437), (1041, 437)], [(873, 416), (873, 458)]], [(1058, 437, 17)])
emb('14_opt2', 845, 553, [[(864, 586), (1066, 586), (965, 728), (864, 586)], [(893, 626), (1038, 626), (977, 650), (1000, 679), (932, 679)], [(893, 586), (893, 626)], [(893, 586), (932, 626)]], arcs=[(965, 728, 44, 125, 415), (965, 728, 24, 125, 415)])
emb('14_opt3', 847, 812, [[(965, 835), (863, 1012), (1068, 1012), (965, 835)], [(954, 888), (979, 888)], [(966, 888), (966, 949)], [(933, 890), (966, 922), (998, 890)], [(941, 937), (941, 973), (966, 949), (988, 973), (988, 937)]])
emb('14_opt4', 849, 1071, [[(970, 1097), (867, 1257), (1073, 1257), (970, 1097)], [(970, 1097), (882, 1151), (935, 1151), (970, 1186), (1005, 1151), (1058, 1151), (970, 1097)], [(970, 1097), (970, 1290)]], [(970, 1215, 29)])
# ---- Q38 transparent sheet
fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 2.1, 2.2); L(ax, (1.05, 0), (1.05, 2.2)); arr(ax, (1.05, 1.1), (.05, 2.12)); arr(ax, (1.05, 1.1), (.07, .08)); sv(fig, ax, '38_stem')
UP, LO = ((1.05, 1.1), (.05, 2.12)), ((1.05, 1.1), (.07, .08))
for i, A in enumerate((((((.05, 2.12), (1, 1.16))), ((.05, .08), (1, 1.04))), (UP,), (LO,), (UP, LO))):
    fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 1.05, 2.2); L(ax, (1.05, 0), (2.1, 0), (2.1, 2.2), (1.05, 2.2), ls=D); [arr(ax, *q) for q in A]; sv(fig, ax, f'38_opt{i + 1}')
# ---- Q45 folded paper: quarter 63 x 105 (picture coordinates of the lower left quarter)
K = .0127; W, H = 63 * K, 105 * K
def quarter(ax, X0, Y0, sx, sy, tri=0, tx=1):                                    # sy = -1: turned over; tri = 1: triangle not turned over; tx = -1: triangle also turned left-right
    T = lambda a, b_: (X0 + (a if sx > 0 else 63 - a) * K, Y0 + ((105 - b_) if sy > 0 else b_) * K); ln = lambda *Q: L(ax, *[T(*k) for k in Q], lw=1.6)
    ln((20, 26), (30, 37), (20, 48), (10, 37), (20, 26)); ln((25, 90), (33, 90), (33, 74), (41, 74), (29, 58), (17, 74), (25, 74), (25, 90))
    Q = [(40, 33), (40, 52), (58, 52)]; Q = [(a, 85 - b_) for a, b_ in Q] if tri else Q; Q = [(98 - a, b_) for a, b_ in Q] if tx < 0 else Q; ln(*Q, Q[0])
fig, ax = new(6, 3.6); sq(ax, 0, 0, 2 * W, 2 * H, 1.6); X = 2.1; sq(ax, X, 0, W, 2 * H, 1.6); L(ax, (X + W, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4)
ax.add_patch(FancyArrowPatch((X + 1.35 * W, 1.4), (X + .6 * W, 1.4), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=15, lw=1.4, color='black'))
X = 4.2; sq(ax, X, 0, W, H, 1.6); L(ax, (X, H), (X, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4); L(ax, (X + W, H), (X + W, 2 * H), ls=D, lw=1.1)
ax.add_patch(FancyArrowPatch((X + .7 * W, H + .4), (X + .72 * W, H - .22), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black')); quarter(ax, X, 0, 1, 1); sv(fig, ax, '45_stem')
def full(i, tri=0, tx=1, up=False):
    fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1, 1); quarter(ax, W, 0, -1, 1)
    if not up: quarter(ax, 0, H, 1, -1, tri, tx); quarter(ax, W, H, -1, -1, tri, tx)
    else:                                                                        # choice 3: the upper arrows point up
        for s_, X0 in ((1, 0), (-1, W)):
            T = lambda a, b_: (X0 + (a if s_ > 0 else 63 - a) * K, H + b_ * K)
            for Q in ([(20, 26), (30, 37), (20, 48), (10, 37), (20, 26)], [(40, 33), (40, 52), (58, 52), (40, 33)], [(25, 58), (33, 58), (33, 74), (41, 74), (29, 90), (17, 74), (25, 74), (25, 58)]): L(ax, *[T(*k) for k in Q], lw=1.6)
    sv(fig, ax, f'45_opt{i}')
full(1, tri=1); full(2, tx=-1); full(3, up=True); full(4)
# ---- Q48 cylinder with arrows and a zigzag line
def can(ax, zig, up, top, bot, x=0, y=0):                                        # +1 = right side / arrow to the right, -1 = left
    r, e_, h = .75, .21, 2.24; X = lambda s_, a: x + s_ * a
    for yy, s_ in ((y + h, top), (y, bot)):
        ax.add_patch(Ellipse((x, yy), 2 * r, 2 * e_, fc='none', ec='black', lw=1.5)); L(ax, (X(-s_, r), yy), (X(s_, .32), yy), lw=1.4)
        for a in (.32, .46, .59): q = e_ * math.sqrt(1 - (a / r) ** 2); L(ax, (X(s_, a), yy - q), (X(s_, a), yy + q), lw=1.4)
    [L(ax, (x + s_ * r, y), (x + s_ * r, y + h), lw=1.5) for s_ in (-1, 1)]
    L(ax, *[(X(zig, r if k % 2 == 0 else .08), y + h - .05 - k * .357) for k in range(7)], lw=1.5); c_ = X(-zig, .2)
    for yy, s_ in ((y + 1.45, up), (y + .7, -up)): arr(ax, (c_ - .3 * s_, yy), (c_ + .32 * s_, yy), 13, 1.5)
fig, ax = new(3.4, 3.2); can(ax, 1, 1, -1, 1); L(ax, (1.1, 2.3), (1.1, -.05), lw=2); [L(ax, (1.1, 2.3 - .26 * i), (1.34, 2.05 - .26 * i), lw=1.2) for i in range(9)]; note(ax, 1.14, 2.55, 'M', 16); note(ax, 1.12, -.32, 'N', 16); note(ax, 2.1, 1.1, '?', 26); sv(fig, ax, '48_stem')
for i, q in enumerate(((-1, 1, 1, 1), (-1, -1, 1, -1), (1, 1, 1, -1), (1, -1, -1, -1))): fig, ax = new(1.7, 2.7); can(ax, *q); sv(fig, ax, f'48_opt{i + 1}')
# ---- directions
path(F('34_sol'), [(0, 0), (0, 9), (4, 9), (4, -1)], ['9 km', '4 km', '10 km'], start='A', end='C', soff=(-.6, -.2), eoff=(.6, -.2), sides=[1, 1, 1])
path(F('49_sol'), [(0, 0), (0, 17), (9, 17), (9, 0)], ['17 km', '9 km', '17 km'], start='Start', end='End', soff=(-1.6, -.9), eoff=(1.4, -.9), back='9 km', boff=(0, .9, 'center'), sides=[1, 1, 1])
# ---- data interpretation
tab(F('105_stem'), [['City', 'MBA', 'Science', 'Engineering', 'Medicine', 'MCA', 'Total'], ['A', 1200, 2560, 4520, 1100, 960, 10340], ['B', 1350, 2650, 5100, 1050, 850, 11000], ['C', 1250, 2640, 4580, 1120, 750, 10340], ['D', 1960, 1250, 3500, 1850, 1600, 10160], ['E', 1200, 2100, 3500, 1960, 1540, 10300], ['Total', 6960, 11200, 21200, 7080, 5700, 52140]], [.9, .95, 1.25, 1.75, 1.45, .95, 1])
tab(F('114_stem'), [['College', 'Total number\nof employees', 'Percentage of\nfemale employees', 'Percentage of\nmale employees'], ['A', 700, '35%', '65%'], ['B', 550, '30%', '70%'], ['C', 600, '40%', '60%'], ['D', 800, '55%', '45%']], [1.2, 2, 2.4, 2.3], h=.56)
tab(F('115_stem'), [['City', 'Population\n(in hundreds)', 'Men : Women'], ['A', 2340, '1 : 2'], ['B', 900, '3 : 1'], ['C', 1510, '3 : 2'], ['D', 2010, '2 : 3'], ['E', 1750, '4 : 3']], [1, 2, 2], h=.54)
tab(F('121_stem'), [['Year', 'Jackfruit', 'Mango', 'Butter fruit'], [2018, '35,000', '40,000', '55,000'], [2019, '38,000', '48,000', '58,000'], [2020, '42,000', '52,000', '62,000'], [2021, '45,000', '55,000', '65,000'], [2022, '48,000', '58,000', '68,000']], [1, 1.5, 1.4, 1.8])
tab(F('122_stem'), [['Category', '2019', '2020'], ['Raw material', 5000, 6000], ['Power and fuel', 10000, 12000], ['Salary and wages', 8000, 12000], ['Advertising', 10000, 20000]], [2.5, 1.2, 1.2])
tab(F('140_stem'), [['Year', 'P', 'Q', 'R', 'S', 'T'], [2010, 1020, 1418, 1630, 1740, 1580], [2011, 1260, 1390, 1460, 1530, 1620], [2012, 1120, 1765, 1480, 1515, 1640], [2013, 1465, 1555, 1746, 1418, 1545]], [.9] + [.95] * 5, title='Number of eggs produced by the farms')
tab(F('145_stem'), [['Age', '25-30', '31-50', '51+'], ['Classical', 2, 9, 16], ['Pop', 10, 16, 8], ['Hip-Hop', 4, 7, 6], ['Rock', 14, 17, 14], ['Ambient', 7, 13, 20], ['Total', 37, 62, 64]], [1.5, 1, 1, 1])
# ---- solution figures
fig, ax = new(5, 3.6); ball(ax, 0, 0, .65); ball(ax, 2.7, .5, 1.46); note(ax, 0, -.95, 'radius r', 12, BLUE); note(ax, 0, -1.3, 'area = 1', 12); note(ax, 2.7, -1.3, 'radius 2.25 r, area = 5.0625', 12); sv(fig, ax, '109_sol')
fig, ax = new(4.6, 2.5); q = [(0, 0), (4.4, 0), (1.5, 1.9)]; poly(ax, q); note(ax, 2.2, -.28, '22', 13, BLUE); note(ax, .5, 1.1, '12', 13, BLUE); note(ax, 3.2, 1.2, 'm', 13, RED); note(ax, 2.2, -.7, '22 − 12 < m < 22 + 12', 12); sv(fig, ax, '111_sol')
fig, ax = new(3.4, 3.4); cyl(ax, 0, 1.2, 2.6, '7 cm', ''); note(ax, 0, 1.2, 'CSA = 2200', 12); note(ax, 0, -.75, 'top + bottom = 154 + 154', 12, BLUE); sv(fig, ax, '112_sol')
fig, ax = new(5.6, 3.6); ax.add_patch(Circle((0, 1), 1.25, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Circle((0, 1), .75, fc='white', ec='black', lw=1.3, ls=D)); L(ax, (0, 1), (cp(40, 1.25)[0], 1 + cp(40, 1.25)[1]), col=RED); L(ax, (0, 1), (-.75, 1), col=BLUE); note(ax, 0, -.6, 'R = 5 cm, r = 3 cm', 12, BLUE); arr(ax, (1.5, 1), (2.2, 1)); cone_(ax, 3.7, .8, 2.5, '5 cm', 'h'); sv(fig, ax, '118_sol')
fig, ax = new(3.6, 3.6); sector(ax, 0, 0, 1.6, 135, '14 cm', '', 'shaded area = 231 cm²'); note(ax, .15, .45, '135°', 13); sv(fig, ax, '119_sol')
fig, ax = new(3.4, 3.2); cyl(ax, 0, 1.2, 1.9, '7 cm', '9 cm'); note(ax, 0, .85, '396 cm²', 12); sv(fig, ax, '137_sol')
fig, ax = new(3.2, 3.2); ball(ax, 0, 0, 1.4, ' '); note(ax, .7, -.25, 'r = √42', 13, BLUE); note(ax, 0, -1.7, 'area = 528 cm²', 12); sv(fig, ax, '141_sol')
fig, ax = new(3.8, 3.8); r = 1.75; k = r / 7; y = k * math.sqrt(48); circ(ax, (0, 0), r); L(ax, (-r, 0), (r, 0)); L(ax, (k, y), (k, -y), col=RED); L(ax, (0, 0), (k, y), col=BLUE); rmark(ax, k, 0, .14); ax.add_patch(Circle((0, 0), .035, color='black'))
labels(ax, [(-r - .17, 0, 'A'), (r + .17, 0, 'B'), (k + .17, -.17, 'C'), (k, y + .18, 'P'), (k, -y - .18, 'Q'), (-.12, -.17, 'O')]); note(ax, -.95, -.2, 'AC = 8', 12, BLUE); note(ax, 1.1, -.2, 'BC = 6', 12, BLUE); note(ax, -.12, .85, '7', 13, BLUE); txt(ax, k + .1, .95, '4√3', 13, RED); sv(fig, ax, '142_sol')
fig, ax = new(4.4, 2.4); q = [(0, 0), (3.6, 0), (1.3, 1.65)]; poly(ax, q); note(ax, 1.8, -.28, '12', 13, BLUE); note(ax, .42, 1, '7', 13, BLUE); note(ax, 2.7, 1.05, 'x', 13, RED); note(ax, 1.8, -.7, '5 < x < 19: 13 whole numbers', 12); sv(fig, ax, '148_sol')
