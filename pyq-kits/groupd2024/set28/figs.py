# Solution figures of Set 28: Q35 Q40 Q44 Q65 Q76.  python3 set28/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = '#c0392b'
def box(ax, x, y, l, b, h, tl, tb, th):   # cuboid: length to the right, breadth into the page, height up
    dx, dy = 0.5 * b, 0.35 * b
    for p, c in (([(x, y), (x + l, y), (x + l, y + h), (x, y + h)], FILL), ([(x, y + h), (x + l, y + h), (x + l + dx, y + h + dy), (x + dx, y + h + dy)], '#eef4fc'), ([(x + l, y), (x + l + dx, y + dy), (x + l + dx, y + h + dy), (x + l, y + h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
    note(ax, x + l / 2, y - 0.25, tl, 12, BLUE); note(ax, x + l + dx / 2 + 0.35, y + dy / 2 - 0.2, tb, 12, BLUE); note(ax, x - 0.35, y + h / 2, th, 12, BLUE)
# Q35 - cuboid before and after
fig, ax = new(6.6, 5.2); box(ax, 0, 0, 1, 2, 3, '1', '2', '3'); arrow(ax, 2.6, 1.8, 3.7, 1.8); box(ax, 4.8, 0, 2, 3, 5.4, '2', '3', '5.4')
note(ax, 1, -0.9, 'Volume = 6', 12.5); note(ax, 6.3, -0.9, 'Volume = 32.4', 12.5); note(ax, 3.8, -1.6, '32.4 ÷ 6 = 5.4 times, so +440%', 12.5); save(fig, ax, f'{D}/Q35_sol.png')
# Q40 - triangle ABC, BD perpendicular to AC, E on BC (true angles: C = 19, CAE = 57)
fig, ax = new(6.4, 4.4); t = math.tan; r = math.radians; A, C = (0, 0), (8, 0); d = 0.45; B = (d, (8 - d) * t(r(19))); D0 = (d, 0)
x = 8 * t(r(19)) / (t(r(57)) + t(r(19))); E = (x, x * t(r(57)))
ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.5)); ax.plot(*zip(B, D0), color=BLUE, lw=1.4); ax.plot(*zip(A, E), color=RED, lw=1.4)
ax.add_patch(Rectangle((d, 0), 0.2, 0.2, fc='none', ec=BLUE, lw=1)); ax.add_patch(Wedge(A, 0.55, 0, 57, fc='none', ec=RED, lw=1.2)); ax.add_patch(Wedge(C, 1.1, 161, 180, fc='none', ec='black', lw=1.2)); ax.add_patch(Wedge(B, 0.45, 270, 341, fc='none', ec=BLUE, lw=1.2)); ax.add_patch(Wedge(E, 0.42, 161, 237, fc='none', ec=RED, lw=1.2))
for s, x0, y0 in (('A', -0.25, -0.15), ('B', B[0] - 0.05, B[1] + 0.25), ('C', 8.25, -0.1), ('D', d, -0.25), ('E', E[0] + 0.15, E[1] + 0.25)): note(ax, x0, y0, s, 13)
note(ax, 0.95, 0.28, '57°', 11, RED); note(ax, 6.45, 0.22, '19°', 11); note(ax, B[0] + 0.33, B[1] - 0.68, '71°', 11, BLUE); note(ax, E[0] + 1.75, E[1] - 1.25, '76° = 57° + 19°', 11, RED)
ax.plot([E[0] - 0.3, E[0] + 0.65], [E[1] - 0.25, E[1] - 1.15], color=RED, lw=0.8)
note(ax, 4, -0.7, '∠C = 90° − 71° = 19°,  ∠AEB = 57° + 19° = 76°', 12.5); save(fig, ax, f'{D}/Q40_sol.png')
# Q44 - sphere cut by two perpendicular planes, and one of the four parts
fig, ax = new(6.6, 4.2); ax.add_patch(Circle((0, 0), 1.5, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((0, 0), 3, 0.8, fc='none', ec=RED, lw=1.4, ls='--')); ax.add_patch(Ellipse((0, 0), 0.8, 3, fc='none', ec=RED, lw=1.4, ls='--')); note(ax, 0, -1.8, '2 cuts through the centre', 11.5)
arrow(ax, 1.8, 0, 2.7, 0); a = 1.5
ax.add_patch(Wedge((3.6, -0.6), a, 0, 90, fc='#9cc3ea', ec='black', lw=1.4)); note(ax, 4.25, -0.05, '½ circle\n+ ½ circle', 10.5); note(ax, 4.35, -0.85, 'one part (side view)', 11.5)
note(ax, 2, -2.5, 'Curved 4πr² = 616 cm²,  flat 4 circles = 4πr² = 616 cm²', 12.5); note(ax, 2, -2.95, 'Total 1232 cm²', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
path(f'{D}/Q65_sol.png', [(0, 0), (21, 0), (21, 25), (-46, 25), (-46, 54), (0, 54), (0, 95)], ['21 km', '25 km', '67 km', '29 km', '46 km', '41 km'], start='Y', end='Z', back='95 km south', sides=[-1, -1, 1, 1, 1, 1], soff=(-5, -5), eoff=(6, 2), boff=(5, -8, 'left'), bshift=(2.5, 0))
path(f'{D}/Q76_sol.png', [(0, 0), (0, -28), (-71, -28), (-71, -97), (-27, -97), (-27, -46), (0, -46)], ['28 km', '71 km', '69 km', '44 km', '51 km', '27 km'], start='Y', end='Z', back='46 km north', sides=[-1, -1, 1, 1, 1, -1], soff=(5, 5), eoff=(5, -5), boff=(6, -10, 'left'), bshift=(3, 0))
