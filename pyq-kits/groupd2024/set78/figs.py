# Solution figures of Set 78: Q26 Q29 Q46 Q47 Q51 Q63.  python3 set78/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
bisect_quad(f'{D}/Q26_sol.png', ['∠P + ∠Q = 2 × 44° = 88°', '∠P = 40°, ∠Q = 48°, difference 8°'])
fig, ax = new(7, 4.4); cuboid(ax, 0, 0, 5.2, 2.6, 0.7, '20 m', '9.9 m', '30 cm'); 
for i in range(1, 6): ax.plot([0, 5.2], [2.6 * i / 6] * 2, color='#8a8a8a', lw=0.6)
for i in range(6):
    for j in range(9): x = 5.2 * (j + (0.5 if i % 2 else 1)) / 9; ax.plot([x, x], [2.6 * i / 6, 2.6 * (i + 1) / 6], color='#8a8a8a', lw=0.6) if x < 5.2 else None
note(ax, 2.8, -0.9, 'Brick 25 × 11 × 8 = 2200 cm³', 12); note(ax, 2.8, -1.4, '90% of the wall ÷ one brick = 24,300', 12.5); save(fig, ax, f'{D}/Q29_sol.png')
right_tri(f'{D}/Q46_sol.png', 5, 8.66, '', 'h', '10 m', '60°', low='h = 10 sin 60° = 5√3 m')
fig, ax = new(4.6, 4.6); cylinder(ax, 0, 0, 1.3, 2.4, '', '14 cm'); dim(ax, 0, -0.6, 2.6, -0.6, 'd', off=(0, -0.22)); note(ax, 1.3, 1.2, '924 cm²', 12); note(ax, 1.1, -1.3, '22/7 × d × 14 = 924, d = 21 cm', 12.5); save(fig, ax, f'{D}/Q47_sol.png')
path(f'{D}/Q51_sol.png', [(0, 0), (0, 20), (-15, 20), (-15, 15)], ['20 km', '15 km', '5 km'], end='B', sides=[-1, 1, 1], back='north-west', rev=True, soff=(1.6, 0), eoff=(-1.8, -0.5), boff=(-1.5, -2, 'right'))
path(f'{D}/Q63_sol.png', [(0, 0), (0, -35), (22, -35), (22, -74), (70, -74), (70, -48), (82, -48), (82, 0)], ['35 km', '22 km', '39 km', '48 km', '26 km', '        12 km', '48 km'], start='Y', end='Z', sides=[-1, 1, -1, -1, 1, -1, -1], back='82 km west', soff=(-6, 0), eoff=(6, 0), boff=(0, 5, 'center'))
