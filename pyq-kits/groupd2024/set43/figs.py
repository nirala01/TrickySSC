# Solution figures of Set 43: Q38 Q43 Q45 Q58 Q76.  python3 set43/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
# Q38 - cuboid cut into cubes
fig, ax = new(6, 4.6); cuboid(ax, 0, 0, 6, 3, 4.5, '60 cm: 12 cubes', '30 cm:\n6 cubes', '45 cm: 9 cubes', '12 × 9 × 6 = 648 cubes of side 5 cm'); save(fig, ax, f'{D}/Q38_sol.png')
# Q43 - point inside a rectangle (not to scale)
fig, ax = new(6, 4.4); W, Ht, P = 6, 3.6, (2.6, 1.3); ax.add_patch(Rectangle((0, 0), W, Ht, fc=FILL, ec='black', lw=1.5))
for n, X, c, t, o in (('A', (0, 0), BLUE, '87', (0, 0.25)), ('B', (W, 0), RED, '12', (0, 0.25)), ('C', (W, Ht), BLUE, '96', (0, 0.3)), ('D', (0, Ht), RED, '129', (0, 0.3))):
    ax.plot([P[0], X[0]], [P[1], X[1]], color=c, lw=1.5); note(ax, (P[0] + X[0]) / 2 + o[0], (P[1] + X[1]) / 2 + o[1], t, 12, c); note(ax, X[0] + (0.25 if X[0] else -0.25), X[1], n, 13)
note(ax, P[0], P[1] - 0.3, 'P', 13); note(ax, W / 2, -0.6, 'PA² + PC² = PB² + PD²: 7569 + 9216 = 144 + 129²', 12); note(ax, W / 2, -1.05, '(not to scale)', 10.5); save(fig, ax, f'{D}/Q43_sol.png')
# Q45 - roller and the area of one roll
fig, ax = new(7, 4); ax.add_patch(Rectangle((0.6, 0.35), 4.6, 1.5, fc='#eef4fc', ec='black', lw=1.3)); ax.add_patch(Rectangle((-0.55, 0.35), 1.1, 1.5, fc=FILL, ec='none')); ax.plot([-0.55, 0.55], [0.35, 0.35], 'k', lw=1.3); ax.plot([-0.55, 0.55], [1.85, 1.85], 'k', lw=1.3)
for x in (-0.55, 0.55): ax.plot([x, x], [0.35, 1.85], 'k', lw=1.3)
note(ax, 0, 1.1, 'roller', 10.5); note(ax, 2.95, 1.1, 'one roll = 2πrh = 6 m²', 12.5); dim(ax, 0.6, 2.05, 5.2, 2.05, '2πr = 44/7 m', off=(0, 0.25)); ax.text(5.35, 1.1, 'h = 21/22 m', ha='left', va='center', fontsize=11, color=BLUE)
note(ax, 2.6, -0.1, '600 rolls = 3600 m² = 110% of the ground', 12); note(ax, 2.6, -0.5, 'Ground = 3600 ÷ 1.1 = 3272.73 m²', 12); save(fig, ax, f'{D}/Q45_sol.png')
# Q58 - towns
fig, ax = new(5.4, 4.4); T = dict(P=(0, 0), Q=(5, 0), R=(0, 3.4), S=(3, 3.4), T=(3, 1.6))
for a, b in (('P', 'Q'), ('P', 'R'), ('R', 'S'), ('S', 'T'), ('T', 'Q')): ax.plot(*zip(T[a], T[b]), 'k', lw=1.2)
ax.add_patch(FancyArrowPatch(T['T'], T['P'], arrowstyle='-|>', mutation_scale=16, lw=1.6, color=RED, ls='--')); note(ax, 1.05, 1.15, 'south-west', 11, RED)
for n, (x, y) in T.items(): ax.plot(x, y, 'o', color=BLUE); note(ax, x + 0.28, y + 0.28, n, 13, BLUE)
ax.add_patch(FancyArrowPatch((5.4, 2.6), (5.4, 3.4), arrowstyle='-|>', mutation_scale=12, lw=1.2, color='black')); note(ax, 5.4, 3.65, 'N', 12); save(fig, ax, f'{D}/Q58_sol.png')
path(f'{D}/Q76_sol.png', [(0, 0), (0, 10), (10, 10), (10, -10), (0, -10), (0, -7)], ['10 km', '10 km', '20 km', '10 km', '3 km'], back='7 km north', sides=[1, 1, 1, -1, 1], soff=(-1.6, 0), eoff=(1.6, 0), boff=(0.8, 0, 'left'))
