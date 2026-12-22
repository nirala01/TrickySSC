# Solution figures of Set 66: Q33 Q40 Q44 Q45 Q61 Q75.  python3 set66/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
fig, ax = new(5, 4.4); cube(ax, 0, 0, 2.6, '27 cm'); note(ax, 1.3, 1.3, '729 cm²', 12); note(ax, 1.9, -1.1, '1006.02 ÷ 0.23 = 4374 = 6 × 729', 12); note(ax, 1.9, -1.6, 'Volume = 27³ = 19,683 cm³', 12.5); save(fig, ax, f'{D}/Q33_sol.png')
# Q40 - AC on the ground, D foot of the perpendicular from B, true angles: C = 57, CAE = 70, A = 80
A, C = (0, 0), (6, 0); ta, tc, te = (math.tan(math.radians(x)) for x in (80, 57, 70)); bx = 6 * tc / (ta + tc); B = (bx, bx * ta); ex = 6 * tc / (te + tc); E = (ex, ex * te)
fig, ax = new(5.6, 6.6); ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.5)); ax.plot([bx, bx], [0, B[1]], color=BLUE, lw=1.4); ax.plot([0, E[0]], [0, E[1]], color=RED, lw=1.6)
ax.plot([bx, bx + 0.25, bx + 0.25], [0.25, 0.25, 0], 'k', lw=1)
for n, X, o in (('A', A, (-0.25, -0.2)), ('B', B, (-0.05, 0.3)), ('C', C, (0.25, -0.2)), ('D', (bx, 0), (0, -0.3)), ('E', E, (0.3, 0.15))): note(ax, X[0] + o[0], X[1] + o[1], n, 13)
note(ax, 0.75, 0.55, '70°', 11, RED); note(ax, 5.15, 0.4, '57°', 11, BLUE); note(ax, bx + 0.42, B[1] - 1.3, '33°', 11, BLUE)
note(ax, 3, -1, '∠C = 90° − 33° = 57°', 12); note(ax, 3, -1.5, '∠AEB = 70° + 57° = 127°', 12.5); save(fig, ax, f'{D}/Q40_sol.png')
# Q44 - parallelogram ABCD, P on DC, Q on AD
A, B, C, Dd = (0, 0), (5, 0), (6.4, 3), (1.4, 3); P = (3.4, 3)
Q = (1.4 * 0.55, 3 * 0.55)
fig, ax = new(6.6, 4.8); ax.add_patch(Polygon([A, B, C, Dd], fc='none', ec='black', lw=1.6)); ax.add_patch(Polygon([A, B, P], fc='#9cc3ea', ec=BLUE, lw=1.4, alpha=0.5)); ax.add_patch(Polygon([B, Q, C], fc='#f3c98b', ec=RED, lw=1.4, alpha=0.5))
for n, X, o in (('A', A, (-0.25, -0.15)), ('B', B, (0.25, -0.15)), ('C', C, (0.25, 0.2)), ('D', Dd, (-0.25, 0.2)), ('P', P, (0, 0.28)), ('Q', Q, (-0.3, 0.1))): note(ax, X[0] + o[0], X[1] + o[1], n, 13)
note(ax, 3, -0.75, 'Area of △APB = ½ ABCD = area of △BQC', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
right_tri(f'{D}/Q45_sol.png', 3, 5.196, '15', '15√3', '30', '60°', low='h = √(30² − 15²) = √675 = 15√3')
path(f'{D}/Q61_sol.png', [(0, 0), (0, 100), (220, 100), (220, -21)], ['100 m', '220 m', '121 m'], start='Start', end='Tufail', sides=[-1, 1, -1], rev=True, soff=(-28, 0), eoff=(0, -14), back='south-east', boff=(0, 14, 'center'))
path(f'{D}/Q75_sol.png', [(0, 0), (0, 43), (-45, 43), (-45, -13), (19, -13), (19, 0)], ['43 km', '45 km', '56 km', '64 km', '13 km'], sides=[1, -1, -1, -1, -1], soff=(-4, 0), eoff=(4, 1), back='19 km west', boff=(8, -4, 'right'))
