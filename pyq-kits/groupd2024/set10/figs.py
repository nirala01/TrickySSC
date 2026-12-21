# Solution figures of Set 10: Q39 Q44 Q48 Q56 Q59.  python3 set10/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# Q39 - big sphere recast into small balls
fig, ax = new(6, 4); sphere(ax, 1.6, 1.6, 1.5, 'R = 10.5 cm')
for i in range(3):
    for j in range(2): sphere(ax, 4.2 + 0.75 * i, 1.0 + 0.9 * j, 0.3, '')
note(ax, 5.0, 2.6, '343 balls, r = 1.5 cm', 11, BLUE); arrow(ax, 3.2, 1.6, 3.75, 1.6)
note(ax, 3.0, -0.4, 'n = (10.5/1.5)³ = 343;  total = 343 × S/49 = 7S', 12.5); save(fig, ax, f'{D}/Q39_sol.png')
# Q44 - triangle with altitude on the 21 cm side
fig, ax = new(5.6, 4.6); k = 0.1; c = 21; a, b = 50, 41
x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(b * b - x * x)
P = [(0, 0), (c * k, 0), (x * k, y * k)]
ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.5)); ax.plot([x * k, 0, c * k], [y * k, 0, 0], 'k', lw=1.5)
ax.plot([x * k, x * k], [0, y * k], color='#c0392b', ls='--', lw=1.5); ax.plot([x * k, 0], [0, 0], color='#888', ls=':', lw=1.2)
note(ax, c * k / 2, -0.3, '21 cm', 12, BLUE); note(ax, 0.35, 1.0, '41 cm', 12, BLUE); note(ax, (x + c) * k / 2 + 0.7, y * k / 2, '50 cm', 12, BLUE)
note(ax, x * k - 0.3, y * k / 2 - 0.4, 'h', 13, '#c0392b')
note(ax, 0.6, -1.0, 's = 56,  area = √(56 × 15 × 35 × 6) = 420 cm²', 12); note(ax, 0.6, -1.5, 'h = 2 × 420 ÷ 21 = 40 cm  (falls outside)', 12); save(fig, ax, f'{D}/Q44_sol.png')
# Q48 - square and equilateral triangle
fig, ax = new(6.4, 4); ax.add_patch(Rectangle((0, 0), 3.2, 3.2, fc=FILL, ec='black', lw=1.5)); ax.plot([0, 3.2], [0, 3.2], color='#c0392b', ls='--', lw=1.3)
note(ax, 1.25, 1.9, '16√2', 11.5, '#c0392b'); note(ax, 1.6, -0.3, '16 cm', 12, BLUE)
ax.add_patch(Polygon([(4.2, 0), (6.76, 0), (5.48, 2.217)], fc='#eef4fc', ec='black', lw=1.5)); note(ax, 5.48, -0.3, '12.8 cm', 12, BLUE)
note(ax, 3.4, -0.95, 'Perimeter 64 → 3/5 × 64 = 38.4,  side 12.8', 12); note(ax, 3.4, -1.4, '(√3/4 × 12.8²) : 16² = 4√3 : 25', 12); save(fig, ax, f'{D}/Q48_sol.png')
path(f'{D}/Q56_sol.png', [(0, 0), (0, -11), (5, -11), (5, -7), (11, -7), (11, 0)], ['11 km', '5 km', '4 km', '6 km', '7 km'], back='11 km west', sides=[1, -1, 1, -1, 1], soff=(-1.1, 0.6), eoff=(1.1, 0.6), boff=(0, 1.1, 'center'))
path(f'{D}/Q59_sol.png', [(0, 0), (0, 9), (6, 9), (6, -5), (-3, -5), (-3, 0)], ['9 km', '6 km', '14 km', '9 km', '5 km'], back='3 km east', sides=[1, 1, 1, 1, 1], soff=(0.9, -0.9), eoff=(-1.1, 0.7), boff=(2.3, 0.8, 'left'))
