# Solution figures of Set 18: Q29 Q34 Q38 Q42 Q53 Q75.  python3 set18/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# Q29 - bisectors of angles R and S
fig, ax = new(5.6, 4.6); P, Q, R, S = (1.3, 3.4), (4.3, 3.1), (5, 0), (0, 0); T = (2.4, 1.45)
ax.add_patch(Polygon([P, Q, R, S], fc=FILL, ec='black', lw=1.5))
for X in (R, S): ax.plot(*zip(X, T), color='#c0392b', lw=1.6)
for t, x, y in (('P', 1.1, 3.65), ('Q', 4.5, 3.35), ('R', 5.25, -0.15), ('S', -0.25, -0.15), ('T', 2.4, 1.75)): note(ax, x, y, t, 13)
note(ax, 2.4, 1.0, '32.5°', 12, BLUE); note(ax, 2.5, -0.65, '∠P + ∠Q = 2 × ∠STR = 65°,  so  30° and 35°', 12.5); note(ax, 2.5, -1.1, '(not to scale)', 10.5); save(fig, ax, f'{D}/Q29_sol.png')
# Q34 - complementary angles
fig, ax = new(4.6, 4); ax.plot([0, 3.2], [0, 0], 'k', lw=1.6); ax.plot([0, 0], [0, 3.2], 'k', lw=1.6); a = math.radians(56)
ax.plot([0, 3 * math.cos(a)], [0, 3 * math.sin(a)], color=BLUE, lw=1.6); ax.add_patch(Rectangle((0, 0), 0.25, 0.25, fc='none', ec='black'))
ax.add_patch(Wedge((0, 0), 0.9, 0, 56, fc='none', ec='#c0392b', lw=1.3)); note(ax, 1.25, 0.55, '56°', 12, '#c0392b')
ax.add_patch(Wedge((0, 0), 0.7, 56, 90, fc='none', ec='#2e7d32', lw=1.3)); note(ax, 0.35, 1.05, '34°', 12, '#2e7d32')
note(ax, 1.6, -0.5, 'x + y = 90,  x − y = 22', 12.5); note(ax, 1.6, -0.95, 'x = (90 + 22)/2 = 56°', 12.5); save(fig, ax, f'{D}/Q34_sol.png')
# Q38 - hollow sphere
fig, ax = new(5, 4.2); ax.add_patch(Circle((1.6, 1.6), 1.5, fc='#e7c9a0', ec='black', lw=1.3)); ax.add_patch(Circle((1.6, 1.6), 0.63, fc='white', ec='black', lw=1.2, ls='--'))
ax.plot([1.6, 3.1], [1.6, 1.6], color=BLUE, lw=1.2); note(ax, 2.6, 1.8, '6 cm', 11.5, BLUE); ax.plot([1.6, 1.6], [1.6, 0.97], color='#c0392b', lw=1.2); note(ax, 1.35, 1.25, 'r', 12, '#c0392b')
note(ax, 1.6, -0.3, '(4/3)π(216 − r³) = 800π/3', 12); note(ax, 1.6, -0.75, 'r³ = 16,  r ≈ 2.52 cm', 12); save(fig, ax, f'{D}/Q38_sol.png')
# Q42 - rectangle with diagonal
fig, ax = new(5.6, 4); L, B = 4.0, 2.6; ax.add_patch(Rectangle((0, 0), L, B, fc=FILL, ec='black', lw=1.5)); ax.plot([0, L], [0, B], color='#c0392b', ls='--', lw=1.4)
note(ax, L / 2 - 0.2, B / 2 + 0.25, '18 m', 12, '#c0392b'); note(ax, L / 2, -0.3, 'l', 13, BLUE); note(ax, -0.3, B / 2, 'b', 13, BLUE); note(ax, L / 2 + 0.6, B / 2 - 0.5, 'lb = 176', 11.5)
note(ax, L / 2, -0.85, '(l + b)² = 324 + 352 = 676,  l + b = 26', 12); note(ax, L / 2, -1.3, 'Perimeter = 2 × 26 = 52 m', 12); save(fig, ax, f'{D}/Q42_sol.png')
path(f'{D}/Q53_sol.png', [(0, 0), (0, -10), (-4, -10), (-4, 4), (4, 4), (4, 0)], ['10 km', '4 km', '14 km', '8 km', '4 km'], back='4 km west', sides=[1, 1, 1, 1, 1], soff=(-0.9, -0.5), eoff=(1.0, -0.5), boff=(0, 1.2, 'center'))
path(f'{D}/Q75_sol.png', [(0, 0), (71, 0), (71, 48), (-10, 48), (-10, -41), (0, -41)], ['71 km', '48 km', '81 km', '89 km', '10 km'], back='41 km north', sides=[1, 1, 1, -1, -1], soff=(-4, 4), eoff=(5, -4), boff=(3, 0, 'left'))
