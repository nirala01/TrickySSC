# Solution figures of Set 39: Q29 Q35 Q38 Q40 Q44 Q48 Q54 Q65.  python3 set39/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
# Q29 - cube and cuboid
fig, ax = new(7, 3.6); cube(ax, 0, 0, 2.5, '5 cm'); cuboid(ax, 5, 0, 3.5, 1, 2, '7 cm', '2 cm', '4 cm'); note(ax, 1.6, -1.05, 'Volume = 125 cm³', 12.5); note(ax, 7, -1.05, 'Volume = 56 cm³', 12.5); save(fig, ax, f'{D}/Q29_sol.png')
# Q35 - rectangle
fig, ax = new(5.6, 3); ax.add_patch(Rectangle((0, 0), 6, 2, fc=FILL, ec='black', lw=1.5)); note(ax, 3, -0.35, '3b', 12.5, BLUE); note(ax, 6.35, 1, 'b', 12.5, BLUE); note(ax, 3, -0.95, '2(3b + b) = 8b = 160, b = 20 cm', 12.5); save(fig, ax, f'{D}/Q35_sol.png')
# Q38 - room before and after
fig, ax = new(8, 3.2); cuboid(ax, 0, 0, 3, 1, 2, '3', '1', '2'); cuboid(ax, 6, 0, 6, 0.5, 1, '6', '0.5', '1'); arrow(ax, 4.3, 0.6, 5.1, 0.6); note(ax, 1.7, -0.95, 'TSA = 22', 12.5); note(ax, 9.2, -0.95, 'TSA = 19', 12.5); note(ax, 6, -1.6, 'Change = 3/22 = 13.64% less', 12.5); save(fig, ax, f'{D}/Q38_sol.png')
# Q40 - exterior angles
fig, ax = new(6, 4.6); h = 3.4; Y, Z = (0, 0), (h / math.tan(math.radians(70)) + h / math.tan(math.radians(65)), 0); X = (h / math.tan(math.radians(70)), h)
ax.add_patch(Polygon([X, Y, Z], fc=FILL, ec='black', lw=1.5)); ax.plot([-1.7, Z[0] + 1.7], [0, 0], 'k', lw=1.4)
for p, t in (((X[0], h + 0.25), 'X'), ((-0.05, -0.28), 'Y'), ((Z[0] + 0.05, -0.28), 'Z')): note(ax, *p, t, 13)
for p, t, c in (((-0.6, 0.32), '110°', RED), ((Z[0] + 0.62, 0.32), '115°', RED), ((0.5, 0.28), '70°', BLUE), ((Z[0] - 0.52, 0.28), '65°', BLUE), ((X[0], h - 0.8), '45°', RED)): note(ax, *p, t, 11, c)
note(ax, Z[0] / 2, -0.85, '45° = one-fourth of 180°', 12.5); save(fig, ax, f'{D}/Q40_sol.png')
# Q44 - cuboid before and after
fig, ax = new(7, 4); cuboid(ax, 0, 0, 2, 1.6, 1.8, 'l', 'h', 'b'); cuboid(ax, 5, 0, 1.8, 2.16, 1.44, '0.9l', '1.35h', '0.8b'); arrow(ax, 3.2, 0.9, 3.9, 0.9); note(ax, 3.7, -0.95, '0.9 × 0.8 × 1.35 = 0.972, so 2.8% less', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
right_tri(f'{D}/Q48_sol.png', 4, 4, '5 m', 'h', 'ladder', '45°', low='tan 45° = h/5, h = 5 m')
path(f'{D}/Q54_sol.png', [(0, 0), (0, 8), (9, 8), (9, -2), (14, -2), (14, 0)], ['8 km', '9 km', '10 km', '5 km', '2 km'], end='B', back='14 km west', sides=[1, 1, 1, -1, -1], soff=(-0.8, -0.3), eoff=(0.6, 0.7), boff=(-2.6, 0.8, 'center'))
# Q65 - towns
fig, ax = new(5.6, 5); pt = {'A': (0, 0), 'Z': (5, 0), 'Y': (5, -2.6), 'W': (2.2, -2.6), 'X': (2.2, 1.8)}
for a, b in (('X', 'W'), ('W', 'Y'), ('Y', 'Z'), ('Z', 'A')): ax.add_patch(FancyArrowPatch(pt[a], pt[b], arrowstyle='-|>', mutation_scale=14, lw=1.4, color='black'))
ax.add_patch(FancyArrowPatch(pt['A'], pt['W'], arrowstyle='-|>', mutation_scale=14, lw=1.6, color=RED, ls='--')); note(ax, 0.35, -1.6, 'southeast', 12, RED)
for k, (x, y) in pt.items(): ax.plot(x, y, 'o', color=BLUE); note(ax, x + (-0.35 if k in 'AX' else 0.35), y + (0.3 if k != 'W' else -0.3), k, 13, BLUE)
ax.add_patch(FancyArrowPatch((6, 0.9), (6, 1.8), arrowstyle='-|>', mutation_scale=12, lw=1.2, color='black')); note(ax, 6, 2, 'N', 12); save(fig, ax, f'{D}/Q65_sol.png')
