# Figures of set10 (27 Nov 2026 Shift 3): everything is redrawn, no pictures of the PDF are needed.  python3 set10/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from matplotlib.patches import PathPatch
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.transforms import Affine2D
D = os.path.join(H, 'fig'); s3 = 3 ** .5; os.makedirs(D, exist_ok=True)
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
def L(ax, *P, lw=1.8, ls='-', col='black'): ax.plot([p[0] for p in P], [p[1] for p in P], color=col, lw=lw, ls=ls, solid_joinstyle='round', solid_capstyle='round')
R_ = lambda ax, x, y, w, h, fc='none', lw=1.7: ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec='black', lw=lw))
ng = lambda x, y, n, r, a=0: [(x + r * math.sin(math.radians(a + 360 * k / n)), y + r * math.cos(math.radians(a + 360 * k / n))) for k in range(n)]
# Q8 Venn diagrams
for i, C in enumerate(([(0, 0, 1.4), (-.65, 0, .55), (.65, 0, .55)], [(0, 0, 1.4), (-.35, 0, .7), (.35, 0, .7)], [(-.5, .6, .8), (.5, .6, .8), (0, -1.05, .7)], [(-1.1, 0, .75), (0, 0, .75), (1.1, 0, .75)])):
    fig, ax = new(1.9, 1.7)
    for x, y, r in C: circ(ax, (x, y), r, lw=1.7)
    save(fig, ax, f'{D}/Q8_opt{i + 1}.png')
# Q14 dice
def die(ax, x, top, lf, rt):
    u, v = (-.87, .5), (.87, .5); p = lambda i, j, k: (x + i * u[0] + j * v[0], i * u[1] + j * v[1] + k)
    for f in ([p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)], [p(0, 0, 0), p(0, 1, 0), p(0, 1, 1), p(0, 0, 1)], [p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)]): ax.add_patch(Polygon(f, fc='white', ec='black', lw=1.7))
    note(ax, x - .435, .75, lf, 19); note(ax, x + .435, .75, rt, 19); note(ax, x, 1.5, top, 19)
fig, ax = new(6.4, 2.3); die(ax, 0, '1', '2', '3'); die(ax, 2.4, '5', '1', '2'); die(ax, 4.8, '1', '6', '5'); save(fig, ax, f'{D}/Q14_stem.png')
# Q16 chessboard with arrows
def cell(ax, x, y, c):
    if c == '#': ax.add_patch(Rectangle((x, y), 1, 1, fc='black', ec='black')); return
    R_(ax, x, y, 1, 1, 'white', 1)
    if c == '*': ax.add_patch(Polygon([(x + .5 + r * math.sin(math.pi * k / 4), y + .5 + r * math.cos(math.pi * k / 4)) for k in range(8) for r in [(.42 if k % 2 == 0 else .13)]], fc='black')); return
    a = {'>': 0, '^': 90, '<': 180, 'v': 270}[c]; P = [(-.36, -.13), (.02, -.13), (.02, -.32), (.38, 0), (.02, .32), (.02, .13), (-.36, .13)]; co, si = math.cos(math.radians(a)), math.sin(math.radians(a))
    ax.add_patch(Polygon([(x + .5 + p * co - q * si, y + .5 + p * si + q * co) for p, q in P], fc='black'))
def board(ax, rows, x0=0, y0=0):
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c != '.': cell(ax, x0 + i, y0 + len(rows) - 1 - j, c)
    R_(ax, x0, y0, len(rows[0]), len(rows), lw=1.8)
fig, ax = new(4.4, 2.6); board(ax, ['#>#v#<#^', '....<#^#', '....#<#^', '>#v#<#^#']); note(ax, 2, 2, '?', 34); note(ax, 4, -.5, '(X)', 14); save(fig, ax, f'{D}/Q16_stem.png')
for i, b in enumerate((['v#v#', '#>#v'], ['>#v#', '#>#v'], ['>#v#', '#>#<'], ['>#v#', '#*#v'])): fig, ax = new(1.9, 1.1); board(ax, b); save(fig, ax, f'{D}/Q16_opt{i + 1}.png')
# Q17 hexagon with a line at one corner (pointy top): corner k = number of 60 degree steps anticlockwise from the top
def hx(ax, x, y, k):
    R_(ax, x - 1.4, y - 1.4, 2.8, 2.8); ax.add_patch(Polygon(ng(x, y, 6, 1), fc='white', ec='black', lw=1.8))
    if k is not None: q = cp(90 + 60 * k); L(ax, (x + q[0], y + q[1]), (x + .4 * q[0], y + .4 * q[1]))
fig, ax = new(6, 3.6)
for i in range(4): hx(ax, 2.8 * i, 4.6, i); note(ax, 2.8 * i, 2.75, 'ABCD'[i], 14)
for i, k in enumerate((4, 1, None, 0, 5)): hx(ax, 2.8 * i, 0, k); note(ax, 2.8 * i, -1.85, str(i + 1), 14)
save(fig, ax, f'{D}/Q17_stem.png')
# Q20
fig, ax = new(6.6, 4.2); R_(ax, 0, 5, 7.4, 6); R_(ax, .6, 5.6, 6.2, 4.8); T = 8
a, b = (.6, T), (6.8, T); L(ax, a, (2.4, T)); L(ax, (5, T), b)
for s in (1, -1):
    p, q = (1.9, T + 1.2 * s), (5.5, T + 1.2 * s); L(ax, a, p, q, b); L(ax, p, (.6, T + 2.4 * s)); L(ax, q, (6.8, T + 2.4 * s)); L(ax, (2.4, T), (3.05, T + .5 * s), (3.7, T), (4.35, T + .5 * s), (5, T))
note(ax, 8.2, 8, '(X)', 14)
for i in range(4): R_(ax, 5 * i, 0, 4.4, 3.8); note(ax, 5 * i + 2.2, -.5, f'({i + 1})', 14)
L(ax, (.6, 1.2), (3.2, 1.2), (3.8, 2.6), (1.2, 2.6), (.6, 1.2)); x = 5; L(ax, (x + .8, 1.4), (x + 1.7, 1.4), (x + 2.2, 2), (x + 2.7, 1.4), (x + 3.6, 1.4), (x + 3.6, 2.5), (x + 2.7, 2.5), (x + 2.2, 3.1), (x + 1.7, 2.5), (x + .8, 2.5), (x + .8, 1.4))
x = 10; L(ax, (x + 1.1, .9), (x + 3.3, .9), (x + 3.3, 3), (x + 1.2, 1.9), (x + 1.1, .9)); x = 15 - .9; k = .72; f = lambda p, q: (x + 3.1 + k * (p - 3.7), 1.4 + k * q)
L(ax, *[f(*p) for p in ((1.2, 0), (2.4, 0), (3.05, .5), (3.7, 0), (4.35, .5), (5, 0), (6.2, 0), (5.2, 1.2), (2.2, 1.2), (1.2, 0))]); save(fig, ax, f'{D}/Q20_stem.png')
# Q21
def sqs(ax, x, y): R_(ax, x - 1.4, y - 1.4, 2.8, 2.8); R_(ax, x - 1, y - 1, 2, 2)
fig, ax = new(6.4, 3.8); Y = 4; tri = lambda x, y, r, fc: ax.add_patch(Polygon([(x - r, y - .6 * r), (x + r, y - .6 * r), (x, y + r)], fc=fc, ec='black', lw=1.6))
sqs(ax, 0, Y); circ(ax, (0, Y), .62, lw=1.6); tri(0, Y - .05, .42, 'black'); note(ax, 1.85, Y, ':', 24); sqs(ax, 3.7, Y); tri(3.7, Y, .38, 'white'); note(ax, 5.8, Y, '::', 24); sqs(ax, 7.9, Y); ax.add_patch(Polygon(ng(7.9, Y, 8, .92, 22.5), fc='white', ec='black', lw=1.6)); ax.add_patch(Circle((7.9, Y), .62, fc='black')); note(ax, 9.75, Y, ':', 24); R_(ax, 10.2, Y - 1.4, 2.4, 2.8); note(ax, 11.4, Y, '?', 28)
for i in range(4): x = 1.4 + 3 * i; sqs(ax, x, 0); note(ax, x, -1.9, f'({i + 1})', 14)
circ(ax, (1.4, 0), .62, lw=1.6); ax.add_patch(Circle((4.4, 0), .62, fc='black')); tri(7.4, -.05, .5, 'black'); ax.add_patch(Polygon(ng(10.4, 0, 6, .9, 30), fc='white', ec='black', lw=1.6)); save(fig, ax, f'{D}/Q21_stem.png')
# Q22 letters: m = -1 mirror each letter, v = -1 upside down
fp = FontProperties(family='DejaVu Serif', weight='bold')
def word(out, w, m=1, v=1):
    fig, ax = new(2.4, .8); x = 0
    for c in w:
        p = TextPath((0, 0), c, size=10, prop=fp); e = p.get_extents(); t = Affine2D().translate(-e.x0, 0).scale(m, 1).translate(e.width if m < 0 else 0, 0)
        if v < 0: t = t + Affine2D().scale(1, -1).translate(0, 7.3)
        ax.add_patch(PathPatch(p, transform=t + Affine2D().translate(x, 0) + ax.transData, fc='black', lw=0)); x += e.width + 1.2
    ax.set_xlim(-.5, x); ax.set_ylim(-3, 10.5); fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.08, facecolor='white'); plt.close(fig); print(out)
word(f'{D}/Q22_stem.png', 'PQRLG'); word(f'{D}/Q22_opt1.png', 'PQRLG', -1); word(f'{D}/Q22_opt2.png', 'GLRQP'); word(f'{D}/Q22_opt3.png', 'GLRQP', -1, -1); word(f'{D}/Q22_opt4.png', 'GLRQP', -1)
# Q25
fig, ax = new(5.2, 3.6); L(ax, (0, 0), (6, 0), (3, 4.9), (0, 0)); circ(ax, (2.75, -.25), 1.8, lw=1.7); circ(ax, (4.65, 0), 1.8, lw=1.7)
for x, y, t in ((3, 2.3, 12), (2.05, .55, 13), (3.65, .55, 5), (5.05, .4, 6), (2.2, -1.2, 15), (3.65, -.75, 9), (5.3, -.95, 10)): note(ax, x, y, str(t), 14)
A = lambda p, q: ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=14, color='black', lw=1.4))
A((4.35, 2.7), (5.2, 3.5)); ax.text(5.3, 3.6, 'Unemployed', fontsize=13, va='center'); A((6.45, 0), (7.4, 0)); ax.text(7.5, 0, 'Educated', fontsize=13, va='center'); A((1, -.6), (.2, -1.3)); note(ax, 0, -1.65, 'Urban', 13); save(fig, ax, f'{D}/Q25_stem.png')
# Q63 histogram, Q65 frequency polygon
fig, ax = plt.subplots(figsize=(6.2, 3.6)); X = ['5.0-5.9', '6.0-6.9', '7.0-7.9', '8.0-8.9', '9.0-9.9']; V = [3, 10, 22, 12, 3]; ax.bar(X, V, width=1, color='#5b7fb5', edgecolor='white')
for k, v in enumerate(V): ax.text(k, v + .5, str(v), ha='center', fontsize=11)
ax.set_ylim(0, 25); ax.set_yticks(range(0, 26, 5)); ax.set_xlabel('Class interval (battery life in hours)'); ax.set_ylabel('Number of cycles'); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q63_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
fig, ax = plt.subplots(figsize=(6.8, 4)); X = ['45-50', '50-55', '55-60', '60-65', '65-70', '70-75', '75-80']; a, l = [0, 2, 11, 35, 58, 24, 0], [0, 18, 42, 29, 10, 1, 0]
ax.plot(X, a, '-o', color='#1f4e9c', label='Air cooling'); ax.plot(X, l, '--s', color='#c0392b', label='Liquid cooling')
for k in range(7):
    if k not in (0, 6): ax.text(k - (.18 if k == 3 else 0), a[k] + (-5 if k in (1,) else 2.5), str(a[k]), ha='center', color='#1f4e9c', fontsize=11); ax.text(k + (.05 if k == 3 else 0), l[k] + (-6 if k == 3 else 2.5), str(l[k]), ha='center', color='#c0392b', fontsize=11)
    else: ax.text(k, 2.5, '0', ha='center', fontsize=11)
ax.set_ylim(-5, 70); ax.set_yticks(range(0, 71, 10)); ax.set_title('Standard Air Cooling vs. Liquid Cooling System', fontsize=11); ax.set_xlabel('Processor core temperature (°C)'); ax.set_ylabel('Number of active servers'); ax.grid(axis='y', color='#ccc', lw=.7); ax.legend(loc='upper left', frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q65_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# ---- solution figures
sq = lambda ax, x, y, s, sx=1, sy=1: ax.plot([x + s * sx, x + s * sx, x], [y, y + s * sy, y + s * sy], 'k', lw=1)
fig, ax = new(3.6, 3.2); poly(ax, [(0, 0), (4, 0), (2, 2 * s3)]); L(ax, (2, 0), (2, 2 * s3), col=RED); sq(ax, 2, 0, .22); note(ax, 2.45, 1.2, '8√3', 13, RED); note(ax, 2, -.3, 'a = 16 cm', 13, BLUE); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(3.3, 3.3); ax.add_patch(Circle((0, 0), 3, fc=FILL, ec='black', lw=1.5)); ax.add_patch(Circle((0, 0), 2, fc='#f8e3c5', ec='black', lw=1.5)); L(ax, (0, 0), (2, 0), col=BLUE); L(ax, (2, 0), (3, 0), col=RED, lw=2.6); note(ax, 1, .3, '2x = 14', 12, BLUE); note(ax, 2.5, -.35, '7 m', 12, RED); ax.plot(0, 0, 'ko'); save(fig, ax, f'{D}/Q57_sol.png')
fig, ax = new(3.4, 3.6); cone(ax, 0, 1.5, 3.2, '', ''); L(ax, (0, 0), (0, 3.2), ls='--', lw=1.2); note(ax, -.42, 1.1, '24 cm', 11); note(ax, 1.35, 1.9, '26 cm', 12, BLUE); note(ax, .7, -.2, 'r = 10', 12, RED); save(fig, ax, f'{D}/Q58_sol.png')
fig, ax = new(5.6, 2.8); R_(ax, 0, 0, 40, 15, FILL)
for x, y in ((0, 0), (36, 0), (0, 11), (36, 11)): R_(ax, x, y, 4, 4, '#f3c98b')
ax.add_patch(Rectangle((4, 4), 32, 7, fc='white', ec=RED, lw=1.6, ls='--')); note(ax, 20, 7.5, 'base 32 cm × 7 cm', 12, RED); note(ax, 2, 13, '4', 11); note(ax, 20, -1.6, '40 cm', 12, BLUE); note(ax, -3.2, 7.5, '15 cm', 12, BLUE); note(ax, 20, 13, 'height 4 cm', 10); save(fig, ax, f'{D}/Q59_sol.png')
fig, ax = new(4.4, 2.1); L(ax, (-3, 0), (3, 0)); q = cp(157.5, 2.4); L(ax, (0, 0), q, col=BLUE, lw=2); ax.add_patch(Wedge((0, 0), .8, 0, 157.5, fc=FILL, ec='black')); ax.add_patch(Wedge((0, 0), 1.2, 157.5, 180, fc='#f8e3c5', ec='black')); note(ax, .2, 1.05, 'p = 157.5°', 11); note(ax, -2.3, .4, 'q = 22.5°', 11, RED); ax.plot(0, 0, 'ko'); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(4.8, 2.6); sphere(ax, 0, 0, 1.5, 'r = 3'); note(ax, 0, -1.9, '4πr² = 36π', 12); ax.add_patch(Wedge((4.6, -.9), 2, 0, 180, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((4.6, -.9), 4, .8, fc='#eef4fc', ec='black', lw=1.3)); L(ax, (4.6, -.9), (6.6, -.9), col=BLUE, lw=1.2); note(ax, 5.35, -1.1, 'r = 4', 10, BLUE); note(ax, 4.6, -1.9, '2πr² = 32π', 12); save(fig, ax, f'{D}/Q61_sol.png')
fig, ax = new(5.6, 1.9); R_(ax, 0, -.4, 5, .8, FILL); ax.add_patch(Ellipse((0, 0), .3, .8, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((5, 0), .3, .8, fc='#eef4fc', ec='black', lw=1.3)); note(ax, 2.5, 0, 'V = 100π', 12); note(ax, 2.5, -.75, '100 cm,  r = 1 cm', 11, BLUE); arrow(ax, 5.5, 0, 6.5, 0)
for i in range(4): ax.add_patch(Circle((7 + .65 * i, 0), .28, fc='#f3c98b', ec='black'))
note(ax, 8, -.75, 'V = π/6 each', 11, RED); save(fig, ax, f'{D}/Q62_sol.png')
fig, ax = new(3.7, 3.7); circ(ax, (0, 0), 1); a, b, p, q = cp(240), cp(300), cp(100), cp(277); poly(ax, [(0, 0), a, b], '#f8e3c5'); L(ax, p, a, col=BLUE); L(ax, p, b, col=BLUE); L(ax, q, a, col=RED); L(ax, q, b, col=RED); note(ax, 0, -.3, '60°', 11); note(ax, p[0] + .04, p[1] - .55, '30°', 11, BLUE); note(ax, q[0], q[1] - .16, '150°', 11, RED); labels(ax, [(a[0] - .1, a[1] - .08, 'A'), (b[0] + .1, b[1] - .08, 'B'), (.12, .05, 'O')]); save(fig, ax, f'{D}/Q64_sol.png')
fig, ax = new(4.6, 3); circ(ax, (0, 0), 5); t = math.degrees(math.acos(5 / 13)); p = cp(t, 5); L(ax, (0, 0), (13, 0), ls='--'); L(ax, (0, 0), p, col=BLUE); L(ax, p, (13, 0), col=RED); labels(ax, [(-.7, 0, 'O'), (13.7, 0, 'Q'), (p[0] + .2, p[1] + .8, 'P')]); note(ax, .1, 2.6, '5', 12, BLUE); note(ax, 7.5, -.8, '13', 12); note(ax, 8, 3.3, '12', 13, RED); save(fig, ax, f'{D}/Q66_sol.png')
fig, ax = new(3.9, 3.9); r = 325 ** .5 / 3; circ(ax, (0, 0), r); y = 1 / 3; L(ax, (-6, y), (6, y)); L(ax, (-5, y + 3), (5, y + 3)); L(ax, (0, 0), (0, y + 3), ls='--', col=BLUE); L(ax, (0, 0), (6, y), col=RED); L(ax, (0, 0), (5, y + 3), col=RED); ax.plot(0, 0, 'ko')
labels(ax, [(-5.6, y + 3.3, 'A'), (5.6, y + 3.3, 'B'), (-6.6, y, 'C'), (6.6, y, 'D'), (0, -.6, 'O')]); note(ax, 2.4, y + 3.4, '5', 12); note(ax, 3.4, y + .4, '6', 12); note(ax, -.4, 2, '3', 12, BLUE); note(ax, 3.4, -.5, 'r', 13, RED); save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(5.2, 2.9); a = 72 / 11; poly(ax, [(-12, 0), (12, 0), (0, 9)]); R_(ax, -a / 2, 0, a, a, '#f3c98b'); L(ax, (0, a), (0, 9), col=RED); note(ax, 0, a / 2, 'a × a', 13); note(ax, 0, -.9, '24 cm', 12, BLUE); note(ax, 3.9, 8.4, '9 − a', 12, RED); note(ax, 12, 5, 'height 9 cm', 11); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(4.4, 4.2)
def cyl(x, y, h): ax.add_patch(Rectangle((x - 1, y), 2, h, fc=FILL, ec='none')); ax.add_patch(Ellipse((x, y), 2, .5, fc=FILL, ec='black', lw=1.3)); L(ax, (x - 1, y), (x - 1, y + h), lw=1.3); L(ax, (x + 1, y), (x + 1, y + h), lw=1.3); ax.add_patch(Ellipse((x, y + h), 2, .5, fc='#f3c98b', ec='black', lw=1.3))
cyl(0, .6, 3.2); arrow(ax, 1.4, 2.2, 2.3, 2.2); [cyl(3.7, 1.35 * i, .8) for i in range(4)]; note(ax, 0, 0, '450π', 13, BLUE); note(ax, 3.7, -.6, '+ 6 circles = + 486π', 12, RED); save(fig, ax, f'{D}/Q69_sol.png')
fig, ax = new(3.7, 3.5); poly(ax, [cp(60 * k, 15) for k in range(6)]); ax.add_patch(Circle((0, 0), 7, fc='#f8e3c5', ec='black', lw=1.5)); L(ax, (0, 0), (7, 0), col=RED); note(ax, 3.4, .9, '7 m', 12, RED); note(ax, 0, -14.4, '15 m', 12, BLUE); note(ax, 0, -3.5, '154', 12); note(ax, 0, 9.8, '584.55 − 154', 11, BLUE); save(fig, ax, f'{D}/Q72_sol.png')
