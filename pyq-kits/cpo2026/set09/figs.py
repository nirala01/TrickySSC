# Figures of set09 (27 Nov 2026 Shift 2): everything is redrawn, no pictures of the PDF are needed.  python3 set09/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from matplotlib.patches import Arc, PathPatch
from matplotlib.path import Path
D = os.path.join(H, 'fig'); s3 = 3 ** .5; os.makedirs(D, exist_ok=True)
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
def L(ax, *P, lw=1.8, ls='-', col='black'): ax.plot([p[0] for p in P], [p[1] for p in P], color=col, lw=lw, ls=ls, solid_joinstyle='round', solid_capstyle='round')
# Q6: 16 lines
fig, ax = new(5.2, 3); A, B, C, E_, P, Q, R, S = (0, 5), (16, 5), (0, 0), (16, 0), (6, 3), (10, 3), (6, 0), (10, 0); M = (8, -4)
for s in ((A, B), (C, E_), (A, C), (B, E_), (P, Q), (P, R), (Q, S), (A, P), (A, R), (B, Q), (B, S), (R, (2, -4)), (R, M), (S, M), (S, (14, -4)), ((2, -4), (14, -4))): L(ax, *s)
save(fig, ax, f'{D}/Q6_stem.png')
# Q7
r = 2.6; k = 1; e = (r * r - k * k) ** .5
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), r, lw=1.9); L(ax, (-r, 0), (r, 0)); L(ax, (0, -r), (0, r)); L(ax, (-k, -e), (-k, e)); L(ax, (k, 0), (k, e)); L(ax, (-e, k), (e, k)); L(ax, (-e, -k), (0, -k)); note(ax, 1.05, -1.05, '?', 26); save(fig, ax, f'{D}/Q7_stem.png')
def quarter(out, up, f):
    fig, ax = new(1.7, 1.7); a = [cp(t if up else -t, r) for t in range(0, 91, 2)]; L(ax, (0, 0), *a, (0, 0)); [L(ax, *s) for s in f]; save(fig, ax, out)
q = lambda x: (r * r - x * x) ** .5
quarter(f'{D}/Q7_opt1.png', 1, [((1.25, 0), (1.25, q(1.25))), ((0, 1.25), (q(1.25), 1.25))]); quarter(f'{D}/Q7_opt2.png', 1, [((.55, 0), (.55, q(.55))), ((0, .55), (q(.55), .55))])
quarter(f'{D}/Q7_opt3.png', 0, [((k, 0), (k, -e)), ((0, -k), (e, -k))]); quarter(f'{D}/Q7_opt4.png', 1, [((0, r), (r, 0)), ((0, 0), cp(45, r))])
# Q21
fig, ax = new(3.6, 3.6); V = dict(L=(0, 0), A=(2, 1), M=(2, 0), B=(2, -1), T=(3, 2), P=(3, 1), Q=(4, 1), R=(3, -1), S=(4, -1), U=(3, -2), N=(3, 0)); circ(ax, (1.25, 0), 1.25, lw=1.6)
for s in 'LA LB LN AT TQ QS SU UB AQ BS TU AB MP MR'.split(): L(ax, V[s[0]], V[s[1]], lw=1.6)
save(fig, ax, f'{D}/Q21_stem.png')
# Q22: folding steps in the upper row, answer figures in the lower row
fig, ax = new(7.2, 4); W = 5.4; Y = 5.4
sq = lambda x, y, **a: L(ax, (x, y), (x + 4, y), (x + 4, y + 4), (x, y + 4), (x, y), **a)
def arc_arrow(x0, y0, x1, y1, rad): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), connectionstyle=f'arc3,rad={rad}', arrowstyle='-|>', mutation_scale=13, lw=1.6, color='black'))
sq(0, Y); L(ax, (0, Y + 4), (4, Y), ls=':'); arc_arrow(2.7, Y + 2.6, 1.4, Y + 1.3, .4)
x = W; sq(x, Y, ls=':'); L(ax, (x, Y + 4), (x, Y), (x + 4, Y), (x, Y + 4)); L(ax, (x, Y), (x + 2, Y + 2), ls=':'); arc_arrow(x + .6, Y + 1.7, x + 1.7, Y + .5, -.4)
x = 2 * W; sq(x, Y, ls=':'); L(ax, (x, Y), (x + 4, Y), (x + 2, Y + 2), (x, Y)); L(ax, (x + 2, Y), (x + 2, Y + 2), ls=':'); arc_arrow(x + 2.8, Y + .5, x + 1.2, Y + .5, .4)
x = 3 * W; sq(x, Y, ls=':'); ax.add_patch(Rectangle((x + 1, Y), 1, 1, fc='#777777', ec='black', lw=1.6)); L(ax, (x, Y), (x + 2, Y), (x + 2, Y + 2), (x, Y))
for i, t in enumerate('PXYZ'): note(ax, i * W + 2, Y - .55, t, 14)
c = 2
for sx, sy in ((1, 1), (1, -1), (-1, -1), (-1, 1)):      # pin-wheel
    p = lambda a, b: (c + sx * a, c + sy * b)
    if sx == sy: L(ax, p(0, 0), p(2, 2), p(1, 2), p(1, 1), p(0, 1), p(0, 0))
    else: L(ax, p(0, 0), p(2, 2), p(2, 1), p(1, 1), p(1, 0), p(0, 0))
x = W; L(ax, (x, 0), (x + 1, 0), (x + 2, 1), (x + 3, 0), (x + 4, 0), (x + 4, 1), (x + 3, 2), (x + 4, 3), (x + 4, 4), (x + 3, 4), (x + 2, 3), (x + 1, 4), (x, 4), (x, 3), (x + 1, 2), (x, 1), (x, 0)); L(ax, (x + 1.35, 1.35), (x + 2.65, 1.35), (x + 2.65, 2.65), (x + 1.35, 2.65), (x + 1.35, 1.35))
x = 2 * W
for a, b, w in ((0, 0, 1), (3, 0, 1), (0, 3, 1), (3, 3, 1), (1, 1, 2)): L(ax, (x + a, b), (x + a + w, b), (x + a + w, b + w), (x + a, b + w), (x + a, b))
x = 3 * W; u, v = 1.35, 2.65; L(ax, (x + u, 0), (x + v, 0), (x + v, u), (x + 4, u), (x + 4, v), (x + v, v), (x + v, 4), (x + u, 4), (x + u, v), (x, v), (x, u), (x + u, u), (x + u, 0))
for i in range(4): note(ax, i * W + 2, -.6, str(i + 1), 14)
save(fig, ax, f'{D}/Q22_stem.png')
# Q23: thick double arrow + thin arrow with a tail; m = -1 mirrors left and right
def arrows(out, m, thin, tail, head):
    fig, ax = new(2, 2.4)
    # outline: right half (upper hook with the head to the right), the other half is the 180 degree turn of it
    half = [(-.28, -1.9), (-.28, 1.75), (-.1, 2.35), (.35, 2.6), (.75, 2.6), (.75, 3.1), (2.1, 2.3), (.75, 1.5), (.75, 2.05), (.45, 2.05), (.28, 1.9)]
    P = half + [(-a, -b) for a, b in half]; ax.add_patch(Polygon([(m * a, b) for a, b in P], fc='white', ec='black', lw=1.9, joinstyle='miter'))
    (x0, y0), (x1, y1) = thin; L(ax, tail, (x0, y0), (x1, y1), lw=2.2); d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d; bx, by = x1 - 1.0 * ux, y1 - 1.0 * uy
    ax.add_patch(Polygon([(x1, y1), (bx - .5 * uy, by + .5 * ux), (bx + .5 * uy, by - .5 * ux)], fc='black')); save(fig, ax, out)
a, b = (-2, 2), (2.4, -2.2)
arrows(f'{D}/Q23_stem.png', 1, (a, b), (-1.4, 2.6), 0); X = lambda p: (-p[0], p[1])
arrows(f'{D}/Q23_opt1.png', 1, (a, b), (-2.8, 1.2), 0); arrows(f'{D}/Q23_opt2.png', -1, ((-2, -2), (2.4, 2.2)), (-2.7, -1.3), 0)
arrows(f'{D}/Q23_opt3.png', -1, (X(a), X(b)), (1.4, 2.6), 0); arrows(f'{D}/Q23_opt4.png', -1, (X(a), X(b)), (2.8, 1.2), 0)
# Q24: per box (h lines above the dot, h lines below, v line in the circle: L/R, outside: left, right, top, bottom)
fig, ax = new(8.4, 2.4)
for i, (u, d, v, l, r_, t, b) in enumerate(((0, 1, '', 1, 1, 0, 1), (2, 1, '', 1, 1, 0, 0), (2, 2, 'R', 0, 1, 1, 2), (2, 2, '', 0, 1, 1, 1), (2, 2, 'L', 1, 1, 0, 2))):
    x = 4 * i; ax.add_patch(Rectangle((x - 2, -2.3), 4, 4.4, fc='white', ec='black', lw=1.7)); circ(ax, (x, 0), 1.25, lw=1.8); ax.add_patch(Circle((x, 0), .24, fc='black'))
    for j in range(u): L(ax, (x - .5, .5 + .3 * j), (x + .5, .5 + .3 * j))
    for j in range(d): L(ax, (x - .5, -.5 - .3 * j), (x + .5, -.5 - .3 * j))
    if v: s = 1 if v == 'R' else -1; L(ax, (x + .72 * s, -.35), (x + .72 * s, .35))
    if l: L(ax, (x - 1.6, -1), (x - 1.6, 1))
    if r_: L(ax, (x + 1.6, -1), (x + 1.6, 1))
    if t: L(ax, (x - .9, 1.6), (x + .9, 1.6))
    for j in range(b): L(ax, (x - .9, -1.6 - .28 * j), (x + .9, -1.6 - .28 * j))
    note(ax, x, -2.8, f'({i + 1})', 13)
save(fig, ax, f'{D}/Q24_stem.png')
# ---- solution figures
fig, ax = new(3.5, 3.5); circ(ax, (0, 0), 1); a, b, c, d = cp(230), cp(310), cp(50), cp(130)
poly(ax, [(0, 0), a, b]); poly(ax, [(0, 0), c, d], '#f8e3c5'); labels(ax, [(a[0] - .1, a[1] - .1, 'A'), (b[0] + .1, b[1] - .1, 'B'), (c[0] + .1, c[1] + .1, 'D'), (d[0] - .1, d[1] + .1, 'C'), (.15, 0, 'O')]); note(ax, 0, -.35, '80°', 12, BLUE); note(ax, 0, .35, '80°', 12, RED); save(fig, ax, f'{D}/Q53_sol.png')
fig, ax = new(3.7, 3.7); circ(ax, (0, 0), 13); L(ax, (-5, 12), (5, 12)); L(ax, (-5, -12), (5, -12)); L(ax, (-5, 12), (5, -12), col=RED); L(ax, (0, 0), (0, 12), ls='--', col=BLUE); L(ax, (0, 0), (0, -12), ls='--', col=BLUE)
labels(ax, [(-6.3, 13.2, 'A'), (6.3, 13.2, 'B'), (-6.3, -13.4, 'C'), (6.3, -13.4, 'D'), (-1.4, 0, 'O')]); note(ax, 0, 13.9, '10 cm', 11, BLUE); note(ax, 2.6, 6.2, '12 cm', 11, BLUE); note(ax, -3, -6, '12 cm', 11, BLUE); note(ax, 5.8, -4.2, '26 cm', 12, RED); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(5, 3.4); ax.add_patch(Rectangle((0, 0), 40, 25, fc=FILL, ec='none')); L(ax, (0, 0), (0, 25), (40, 25), (40, 0), col=BLUE, lw=2.4); L(ax, (0, 0), (16, 0), col=RED, lw=2.6); L(ax, (24, 0), (40, 0), col=RED, lw=2.6)
note(ax, 20, 0, 'gate 8 m', 10); note(ax, 20, 27.2, '40 m', 12, BLUE); note(ax, -3.6, 12.5, '25 m', 12, BLUE); note(ax, 43.6, 12.5, '25 m', 12, BLUE); note(ax, 20, -3.2, '32 m at ₹250/m', 12, RED); note(ax, 20, 12.5, '90 m at ₹120/m', 12, BLUE); save(fig, ax, f'{D}/Q56_sol.png')
fig, ax = new(5.4, 3.6); poly(ax, [(-2, 0), (2, 0), (1, 2), (-1, 2)]); poly(ax, [(-1, 2), (1, 2), (0, 4)], '#f8e3c5'); L(ax, (0, 0), (0, 4), ls='--', col=BLUE, lw=1.1); note(ax, 1, -.25, 'R', 13, BLUE); note(ax, .5, 1.78, 'R/2', 11, RED); note(ax, -1.05, 3.1, 'H/2', 11, RED); note(ax, -.4, .9, 'H/2', 11, BLUE)
arrow(ax, 1.6, 3, 3, 3); sphere(ax, 4.4, 2.6, 1, 'r'); note(ax, 4.4, 1.2, 'equal volume', 11); save(fig, ax, f'{D}/Q57_sol.png')
def prism(ax, x, h, t):
    b = [(x, 0), (x + 2, 0), (x + 1.2, .8)]; T = [(a, c + h) for a, c in b]; poly(ax, [b[0], b[1], T[1], T[0]]); poly(ax, T, '#eef4fc'); note(ax, x - .45, h / 2, t, 13, BLUE)
fig, ax = new(5, 3.4); prism(ax, 0, 2.5, 'h'); arrow(ax, 2.6, 1.5, 3.6, 1.5); prism(ax, 5, 3, '1.2h'); note(ax, 1, -.4, 'V', 13, RED); note(ax, 6, -.4, '1.2V', 13, RED); save(fig, ax, f'{D}/Q58_sol.png')
fig, ax = new(4.2, 3.4); A, B, C = (2.2, 3.6), (0, 0), (5, 0); mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); G = ((A[0] + B[0] + C[0]) / 3, 1.2); poly(ax, [A, B, C])
for p, q in ((B, mid(A, C)), (C, mid(A, B))): L(ax, p, q, col='#8aa4c8', lw=1.2)
L(ax, A, mid(B, C), col=RED, lw=2); ax.plot(*G, 'o', color='black'); m = mid(B, C); labels(ax, [(2.2, 3.85, 'A'), (-.2, -.2, 'B'), (5.2, -.2, 'C'), (m[0], -.27, 'D'), (G[0] + .3, G[1] + .2, 'G'), (mid(A, C)[0] + .2, 2, 'E'), (.8, 2, 'F')]); note(ax, 2.76, 2.1, '12 cm', 11, RED); note(ax, 2.95, .45, '6 cm', 11, RED); save(fig, ax, f'{D}/Q60_sol.png')
def semi(out, base, l1, l2, med, names=True):
    fig, ax = new(3.6, 3.6); a = cp(106.26); circ(ax, (0, 0), 1, col=BLUE, lw=1.1); poly(ax, [(-1, 0), (1, 0), a]); L(ax, a, (0, 0), col=RED, lw=1.8); ax.plot(0, 0, 'o', color=RED)
    note(ax, 0, -.16, base, 12); note(ax, -.93, .7, l1, 12, BLUE); note(ax, .7, .93, l2, 12, BLUE); note(ax, .1, .38, med, 11, RED); note(ax, a[0] * 1.1, a[1] * 1.1, '90°', 10); save(fig, ax, out)
semi(f'{D}/Q64_sol.png', 'circumcentre = midpoint', '', '', 'R'); semi(f'{D}/Q65_sol.png', '5 cm (2.5 + 2.5)', '3 cm', '4 cm', '2.5')
fig, ax = new(5.2, 3.3); O, P = (0, 0), (29, 0); t = math.degrees(math.acos(21 / 29)); a, b = cp(t, 21), cp(-t, 21); circ(ax, O, 21); L(ax, P, a); L(ax, P, b); L(ax, O, a, col=BLUE); L(ax, O, P, ls='--'); ax.plot([0, 29], [0, 0], 'o', color=RED)
labels(ax, [(-2, 0, 'O'), (31, 0, 'P'), (a[0] + .5, a[1] + 2, 'T')]); note(ax, 5, 9.5, '21 cm', 11, BLUE); note(ax, 11, -1.8, '29 cm', 11); note(ax, 26.5, 9, '20 cm', 12, RED); save(fig, ax, f'{D}/Q66_sol.png')
cuboid(f'{D}/Q67_sol.png', 4, 3, 2, '4 m', '3 m', '2 m', title='24 m³ = 24000 litres')
def ht(out, ang, h, d, txt, dep):
    fig, ax = new(4.8, 3.2); H_ = 4 * math.tan(math.radians(ang)); L(ax, (-.3, 0), (4.6, 0), lw=1.2); L(ax, (0, 0), (0, H_), lw=3); L(ax, (0, H_), (4, 0), col=RED); ax.plot(4, 0, 'o', color=RED); ax.text(-.15, H_ / 2, h, ha='right', va='center', fontsize=13, color=BLUE); note(ax, 2, -.3, d, 13, BLUE); note(ax, 3.2 if ang > 40 else 2.95, .22, f'{ang}°', 12)
    if dep: L(ax, (0, H_), (4, H_), ls='--', lw=1); note(ax, .95, H_ - .3, f'{ang}°', 12)
    save(fig, ax, out)
ht(f'{D}/Q71_sol.png', 45, '8 m', '8 m', '', 1); ht(f'{D}/Q72_sol.png', 30, '50/√3 m', '50 m', '', 0)
fig, ax = new(3.4, 3.4); ax.add_patch(Rectangle((0, 0), 8, 8, fc=FILL, ec='black', lw=1.6)); ax.add_patch(Rectangle((0, 7), 1, 1, fc='#f3c98b', ec='black'))
for i in range(1, 8): L(ax, (i, 0), (i, 8), lw=.8); L(ax, (0, i), (8, i), lw=.8)
note(ax, 4, -.5, '48 m = 8 plots', 12, BLUE); ax.text(-.25, 4, '8 plots', rotation=90, ha='right', va='center', fontsize=12, color=BLUE); save(fig, ax, f'{D}/Q73_sol.png')
fig, ax = new(3.2, 3.2); sphere(ax, 0, 0, 2.2, 'r = 7 cm'); note(ax, 0, -2.6, 'diameter = 14 cm', 12); save(fig, ax, f'{D}/Q74_sol.png')
fig, ax = new(4.8, 3.6); circ(ax, (0, 0), 5); circ(ax, (7, 0), 2); L(ax, (0, 0), (7, 0), ls='--', col=BLUE); L(ax, (5, -5.6), (5, 5.6), col=RED); th = math.degrees(math.acos(3 / 7))
for s in (1, -1):
    n = cp(s * th); t = (n[1] * s, -n[0] * s); p, q = (5 * n[0], 5 * n[1]), (7 + 2 * n[0], 2 * n[1]); L(ax, (p[0] - 3 * t[0], p[1] - 3 * t[1]), (q[0] + 2.5 * t[0], q[1] + 2.5 * t[1]), col=RED)
note(ax, 2.5, .6, '5', 12, BLUE); note(ax, 6, .5, '2', 12, BLUE); save(fig, ax, f'{D}/Q75_sol.png')
