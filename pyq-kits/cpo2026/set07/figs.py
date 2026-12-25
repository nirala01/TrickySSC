# Figures of set07 (26 Nov 2026 Shift 3).  python3 set07/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]  (only Q20 is cut, the rest is redrawn)
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None; s3 = 3 ** .5
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
if R:
    s = f'{R}/i-011-151.jpg'; q = pic(s, (10, 96, 400, 222), None, up=3, blur=1, trim=False); a = pic(s, (10, 222, 400, 360), None, up=3, blur=1, trim=False, erase=[(10, 331, 400, 360)])
    stack([q, a], f'{D}/Q20_stem.png', gap=0, labels=[((x - 10) * 3 + 10, q.height + 378, f'{k}') for k, x in enumerate((56, 158, 254, 358), 1)], size=34)
# Q1: letters and a disc with one dark quarter (0 upper right, 1 upper left, 2 lower left, 3 lower right)
def p1(ax, x, tl, c, row, qd):
    ax.add_patch(Rectangle((x, 0), 3, 3.6, fc='white', ec='black', lw=2)); o = (x + 2.4, 3.0); ax.add_patch(Circle(o, .42, fc='white', ec='black', lw=1.8)); ax.add_patch(Wedge(o, .42, 90 * qd, 90 * qd + 90, fc='black')); seg(ax, (o[0] - .42, 3), (o[0] + .42, 3), lw=1.6); seg(ax, (o[0], 2.58), (o[0], 3.42), lw=1.6)
    for X, Y, t in ((.4, 3.1, tl), (1.5, 1.8, c), (.4, .45, row[0]), (1.5, .45, row[1]), (2.55, .45, row[2])): ax.text(x + X, Y, t, ha='center', va='center', fontsize=15, fontweight='bold')
fig, ax = new(7.4, 2.6)
for k, v in enumerate((('A', 'M', 'PTG', 1), ('P', 'A', 'TGN', 0), ('T', 'P', 'GNB', 3))): p1(ax, 3 * k, *v)
ax.add_patch(Rectangle((9, 0), 3, 3.6, fc='white', ec='black', lw=2)); note(ax, 10.5, 1.8, '?', 30); save(fig, ax, f'{D}/Q1_stem.png')
for k, v in enumerate((('T', 'P', 'GNC', 2), ('G', 'T', 'NBQ', 2), ('G', 'T', 'NBQ', 0), ('G', 'B', 'NPQ', 2)), 1): fig, ax = new(2.3, 2.6); p1(ax, 0, *v); save(fig, ax, f'{D}/Q1_opt{k}.png')
fig, ax = new(2.8, 2.8); ax.add_patch(Rectangle((0, 0), 2, 2, fc='white', ec='black', lw=1.8))
for a, b in (((0, 0), (2, 2)), ((0, 2), (2, 0)), ((1, 0), (1, 2)), ((0, 1), (2, 1))): seg(ax, a, b, lw=1.8)
save(fig, ax, f'{D}/Q5_stem.png')
def frame(ax, x, y, w=1, h=1): ax.add_patch(Rectangle((x, y), w, h, fc='white', ec='black', lw=1.6))
# Q15: 2 x 2 box with a dot and a circle; positions (column, row), row 1 = top
def b15(ax, x, y, dot, cir, lab):
    frame(ax, x, y, 1, 1.05); g = lambda c, r: (x + .29 + .42 * c, y + .31 + .42 * r); ax.add_patch(Rectangle((x + .08, y + .1), .84, .84, fc='white', ec='black', lw=1.5)); seg(ax, (x + .5, y + .1), (x + .5, y + .94)); seg(ax, (x + .08, y + .52), (x + .92, y + .52))
    ax.add_patch(Circle(g(*dot), .055, fc='black')); ax.add_patch(Circle(g(*cir), .115, fc='none', ec='black', lw=1.6)); note(ax, x + .5, y - .2, lab, 15)
fig, ax = new(5.6, 3.5); ax.text(0, 3.05, 'Problem figures', fontsize=11); ax.text(0, 1.2, 'Answer figures', fontsize=11)
for k, (d, c) in enumerate((((0, 1), (1, 1)), ((0, 0), (1, 0)), ((1, 0), (0, 0)), ((1, 1), (0, 1)))): b15(ax, k, 1.9, d, c, 'ABCD'[k])
for k, (d, c) in enumerate((((1, 1), (1, 0)), ((0, 0), (0, 1)), ((0, 1), (0, 0)), ((0, 1), (1, 1)), ((1, 0), (0, 0)))): b15(ax, k, .05, d, c, str(k + 1))
save(fig, ax, f'{D}/Q15_stem.png')
# Q17
def rings(ax, x, y, n, half=0):
    r = .13 if n < 4 else .11; x0 = x + .5 - (n - 1) * r * .95
    for k in range(n): ax.add_patch(Wedge((x0 + k * 2 * r * .95, y + .5), r, 0, 180, width=.001, fc='none', ec='black', lw=1.6) if half else Circle((x0 + k * 2 * r * .95, y + .5), r, fc='none', ec='black', lw=1.6))
def op(ax, x, y, d):      # square without its lower half ('u') or without its right half ('l')
    a, b = .2, .8; P = [(a, .5), (a, b), (b, b), (b, .5)] if d == 'u' else [(.55, b), (a, b), (a, a), (.55, a)]
    ax.plot([x + p[0] for p in P], [y + p[1] for p in P], 'k', lw=1.6)
fig, ax = new(5.6, 3.5); ax.text(0, 2.95, 'Question figures', fontsize=11); ax.text(0, 1.35, 'Answer figures', fontsize=11)
for x in (0, 1.35, 3, 4.35): frame(ax, x, 1.8)
ax.add_patch(Rectangle((.2, 2), .6, .6, fc='none', ec='black', lw=1.6)); op(ax, 1.35, 1.8, 'u'); rings(ax, 3, 1.8, 3); note(ax, 4.85, 2.3, '?', 26); note(ax, 1.18, 2.3, ':', 20); note(ax, 2.68, 2.3, ': :', 20); note(ax, 4.18, 2.3, ':', 20)
for k in range(4): frame(ax, k * 1.35, .2); note(ax, k * 1.35 + .5, 0, str(k + 1), 14)
op(ax, 0, .2, 'l'); rings(ax, 1.35, .2, 4); rings(ax, 2.7, .2, 2); rings(ax, 4.05, .2, 3, 1); save(fig, ax, f'{D}/Q17_stem.png')
# Q18: cross or diamond with a dot
def c18(ax, x, y, cross, d, lab=None):
    frame(ax, x, y); a, b = x + .17, y + .17; w = .66; ax.add_patch(Rectangle((a, b), w, w, fc='white', ec='black', lw=1.3))
    if cross: seg(ax, (a, b), (a + w, b + w), lw=1.3); seg(ax, (a, b + w), (a + w, b), lw=1.3)
    else: ax.add_patch(Polygon([(a + w / 2, b), (a + w, b + w / 2), (a + w / 2, b + w), (a, b + w / 2)], fc='none', ec='black', lw=1.3))
    v = {'t': (0, 1), 'b': (0, -1), 'l': (-1, 0), 'r': (1, 0)}[d]; r = .2 if cross else .23; ax.add_patch(Circle((x + .5 + r * v[0], y + .5 + r * v[1]), .06, fc='black', zorder=4))
    if lab: note(ax, x + .5, y - .18, lab, 14)
fig, ax = new(5.6, 3.3); ax.text(0, 2.75, 'Series', fontsize=11); ax.text(0, 1.3, 'Answer figures', fontsize=11)
for k, (c, d) in enumerate(((1, 't'), (0, 'l'), (1, 'b'), (0, 'r'))): c18(ax, k, 1.65, c, d)
frame(ax, 4, 1.65); note(ax, 4.5, 2.15, '?', 26)
for k, (c, d) in enumerate(((1, 't'), (0, 'b'), (1, 'l'), (0, 't'))): c18(ax, k, .2, c, d, str(k + 1))
save(fig, ax, f'{D}/Q18_stem.png')
# Q19: six shapes; o oval, c circle, t triangle, r rectangle, q square, s 4-pointed star, p pentagon, S 5-pointed star
def sh(ax, x, y, t):
    star = lambda n, R1, r: Polygon([(x + (R1 if k % 2 == 0 else r) * math.sin(math.pi * k / n), y + (R1 if k % 2 == 0 else r) * math.cos(math.pi * k / n)) for k in range(2 * n)], fc='white', ec='black', lw=1.5)
    ax.add_patch({'o': lambda: Ellipse((x, y), .38, .3, fc='white', ec='black', lw=1.5), 'c': lambda: Circle((x, y), .16, fc='white', ec='black', lw=1.5), 't': lambda: Polygon([(x - .16, y + .15), (x - .16, y - .13), (x + .17, y - .13)], fc='white', ec='black', lw=1.5),
        'r': lambda: Rectangle((x - .17, y - .11), .34, .22, fc='white', ec='black', lw=1.5), 'q': lambda: Rectangle((x - .13, y - .13), .26, .26, fc='white', ec='black', lw=1.5), 's': lambda: star(4, .2, .065), 'S': lambda: star(5, .2, .09),
        'p': lambda: Polygon([(x + .17 * math.sin(math.radians(72 * k)), y + .17 * math.cos(math.radians(72 * k))) for k in range(5)], fc='white', ec='black', lw=1.5)}[t]())
fig, ax = new(8.2, 2.7)
for k, S in enumerate(('otrosp', 'pscqtS', 'srctrs', 'rotpps', 'tpotrs')):
    x = k * 1.5; frame(ax, x, 0, 1.5, 1.9)
    for j, t in enumerate(S): c, r = j % 2, 2 - j // 2; frame(ax, x + .2 + .55 * c, .2 + .5 * r, .55, .5); sh(ax, x + .475 + .55 * c, .45 + .5 * r, t)
    note(ax, x + .75, -.22, str(k + 1), 15)
save(fig, ax, f'{D}/Q19_stem.png')
# Q21: angle and star of six points
def v21(ax, x, y, d, star, lab):
    frame(ax, x, y, 1, 1.05); P = {'r': [(.3, .9), (.85, .52), (.3, .14)], 'd': [(.12, .85), (.5, .15), (.88, .85)], 'l': [(.7, .9), (.15, .52), (.7, .14)], 'u': [(.12, .18), (.5, .88), (.88, .18)]}[d]
    if star: P = {'r': [(.2, .95), (.9, .52), (.2, .1)], 'l': [(.8, .95), (.1, .52), (.8, .1)], 'u': [(.1, .12), (.5, .95), (.9, .12)], 'd': [(.1, .93), (.5, .1), (.9, .93)]}[d]
    ax.plot([x + p[0] for p in P], [y + p[1] for p in P], 'k', lw=1.7)
    if star:
        cx, cy = {'r': (.25, .52), 'l': (.75, .52), 'u': (.5, .3), 'd': (.5, .75)}[d]; ax.add_patch(Polygon([(x + cx + (.15 if k % 2 == 0 else .087) * math.sin(math.pi * k / 6), y + cy + (.15 if k % 2 == 0 else .087) * math.cos(math.pi * k / 6)) for k in range(12)], fc='white', ec='black', lw=1.5, zorder=4))
    note(ax, x + .5, y - .2, lab, 14)
fig, ax = new(5.6, 3.5); ax.text(0, 3.05, 'Question figures', fontsize=11); ax.text(0, 1.25, 'Answer figures', fontsize=11)
v21(ax, 0, 1.9, 'r', 1, '(A)'); v21(ax, 1, 1.9, 'd', 0, '(B)'); v21(ax, 2, 1.9, 'l', 1, '(C)'); frame(ax, 3, 1.9, 1, 1.05); note(ax, 3.5, 2.42, '?', 26); note(ax, 3.5, 1.7, '(D)', 14)
for k, (d, s) in enumerate((('u', 0), ('d', 0), ('u', 1), ('r', 1), ('d', 1))): v21(ax, k, .05, d, s, str(k + 1))
save(fig, ax, f'{D}/Q21_stem.png')
# Q23: figure X and four grids (3 x 3 units); lines of the grids
G = {1: [((0, 2), (3, 2)), ((1, 0), (1, 3)), ((2, 0), (2, 3)), ((0, 0), (1, 2)), ((1, 2), (2, 0)), ((2, 0), (3, 2))],
     2: [((0, 1), (3, 1)), ((0, 2), (3, 2)), ((2, 0), (2, 3)), ((0, 3), (2, 2)), ((0, 2), (2, 1)), ((0, 1), (2, 0)), ((2, 2), (3, 1)), ((2, 1), (3, 0))],
     3: [((0, 1), (3, 1)), ((0, 2), (3, 2)), ((1, 0), (1, 3)), ((0, 3), (1, 2)), ((0, 2), (1, 1)), ((0, 1), (1, 2)), ((0, 1), (1, 0)), ((0, 0), (1, 1)), ((1, 2), (3, 3)), ((1, 2), (3, 1)), ((1, 1), (3, 2)), ((1, 1), (3, 0))],
     4: [((0, 1), (3, 1)), ((1, 2), (2, 2)), ((1, 0), (1, 3)), ((2, 0), (2, 3)), ((0, 3), (1, 1)), ((3, 3), (2, 1)), ((0, 0), (1, 1)), ((1, 0), (2, 1)), ((2, 0), (3, 1))]}
XF = [[(1, 2), (1, 1), (3, 1)], [(1, 1), (0, 0), (1, 0)]]
def g23(ax, x, y, k): 
    ax.add_patch(Rectangle((x, y), 3, 3, fc='none', ec='black', lw=1.6))
    for p, q in G[k]: seg(ax, (x + p[0], y + p[1]), (x + q[0], y + q[1]), lw=1.4)
fig, ax = new(7, 4.4); frame(ax, 0, 5.4, 4, 3.6); ax.text(0, 9.25, 'Figure (X)', fontsize=11); ax.text(0, 4.35, 'Answer figures', fontsize=11)
for t in XF: ax.add_patch(Polygon([(p[0] + .5, p[1] + 6.2) for p in t], fc='none', ec='black', lw=1.8))
for k in range(1, 5): frame(ax, (k - 1) * 4, 0, 4, 4); g23(ax, (k - 1) * 4 + .5, .5, k); note(ax, (k - 1) * 4 + 2, -.6, str(k), 15)
save(fig, ax, f'{D}/Q23_stem.png')
fig, ax = new(2.8, 2.8)
for t in XF: ax.add_patch(Polygon(t, fc='#f3c98b', ec=RED, lw=3, zorder=3))
g23(ax, 0, 0, 3); save(fig, ax, f'{D}/Q23_sol.png')
def fin(fig, ax, out):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True); fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.bar(['Jan', 'Feb', 'Mar', 'Apr', 'May'], [60, 70, 65, 50, 55], width=.4, color='#5b8bc9'); ax.set_ylim(40, 76); ax.set_yticks(range(40, 76, 5)); ax.set_title('ACCIDENTS', fontsize=12); ax.set_ylabel('Number of accidents'); fin(fig, ax, f'{D}/Q53_stem.png')
pie(f'{D}/Q66_stem.png', [('Computer Science', 25), ('Business Administration', 25), ('Psychology', 20), ('Engineering', 20), ('Arts/Humanities', 10)], 'Percentage of students')
# Q72: circle of radius 5, P at distance d; AB is the tangent at the near point X
def v72(out, sol):
    fig, ax = new(6, 3.9); r, d = 5, 15; t = math.degrees(math.acos(r / d)); M, N = cp(180 - t, r), cp(180 + t, r); P = (-d, 0); k = (d - r) / (d + M[0]); A, B = (-r, M[1] * k), (-r, -M[1] * k)
    circ(ax, (0, 0), r, lw=1.7)
    for T in (M, N): e = (P[0] + 1.45 * (T[0] - P[0]), 1.45 * T[1]); ax.add_patch(FancyArrowPatch(P, e, arrowstyle='-|>', mutation_scale=14, lw=1.7, color='black', shrinkA=0)); ax.plot(*T, 'ko', ms=4)
    seg(ax, A, B, lw=1.7); ax.plot(0, 0, 'ko', ms=3)
    labels(ax, [(P[0] - .8, 0, 'P'), (A[0] - .5, A[1] + 1, 'A'), (B[0] - .5, B[1] - 1, 'B'), (M[0] - .2, M[1] + 1, 'M'), (N[0] - .2, N[1] - 1, 'N'), (-r - .8, 0, 'X'), (.9, 0, 'O')], 14)
    if sol: seg(ax, P, B, RED, 2.6); seg(ax, B, N, BLUE, 2.6); seg(ax, (-r, 0), B, BLUE, 2.6); note(ax, -10.3, -3.1, 'PB = 15.3', 12, RED); note(ax, -3.5, -2.2, '3.7', 11, BLUE); note(ax, -12, 4.9, 'PM = PN = 19 cm', 11)
    save(fig, ax, out)
v72(f'{D}/Q72_stem.png', 0); v72(f'{D}/Q72_sol.png', 1)
# ---- solution figures
fig, ax = new(5, 3.4); T = [(0, 0), (10, 0), (8, 5), (2, 5)]; dx, dy = 5, 4; U = [(x + dx, y + dy) for x, y in T]; poly(ax, [T[1], U[1], U[2], T[2]], '#c7d9f1'); poly(ax, [T[3], T[2], U[2], U[3]], '#eef4fc'); poly(ax, T); seg(ax, (2, 0), (2, 5), RED, 1.4, '--')
note(ax, 5, -.7, '10 cm', 12, BLUE); note(ax, 5, 4.45, '6 cm', 12, BLUE); note(ax, 3.2, 2.4, '5 cm', 12, RED); note(ax, 14, 1.4, '12 cm', 12, BLUE); save(fig, ax, f'{D}/Q51_sol.png')
fig, ax = new(4.8, 2.9); poly(ax, [(0, 0), (12, 0), (0, 5)]); m = (6, 2.5); seg(ax, (0, 0), m, RED, 1.8); ax.plot(*m, 'o', color=RED); ax.add_patch(Rectangle((0, 0), .6, .6, fc='none', ec='black')); labels(ax, [(-.6, 5.2, 'P'), (-.6, -.4, 'Q'), (12.5, -.3, 'R'), (6.5, 3.1, 'O')]); note(ax, -.7, 2.5, '5', 12, BLUE); note(ax, 6, -.7, '12', 12, BLUE); note(ax, 3.9, .95, '6.5', 12, RED); save(fig, ax, f'{D}/Q56_sol.png')
fig, ax = new(5, 4); h = 6; a, b = h / s3, h; poly(ax, [(0, 0), (b, 0), (0, h)], 'white'); seg(ax, (a, 0), (0, h)); seg(ax, (0, 0), (0, h), BLUE, 3); note(ax, -.45, 3, 'h', 14, BLUE); note(ax, a - .65, .3, '60°', 12); note(ax, b - .95, .3, '45°', 12); note(ax, a, -.4, 'P', 13); note(ax, b, -.4, 'Q', 13); dim(ax, a, -.8, b, -.8, '70 m', off=(0, -.35)); save(fig, ax, f'{D}/Q61_sol.png')
fig, ax = new(5.2, 3.8); Q0, R0 = (0, 0), (18, 0); P0 = (4, 11); f = 1 / 3; X = (R0[0] + f * (P0[0] - 18), f * 11); poly(ax, [P0, Q0, R0], '#eef4fc'); Y, Z = (12, 0), (16, 0); seg(ax, X, Y, BLUE, 1.7); seg(ax, P0, Q0, BLUE, 1.7); seg(ax, P0, Y, RED, 1.7); seg(ax, X, Z, RED, 1.7)
labels(ax, [(4, 11.8, 'P'), (-.7, -.5, 'Q'), (18.8, -.4, 'R'), (X[0] + .7, X[1] + .7, 'X'), (12, -.9, 'Y'), (16, -.9, 'Z')]); note(ax, 6, -.8, '12', 12); note(ax, 14, -.8, '4', 12); note(ax, 17.1, -.8, '2', 12); save(fig, ax, f'{D}/Q63_sol.png')
fig, ax = new(4.8, 2.9); poly(ax, [(-2, 0), (0, -1), (2, 0), (0, 1)]); seg(ax, (-2, 0), (2, 0), BLUE, 1.4); seg(ax, (0, -1), (0, 1), RED, 1.4); note(ax, -1, -.13, '2x', 13, BLUE); note(ax, .12, .4, 'x', 13, RED); note(ax, 1.25, .62, '75 cm', 12); save(fig, ax, f'{D}/Q68_sol.png')
