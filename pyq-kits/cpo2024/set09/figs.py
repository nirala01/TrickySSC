# Figures of set09 (29 June 2024 Shift 3): everything is redrawn.  python3 set09/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6, **k): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0, **k))
# ---- Q3 cut shape in a quarter of 1 x 1 (y down)
SH = [(53, 37), (97, 32), (96, 65), (101, 103), (88, 104), (84, 87), (75, 89), (77, 105), (66, 104), (64, 87), (34, 90), (33, 66), (57, 70), (60, 53), (53, 37)]
SH = [(a / 140, b / 140) for a, b in SH]
def cutq(ax, X, Y, sx=1, sy=1, rot=0):                                            # X, Y = lower left corner of the quarter; rot = 1: turned a quarter clockwise
    P = [(1 - b, a) for a, b in SH] if rot else SH; L(ax, *[(X + (a if sx > 0 else 1 - a), Y + 1 - (b if sy > 0 else 1 - b)) for a, b in P], lw=1.6)
fig, ax = new(6.6, 2.2); sq(ax, 0, 0, 2, 2, 1.8); L(ax, (0, 1), (2, 1), ls=D); arr(ax, (1.7, 1.25), (1.7, .55)); X = 2.6; sq(ax, X, 0, 2, 1, 1.8); L(ax, (X, 1), (X, 2), (X + 2, 2), (X + 2, 1), ls=D); L(ax, (X + 1, 0), (X + 1, 1), ls=D); arr(ax, (X + 1.4, .5), (X + .6, .5))
X = 5.2; sq(ax, X, 0, 1, 1, 1.8); L(ax, (X, 1), (X, 2), (X + 2, 2), (X + 2, 0), (X + 1, 0), ls=D); L(ax, (X + 1, 1), (X + 2, 1), ls=D); cutq(ax, X, 0); sv(fig, ax, '3_stem')
for i, (ul, ur, ll, lr) in enumerate((((1, -1), (-1, -1), (1, 1), (-1, 1)), ((1, 1), (-1, 1), (1, 1), (-1, 1)), ((1, -1), (1, -1), (1, 1), (1, 1)), ((1, -1), (1, 1, 1), (1, 1), (-1, 1)))):
    fig, ax = new(2.2, 2.2); sq(ax, 0, 0, 2, 2, 2); cutq(ax, 0, 1, *ul); cutq(ax, 1, 1, *ur); cutq(ax, 0, 0, *ll); cutq(ax, 1, 0, *lr); sv(fig, ax, f'3_opt{i + 1}')
# ---- Q10 paper 2 x 2 folded once
def up3(ax, x, y): L(ax, (x - .17, y + .36), (x + .17, y + .36), (x, y + .07), (x - .17, y + .36), lw=1.5); circ(ax, (x, y - .06), .13, lw=1.5)      # triangle on its point, circle under it
def dn3(ax, x, y): L(ax, (x - .17, y - .36), (x + .17, y - .36), (x, y - .07), (x - .17, y - .36), lw=1.5); circ(ax, (x, y + .06), .13, lw=1.5)
bar = lambda ax, x, w=.48: sq(ax, x - w / 2, .9, w, .2, 1.5)
def col3(ax, x): up3(ax, x, 1.5); bar(ax, x); dn3(ax, x, .5)
fig, ax = new(6, 2.2); sq(ax, 0, 0, 2, 2, 1.7); X = 2.6; sq(ax, X, 0, 1, 2, 1.7); L(ax, (X + 1, 2), (X + 2, 2), (X + 2, 0), (X + 1, 0), ls=D); arr(ax, (X + 1.4, 1), (X + .6, 1)); X = 5.2; sq(ax, X, 0, 1, 2, 1.7); col3(ax, X + .5); sv(fig, ax, '10_stem')
for i in range(4):
    fig, ax = new(2.2, 2.2); sq(ax, 0, 0, 2, 2, 1.8)
    if i == 1: col3(ax, .5); col3(ax, 1.5)
    if i == 0: [(up3(ax, x, 1.5), dn3(ax, x, .5)) for x in (.4, 1.6)]; bar(ax, 1)
    if i > 1: up3(ax, 1, 1.5); dn3(ax, 1, .5); [bar(ax, x, w) for x, w in (((1, 1),) if i == 2 else ((.4, .48), (1.6, .48)))]
    sv(fig, ax, f'10_opt{i + 1}')
# ---- Q21 quarter 41 x 69 (picture coordinates of the lower left quarter, y down)
K = .02; W, H = 41 * K, 69 * K
def q21(ax, X0, Y0, sx, up=0, kind=''):                                            # sx = -1: turned left-right; up: upper half (turned over); kind t: triangle not turned over, s: star under the circle, m: triangle turned left-right
    T = lambda a, b: (X0 + (a if sx > 0 else 41 - a) * K, Y0 + (69 - b) * K); f = (lambda b: 69 - b) if up else (lambda b: b)
    tri = [(6, 48), (6, 63), (20, 63), (6, 48)]
    if up: tri = [(a, b - 42) for a, b in tri] if kind == 't' else [(26 - a, f(b)) for a, b in tri] if kind == 'm' else [(a, f(b)) for a, b in tri]
    c, s = ((11, 42), (28, 50)) if kind == 's' else ((11, f(22)), (28, f(33)))
    L(ax, *[T(*p) for p in tri], lw=1.5); circ(ax, T(*c), 6.5 * K, lw=1.5); ax.add_patch(Polygon(star(*T(*s), 4, 8 * K, 2.6 * K), fc='none', ec='black', lw=1.4))
fig, ax = new(6, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.7); X = 2.2; sq(ax, X, 0, W, 2 * H, 1.7); L(ax, (X + W, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D); arr(ax, (X + 1.4 * W, 1.3), (X + .6 * W, 1.3), connectionstyle='arc3,rad=.45')
X = 4.4; sq(ax, X, 0, W, H, 1.7); L(ax, (X, H), (X, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D); L(ax, (X + W, H), (X + W, 2 * H), ls=D, lw=1.1); arr(ax, (X + .72 * W, H + .42), (X + .72 * W, H - .28), connectionstyle='arc3,rad=.45'); q21(ax, X, 0, 1); sv(fig, ax, '21_stem')
for i, k in enumerate(('', 't', 's', 'm')): fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); q21(ax, 0, 0, 1); q21(ax, W, 0, -1); q21(ax, 0, H, 1, 1, k); q21(ax, W, H, -1, 1, k); sv(fig, ax, f'21_opt{i + 1}')
# ---- Q27 transparent sheet 106 x 110 (picture coordinates)
def sheet(n, stem, O):
    k = .02; T = lambda p: (p[0] * k, 2.2 - p[1] * k)
    fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 2.12, 2.2); L(ax, (1.06, 0), (1.06, 2.2)); [arr(ax, T(a), T(b)) for a, b in stem]; sv(fig, ax, f'{n}_stem')
    for i, S in enumerate(O): fig, ax = new(2.2, 2.3); sq(ax, 0, 0, 1.06, 2.2); L(ax, (1.06, 0), (2.12, 0), (2.12, 2.2), (1.06, 2.2), ls=D); [arr(ax, T(a), T(b)) for a, b in S]; sv(fig, ax, f'{n}_opt{i + 1}')
lf = ((52, 108), (2, 57))
sheet(27, (lf, ((104, 55), (55, 3))), ((((2, 3), (51, 53)), lf), (((51, 3), (2, 55)), ((2, 57), (51, 107))), (((2, 55), (51, 3)), lf), (((51, 53), (2, 3)), lf)))
# ---- mirror images Q13, Q43, Q50
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 13, 'hYRawK', [Z('KwaRYh'), Z('KwaRYh', {'w': U, 'a': U}), Z('KwaRYh', {'R': U, 'Y': U, 'h': U}), Z('KwaYRh', {'R': N})], gap=.85)
mirror(F, 43, 'Gry4d7', [Z('74dyrG', {'4': N, 'd': N}), Z('7d4yrG', {'7': U, 'G': N}), Z('7d4yrG'), Z('74dyrG', {'7': U, '4': U, 'd': B, 'y': U, 'r': U})], gap=.85)
mirror(F, 50, 'Yh4g7b', [Z('b7g4hY'), Z('b7g4hY', {'h': N}), Z('b7g4hY', {'4': U}), Z('b7g4hY', {'g': N})], gap=.85)
# ---- five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def rows(n, S, O):
    sg = lambda ax, x, y, k: ax.text(x, y, k, ha='center', va='center', fontsize=17, fontweight='bold')
    fig, ax = boxed(5); [sg(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sg(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
rows(17, ('YAXKD', 'XYKDA', 'KXDAY', 'DKAYX'), ('YAXKD', 'AXKDY', 'ADYXK', 'ADYKX'))
rows(48, ('µ%#x!', 'x#µ!%', '!µx%#', '%x!#µ'), ('#%µx!', '#!%µx', 'µx#%!', '!#%µx'))
# ---- Q41 letters M, A and two arrows; 1 = as it is, -1 = upside down (M, upper right arrow, lower left arrow, A)
def four(ax, x0, m, r, l, a):
    glyph(ax, x0 + .3, 1.3, 'M', .32, sy=m, weight='normal'); glyph(ax, x0 + 1.3, .3, 'A', .32, sy=a, weight='normal')
    for x, y, d in ((1.3, 1.3, r), (.3, .3, l)): ax.add_patch(FancyArrowPatch((x0 + x, y - .16 * d), (x0 + x, y + .16 * d), arrowstyle='->', mutation_scale=14, lw=1.6, color='black', shrinkA=0, shrinkB=0))
fig, ax = boxed(5); [four(ax, 1.6 * i, *s) for i, s in enumerate(((1, 1, 1, 1), (1, 1, 1, -1), (1, 1, -1, -1), (-1, 1, -1, -1)))]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, '41_stem')
for i, s in enumerate(((-1, 1, -1, -1), (-1, -1, 1, -1), (-1, -1, -1, -1), (1, 1, -1, -1))): fig, ax = boxed(1, size=(1.9, 1.9)); four(ax, 0, *s); sv(fig, ax, f'41_opt{i + 1}')
# ---- Venn diagrams Q36
for i, S in enumerate((V3(), VALL(), [(0, 0, 1.3), (-.52, -.2, .38), (.52, -.2, .38)], VCH())): venn(F(f'36_opt{i + 1}'), *S)
# ---- Q47 curved arrow with a hook: box 2.73, arc and hook can be turned separately (y up from the centre of the box)
from scipy.interpolate import splprep, splev
HK = [(-13, 13), (-11, 20), (0, 22), (9, 18), (9, 9), (0, 0), (-9, -8), (-10, -18), (-3, -25), (7, -25)]
def hook(ax, a, h):
    sq(ax, 0, 0, 2.73, 2.73, 1.6); T = lambda x, y: (1.365 + a[0] * x / 100, 1.365 + a[1] * y / 100); P = arcp(.22, .16, .68, .58, 90, 270); L(ax, *[T(100 * x, 100 * y) for x, y in P], lw=1.6)
    tip = T(22, 74); d = a[0]; ax.add_patch(Polygon([(tip[0], tip[1] + .06), (tip[0], tip[1] - .06), (tip[0] + .13 * d, tip[1])], fc='black', ec='none'))
    j = T(22, -42); H_ = [(j[0] + h[0] * x * 1.25 / 100, j[1] + h[1] * y * 1.25 / 100) for x, y in HK]; tck, _ = splprep(list(zip(*H_)), s=0); xs, ys = splev([i / 80 for i in range(81)], tck); L(ax, *zip(xs, ys), lw=1.6)
    e = H_[-1]; ax.add_patch(Polygon([(e[0], e[1] + .06), (e[0], e[1] - .06), (e[0] + .13 * h[0], e[1])], fc='black', ec='none'))
fig, ax = new(3.5, 3.1); hook(ax, (1, 1), (1, 1)); L(ax, (3.1, 3), (3.1, -.3), lw=1.8); [L(ax, (3.1, 2.8 - .3 * i), (3.4, 2.55 - .3 * i), lw=1.2) for i in range(10)]; note(ax, 3.1, 3.25, 'M', 16); note(ax, 3.1, -.55, 'N', 16); sv(fig, ax, '47_stem')
for i, (a, h) in enumerate((((-1, 1), (-1, 1)), ((-1, -1), (1, 1)), ((1, -1), (1, 1)), ((1, -1), (1, -1)))): fig, ax = new(2.3, 2.3); hook(ax, a, h); sv(fig, ax, f'47_opt{i + 1}')
# ---- Q79 four signs in circles
fig, ax = new(7.4, 2); R = 1
for i, k in enumerate('abcd'):
    x = 3 * i; cl = Circle((x, 0), R, transform=ax.transData); g = []; ln = lambda *P, lw=1.3: g.extend(ax.plot(*zip(*P), color='black', lw=lw))
    if k == 'a':
        [ln((x - 1, y / 5), (x + 1, y / 5)) for y in range(-5, 6)]; [ln((x + u / 2.5 + (.2 if j % 2 else 0), -1 + j * .2), (x + u / 2.5 + (.2 if j % 2 else 0), -.8 + j * .2)) for j in range(10) for u in range(-3, 4)]
    if k == 'b': g += [ax.add_patch(Circle((x + .48 * u + (.24 if j % 2 else 0), .42 * j), .15, fc='black', ec='none')) for j in range(-2, 3) for u in range(-3, 4)]
    if k == 'c': [ln((x, 0), (x + math.cos(math.radians(t)), math.sin(math.radians(t))), lw=2) for t in (90, 210, 330)]
    if k == 'd': g += [ax.add_patch(Rectangle((x + .67 * u - s, .67 * v - s), 2 * s, 2 * s, fc=('black' if m % 2 else 'white'), ec='black', lw=.6)) for u in (-1, 0, 1) for v in (-1, 0, 1) for m, s in enumerate((.32, .24, .16, .08))]
    [q.set_clip_path(cl) for q in g]; circ(ax, (x, 0), R, lw=2); note(ax, x - 1.3, .8, f'({k})', 14)
sv(fig, ax, '79_stem')
# ---- data interpretation
pie2(F('106_stem'), [('Jan-Mar', 150), ('Apr-Jun', 210), ('Jul-Sep', 170), ('Oct-Dec', 190)], title='Movies released', suf='')
tab(F('107_stem'), [['Village', 'Total available votes\n(in thousands)', 'Votes polled\n(in %)', 'Valid votes\n(in %)'], ['P', 40, 80, 90], ['Q', 50, 90, 80], ['R', 60, 75, 80], ['S', 80, 80, 85]], [1.2, 2.7, 1.8, 1.8], h=.56)
pie2(F('126_stem'), [('Rent', 15), ('Groceries', 20), ('Education', 25), ('Medicines', 12), ('Electricity', 10), ('Savings', 18)], title='Expenditure per month', suf='%')
bars(F('128_stem'), ['W', 'X', 'Y', 'Z'], [('2020', [40, 30, 35, 45]), ('2021', [25, 45, 30, 20]), ('2022', [15, 5, 35, 25])], 50, 5, xl='Companies', yl='', title='Production of cement (in lakh tonnes)', w=.25, lab=False, cols=('white', 'black', '#8fa9d8'))
tab(F('131_stem'), [['Score', 'Frequency'], [15, 2], [18, 3], [21, 4], [22, 1], [19, 5], [23, 1], [24, 2]], [1.7, 1.7], bold0=False)
tab(F('133_stem'), [['Type', 1989, 1990, 1991, 1992, 1993, 1994, 'Total'], ['P', 8, 20, 16, 17, 21, 6, 88], ['Q', 16, 10, 14, 12, 12, 14, 78], ['R', 21, 17, 16, 15, 13, 8, 90], ['S', 4, 6, 10, 16, 20, 31, 87], ['T', 25, 18, 19, 30, 14, 27, 133], ['Total', 74, 71, 75, 90, 80, 86, 476]], [1.1] + [.95] * 7)
tab(F('134_stem'), [['Year', 'P', 'Q', 'R', 'S', 'T', 'U'], [2016, 220, 230, 250, 280, 240, 260], [2017, 310, 300, 320, 340, 330, 350], [2018, 400, 380, 410, 420, 440, 430], [2019, 450, 350, 380, 420, 410, 430], [2020, 420, 430, 410, 440, 400, 420]], [1.2] + [.95] * 6, title='Number of mobile phones sold by six show rooms')
# ---- solution figures: directions
def walk(n, P, k, lab, pts, net, north, size):
    T = lambda x, y: (x * k, y * k); fig, ax = new(*size); [arr(ax, T(*a), T(*b)) for a, b in zip(P, P[1:])]; [note(ax, *T(x, y), s, 12, BLUE) for x, y, s in lab]; [note(ax, *T(x, y), s, 14) for x, y, s in pts]
    a, b, t, x, y = net; L(ax, T(*a), T(*b), col=RED, ls=D); note(ax, *T(x, y), t, 12, RED); arr(ax, T(*north), T(north[0], north[1] + 3)); note(ax, *T(north[0], north[1] + 3.8), 'N', 14); return fig, ax, T
fig, ax, T = walk(8, [(0, 5), (8, 5), (8, -4), (-7, -4)], .3, ((4, 5.8, '8 km'), (9.3, .5, '9 km'), (1, -4.9, '15 km'), (1.2, 2.4, '5 km')), ((-.8, 5.6, 'A'), (-1, .4, 'Z'), (-7.8, -4, 'B')), ((0, 0), (-7, -4), 'south-west', -5.8, -1), (-6, 2), (5.6, 4)); L(ax, T(0, 5), T(0, 0), ls=D, col='#777'); ax.plot(*T(0, 0), 'o', color=BLUE); sv(fig, ax, '8_sol')
fig, ax, T = walk(22, [(0, 0), (0, 10), (3, 10), (3, -5), (-5, -5), (-5, 0)], .24, ((-1.7, 5.5, '10 km'), (1.5, 10.8, '3 km'), (4.7, 3, '15 km'), (-1, -6, '8 km'), (-6.5, -2.5, '5 km')), ((.9, -.2, 'A'), (-5.7, .8, 'P')), ((-5, 0), (0, 0), '5 km east', -2.6, -1.1), (-6, 6.5), (4.6, 4.8)); ax.plot(*T(0, 0), 'o', color=BLUE); sv(fig, ax, '22_sol')
# ---- solution figures: geometry and mensuration
fig, ax = new(3.8, 4); a = 1.4; P_ = [cp(t, 2 * a / 1.732 * 1) for t in (90, 210, 330)]; R_ = 2 * a / 1.732; ax.add_patch(Circle((0, 0), R_, fc=FILL, ec='black', lw=1.5)); ax.add_patch(Circle((0, 0), R_ / 2, fc='white', ec=BLUE, lw=1.5)); L(ax, *P_, P_[0]); L(ax, (0, 0), (0, -R_ / 2), col=BLUE); L(ax, (0, 0), P_[2], col=RED); note(ax, -.14, -.42, 'r', 13, BLUE); note(ax, .5, -.12, 'R', 13, RED); note(ax, 0, -1.05, '18 cm', 12); note(ax, 0, -1.95, 'R² − r² = 9² = 81', 12); sv(fig, ax, '104_sol')
fig, ax = new(5, 3); m = math.radians(43); d = 2; R0 = (0, 0); S0 = (d, 0); Q0 = (d * math.cos(math.radians(94)), d * math.sin(math.radians(94))); P0 = (-1.5, 0); poly(ax, [P0, R0, Q0]); L(ax, R0, S0, Q0, col=BLUE); L(ax, R0, Q0); labels(ax, [(-1.65, -.1, 'P'), (0, -.2, 'R'), (2.15, -.1, 'S'), (Q0[0], Q0[1] + .18, 'Q')]); note(ax, -.36, .24, '86°', 12, RED); note(ax, .3, .24, '94°', 12); note(ax, 1.5, .18, '43°', 12, BLUE); note(ax, .2, 1.38, '43°', 12, BLUE)
L(ax, (-.17, 1), (.03, 1.02), lw=1.5); L(ax, (1, -.1), (1, .1), lw=1.5); sv(fig, ax, '111_sol')
fig, ax = new(3.6, 3.6); k = .14; hd = (8 - 6) / 2; r = 7.6; dd = math.sqrt(r * r - 49); L0 = (1, -dd)                                          # AB horizontal under the centre, L 1 from its middle
dist = lambda t: (-(L0[0] * math.cos(t) + L0[1] * math.sin(t)) + math.sqrt((L0[0] * math.cos(t) + L0[1] * math.sin(t)) ** 2 + 48)); t = min((abs(dist(math.radians(u / 10)) - 5), u / 10) for u in range(1800, 3600))[1]; D_ = (L0[0] + 5 * math.cos(math.radians(t)), L0[1] + 5 * math.sin(math.radians(t))); C_ = (L0[0] - 9.6 * math.cos(math.radians(t)), L0[1] - 9.6 * math.sin(math.radians(t))); T = lambda p: (p[0] * k, p[1] * k)
circ(ax, (0, 0), r * k); L(ax, T((-7, -dd)), T((7, -dd))); L(ax, T(C_), T(D_), col=BLUE); labels(ax, [(-7.8 * k, -dd * k - .05, 'A'), (7.8 * k, -dd * k - .05, 'B'), (C_[0] * k * 1.13, C_[1] * k * 1.13, 'C'), (D_[0] * k * 1.13, D_[1] * k * 1.13, 'D'), (L0[0] * k + .16, L0[1] * k - .16, 'L')]); note(ax, -3.4 * k, -dd * k - .16, '8', 13); note(ax, 4.6 * k, -dd * k + .13, '6', 13)
note(ax, (L0[0] + D_[0]) / 2 * k - .14, (L0[1] + D_[1]) / 2 * k - .02, '5', 13, BLUE); note(ax, (L0[0] + C_[0]) / 2 * k + .24, (L0[1] + C_[1]) / 2 * k + .05, '9.6', 13, RED); note(ax, 0, -1.45, '8 × 6 = 5 × CL', 12); sv(fig, ax, '115_sol')
fig, ax = new(3.6, 3.4); cone_(ax, 0, 1.3, 1.5, 'r = √7 k', '', ll='4k'); note(ax, -.2, .6, '3k', 13, BLUE); note(ax, 0, -1.05, '(4k)² − (3k)² = 7k²', 12); sv(fig, ax, '146_sol')
fig, ax = new(6.4, 3.4); sq(ax, 0, .3, 2, 1.2, fc=FILL); note(ax, 1, .08, '60 cm', 12, BLUE); note(ax, -.56, .9, '36 cm', 12, BLUE); arr(ax, (2.3, .9), (2.9, .9)); cyl(ax, 4.2, .85, 1.1, '', '36'); note(ax, 4.2, -.5, 'around: 60', 12); cyl(ax, 6.5, .5, 1.85, '', '60'); note(ax, 6.5, -.5, 'around: 36', 12); sv(fig, ax, '150_sol')
fig, ax = new(5.4, 2.4)
for x, c, col, s in ((0, 3.0, 'black', '3.0: possible'), (3.9, 2.2, RED, '2.2: a line, no triangle')):
    X = (36 + 3.8 ** 2 - c * c) / 12; Y = math.sqrt(max(0, 3.8 ** 2 - X * X)); q = .5; P_ = [(x, 0), (x + X * q, Y * q), (x + 6 * q, 0)]; L(ax, *P_, P_[0], lw=1.7); ax.plot(*zip(*P_), 'o', color='black', ms=5)
    note(ax, x + X * q / 2 - .1, Y * q / 2 + .2, '3.8', 12, BLUE); note(ax, x + (X + 6) / 2 * q + .12, Y * q / 2 + .2, f'{c}', 12, RED); note(ax, x + 1.5, -.25, '6', 12, BLUE); note(ax, x + 1.5, -.65, s, 12, col)
ax.plot([-.15, 7.05], [-.75, 1], alpha=0); sv(fig, ax, '124_sol')
fig, ax = new(3.4, 3.6); circ(ax, (0, 0), 1.4); L(ax, (-1.4, 0), (1.4, 0), col=RED, lw=2.2); L(ax, cp(200, 1.4), cp(320, 1.4), col='#777'); L(ax, cp(130, 1.4), cp(60, 1.4), col='#777'); ax.plot(0, 0, 'o', color='black', ms=5); note(ax, -.7, .18, '16', 13, BLUE); note(ax, .7, .18, '16', 13, BLUE); note(ax, 0, -1.7, 'diameter = 32 cm', 12, RED); sv(fig, ax, '125_sol')
fig, ax = new(5.8, 3); cub(ax, 1.8, 1, .9, 'l', 'b', 'h'); arr(ax, (2.8, .6), (3.4, .6)); cub(ax, 1.91, 1.08, .9, '1.06 l', '1.08 b', 'h', x=4.4); note(ax, 3.2, -.75, '1.06 × 1.08 = 1.1448', 12); sv(fig, ax, '136_sol')
fig, ax = new(5, 3); ball(ax, 0, 0, 1, ' '); note(ax, 0, -1.45, '1³ = 1', 12); arr(ax, (1.25, 0), (1.85, 0)); ball(ax, 3.3, 0, 1.2, ' '); note(ax, 3.3, -1.45, '1.2³ = 1.728', 12, BLUE); note(ax, .1, .5, 'r', 13, BLUE); note(ax, 3.4, .6, '1.2 r', 13, BLUE); sv(fig, ax, '145_sol')
