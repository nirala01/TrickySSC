# Solution figures of Set 51: Q27 Q46 Q50 Q71 Q80.  python3 set51/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
bisect_quad(f'{D}/Q27_sol.png', ['∠STR = 17°, ∠R + ∠S = 2 × 163° = 326°', '∠P + ∠Q = 34° = 8x + 9x, x = 2°   (not to scale)'])
fig, ax = new(4.6, 4.8); cylinder(ax, 0, 0, 1.4, 3, '28 cm', '56 cm'); note(ax, 1.4, -0.9, '2πr = 176 cm', 12, BLUE); note(ax, 1.4, -1.35, 'TSA = 176 × (28 + 56) = 14784 cm²', 12); save(fig, ax, f'{D}/Q46_sol.png')
# Q50 - point inside an equilateral triangle; distances 14.8 (base), 12.7 (left), 11.5 (right), drawn to scale
s = 26 * math.sqrt(3); h = 39; y = 14.8; x = (12.7 + y / 2) / (math.sqrt(3) / 2); X = (x, y)
fig, ax = new(5.6, 5.2); ax.add_patch(Polygon([(0, 0), (s, 0), (s / 2, h)], fc=FILL, ec='black', lw=1.5)); c3, s3 = math.sqrt(3) / 2, 0.5
for q, t, o in (((x, 0), '14.8', (2.8, 0)), ((x - 12.7 * c3, y + 12.7 * s3), '12.7', (0.5, 2)), ((x + 11.5 * c3, y + 11.5 * s3), '11.5', (-0.5, 2))): ax.plot([x, q[0]], [y, q[1]], color=RED, lw=1.5); note(ax, (x + q[0]) / 2 + o[0], (y + q[1]) / 2 + o[1], t, 12, RED)
ax.plot(x, y, 'o', color=RED); note(ax, s / 2, -2.4, 'side = 26√3 cm', 12, BLUE); note(ax, s / 2, -6, 'height = 12.7 + 14.8 + 11.5 = 39 cm', 12); note(ax, s / 2, -9.4, 'Area = ½ × 26√3 × 39 = 507√3 cm²', 12); save(fig, ax, f'{D}/Q50_sol.png')
path(f'{D}/Q71_sol.png', [(0, 0), (0, 41), (45, 41), (45, -14), (-16, -14), (-16, 0)], ['51 km', '55 km', '54 km', '56 km', '3 km'], sides=[-1, 1, 1, -1, 1], soff=(4, -1), eoff=(-4, 2), end='P', back='1 km east', boff=(-2, 3, 'center'))
# (Q71 is drawn not to scale, so that the 1 km can be seen)
# Q80 - cars
fig, ax = new(5, 3.6)
for n, x, y in (('D', 0, 2), ('B', 2, 2), ('A', 4, 2), ('F', 0, 0)): ax.add_patch(Rectangle((x - 0.4, y - 0.6), 0.8, 1.2, fc='#f3c98b' if n == 'F' else FILL, ec='black', lw=1.3)); note(ax, x, y, n, 14)
ax.add_patch(FancyArrowPatch((1.6, 1.35), (0.45, 0.35), arrowstyle='-|>', mutation_scale=16, lw=1.6, color=RED, ls='--')); note(ax, 2.1, 0.6, 'south-west of B', 11.5, RED)
ax.add_patch(FancyArrowPatch((5.2, 1.6), (5.2, 2.5), arrowstyle='-|>', mutation_scale=12, lw=1.2, color='black')); note(ax, 5.2, 2.75, 'N', 12); save(fig, ax, f'{D}/Q80_sol.png')
