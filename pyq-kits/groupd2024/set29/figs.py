# Solution figures of Set 29: Q27 Q35 Q41 Q49 Q53 Q78.  python3 set29/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# Q27 - right triangle 36, 77, 85
fig, ax = new(4.6, 5.6); ax.add_patch(Polygon([(0, 0), (1.8, 0), (0, 3.85)], fc=FILL, ec='black', lw=1.5)); ax.add_patch(Rectangle((0, 0), 0.18, 0.18, fc='none', ec='black', lw=1))
note(ax, 0.9, -0.22, '36 cm (base)', 12); note(ax, -0.6, 1.9, '77 cm\n(altitude)', 12, BLUE); note(ax, 1.35, 2.1, '85 cm', 12); note(ax, 0.6, -0.65, '36² + 77² = 7225 = 85²', 12.5); note(ax, 0.6, -1.0, 'right angle, altitude = 77 cm', 12.5); save(fig, ax, f'{D}/Q27_sol.png')
# Q35 - two cylinders
fig, ax = new(6.2, 4.6); cylinder(ax, 0, 0, 0.9, 3, '3', '5'); cylinder(ax, 4.2, 0, 1.2, 1.2, '4', '2'); note(ax, 0.9, -0.75, '3² × 5 = 45', 12.5); note(ax, 5.4, -0.75, '4² × 2 = 32', 12.5); note(ax, 3.1, -1.3, 'Volumes 45 : 32', 12.5); save(fig, ax, f'{D}/Q35_sol.png')
# Q41 - rectangle
fig, ax = new(5.4, 4.2); ax.add_patch(Rectangle((0, 0), 3.9, 2.6, fc=FILL, ec='black', lw=1.5)); note(ax, 1.95, 2.85, '3x = 63 cm', 12.5, BLUE); note(ax, 4.75, 1.3, '2x = 42 cm', 12.5, BLUE); note(ax, 1.95, 1.3, '6x² = 2646\nx = 21', 12.5)
note(ax, 1.95, -0.4, 'Perimeter = 2(63 + 42) = 210 cm', 12.5); save(fig, ax, f'{D}/Q41_sol.png')
# Q49 - tower and car
fig, ax = new(6.6, 3.8); tower(ax, 10, 10 / math.sqrt(3), 10 * math.sqrt(3), 0.3, '60°', '30°', '10 m', '10√3 − 10/√3 ≈ 11.5 m'); save(fig, ax, f'{D}/Q49_sol.png')
path(f'{D}/Q53_sol.png', [(0, 0), (44, 0), (44, -20), (-8, -20), (-8, 10), (0, 10)], ['44 km', '20 km', '52 km', '30 km', '8 km'], back='10 km south', sides=[-1, -1, -1, 1, 1], soff=(-3, -3), eoff=(4, 2), boff=(2, 0, 'left'))
path(f'{D}/Q78_sol.png', [(0, 0), (-62, 0), (-62, 58), (2, 58), (2, -20), (0, -20)], ['62 km', '58 km', '64 km', '78 km', '2 km'], back='20 km north', sides=[-1, 1, 1, 1, 1], soff=(-5, -5), eoff=(-6, 0), boff=(-3, -2, 'right'))
