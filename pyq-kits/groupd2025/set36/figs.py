# Figures of Set 36: Q45 pie chart (question, redrawn); solution figures Q36 Q42 Q50 Q72.  python3 set36/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q45 - pie chart
pie(f'{D}/Q45_stem.png', [('Banana', 30), ('Grapes', 10), ('Apple', 25), ('Orange', 15), ('Others', 20)], cols=['#7cc8ee', '#f08a6c', '#f7b15c', '#a9d171', '#fbe36a'])
# Q36 - hemisphere and bottle
fig, ax = new(6.6, 3.8); ax.add_patch(Wedge((0, 2.4), 2.1, 180, 360, fc='#cfe3f7', ec='black', lw=1.4)); ax.add_patch(Ellipse((0, 2.4), 4.2, 0.7, fc='#9cc3ea', ec='black', lw=1.3)); ax.plot([0, 2.1], [2.4, 2.4], color=BLUE, lw=1.3); note(ax, 1.0, 2.22, '15 cm', 11, BLUE)
arrow(ax, 2.6, 1.6, 3.6, 1.6); cylinder(ax, 5.2, 0.8, 0.5, 1.2, '2.5 cm', '6 cm'); note(ax, 3, -0.45, 'Bowl: 2250π cm³      Bottle: 37.5π cm³', 12.5); note(ax, 3, -0.95, '2250 ÷ 37.5 = 60 bottles', 12.5); save(fig, ax, f'{D}/Q36_sol.png')
# Q42 - triangle 12, 10, 14
fig, ax = new(5.8, 4.6); a, b, c = 12, 10, 14; x = (a * a - b * b + c * c) / (2 * c); h = math.sqrt(a * a - x * x)
ax.add_patch(Polygon([(0, 0), (c, 0), (x, h)], fc=FILL, ec='black', lw=1.5)); note(ax, x / 2 - 1.0, h / 2 + 0.4, '12 cm', 12.5); note(ax, (x + c) / 2 + 1.1, h / 2 + 0.4, '10 cm', 12.5); note(ax, c / 2, -0.8, '14 cm', 12.5)
note(ax, c / 2, -2.1, 's = 18;  area = √(18 × 6 × 8 × 4) = 24√6 cm²', 12.5); save(fig, ax, f'{D}/Q42_sol.png')
# Q50 - triangle of midpoints
fig, ax = new(6.6, 4); a, b, c = 16, 24, 32; x = (a * a - b * b + c * c) / (2 * c); h = math.sqrt(a * a - x * x); A, B, C = (0, 0), (c, 0), (x, h); m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
ax.add_patch(Polygon([A, B, C], fc='#eef4fc', ec='black', lw=1.5)); ax.add_patch(Polygon([m(A, B), m(B, C), m(C, A)], fc='#9cc3ea', ec=BLUE, lw=1.5))
note(ax, x / 2 - 2.6, h / 2 + 0.7, '16 cm', 12.5); note(ax, (x + c) / 2 + 2.4, h / 2 + 0.9, '24 cm', 12.5); note(ax, 16, -1.5, '32 cm', 12.5); note(ax, 13.6, h / 2 + 0.95, '16', 11.5, BLUE); note(ax, 7.6, 2.8, '12', 11.5, BLUE); note(ax, 19.3, 2.2, '8', 11.5, BLUE)
note(ax, 16, -4.2, 'Sides 8, 12, 16:  √(18 × 10 × 6 × 2) = 12√15 cm²', 12.5); save(fig, ax, f'{D}/Q50_sol.png')
# Q72 - path with left turns (the 1 km gap is drawn larger than to scale)
path(f'{D}/Q72_sol.png', [(0, 0), (17, 0), (17, 19), (-10, 19), (-10, -3.4), (0, -3.4)], ['17 km', '19 km', '27 km', '20 km', '10 km'], start='A', end='P', back='1 km north', sides=[1, 1, -1, 1, -1], soff=(-1.6, 1.4), eoff=(1.7, -1.0), boff=(0.8, -0.1, 'left'))
