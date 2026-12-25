# Figures of set05 (4 October 2023 Shift 2): everything is redrawn.  python3 set05/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
T3_ = lambda *p: [*p, p[0]]
# ---- Q1 picture coordinates; the box of a choice is 320 x 290
ST = [[(56, 0), (56, 42), (2, 42), (2, 104), (62, 104), (84, 78), (106, 104), (158, 104), (158, 42), (110, 42), (110, 0)]]
clk(F('1_stem'), 160, 106, ST, k=60, size=(2.4, 1.7), lw=2.6)
bx = R(0, 0, 320, 290); fil = lambda P: P; dt = lambda *P: [(x, y, 3.2) for x, y in P]
clk(F('1_opt1'), 320, 290, [bx, [(35, 172), (66, 172)], [(51, 172), (51, 104), (250, 104), (250, 58)], [(232, 58), (264, 58)], [(104, 104), (140, 138), (82, 138), (82, 200), (142, 200), (163, 176), (186, 200), (240, 200), (240, 138), (188, 138), (222, 104)], [(163, 104), (163, 176)], [(82, 138), (142, 200)], [(240, 138), (186, 200)]],
    [(157, 44, 22, 22, 0, 360), (134, 82, 22, 22, 0, 360), (180, 82, 22, 22, 0, 360)], dt((157, 40), (134, 84), (184, 88)), [[(82, 138), (82, 200), (142, 200)], [(240, 138), (240, 200), (186, 200)]], k=60, size=(2.7, 2.5), lw=2.6)
ox, oy = 78, 97                                                                    # the given figure sits here in choice 2
clk(F('1_opt2'), 320, 290, [bx, R(72, 38, 256, 97), [(72, 38), (118, 97)], [(256, 38), (210, 97)], [(100, 72), (228, 72)], [(x + ox, y + oy) for x, y in ST[0]], [(80, 139), (140, 201)], [(236, 139), (184, 201)], [(80, 201), (122, 243), (196, 243), (236, 201)], [(162, 175), (162, 243)], [(162, 243), (138, 266)], [(162, 243), (184, 266)]],
    [], dt((162, 52), (131, 85), (203, 85), (159, 160), (98, 186), (220, 186)), [[(72, 38), (72, 97), (118, 97)], [(256, 38), (256, 97), (210, 97)]], k=60, size=(2.7, 2.5), lw=2.6)
clk(F('1_opt3'), 320, 290, [bx, [(95, 44), (95, 75), (221, 75), (221, 44)], T3_((95, 75), (152, 22), (212, 75)), [(128, 75), (128, 118)], [(184, 75), (184, 118)], [(160, 75), (160, 240)], [(76, 118), (232, 118), (232, 180), (184, 180), (160, 200), (134, 180), (76, 180), (76, 118)], [(76, 118), (160, 200)], [(232, 118), (160, 200)]],
    [], dt((152, 39), (92, 167), (212, 164)), [[(95, 75), (124, 48), (180, 48), (212, 75)]], k=60, size=(2.7, 2.5), lw=2.6)
clk(F('1_opt4'), 320, 290, [bx, T3_((90, 92), (152, 30), (212, 92)), [(152, 30), (152, 112)], [(130, 92), (152, 114), (176, 92)], [(72, 92), (130, 92)], [(176, 92), (228, 92), (228, 154), (178, 154), (178, 194)], [(72, 92), (72, 156), (124, 156), (124, 194)], [(72, 92), (174, 194)], [(228, 92), (124, 194)], [(104, 214), (104, 194), (206, 194), (206, 218)]],
    [], dt((129, 77), (168, 73)), [[(149, 168), (124, 194), (174, 194)]], k=60, size=(2.7, 2.5), lw=2.6)
# ---- nets and cubes
def net(n, cells, s=.8, size=(3, 2.4)):
    fig, ax = new(*size); [(sq(ax, x * s, -y * s, s, s, 1.7), note(ax, (x + .5) * s, (-y + .5) * s, t, 16)) for x, y, t in cells]; sv(fig, ax, n)
net('2_stem', [(0, 0, '7'), (1, 0, '8'), (2, 0, '9'), (1, 1, 'X'), (1, 2, 'Y'), (1, 3, 'Z')], size=(2.4, 3))
for i, d in enumerate((('7', 'Y', '9'), ('Z', '9', 'Y'), ('9', '7', '8'), ('Z', 'X', 'Y'))): dice(F(f'2_opt{i + 1}'), d)
dice(F('13_stem'), ('3', 'A', '2'), ('3', 'B', 'C'))
net('22_stem', [(1, 0, 'P'), (1, 1, 'T'), (1, 2, 'Q'), (0, 2, 'U'), (0, 3, 'S'), (0, 4, 'R')], size=(1.7, 3.6))
net('48_stem', [(1, 0, 'E'), (0, 1, 'A'), (1, 1, 'D'), (1, 2, 'B'), (1, 3, 'F'), (2, 3, 'C')], size=(2.3, 3))
# ---- Q8 letters in the corners: (sign, turn in degrees clockwise) for upper left, upper right, lower left, lower right
def cor(ax, x0, S, w=2.6):
    sq(ax, x0, 0, w, w, 1.7)
    for (t, r), (x, y) in zip(S, ((.36, w - .36), (w - .36, w - .36), (.36, .36), (w - .36, .36))):
        x += x0
        if t == '>': a = math.radians(90 - r); ax.add_patch(FancyArrowPatch((x - .26 * math.cos(a), y - .26 * math.sin(a)), (x + .26 * math.cos(a), y + .26 * math.sin(a)), arrowstyle='->', mutation_scale=15, lw=1.7, shrinkA=0, shrinkB=0))
        else: glyph(ax, x, y, t, .44, rot=-r, weight='normal')
f8 = ([('U', 0), ('T', 0), ('>', 180), ('D', -90)], [('U', 90), ('T', 90), ('>', 270), ('D', 0)], [('>', 270), ('U', 90), ('D', 0), ('T', 90)], [('>', 0), ('U', 180), ('D', 90), ('T', 180)])
fig, ax = new(9, 2.1); [cor(ax, 2.6 * i, s) for i, s in enumerate(f8)]; sq(ax, 10.4, 0, 2.6, 2.6, 1.7); note(ax, 11.7, 1.3, '?', 30); sv(fig, ax, '8_stem')
for i, s in enumerate(([('T', 180), ('D', 90), ('U', 180), ('>', 0)], [('U', 180), ('T', 180), ('>', 0), ('D', 90)], [('U', 0), ('T', 0), ('>', 180), ('D', -90)], [('D', 90), ('>', 0), ('T', 180), ('U', 180)])): fig, ax = new(2.3, 2.3); cor(ax, 0, s); sv(fig, ax, f'8_opt{i + 1}')
# ---- Q10 four arrows: u / d = up or down, L / R = half head on that side, B = full head
def arrs(ax, x0, s):
    sq(ax, x0, 0, 2.6, 2.4, 1.6)
    for i, (v, h) in enumerate(s.split()):
        x = x0 + .5 + .54 * i; y0, y1 = (.8, 1.6) if v == 'u' else (1.6, .8); g = .24 if v == 'u' else -.24; L(ax, (x, y0), (x, y1), lw=1.6)
        for q in dict(L=[-1], R=[1], B=[-1, 1])[h]: L(ax, (x, y1), (x + q * .19, y1 - g), lw=1.6)
A1, A2 = 'uL dR uB dB', 'uR dL uB dB'; fig, ax = new(8, 2.3); [(arrs(ax, 2.6 * i, s), note(ax, 2.6 * i + 1.3, -.32, str(i + 1), 14)) for i, s in enumerate((A1, A2, A1, A2))]; sv(fig, ax, '10_stem')
for i, s in enumerate((A1, 'dR uL uB dB', 'uR dR uB dB', 'dL uR uB dB')): fig, ax = new(2.3, 2.1); arrs(ax, 0, s); sv(fig, ax, f'10_opt{i + 1}')
# ---- Q11 large and small rectangle with a black part, turned by 90 degrees
def two(ax, x0, turn, w=3.2, c=0, dark=.3):
    sq(ax, x0, 0, w, 3, 1.6); m = (x0 + w / 2, 1.5); a = math.radians(turn); T = lambda P: [(m[0] + x * math.cos(a) - y * math.sin(a), m[1] + x * math.sin(a) + y * math.cos(a)) for x, y in P]
    poly(ax, T(box(-.6, .1, -.8, .8)), 'none', 1.6); poly(ax, T(box(.1 - dark, .8, c - .21, c + .21)), 'none', 1.6); poly(ax, T(box(.1 - dark, .1, c - .21, c + .21)), 'black', 1.6)
fig, ax = new(8.4, 2.1); [two(ax, 3.2 * i, t) for i, t in enumerate((0, 90, 180))]; sq(ax, 9.6, 0, 3.2, 3, 1.6); note(ax, 11.2, 1.5, '?', 30); sv(fig, ax, '11_stem')
for i, (t, c, d) in enumerate(((270, 0, .3), (270, -.18, .14), (0, 0, .3), (90, 0, .3))): fig, ax = new(2.4, 2.3); two(ax, 0, t, c=c, dark=d); sv(fig, ax, f'11_opt{i + 1}')
# ---- Q27 paper folded two times: arrow, pentagon, circle in one quarter
def bits(ax, x0, y0, sx, sy, s=1., arrow=1, dx=0):                                 # quarter with its outer corner at (0, 0), 1 x 1; arrow = 1 points outwards
    f = lambda x, y: (x0 + sx * x * s, y0 - sy * y * s); p = [(.08, .2), (.2, .08), (.2, .14), (.36, .14), (.36, .27), (.2, .27), (.2, .33)]
    if arrow < 0: p = [(.44 - x, y) for x, y in p]
    L(ax, *[f(*q) for q in T3_(*p)], lw=1.4); L(ax, *[f(.74 + .15 * math.sin(math.radians(72 * k)), .28 - .15 * math.cos(math.radians(72 * k))) for k in range(6)], lw=1.4)
    c = f(.5 + dx, .62); ax.add_patch(Ellipse(c, .28 * s, .24 * s, fc='none', ec='black', lw=1.4))
fig, ax = new(9, 2.2); kw = dict(ls=(0, (3, 2)))
sq(ax, 0, 0, 2, 2, 2); sq(ax, 2.5, 0, 2, 2, 2); L(ax, (2.5, 1), (4.5, 1), lw=1.6, **kw); arr(ax, (4.2, .75), (4.2, 1.35))
sq(ax, 5, 1, 1, 1, 2); L(ax, (6, 2), (7, 2), (7, 0), (5, 0), (5, 1), lw=1.6, **kw); L(ax, (6, 1), (7, 1), lw=1.6, **kw); arr(ax, (6.2, 1.5), (5.65, 1.5))
sq(ax, 7.5, 1, 1, 1, 2); L(ax, (8.5, 2), (9.5, 2), (9.5, 0), (7.5, 0), (7.5, 1), lw=1.6, **kw); L(ax, (8.5, 1), (9.5, 1), lw=1.6, **kw); bits(ax, 7.5, 2, 1, 1); sv(fig, ax, '27_stem')
Q4 = ((0, 2, 1, 1), (2, 2, -1, 1), (0, 0, 1, -1), (2, 0, -1, -1))
def four(n, spec):
    fig, ax = new(2.5, 2.5); sq(ax, 0, 0, 2, 2, 2.4)
    for q, s in zip(Q4, spec): bits(ax, *(s.get('q') or q), arrow=s.get('a', 1), dx=s.get('dx', 0))
    sv(fig, ax, n)
four('27_opt1', ({}, dict(q=(1, 2, 1, 1)), {}, {})); four('27_opt2', (dict(a=-1), dict(a=-1), {}, {})); four('27_opt3', ({}, {}, {}, {})); four('27_opt4', (dict(dx=.24), {}, {}, dict(q=(1, 0, 1, -1))))
# ---- Q32 letters in a mirror
m = lambda s, sy=1: [(c, -1, sy) for c in s]; E8, KE = [('8', 1, 1)], [('E', -1, 1), ('B', -1, 1), ('8', 1, 1)]
mirror(F, 32, '8BEYTK@8', (E8 + m('&K') + [('T', 1, 1), ('Y', 1, 1)] + KE, E8 + [('@', -1, 1), ('K', -1, 1), ('T', 1, -1), ('Y', 1, -1)] + KE, E8 + m('@K') + [('T', 1, 1), ('Y', 1, 1)] + KE, E8 + [('&', -1, -1), ('K', -1, 1), ('T', 1, -1), ('Y', 1, -1)] + KE), gap=.76)
# ---- Q44 triangle with a flag
def flag(ax, top=True, right=True, up=True):                                       # top: flag at the point of an upright triangle; up=False: everything upside down
    sq(ax, -1.25, -1.35, 2.5, 2.7, 1.6); k = 1 if up else -1; s = 1 if right else -1; V = (0, .5) if top else (0, -.35); a, b = ((.5, 1.12) if top else (-.35, -1)); t = .5 if top else 1.15; f = -1.1 if top else -.35
    L(ax, *[(x, k * y) for x, y in T3_((-.75, f), (.75, f), (0, t))], lw=1.6); L(ax, (0, k * a), (0, k * b), lw=1.6); y = b if top else a - .32; h = -.34
    L(ax, (0, k * y), (s * .36, k * (y + h / 2)), (0, k * (y + h)), lw=1.6)
fig, ax = new(3.6, 2.9); flag(ax); L(ax, (2, -1.6), (2, 1.6), lw=1.7); note(ax, 2.4, 1.3, 'M', 17); note(ax, 2.4, -1.2, 'N', 17); sv(fig, ax, '44_stem')
for i, k in enumerate((dict(up=False), dict(top=False), dict(right=False), dict(top=False, right=False))): fig, ax = new(2.2, 2.3); flag(ax, **k); sv(fig, ax, f'44_opt{i + 1}')
# ---- Q61 1-methyl-3-propylcyclohexane
fig, ax = new(3.8, 2.6); H = ng(0, 0, 6, 1); L(ax, *H, H[0], lw=2); L(ax, H[0], (0, 1.85), lw=2); x, y = H[2]; L(ax, (x, y), (x + .87, y - .5), (x + 1.74, y), (x + 2.6, y - .5), lw=2); sv(fig, ax, '61_stem')
# ---- data interpretation
tab(F('106_stem'), [['Stores', 2012, 2013, 2014, 2015], ['P', 178, 183, 205, 225], ['Q', 133, 198, 220, 235], ['R', 284, 250, 220, 198], ['S', 225, 243, 199, 205]], [1.2] + [1.1] * 4)
tab(F('107_stem'), [['Year', 'Company P', 'Company Q'], [2001, 100, 96], [2002, 120, 130], [2003, 108, 100], [2004, 190, 180], [2005, 240, 275]], title='Production of jute fabric (in lakh metres)')
tab(F('118_stem'), [['Age', '18-20', '21-30', '31+'], ['Classical', 8, 5, 15], ['Pop', 5, 11, 10], ['Hip-hop', 6, 9, 8], ['Rock', 9, 7, 13], ['Total', 28, 32, 46]], [1.6, 1.1, 1.1, 1.1])
tab(F('119_stem'), [['Town', 'Population below\npoverty line (%)', 'Below poverty line\nMale : Female', 'Above poverty line\nMale : Female'], ['A', 10, '1 : 3', '3 : 2'], ['B', 15, '3 : 4', '1 : 2'], ['C', 20, '2 : 3', '5 : 3'], ['D', 25, '4 : 5', '5 : 4']], [1, 2.7, 2.9, 2.9], h=.62)
pie2(F('121_stem'), [('School', 6), ('Homework', 5), ('Play', 3), ('Sleep', 8), ('Others', 2)], title='Number of hours', suf='')
pie2(F('126_stem'), [('English', 22), ('Hindi', 10), ('Mathematics', 27), ('Physics', 8), ('Chemistry', 12), ('Social', 21)], title='Students who failed (total = 350)', suf='%', names=True, size=(6.4, 4.6))
pie2(F('140_stem'), [('A', 13), ('B', 32), ('C', 55)], title='Total number of boys = 2000', suf='%', names=True)
pie2(F('144_stem'), [('CSE', 22), ('ECE', 10), ('MECH', 27), ('CIVIL', 8), ('EEE', 12), ('IT', 21)], title='Total number of students = 6700', suf='%', names=True, size=(6.4, 4.4))
pie2(F('150_stem'), [('Banana', 30), ('Grapes', 10), ('Apple', 25), ('Orange', 15), ('Others', 20)], title='Sale of fruits in a day', suf='%')
# ---- solution figures
walk(F('20_sol'), [(0, 0), (6.5, 0), (6.5, 2.8), (-4.5, 2.8)], .5, ((3.2, -.6, '65 m'), (7.5, 1.4, '28 m'), (1, 3.4, '110 m')), ((0, 0, 0, -.7, 'House'), (-4.5, 2.8, -4.6, 3.6, 'Library')), ((0, 0), (-4.5, 2.8), '53 m', -3.3, .9), (9, 1.4), (5.6, 2.6))
walk(F('34_sol'), [(0, 0), (-12, 0), (-12, 5)], .3, ((-6, -1, 'X = 12 km'), (-14.6, 2.5, 'Y = 5 km')), ((0, 0, .9, -1, 'Start'), (-12, 5, -12, 6, 'Office')), ((0, 0), (-12, 5), '13 km', -5, 3.6), (2.6, 2.6), (5.2, 2.8))
fig, ax = new(4.8, 3); ball(ax, 0, 0, 1.4); ball(ax, 2.9, 0, .7); note(ax, .7, .16, 'r', 13, BLUE); note(ax, 3.25, .34, 'r/2', 12, BLUE); note(ax, 0, -1.75, 'volume V', 13, RED); note(ax, 2.9, -1.75, 'volume V/8', 13, RED); sv(fig, ax, '102_sol')
fig, ax = new(4, 2.8); C = (0, 0); B_ = (2.5, 0); A = cp(45, 2); poly(ax, [C, B_, A]); angle(ax, C, .5, 0, 45, '45°', 1.6); note(ax, 1.25, -.22, '5 cm', 13, BLUE); note(ax, .5, .95, '4 cm', 13, BLUE); L(ax, A, (A[0], 0), col=RED, ls=D); txt(ax, A[0] + .06, .2, '4 sin 45°', 11, RED); sv(fig, ax, '113_sol')
fig, ax = new(4, 3.4); poly(ax, box(0, 2.88, 0, 2.4)); note(ax, 1.44, -.24, 'length = 1.2b = 24 m', 12, BLUE); txt(ax, -.1, 1.2, 'b = 20 m', 12, BLUE, 'right'); note(ax, 1.44, 1.2, '480 m²', 14, RED); sv(fig, ax, '122_sol')
# circle of radius r, Q outside with QB = 8, QA = 18, QP = 12
fig, ax = new(5.2, 3.8); r = 6.5; d = math.sqrt(r * r + 144); k = .18; Q_ = (d, 0); t = math.degrees(math.acos(r / d)); P_ = cp(t, r); b = -math.degrees(math.acos((r * r + d * d - 64) / (2 * r * d))); B_ = cp(b, r); ux, uy = (B_[0] - d) / 8, B_[1] / 8; A = (d + 18 * ux, 18 * uy); s = lambda P: (P[0] * k, P[1] * k)
circ(ax, (0, 0), r * k, lw=1.5); L(ax, s(P_), s(Q_), col=RED, lw=2); L(ax, s(A), s(Q_), col=BLUE, lw=2); L(ax, (0, 0), s(P_), ls=D); ax.plot(0, 0, 'o', color='black', ms=4)
for (x, y), dx, dy, n in ((P_, 0, 1.3, 'P'), (Q_, 1, 0, 'Q'), (B_, .2, -1.5, 'B'), (A, -1, -.6, 'A'), ((0, 0), -1, 0, 'O')): note(ax, (x + dx) * k, (y + dy) * k, n, 14)
note(ax, (P_[0] + d) / 2 * k + .15, P_[1] / 2 * k + .2, '12 cm', 13, RED); note(ax, (B_[0] + d) / 2 * k + .1, B_[1] / 2 * k - .24, '8 cm', 13, BLUE); note(ax, (A[0] + B_[0]) / 2 * k, (A[1] + B_[1]) / 2 * k + .2, '10 cm', 13, BLUE); sv(fig, ax, '123_sol')
fig, ax = new(5.6, 2.8); hemi(ax, 0, 1.4, ''); note(ax, .7, .5, 'r = 18 cm', 12, BLUE); arr(ax, (1.75, -.5), (2.4, -.5)); [cyl(ax, 2.95 + .75 * i, .25, .5, y=-.8) for i in range(4)]; note(ax, 4.1, -1.3, '72 bottles, r = 3 cm, h = 6 cm', 12, RED); sv(fig, ax, '130_sol')
fig, ax = new(4.4, 3); a = 3; Pp, Rr = (0, 0), (0, 0); q, r_ = math.radians(48), math.radians(96); PQ = 3; PR = PQ * math.sin(q) / math.sin(r_); Pp, Qq, Rr = (0, 0), (3, 0), (PR * math.cos(math.radians(36)), PR * math.sin(math.radians(36))); poly(ax, [Pp, Qq, Rr]); L(ax, Pp, Qq, col=RED, lw=2.4); L(ax, Qq, Rr, col=BLUE, lw=2.4)
labels(ax, [(-.15, -.1, 'P'), (3.15, -.1, 'Q'), (Rr[0], Rr[1] + .2, 'R')]); note(ax, .62, .17, '36°', 12); note(ax, 2.6, .17, '48°', 12); note(ax, Rr[0], Rr[1] - .3, '96°', 12); note(ax, 1.5, -.25, 'longest', 12, RED); note(ax, 2.75, .85, 'shortest', 12, BLUE); sv(fig, ax, '138_sol')
fig, ax = new(6, 2.6)
for x, (a, b, c) in ((0, 'ABC'), (2.7, 'PQR')): poly(ax, [(x, 0), (x + .96, 0), (x, 1.8)]); rmark(ax, x, 0, .14); labels(ax, [(x - .12, -.15, a), (x - .05, 1.98, b), (x + 1.08, -.15, c)]); note(ax, x + .48, -.2, '8', 13, BLUE)
note(ax, .72, 1.05, '17', 13, RED); note(ax, -.25, .9, '15', 13, BLUE); note(ax, 3.42, 1.05, '17', 13, RED); note(ax, 2.0, .9, '≅', 20); sv(fig, ax, '143_sol')
fig, ax = new(5.2, 3.6); cone_(ax, 0, .7, 2.52, '', '7h'); cone_(ax, 3, 1.47, 1.8, '', '5h'); note(ax, 0, -.6, 'd = 10', 13, BLUE); note(ax, 3, -.75, 'd = 21', 13, BLUE); sv(fig, ax, '148_sol')
