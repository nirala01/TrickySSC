# Solution figures of Set 07: Q26 Q33 Q37 Q49 Q52 Q68.  python3 set07/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# triangle from three sides (base c on the x axis, a opposite A, b opposite B)
def tri(out, a, b, c, la, lb, lc, lines, k):
    x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(b * b - x * x); x, y, c = x * k, y * k, c * k
    fig, ax = new(5.4, 4.2); ax.add_patch(Polygon([(0, 0), (c, 0), (x, y)], fc=FILL, ec='black', lw=1.5))
    note(ax, c / 2, -0.28, lc, 12, BLUE); note(ax, x / 2 - 0.5, y / 2 + 0.15, lb, 12, BLUE); note(ax, (x + c) / 2 + 0.55, y / 2 + 0.15, la, 12, BLUE)
    for i, t in enumerate(lines): note(ax, c / 2, -0.8 - 0.45 * i, t, 12.5)
    save(fig, ax, out)
# Q26 - ladder
fig, ax = new(4.6, 4.8); ax.plot([-0.6, 3.2], [0, 0], 'k', lw=1.4); ax.add_patch(Rectangle((2.5, 0), 0.3, 4.9, fc='#e8e8e8', ec='black')); ax.plot([0, 2.5], [0, 2.5 * math.sqrt(3)], color=BLUE, lw=3)
ax.add_patch(Wedge((0, 0), 0.6, 0, 60, fc='none', ec='#c0392b', lw=1.3)); note(ax, 0.9, 0.35, '60°', 12, '#c0392b'); note(ax, 1.25, -0.3, '5 m', 12, BLUE); note(ax, 0.55, 2.4, 'L', 13, BLUE); note(ax, 1.3, -0.85, 'cos 60° = 5/L,  L = 10 m', 12.5); save(fig, ax, f'{D}/Q26_sol.png')
# Q33 - right triangle
fig, ax = new(5.2, 4.2); ax.add_patch(Polygon([(0, 0), (4.8, 0), (0, 3.6)], fc=FILL, ec='black', lw=1.5)); ax.add_patch(Rectangle((0, 0), 0.28, 0.28, fc='none', ec='black', lw=1))
note(ax, 2.4, -0.3, '24 cm', 12, BLUE); note(ax, -0.6, 1.8, '18 cm', 12, BLUE); note(ax, 3.2, 2.1, '30 cm', 12, '#c0392b'); note(ax, 2.2, -0.85, '√(18² + 24²) = 30;  18 + 24 + 30 = 72 cm', 12.5); save(fig, ax, f'{D}/Q33_sol.png')
# Q37 - bisectors of angles R and S
fig, ax = new(5.6, 4.6); P, Q, R, S = (1.3, 3.4), (4.3, 3.1), (5, 0), (0, 0); T = (2.4, 1.45)
ax.add_patch(Polygon([P, Q, R, S], fc=FILL, ec='black', lw=1.5))
for X in (R, S): ax.plot(*zip(X, T), color='#c0392b', lw=1.6)
for t, x, y in (('P', 1.1, 3.65), ('Q', 4.5, 3.35), ('R', 5.25, -0.15), ('S', -0.25, -0.15), ('T', 2.4, 1.75)): note(ax, x, y, t, 13)
note(ax, 2.4, 1.0, '13.5°', 12, BLUE); note(ax, 2.5, -0.65, '∠P + ∠Q = 2 × ∠STR = 27°,  so  12° and 15°', 12.5); note(ax, 2.5, -1.1, '(not to scale)', 10.5); save(fig, ax, f'{D}/Q37_sol.png')
tri(f'{D}/Q49_sol.png', 28, 23, 35, '168 cm', '138 cm', '210 cm', ['516 ÷ (28 + 23 + 35) = 6 cm a part', 'Area = 6² × √(43 × 15 × 20 × 8) = 720√258 cm²'], 0.14)
path(f'{D}/Q52_sol.png', [(0, 0), (9, 0), (9, 6), (-8, 6), (-8, -9), (0, -9)], ['9 km', '6 km', '17 km', '15 km', '8 km'], back='9 km north', sides=[1, -1, -1, -1, -1], soff=(-1, 0.8), eoff=(1.1, -0.5), boff=(0.6, 0, 'left'))
path(f'{D}/Q68_sol.png', [(0, 0), (8, 0), (8, -11), (-9, -11), (-9, 10), (0, 10)], ['8 km', '11 km', '17 km', '21 km', '9 km'], back='10 km south', sides=[-1, 1, 1, 1, 1], soff=(-1.1, -0.8), eoff=(1.2, 0.5), boff=(0.6, 0, 'left'))
