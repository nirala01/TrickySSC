# Figures of set09 (5 October 2023 Shift 3): everything is redrawn.  python3 set09/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'; DA = (0, (3, 2))
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
cl = lambda *p: [*p, p[0]]
dot = lambda ax, x, y, r=.17: ax.add_patch(Circle((x, y), r, fc='none', ec='black', lw=1.7))
# ---- Q1 upper half down, left half to the right; one quarter as (right, down) from the centre
WIDE = dict(a=(.23, .17), b=(.61, .37), d=[(1, .45), (.78, .22), (.27, .71), (.57, 1)], c=(.92, .87, .32))
TALL = dict(a=(.155, .2), b=(.37, .6), d=[(1, .52), (.72, .23), (.2, .77), (.41, 1)], c=(.83, .88, .28))
def quart(ax, q, x0, y0, sx, sy, s=1, arc=True, lw=1.8):
    T = lambda *P: [(x0 + sx * u * s, y0 - sy * v * s) for u, v in P]; (a, b), (c, d) = q['a'], q['b']
    L(ax, *T((1, b), (a, b), (a, 1)), lw=lw); L(ax, *T((c, 0), (c, d), (0, d)), lw=lw); L(ax, *T(*q['d']), lw=lw)
    if arc:
        u, v, r = q['c']; P = [(u + r * math.cos(t / 60 * 2 * math.pi), v + r * math.sin(t / 60 * 2 * math.pi)) for t in range(28, 48)]; t0 = math.acos((1 - u) / r); t1 = math.asin((1 - v) / r)
        P = [(u + r * math.cos(t), v + r * math.sin(t)) for t in [math.pi - t1 + (math.pi + t1 - t0) * i / 40 for i in range(41)]]; L(ax, *T(*P), lw=lw)
fig, ax = new(7.6, 2.4); sq(ax, 0, 0, 2, 2, 2); L(ax, (2.6, 1), (2.6, 2), (4.6, 2), (4.6, 1), lw=1.5, ls=DA); sq(ax, 2.6, 0, 2, 1, 2); ax.add_patch(FancyArrowPatch((2.85, 1.3), (2.85, .72), arrowstyle='-|>', mutation_scale=14, lw=1.4, connectionstyle='arc3,rad=.35', color='black'))
L(ax, (6.2, 1), (5.2, 1), (5.2, 2), (7.2, 2), (7.2, 1), lw=1.5, ls=DA); L(ax, (5.2, 1), (5.2, 0), (6.2, 0), lw=1.5, ls=DA); sq(ax, 6.2, 0, 1, 1, 2); quart(ax, WIDE, 6.2, 1, 1, 1); ax.add_patch(FancyArrowPatch((5.6, .75), (6.12, .55), arrowstyle='-|>', mutation_scale=14, lw=1.4, connectionstyle='arc3,rad=.35', color='black')); sv(fig, ax, '1_stem')
for i, (q, arc) in enumerate(((TALL, 0), (WIDE, 1), (TALL, 1), (WIDE, 0))): fig, ax = new(2.7, 2.7); sq(ax, -1, -1, 2, 2, 2.2); [quart(ax, q, 0, 0, a, b, 1, arc) for a in (1, -1) for b in (1, -1)]; sv(fig, ax, f'1_opt{i + 1}')
# ---- Q3, Q8 dice
dice(F('3_stem'), (1, 'B', 2), (1, 'A', 'C')); dice(F('8_stem'), ('A', 1, 2), ('A', 3, 'C'))
# ---- Q4 two half black triangles: up / down, black side, side of the line, small one up / down, black part (1 upper, -1 lower)
def two(ax, x0, up, blk, tick, sup, part):
    x, y = x0 + .8, 1.3; h, w = .42 * up, .5; A, B, C, M = (x, y + h), (x - w, y - h), (x + w, y - h), (x, y - h)
    ax.add_patch(Polygon([A, M, B if blk < 0 else C], fc='black', ec='black')); L(ax, *cl(A, B, C), lw=1.4); L(ax, A, M, lw=1.4)
    m = (x + tick * w / 2, y); L(ax, m, (m[0] + tick * .22, m[1] + (.24 if tick < 0 else -.24)), lw=1.4)
    x, y = x0 + 1.4, .52; h, w = .28 * sup, .4; A, B, C = (x, y + h), (x - w, y - h), (x + w, y - h); p, q = (x - w / 2, y), (x + w / 2, y)
    ax.add_patch(Polygon([A, p, q] if part * sup > 0 else [B, C, q, p], fc='black', ec='black')); L(ax, *cl(A, B, C), lw=1.4); L(ax, p, q, lw=1.2)
f1, f2 = (1, -1, -1, -1, 1), (-1, 1, 1, 1, -1); fig, ax = new(8, 2.1)
for i, k in enumerate((f1, f2, f1, None)):
    sq(ax, 2.1 * i, 0, 2.1, 1.95, 1.6)
    if k: two(ax, 2.1 * i, *k)
    else: note(ax, 2.1 * i + 1.05, .98, '?', 30)
sv(fig, ax, '4_stem')
for i, k in enumerate(((-1, 1, 1, 1, 1), f2, (1, 1, -1, 1, 1), (-1, -1, 1, 1, 1))): fig, ax = new(2.2, 2.1); sq(ax, 0, 0, 2.1, 1.95, 1.7); two(ax, 0, *k); sv(fig, ax, f'4_opt{i + 1}')
# ---- Q10 embedded figure, picture coordinates
sh = lambda x0, y0, *Ls: [[(x - x0, y - y0) for x, y in q] for q in Ls]
clk(F('10_stem'), 90, 180, sh(355, 850, [(440, 854), (372, 854), (372, 891), (417, 891), (417, 951), (359, 951), (440, 1027), (440, 854)], [(417, 921), (440, 921)]), k=80, size=(1.3, 2.4), lw=2)
B10 = sh(168, 775, R(168, 775, 440, 1027), R(204, 800, 286, 881), [(248, 775), (248, 800)], [(168, 843), (204, 843)], [(286, 881), (440, 1027)], [(168, 1027), (440, 775)], [(372, 891), (372, 854), (440, 854)], R(359, 891, 417, 951), [(417, 921), (440, 921)])
for i, (a, b) in enumerate(((-1, 1), (-1, -1), (1, 1), (1, -1))): clk(F(f'10_opt{i + 1}'), 272, 252, B10, [(163, 63, 27, 27, 0, 360), (100, 201, 27, 27, 0, 360)], sx=a, sy=b, size=(2.6, 2.4), lw=1.9)
# ---- Q13, Q36 circles
P2 = [(0, 0, 1), (0, 0, .5), (2.2, 0, 1)]
for i, c in enumerate((VCH(), P2, [(0, 0, 1), (1.2, 0, 1), (3.4, 0, 1)], VALL())): venn(F(f'13_opt{i + 1}'), *c)
for i, c in enumerate(([(0, 0, 1), (0, 0, .5), (1.75, 0, .6)], VALL(), VCH(), [(0, 0, 1), (0, 0, .62), (0, 0, .28)])): venn(F(f'36_opt{i + 1}'), *c)
# ---- Q14 diamond folded twice; signs at (right, down) from the centre
def sg(ax, k, x, y, hx=-1, vy=1, r=.09):                                          # t: triangle, right angle on the side hx (left -1) and vy (down 1)
    if k == 'c': dot(ax, x, -y, .085)
    elif k == 's': ax.add_patch(Polygon(box(x - .07, x + .07, -y - .08, -y + .08), fc='none', ec='black', lw=1.6))
    else: ax.add_patch(Polygon([(x + hx * r, -y - vy * r), (x - hx * r, -y - vy * r), (x + hx * r, -y + vy * r)], fc='none', ec='black', lw=1.6, joinstyle='round'))
fig, ax = new(8.2, 2.6)
for i in range(3):
    x = 2.4 * i; U, V, W, E, O = (x, 1), (x, -1), (x - 1, 0), (x + 1, 0), (x, 0); L(ax, U, E, V, lw=1.6, ls=DA)
    if i == 0: L(ax, V, W, U, V, lw=2); arr(ax, (x + .22, .35), (x - .25, .35))
    else: L(ax, W, U, O, lw=1.6, ls=DA); L(ax, W, V, O, W, lw=2)
arr(ax, (2.2, .15), (2.2, -.25)); [sg(ax, k, 4.8 + a, b) for k, a, b in (('t', -.6, .135), ('s', -.34, .23), ('c', -.23, .52))]; sv(fig, ax, '14_stem')
for i in range(4):
    fig, ax = new(2.8, 2.8); L(ax, *cl((0, 1), (1, 0), (0, -1), (-1, 0)), lw=2.2)
    for a in (-1, 1):
        for b in (1, -1):
            t, s = .6, .34
            if i == 0 and b < 0: s = .13
            if i == 1 and (a, b) == (1, -1): t, s = .24, .5
            sg(ax, 't', a * t, b * .135, -1 if i == 2 else a, b); sg(ax, 's', a * s, b * .23); sg(ax, 'c', a * .23, b * .52)
    sv(fig, ax, f'14_opt{i + 1}')
# ---- Q19 embedded figure, picture coordinates
clk(F('19_stem'), 150, 145, sh(55, 15, [(200, 92), (125, 18), (125, 68), (101, 91), (57, 91), (122, 155)]), k=90, size=(2, 2), lw=3)
O19 = [((177, 193, 473, 447), [[(177, 193), (306, 322)], [(220, 236), (220, 300)], [(350, 221), (220, 350)], [(255, 271), (298, 271)], [(471, 410), (316, 255), (316, 306), (292, 331), (247, 331), (363, 447)], [(316, 255), (384, 255), (423, 295)], [(473, 249), (265, 447)], [(247, 331), (247, 392), (283, 428)], [(355, 299), (287, 365)], [(368, 313), (300, 379)]], []),
       ((172, 482, 470, 738), [[(388, 520), (320, 588)], [(396, 557), (342, 610)], [(261, 738), (261, 606), (318, 545), (318, 590), (342, 610), (384, 610), (384, 618), (321, 684), (362, 724)], [(214, 562), (261, 606)], [(172, 684), (321, 684)]], [(406, 535)]),
       ((174, 777, 470, 1036), [[(214, 944), (214, 901), (258, 901)], [(297, 858), (297, 816), (345, 816), (214, 944)], [(227, 834), (275, 882)], cl((316, 844), (388, 918), (316, 988), (244, 915)), [(316, 844), (316, 910), (356, 948)], [(250, 921), (295, 921), (337, 967)], [(350, 881), (285, 953)], [(388, 918), (388, 981)], [(316, 988), (316, 995), (245, 995)]], []),
       ((169, 1077, 468, 1333), [[(169, 1077), (312, 1210), (312, 1139), (359, 1186)], [(377, 1077), (377, 1168), (271, 1272), (271, 1333)], [(312, 1210), (246, 1212), (289, 1254)], [(316, 1228), (468, 1228)], [(316, 1228), (314, 1333)], [(316, 1228), (420, 1333)]], [])]
for i, ((x0, y0, x1, y1), Ls, C) in enumerate(O19): clk(F(f'19_opt{i + 1}'), x1 - x0, y1 - y0, sh(x0, y0, R(x0, y0, x1, y1), *Ls), [(x - x0, y - y0, 23, 23, 0, 360) for x, y in C], size=(2.9, 2.5), lw=2.3)
# ---- Q22 two folds; quarter as (right, up) from the centre
T22, Z22 = [(.12, .81), (.12, .26), (.56, .26)], [(.47, .88), (.92, .88), (.83, .42), (.6, .42)]
def cut(ax, x0, y0, P, sx=1, sy=1): ax.add_patch(Polygon([(x0 + sx * a, y0 + sy * b) for a, b in P], fc='none', ec='black', lw=1.6, joinstyle='round'))
fig, ax = new(7.6, 2.4); [(sq(ax, 2.6 * i, 0, 2, 2, 2), L(ax, (2.6 * i + 1, 0), (2.6 * i + 1, 2), lw=1.5, ls=DA)) for i in range(3)]; [L(ax, (x, 1), (x + 2, 1), lw=1.5, ls=DA) for x in (2.6, 5.2)]
arr(ax, (.55, 1.05), (1.45, 1.05)); arr(ax, (4.2, .7), (4.2, 1.4)); cut(ax, 6.2, 1, T22); cut(ax, 6.2, 1, Z22); sv(fig, ax, '22_stem')
for i in range(4):
    fig, ax = new(2.6, 2.6); sq(ax, -1, -1, 2, 2, 2.2)
    for a in (1, -1):
        for b in (1, -1):
            t = [(.56 - x, y) for x, y in T22] if i == 1 and a < 0 else [(x - .07, .92 - y) for x, y in T22] if i == 2 and b < 0 else T22
            z = [(x, 1.36 - y) for x, y in Z22] if i == 3 and b < 0 else Z22; cut(ax, 0, 0, t, a, b); cut(ax, 0, 0, z, a, b)
    sv(fig, ax, f'22_opt{i + 1}')
# ---- Q37 net
fig, ax = new(2.8, 3.4)
for x, y, t in ((1, 3, 'U5'), (1, 2, 'O4'), (2, 2, 'Z6'), (1, 1, 'A1'), (1, 0, 'E2'), (0, 0, 'I3')): sq(ax, x, y, 1, 1, 1.8); note(ax, x + .5, y + .5, t, 17)
sv(fig, ax, '37_stem')
# ---- Q38 rectangle, triangle, circle in the corners; box side 2
def c3(ax, x0, up, t, c):
    sq(ax, x0, 0, 2, 2, 1.7); w, h = (.32, .42) if up else (.46, .32); L(ax, *[(x0 + a, b) for a, b in R(.12, 1.88, .12 + w, 1.88 - h)], lw=1.6); in_ = (.12 + w / 2, 1.88 - h / 2)
    K = dict(TL=in_, TR=(1.7, 1.66), BL=(.3, .3), BR=(1.7, .3))
    if t: x, y = K[t]; r = .13 if t == 'TL' else .19; L(ax, *cl((x0 + x, y + r), (x0 + x - r * .85, y - r), (x0 + x + r * .85, y - r)), lw=1.5)
    if c: x, y = K[c]; dot(ax, x0 + x, y, .13 if c == 'TL' else .16)
fig, ax = new(8, 2.4); [(c3(ax, 2 * i, *k), note(ax, 2 * i + 1, -.28, str(i + 1), 14)) for i, k in enumerate(((1, 'TR', 'BL'), (0, 'TL', 'BR'), (1, 'BL', 'TR'), (0, 'BR', 'TL')))]; sv(fig, ax, '38_stem')
for i, k in enumerate(((1, 'BR', 'BL'), (0, 'BR', 'BL'), (1, 'TR', 'BL'), (0, 'BR', 'TR'))): fig, ax = new(2.2, 2.2); c3(ax, 0, *k); sv(fig, ax, f'38_opt{i + 1}')
# ---- Q47 corners (upper left, upper right, lower left, lower right) and an arrow in the middle
def c4(ax, x0, k, a):
    sq(ax, x0, 0, 2, 2, 1.7)
    for t, (x, y) in zip(k, ((.3, 1.7), (1.7, 1.7), (.3, .3), (1.7, .3))):
        if t == '*': ax.add_patch(Polygon(star(x0 + x, y, 5, .19, .08), fc='none', ec='black', lw=1.4))
        else: note(ax, x0 + x, y, t, 17)
    c, s = math.cos(math.radians(a)) * .3, math.sin(math.radians(a)) * .3; ax.add_patch(FancyArrowPatch((x0 + 1 - c, 1 - s), (x0 + 1 + c, 1 + s), arrowstyle='->', mutation_scale=18, lw=1.7, shrinkA=0, shrinkB=0))
fig, ax = new(9, 2); [c4(ax, 2 * i, k, 45 * i) for i, k in enumerate(('D2*A', '*DA2', 'A*2D', '2AD*'))]; sq(ax, 8, 0, 2, 2, 1.7); note(ax, 9, 1, '?', 30); sv(fig, ax, '47_stem')
for i, (k, a) in enumerate((('D2*A', 225), ('D2A*', 180), ('D2*A', 0), ('D2*A', 180))): fig, ax = new(2.2, 2.2); c4(ax, 0, k, a); sv(fig, ax, f'47_opt{i + 1}')
# ---- data interpretation
tab(F('113_stem'), [['Number of children', 'Number of families'], [0, 4], [1, 22], [2, 15], [3, 6], [4, 2]], [2.9, 2.9], bold0=False)
bars(F('116_stem'), ['2015', '2016', '2017', '2018', '2019'], [('Income', [70, 70, 90, 110, 120]), ('Expenditure', [50, 40, 80, 100, 90])], 140, 20, xl='Year', yl='₹ (in thousands)', title='Income and expenditure of a family')
pie2(F('120_stem'), [('Education of children', 95), ('Housing', 79.2), ('Transport', 84.7), ('Savings', 65.3), ('Others', 35.8)], title='Expenditure of a family in a month\nTotal expenditure = ₹56,800')
pie2(F('128_stem'), [('Saving', 15), ('Transport', 5), ('Education of children', 12), ('Housing', 15), ('Clothing', 10), ('Food', 23), ('Other', 20)], suf='%', title='Expenditure and savings of a family, 2021')
tab(F('134_stem'), [['Organisation', 2018, 2019, 2020], ['P', 75, 69, 85], ['Q', 96, 81, 74], ['R', 85, 63, 90]], [1.8, 1, 1, 1])
tab(F('140_stem'), [['City', 'MBA', 'Science', 'Engineering', 'Medicine', 'MCA', 'Total'], ['A', 1200, 2560, 4520, 1100, 960, 10340], ['B', 1350, 2650, 5100, 1050, 850, 11000], ['C', 1250, 2640, 4580, 1120, 750, 10340], ['D', 1960, 1250, 3500, 1850, 1600, 10160], ['E', 1200, 2100, 3500, 960, 540, 8300]], [.8, 1, 1.15, 1.6, 1.3, 1, 1.1])
bars(F('141_stem'), ['Pretham', 'Kamal', 'Ajith', 'Ramesh'], [('May', [55, 65, 70, 60]), ('June', [75, 55, 40, 70]), ('July', [80, 75, 55, 45])], 90, 10, xl='Employee', yl='Increment (in ₹)', w=.27)
tab(F('146_stem'), [['Month', 'A', 'B', 'C', 'D', 'E'], ['January', 212, 168, 173, 182, 190], ['February', 312, 250, 212, 175, 182], ['March', 280, 275, 265, 255, 245], ['April', 270, 280, 290, 305, 275]], [1.5] + [.9] * 5, title='Scooters sold by the stores')
tab(F('149_stem'), [['Year', '7AH', '32AH', '35AH', '55AH'], [2018, 20, 30, 40, 50], [2019, 40, 35, 45, 45], [2020, 50, 40, 40, 40], [2021, 40, 50, 50, 45], [2022, 45, 45, 35, 55]], [1.1] + [1] * 4, title='Batteries sold (in hundreds)')
# ---- solution figures
fig, ax = new(4.6, 3.6); G = dict(S=(0, 0), Q=(1.6, 0), P=(2.8, 1.2), T=(2.8, -1.2), E=(0, -1.2)); [L(ax, G[a], G[b], ls=D, lw=1) for a, b in (('S', 'Q'), ('S', 'E'), ('Q', 'P'), ('P', 'T'), ('Q', 'T'))]; arr(ax, G['T'], (.08, -.03), color=RED)
[(ax.plot(x, y, 'o', color=BLUE, ms=7), note(ax, x + (.22 if x > 2 else -.22 if x < 1 else 0), y + (.22 if 1 < x < 2 else 0), k, 15)) for k, (x, y) in G.items()]; arr(ax, (3.8, .2), (3.8, .9), 13); note(ax, 3.8, 1.1, 'N', 14); sv(fig, ax, '17_sol')
walk(F('42_sol'), [(0, 0), (-4, 0), (-4, 3), (1, 3), (1, -6), (.15, -6)], .42, ((-2, -.5, 'X = 4'), (-4.8, 1.5, '3'), (-1.5, 3.5, 'X + 1 = 5'), (2.7, -1.5, '2X + 1 = 9'), (.5, -6.5, '1')), ((0, 0, .4, .45, 'A'), (0, -6, -.5, -6, 'B')), ((0, -.2), (0, -5.75), '6 km', -.9, -3), (5.2, 1), (4.6, 4.8))
fig, ax = new(5.6, 2.6); ball(ax, 0, 0, 1.04, ''); hemi(ax, 3.2, .7, ''); note(ax, .4, .45, '3 cm', 13, BLUE); note(ax, 3.2, .4, '1.5 cm', 13, BLUE); note(ax, 0, -1.4, '36π cm³', 13, RED); note(ax, 3.2, -1.4, '2.25π cm³ each', 13, RED); note(ax, 1.75, 0, '= 16 ×', 16); sv(fig, ax, '106_sol')
fig, ax = new(5.4, 3.4); cyl(ax, 0, 1, 2.1, '9 cm', '40 cm'); ball(ax, 2.9, 1, .42, ''); note(ax, 2.9, .3, 'r = 3 cm', 13, BLUE); note(ax, 0, 1, '3240π', 13, RED); note(ax, 2.9, 1.75, '36π each', 13, RED); sv(fig, ax, '107_sol')
fig, ax = new(4, 3.2); cone_(ax, 0, 1.6, 1.52, 'r = 21 cm', 'h = 20 cm', ll='l = 29 cm'); sv(fig, ax, '108_sol')
fig, ax = new(4.6, 2.8); k = .34; a, b, c = 8, 9, 12; x = (a * a + c * c - b * b) / (2 * c); A, B, C, S_ = (x * k, math.sqrt(a * a - x * x) * k), (0, 0), (c * k, 0), (96 / 17 * k, 0); poly(ax, [A, B, C]); L(ax, A, S_, col=RED, lw=2); labels(ax, [(A[0], A[1] + .2, 'C'), (-.2, -.1, 'A'), (C[0] + .2, -.1, 'B'), (S_[0], .2 - .42, 'D')])
note(ax, A[0] / 2 - .25, A[1] / 2 + .15, '8 cm', 13, BLUE); note(ax, (A[0] + C[0]) / 2 + .3, A[1] / 2 + .15, '9 cm', 13, BLUE); note(ax, S_[0] / 2, -.24, '96/17', 13, RED); note(ax, (S_[0] + C[0]) / 2, -.24, '108/17', 13, BLUE); sv(fig, ax, '109_sol')
fig, ax = new(5, 3); ball(ax, 0, 0, 1.4, ''); note(ax, .55, .6, '16 cm', 13, BLUE); ball(ax, 2.6, 0, .175); note(ax, 2.6, .45, 'r = 2 cm', 13, BLUE); note(ax, 2.6, -.5, '512 balls', 13, RED); arr(ax, (1.6, 0), (2.2, 0)); sv(fig, ax, '121_sol')
fig, ax = new(3.6, 3.6); r = 1.5; circ(ax, (0, 0), r); P, Q, M, N_ = cp(-120, r), cp(-60, r), cp(75, r), cp(-95, r); L(ax, (0, 0), P, Q, (0, 0)); L(ax, P, M, Q, col=RED); L(ax, P, N_, Q, col=BLUE); ax.plot(0, 0, 'o', color='black', ms=4); labels(ax, [(0, .2, 'O'), (P[0] - .15, P[1] - .15, 'A'), (Q[0] + .15, Q[1] - .15, 'B'), (M[0] + .08, M[1] + .2, 'P'), (N_[0], N_[1] - .2, 'Q')])
note(ax, 0, -.42, '60°', 12); note(ax, .27, .5, '30°', 11, RED); note(ax, .95, -1.72, '∠Q = 150°', 12, BLUE); sv(fig, ax, '138_sol')
fig, ax = new(4.6, 3.4); k = .1; circ(ax, (0, 0), 15 * k); circ(ax, (14 * k, 0), 13 * k, col=BLUE); A, B, M = (9 * k, 12 * k), (9 * k, -12 * k), (9 * k, 0); L(ax, A, B, col=RED, lw=2); L(ax, (0, 0), (14 * k, 0)); L(ax, (0, 0), A, (14 * k, 0), ls=D); rmark(ax, *M, .12); labels(ax, [(-.16, -.1, 'O'), (1.74, -.02, "O'"), (A[0], A[1] + .2, 'A'), (B[0], B[1] - .2, 'B')])
note(ax, .45, -.16, '9', 13); note(ax, 1.17, -.16, '5', 13); note(ax, .24, .76, '15', 13); note(ax, 1.6, .72, '13', 13); note(ax, 1.12, -.6, '12', 13, RED); sv(fig, ax, '139_sol')
fig, ax = new(3.4, 3.2); circ(ax, (0, 0), 1.4); circ(ax, (0, 0), .98); L(ax, (0, 0), (0, .98), col=BLUE); L(ax, (0, 0), cp(-20, 1.4), col=RED); L(ax, (-.98, 0), (-1.4, 0), lw=2.4); ax.plot(0, 0, 'o', color='black', ms=4); note(ax, .4, .5, 'r = 7', 13, BLUE); note(ax, .3, -.42, 'R = 10', 13, RED); note(ax, -1.9, 0, '3 cm', 13); sv(fig, ax, '142_sol')
fig, ax = new(4, 3.2); k = .62; Q, P, R_, S_ = (0, 0), (0, 3 * k), (4 * k, 0), (3 * k, 0); poly(ax, [P, Q, R_]); rmark(ax, 0, 0, .15); L(ax, P, S_, col=RED, ls=D); ax.plot(*S_, 'o', color=RED, ms=6); labels(ax, [(-.18, 3 * k, 'P'), (-.18, -.1, 'Q'), (4 * k + .2, -.1, 'R'), (3 * k, -.24, 'S')])
note(ax, -.5, 1.5 * k, 'x − y = 3y', 12, BLUE); note(ax, 1.5 * k, -.24, '3y', 13, BLUE); note(ax, 3.55 * k, -.24, 'y', 13, BLUE); note(ax, 2.5 * k + .35, 1.5 * k + .2, 'x + y = 5y', 12, BLUE); sv(fig, ax, '145_sol')
