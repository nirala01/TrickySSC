# Figures of set04 (10 December 2025 Shift 2): everything is redrawn.  python3 set04/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'
cl = lambda *p: [*p, p[0]]
# ---- Q6 two triangles with numbers
fig, ax = new(7, 3)
for x, (t, l, r, m) in ((0, (8, 12, 17, 232)), (4.4, (9, 16, 21, '?'))):
    L(ax, *cl((x - 1.35, 0), (x + 1.35, 0), (x, 2.1)), lw=2); note(ax, x, 2.35, str(t), 18); note(ax, x - 1.6, -.12, str(l), 18); note(ax, x + 1.6, -.12, str(r), 18); note(ax, x, .75, str(m), 20)
sv(fig, ax, '6_stem')
# ---- Q14 triangle, hexagon and slanting line, (right, up) from the centre
def tri(ax, x=0, y=0, sx=1, sy=1, pointy=False, right=False, lw=2.2):
    T = lambda P: [(x + sx * a, y + sy * b) for a, b in P]; blk = lambda P: ax.add_patch(Polygon(T(P), fc='black', ec='black', lw=.5))
    sq(ax, x - 1, y - 1, 2, 2, lw)
    H = [(0, .95), (.55, .65), (.55, .05), (0, -.22), (-.55, .05), (-.55, .65)] if pointy else [(-.3, .95), (.3, .95), (.6, .35), (.3, -.22), (-.3, -.22), (-.6, .35)]
    L(ax, *T(cl((0, .9), (.8, -.72), (-.8, -.72))), lw=lw); L(ax, *T(cl(*H)), lw=lw); L(ax, *T([(-1, -1), (1, 1)]), lw=lw)
    blk([(0, .9), (0, 0), (.295, .295)]); blk([(0, 0), (0, -.72), (-.72, -.72)])
    if right: blk([(0, .9), (0, -.72), (-.8, -.72)])
def cir(ax, x, y, s, lw=2):                                                       # s = 1: line from the upper left, -1: from the lower left
    sq(ax, x - 1, y - 1, 2, 2, lw); r = .74; q = r * .7071
    for a in (45, 225): ax.add_patch(Polygon([(x, y), *arcp(x, y, r, r, a, a + 90)], fc='black', ec='black', lw=.5))
    ax.add_patch(Circle((x, y), r, fc='none', ec='black', lw=lw)); L(ax, (x - 1, y + s), (x + 1, y - s), lw=lw); L(ax, (x - q, y + s * -q), (x + q, y + s * q), lw=1.2)
    L(ax, (x - .36, y + .36), (x - .36, y - .36), lw=lw); L(ax, (x + .24, y + .24), (x + .66, y), (x + .24, y - .24), lw=lw)
fig, ax = new(4, 4); cir(ax, -1, 1, 1); tri(ax, 1, 1); cir(ax, 1, -1, -1); note(ax, -1, -1, '?', 34); sv(fig, ax, '14_stem')
for i, k in enumerate((dict(sx=-1, sy=-1, pointy=True), dict(sx=-1, right=True), dict(sx=-1, pointy=True), dict(sy=-1))): fig, ax = new(2.5, 2.5); tri(ax, **k); sv(fig, ax, f'14_opt{i + 1}')
# ---- solution figures
O = lambda ax, x=0, y=0: ax.plot(x, y, 'o', color='black', ms=4)
fig, ax = new(4.8, 3); cub(ax, 3, 1.5, 1.5, '1.5 m', '1.2 m', '0.8 m'); note(ax, 1.5, .75, '1440 litres', 13, BLUE); sv(fig, ax, '106_sol')
fig, ax = new(3.4, 3.8); cub(ax, 1.6, 1.4, 2.3, '7 cm', '7 cm', '10 cm'); note(ax, 1.05, 2.52, '49 cm²', 11, RED); sv(fig, ax, '107_sol')
fig, ax = new(3.4, 3.6); cone_(ax, 0, 1, 2.6, '7 cm', '', ll='l = 21 cm'); sv(fig, ax, '108_sol')
fig, ax = new(4.2, 3.6); h = 2.6; r = 1.95; L(ax, (-r, 0), (r, 0), (0, h), (-r, 0)); poly(ax, [(-r, 0), (r, 0), (r / 2, h / 2), (-r / 2, h / 2)]); L(ax, (0, 0), (0, h), col=RED, ls=D); note(ax, .95, -.25, '6 cm', 13, BLUE); note(ax, .5, h / 2 + .18, '3 cm', 12, BLUE); note(ax, .42, .6, '4 cm', 13, RED); note(ax, -.35, h / 2 + .4, '4 cm', 12); note(ax, -1.75, .95, '10 cm', 12); rmark(ax, 0, 0, .15); sv(fig, ax, '109_sol')
def pri(ax, P, h, col=FILL): Q = [(x, y + h) for x, y in P]; poly(ax, P, 'white'); [poly(ax, [P[i], P[(i + 1) % len(P)], Q[(i + 1) % len(P)], Q[i]], col) for i in sorted(range(len(P)), key=lambda i: -(P[i][1] + P[(i + 1) % len(P)][1]))]; poly(ax, Q, '#eef4fc')
fig, ax = new(4.2, 2.6); pri(ax, [(x, y * .45) for x, y in ng(0, 0, 6, 1.4, 30)], .5); note(ax, -1.95, .25, '1/√3 cm', 13, RED); note(ax, 0, -.85, '6 cm', 13, BLUE); note(ax, 0, .5, '54√3 cm²', 13); sv(fig, ax, '113_sol')
def pyr2(ax, x, w, h, la, ls_):                                                   # square pyramid
    A, B, C, E_ = (x, 0), (x + w, 0), (x + w * 1.4, w * .35), (x + w * .4, w * .35); T = (x + w * .7, w * .175 + h); M = (x + w * .5, 0); poly(ax, [A, B, T]); poly(ax, [B, C, T], '#c7d9f1'); L(ax, A, E_, C, ls=D, lw=1); L(ax, E_, T, ls=D, lw=1); L(ax, T, M, col=RED, ls=D); note(ax, x + w / 2, -.25, la, 13, BLUE); note(ax, M[0] - .22, h * .28, ls_, 12, RED)
fig, ax = new(4.2, 3); pyr2(ax, 0, 2.6, 1.6, '10 cm', '6 cm'); sv(fig, ax, '114_sol')
fig, ax = new(3, 3); circ(ax, (0, 0), 1.3, FILL); L(ax, (0, 0), (1.3, 0), col=RED); O(ax); note(ax, .62, .2, 'r = 11 cm', 12, RED); note(ax, 0, -.6, '121π cm²', 13, BLUE); sv(fig, ax, '118_sol')
fig, ax = new(3.6, 3.5); P = ng(0, 0, 24, 1.4, 7.5); poly(ax, P); a, b = sorted(P, key=lambda p: (round(p[1], 6), p[0]))[:2]; L(ax, a, (b[0] + .95, b[1]), ls=D, lw=1.2); note(ax, b[0] + 1.12, b[1] + .17, '15°', 11, RED); note(ax, b[0] - .2, b[1] + .22, '165°', 11, BLUE); note(ax, 0, .1, '24 sides', 14); sv(fig, ax, '119_sol')
def sec(ax, r, ang, a0=0): ax.add_patch(Polygon([(0, 0), *arcp(0, 0, r, r, a0, a0 + ang)], fc=FILL, ec='black', lw=1.5)); circ(ax, (0, 0), r); O(ax)
fig, ax = new(3.2, 3.2); sec(ax, 1.4, 135); L(ax, *arcp(0, 0, .3, .3, 0, 135), col=RED, lw=1.2); note(ax, .2, .48, '135°', 12, RED); note(ax, .72, -.2, '14 cm', 12, BLUE); note(ax, 0, .98, '231 cm²', 13); sv(fig, ax, '120_sol')
fig, ax = new(3.4, 3.4); r = 1.5; x, y = r * .8, -r * .6; circ(ax, (0, 0), r); L(ax, (-x, y), (x, y), lw=2, col=BLUE); L(ax, (0, 0), (0, y), col=RED, ls=D); L(ax, (0, 0), (x, y)); rmark(ax, 0, y, .15); O(ax); labels(ax, [(0, .2, 'O')]); note(ax, -.35, y / 2, '9 cm', 12, RED); note(ax, .8, -.28, '15 cm', 12); note(ax, .55, y - .22, '12 cm', 12, BLUE); note(ax, -.55, y - .22, '12 cm', 12, BLUE); sv(fig, ax, '124_sol')
fig, ax = new(4.4, 3.4); a, b = 2, 1.5; poly(ax, [(-a, 0), (0, b), (a, 0), (0, -b)]); L(ax, (-a, 0), (a, 0), col=RED, ls=D); L(ax, (0, -b), (0, b), col=BLUE, ls=D); rmark(ax, 0, 0, .17); note(ax, 1, .18, '8 cm', 12, RED); note(ax, -.35, .62, '6 cm', 12, BLUE); note(ax, 1.4, .98, '10 cm', 13); sv(fig, ax, '127_sol')
fig, ax = new(5.2, 2.8); poly(ax, [(0, 0), (2, 0), (1, 1.732)]); sq(ax, 3.2, 0, 1.5, 1.5, 1.4, fc='#dff0d8'); note(ax, 1, -.25, '12 ÷ 3 = 4', 13, RED); note(ax, 3.95, -.25, '12 ÷ 4 = 3', 13, BLUE); sv(fig, ax, '128_sol')
fig, ax = new(4.6, 3); L(ax, (0, 0), (0, 2), (2, 2), (2, 0), (0, 0), lw=2.6, col='#a0522d'); ax.plot([2 + .02 * i for i in range(101)], [.12 * math.sin(i / 5) for i in range(101)], color='#a0522d', lw=2.6); note(ax, 1, 1, '100 m²', 14); note(ax, 1, -.25, '10 m', 13, BLUE); note(ax, 3.1, -.35, '20 m left', 13, RED); sv(fig, ax, '129_sol')
def angp(ax, t, a, b):                                                            # right angle split at t degrees
    c = cp(t, 1.9); L(ax, (2, 0), (0, 0), (0, 2), lw=1.8); L(ax, (0, 0), c, col=RED, lw=1.8); rmark(ax, 0, 0, .14); L(ax, *arcp(0, 0, .6, .6, 0, t), col=BLUE, lw=1.3); L(ax, *arcp(0, 0, .75, .75, t, 90), lw=1.3); p, q = cp(t / 2, .95), cp(t / 2 + 45, 1.12); note(ax, *p, a, 13, BLUE); note(ax, *q, b, 13)
for n, t, a, b in ((139, 40, '40°', '50°'), (140, 26, '26°', '64°'), (141, 72, '72°', '18°')): fig, ax = new(3, 3); angp(ax, t, a, b); sv(fig, ax, f'{n}_sol')
fig, ax = new(6, 3); cyl(ax, 0, .9, 2, 'r', 'h'); cyl(ax, 4.2, .99, 1.8, '1.1 r', '0.9 h'); note(ax, 1.55, 1, '→', 22); sv(fig, ax, '142_sol')
fig, ax = new(3.4, 3.6); cyl(ax, 0, .95, 2.4, '2k', '5k'); sv(fig, ax, '143_sol')
fig, ax = new(3.2, 4); cub(ax, 1.15, 1.1, 2.7, '5 cm', '5 cm', '12 cm'); sv(fig, ax, '144_sol')
fig, ax = new(3.6, 2.6); hemi(ax, 0, 1.3, ''); note(ax, 0, .55, 'diameter = 14 cm', 13, BLUE); note(ax, 0, -1.65, '2πr² = 308 cm²', 13, RED); sv(fig, ax, '145_sol')
fig, ax = new(5.4, 3); hemi(ax, 0, 1.1, ''); note(ax, 0, .48, 'πr² = 64 cm²', 12, BLUE); note(ax, 0, -1.45, '2πr² = 128 cm²', 12, RED); cyl(ax, 3, 1.1, 1.3, '', '', y=-1.1); note(ax, 3, -1.65, 'base πr² = 64 cm²', 12, BLUE); sv(fig, ax, '146_sol')
fig, ax = new(4, 4); R = 1.2; h0, h1 = 1.75, 2.35; w = '#dcecff'; k = .25
ax.add_patch(Rectangle((-R, 0), 2 * R, h1, fc=w, ec='none')); ax.add_patch(matplotlib.patches.Ellipse((0, 0), 2 * R, 2 * R * k, fc=w, ec='none')); L(ax, (-R, 3), (-R, 0)); L(ax, (R, 3), (R, 0)); L(ax, *arcp(0, 0, R, R * k, 180, 360)); L(ax, *arcp(0, 3, R, R * k, 0, 360)); L(ax, *arcp(0, h1, R, R * k, 0, 360), col=BLUE); L(ax, *arcp(0, h0, R, R * k, 180, 360), col=BLUE, ls=D, lw=1.2)
ax.add_patch(Polygon([*arcp(0, .1, .95, .95, 0, 180)], fc='#f3c98b', ec='black', lw=1.4)); note(ax, 0, .45, 'r', 14, RED); note(ax, 1.75, (h0 + h1) / 2, '9 cm', 13, BLUE); L(ax, (R + .12, h0), (R + .12, h1), col=RED); note(ax, 0, -.55, 'radius 16 cm', 13); sv(fig, ax, '147_sol')
fig, ax = new(4.8, 3); r = 1.32; d = 2; t = math.acos(r / d); A = (r * math.cos(t), r * math.sin(t)); circ(ax, (0, 0), r); L(ax, (0, 0), A, (d, 0)); L(ax, (0, 0), (d, 0), col=RED); O(ax); labels(ax, [(-.18, 0, 'O'), (A[0] + .05, A[1] + .2, 'A'), (d + .2, 0, 'P')]); note(ax, 1.68, .72, '9 m', 13, BLUE); note(ax, .95, -.18, '12 m', 12, RED); note(ax, .2, .62, 'r', 14); [L(ax, *[(A[0] + a * -math.cos(t) * .16 + b * math.sin(t) * .16, A[1] - a * math.sin(t) * .16 - b * math.cos(t) * .16) for a, b in ((1, 0), (1, 1), (0, 1))], lw=1.1)]; sv(fig, ax, '148_sol')
fig, ax = new(3.2, 3.2); sec(ax, 1.4, 300, 30); L(ax, *arcp(0, 0, .3, .3, 30, 330), col=RED, lw=1.2); note(ax, -.68, 0, '300°', 14, RED); note(ax, .85, 0, '60°', 12); note(ax, 0, .85, '5/6', 14, BLUE); sv(fig, ax, '149_sol')
fig, ax = new(3.6, 3.6); r = 1.5; E_ = (.55, .3); q = r * r - E_[0] ** 2 - E_[1] ** 2
def hit(a):                                                                       # both ends of the chord through E in direction a
    u, v = math.cos(math.radians(a)), math.sin(math.radians(a)); b = E_[0] * u + E_[1] * v; s = math.sqrt(b * b + q); return [(E_[0] + k * u, E_[1] + k * v) for k in (-b + s, -b - s)]
B, A = hit(-65); D_, C = hit(28); circ(ax, (0, 0), r); L(ax, A, B, col=BLUE, lw=2); L(ax, C, D_, col=RED, lw=2); labels(ax, [(A[0] * 1.13, A[1] * 1.13, 'A'), (B[0] * 1.13, B[1] * 1.13, 'B'), (C[0] * 1.13, C[1] * 1.13, 'C'), (D_[0] * 1.13, D_[1] * 1.13, 'D'), (E_[0] - .2, E_[1] + .12, 'E')]); note(ax, .62, .95, '3 cm', 12, BLUE); note(ax, .6, -.6, '2 cm', 12, BLUE); note(ax, -.45, .03, '6 cm', 12, RED); note(ax, 1.08, .3, '1 cm', 12, RED); sv(fig, ax, '150_sol')
