# Solution figures of Set 01: Q32 Q37 Q42 Q52 Q69.  python3 set01/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# point inside a rectangle
def rect(out, W, Ht, P, l, t1, t2):
    fig, ax = new(6, 4.4); ax.add_patch(Rectangle((0, 0), W, Ht, fc=FILL, ec='black', lw=1.5)); C = dict(A=(0, 0), B=(W, 0), C=(W, Ht), D=(0, Ht))
    for n, (x, y) in C.items():
        ax.plot([P[0], x], [P[1], y], color='#c0392b' if n == 'D' else BLUE, lw=1.5); note(ax, x + (-0.25 if x == 0 else 0.25), y + (-0.2 if y == 0 else 0.2), n, 13)
        note(ax, (P[0] + x) / 2 + (0.35 if (x == 0) == (y == 0) else -0.35), (P[1] + y) / 2 - 0.18, l[n], 11.5, '#c0392b' if n == 'D' else BLUE)
    ax.plot(*P, 'ko'); note(ax, P[0], P[1] + 0.28, 'P', 13); note(ax, W / 2, -0.75, t1, 12.5); note(ax, W / 2, -1.2, t2, 12.5); note(ax, W / 2, -1.6, '(not to scale)', 10.5); save(fig, ax, out)
rect(f'{D}/Q32_sol.png', 5.2, 3.2, (3.5, 2.0), dict(A='98', B='91', C='21', D='PD'), 'PA² + PC² = PB² + PD²', '9604 + 441 = 8281 + PD²,  PD = 42 cm')
# Q37 - cylinder
fig, ax = new(5.6, 4.4); r, h, e = 1.2, 2.4, 0.34
ax.add_patch(Rectangle((-r, 0), 2 * r, h, fc='#9cc3ea', ec='none')); ax.add_patch(Ellipse((0, 0), 2 * r, 2 * e, fc='#9cc3ea', ec='black', lw=1.3)); ax.add_patch(Ellipse((0, h), 2 * r, 2 * e, fc='#eef4fc', ec='black', lw=1.3))
for x in (-r, r): ax.plot([x, x], [0, h], 'k', lw=1.3)
note(ax, 0, h / 2 - 0.15, 'curved\nsurface', 12); note(ax, 2.6, h, 'total surface = 542 cm²', 12, BLUE); note(ax, 0.2, -0.8, 'Curved surface = 2/5 × 542 = 216.8 cm²', 12.5); save(fig, ax, f'{D}/Q37_sol.png')
# Q42 - pentagon in the 8 x 7 box
fig, ax = new(6, 5.6); V = [(0, 0), (6, 0), (8, 3), (4, 7), (0, 4)]
ax.add_patch(Rectangle((0, 0), 8, 7, fc='white', ec='#888', lw=1.1, ls='--')); ax.add_patch(Polygon(V, fc=FILL, ec='black', lw=1.6))
for n, (x, y), o in zip('PQRST', V, ((-0.5, -0.45), (0, -0.45), (0.95, 0), (0, 0.45), (-0.95, 0))): ax.plot(x, y, 'o', color=BLUE); note(ax, x + o[0], y + o[1], f'{n}({x},{y})', 11.5)
for x, y, t in ((7.45, 0.75, '3'), (6.9, 5.9, '8'), (1.1, 6.1, '6')): note(ax, x, y, t, 13, '#c0392b')
note(ax, 4, -1.2, 'Area = 8 × 7 − (3 + 8 + 6) = 39 sq. units', 12.5); save(fig, ax, f'{D}/Q42_sol.png')
path(f'{D}/Q52_sol.png', [(0, 0), (8, 0), (8, 6), (-9, 6), (-9, -7), (0, -7)], ['8 km', '6 km', '17 km', '13 km', '9 km'], back='7 km north', sides=[1, -1, -1, -1, -1], soff=(-1, 0.8), eoff=(1.1, -0.5), boff=(0.6, 0, 'left'))
path(f'{D}/Q69_sol.png', [(0, 0), (-16, 0), (-16, 8), (-23, 8), (-23, 0), (-25, 0)], ['16 km', '8 km', '7 km', '8 km', '2 km'], back='25 km east', sides=[-1, -1, -1, -1, 1], soff=(1.2, 1), eoff=(-1.3, 0.8), boff=(0, -6.6, 'center'), bshift=(0, -4.8))
