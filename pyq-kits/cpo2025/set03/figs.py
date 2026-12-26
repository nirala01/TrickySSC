# Figures of set03 (10 December 2025 Shift 1): everything is redrawn.  python3 set03/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from cpofig import *
F = use(__file__); sv = lambda fig, ax, n: save(fig, ax, F(n)); D = '--'; DA = (0, (3, 2))
cl = lambda *p: [*p, p[0]]
dot = lambda ax, x, y, r=.17, fc='none': ax.add_patch(Circle((x, y), r, fc=fc, ec='black', lw=1.7))
def st(ax, x, y, r=.17): ax.add_patch(Polygon(star(x, y, 5, r, r * .42), fc='none', ec='black', lw=1.5, joinstyle='round'))
# ---- Q9 four mirrored quarters, (right, up) from the centre
def qt(ax, sx, sy, s, c=(.62, .62), r=.2, anti=(.37,), lw=2):
    T = lambda *P: [(sx * a * s, sy * b * s) for a, b in P]; L(ax, *T((0, .62), (.62, .62), (.62, 0)), lw=lw); L(ax, *T((0, 0), (1, 1)), lw=lw); (x, y), = T(c); ax.add_patch(Circle((x, y), r * s, fc='none', ec='black', lw=lw))
    for a in anti: L(ax, *T((0, a), (a, 0)), lw=lw)
fig, ax = new(3.2, 3.2); sq(ax, -1, -1, 2, 2, 2.2); L(ax, (-1, 0), (1, 0), lw=2); L(ax, (0, -1), (0, 1), lw=2); [qt(ax, a, b, 1) for a, b in ((-1, 1), (-1, -1), (1, -1))]; note(ax, .5, .5, '?', 26); sv(fig, ax, '9_stem')
for i, k in enumerate((dict(c=(.54, .52), r=.24), {}, dict(anti=(.62,)), dict(anti=(.37, .16)))): fig, ax = new(2.3, 2.3); sq(ax, 0, 0, 1.6, 1.6, 2.4); qt(ax, 1, 1, 1.6, lw=2.4, **k); sv(fig, ax, f'9_opt{i + 1}')
# ---- Q10 folded twice; cuts at (left, up) from the centre
def cuts(ax, x0, y0, sx, sy, n=5, k=1, fx=None):
    fx = fx or sx; ax.add_patch(Polygon([(x0 + k * (sx * .86) + (a - 0) * k, y0 + k * sy * (.46 + b)) for a, b in ng(0, 0, n, .17)], fc='none', ec='black', lw=1.6, joinstyle='round'))
    dot(ax, x0 + k * fx * .47, y0 + k * sy * .56, .16 * k); w, h = .24 * k, .075 * k; ax.add_patch(Polygon(box(x0 + k * fx * .46 - w, x0 + k * fx * .46 + w, y0 + k * sy * .25 - h, y0 + k * sy * .25 + h), fc='none', ec='black', lw=1.6))
fig, ax = new(8, 2.1); sq(ax, 0, 0, 2.3, 1.7, 2); L(ax, (0, .85), (2.3, .85), lw=1.5, ls=DA); arr(ax, (.3, .5), (.3, 1.25))
sq(ax, 3, .85, 2.3, .85, 2); L(ax, (3, .85), (3, 0), (5.3, 0), (5.3, .85), lw=1.5, ls=DA); L(ax, (4.15, .85), (4.15, 1.7), lw=1.5); arr(ax, (4.45, 1.28), (3.85, 1.28))
sq(ax, 6, .85, 1.15, .85, 2); L(ax, (7.15, 1.7), (8.3, 1.7), (8.3, 0), (6, 0), (6, .85), lw=1.5, ls=DA); L(ax, (7.15, .85), (8.3, .85), lw=1.5, ls=DA); L(ax, (7.15, .85), (7.15, 0), lw=1.5, ls=DA); cuts(ax, 7.15, .85, -1, 1); sv(fig, ax, '10_stem')
for i in range(4):
    fig, ax = new(3, 2.4); sq(ax, -1.15, -.86, 2.3, 1.72, 2.2)
    for a in (-1, 1):
        for b in (1, -1):
            if i == 1 and b < 0:                                                  # lower half not turned over
                ax.add_patch(Polygon([(a * .86 + x, -.4 + y) for x, y in ng(0, 0, 5, .17)], fc='none', ec='black', lw=1.6)); dot(ax, a * .47, -.3, .16); ax.add_patch(Polygon(box(a * .46 - .24, a * .46 + .24, -.685, -.535), fc='none', ec='black', lw=1.6))
            elif i == 2 and (a, b) == (1, -1):                                    # lower right quarter turned the wrong way
                ax.add_patch(Polygon([(.34 + x, -.46 - y) for x, y in ng(0, 0, 5, .17)], fc='none', ec='black', lw=1.6)); dot(ax, .74, -.56, .16); ax.add_patch(Polygon(box(.51, .99, -.325, -.175), fc='none', ec='black', lw=1.6))
            else: cuts(ax, 0, 0, a, b, 6 if i == 0 else 5)
    sv(fig, ax, f'10_opt{i + 1}')
# ---- Q28 white circle and black dot: place (angle), black inside or outside
def c2(ax, x, w, b, R=.8, bi=False):
    dot(ax, x, 0, R); c = lambda a, r: (x + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))); dot(ax, *c(w, .58), .1); dot(ax, *c(b, .58 if bi else 1.02), .1, 'black')
fig, ax = new(8.2, 2.6); [c2(ax, 2.6 * i, w, b) for i, (w, b) in enumerate(((270, 270), (0, 180), (90, 90)))]; dot(ax, 7.8, 0, .8); note(ax, 7.8, 0, '?', 34); sv(fig, ax, '28_stem')
for i, k in enumerate(((180, 0, False), (0, 180, False), (270, 0, True), (0, 0, False))): fig, ax = new(2.6, 2.1); c2(ax, 0, k[0], k[1], bi=k[2]); ax.plot([-1.15, 1.15], [0, 0], alpha=0); sv(fig, ax, f'28_opt{i + 1}')
# ---- Q29 shape divided by lines through the centre: v upright, h level, d slanting
def div(ax, x, k, ln, R=.7):
    if k == 's': sq(ax, x - R, -R, 2 * R, 2 * R, 1.8)
    else: dot(ax, x, 0, R)
    if 'v' in ln: L(ax, (x, -R), (x, R))
    if 'h' in ln: L(ax, (x - R, 0), (x + R, 0))
    if 'd' in ln: q = R if k == 's' else R * .7071; L(ax, (x - q, -q), (x + q, q)); L(ax, (x - q, q), (x + q, -q))
fig, ax = new(8, 2.1); [(sq(ax, 2.6 * i - .95, -.9, 1.9, 1.8, 1.5), div(ax, 2.6 * i, k, l)) for i, (k, l) in enumerate((('s', ''), ('s', 'vhd'), ('c', '')))]; sq(ax, 6.85, -.9, 1.9, 1.8, 1.5); note(ax, 7.8, 0, '?', 32); note(ax, 1.3, 0, ':', 26); note(ax, 3.9, 0, '::', 26); note(ax, 6.5, 0, ':', 26); sv(fig, ax, '29_stem')
for i, l in enumerate(('vhd', 'hd', 'vh', 'vd')): fig, ax = new(2.3, 2.2); sq(ax, -.95, -.9, 1.9, 1.8, 1.5); div(ax, 0, 'c', l); sv(fig, ax, f'29_opt{i + 1}')
# ---- Q31 star and circle in a square of eight parts
def e8(ax, x, s, c, R=1):
    sq(ax, x - R, -R, 2 * R, 2 * R, 1.8); [L(ax, (x - R * a, -R * b), (x + R * a, R * b), lw=1.5) for a, b in ((1, 1), (1, -1), (1, 0), (0, 1))]; st(ax, x + s[0], s[1]); dot(ax, x + c[0], c[1], .15)
E = {'ENE': (.7, .3), 'NNE': (.3, .7), 'NNW': (-.3, .7), 'WNW': (-.7, .3), 'WSW': (-.7, -.3), 'SSW': (-.3, -.7), 'SSE': (.3, -.7)}
fig, ax = new(8.4, 2.2); [e8(ax, 2.5 * i, E[s], E[c]) for i, (s, c) in enumerate((('ENE', 'SSE'), ('NNE', 'SSW'), ('NNW', 'WSW')))]; sq(ax, 6.5, -1, 2, 2, 1.8); note(ax, 7.5, 0, '?', 34); sv(fig, ax, '31_stem')
for i, (s, c) in enumerate((((-.8, .5), (-.55, .2)), (E['WNW'], E['NNW']), (E['NNW'], E['WNW']), (E['WSW'], E['WNW']))): fig, ax = new(2.4, 2.4); e8(ax, 0, s, c); sv(fig, ax, f'31_opt{i + 1}')
# ---- solution figures
fig, ax = new(4.6, 3.2); cub(ax, 2.4, 2, 2, '7 cm', '6 cm', 'h = 5.85 cm'); sv(fig, ax, '103_sol')
fig, ax = new(5, 2.8); ball(ax, 0, 0, 1.2, ''); note(ax, .5, .55, '4 cm', 13, BLUE); [ball(ax, 2.6 + .95 * i, 0, .4) for i in range(3)]; note(ax, 5.2, 0, '...', 18); note(ax, 1.7, 0, '=', 18); note(ax, 3.7, -.75, '27 balls, r = 4/3 cm', 13, RED); sv(fig, ax, '104_sol')
fig, ax = new(3.6, 2.4); hemi(ax, 0, 1.3, ''); note(ax, 0, .55, 'r = 5.27 cm', 13, BLUE); note(ax, 0, -1.65, '2πr² + πr² = 3πr² = 262 cm²', 12, RED); sv(fig, ax, '105_sol')
fig, ax = new(5.4, 2.8); dx, dy = cub(ax, 3, 1.6, 1.4, '100 cm', '50 cm', '30 cm'); L(ax, (0, .7), (3, .7), (3 + dx, .7 + dy), col=BLUE, ls=D); note(ax, 1.5, .33, 'water: half', 12, BLUE); sv(fig, ax, '107_sol')
fig, ax = new(5.4, 3); cone_(ax, 0, 1, 1.6, 'r', '', ll='l'); cone_(ax, 3.4, 1, 2.1, 'r', '', ll='1.2 l'); note(ax, 1.75, .9, '→', 22); sv(fig, ax, '109_sol')
fig, ax = new(3.6, 3.6); a = 2; dx, dy = 1.0, .7; P = [(0, 0), (a, 0), (a + dx, dy), (dx, dy)]; Q = [(x, y + a) for x, y in P]; L(ax, *cl(*P[:2], P[2])[:3]); L(ax, P[0], P[3], P[2], ls=D, lw=1); [L(ax, p, q, ls=D if i == 3 else '-', lw=1 if i == 3 else 1.6) for i, (p, q) in enumerate(zip(P, Q))]; L(ax, *cl(*Q))
c = ((a + dx) / 2, dy / 2); t = (c[0], c[1] + a); el = [(c[0] + a / 2 * math.cos(u) + dx / 2 * math.sin(u), c[1] + dy / 2 * math.sin(u)) for u in [2 * math.pi * i / 60 for i in range(61)]]; L(ax, *el, col=BLUE); lx = min(el); rx = max(el); L(ax, lx, t, rx, col=BLUE); L(ax, c, t, col=RED, ls=D); L(ax, c, rx, col=RED, ls=D); note(ax, a / 2, -.25, 'a', 14); note(ax, c[0] - .2, 1.1, 'a', 13, RED); note(ax, c[0] + .55, c[1] + .2, 'a/2', 12, RED); sv(fig, ax, '112_sol')
def pyr2(ax, x, w, h, la, lh, ls_=''):                                            # square pyramid
    A, B, C, E_ = (x, 0), (x + w, 0), (x + w * 1.4, w * .35), (x + w * .4, w * .35); T = (x + w * .7, w * .175 + h); O = (T[0], w * .175); M = (x + w * 1.2, w * .175); poly(ax, [A, B, T]); poly(ax, [B, C, T], '#c7d9f1'); L(ax, A, E_, C, ls=D, lw=1); L(ax, E_, T, ls=D, lw=1); L(ax, T, O, M, col=RED, ls=D)
    note(ax, x + w / 2, -.25, la, 13, BLUE); note(ax, O[0] - .4, O[1] + h * .3, lh, 12, RED)
    if ls_: L(ax, T, M, col=BLUE, lw=2); note(ax, M[0] + .55, M[1] + h * .7, ls_, 12, BLUE)
fig, ax = new(4.2, 3); pyr2(ax, 0, 2.6, 1.7, '8 cm', '3 cm', 'l = 5 cm'); note(ax, 2.05, .3, '4', 12, RED); sv(fig, ax, '114_sol')
fig, ax = new(6, 3); pyr2(ax, 0, 2, 1.5, 'a', 'h'); pyr2(ax, 4, 1.8, 1.8, '0.9 a', '1.2 h'); note(ax, 3.4, .9, '→', 22); sv(fig, ax, '115_sol')
fig, ax = new(3.6, 3.4); P = ng(0, 0, 12, 1.4, 15); poly(ax, P); a, b = sorted(P, key=lambda p: (p[1], p[0]))[:2]; L(ax, a, (b[0] + .9, b[1]), ls=D, lw=1.2); note(ax, b[0] + .85, b[1] + .2, '30°', 11, RED); note(ax, b[0] - .28, b[1] + .22, '150°', 11, BLUE); note(ax, 0, .1, '12 sides', 14); sv(fig, ax, '117_sol')
fig, ax = new(3, 3); circ(ax, (0, 0), 1.3, FILL); L(ax, (0, 0), (1.3, 0), col=RED); ax.plot(0, 0, 'o', color='black', ms=4); note(ax, .6, .2, 'r = 7 cm', 12, RED); note(ax, 0, -1.6, '2πr = 44 cm', 13, BLUE); sv(fig, ax, '119_sol')
fig, ax = new(4, 2.5); L(ax, *arcp(0, 0, 1.6, 1.6, 0, 180), col=BLUE, lw=2.2); L(ax, (-1.6, 0), (1.6, 0), col=RED, lw=2.2); note(ax, 0, -.25, '28 cm', 13, RED); note(ax, 0, 1.85, '44 cm', 13, BLUE); ax.plot(0, 0, 'o', color='black', ms=4); sv(fig, ax, '120_sol')
fig, ax = new(3.4, 3.2); sq(ax, 0, 0, 2.5, 2.5, 1.6, fc='#f3c98b'); sq(ax, .25, .25, 2, 2, 1.6, fc='#dff0d8'); note(ax, 1.25, 1.25, 'garden\na = 8 m', 13); note(ax, 1.25, -.25, 'a + 2 = 10 m', 13, BLUE); note(ax, 2.95, 1.25, '1 m\npath', 12, RED); sv(fig, ax, '122_sol')
fig, ax = new(4.2, 2.8); sq(ax, 0, 0, 3, 1.8, 1.7, fc=FILL); note(ax, 1.5, -.25, '5x = 30 cm', 13, BLUE); note(ax, 3.75, .9, '3x = 18 cm', 13, BLUE); note(ax, 1.5, .9, '540 cm²', 14, RED); sv(fig, ax, '123_sol')
fig, ax = new(4.8, 2.6); poly(ax, [(0, 0), (3.6, 0), (2.6, 1.3), (.8, 1.3)]); L(ax, (.8, 1.3), (.8, 0), ls=D, col=RED); rmark(ax, .8, 0, .15); note(ax, 1.8, -.25, '2a = 120 cm', 13, BLUE); note(ax, 1.7, 1.55, 'a = 60 cm', 13, BLUE); note(ax, 1.25, .6, '10 cm', 12, RED); sv(fig, ax, '124_sol')
fig, ax = new(3.2, 3.2); P = ng(0, 0, 6, 1.4, 30); circ(ax, (0, 0), 1.4); poly(ax, P); [L(ax, (0, 0), p, ls=D, lw=1) for p in P]; b = sorted(P, key=lambda p: p[1])[:2]; note(ax, 0, -1.05, '6 cm', 12, BLUE); note(ax, 0, -.32, '60°', 11, RED); ax.plot(0, 0, 'o', color='black', ms=4); sv(fig, ax, '125_sol')
def twr(ax, x, h, t, w=.25): ax.add_patch(Rectangle((x - w / 2, 0), w, h, fc=FILL, ec='black', lw=1.4)); note(ax, x, h + .22, t, 13)
fig, ax = new(6, 3); d = 1.732 * 1.15; twr(ax, -d, d, 'h = 34.64 m'); twr(ax, d, 1.15, '20 m'); L(ax, (-d - .3, 0), (d + .3, 0)); L(ax, (-d + .125, d), (0, 0), (d - .125, 1.15), col=BLUE); note(ax, -.55, .2, '45°', 12, RED); note(ax, .75, .18, '30°', 12, RED); note(ax, -1, -.25, '20√3', 12); note(ax, 1, -.25, '20√3', 12); sv(fig, ax, '131_sol')
fig, ax = new(3.2, 3.6); L(ax, (0, 0), (1.3, 0), (1.3, 2.25)); L(ax, (0, 0), (1.3, 2.25), col=BLUE); ax.add_patch(Circle((1.3, 2.45), .2, fc='#f3c98b', ec='black')); rmark(ax, 1.3, 0, .15, -1); note(ax, .38, .2, '60°', 12, RED); note(ax, 1.75, 1.1, '100 m', 13, BLUE); note(ax, .65, -.25, '57.7 m', 13, RED); sv(fig, ax, '132_sol')
fig, ax = new(3.4, 3.4); cyl(ax, 0, 1, 1.9, 'r = 3 cm', 'h = 6 cm'); sv(fig, ax, '133_sol')
fig, ax = new(3.8, 3.4); ax.add_patch(Rectangle((-.5, 0), 1, .66, fc='#f3c98b', ec='black')); ax.add_patch(Rectangle((-.5, .66), 1, 1.54, fc='none', ec='black', ls=D)); note(ax, 1.4, 1.43, '7 cm burnt\n(14 hours)', 12, RED); note(ax, 1.2, .33, '3 cm left', 12, BLUE); note(ax, -1.1, 1.1, '10 cm', 12); sv(fig, ax, '134_sol')
def pri(ax, P, h, col=FILL): Q = [(x, y + h) for x, y in P]; poly(ax, P, 'white'); [poly(ax, [P[i], P[(i + 1) % len(P)], Q[(i + 1) % len(P)], Q[i]], col) for i in sorted(range(len(P)), key=lambda i: -(P[i][1] + P[(i + 1) % len(P)][1]))]; poly(ax, Q, '#eef4fc')
fig, ax = new(4.4, 3.2); pri(ax, [(0, 0), (1.6, -.3), (2.3, .3), (.7, .55)], 1.5); note(ax, -.55, .75, '8 cm', 13, BLUE); note(ax, 1.1, -.65, 'perimeter P = 36 cm', 13, RED); note(ax, 1.1, 1.65, '36 cm²', 12); sv(fig, ax, '135_sol')
fig, ax = new(4, 3.2); pri(ax, [(x, y * .4) for x, y in ng(0, 0, 6, 1.3, 30)], 1.5); note(ax, -1.75, .75, '8 cm', 13, BLUE); note(ax, 0, -.7, '10 cm', 13, BLUE); note(ax, 0, 1.5, '150√3 cm²', 12, RED); sv(fig, ax, '136_sol')
fig, ax = new(3.6, 2.4); hemi(ax, 0, 1.3, ''); note(ax, 0, .55, 'r = 5.25 cm', 13, BLUE); note(ax, 0, -1.65, '2πr² = 173.25 cm²', 13, RED); sv(fig, ax, '139_sol')
fig, ax = new(4.6, 3.2); k = .33; a, b, c = 12, 10, 11; x = (100 + 121 - 144) / 22; A, B, C, S_ = (x * k, math.sqrt(100 - x * x) * k), (0, 0), (11 * k, 0), (5 * k, 0); poly(ax, [A, B, C]); L(ax, A, S_, col=RED, lw=2); labels(ax, [(A[0], A[1] + .2, 'A'), (-.2, -.1, 'B'), (C[0] + .2, -.1, 'C'), (S_[0], -.24, 'D')]); note(ax, A[0] / 2 - .35, A[1] / 2 + .15, '10 cm', 12, BLUE); note(ax, (A[0] + C[0]) / 2 + .4, A[1] / 2 + .15, '12 cm', 12, BLUE); note(ax, .75, -.24, '5 cm', 13, RED); note(ax, 2.7, -.24, '6 cm', 13, BLUE); sv(fig, ax, '144_sol')
fig, ax = new(3.4, 3.4); r = 1.4; P, Q, M = cp(-125, r), cp(-55, r), cp(80, r); circ(ax, (0, 0), r); L(ax, P, (0, 0), Q, col=BLUE); L(ax, P, M, Q, col=RED); L(ax, P, Q); ax.plot(0, 0, 'o', color='black', ms=4); labels(ax, [(0, .2, 'O'), (P[0] - .15, P[1] - .15, 'A'), (Q[0] + .15, Q[1] - .15, 'B'), (M[0], M[1] + .2, 'P')]); note(ax, 0, -.42, '70°', 12, BLUE); note(ax, .17, .62, '35°', 11, RED); sv(fig, ax, '146_sol')
fig, ax = new(4.8, 3); r = 1.1; d = 2.2; A = (r * .5, r * s3 / 2); B = (A[0], -A[1]); circ(ax, (0, 0), r); L(ax, (0, 0), A, (d, 0), B, (0, 0)); L(ax, (0, 0), (d, 0), col=RED); labels(ax, [(-.18, 0, 'O'), (A[0], A[1] + .2, 'A'), (B[0], B[1] - .2, 'B'), (d + .2, 0, 'P')]); note(ax, 1.55, .17, '30°', 11); note(ax, .1, .6, '6 cm', 12, BLUE); note(ax, 1.5, -.16, '12 cm', 12, RED); sv(fig, ax, '147_sol')
