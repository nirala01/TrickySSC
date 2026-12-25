# Figures of set04 (4 October 2023 Shift 1): everything is redrawn.  python3 set04/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
T3_ = lambda *p: [*p, p[0]]
# ---- Q3 bottle and man, each turned upside down
def bottle(ax, x, s): L(ax, *[(x + a, 1 + s * b) for a, b in ((-.32, -.7), (.32, -.7), (.32, .2), (.09, .2), (.09, .72), (-.09, .72), (-.09, .2), (-.32, .2), (-.32, -.7))], lw=1.7)
def man(ax, x, s=1, rot=0, bar=True):
    c, d = math.cos(math.radians(rot)), math.sin(math.radians(rot)); q = lambda a, b: (x + a * c - b * s * d, 1 + a * d + b * s * c)
    circ(ax, q(0, .52), .24, lw=1.7); L(ax, q(0, .28), q(0, -.2), lw=1.7); L(ax, q(-.52, -.68), q(-.52, -.2), q(.52, -.2), q(.52, -.68), lw=1.7)
    if bar: L(ax, q(-.36, .08), q(.36, .08), lw=1.7)
fig, ax = new(7.6, 2); [sq(ax, 2 * i, 0, 2, 2, 1.8) for i in range(4)]; bottle(ax, 1, 1); bottle(ax, 3, -1); man(ax, 5); note(ax, 7, 1, '?', 32); sv(fig, ax, '3_stem')
for i, k in enumerate((dict(bar=False), {}, dict(rot=-45), dict(s=-1))): fig, ax = new(2, 2); sq(ax, 0, 0, 2, 2, 1.8); man(ax, 1, **k); sv(fig, ax, f'3_opt{i + 1}')
# ---- Q14 star with black parts: points 0 top, 1 right, 2 lower right, 3 lower left, 4 left
def penta(ax, blk, x=0, y=0, r=1):
    O = [cp(90 - 72 * i, r) for i in range(5)]; q = r * math.sin(math.radians(18)) / math.sin(math.radians(54)); I = [cp(54 - 72 * i, q) for i in range(5)]; m = lambda P: [(x + a, y + b) for a, b in P]
    tip = lambda k: [O[k], I[k], I[k - 1]]
    for b in blk: ax.add_patch(Polygon(m(tip(b) if isinstance(b, int) else [(O + I)[j] for j in b]), fc='black', ec='black', lw=.5))
    L(ax, *m([O[0], O[2], O[4], O[1], O[3], O[0]]), lw=1.5)
fig, ax = new(3.2, 2.5); sq(ax, -1.35, -1.25, 2.7, 2.5, 1.6); penta(ax, [0, 4]); L(ax, (2, -1.6), (2, 1.6)); note(ax, 2.35, 1.5, 'M', 15); note(ax, 2.35, -1.5, 'N', 15); sv(fig, ax, '14_stem')
for i, b in enumerate(([(8, 7, 3), (6, 7, 2)], [0, (6, 7, 2)], [0, 1], [(9, 5, 6, 2, 7, 8)])): fig, ax = new(2.1, 2); sq(ax, -1.35, -1.25, 2.7, 2.5, 1.6); penta(ax, b); sv(fig, ax, f'14_opt{i + 1}')
# ---- Q19 letters in a mirror
B, K, S6, G, H, X = [('B', -1, 1)], [('K', -1, 1)], [('6', -1, 1)], [('G', -1, 1)], [('H', 1, 1)], [('X', 1, 1)]; Dm, Dn, N9 = [('$', -1, 1)], [('$', 1, 1)], [('9', 1, 1)]
mirror(F, 19, 'BK$6GHX', ([('R', -1, 1)] + H + G + S6 + Dm + K + B, [('R', -1, -1)] + H + G + N9 + Dn + K + B, X + H + G + S6 + Dm + K + B, X + H + G + N9 + Dn + K + B))
# ---- Q22 net and cubes, Q33 net
def net(n, cells, s=.8, size=(3, 2.4)):
    fig, ax = new(*size); [(sq(ax, x * s, -y * s, s, s, 1.7), note(ax, (x + .5) * s, (-y + .5) * s, t, 16)) for x, y, t in cells]; sv(fig, ax, n)
net('22_stem', [(0, 0, '&'), (0, 1, 'W'), (1, 1, 't'), (2, 1, 'n'), (3, 1, 'k'), (0, 2, 'M')], size=(3, 2.3))
for i, t in enumerate((('&', 'n', 't'), ('M', 'n', 'k'), ('t', 'W', '&'), ('&', 'M', 'W'))): fig, ax = new(1.9, 1.9); cab(ax, 0, 0, *t, size=17); sv(fig, ax, f'22_opt{i + 1}')
net('33_stem', [(0, 0, '5'), (1, 0, '4'), (1, 1, '2'), (2, 1, '3'), (1, 2, '6'), (1, 3, '1')], size=(2.3, 2.9))
# ---- Q25 five shapes in a box; order: upper left, upper right, centre, lower left, lower right
def fiv(ax, x0, s):
    sq(ax, x0, 0, 2, 2, 1.7)
    for k, (x, y) in zip(s, ((.35, 1.65), (1.65, 1.65), (1, 1), (.35, .35), (1.65, .35))):
        x += x0
        if k == 'c': circ(ax, (x, y), .16, lw=1.6)
        elif k == 'u': L(ax, *T3_((x - .17, y - .14), (x + .17, y - .14), (x, y + .17)), lw=1.6)
        elif k == 'd': L(ax, *T3_((x - .17, y + .14), (x + .17, y + .14), (x, y - .17)), lw=1.6)
        elif k == 'v': sq(ax, x - .11, y - .2, .22, .4, 1.6)
        else: sq(ax, x - .2, y - .11, .4, .22, 1.6)
fig, ax = new(8.6, 1.9); [fiv(ax, 2 * i, s) for i, s in enumerate(('udvch', 'hcduv', 'vuchd', 'dhuvc'))]; sq(ax, 8, 0, 2, 2, 1.7); note(ax, 9, 1, '?', 28); sv(fig, ax, '25_stem')
for i, s in enumerate(('cuvdh', 'uchdv', 'cvhdu', 'cvduh')): fig, ax = new(2, 2); fiv(ax, 0, s); sv(fig, ax, f'25_opt{i + 1}')
# ---- Q35 paper folded on both diagonals, picture coordinates, square 310
q35 = R(0, 0, 310, 310); trap = [(51, 82), (82, 51), (112, 58), (58, 112), (51, 82)]; rev = [(163 - y, 163 - x) for x, y in trap]           # rev: longer side away from the centre
m4 = lambda S: [[(x, y) for x, y in S], [(310 - x, y) for x, y in S], [(x, 310 - y) for x, y in S], [(310 - x, 310 - y) for x, y in S]]
ring = lambda ax, T, P: [circ(ax, T([(x, y)])[0], .13, lw=1.6) for x, y in P]
c12 = [(a, b) for x, y in ((20, 47), (47, 20)) for a in (x, 310 - x) for b in (y, 310 - y)] + [(115, 155), (195, 155), (155, 115), (155, 195)]
fig, ax = new(8, 2.6)
def P35(ax, x0, lines, dash=(), arcs_=None, dots=()):
    g = lambda P: [((x0 + x) / 100, -y / 100) for x, y in P]
    for p in lines: L(ax, *g(p), lw=1.7)
    for p in dash: L(ax, *g(p), lw=1.3, ls=D)
    if arcs_: ax.add_patch(FancyArrowPatch(*[g([p])[0] for p in arcs_[:2]], connectionstyle=f'arc3,rad={arcs_[2]}', arrowstyle='->', mutation_scale=16, lw=1.6))
    for x, y in dots: circ(ax, g([(x, y)])[0], .13, lw=1.6)
P35(ax, 0, [q35], [[(0, 0), (310, 310)]], ((190, 118), (135, 205), .45))
P35(ax, 370, [T3_((0, 0), (0, 310), (310, 310))], [[(0, 0), (310, 0), (310, 310)], [(0, 310), (155, 155)]], ((142, 240), (70, 165), -.45))
half = [(67, 67), (51, 82), (58, 112), (85, 85)]
P35(ax, 740, [T3_((0, 0), (0, 310), (155, 155)), half, [(x, 310 - y) for x, y in half]], [[(0, 0), (310, 0), (310, 310), (0, 310)]], None, [(20, 47), (20, 263), (115, 155)]); sv(fig, ax, '35_stem')
tr, rv = m4(trap), m4(rev)
for i, (S, C) in enumerate(((tr, c12), (rv, c12), ([tr[0], rv[1], rv[2], tr[3]], c12), (tr, [(47, 20), (263, 20), (20, 263), (290, 263), (155, 115), (195, 155)]))): clk(F(f'35_opt{i + 1}'), 310, 310, [q35] + S, size=(2.4, 2.4), lw=1.6, extra=lambda ax, T, C=C: ring(ax, T, C))
# ---- Q37 arrow, five-sided figure, dot: picture coordinates, box 222
def q37(out, sx, zig=3, arrow='in', turn=1, stem=False, thru=False):
    W = 222; f = lambda P: [((W - x if sx < 0 else x) / 60, -y / 60) for x, y in P]; fig, ax = new(*((3.4, 3) if stem else (2.4, 2.4)))
    for P in (R(0, 0, W, W), [(90, 0), (90, 64)], [(90, 152), (90, W)], [(53, 64), (109, 64), (143, 109), (109, 152), (53, 152), (53, 64)], [(143, 109), (189, 109)]): L(ax, *f(P), lw=1.7)
    z = [(96, 80), (74, 96), (97, 118), (75, 134)]; z = [(170 - x, y) for x, y in z] if turn < 0 else z
    if zig == 2: z = [(94, 90), (72, 108), (94, 128)]
    L(ax, *f(z), lw=1.7); circ(ax, f([(189, 109)])[0], .18, fc='black')
    if thru: L(ax, *f([(189, 109), (W, 109)]), lw=1.7)
    L(ax, *f([(0, 105), (53, 105)]), lw=1.7)
    if arrow == 'in': ax.add_patch(Polygon(f([(18, 90), (18, 120), (42, 105)]), fc='black', ec='black'))
    if arrow == 'open': L(ax, *f([(33, 89), (10, 105), (33, 121)]), lw=1.7)
    if arrow == 'back': ax.add_patch(Polygon(f([(34, 90), (34, 120), (13, 105)]), fc='none', ec='black', lw=1.7))
    if stem:
        L(ax, (4.2, .5), (4.2, -4.2), lw=1.7); [L(ax, (4.2, .5 - .52 * i), (4.62, 0 - .52 * i), lw=1.3) for i in range(9)]; note(ax, 4.4, .85, 'M', 16); note(ax, 4.2, -4.6, 'N', 16)
    save(fig, ax, out)
q37(F('37_stem'), 1, stem=True); q37(F('37_opt1'), -1, zig=2); q37(F('37_opt2'), -1); q37(F('37_opt3'), 1, arrow='open', thru=True); q37(F('37_opt4'), -1, arrow='back', turn=-1)
# ---- Q39 picture coordinates
E_ = (396, 257, 75, 114); S39 = [T3_((190, 102), (300, 20), (411, 102), (370, 242), (229, 242)), T3_((190, 102), (127, 188), (127, 352), (190, 440), (318, 270)), R(127, 188, 257, 352), R(207, 242, 370, 405), [(411, 102), (478, 102), (478, 371), (399, 371)], [(399, 371), (399, 143), (470, 268)]]
bold = lambda *Z: lambda ax, T: [L(ax, *T(z), lw=4.2) for z in Z]
clk(F('39_stem'), 490, 450, S39, [(*E_, 0, 360)], size=(3.6, 4.2), lw=1.9, extra=bold([(229, 242), (370, 242)]))
clk(F('39_opt1'), 120, 160, [T3_((60, 5), (8, 74), (114, 74)), R(8, 74, 114, 148), [(60, 5), (92, 115)], [(73, 148), (73, 118), (114, 118)]], k=60, size=(2, 2.4), extra=bold([(92, 115), (114, 115)]))
clk(F('39_opt2'), 120, 210, [[(8, 90), (37, 8), (37, 204)], [(8, 90), (8, 204), (110, 204)], [(8, 132), (37, 132)], [(37, 8), (101, 118)], [(107, 2), (107, 208)]], [(37, 106, 66, 98, -90, 116)], k=60, size=(1.8, 3))
clk(F('39_opt3'), 150, 160, [T3_((8, 8), (136, 8), (136, 146), (52, 146)), [(8, 8), (119, 146)], [(2, 92), (77, 92), (77, 146)]], k=60, size=(2.3, 2.4), extra=bold([(52, 146), (142, 146)]))
mv = lambda P: [(x - 315, y - 138) for x, y in P]
clk(F('39_opt4'), 90, 245, [mv(p) for p in ([(399, 143), (399, 371)], [(399, 143), (370, 242), (370, 384)])], [(81, 119, 75, 114, 90, 270)], k=70, size=(1.6, 3), extra=bold(mv([(322, 242), (370, 242)])))
# ---- Q41 square paper standing on its corner
def dia(ax, x, solid, dash): [L(ax, *[(x + a, b) for a, b in p], lw=2.2) for p in solid]; [L(ax, *[(x + a, b) for a, b in p], lw=1.5, ls=(0, (5, 4))) for p in dash]
T_, B_, L_, R_, O_ = (0, 1), (0, -1), (-1, 0), (1, 0), (0, 0); ar = lambda ax, a, b, m=16: ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=m, lw=1.6, color='black', shrinkA=0, shrinkB=0))
fig, ax = new(8, 2.6); dia(ax, 0, [[T_, L_, B_, T_]], [[T_, R_, B_]]); ar(ax, (.2, .4), (-.24, .4)); dia(ax, 2.4, [[L_, O_, B_, L_]], [[L_, T_, R_, B_], [T_, O_]]); ar(ax, (2.2, .14), (2.2, -.24)); dia(ax, 4.8, [[L_, O_, B_, L_]], [[L_, T_, R_, B_], [T_, O_, R_]])
def bits(ax, x, sx, sy, tri=1, out=1):                                             # one quarter: square, triangle, arrow; tri = 1 point towards the middle line
    f = lambda a, b: (x + sx * a, sy * b); L(ax, *[f(a, b) for a, b in R(-.66, -.32, -.48, -.14)], lw=1.5); L(ax, *[f(a, b) for a, b in T3_((-.29, -.6), (-.09, -.6), (-.19, -.4))][::1] if tri > 0 else [f(a, b) for a, b in T3_((-.29, -.4), (-.09, -.4), (-.19, -.6))], lw=1.5)
    a, b = f(-.06, -.06), f(-.32, -.28); ar(ax, *((a, b) if out else (b, a)), 13)
bits(ax, 4.8, 1, 1); sv(fig, ax, '41_stem')
for i, (t, o) in enumerate((((1, 1, 1, 1), 0), ((-1, -1, -1, -1), 1), ((1, -1, 1, -1), 1), ((1, 1, 1, 1), 1))):
    fig, ax = new(2.6, 2.6); L(ax, T_, L_, B_, R_, T_, lw=1.7); [bits(ax, 0, a, b, k, o) for (a, b), k in zip(((1, 1), (-1, 1), (1, -1), (-1, -1)), t)]; sv(fig, ax, f'41_opt{i + 1}')
# ---- Q45 pentagon of six parts, 1 = upper right, then clockwise
PV = [(0, 1), (.98, .28), (.6, -.82), (0, -.82), (-.6, -.82), (-.98, .28)]
def pen(ax, x, k): c = (x, .28); V = [(x + a, b) for a, b in PV]; ax.add_patch(Polygon([c, V[k - 1], V[k % 6]], fc='black', ec='black')); L(ax, *V, V[0], lw=1.6); [L(ax, c, v, lw=1.4) for v in V]
fig, ax = new(8.4, 1.9); [(sq(ax, 2.6 * i - 1.3, -1.2, 2.6, 2.6, 1.6), pen(ax, 2.6 * i, k)) for i, k in enumerate((6, 2, 5, 3))]; sq(ax, 9.1, -1.2, 2.6, 2.6, 1.6); note(ax, 10.4, .1, '?', 28); sv(fig, ax, '45_stem')
for i, k in enumerate((4, 2, 1, 3)): fig, ax = new(2, 2); sq(ax, -1.3, -1.2, 2.6, 2.6, 1.6); pen(ax, 0, k); sv(fig, ax, f'45_opt{i + 1}')
# ---- data interpretation
pie2(F('105_stem'), [('X', 45), ('Y', 30), ('Z', 25)], title='Total number of students (boys and girls) = 3600', suf='%', names=True)
pie2(F('117_stem'), [('C1', 10), ('C2', 20), ('C3', 30), ('C4', 40)], title='Percentage distribution of books on different subjects', suf='%')
tab(F('121_stem'), [['Modes of transport', 'School bus', 'Bicycle', 'Walking', 'Other vehicles'], ['No. of boys', 80, 280, 130, 200], ['No. of girls', 140, 190, 90, 250]])
fig, A = plt.subplots(1, 2, figsize=(9.6, 4.6)); C8 = ['#8EA9DB', '#F4B183', '#BFBFBF', '#FFD966', '#9DC3E6', '#A9D18E']; NM = ['Australia', 'England', 'South Africa', 'Pakistan', 'Sri Lanka', 'New Zealand']
for ax, v, t in zip(A, ([20, 17, 15, 16, 18, 14], [12, 22, 16, 15, 20, 15]), ('Pie chart 1\nTotal runs scored during 2019-2020 = 4000', 'Pie chart 2\nTotal runs scored during 2020-2021 = 5000')):
    ax.pie(v, startangle=90, counterclock=False, colors=C8, wedgeprops=dict(edgecolor='white', lw=1.2)); s = 0
    for n, q in zip(NM, v): a = math.radians(90 - (s + q / 2) * 3.6); s += q; ax.text(.68 * math.cos(a), .68 * math.sin(a), n.replace(' ', '\n') + f'\n{q}%', ha='center', va='center', fontsize=9.5)
    ax.set_title(t, fontsize=11, fontweight='bold')
fig.savefig(F('128_stem'), dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
tab(F('137_stem'), [['Company', 'Total number of employees', 'Number of female employees'], ['P', 4560, 2210], ['Q', 4258, 1650], ['R', 3052, 1280], ['S', 4350, 1920]])
tab(F('138_stem'), [['City', 'Mobile-addicted population', 'Male : Female'], ['Hyderabad', '2,20,000', '7 : 8'], ['Mumbai', '3,50,000', '12 : 13'], ['Chennai', '2,00,000', '11 : 9'], ['Pune', '1,50,000', '9 : 11']])
tab(F('145_stem'), [['Schools', 'Total no. of students', 'Boys', 'Girls'], ['A', 2060, 1339, 721], ['B', 1880, 1034, 846], ['C', 2200, 990, 1210], ['D', 1680, 924, 756]])
tab(F('149_stem'), [['Year', '4AH', '7AH', '32AH', '35AH', '55AH', 'Total'], [1992, 75, 144, 114, 102, 108, 543], [1993, 90, 126, 102, 84, 126, 528], [1994, 96, 114, 75, 105, 135, 525], [1995, 105, 90, 150, 90, 75, 510], [1996, 90, 75, 135, 75, 90, 465], [1997, 105, 60, 165, 45, 120, 495], [1998, 115, 85, 160, 100, 145, 605]], [1] * 7, title='Types of batteries (sales in lakhs)')
tab(F('150_stem'), [['Schools', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'], ['P', 152, 160, 145, 156, 147, 144], ['Q', 148, 166, 150, 155, 157, 143], ['R', 161, 152, 140, 145, 143, 165], ['S', 159, 142, 149, 140, 142, 168], ['T', 147, 144, 158, 163, 154, 150], ['U', 150, 160, 162, 160, 160, 140], ['Total', 917, 924, 904, 919, 903, 910]], [1.2] + [.9] * 6)
# ---- solution figures
walk(F('21_sol'), [(0, 0), (-4, 0), (-4, 5), (2, 5), (2, 0)], .55, ((-2, -.5, '40 km'), (-4.9, 2.5, '50 km'), (-1, 5.5, '60 km'), (2.9, 2.5, '50 km')), ((0, 0, 0, .55, 'Start'),), ((0, 0), (2, 0), '20 km', 1, -.5), (4.4, 3), (4.4, 3.6))
fig, ax = new(4.8, 3); [ax.plot(x, y, 'o', color=BLUE, ms=7) for x, y in ((0, 0), (-2, 0), (-3, 1), (-1, 1), (1, -1), (-1, -1))]; [L(ax, (-3.4, k), (1.4, k), lw=.5, col='#bbb') for k in (-1, 0, 1)]; [L(ax, (k, -1.4), (k, 1.4), lw=.5, col='#bbb') for k in (-3, -2, -1, 0, 1)]
[note(ax, x + .18, y + .2, t, 14) for x, y, t in ((0, 0, 'E'), (-2, 0, 'B'), (-3, 1, 'A'), (-1, 1, 'F'), (1, -1, 'D'), (-1, -1, 'C'))]; arr(ax, (0, 0), (-2.93, .977), color=RED, ls=D); arr(ax, (1.9, .2), (1.9, .9), 13); note(ax, 1.9, 1.1, 'N', 14); sv(fig, ax, '40_sol')
fig, ax = new(4.2, 3.8); pyr(ax, 2.6, 2.6, '24 m', 'l = 20 m', 'h = 16 m'); sv(fig, ax, '101_sol')
fig, ax = new(3, 3); circ(ax, (0, 0), 1.3, fc=FILL); L(ax, (0, 0), (1.3, 0), col=BLUE); note(ax, .65, .16, '1.75 cm', 12, BLUE); note(ax, 0, -1.6, '2πr = 11 cm', 13, RED); sv(fig, ax, '103_sol')
fig, ax = new(3.4, 3.8); cone_(ax, 0, 1.1, 2.6, '5 cm', '', ll='13 cm'); txt(ax, -.1, 1, '12 cm', 12, BLUE, 'right', bg=True); sv(fig, ax, '106_sol')
fig, ax = new(4.6, 3.4); r = 1; O, A, Bp = (0, 0), (0, -1), (2.4, -1); circ(ax, O, r, lw=1.5); L(ax, (-1.6, -1), (3, -1)); L(ax, O, A, col=BLUE); L(ax, O, Bp, col=RED); rmark(ax, 0, -1, .16); m = (12 / 13, -5 / 13); ax.plot(*m, 'o', color='black', ms=5)
labels(ax, [(-.15, .12, 'O'), (0, -1.22, 'A'), (2.4, -1.22, 'B'), (m[0] + .12, m[1] + .2, 'R'), (-1.6, -1.22, 'P'), (3, -1.22, 'Q')]); note(ax, -.24, -.5, '5', 13, BLUE); note(ax, 1.2, -1.2, '12', 13); note(ax, .42, -.02, '5', 13, RED); note(ax, 1.75, -.5, '8', 13, RED); sv(fig, ax, '108_sol')
fig, ax = new(3.2, 3); ball(ax, 0, 0, 1.3); note(ax, .62, .15, '31.5 cm', 12, BLUE); note(ax, 0, -1.6, '4πr² = 12474 cm²', 13, RED); sv(fig, ax, '119_sol')
fig, ax = new(3.2, 3); ball(ax, 0, 0, 1.3); note(ax, .65, .15, '4 cm', 12, BLUE); note(ax, 0, -1.6, '4πr² = 64π cm²', 13, RED); sv(fig, ax, '129_sol')
fig, ax = new(5.4, 3.6); q, r_ = 60, 40; Q_, R__ = (0, 0), (3, 0); a = math.radians(q); b = math.radians(r_); t = 3 * math.sin(b) / math.sin(a + b); P_ = (t * math.cos(a), t * math.sin(a)); u, v = math.radians(q / 2), math.radians(70); s = 3 * math.sin(v) / math.sin(v - u); Sx = (s * math.cos(u), s * math.sin(u))
poly(ax, [Q_, R__, P_]); L(ax, R__, (5.4, 0)); L(ax, Q_, Sx, col=BLUE); L(ax, R__, Sx, col=RED); angle(ax, Sx, .75, 210, 250, '40°', 1.5); angle(ax, P_, .4, 240, 320, '80°', 1.9)
labels(ax, [(-.2, -.12, 'Q'), (3, -.25, 'R'), (P_[0], P_[1] + .25, 'P'), (Sx[0] + .2, Sx[1] + .1, 'S')]); sv(fig, ax, '143_sol')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1.5, lw=1.5); V = dict(E=cp(150, 1.5), F=cp(75, 1.5), G=cp(-20, 1.5), H=cp(-171, 1.5)); poly(ax, list(V.values())); [note(ax, x * 1.13, y * 1.13, k, 14) for k, (x, y) in V.items()]; note(ax, V['G'][0] - .38, V['G'][1] + .24, '57°', 13, RED); note(ax, V['E'][0] + .36, V['E'][1] - .22, '123°', 13, BLUE); sv(fig, ax, '146_sol')
fig, ax = new(4.8, 2.8); hemi(ax, 0, .8, '', up=True); hemi(ax, 2.8, 1.4, '', up=True); note(ax, .4, .32, '4 cm', 12, BLUE); note(ax, 3.5, .5, '7 cm', 12, BLUE); note(ax, 0, -.7, '4² = 16', 13, RED); note(ax, 2.8, -.7, '7² = 49', 13, RED); sv(fig, ax, '148_sol')
