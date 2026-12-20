# Solution figures of Set 04: Q30 Q31 Q50 Q51 Q58.  python3 set04/figs.py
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
# triangle from three sides (base c on the x axis, a opposite A, b opposite B)
def tri(out, a, b, c, la, lb, lc, lines, k):
    x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(b * b - x * x); x, y, c = x * k, y * k, c * k
    fig, ax = new(5.4, 4.2); ax.add_patch(Polygon([(0, 0), (c, 0), (x, y)], fc=FILL, ec='black', lw=1.5))
    note(ax, c / 2, -0.28, lc, 12, BLUE); note(ax, x / 2 - 0.5, y / 2 + 0.15, lb, 12, BLUE); note(ax, (x + c) / 2 + 0.55, y / 2 + 0.15, la, 12, BLUE)
    for i, t in enumerate(lines): note(ax, c / 2, -0.8 - 0.45 * i, t, 12.5)
    save(fig, ax, out)
rect(f'{D}/Q30_sol.png', 5.2, 3.2, (3.5, 2.0), dict(A='85', B='65', C='5', D='PD'), 'PA² + PC² = PB² + PD²', '7225 + 25 = 4225 + PD²,  PD = 55 cm')
# Q31 - height of a triangle
fig, ax = new(5.4, 4.2); ax.add_patch(Polygon([(0, 0), (4.92, 0), (1.9, 4)], fc=FILL, ec='black', lw=1.5)); ax.plot([1.9, 1.9], [0, 4], color='#c0392b', lw=1.5, ls='--'); ax.add_patch(Rectangle((1.9, 0), 0.25, 0.25, fc='none', ec='black', lw=1))
note(ax, 2.35, 1.7, 'h', 13, '#c0392b'); note(ax, 2.46, -0.3, '12.3 m', 12, BLUE); note(ax, 2.46, -0.85, '½ × 12.3 × h = 61.5 m²,  h = 10 m', 12.5); save(fig, ax, f'{D}/Q31_sol.png')
tri(f'{D}/Q50_sol.png', 9, 7, 12, '9 cm', '7 cm', '12 cm', ['s = 14;  Area = √(14 × 7 × 5 × 2) = √980 = 14√5 cm²'], 0.42)
path(f'{D}/Q51_sol.png', [(0, 0), (0, 12), (6, 12), (6, -4), (-2, -4), (-2, 0)], ['12 km', '6 km', '16 km', '8 km', '4 km'], back='2 km east', sides=[1, 1, 1, 1, 1], soff=(1, 0.2), eoff=(-1.1, 0.6), boff=(1.3, -1.1, 'left'))
path(f'{D}/Q58_sol.png', [(0, 0), (0, 18), (-14, 18), (-14, 4), (-27, 4), (-27, -21), (7, -21), (7, 0)], ['18 km', '14 km', '14 km', '13 km', '25 km', '34 km', '21 km'], back='7 km west', sides=[-1, -1, -1, 1, -1, 1, -1], soff=(-2, 0), eoff=(2.2, 0), boff=(-2.4, 3, 'left'))
