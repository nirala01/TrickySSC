# Solution figures of Set 35: Q32 Q36 Q42 Q50 Q67 Q72.  python3 set35/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
# Q32 - right-angled triangle
fig, ax = new(6.6, 4); ax.add_patch(Polygon([(0, 8), (0, 0), (16, 0)], fc=FILL, ec='black', lw=1.5)); ax.plot([0, 6], [8, 0], color=RED, lw=1.5); ax.add_patch(Rectangle((0, 0), 0.7, 0.7, fc='none', ec='black', lw=1))
for x, y, t, c in ((-0.6, 8.3, 'A', 'black'), (-0.6, -0.6, 'B', 'black'), (6, -0.8, 'O', 'black'), (16.6, -0.5, 'C', 'black'), (-1.4, 4, '8 cm', BLUE), (3, -0.8, '6 cm', BLUE), (11, -0.8, '10 cm', BLUE), (4.6, 4, '10 cm', RED)): note(ax, x, y, t, 12, c)
note(ax, 8, -2.2, 'BC = 16 cm; area = ½ × 16 × 8 = 64 cm²', 12.5); save(fig, ax, f'{D}/Q32_sol.png')
# Q36 - cylinder
fig, ax = new(4.4, 6); cylinder(ax, 0, 0, 0.9, 4.2, '12 cm', '72 cm'); note(ax, 0.9, -0.9, 'TSA = 2πr(r + h) = 6336 cm²', 12); save(fig, ax, f'{D}/Q36_sol.png')
# Q42 - altitude
fig, ax = new(7, 3.4); ax.add_patch(Polygon([(0, 0), (51, 0), (16, 12)], fc=FILL, ec='black', lw=1.5)); ax.plot([16, 16], [0, 12], color=RED, lw=1.5, ls='--')
for x, y, t, c in ((5, 8, '20 cm', 'black'), (36, 8, '37 cm', 'black'), (8, -2, '16', BLUE), (33, -2, '35', BLUE), (20.5, 5, '12 cm', RED)): note(ax, x, y, t, 12, c)
note(ax, 25, -5.5, 'Base 51 cm, area 306 cm², altitude = 2 × 306 ÷ 51 = 12 cm', 12); save(fig, ax, f'{D}/Q42_sol.png')
right_tri(f'{D}/Q50_sol.png', 2, 3.464, '2 m', 'wall', 'L = 4 m', '60°', low='cos 60° = 2/L, L = 4 m', w=4.4, h=5)
path(f'{D}/Q67_sol.png', [(0, 0), (55, 0), (55, -57), (-6, -57), (-6, 9), (0, 9)], ['55 km', '57 km', '61 km', '66 km', '6 km'], back='9 km south', sides=[-1, 1, 1, 1, 1], soff=(-2, -4), eoff=(4, 4), boff=(2, 0.5, 'left'))
path(f'{D}/Q72_sol.png', [(0, 0), (0, 43), (-54, 43), (-54, -15), (13, -15), (13, 0)], ['43 km', '54 km', '58 km', '67 km', '15 km'], back='13 km west', sides=[-1, -1, -1, -1, -1], soff=(-5, -4), eoff=(5, 1), boff=(-4, 6, 'left'))
