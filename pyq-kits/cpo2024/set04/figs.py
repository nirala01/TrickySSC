# Figures of set04 (28 June 2024 Shift 1): everything is redrawn.  python3 set04/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0))
def smooth(P, m=10):                                                             # Catmull-Rom curve through the points
    P = [P[0]] + list(P) + [P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i - 1:i + 3]
        for j in range(m):
            t = j / m; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * t ** 2 + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * t ** 3) for k in (0, 1)))
    return o + [P[-1]]
# ---- mirror images Q2, Q44
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 2, 'hj52dR', [Z('Rd25jh', {'2': N}), Z('Rd25jh'), Z('Rd25jh', {'d': U}), Z('Rd25jh', {'5': N, 'j': N})])
mirror(F, 44, 'TarpeD7', [Z('7DerpaT', {'7': U, 'r': N, 'p': N}), Z('7DepraT', {'D': N, 'r': U, 'a': U}), Z('7DepraT'), Z('7DepraT', {'e': U, 'r': U, 'p': B, 'a': U, 'T': B})])
# ---- Q7 transparent sheet
fig, ax = new(2.6, 2); sq(ax, 0, 0, 2.7, 2); L(ax, (0, 1), (2.7, 1)); arr(ax, (1.4, 1.04), (2.6, 1.9)); arr(ax, (1.4, .96), (2.6, .1)); sv(fig, ax, '7_stem')
for i, (a, b) in enumerate((((2.6, .06), (1.44, .94)), ((1.4, .94), (2.6, .08)), ((1.4, .06), (2.6, .93)), ((2.6, .92), (1.4, .08)))):
    fig, ax = new(2.6, 2); L(ax, (0, 1), (0, 2), (2.7, 2), (2.7, 1), ls=D); sq(ax, 0, 0, 2.7, 1); arr(ax, a, b); sv(fig, ax, f'7_opt{i + 1}')
# ---- dice
dice(F('21_stem'), (4, 3, 2), (4, 2, 5), (4, 5, 6)); dice(F('49_stem'), ('H', 'Z', 'X'), ('X', 'J', 'I')); dice(F('50_stem'), ('M', 'N', 'V'), ('N', 'W', 'L'))
# ---- Q24 circle, arcs and lines
def disc(ax, x0, pairs, lines, turn=0):
    x, y, r = x0 + .8, .8, .33; circ(ax, (x, y), r, lw=1.5)
    for q in pairs:
        for a in (0, 180): L(ax, *arcp(x, y, q, q, a + 8 + turn, a + 82 + turn), lw=1.4)
    for k in lines: L(ax, (x + k, .32), (x + k, 1.28), lw=1.5)
fig, ax = boxed(5)
for i, (p, l) in enumerate((((), ()), ((.2,), ()), ((.2,), (-.33,)), ((.15, .25), (-.33,)))): disc(ax, 1.6 * i, p, l)
note(ax, 7.2, .8, '?', 28); sv(fig, ax, '24_stem')
for i, (p, l, t) in enumerate((((.2,), (-.33, .33, .5), 0), ((.2,), (-.5, -.33, .33), 90), ((.2,), (-.33, .33), 45), ((.15, .25), (-.33, .33), 0))): fig, ax = boxed(1, size=(1.9, 1.9)); disc(ax, 0, p, l, t); sv(fig, ax, f'24_opt{i + 1}')
# ---- Q28 Venn diagrams
for i, S in enumerate(([(0, 0, 1), (-.28, 0, .55), (2.1, 0, .6)], [(0, 0, 1), (1.15, 0, 1), (.575, -1, 1)], [(0, 0, 1.3), (-.35, 0, .5), (.35, 0, .5)], [(0, 0, 1), (1.15, 0, 1), (3.3, 0, 1)])): venn(F(f'28_opt{i + 1}'), *S)
# ---- Q33, Q43 five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def rows(n, S, O):
    fig, ax = boxed(5); [note(ax, 1.6 * i + a, b, k, 17) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [note(ax, a, b, k, 17) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
rows(33, (('@', 'll', '!!', '&', 'µ'), ('&', '!!', '@', 'µ', 'll'), ('µ', '@', '&', 'll', '!!'), ('ll', '&', 'µ', '!!', '@')), (('!!', 'µ', 'll', '@', '&'), ('µ', '!!', '@', 'll', '&'), ('&', 'µ', '!!', '@', 'll'), ('ll', '!!', '@', '&', 'µ')))
S = '\\$'
rows(43, ((S, '9', '%', '0', '6'), ('%', S, '0', '6', '9'), ('0', '%', '6', '9', S), ('6', '0', '9', S, '%')), (('9', '6', S, '%', '0'), (S, '9', '%', '0', '6'), ('9', '6', S, '0', '%'), ('9', '6', '%', S, '0')))
# ---- Q41 folded and punched paper
tr = lambda ax, x, y, s, h=.18: L(ax, (x - h * .9 * s, y - h), (x + h * .9 * s, y), (x - h * .9 * s, y + h), (x - h * .9 * s, y - h), lw=1.6)
re_ = lambda ax, x, y: sq(ax, x - .14, y - .26, .28, .52)
def three(ax, x, y): tr(ax, x + .4, y, 1); re_(ax, x + 1, y); tr(ax, x + 1.6, y, -1)
fig, ax = new(6, 2); sq(ax, 0, 0, 2, 2); sq(ax, 2.5, 1, 2, 1); L(ax, (2.5, 1), (2.5, 0), (4.5, 0), (4.5, 1), ls=D); arr(ax, (3.5, .6), (3.5, 1.4)); sq(ax, 5, 1, 2, 1); three(ax, 5, 1.5); sv(fig, ax, '41_stem')
def paper(i, f): fig, ax = new(2, 2); sq(ax, 0, 0, 2, 2); f(ax); sv(fig, ax, f'41_opt{i}')
corner = lambda ax, a, b: [tr(ax, .35, y, 1) or tr(ax, 1.65, y, -1) for y in (a, b)]
paper(1, lambda ax: (corner(ax, .68, 1.32), re_(ax, 1, 1))); paper(2, lambda ax: (three(ax, 0, .5), three(ax, 0, 1.5)))
paper(3, lambda ax: (corner(ax, .28, 1.72), re_(ax, 1, 1), circ(ax, (1, .28), .15, lw=1.6), circ(ax, (1, 1.72), .15, lw=1.6))); paper(4, lambda ax: (corner(ax, .35, 1.65), re_(ax, 1, 1)))
# ---- Q46 embedded figure
def emb(name, x0, y0, lines, curves=(), circles=()):
    fig, ax = new(2.4, 2.4); T = lambda P: [((x - x0) / 100, -(y - y0) / 100) for x, y in P]; L(ax, *T([(x0, y0), (x0 + 290, y0), (x0 + 290, y0 + 290), (x0, y0 + 290), (x0, y0)]), lw=1.7)
    [L(ax, *T(p), lw=1.6) for p in lines]; [L(ax, *smooth(T(p)), lw=1.6) for p in curves]; [circ(ax, T([(x, y)])[0], r / 100, lw=1.6) for x, y, r in circles]; sv(fig, ax, name)
emb('46_stem', 78, 66, [[(188, 126), (188, 238), (270, 128), (270, 237)]], [[(248, 195), (205, 245), (180, 280), (173, 294), (190, 297), (217, 286)]])
emb('46_opt1', 157, 380, [[(267, 441), (267, 553), (349, 443), (349, 552)], [(267, 553), (206, 506), (267, 443), (349, 443), (404, 458), (349, 552)], [(352, 548), (365, 638), (206, 638), (267, 553)]], [[(327, 510), (284, 560), (259, 595), (252, 609), (269, 612), (296, 601)], [(327, 510), (337, 550), (340, 590), (325, 612), (311, 600), (304, 578), (289, 574), (276, 587), (280, 602), (296, 601)]])
emb('46_opt2', 153, 698, [[(222, 925), (222, 760), (329, 877), (329, 761)], [(251, 925), (251, 826)]], [[(251, 826), (280, 868), (308, 898), (330, 907), (350, 898), (358, 870), (361, 820), (356, 764)], [(222, 807), (202, 780), (205, 750), (232, 737), (258, 750), (261, 775), (254, 789)], [(358, 877), (373, 895), (368, 925), (340, 942), (312, 933), (303, 912), (304, 893)]])
emb('46_opt3', 153, 1011, [[(178, 1202), (225, 1087), (271, 1202), (342, 1087), (413, 1202), (178, 1202)], [(342, 1087), (342, 1240)], [(342, 1238), (383, 1262)]], [[(342, 1205), (326, 1212), (328, 1230), (342, 1238), (358, 1228), (361, 1212), (342, 1205)], [(342, 1238), (344, 1255), (357, 1265), (383, 1262)], [(383, 1262), (380, 1246), (391, 1235), (402, 1244), (411, 1249), (418, 1238), (413, 1223)]], [(189, 1077, 10), (216, 1072, 15)])
emb('46_opt4', 153, 1327, [[(222, 1541), (222, 1389), (329, 1497), (329, 1389)], [(245, 1389), (312, 1457), (312, 1389)], [(245, 1529), (245, 1455), (322, 1529)], [(351, 1402), (351, 1530)]], [[(227, 1540), (207, 1549), (198, 1570), (205, 1589), (227, 1590)], [(351, 1530), (373, 1549), (379, 1568), (367, 1584), (352, 1591)]])
# ---- Q92 periodic tables
def ptable(ax, X, Y, g, p, t, c=.3):
    top = lambda j: 1 if j in (1, g) else 2 if j == 2 or j > 12 else 4
    for j in range(1, g + 1):
        for i in range(top(j), p + 1): sq(ax, X + (j - 1) * c, Y - i * c, c, c, .9)
        note(ax, X + (j - .5) * c, Y - (top(j) - 1) * c + .13, str(j), 7.5)
    [note(ax, X - .14, Y - (i - .5) * c, str(i), 8) for i in range(1, p + 1)]; note(ax, X - .5, Y + .45, t, 15); note(ax, X + g * c / 2, Y + .5, 'Groups', 9); ax.text(X - .42, Y - p * c / 2, 'Periods', fontsize=9, rotation=90, ha='center', va='center')
fig, ax = new(9.6, 5); ptable(ax, 0, 0, 15, 6, 'a'); ptable(ax, 6.6, 0, 16, 6, 'b'); ptable(ax, 0, -3.1, 17, 7, 'c'); ptable(ax, 6.6, -3.1, 18, 7, 'd'); sv(fig, ax, '92_stem')
# ---- directions
path(F('22_sol'), [(0, 0), (-6, 0), (-6, -8), (0, -8)], ['6 km', '8 km', '6 km'], start='A', end='B', soff=(.7, .4), eoff=(.8, -.2), back='8 km', boff=(.4, 0, 'left'), sides=[-1, -1, -1])
path(F('38_sol'), [(0, 0), (-5, 0), (-5, -6), (6, -6), (6, 0), (12, 0)], ['5 km', '6 km', '11 km', '6 km', '6 km'], start='A', end='B', soff=(.4, .9), eoff=(.8, .8), back='12 km', boff=(-2.6, -.9, 'center'), sides=[-1, -1, -1, -1, 1])
# ---- data interpretation
tab(F('104_stem'), [['Subjects', '80 and\nabove', '60 and\nabove', '40 and\nabove', '20 and\nabove', '0 and\nabove'], ['Maths', 12, 35, 80, 94, 100], ['Science', 16, 43, 76, 88, 100], ['Average\n(Aggregate)', 14, 39, 78, 91, 100]], [1.85] + [1.1] * 5, h=.6, title='Marks out of 100')
bars(F('109_stem'), list('ABCDEF'), [('2021', [80, 75, 95, 85, 75, 70]), ('2022', [105, 65, 110, 95, 95, 80])], 120, 20, yl='Sales (in thousands)', cols=('#4472c4', '#ed7d31'))
tab(F('119_stem'), [['Game / School', 'A', 'B', 'C', 'D', 'E'], ['Cricket', 100, 150, 200, 300, 200], ['Tennis', 200, 220, 210, 210, 230], ['Football', 150, 170, 130, 150, 150], ['Basketball', 180, 170, 150, 130, 120], ['Badminton', 100, 150, 120, 130, 150]], [2.1] + [.9] * 5)
fig, ax = plt.subplots(figsize=(6.4, 3.8)); C5 = list('ABCDE'); dm, pr = [35, 25, 30, 30, 40], [30, 40, 25, 40, 45]
ax.barh([i + .16 for i in range(5)], pr, .32, color='#ed7d31', label='production'); ax.barh([i - .16 for i in range(5)], dm, .32, color='#4472c4', label='demand')
[ax.text(v + .6, i + d, str(v), va='center', fontsize=10) for s, d in ((pr, .16), (dm, -.16)) for i, v in enumerate(s)]
ax.set_yticks(range(5)); ax.set_yticklabels(C5); ax.set_xlim(0, 50); ax.set_xticks(range(0, 51, 10)); ax.grid(axis='x', color='#bbb', lw=.7); ax.set_axisbelow(True); ax.set_xlabel('Demand and production (in hundreds)'); ax.legend(loc='center left', bbox_to_anchor=(1.01, .5), frameon=False); [ax.spines[s].set_visible(False) for s in ('top', 'right')]
fig.savefig(F('127_stem'), dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
tab(F('144_stem'), [['Year', 'Gross turnover'], [2016, 12], [2017, 18], [2018, 25], [2019, 25], [2020, 30]], [1.1, 2.3])
pie2(F('145_stem'), [('Milk', 8), ('Education', 25), ('Electricity', 19), ('Phone', 10), ('Grocery', 20), ('Fuel', 12), ('Investment', 6)], suf='%', title='Monthly budget of a family')
fig, ax = new(5.6, 4.6); H = .42
def grid(x, y, R, w):
    X = [x]; [X.append(X[-1] + a) for a in w]; n = len(R); [L(ax, (x, y - i * H), (X[-1], y - i * H), lw=1.1) for i in range(n + 1)]; [L(ax, (a, y), (a, y - n * H), lw=1.1) for a in X]
    [ax.text((X[j] + X[j + 1]) / 2, y - (i + .5) * H, str(t), ha='center', va='center', fontsize=12, fontweight='bold' if i == 0 or j == 0 else 'normal') for i, r in enumerate(R) for j, t in enumerate(r)]
grid(0, 0, [['City', 'P', 'Q', 'R', 'S'], ['Number of candidates', '1.10', '2.26', '2.12', '1.46']], [3.5, .85, .85, .85, .85]); ax.text(0, -1.25, 'Ratio of candidates passing and failing within the city:', fontsize=11.5, va='center')
grid(0, -1.5, [['City', 'Passing', 'Failing'], ['P', 6, 5], ['Q', 3, 7], ['R', 5, 7], ['S', 3, 5]], [.9, 1.4, 1.4]); sv(fig, ax, '146_stem')
# ---- solution figures
fig, ax = new(4.6, 2.2); P = [(0, 0), (3.4641, 0), (1.7320, 1)]; poly(ax, P); angle(ax, P[0], .7, 0, 30, '30°', 1.5); angle(ax, P[1], .7, 150, 180, '30°', 1.5); angle(ax, P[2], .28, 210, 330, '120°', 1.7); note(ax, 1.73, -.3, '30° + 30° + 120° = 180°', 12); sv(fig, ax, '106_sol')
fig, ax = new(4.8, 2.9); ball(ax, 0, 0, 1.4); [ball(ax, 2.9 + 1.55 * (k % 4), .75 - 1.5 * (k // 4), .7) for k in range(8)]; note(ax, 1.8, 0, '=', 20); note(ax, 0, -1.8, 'R = 5 cm', 12, BLUE); note(ax, 5.2, -1.8, '8 laddoos, r = 2.5 cm', 12, BLUE); sv(fig, ax, '113_sol')
def tri369(n, A, S=()):
    fig, ax = new(4.4, 3); s_ = math.sqrt(3); poly(ax, [(0, 0), (s_ * 1.9, 0), (0, 1.9)]); rmark(ax, 0, 0, .16); angle(ax, (s_ * 1.9, 0), .8, 150, 180, A[0], 1.45); angle(ax, (0, 1.9), .4, 270, 330); txt(ax, .12, 1.28, A[1], 12, RED); txt(ax, .22, .26, A[2], 12, RED)
    [txt(ax, *q, 13, BLUE, 'center') for q in S]; sv(fig, ax, n)
tri369('114_sol', ('x = 30°', '2x = 60°', '3x = 90°')); tri369('132_sol', ('30°', '60°', '90°'), ((-.18, .95, '1'), (1.6, -.2, '√3'), (1.85, 1.15, '2')))
fig, ax = new(3.2, 3.2); ball(ax, 0, 0, 1.4, 'r = 7 cm'); note(ax, 0, -1.7, 'area = 616 cm²', 12); sv(fig, ax, '115_sol')
fig, ax = new(5, 3.6); cone_(ax, 0, 1.25, 3, '5 cm', '6 cm'); cyl(ax, 3.4, .625, 1.5, '2.5', '3 cm'); sv(fig, ax, '129_sol')
fig, ax = new(3.4, 2.4); hemi(ax, 0, 1.4, 'r = 9 cm'); sv(fig, ax, '138_sol')
fig, ax = new(3.2, 3.2); cub(ax, 2.2, 2.2, 2.2, '8 cm', '8 cm', '8 cm'); sv(fig, ax, '141_sol')
fig, ax = new(3.6, 3.6); sector(ax, 0, 0, 1.6, 60, '21 cm', '60°', 'shaded area = 231 cm²'); sv(fig, ax, '149_sol')
