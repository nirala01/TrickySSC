# Solution figures of Set 55: Q27 Q28 Q35 Q50 Q71 Q73.  python3 set55/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
fig, ax = new(6, 3.6); cube(ax, 0, 0, 2, '10'); arrow(ax, 3.4, 1.2, 4.4, 1.2, '+10%'); cube(ax, 5, 0, 2.2, '11'); note(ax, 1.4, -1, '6 × 10² = 600', 12); note(ax, 6.5, -1, '6 × 11² = 726', 12); note(ax, 4, -1.6, 'Increase = 126/600 = 21%', 12.5); save(fig, ax, f'{D}/Q27_sol.png')
bisect_quad(f'{D}/Q28_sol.png', ['∠STR = (∠P + ∠Q)/2 = 22.5°, so ∠P + ∠Q = 45°', '4 : 5 → 20° and 25°, difference 5°  (not to scale)'])
right_tri(f'{D}/Q35_sol.png', 3, 5.19, '30 m', '51.9 m', '', '60°', low='tan 60° = h/30, h = 30√3 = 51.9 m')
# Q50 - top view of the sphere: three cuts through one diameter, and one wedge
fig, ax = new(7.4, 3.8)
for i in range(6): ax.add_patch(Wedge((0, 0), 2, 60 * i, 60 * i + 60, fc=FILL if i % 2 else '#eef4fc', ec='black', lw=1.4))
ax.plot([0, 2 * math.cos(math.radians(60))], [0, 2 * math.sin(math.radians(60))], color=BLUE, lw=2); note(ax, 0.2, 1.05, '14 cm', 11, BLUE)
note(ax, 0, -2.45, '3 cuts through one diameter (top view)', 11)
ax.add_patch(Wedge((5.2, 0), 2, 90, 270, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((5.2, 0), 1.9, 4, fc='#c7d9f1', ec='black', lw=1.2)); ax.plot([5.2, 5.2], [-2, 2], color=BLUE, lw=1.6)
note(ax, 5.2, -2.45, 'one wedge: 2 flat half circles', 11); note(ax, 2.6, -3.2, '4πr² + 3 × 2πr² = 10πr² = 6160 cm²', 12.5); save(fig, ax, f'{D}/Q50_sol.png')
path(f'{D}/Q71_sol.png', [(0, 0), (-28, 0), (-28, -21), (-33, -21), (-33, 9), (0, 9)], ['28 km', '21 km', '5 km', '30 km', '33 km'], sides=[1, 1, 1, 1, 1], soff=(2, -2), eoff=(2, 1.5), back='9 km south', boff=(1.2, 0, 'left'))
path(f'{D}/Q73_sol.png', [(0, 0), (0, 8), (14, 8), (14, -7), (0, -7), (0, -4)], ['8 km', '14 km', '15 km', '14 km', '3 km'], start='L', end='P', sides=[1, 1, 1, 1, 1], soff=(-1.1, 0), eoff=(1.1, 0), back='4 km north', boff=(-0.6, 0, 'right'))
