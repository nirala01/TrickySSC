# Solution figures of Set 54: Q28 Q42 Q45 Q72 Q73.  python3 set54/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
fig, ax = new(5.6, 5); ax.add_patch(Polygon([(0, 0), (105, 0), (105, 88)], fc=FILL, ec='black', lw=1.5)); ax.plot([98, 98, 105], [0, 7, 7], 'k', lw=1); note(ax, 52, -6, '105 cm', 12, BLUE); ax.text(108, 44, '88 cm', va='center', fontsize=12, color=BLUE); ax.text(46, 50, '137 cm', ha='right', fontsize=12, color=BLUE); note(ax, 55, -17, '88² + 105² = 137²; Area = ½ × 88 × 105 = 4620 cm²', 12); save(fig, ax, f'{D}/Q28_sol.png')
fig, ax = new(8, 3.6)
for x, a, l in ((0, 0.9, '3 cm'), (2, 1.2, '4 cm'), (4.3, 1.5, '5 cm'), (8.2, 1.8, '6 cm')): cube(ax, x, 0, a, l)
arrow(ax, 6.8, 0.9, 7.8, 0.9); note(ax, 3, -1.1, '6 × (9 + 16 + 25) = 300 cm²', 12); note(ax, 9.3, -1.1, '6 × 36 = 216 cm²', 12); note(ax, 5.6, -1.7, '(300 − 216)/300 = 28% decrease', 12.5); save(fig, ax, f'{D}/Q42_sol.png')
# Q45 - quadrilateral ABCD, bisectors of C and D meet at O (true angles A = 88, B = 81)
A, B = (0, 0), (6, 0); u = math.radians(88); v = math.radians(99); Dd = (3.4 * math.cos(u), 3.4 * math.sin(u)); C = (6 + 4.2 * math.cos(v), 4.2 * math.sin(v))
def bis(P, Q, R):
    a = [(Q[i] - P[i]) / math.dist(P, Q) for i in (0, 1)]; b = [(R[i] - P[i]) / math.dist(P, R) for i in (0, 1)]; return a[0] + b[0], a[1] + b[1]
p, q = bis(C, B, Dd), bis(Dd, A, C); det = p[0] * -q[1] + p[1] * q[0]; t = ((Dd[0] - C[0]) * -q[1] + (Dd[1] - C[1]) * q[0]) / det; O = (C[0] + t * p[0], C[1] + t * p[1])
fig, ax = new(5.8, 5); ax.add_patch(Polygon([A, B, C, Dd], fc=FILL, ec='black', lw=1.5))
for X in (C, Dd): ax.plot(*zip(X, O), color=RED, lw=1.5)
for n, X, o in (('A', A, (-0.25, -0.15)), ('B', B, (0.25, -0.15)), ('C', C, (0.25, 0.2)), ('D', Dd, (-0.2, 0.25)), ('O', O, (0, -0.3))): note(ax, X[0] + o[0], X[1] + o[1], n, 13)
note(ax, 0.42, 0.25, '88°', 11, BLUE); note(ax, 5.5, 0.25, '81°', 11, BLUE); note(ax, O[0], O[1] + 0.62, '84.5°', 11, RED); note(ax, 3, -0.8, '∠DOC = (88° + 81°)/2 = 84.5°', 12.5); save(fig, ax, f'{D}/Q45_sol.png')
path(f'{D}/Q72_sol.png', [(0, 0), (-64, 0), (-64, -63), (3, -63), (3, 15), (0, 15)], ['64 km', '63 km', '67 km', '78 km', '3 km'], sides=[1, 1, -1, -1, -1], soff=(-5, -5), eoff=(-6, 0), back='15 km south', boff=(-3, 0, 'right'))
path(f'{D}/Q73_sol.png', [(0, 0), (0, -8), (10, -8), (10, -5), (15, -5), (15, -12), (0, -12)], ['8 km', '10 km', '3 km', '5 km', '7 km', '15 km'], start='M', end='Y', rev=True, back='12 km south', sides=[1, 1, 1, 1, 1, -1], soff=(-0.9, 0.3), eoff=(-1, -0.3), bshift=(-0.7, 0), boff=(-1.1, 0, 'right'))
