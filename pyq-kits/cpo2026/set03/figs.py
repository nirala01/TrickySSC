# Figures of set03 (25 Nov 2026 Shift 1).  python3 set03/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None
if R:
    i = lambda n: f'{R}/i-{n}.jpg'
    pic(i('006-070'), (330, 58, 560, 272), f'{D}/Q10_stem.png', up=2)
    for k, n in enumerate(('006-073', '006-074', '006-075', '006-076'), 1): pic(i(n), None, f'{D}/Q10_opt{k}.png', up=3, blur=1)
    pic(i('010-160'), (10, 98, 500, 275), f'{D}/Q24_stem.png', up=2)
    for k, n in enumerate(('011-177', '011-178', '011-179', '011-180'), 1): pic(i(n), None, f'{D}/Q24_opt{k}.png', up=2)
    pic(i('011-176'), (5, 52, 455, 178), f'{D}/Q25_stem.png', up=2, blur=.6)
s3 = 3 ** .5
# Q9 - triangle grid redrawn; solution: the three directions in three colours
def grid(out, cols, lw):
    fig, ax = new(3.4, 3.2); P = lambda r, c: (c + r / 2, -r * s3 / 2)
    for r in range(4): seg(ax, P(r, 0), P(r, 4 - r), cols[0], lw)
    for c in range(4): seg(ax, P(0, c), P(4 - c, c), cols[1], lw)
    for c in range(1, 5): seg(ax, P(0, c), P(c, 0), cols[2], lw)
    save(fig, ax, out)
grid(f'{D}/Q9_stem.png', ['black'] * 3, 1.8); grid(f'{D}/Q9_sol.png', [RED, BLUE, '#2e8b57'], 2.4)
# Q11 - net redrawn
fig, ax = new(4.2, 1.8)
for x, y, t in ((0, 0, 'F'), (1, 0, 'P'), (2, 0, 'L'), (2, 1, 'A'), (3, 1, 'H'), (4, 1, 'K')): ax.add_patch(Rectangle((x, y), 1, 1, fc='white', ec='black', lw=1.8)); note(ax, x + .5, y + .5, t, 18)
save(fig, ax, f'{D}/Q11_stem.png')
# Q23 - triangle redrawn, and with names for the solution
def tri23(out, sol):
    fig, ax = new(5, 2.8); A, B, C, Dd, E, F = (52, 71), (0, 0), (159, 0), (75, 0), (62, 39), (27, 37)
    for p, q in ((A, B), (B, C), (A, C), (A, Dd), (B, E), (E, C), (F, Dd)): seg(ax, p, q, lw=1.6)
    if sol:
        t = 1 / (1 + 0); # G = BE x FD
        x1, y1, x2, y2, x3, y3 = *F, *Dd, *E; k = (x1 * (y2 - y1) - y1 * (x2 - x1)) / (x3 * (y2 - y1) - y3 * (x2 - x1)); G = (x3 * k, y3 * k)
        labels(ax, [(52, 77, 'A'), (-5, -4, 'B'), (164, -4, 'C'), (75, -7, 'D'), (69, 43, 'E'), (20, 40, 'F'), (G[0], G[1] + 8, 'G')], 13, BLUE)
    save(fig, ax, out)
tri23(f'{D}/Q23_stem.png', 0); tri23(f'{D}/Q23_sol.png', 1)
# ---- solution figures
rtri(f'{D}/Q51_sol.png', 35, 12, '35', '12', '37', (5, 2.4))
fig, ax = new(6, 2.8); circ(ax, (10, 0), 2, FILL); x = 9.6; y = (4 - .16) ** .5
ax.plot([-1.5, 13], [0, 0], color='#888', lw=.9); ax.plot([0, 0], [-3, 3], color='#888', lw=.9); seg(ax, (0, 0), (x, y), RED, 1.8); seg(ax, (10, 0), (x, y), BLUE); ax.plot([0, 10], [0, 0], 'o', color='black', ms=4)
labels(ax, [(-.5, -.5, 'O'), (10.2, -.55, '(10a, 0)'), (5, -.5, '10a')], 11); note(ax, 10.45, .95, '2a', 12, BLUE); note(ax, 4.4, 1.6, r'$4a\sqrt{6}$', 13, RED); save(fig, ax, f'{D}/Q52_sol.png')
fig, ax = new(5.8, 3); T = [(0, 0), (4, 0), (1.3, 2.6)]
for k, dx, nm, ar, pe in ((.67, 0, 'ABC', '48 cm²', '36 cm'), (1, 3.7, 'PQR', '108 cm²', '54 cm')):
    p = [(dx + x * k, y * k) for x, y in T]; poly(ax, p); labels(ax, [(p[2][0], p[2][1] + .22, nm[0]), (p[0][0] - .15, -.22, nm[1]), (p[1][0] + .1, -.22, nm[2])]); note(ax, dx + 1.75 * k, .75 * k, ar, 11, BLUE); note(ax, dx + 2 * k, -.65, 'perimeter ' + pe, 11, RED)
save(fig, ax, f'{D}/Q53_sol.png')
fig, ax = new(3.6, 3.6); h = [(math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))) for k in range(6)]; circ(ax, (0, 0), 1); poly(ax, h)
seg(ax, h[0], h[2], RED, 2); seg(ax, (0, 0), h[0], BLUE); seg(ax, (0, 0), h[2], BLUE); note(ax, .5, -.1, 'R', 13, BLUE); note(ax, -.36, .36, 'R', 13, BLUE); note(ax, .13, .17, '120°', 11); note(ax, .42, .55, r'$R\sqrt{3}$', 13, RED); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(4.6, 2.8); sphere(ax, 0, 0, 1.5, 'r'); sphere(ax, 4.2, 0, 1.8, '1.2r'); note(ax, 0, -2.2, 'area × 1', 12); note(ax, 4.2, -2.2, 'area × 1.44', 12, RED); save(fig, ax, f'{D}/Q56_sol.png')
cuboid(f'{D}/Q58_sol.png', 10, 5, 8, '10 cm', '5 cm', 'h = 8 cm')
fig, ax = new(4, 3.6); h = 2 * s3; A, B, C, Dd = (2, h), (0, 0), (4, 0), (3, h / 2); poly(ax, [A, B, C]); seg(ax, B, Dd, BLUE); seg(ax, A, C, RED, 2.2); ax.plot(*Dd, 'o', color=RED)
labels(ax, [(2, h + .22, 'A'), (-.2, -.18, 'B'), (4.2, -.18, 'C'), (3.25, h / 2 + .15, 'D')]); note(ax, .75, .2, '30°', 10); note(ax, .48, .5, '30°', 10); note(ax, 3.75, 2.7, 'A-D-C: 180°', 11, RED); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1); c = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
for (a, b), t in (((60, 140), 'AB'), ((235, 315), 'CD')):
    p, q = c(a), c(b); poly(ax, [(0, 0), p, q]); seg(ax, p, q, RED, 2); m = c((a + b) / 2); note(ax, .3 * m[0], .3 * m[1], 'θ', 13, BLUE); note(ax, 1.14 * p[0], 1.14 * p[1], t[0], 13); note(ax, 1.14 * q[0], 1.14 * q[1], t[1], 13)
note(ax, .14, 0, 'O', 12); save(fig, ax, f'{D}/Q63_sol.png')
fig, ax = new(4.4, 3.2); A, B, C = (1.4, 2.9), (0, 0), (4.4, 0); a, b, cc = math.dist(B, C), math.dist(A, C), math.dist(A, B); pp = a + b + cc; I = ((a * A[0] + b * B[0] + cc * C[0]) / pp, (a * A[1] + b * B[1] + cc * C[1]) / pp)
poly(ax, [A, B, C]); circ(ax, I, I[1], 'none', col=RED)
for p in (A, B, C): seg(ax, p, I, BLUE)
labels(ax, [(1.4, 3.1, 'A'), (-.2, -.15, 'B'), (4.6, -.15, 'C')]); note(ax, I[0] + .35, I[1] + .2, 'I', 13, RED); save(fig, ax, f'{D}/Q64_sol.png')
fig, ax = new(4.4, 3.4); poly(ax, [(-2, 0), (0, 1.5), (2, 0), (0, -1.5)]); seg(ax, (-2, 0), (2, 0), BLUE); seg(ax, (0, -1.5), (0, 1.5), RED); ax.add_patch(Rectangle((0, 0), .15, .15, fc='none', ec='black')); note(ax, 1, -.17, '40 m', 12, BLUE); note(ax, .35, .65, '30 m', 12, RED); save(fig, ax, f'{D}/Q65_sol.png')
cuboid(f'{D}/Q66_sol.png', 12, 8, 10, '12 cm', '8 cm', 'h = 10 cm')
fig, ax = new(4, 3.6); cylinder(ax, 0, 0, 1.6, 2, 'r', '14 cm'); note(ax, 1.6, .9, 'V = 5544 cm³', 11); save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(3.2, 3.2); poly(ax, [(0, 0), (2, 0), (2, 2), (0, 2)]); seg(ax, (0, 0), (2, 2), RED, 1.8); note(ax, .78, 1.15, r'$20\sqrt{2}$', 13, RED); note(ax, 1, -.18, '20 m', 12, BLUE); note(ax, 2.33, 1, '20 m', 12, BLUE); save(fig, ax, f'{D}/Q71_sol.png')
fig, ax = new(5.6, 4.2); circ(ax, (0, 0), 6, FILL); circ(ax, (8, 0), 2, FILL); ca = 4 / 8; sa = (1 - ca * ca) ** .5
for sg in (1, -1): p = (6 * ca, sg * 6 * sa); q = (8 + 2 * ca, sg * 2 * sa); u = ((q[0] - p[0]) * .25, (q[1] - p[1]) * .25); seg(ax, (p[0] - u[0], p[1] - u[1]), (q[0] + u[0], q[1] + u[1]), RED, 1.8)
seg(ax, (6, -4.6), (6, 4.6), BLUE, 1.6); seg(ax, (0, 0), (8, 0)); labels(ax, [(2.8, -.6, '6'), (7.1, -.55, '2')], 12); note(ax, 8.9, 4.2, '√48 ≈ 6.9', 12, RED); save(fig, ax, f'{D}/Q72_sol.png')
fig, ax = new(6, 3.2)
for x, w, hh, a, b in ((0, 2.4, 4, '40 m', '24 m'), (4.5, .6, 1, 'h', '6 m')):
    ax.add_patch(Rectangle((x - .12, 0), .12, hh, fc='#999', ec='black')); seg(ax, (x, hh), (x + w, 0), '#e0a000', 1.6); seg(ax, (x, 0), (x + w, 0), 'black', 2.5); note(ax, x - .7, hh / 2, a, 12, BLUE); note(ax, x + w / 2, -.3, b, 12, RED)
seg(ax, (-.9, 0), (6, 0), '#777', .8); save(fig, ax, f'{D}/Q73_sol.png')
rtri(f'{D}/Q75_sol.png', 4, 3, '√48 = 4√3', '√27 = 3√3', '5√3 cm', (5, 3.4))
