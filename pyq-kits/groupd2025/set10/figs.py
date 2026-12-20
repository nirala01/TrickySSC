# Solution figures of Set 10: Q30 Q43 Q44 Q50 Q64.  python3 set10/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q30 - direct common tangent, radii 11 and 5, centres 10 cm apart
fig, ax = new(5.2, 4.8)
R, r, d = 11, 5, 10
c = (R - r) / d; s = math.sqrt(1 - c * c)
ax.add_patch(Circle((0, 0), R, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Circle((d, 0), r, fc='none', ec='black', lw=1.3))
P, Q = (R * c, R * s), (d + r * c, r * s)
ax.plot([P[0], Q[0]], [P[1], Q[1]], color='#c0392b', lw=2.2)
ax.plot([0, P[0]], [0, P[1]], color=BLUE, lw=1.2); ax.plot([d, Q[0]], [0, Q[1]], color=BLUE, lw=1.2); ax.plot([0, d], [0, 0], color=BLUE, lw=1.2, ls='--')
for x, y in ((0, 0), (d, 0), P, Q): ax.plot(x, y, 'o', color='black', ms=4)
note(ax, 1.9, 4.9, '11 cm', 11, BLUE); note(ax, 13.1, 1.6, '5 cm', 11, BLUE); note(ax, 5, -0.8, '10 cm', 11, BLUE); note(ax, 11.8, 7.2, '8 cm', 12, '#c0392b')
note(ax, 2.5, -12.6, r'$L=\sqrt{10^2-(11-5)^2}=\sqrt{64}=8$ cm', 13)
save(fig, ax, f'{D}/Q30_sol.png')

# Q43 - two cylinders of radius 5 cm
fig, ax = new(5.6, 4.4)
cylinder(ax, 0, 0, 1, 2, '5 cm', '10 cm'); cylinder(ax, 4.6, 0, 1, 3.606, '5 cm', '18.03 cm')
note(ax, 1, -0.65, '785 cm$^3$', 12); note(ax, 5.6, -0.65, '1415 cm$^3$', 12)
note(ax, 3, -1.35, r'$h=\dfrac{2200-785}{3.14\times25}=18.03$ cm', 13)
save(fig, ax, f'{D}/Q43_sol.png')

# Q44 - elevation 30 degrees from 90 m
fig, ax = new(5.2, 3.4)
h = 4.5 / math.sqrt(3)
ax.plot([0, 4.5, 4.5, 0], [0, 0, h, 0], 'k', lw=1.5); ax.add_patch(Rectangle((4.5, 0), 0.5, h, fc='#e8e8e8', ec='black', lw=1.3)); ax.add_patch(Rectangle((4.32, 0), 0.18, 0.18, fc='none', ec=BLUE, lw=1))
ax.add_patch(Wedge((0, 0), 0.8, 0, 30, fc=FILL, ec=BLUE)); note(ax, 1.15, 0.28, '30°', 12); note(ax, 2.25, -0.28, '90 m', 12, BLUE); note(ax, 5.75, h / 2, r'$30\sqrt{3}$ m', 12, BLUE)
save(fig, ax, f'{D}/Q44_sol.png')

# Q50 - cone
fig, ax = new(4.4, 4.6)
cone(ax, 0, 1.4, 2.8, '14 cm', '', '28 cm')
note(ax, 0, -1.0, r'$V=\frac{1}{3}\times\frac{22}{7}\times14^2\times28=\frac{17248}{3}$ cm$^3$', 13)
save(fig, ax, f'{D}/Q50_sol.png')

# Q64 - path
path(f'{D}/Q64_sol.png', [(0, 0), (23, 0), (23, -14), (-3, -14), (-3, 5), (0, 5)], ['23 km', '14 km', '26 km', '19 km', '3 km'], back='5 km', sides=[-1, 1, -1, 1, 1], soff=(-1.4, -1.6), eoff=(1.8, 1.4), boff=(0.8, 0, 'left'))
