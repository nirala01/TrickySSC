# Figures of set07 (29 June 2024 Shift 1): everything is redrawn.  python3 set07/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
def arr(ax, a, b, ms=16, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, lw=lw, color='black', shrinkA=0, shrinkB=0))
# ---- Q2 folded paper: quarter 80 x 135 (picture coordinates of the lower left quarter, y down)
K = .0105; W, H = 80 * K, 135 * K
ARW = [(25, 63), (7, 45), (17, 45), (17, 27), (33, 27), (33, 45), (43, 45), (25, 63)]; TRI = [(41, 84), (71, 84), (56, 57), (41, 84)]; COR = [(14, 88), (14, 123), (43, 123), (14, 88)]
def turn(P): m = min(b for _, b in P) + max(b for _, b in P); return [(a, m - b) for a, b in P]                  # the sign itself upside down, at the same place
def quarter(ax, X0, Y0, sx, up=0, own=()):                                       # sx = -1: turned left-right; up: upper half (turned over); own = signs that are not turned over there
    T = lambda a, b: (X0 + (a if sx > 0 else 80 - a) * K, Y0 + (b if up else 135 - b) * K)
    for i, P in enumerate((ARW, TRI, COR)): L(ax, *[T(*q) for q in (turn(P) if i in own else P)], lw=1.5)
fig, ax = new(6, 3.4); sq(ax, 0, 0, 2 * W, 2 * H, 1.6); X = 2.1; sq(ax, X, 0, W, 2 * H, 1.6); L(ax, (X + W, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4)
ax.add_patch(FancyArrowPatch((X + 1.35 * W, 1.4), (X + .6 * W, 1.4), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=15, lw=1.4, color='black'))
X = 4.2; sq(ax, X, 0, W, H, 1.6); L(ax, (X, H), (X, 2 * H), (X + 2 * W, 2 * H), (X + 2 * W, 0), (X + W, 0), ls=D, lw=1.4); L(ax, (X + W, H), (X + W, 2 * H), ls=D, lw=1.1)
ax.add_patch(FancyArrowPatch((X + .7 * W, H + .4), (X + .72 * W, H - .3), connectionstyle='arc3,rad=.5', arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black')); quarter(ax, X, 0, 1); sv(fig, ax, '2_stem')
for i, (l, r) in enumerate((((2,), ()), ((1,), (1,)), ((0,), (0,)), ((), ()))):
    fig, ax = new(1.9, 3.1); sq(ax, 0, 0, 2 * W, 2 * H, 1.8); quarter(ax, 0, 0, 1); quarter(ax, W, 0, -1); quarter(ax, 0, H, 1, 1, l); quarter(ax, W, H, -1, 1, r); sv(fig, ax, f'2_opt{i + 1}')
# ---- Q3 circle without a quarter + square (coordinates from the centre of the circle, y up)
def cut(ax, x, y, r, box_, sx=1, sy=1, q=None, lw=2):                            # sx, sy: turned left-right / upside down
    T = lambda *P: [(x + sx * a, y + sy * b) for a, b in P]; ang = lambda h: math.degrees(math.asin(h / r))
    x0, x1, y0, y1 = box_                                                        # box: x0 < x1, y0 < y1 (below the centre)
    a1 = 270 - math.degrees(math.asin(-x0 / r)); L(ax, *T(*arcp(0, 0, r, r, 90, a1)), lw=lw); a2 = ang(y1); L(ax, *T(*arcp(0, 0, r, r, 0, a2)), lw=lw)
    L(ax, *T((0, r), (0, 0), (r, 0)), lw=lw); L(ax, *T((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)), lw=lw)
    if q: L(ax, *T((0, r), (0, q), (0, 0), (q[0] if isinstance(q, tuple) else q, 0)), lw=lw)
B_ = (-.1, .51, -.89, -.28)
fig, ax = new(1.6, 1.8); cut(ax, 0, 0, .52, B_); sv(fig, ax, '3_stem')
def emb3(i, cx, cy, sx, sy, r, bx, tri, diag, k):                                # frame 1.96 x 1.96, y down in the picture
    fig, ax = new(2.3, 2.3); Y = lambda b: 1.96 - b; sq(ax, 0, 0, 1.96, 1.96, 2.2); cut(ax, cx, Y(cy), r, bx, sx, sy)
    ex = 1.96 if sx > 0 else 0; ey = 1.96 if sy > 0 else 0; c = (cx, Y(cy)); L(ax, (c[0], ey), c, (ex, c[1]), lw=2)
    p = (cx + sx * k, Y(cy) + sy * k * .92); L(ax, c, p, lw=2); L(ax, (p[0], ey), p, (ex, p[1]), lw=2)
    x0, y0, x1, y1 = tri; L(ax, (x0, Y(y0)), (x1, Y(y0)), (x1, Y(y1)), (x0, Y(y1)), (x0, Y(y0)), lw=2); L(ax, *(((x0, Y(y0)), (x1, Y(y1))) if diag else ((x0, Y(y1)), (x1, Y(y0)))), lw=2); sv(fig, ax, f'3_opt{i}')
emb3(1, 1.22, .67, 1, 1, .52, B_, (0, 1.08, .88, 1.96), 1, .37)
emb3(3, 1.22, 1.28, 1, -1, .52, B_, (0, 0, .88, .88), 0, .37)
emb3(4, .74, .67, -1, 1, .52, B_, (1.08, 1.08, 1.96, 1.96), 0, .37)
fig, ax = new(2.3, 2.3); Y = lambda b: 1.96 - b; sq(ax, 0, 0, 1.96, 1.96, 2.2); c = (1.22, Y(1.28)); r = .44                                    # choice 2: cut at the lower right, square at the left
L(ax, *arcp(*c, r, r, 0, 172), lw=2); L(ax, *arcp(*c, r, r, 231, 270), lw=2); L(ax, (c[0], 0), c, (1.96, c[1]), lw=2); p = (1.59, Y(1.62)); L(ax, c, p, lw=2); L(ax, (p[0], 0), p, (1.96, p[1]), lw=2)
sq(ax, .44, Y(1.72), .5, .51, 2); L(ax, (0, Y(.98)), (.88, Y(.98)), (.88, Y(0)), lw=2); L(ax, (0, Y(.98)), (.88, Y(0)), lw=2); sv(fig, ax, '3_opt2')
# ---- dice
dice(F('10_stem'), ('δ', 'γ', 'θ'), ('θ', 'α', 'π')); dice(F('44_stem'), (11, 12, 16), (15, 11, 13)); dice(F('49_stem'), (5, 2, 3), (5, 3, 4), (5, 4, 6))
# ---- five signs in a box: upper left, upper right, centre, lower left, lower right
PO = ((.3, 1.3), (1.3, 1.3), (.8, .8), (.3, .3), (1.3, .3))
def sign(ax, x, y, k):
    if k == '11': ax.add_patch(Circle((x, y), .17, color='black')); note(ax, x, y - .01, '11', 11, 'white')
    else: ax.text(x, y, k, ha='center', va='center', fontsize=17, fontweight='bold')
def rows(n, S, O):
    fig, ax = boxed(5); [sign(ax, 1.6 * i + a, b, k) for i, s in enumerate(S) for (a, b), k in zip(PO, s)]; note(ax, 7.2, .8, '?', 28); sv(fig, ax, f'{n}_stem')
    for i, s in enumerate(O): fig, ax = boxed(1, size=(1.9, 1.9)); [sign(ax, a, b, k) for (a, b), k in zip(PO, s)]; sv(fig, ax, f'{n}_opt{i + 1}')
h, e = 'ʧ', '!!'
rows(16, ((h, 'i', 't', e, 'f'), (e, 't', h, 'f', 'i'), ('f', h, e, 'i', 't'), ('i', e, 'f', 't', h)), ((h, 'f', 'i', 't', e), (e, h, 't', 'i', 'f'), ('t', 'f', 'i', h, e), ('t', e, h, 'i', 'f')))
rows(17, ('PASTO', 'TPOSA', 'STAOP', 'OSPAT'), ('AOTPS', 'PASTO', 'AOTSP', 'ATSOP'))
b, q, i8, p, y = '11', '»', '∞', '₱', 'Я'
rows(37, ((b, y, q, p, i8), (i8, y, b, p, q), (i8, p, y, b, q), (q, p, i8, b, y)), ((q, b, p, i8, y), (b, i8, p, q, y), (y, p, q, b, i8), (i8, q, y, p, b)))
# ---- Q20 mirror image
N, U, B = (1, 1), (-1, -1), (1, -1); Z = lambda s, v={}: [(k, *v.get(k, (-1, 1))) for k in s]
mirror(F, 20, '6Tpe3w', [Z('we3pT6', {'e': N, '3': N}), Z('w3epT6', {'w': B, 'e': N}), Z('w3epT6', {'e': U, 'p': U, 'T': U, '6': U}), Z('w3epT6')], gap=.8)
# ---- Q38 triangle with a square inside
def emb(name, x0, y0, lines, circles=(), lab=''):
    fig, ax = new(2.6, 2.4); T = lambda P: [((x - x0) / 70, -(y - y0) / 70) for x, y in P]; [L(ax, *T(l), lw=1.7) for l in lines]; [circ(ax, T([(x, y)])[0], r / 70, lw=1.7) for x, y, r in circles]
    if lab: note(ax, *T([(664, 143)])[0], lab, 15)
    sv(fig, ax, name)
emb('38_stem', 586, 14, [[(586, 123), (664, 14), (743, 123), (586, 123)], RR(638, 70, 690, 123)], lab='X')
emb('38_opt1', 671, 194, [RR(671, 234, 803, 361), [(671, 361), (737, 267), (803, 361)], RR(696, 288, 739, 333), [(740, 288), (807, 194), (873, 288), (739, 288)]])
emb('38_opt2', 672, 393, [RR(672, 393, 818, 555), [(672, 555), (745, 452), (818, 555)], RR(721, 504, 769, 555)], [(839, 474, 82)])
emb('38_opt3', 668, 589, [RR(668, 589, 881, 732), [(668, 708), (775, 593), (881, 708), (668, 708)], RR(668, 665, 725, 708), RR(741, 629, 809, 708), RR(824, 665, 881, 708)])
emb('38_opt4', 674, 761, [[(674, 922), (765, 803), (866, 922), (674, 922)], RR(674, 852, 738, 922)], [(817, 841, 80)])
# ---- Q46 four lines with letters
def lines4(ax, S, left=1, head=1):                                               # S: (letter, turned?) from top to bottom; left: lines start at the left side; head = 1 arrow to the letter, -1 away
    sq(ax, 0, 0, 2.16, 2.16, 1.7); X = lambda a: a if left else 2.16 - a
    for (t, m), yy in zip(S, (1.72, 1.26, .81, .37)):
        long_ = t in 'PD'; e_ = 1.2 if long_ else .5; L(ax, (X(0), yy), (X(e_), yy), lw=1.6); glyph(ax, X(e_ + .14), yy, t, .3, sx=-1 if m else 1, weight='normal')
        if long_: h_ = .92 if head > 0 else .78; L(ax, (X(h_ - .13 * head), yy + .12), (X(h_), yy), (X(h_ - .13 * head), yy - .12), lw=1.6)
S = lambda s, m=1: [(c_, m) for c_ in s]
fig, ax = new(3.3, 3.1); lines4(ax, S('PZDS', 0)); L(ax, (2.55, 2.45), (2.55, -.25), lw=1.8); [L(ax, (2.55, 2.3 - .27 * i), (2.75, 2.05 - .27 * i), lw=1.1) for i in range(9)]; note(ax, 2.55, 2.65, 'M', 16); note(ax, 2.55, -.48, 'N', 16); sv(fig, ax, '46_stem')
for i, a in enumerate(((S('PZDS'), 0, -1), (S('SDZP', 0), 1, 1), ([('P', 1), ('Z', 0), ('D', 1), ('S', 1)], 0, 1), (S('PZDS'), 0, 1))): fig, ax = new(2.1, 2.1); lines4(ax, *a); sv(fig, ax, f'46_opt{i + 1}')
# ---- directions
fig, ax = new(6, 4.2); Q_ = [(0, 0), (0, -4), (-2, -4), (-2, 0), (-6, 0)]
[arr(ax, a, b) for a, b in zip(Q_, Q_[1:])]; ax.add_patch(FancyArrowPatch((-6, .9), (0, .9), arrowstyle='<->', mutation_scale=14, lw=1.5, color=RED, ls=D)); [ax.plot(*q, 'o', color=BLUE) for q in (Q_[0], Q_[-1])]
[note(ax, *q) for q in ((.55, -2, '4 km'), (-1, -4.45, '2 km'), (-2.6, -2, '4 km'), (-4, -.45, '4 km'))]; note(ax, -3, 1.3, '6 km', 12, RED); note(ax, .6, .3, 'Cafe', 14, BLUE); note(ax, -6.5, .3, 'End', 14, BLUE); arr(ax, (-5.6, -3.2), (-5.6, -2.2)); note(ax, -5.6, -1.85, 'N', 14); sv(fig, ax, '8_sol')
path(F('28_sol'), [(0, 0), (-17, 0), (-17, -10), (23, -10), (23, 20), (0, 20)], ['17 km', '10 km', '40 km', '30 km', '23 km'], start='A', end='Q', soff=(3, -1), eoff=(-3, 1), back='20 km', boff=(4.5, 0, 'center'), sides=[-1, -1, -1, -1, -1])
# ---- data interpretation
tab(F('111_stem'), [['Tests', 'Maths', 'Physics', 'Chemistry'], [1, 80, 69, 91], [2, 94, 79, 85], [3, 88, 81, 95], [4, 92, 76, 90], [5, 96, 90, 84]], [1.1, 1.2, 1.3, 1.6])
tab(F('113_stem'), [['Company', 2012, 2013, 2014, 2015], ['A', 29, 37, 38, 42], ['B', 30, 38, 40, 39], ['C', 35, 30, 45, 43], ['D', 37, 35, 42, 45]], [1.5, 1, 1, 1, 1])
tab(F('117_stem'), [['Boys', 'Girls']] + [list(q_) for q_ in zip((56, 75, 34, 49, 89, 99, 94, 59, 82, 79), (35, 88, 95, 99, 67, 82, 97, 63, 79, 81))], [1.5, 1.5], h=.36, bold0=False)
tab(F('126_stem'), [['Students', 'Hindi', 'Maths', 'Science', 'Social'], ['Arnav', 83, 87, 90, 92], ['Ronak', 75, 89, 79, 82], ['Shivam', 88, 95, 90, 87], ['Sonu', 92, 85, 90, 88]], [1.5, 1.1, 1.1, 1.3, 1.1])
tab(F('139_stem'), [['Student', 'History\n(250)', 'Maths\n(200)', 'Economics\n(250)', 'Hindi\n(150)', 'English\n(150)'], ['Vikas', 60, 80, 90, 60, 95], ['Shyam', 90, 70, 80, 70, 40], ['Sohan', 70, 90, 95, 80, 75], ['Mohan', 80, 60, 70, 95, 80], ['Mohit', 90, 50, 85, 85, 80]], [1.4, 1.2, 1.2, 1.6, 1.2, 1.2], h=.54)
tab(F('140_stem'), [['School', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'], ['P', 152, 160, 145, 156, 147, 144], ['Q', 148, 166, 150, 155, 157, 143], ['R', 161, 152, 140, 145, 143, 165], ['S', 159, 142, 149, 140, 142, 168], ['T', 147, 144, 158, 163, 154, 150], ['U', 150, 160, 162, 160, 161, 140], ['Total', 917, 924, 904, 919, 904, 910]], [1.2] + [.95] * 6)
bars(F('146_stem'), ['2018', '2019', '2020', '2021'], [('Employees', [36, 32, 34, 37])], 40, 5, xl='Years', yl='Number of employees (in lakhs)', title='Strength of employees in a company', w=.5)
# ---- solution figures
fig, ax = new(4.6, 3.4); cub(ax, 3.6, 1.8, .9, 'length = 24 m', '12 m', '6 m'); note(ax, 2.1, -.85, '6 × 12 × 24 = 1728 m³', 12); sv(fig, ax, '104_sol')
fig, ax = new(3.4, 3.4); P_ = [(0, 0), (2.4, 0), (1.2, 1.2 * math.tan(math.radians(55)))]; poly(ax, P_); labels(ax, [(-.15, -.1, 'B'), (2.55, -.1, 'C'), (1.2, P_[2][1] + .18, 'A')]); note(ax, 1.2, 1.22, '70°', 12, RED); note(ax, .42, .17, '55°', 12, BLUE); note(ax, 1.98, .17, '55°', 12, BLUE)
[L(ax, (x - .07, .82), (x + .07, .9), lw=1.4) for x in (.6,)]; L(ax, (1.73, .9), (1.87, .82), lw=1.4); sv(fig, ax, '105_sol')
fig, ax = new(3.6, 3.2); cone_(ax, 0, 1.1, 1.6, '3 cm', '4 cm', ll='5 cm'); note(ax, 0, -1.05, 'CSA = π × 3 × 5 = 15π', 12); sv(fig, ax, '107_sol')
fig, ax = new(4.4, 2.4); P_ = [(0, 0), (2.6, 0), (-.9, 1.5)]; poly(ax, P_); labels(ax, [(-.05, -.18, 'P'), (2.75, -.05, 'R'), (-1, 1.65, 'Q')]); angle(ax, (0, 0), .3, 0, 121, '> 90°', 1.9); sv(fig, ax, '115_sol')
fig, ax = new(6.4, 3.2); cub(ax, 2.8, 1.8, .9, '70 cm', '44 cm', '20 cm'); arr(ax, (4.5, .6), (5.2, .6)); cyl(ax, 7.4, .5, 1.1, '7', '20 cm'); note(ax, 7.4, -.45, '20 candles', 12); sv(fig, ax, '135_sol')
fig, ax = new(3.8, 3.2); poly(ax, [(0, 0), (3.2, 0), (0, 2.4)]); rmark(ax, 0, 0); note(ax, 1.6, -.22, '8 cm', 13, BLUE); note(ax, -.42, 1.2, '6 cm', 13, BLUE); note(ax, 2.05, 1.4, '10 cm', 13, RED); note(ax, 1.6, -.6, '6 + 8 + 10 = 24 cm', 12); sv(fig, ax, '137_sol')
fig, ax = new(6, 3.2); R1, R2, d_ = .9, .6, 3.9; t = math.degrees(math.acos((R1 + R2) / d_)); P1 = cp(t, R1); P2 = (d_ + cp(180 + t, R2)[0], cp(180 + t, R2)[1])
circ(ax, (0, 0), R1); circ(ax, (d_, 0), R2); L(ax, (0, 0), (d_, 0), col='#777', ls=D); L(ax, (0, 0), P1, col=BLUE); L(ax, (d_, 0), P2, col=BLUE); L(ax, P1, P2, col=RED); note(ax, .02, .5, '3', 13, BLUE); note(ax, d_ + .02, -.36, '2', 13, BLUE); note(ax, 1.4, -.18, '13 cm', 12); note(ax, 2.05, .62, '12 cm', 13, RED); sv(fig, ax, '145_sol')
fig, ax = new(3.6, 3.4); cone_(ax, 0, 1.1, 1.8, '7 ft', '9 ft'); note(ax, 0, -1.05, 'V = 462 cubic ft', 12); sv(fig, ax, '149_sol')
fig, ax = new(3.4, 3.4); cone_(ax, 0, .6, 2.4, 'r = 1', '', ll='4.2'); note(ax, 0, -.95, 'CSA = 13.2', 12); sv(fig, ax, '150_sol')
