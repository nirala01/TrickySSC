# Figures of Set 06 (redrawn): Q25 wire joint and Q50 pie chart (questions); solution figures Q27 Q31 Q42 Q44 Q45.  python3 set06/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q25 - wire joint
fig, ax = new(3, 1.8)
ax.plot([-1, 1], [0, 0], 'k', lw=3.5, solid_capstyle='butt'); ax.plot([0, 0], [0, 0.95], 'k', lw=3.5, solid_capstyle='butt'); ax.add_patch(Circle((0, 0), 0.19, fc='black', ec='black'))
save(fig, ax, f'{D}/Q25_stem.png')

pie(f'{D}/Q50_stem.png', [('Salaries', 35), ('Marketing', 25), ('Research', 20), ('Transport', 10), ('Miscellaneous', 10)],
    "Percentage wise company's expenditure of its annual budget")

# Q27 - tree, 45 degrees
fig, ax = new(4, 3.6)
ax.plot([-0.4, 3.4], [0, 0], 'k', lw=1.2); ax.plot([3, 3], [0, 3], color='#7b4a1e', lw=5); ax.add_patch(Circle((3, 3), 0.28, fc='#8bc34a', ec='#33691e'))
ax.plot([0, 3], [0, 3], color=BLUE, lw=1.3); ax.add_patch(Wedge((0, 0), 0.55, 0, 45, fc='#ffd966', ec='black'))
note(ax, 0.85, 0.3, '45°', 12); note(ax, 1.5, -0.25, '20 m', 11, BLUE); note(ax, 3.45, 1.5, 'h', 12, BLUE)
note(ax, 1.5, -0.75, r'$\tan45^\circ=\frac{h}{20}=1\Rightarrow h=20$ m', 12)
save(fig, ax, f'{D}/Q27_sol.png')

# Q31 - tower with 60 and 30 degrees, 20 m apart (feet at 10 m and 30 m)
fig, ax = new(6, 3.8)
tower(ax, 17.32, 10, 30, 0.15, '60°', '30°', r'$h=10\sqrt{3}$ m', '20 m')
save(fig, ax, f'{D}/Q31_sol.png')

# Q42 - tangent from an external point: 5, 12, 13
fig, ax = new(5, 4)
a = math.acos(12 / 13); T = (1.2 * math.cos(a), 1.2 * math.sin(a)); P = (1.3 * 1, 0)
k = 1.6; T = (T[0] * k, T[1] * k); P = (P[0] * k, 0)
ax.add_patch(Circle((0, 0), 1.2 * k, fc=FILL, ec='black', lw=1.3))
ax.plot([0, T[0]], [0, T[1]], color=BLUE, lw=1.5); ax.plot([0, P[0]], [0, 0], 'k--', lw=1.1)
d = (T[0] - P[0], T[1] - P[1]); ax.plot([P[0] - 0.15 * d[0], T[0] + 1.4 * d[0]], [P[1] - 0.15 * d[1], T[1] + 1.4 * d[1]], color='#c0392b', lw=1.5)
for q, t, o in (((0, 0), 'O', (-0.15, -0.15)), (T, 'T', (0.2, 0.12)), (P, 'P', (0.22, -0.05))): ax.plot(*q, 'ko', ms=4); note(ax, q[0] + o[0], q[1] + o[1], t, 12)
note(ax, 0.8, 0.58, '12 cm', 11, BLUE); note(ax, 1.0, -0.18, '13 cm', 11); note(ax, 2.55, 0.45, '5 cm', 11, '#c0392b')
note(ax, 0.3, -2.3, r'$PT=\sqrt{13^2-12^2}=5$ cm', 12)
save(fig, ax, f'{D}/Q42_sol.png')

# Q44 - sphere three-fourths full (by volume the level is at about 0.35 r above the centre)
fig, ax = new(4.2, 4.2)
y = 0.347; th = math.degrees(math.asin(y))
pts = [(1.5 * math.cos(math.radians(t)), 1.5 * math.sin(math.radians(t))) for t in [th - i * (180 + 2 * th) / 80 for i in range(81)]]
ax.add_patch(Polygon(pts, fc='#9cc3ea', ec='none')); ax.add_patch(Circle((0, 0), 1.5, fc='none', ec='black', lw=1.4))
ax.plot([0, 1.5], [0, 0], color=BLUE, lw=1.4); note(ax, 0.75, -0.18, '2 m', 11, BLUE)
note(ax, 0, -1.85, r'$\frac{3}{4}\times\frac{4}{3}\pi r^3=\pi r^3=3.14\times8=25.12$ m$^3$', 12)
save(fig, ax, f'{D}/Q44_sol.png')

# Q45 - cylinder poured into a cuboid
fig, ax = new(6.6, 3.8)
cylinder(ax, 0, 0, 0.75, 2.2, '3.5 m', '10 m')
arrow(ax, 1.9, 1.2, 2.8, 1.2, 'pour')
x, w, h, s = 4.0, 1.7, 2.4, 0.5
for p, c in (([(x, 0), (x + w, 0), (x + w, h), (x, h)], '#9cc3ea'), ([(x, h), (x + w, h), (x + w + s, h + s), (x + s, h + s)], '#cfe3f7'), ([(x + w, 0), (x + w + s, s), (x + w + s, h + s), (x + w, h)], '#7fb0df')):
    ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
note(ax, x + w / 2, -0.25, '7 m', 11, BLUE); note(ax, x + w + s / 2 + 0.35, 0.05, '5 m', 11, BLUE); note(ax, x - 0.2, h / 2, 'h', 12, BLUE)
note(ax, 2.7, -0.8, r'$\frac{22}{7}\times3.5^2\times10=7\times5\times h\Rightarrow h=11$ m', 12)
save(fig, ax, f'{D}/Q45_sol.png')
