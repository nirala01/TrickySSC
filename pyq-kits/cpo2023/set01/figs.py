# Figures of set01 (3 October 2023 Shift 1): everything is redrawn.  python3 set01/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
# ---- Q1 embedded figure: box 440 x 375, the four choices are one picture turned over
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d), (a, b)]
B1 = [R(0, 0, 440, 375), [(220, 0), (220, 375)], [(0, 187), (440, 187)], [(220, 187), (327, 281), (220, 375)], [(440, 187), (327, 281), (440, 281)], [(327, 281), (327, 375)],
      [(145, 0), (145, 133), (0, 133), (145, 0)], [(340, 30), (390, 77), (363, 77), (363, 128), (318, 128), (318, 77), (291, 77), (340, 30)], [(35, 300), (118, 300), (118, 278), (160, 320), (118, 362), (118, 340), (35, 340), (35, 300)]]
A1 = [(220, 187, 110, 77, 0, 180), (220, 187, 110, 110, 180, 270)]
clk(F('1_stem'), 440, 375, [[(220, 110), (220, 375)], [(110, 187), (220, 187)], [(220, 187), (327, 281), (220, 375)]], [(220, 187, 110, 77, 90, 180)], size=(1.3, 2.4))
for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): clk(F(f'1_opt{i + 1}'), 440, 375, B1, A1, sx=a, sy=b)
# ---- dice
dice(F('7_stem'), (1, 6, 5), (1, 2, 6), (1, 4, 2)); dice(F('20_stem'), (1, 5, 2), (4, 6, 3), (5, 1, 4))
fig, ax = new(4.4, 2.1); cab(ax, 0, 0, 5, 1, 4, shade=True); cab(ax, 2.3, 0, 6, 5, 4, shade=True); sv(fig, ax, '16_stem')
# ---- Q8 dial: letters (text, x, y, turned?)
def dial(ax, m, keep='', hand=None):                                               # m = -1: mirror image; keep = letters that stay unturned; hand = -1 / 1: side of the short hand
    circ(ax, (0, 0), 1.25, lw=1.5); h = hand or m
    for t, x, y, s in (('2', 0, 1.02, 1), ('Λ', .68, .74, 1), ('P', .98, .07, 1), ('6', 0, -1.03, 1), ('7', -.72, -.68, 1), ('D', -1.03, .04, -1), ('S', -.72, .68, 1)): glyph(ax, x * m, y, t, .3, sx=1 if t in keep else s * m, weight='normal')
    ax.add_patch(Wedge((.76 * m, -.64), .13, 90, 270, fc='black' if m > 0 else 'white', ec='black', lw=1)); ax.add_patch(Wedge((.76 * m, -.64), .13, -90, 90, fc='white' if m > 0 else 'black', ec='black', lw=1))
    ax.plot(0, .05, 'o', color='black', ms=6); L(ax, (0, .05), (.44 * h, .05)); L(ax, *arcp(.58 * h, .05, .14 * h, .14, 100, 260)); arr(ax, (0, .05), (0, -.78), 13, 1.5)
fig, ax = new(4, 3); dial(ax, 1); L(ax, (1.9, -1.25), (1.9, 1.25)); ax.plot([1.9, 1.9], [-1.25, 1.25], 'o', color='black', ms=5); note(ax, 2.15, 1.35, 'M', 15); note(ax, 2.15, -1.35, 'N', 15); sv(fig, ax, '8_stem')
for i, (k, h) in enumerate((('SP', None), ('', 1), ('', None), ('6', None))): fig, ax = new(2.4, 2.4); dial(ax, -1, k, h); sv(fig, ax, f'8_opt{i + 1}')
# ---- Venn diagrams
two = [(0, 0, 1), (1.2, 0, 1), (3.4, 0, 1)]
for i, S in enumerate((VALL(), [(0, 0, 1.4), (-.38, 0, .55), (.38, 0, .55)], two, [(0, 0, 1), (0, 0, .5), (2.3, 0, 1)])): venn(F(f'12_opt{i + 1}'), *S)
for i, S in enumerate((VCH(), V3(), [(0, 0, 1.3), (0, 0, .55), (1.9, .05, 1)], VALL())): venn(F(f'50_opt{i + 1}'), *S)
# ---- Q15 dumb-bell with a box and two circles
def bell(ax, x0, dark, cs):
    sq(ax, x0, 0, 2.9, 1.75, 1.8); sq(ax, x0 + .6, .45, .27, .85); sq(ax, x0 + .87, .7, .8, .33); sq(ax, x0 + 1.67, .45, .27, .85); sq(ax, x0 + 1.94, .7, .42, .33, fc='black' if dark else 'white')
    for c in cs: circ(ax, (x0 + (.27 if c[0] == 'l' else 2.63), 1.48 if c[1] == 't' else .27), .14, lw=1.6)
fig, ax = new(8.6, 1.6); [bell(ax, 3.2 * i, d, c) for i, (d, c) in enumerate(((1, ('rt', 'rb')), (0, ('lt', 'rt')), (1, ('lt', 'lb'))))]; sq(ax, 9.6, 0, 2.9, 1.75, 1.8); note(ax, 11.05, .87, '?', 26); sv(fig, ax, '15_stem')
for i, (d, c) in enumerate(((0, ('lb', 'rb')), (1, ('lb', 'rb')), (1, ('rt', 'rb')), (0, ('rt', 'rb')))): fig, ax = new(2.6, 1.7); bell(ax, 0, d, c); sv(fig, ax, f'15_opt{i + 1}')
# ---- Q19 hexagon with a short line through a corner
def hx(ax, x0, flat, at, out=False):
    sq(ax, x0, 0, 2.2, 2.2); c = (x0 + 1.1, 1.1); poly(ax, ng(*c, 6, .55, 30 if flat else 0), 'white', 1.5); u = cp(at); L(ax, (c[0] + u[0] * (.55 if out else .3), c[1] + u[1] * (.55 if out else .3)), (c[0] + u[0] * .8, c[1] + u[1] * .8), lw=1.6)
fig, ax = new(7, 1.9); [hx(ax, 2.2 * i, f, a) for i, (f, a) in enumerate(((0, 150), (1, 60), (0, -30)))]; sq(ax, 6.6, 0, 2.2, 2.2); note(ax, 7.7, 1.1, '?', 28); sv(fig, ax, '19_stem')
for i, (a, o) in enumerate(((-60, 0), (120, 0), (-120, 0), (-120, 1))): fig, ax = new(2, 2); hx(ax, 0, 1, a, o); sv(fig, ax, f'19_opt{i + 1}')
# ---- Q26
clk(F('26_stem'), 568, 498, [R(0, 0, 568, 498), [(0, 0), (350, 498)], [(0, 498), (283, 0), (568, 498)], [(410, 0), (283, 249), (410, 498), (537, 249), (410, 0)], [(0, 498), (568, 185)]], size=(2.9, 2.6), k=200)
for i, S in enumerate(([[(0, 0), (0, 498), (350, 498), (0, 0)], [(0, 498), (156.5, 222.7)], [(0, 498), (252.3, 359)]], [[(0, 0), (412, 232), (0, 462), (0, 0)], [(0, 338), (205, 232), (412, 338), (205, 443), (0, 338)]],
                       [R(0, 0, 385, 427), [(0, 0), (245, 427)], [(385, 0), (0, 272)]], [R(0, 0, 398, 350), [(0, 232), (398, 232)], [(0, 232), (398, 0)]])): clk(F(f'26_opt{i + 1}'), 568, 498, S, size=(2.1, 2.3), k=200)
# ---- Q31 circle and square on a cross
def crs(ax, cir, squ):                                                             # corners: 'ul', 'ur', 'll', 'lr'
    circ(ax, (0, 0), 1, lw=1.6); L(ax, (-.4, -.42), (.4, .42)); L(ax, (-.4, .42), (.4, -.42)); P = dict(ul=(-.5, .52), ur=(.5, .52), ll=(-.5, -.52), lr=(.5, -.52)); circ(ax, P[cir], .15, fc='white', lw=1.5); x, y = P[squ]; sq(ax, x - .14, y - .14, .28, .28, 1.5, fc='white')
fig, ax = new(3, 2.4); crs(ax, 'ul', 'ur'); L(ax, (1.45, -1), (1.45, 1)); note(ax, 1.65, 1.02, 'M', 14); note(ax, 1.65, -1.02, 'N', 14); sv(fig, ax, '31_stem')
for i, (a, b) in enumerate((('lr', 'll'), ('lr', 'ur'), ('ll', 'lr'), ('ur', 'ul'))): fig, ax = new(2, 2); crs(ax, a, b); sv(fig, ax, f'31_opt{i + 1}')
# ---- Q40 net and four cubes
fig, ax = new(6.4, 4.6)
for t, x, y in (('A', 1, 3), ('Z', 0, 2), ('E', 1, 2), ('U', 2, 2), ('I', 1, 1), ('O', 1, 0)): sq(ax, 2 + x * .8, 2.4 + y * .8, .8, .8); note(ax, 2.4 + x * .8, 2.8 + y * .8, t, 14)
for i, c in enumerate((('A', 'I', 'O'), ('E', 'O', 'Z'), ('Z', 'A', 'E'), ('Z', 'U', 'I'))): cab(ax, 1.85 * i, 0, *c); note(ax, 1.85 * i + .5, -.35, str(i + 1), 14)
sv(fig, ax, '40_stem')
# ---- Q41 letters in boxes
def let(ax, x, t): sq(ax, x, 0, 1.9, 1.7, 1.7); note(ax, x + .95, .85, t if t == '?' else ' '.join(t), 26 if t == '?' else 15)
fig, ax = new(8.6, 1.7); [let(ax, 1.9 * i, t) for i, t in enumerate(('BLAST', 'LBPTS', 'SLBPT', 'LSCTP', '?'))]; sv(fig, ax, '41_stem')
for i, t in enumerate(('SLDPT', 'SCTPL', 'PLTSC', 'PLSCT')): fig, ax = new(1.9, 1.7); let(ax, 0, t); sv(fig, ax, f'41_opt{i + 1}')
# ---- data interpretation
tab(F('106_stem'), [['Area', 'Population', 'Males', 'Females', 'Children'], ['P', '10,000', '40%', '40%', '20%'], ['Q', '20,000', '30%', '40%', '30%'], ['R', '16,000', '50%', '30%', '20%'], ['S', '18,000', '45%', '35%', '20%']], [1, 1.5, 1.2, 1.2, 1.3])
pie2(F('108_stem'), [('Health', 5250), ('Clothing', 6125), ('Travelling', 7525), ('Food', 6475), ('Rent', 4200), ('Education', 5425)], title='Amount spent on different expenditures', suf='')
tab(F('112_stem'), [['Year', 'CS:\ncandidates', 'CS:\ngraduates', 'ES:\ncandidates', 'ES:\ngraduates'], [2020, 75, '60%', 89, '57%'], [2021, 110, '64%', 118, '65%'], [2022, 120, '80%', 135, '78%']], [.9, 1.5, 1.5, 1.5, 1.5], h=.55, title='Candidates (in thousands) and graduates among them')
bars(F('115_stem'), [2002, 2003, 2004, 2005, 2006, 2007, 2008], [('', [5.2, 6.5, 7.8, 9.9, 10.8, 9.5, 11.4])], 12, 2, xl='Years', yl='Export of apples (in lakhs of rupees)', w=.55)
tab(F('116_stem'), [['Year', 'Health', 'Housing', 'Transport', 'Education'], ['2018-2019', 6200, 6500, 7100, 8000], ['2019-2020', 7000, 6600, 7200, 8100], ['2020-2021', 7300, 6800, 7400, 8200], ['2021-2022', 7400, 7000, 7500, 8400]], [1.6, 1.2, 1.3, 1.45, 1.45])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.9), gridspec_kw=dict(width_ratios=[1, 1.5])); a.axis('off'); m = [('Jan', '5 : 7', 5), ('Feb', '6 : 7', 10), ('March', '3 : 2', 20), ('April', '8 : 7', 25), ('May', '4 : 5', 30), ('June', '3 : 4', 10)]
t = a.table(cellText=[[x, y] for x, y, _ in m], colLabels=['Month', 'Ratio (A : B)'], loc='center', cellLoc='center'); t.scale(1.1, 1.9); t.auto_set_font_size(False); t.set_fontsize(12); a.set_title('Total number of tourists = 60,000', fontsize=11, fontweight='bold')
w, _ = b.pie([z for *_, z in m], startangle=90, counterclock=False, colors=['#8EA9DB', '#F4B183', '#BFBFBF', '#FFD966', '#9DC3E6', '#A9D18E'], wedgeprops=dict(edgecolor='white', lw=1.2)); s = 0
for x, _, z in m: g = math.radians(90 - (s + z / 2) * 3.6); s += z; b.text(.7 * math.cos(g), .7 * math.sin(g), f'{z}%', ha='center', va='center', fontsize=11)
b.legend(w, [x for x, *_ in m], loc='center left', bbox_to_anchor=(1, .5), frameon=False, fontsize=11); fig.savefig(F('124_stem'), dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
pie2(F('136_stem'), [('Hindi', 15.5), ('English', 22.5), ('Maths', 20), ('Science', 30), ('Social', 12)], title='Marks scored by Ram', suf='%', names=True)
tab(F('137_stem'), [['City', 'Number of candidates\n(in lakh)', 'Passing : Failing'], ['A', 2.15, '4 : 2'], ['B', 1.14, '5 : 3'], ['C', 1.56, '6 : 4'], ['D', 2.35, '4 : 6']], [1, 2.9, 2.3], h=.55)
bars(F('139_stem'), ['1st division', '2nd division', '3rd division', 'Fail'], [('2008', [20, 60, 60, 30]), ('2009', [30, 60, 50, 50]), ('2010', [40, 60, 70, 30])], 80, 10, yl='Number of students', w=.26, cols=('white', 'black', '#8fa9d8'))
# ---- solution figures
walk(F('14_sol'), [(0, 0), (0, -7), (-5, -7), (-5, -4), (-4, -4), (-4, 0)], .38, ((1.1, -3.5, '7 km'), (-2.5, -7.7, '5 km'), (-6.1, -5.5, '3 km'), (-4.4, -4.6, '1 km'), (-5, -2, '4 km')), ((0, 0, .7, .3, 'Z'), (-4, 0, -4.7, .4, 'X')), ((-4, 0), (0, 0), '4 km east', -2, .7), (2.4, -2.4), (4, 4))
walk(F('48_sol'), [(0, 0), (0, 3), (-4, 3), (-4, -3), (0, -3)], .45, ((.95, 1.5, '3 km'), (-2, 3.6, '4 km'), (-5, 0, '6 km'), (-2, -3.6, '4 km')), ((0, 0, .6, 0, 'A'), (0, -3, .6, -3.1, 'B')), ((0, -3), (0, 0), '3 km north', 1.6, -1.5), (2.8, 1.2), (4.2, 3.8))
fig, ax = new(5, 3.2); cyl(ax, 0, .8, 2.5, 'r = 4', 'h = 5'); cyl(ax, 3.4, 1, 1, 'r = 5', 'h = 2'); note(ax, 0, -.6, '4² × 5 = 80', 13); note(ax, 3.4, -.6, '5² × 2 = 50', 13); sv(fig, ax, '101_sol')
fig, ax = new(5.4, 2.8)
for x, b, h, t, u in ((0, 2, 1.8, '6', '4'), (3.2, 1.8, 1.5, '5', '3')): poly(ax, [(x, 0), (x + b, 0), (x + .7, h)]); L(ax, (x + .7, 0), (x + .7, h), col=RED, ls=D); note(ax, x + .92, h * .32, t, 13, RED); note(ax, x + b / 2, -.25, 'base', 12, BLUE); note(ax, x + b / 2, -.6, 'area ' + u, 12)
sv(fig, ax, '118_sol')
fig, ax = new(3.4, 3.4); P_, Q_, R_ = cp(90, 1.5), cp(210, 1.5), cp(-30, 1.5); S_ = cp(-75, 1.5); circ(ax, (0, 0), 1.5, lw=1.5); L(ax, P_, Q_, R_, P_); L(ax, P_, S_, Q_, col=BLUE); labels(ax, [(0, 1.72, 'P'), (Q_[0] - .2, Q_[1] - .1, 'Q'), (R_[0] + .2, R_[1] - .1, 'R'), (S_[0] + .05, S_[1] - .22, 'S')]); note(ax, .86, -.52, '60°', 12, RED); note(ax, .13, -1.08, '60°', 12, RED); sv(fig, ax, '120_sol')
fig, ax = new(3.4, 3.2); cone_(ax, 0, 1.3, 2.2, '6 cm', '7 cm'); sv(fig, ax, '122_sol')
rtri(F('135_sol'), 36, 15, '36 cm', '15 cm', '39 cm'); rtri(F('150_sol'), 12, 5, '12 cm', '5 cm', '13 cm'); rtri(F('144_sol'), 21, 20, '21 cm', '20 cm', '29 cm')
fig, ax = new(5, 3.2); k = .1; a, b = math.sqrt(133) * k, math.sqrt(189) * k; circ(ax, (-a, 0), 1.3, lw=1.5); circ(ax, (b, 0), 1.5, lw=1.5); L(ax, (0, .6), (0, -.6), col=RED); L(ax, (-a, 0), (b, 0), col=BLUE); L(ax, (-a, 0), (0, .6), (b, 0)); rmark(ax, 0, 0, .12)
labels(ax, [(0, .95, 'A'), (0, -.95, 'B')]); note(ax, -.68, .5, '13', 13); note(ax, .8, .47, '15', 13); note(ax, .13, -.3, '6', 13, RED); note(ax, -a / 2 - .05, -.2, '√133', 13, BLUE); note(ax, b / 2 + .08, -.2, '√189', 13, BLUE); ax.plot([-a, b], [0, 0], 'o', color='black', ms=4); sv(fig, ax, '138_sol')
fig, ax = new(6, 3); e = .25; ax.add_patch(Polygon([(-1.4, 0), (1.4, 0), (.35, 2.1), (-.35, 2.1)], fc=FILL, ec='none')); ax.add_patch(Ellipse((0, 0), 2.8, .7, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((0, 2.1), .7, .2, fc='#eef4fc', ec='black', lw=1.3)); L(ax, (-1.4, 0), (-.35, 2.1)); L(ax, (1.4, 0), (.35, 2.1)); L(ax, (0, 0), (0, 2.1), col=RED, ls=D); L(ax, (0, 0), (1.4, 0), col=BLUE); note(ax, .7, -.17, '28', 13, BLUE); note(ax, .6, 2.25, '7', 13, BLUE); note(ax, .22, 1, '45', 13, RED)
arr(ax, (1.6, 1), (2.3, 1)); cyl(ax, 4.3, .95, 1.6, '21', '35', y=.1); sv(fig, ax, '141_sol')
