# Solution figures of Set 14: Q26 Q28 Q37 Q68 Q76.  python3 set14/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
# Q26 - cuboid
fig, ax = new(5.8, 4); l, h, d = 4.4, 1.2, 0.9
front = [(0, 0), (l, 0), (l, h), (0, h)]; top = [(0, h), (l, h), (l + d, h + d), (d, h + d)]; side = [(l, 0), (l + d, d), (l + d, h + d), (l, h)]
for p, c in ((front, FILL), (top, '#eef4fc'), (side, '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
note(ax, l / 2, -0.3, '49 m', 12, BLUE); note(ax, -0.45, h / 2, '2 m', 12, BLUE); note(ax, l + d / 2 + 0.55, d / 2 - 0.05, '11 m', 12, BLUE)
note(ax, l / 2 + 0.3, -1.0, 'V = 2 × 11 × 49 = 1078 m³', 12.5); save(fig, ax, f'{D}/Q26_sol.png')
# Q28 - sphere
fig, ax = new(5, 4); sphere(ax, 1.6, 1.6, 1.4, 'r = 21 cm')
note(ax, 1.6, -0.3, 'V/S = (4/3 πr³)/(4πr²) = r/3 = 7', 12); note(ax, 1.6, -0.75, 'S = 4 × 22/7 × 21² = 5544 cm²', 12); save(fig, ax, f'{D}/Q28_sol.png')
# Q37 - point inside a rectangle
def rect(out, W, Ht, P, l, t1, t2):
    fig, ax = new(6, 4.4); ax.add_patch(Rectangle((0, 0), W, Ht, fc=FILL, ec='black', lw=1.5)); C = dict(A=(0, 0), B=(W, 0), C=(W, Ht), D=(0, Ht))
    for n, (x, y) in C.items():
        ax.plot([P[0], x], [P[1], y], color='#c0392b' if n == 'D' else BLUE, lw=1.5); note(ax, x + (-0.25 if x == 0 else 0.25), y + (-0.2 if y == 0 else 0.2), n, 13)
        note(ax, (P[0] + x) / 2 + (0.35 if (x == 0) == (y == 0) else -0.35), (P[1] + y) / 2 - 0.18, l[n], 11.5, '#c0392b' if n == 'D' else BLUE)
    ax.plot(*P, 'ko'); note(ax, P[0], P[1] + 0.28, 'P', 13); note(ax, W / 2, -0.75, t1, 12.5); note(ax, W / 2, -1.2, t2, 12.5); note(ax, W / 2, -1.6, '(not to scale)', 10.5); save(fig, ax, out)
rect(f'{D}/Q37_sol.png', 5.2, 3.2, (4.3, 0.9), dict(A='46', B='16', C='88', D='PD'), 'PA² + PC² = PB² + PD²', '2116 + 7744 = 256 + PD²,  PD = 98 cm')
path(f'{D}/Q68_sol.png', [(0, 0), (0, -13), (-4, -13), (-4, 1), (5, 1), (5, 0)], ['13 km', '4 km', '14 km', '9 km', '1 km'], back='5 km west', sides=[-1, 1, 1, 1, -1], soff=(-1.1, -0.2), eoff=(1.1, -0.6), boff=(0, -1.4, 'center'), bshift=(0, -0.0))
path(f'{D}/Q76_sol.png', [(0, 0), (0, -44), (42, -44), (42, 7), (-14, 7), (-14, 0)], ['44 km', '42 km', '51 km', '56 km', '7 km'], back='14 km east', sides=[1, 1, 1, 1, 1], soff=(2.5, -2), eoff=(-3, -1), boff=(-7, -4, 'center'))
