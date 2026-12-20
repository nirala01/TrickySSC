# Figures of Set 15 (redrawn): Q48 pie chart (question); solution figures Q46 Q47 Q50 Q63.  python3 set15/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q48 - pie chart
pie(f'{D}/Q48_stem.png', [('Food', 30), ('Rent', 25), ('Education', 20), ('Savings', 15), ('Others', 10)], 'Monthly Budget')

# Q46 - perpendicular from X on the diameter AB: BY = 5, XY = 7, AY = 9.8
fig, ax = new(5, 5)
R = 7.4; y = R - 5
ax.add_patch(Circle((0, 0), R, fc='#f5f9ff', ec='black', lw=1.5)); X = (y, 7)
ax.plot([-R, R], [0, 0], 'k', lw=1.4); ax.plot([y, y], [0, 7], color='#c0392b', lw=1.5); ax.plot([-R, y, R], [0, 7, 0], color=BLUE, lw=1.2, ls='--'); ax.plot(0, 0, 'ko', ms=4)
ax.add_patch(Rectangle((y, 0), 0.6, 0.6, fc='none', ec='#c0392b'))
for p, q, t in ((-R - 0.8, 0, 'A'), (R + 0.8, 0, 'B'), (0, -0.9, 'O'), (y, 7.9, 'X'), (y, -0.9, 'Y')): note(ax, p, q, t, 14)
note(ax, y - 0.9, 3, '7', 13, '#c0392b'); note(ax, (y + R) / 2, -0.9, '5', 13, BLUE); note(ax, -3.7, 0.7, '49/5', 13, BLUE)
note(ax, 0, -8.8, r'$XY^2=AY\times BY\Rightarrow AY=\frac{49}{5}$;  $AB=\frac{74}{5}$ cm', 12)
save(fig, ax, f'{D}/Q46_sol.png')

# Q47 - cylinder r 7, h 10
fig, ax = new(4.4, 4.4)
cylinder(ax, 0, 0, 1.4, 2, '7 cm', '10 cm')
note(ax, 1.3, -0.95, r'$2\pi r^2=748-440=308\Rightarrow r=7$ cm', 12); note(ax, 1.3, -1.5, r'$2\pi rh=440\Rightarrow h=10$ cm', 12)
save(fig, ax, f'{D}/Q47_sol.png')

# Q50 - conical glass and conical stone
fig, ax = new(6, 4.4)
for x, r, h, c, rl, hl, t in ((0, 1.5, 3.5, '#cfe3f7', '6 cm', '14 cm', r'528 cm$^3$'), (4.2, 0.75, 1.75, '#f3c98b', '3 cm', '7 cm', r'66 cm$^3$')):
    s = 1 if x == 0 else -1; b = 3.5 if x == 0 else 0; tip = 0 if x == 0 else 1.75
    ax.add_patch(Polygon([(x - r, b), (x + r, b), (x, tip)], fc=c, ec='none')); ax.add_patch(Ellipse((x, b), 2 * r, 0.5 * r, fc=c, ec='black', lw=1.3)); ax.plot([x - r, x, x + r], [b, tip, b], 'k', lw=1.4)
    ax.plot([x, x + r], [b, b], color=BLUE, lw=1.2); note(ax, x + r / 2, b + (0.16 if s > 0 else -0.36), rl, 11, BLUE)
    ax.plot([x, x], [b, tip], color=BLUE, lw=1, ls='--'); note(ax, x + (0.42 if s > 0 else -0.6), b + (tip - b) * 0.55, hl, 10, BLUE); note(ax, x, -0.75, t, 13)
note(ax, 0, 4.2, 'Glass', 12); note(ax, 4.2, 2.1, 'Stone', 12); note(ax, 2.1, -1.45, r'$528-66=462$ cm$^3$ = 0.462 litres', 13)
save(fig, ax, f'{D}/Q50_sol.png')

# Q63 - path
path(f'{D}/Q63_sol.png', [(0, 0), (0, 13), (6, 13), (6, -2), (-2, -2), (-2, 0)], ['13 km', '6 km', '15 km', '8 km', '2 km'], back='2 km', sides=[-1, 1, 1, 1, 1], soff=(1, 0.1), eoff=(-0.7, 0.7), boff=(0, 0.7, 'center'))
