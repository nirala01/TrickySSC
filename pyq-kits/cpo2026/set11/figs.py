# Figures of set11 (28 Nov 2026 Shift 1): everything is redrawn, no pictures of the PDF are needed.  python3 set11/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
D = os.path.join(H, 'fig'); s3 = 3 ** .5; os.makedirs(D, exist_ok=True)
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
def L(ax, *P, lw=1.8, ls='-', col='black'): ax.plot([p[0] for p in P], [p[1] for p in P], color=col, lw=lw, ls=ls, solid_joinstyle='round', solid_capstyle='round')
R_ = lambda ax, x, y, w, h, fc='none', lw=1.7: ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec='black', lw=lw))
ng = lambda x, y, n, r, a=0: [(x + r * math.sin(math.radians(a + 360 * k / n)), y + r * math.cos(math.radians(a + 360 * k / n))) for k in range(n)]
star = lambda x, y, n, R, r, a=0: [(x + q * math.sin(math.radians(a + 180 * k / n)), y + q * math.cos(math.radians(a + 180 * k / n))) for k in range(2 * n) for q in [R if k % 2 == 0 else r]]
PG = lambda ax, P, fc='white', lw=1.6: ax.add_patch(Polygon(P, fc=fc, ec='black', lw=lw))
# Q1 letter grids
def grid(ax, x, rows, sz):
    R_(ax, x, 0, 3, 3, lw=2.4)
    for j, r in enumerate(rows):
        for i, c in enumerate(r): ax.text(x + .5 + i, 2.5 - j, c, ha='center', va='center', fontsize=sz, fontweight='bold')
fig, ax = new(8.4, 1.7); G = ['TSP QMB FGH', 'SPT MBQ GHF', 'GHF SPT MBQ', 'HFG PTS BQM', 'BQM HFG PTS']
for i, g in enumerate(G): grid(ax, 3 * i, g.split(), 14)
R_(ax, 15, 0, 3, 3, lw=2.4); note(ax, 16.5, 1.5, '?', 26); save(fig, ax, f'{D}/Q1_stem.png')
for i, g in enumerate(('TSP QMB FGH', 'QMB GFH STP', 'QMB FGH TSP', 'PTS BQM HFG')): fig, ax = new(1.7, 1.7); grid(ax, 0, g.split(), 17); save(fig, ax, f'{D}/Q1_opt{i + 1}.png')
# Q5
fig, ax = new(2.9, 2.9); R_(ax, -2, -2, 4, 4); R_(ax, -1, -1, 2, 2); L(ax, (-2, -2), (2, 2)); L(ax, (-2, 2), (2, -2)); L(ax, (0, -2), (0, 2)); L(ax, (-2, 0), (2, 0)); save(fig, ax, f'{D}/Q5_stem.png')
# Q16: (side: left/right, above/below) stacks; w = white, b = black, first = next to the line
def q16(ax, x, y, S):
    R_(ax, x, y, 4, 4.6); L(ax, (x + .3, y + 2.3), (x + 3.7, y + 2.3))
    for sd, up, st in S:
        for k, c in enumerate(st): R_(ax, x + (.35 if sd == 'l' else 3), y + 2.3 + (.6 * k if up else -.6 * (k + 1)), .6, .6, 'black' if c == 'b' else 'white', 1.4)
fig, ax = new(7, 4)
for i, S in enumerate(([('r', 1, 'b')], [('l', 0, 'b'), ('r', 1, 'w')], [('l', 0, 'w'), ('r', 1, 'wb')], [('l', 0, 'wb'), ('r', 1, 'ww')])): q16(ax, 4 * i, 6.6, S); note(ax, 4 * i + 2, 6, 'ABCD'[i], 14)
for i, S in enumerate(([('l', 1, 'w'), ('r', 1, 'w')], [('l', 1, 'ww'), ('r', 0, 'b')], [('l', 0, 'ww'), ('r', 1, 'wwb')], [('l', 1, 'b'), ('l', 0, 'w'), ('r', 1, 'w')], [('l', 1, 'wb'), ('r', 0, 'wwb')])): q16(ax, 4 * i, 0, S); note(ax, 4 * i + 2, -.65, str(i + 1), 14)
save(fig, ax, f'{D}/Q16_stem.png')
# Q19: triangle direction, star corner, circle corner
def q19(ax, x, y, t, s, c):
    R_(ax, x - 2, y - 2, 4, 4); R_(ax, x - 1.45, y - 1.45, 2.9, 2.9, lw=1.4); k = {'TR': (.95, .95), 'BR': (.95, -.95), 'BL': (-.95, -.95), 'TL': (-.95, .95)}
    circ(ax, (x + k[c][0], y + k[c][1]), .47, lw=1.5); PG(ax, star(x + k[s][0], y + k[s][1], 5, .34, .14), 'black', .5); PG(ax, ng(x, y, 3, .5, t))
fig, ax = new(7.4, 4)
for i, F in enumerate(((90, 'TR', 'BL'), (180, 'BR', 'TR'), None, (0, 'TL', 'TR'), (90, 'TR', 'BL'))):
    if F: q19(ax, 4 * i, 5.4, *F)
    else: R_(ax, 4 * i - 2, 3.4, 4, 4); note(ax, 4 * i, 5.4, '?', 28)
for i, F in enumerate(((90, 'TL', 'BL'), (270, 'BL', 'BL'), (90, 'BL', 'TR'), (90, 'BL', 'BL'))): q19(ax, 4 * i, 0, *F); note(ax, 4 * i, -2.6, str(i + 1), 14)
save(fig, ax, f'{D}/Q19_stem.png')
# Q20: c circle, o oval, t right triangle, r rectangle, p pentagon, 4 / 5 / 6 stars
def sh(ax, x, y, t):
    if t in 'co': ax.add_patch(Ellipse((x, y), .95 if t == 'o' else .72, .72, fc='white', ec='black', lw=1.6))
    elif t == 't': PG(ax, [(x - .33, y - .3), (x + .4, y - .3), (x - .33, y + .34)])
    elif t == 'r': PG(ax, [(x - .4, y - .25), (x + .4, y - .25), (x + .4, y + .25), (x - .4, y + .25)])
    elif t == 'p': PG(ax, ng(x, y - .02, 5, .4))
    else: PG(ax, star(x, y, int(t), .42, {'4': .14, '5': .18, '6': .25}[t]))
fig, ax = new(8, 2.7)
for i, S in enumerate(('ctrooP', 'p4cpp5', '4rctr6', 'rctrr4', 'tpott4')):
    x = 3.6 * i; R_(ax, x - 1.8, -2.4, 3.6, 4.8); R_(ax, x - 1.25, -1.9, 2.5, 3.8)
    L(ax, (x, -1.9), (x, 1.9), lw=1.5); L(ax, (x - 1.25, -.63), (x + 1.25, -.63), lw=1.5); L(ax, (x - 1.25, .63), (x + 1.25, .63), lw=1.5)
    for k, t in enumerate(S.lower()): sh(ax, x + (-.625, .625)[k % 2], (1.27, 0, -1.27)[k // 2], t)
    note(ax, x, -2.95, f'({i + 1})', 14)
save(fig, ax, f'{D}/Q20_stem.png')
# Q21: folds and holes; the correct answer is worked out by reflection in the two fold lines
HX = [(0, 11.1), (3.5, 8.4), (3.5, 2.8), (0, 0), (-3.5, 2.7), (-3.5, 8.3)]; F1 = ((-3.5, 2.7), (3.5, 4.7)); F2 = ((0, 11.1), (3.5, 4.7))
def refl(p, l):
    (a, b), (c, d) = l; dx, dy = c - a, d - b; t = ((p[0] - a) * dx + (p[1] - b) * dy) / (dx * dx + dy * dy); q = (a + t * dx, b + t * dy); return (2 * q[0] - p[0], 2 * q[1] - p[1])
tl, two, three = (-2.75, 7.9), [(1, 7.8), (1.55, 6.8)], [(-1.9, 5), (-2.4, 3.8), (-1.1, 4.2)]
def hx(ax, x, y, holes=(), fc='white'):
    PG(ax, [(x + a, y + b) for a, b in HX], fc, 1.7)
    for a, b in holes: circ(ax, (x + a, y + b), .36, lw=1.4)
fig, ax = new(6.8, 5); Y = 14.6; S = 9.2; mv = lambda i, y, *P: [(S * i + a, y + b) for a, b in P]
hx(ax, 0, Y); L(ax, *mv(0, Y, *F1), ls=':'); ax.add_patch(FancyArrowPatch((-.1, Y + 1.7), (.1, Y + 5.4), connectionstyle='arc3,rad=-.35', arrowstyle='-|>', mutation_scale=13, lw=1.5, color='black'))
PG(ax, mv(1, Y, F1[0], HX[5], HX[0], HX[1], F1[1]), lw=1.7); L(ax, *mv(1, Y, F1[0], HX[3], HX[2], F1[1]), ls=':'); L(ax, *mv(1, Y, *F2), ls=':'); ax.add_patch(FancyArrowPatch((S + 2.7, Y + 8.5), (S + .8, Y + 7), connectionstyle='arc3,rad=.35', arrowstyle='-|>', mutation_scale=13, lw=1.5, color='black'))
PG(ax, mv(2, Y, F1[0], HX[5], HX[0], F1[1]), lw=1.7); L(ax, *mv(2, Y, F1[0], HX[3], HX[2], HX[1], HX[0]), ls=':')
for p in [tl] + two + three: circ(ax, mv(2, Y, p)[0], .36, lw=1.4)
for i, t in enumerate('XYZ'): note(ax, S * i, Y - 1.1, t, 14)
r2 = two + [refl(p, F2) for p in two]; r3 = three + [refl(p, F1) for p in three]
A1 = [tl] + r2 + [(-2.6, 4.7), (-1.5, 4.2), (-2.5, 3.4), (-.5, 3.1), (-1.6, 2.4), (-.3, 2), (2.6, 3.3)]
A2 = [tl, (1.1, 8), (2.6, 8), (1.1, 6.6), (2.6, 6.6), (-2.4, 4.4), (-2.4, 3.2), (-1.2, 3.8), (-1.2, 2.6), (-.1, 3.1), (-.1, 1.9)]
A4 = [tl] + r2 + three + [(1.6, 4.3), (2.7, 3.8), (1, 3.3), (2.3, 2.7)]
for i, A in enumerate((A1, A2, [tl] + r2 + r3, A4)): hx(ax, S * i, 0, A); note(ax, S * i, -1.2, str(i + 1), 14)
save(fig, ax, f'{D}/Q21_stem.png')
# Q22
def box(ax, x, y, s=2): R_(ax, x - s, y - s, 2 * s, 2 * s, lw=2)
fig, ax = new(6.6, 3.8); Y = 5.6
for i in range(4): box(ax, 4.4 * i, Y); note(ax, 4.4 * i, Y - 2.7, 'ABCD'[i], 14)
q = lambda x, y, r=1.25: [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
PG(ax, q(0, Y)); L(ax, (-1.25, Y - 1.25), (1.25, Y + 1.25)); PG(ax, q(4.4, Y)); PG(ax, [(4.4 - 1.25, Y - 1.25), (4.4 + 1.25, Y + 1.25), (4.4 - 1.25, Y + 1.25)], 'black'); circ(ax, (8.8, Y), 1.4, lw=1.6); L(ax, (7.4, Y), (10.2, Y)); note(ax, 13.2, Y, '?', 28)
for i in range(5): box(ax, 4.4 * i, 0); note(ax, 4.4 * i, -2.7, str(i + 1), 14)
PG(ax, q(0, 0)); PG(ax, [(-1.25, 1.25), (1.25, 1.25), (1.25, -1.25)], 'black'); PG(ax, q(4.4, 0), 'black'); circ(ax, (8.8, 0), 1.4, lw=1.6)
for x, a, b in ((13.2, 180, 360), (17.6, 0, 180)): circ(ax, (x, 0), 1.4, lw=1.6); ax.add_patch(Wedge((x, 0), 1.4, a, b, fc='black', ec='black'))
save(fig, ax, f'{D}/Q22_stem.png')
# Q23
def psign(ax, x, y, sq, cross=0, empty=0):
    r = .42
    if sq: PG(ax, q(x, y, r))
    else: circ(ax, (x, y), r, fc='white', lw=1.6)
    if empty: return
    if cross: L(ax, (x - r, y - r), (x + r, y + r), lw=1.4); L(ax, (x - r, y + r), (x + r, y - r), lw=1.4)
    else: L(ax, (x - r, y), (x + r, y), lw=1.4); L(ax, (x, y - r), (x, y + r), lw=1.4)
RC = lambda ax, x, y: PG(ax, [(x, y), (x + 1.4, y), (x + 1.4, y + 2), (x, y + 2)])
fig, ax = new(6, 4); Y = 6
for i in range(4): R_(ax, 4 * i - 2, Y - 2, 4, 4); note(ax, 4 * i, Y - 2.65, 'ABCD'[i], 14); R_(ax, 4 * i - 2, -2, 4, 4); note(ax, 4 * i, -2.65, str(i + 1), 14)
PG(ax, [(-1.2, Y - 1.6), (.9, Y - 1.6), (-.15, Y + .2)]); L(ax, (-.15, Y + .2), (.5, Y + 1.25)); psign(ax, .65, Y + 1.45, 0)
PG(ax, [(3.6, Y - .4), (5.6, Y - .4), (4.6, Y + 1.5)]); L(ax, (3.6, Y - .4), (3.05, Y - 1.3)); psign(ax, 2.95, Y - 1.45, 0)
RC(ax, 7.1, Y - 1.7); L(ax, (8.5, Y + .3), (8.5, Y + 1)); psign(ax, 8.5, Y + 1.4, 1); note(ax, 12, Y, '?', 28)
RC(ax, -.8, -.3); L(ax, (.6, -.3), (.6, -1)); psign(ax, .6, -1.4, 1); RC(ax, 2.6, -1.4); L(ax, (4, .6), (4.7, .6)); psign(ax, 5.1, .6, 1); RC(ax, 8.1, -1.4); L(ax, (8.1, .6), (7.5, .6)); psign(ax, 7.1, .6, 1, 1); RC(ax, 11.6, -1.7); L(ax, (11.6, .3), (11.6, 1)); psign(ax, 11.6, 1.4, 1, 0, 1); save(fig, ax, f'{D}/Q23_stem.png')
# Q24
def pane(ax, x, y, *S):
    R_(ax, x - 2.4, y - 2.4, 4.8, 4.8); R_(ax, x - 1.9, y - 1.9, 3.8, 3.8, lw=1.5)
    for s in S: L(ax, *[(x + a, y + b) for a, b in s], lw=1.5)
fig, ax = new(6.4, 3.9); W, h = 1.9, 1; H1, H2 = ((-W, h), (W, h)), ((-W, -h), (W, -h)); Z = ((-W, -h), (W, h)); pane(ax, 0, 6, H1, H2, Z); note(ax, 3.4, 6, '(X)', 14)
pane(ax, 0, 0, H1, H2, Z, ((-W, h), (W, -W)), ((-W, W), (W, -h))); pane(ax, 4.8, 0, ((-.9, -W), (-.9, W)), ((-W, .4), (W, .4)), ((-.9, W), (W, -W))); pane(ax, 9.6, 0, H1, H2, ((-.65, -W), (-.65, W)), ((0, -W), (0, W)), ((-.65, W), (.6, -W), (W, W))); pane(ax, 14.4, 0, H1, H2, ((-W, 0), (W, 0)), ((-W, h), (W, 0)), ((-W, 0), (W, -h)))
for i in range(4): note(ax, 4.8 * i, -3.1, f'({i + 1})', 14)
save(fig, ax, f'{D}/Q24_stem.png')
# Q53 bar graph (scale starts at 80 as in the paper), Q64 pie chart
fig, ax = plt.subplots(figsize=(6.4, 3.8)); X = ['Fiction', 'History', 'Science', 'Art', 'Travel']; V = [250, 100, 180, 120, 90]; ax.bar(X, V, width=.4, color='#5b7fb5')
for k, v in enumerate(V): ax.text(k, v + 2, str(v), ha='center', fontsize=11)
ax.set_ylim(80, 265); ax.set_yticks([80, 130, 180, 230]); ax.set_title('Books Borrowed', fontsize=12); ax.set_ylabel('Number of books'); ax.set_xlabel('Genre'); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q53_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
pie(f'{D}/Q64_stem.png', [('Computer Science', 25), ('Business Administration', 25), ('Psychology', 20), ('Engineering', 20), ('Arts/Humanities', 10)], 'Students in different streams')
# Q72 figure (solution figure: half chord marked); outer radius 2, inner radius 1
def v72(out, sol):
    fig, ax = new(3.7, 3.7); circ(ax, (0, 0), 2, lw=1.7); circ(ax, (0, 0), 1, lw=1.7); A = cp(-10, 2); P, B = cp(50), cp(-70); Q = (2 * P[0] - A[0], 2 * P[1] - A[1]); L(ax, A, Q); L(ax, A, B); ax.plot(0, 0, 'ko')
    if sol: L(ax, (0, 0), P, col=BLUE, ls='--'); L(ax, A, P, col=RED, lw=2.4); L(ax, A, B, col=RED, lw=2.4); note(ax, 1.55, .5, '21', 12, RED); note(ax, 1.35, -.9, '21', 12, RED); note(ax, .55, 1.5, '21', 12, BLUE)
    labels(ax, [(A[0] + .2, A[1], 'A'), (Q[0] - .1, Q[1] + .18, 'Q'), (P[0] + .13, P[1] + .17, 'P'), (B[0] + .02, B[1] - .2, 'B'), (-.2, 0, 'O')]); save(fig, ax, out)
v72(f'{D}/Q72_stem.png', 0); v72(f'{D}/Q72_sol.png', 1)
# ---- solution figures
fig, ax = new(3.6, 3); b = [(0, 0), (3, 0), (1.9, 1)]; T = [(a, c + 2.4) for a, c in b]; PG(ax, [b[0], b[1], T[1], T[0]], FILL); PG(ax, T, '#f3c98b'); note(ax, 1.65, 2.75, '45 cm²', 11); note(ax, -.55, 1.2, '8 cm', 12, BLUE); save(fig, ax, f'{D}/Q51_sol.png')
fig, ax = new(5, 1.5); L(ax, (0, 0), (6, 0)); ax.plot([0, 4, 6], [0, 0, 0], 'o', color=RED); labels(ax, [(0, -.5, 'H'), (4, -.5, 'G'), (6, -.5, 'O')]); note(ax, 2, .4, '2 parts = 12 cm', 11, BLUE); note(ax, 5, .4, '6 cm', 12, RED); note(ax, 3, -1.1, 'HO = 18 cm', 11); save(fig, ax, f'{D}/Q56_sol.png')
fig, ax = new(4, 3.2); PG(ax, [(0, 0), (4, 0), (4, 3), (0, 3)]); PG(ax, [(0, 0), (4, 0), (0, 3)], FILL); PG(ax, [(4, 0), (4, 3), (0, 3)], '#f8e3c5'); note(ax, 1.25, 1, '6', 15); note(ax, 2.8, 2, '6', 15); note(ax, 4.1, -.3, '(4, 0)', 11); note(ax, -.45, 3.2, '(0, 3)', 11); note(ax, 2, -.3, 'rectangle = 12', 11, BLUE); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(4, 3.4); P, Q, R = (1.8, 4.5), (0, 0), (5, 0); k = 7 / 9; Dp, E = tuple(P[i] + k * (Q[i] - P[i]) for i in (0, 1)), tuple(P[i] + k * (R[i] - P[i]) for i in (0, 1)); PG(ax, [P, Q, R], FILL); L(ax, Dp, E, col=RED, lw=2); labels(ax, [(1.8, 4.75, 'P'), (-.2, -.25, 'Q'), (5.2, -.25, 'R'), (Dp[0] - .28, Dp[1], 'D'), (E[0] + .3, E[1] + .1, 'E')]); note(ax, 3.75, 2.9, '14 cm', 12, BLUE); note(ax, 5.1, .6, '4 cm', 12, RED); note(ax, .6, 2.8, '7', 12, BLUE); note(ax, -.2, .55, '2', 12, RED); save(fig, ax, f'{D}/Q62_sol.png')
fig, ax = new(3.4, 3.4); R_(ax, 0, 0, 48, 48, FILL)
for c in ([(0, 0), (12, 0), (0, 12)], [(48, 0), (36, 0), (48, 12)], [(48, 48), (36, 48), (48, 36)], [(0, 48), (12, 48), (0, 36)]): PG(ax, c, '#f3c98b')
note(ax, 24, 24, '87.5% left', 13, BLUE); note(ax, 24, -3.5, '48 cm', 12); note(ax, 6, -3.5, '12', 11, RED); note(ax, -3.5, 6, '12', 11, RED); save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(5.2, 2.9); hh = 30 * s3; L(ax, (-3, 0), (95, 0), lw=1.2); L(ax, (0, 0), (0, hh), lw=3); L(ax, (0, hh), (30, 0), col=RED); L(ax, (0, hh), (90, 0), col=BLUE); ax.plot([30, 90], [0, 0], 'o', color=RED); labels(ax, [(30, -5, 'B'), (90, -5, 'A')]); note(ax, 21.5, 4, '60°', 11); note(ax, 73, 4, '30°', 11); note(ax, 60, -5, '60 m', 12, RED); note(ax, 15, -5, '30 m', 11, BLUE); note(ax, -11, 26, '30√3 m', 12, BLUE); save(fig, ax, f'{D}/Q69_sol.png')
