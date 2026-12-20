# Solution figures of Set 31: Q30 Q41 Q45 Q60.  python3 set31/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q30 - triangle cut from the vertex P
fig, ax = new(6, 4.4); Q, Rr, P = (0, 0), (8, 0), (3.6, 4.6); S = (3, 0)
ax.add_patch(Polygon([P, Q, S], fc='#9cc3ea', ec='none')); ax.add_patch(Polygon([P, S, Rr], fc='#eef4fc', ec='none')); ax.add_patch(Polygon([P, Q, Rr], fc='none', ec='black', lw=1.5)); ax.plot([P[0], S[0]], [P[1], S[1]], 'k', lw=1.3)
ax.plot([P[0], P[0]], [0, P[1]], color=BLUE, lw=1, ls='--'); note(ax, 3.95, 1.1, 'h', 13, BLUE)
for n, p, dx, dy in (('P', P, 0, 0.35), ('Q', Q, -0.35, -0.1), ('R', Rr, 0.35, -0.1), ('S', S, -0.05, -0.35)): note(ax, p[0] + dx, p[1] + dy, n, 14)
dim(ax, 0, -0.8, 3, -0.8, '3 parts', off=(0, -0.35)); dim(ax, 3, -0.8, 8, -0.8, '5 parts', off=(0, -0.35)); note(ax, 2.15, 1.2, '120 cm²', 12); note(ax, 5.2, 1.2, '200 cm²', 12)
note(ax, 4, -2.0, 'Same height, so areas are 3 : 5;  120 + 200 = 320 cm²', 12.5); save(fig, ax, f'{D}/Q30_sol.png')
# Q41 - two congruent triangles
fig, ax = new(6.6, 3.4)
for x, (a, b, c) in ((0, 'MLN'), (5.4, 'POQ')):
    A, B, C = (x, 0), (x + 1.3, 2.6), (x + 4, 0); ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.5)); note(ax, x - 0.25, -0.15, a, 14); note(ax, x + 1.3, 2.9, b, 14); note(ax, x + 4.25, -0.15, c, 14); note(ax, x + 1.75, 0.8, '74 cm²', 12.5)
note(ax, 4.7, 1.3, '≅', 22, BLUE); note(ax, 4.7, -0.95, 'Same shape and same size, so the same area', 12.5); save(fig, ax, f'{D}/Q41_sol.png')
# Q45 - cylinder
fig, ax = new(4.6, 5.4); cylinder(ax, 0, 0, 1.2, 3.6, '20 cm', '60 cm'); note(ax, 1.2, -0.9, 'Total : Lateral = 2πr(r + h) : 2πrh', 12); note(ax, 1.2, -1.4, '= (20 + 60) : 60 = 4 : 3', 12.5); save(fig, ax, f'{D}/Q45_sol.png')
# Q60 - path with left turns
path(f'{D}/Q60_sol.png', [(0, 0), (0, 21), (-32, 21), (-32, -4), (8, -4), (8, 0)], ['21 km', '32 km', '25 km', '40 km', '4 km'], start='A', end='P', back='8 km west', sides=[-1, 1, -1, -1, -1], soff=(-2.6, 0), eoff=(2.8, 0), boff=(-3.2, 2.6, 'left'))
