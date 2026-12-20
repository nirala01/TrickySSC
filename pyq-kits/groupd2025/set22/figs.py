# Figures of Set 22: solution figures Q26 Q35 Q43.  python3 set22/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q26 - triangle PQR with D on QR (QR = 16, DR = 4, PR = 8)
fig, ax = new(6.4, 4)
Q, R, Dd = (0, 0), (16, 0), (12, 0); P = (16 - 8 * math.cos(math.radians(65)), 8 * math.sin(math.radians(65)))
ax.add_patch(Polygon([P, Dd, R], fc='#f8e3c0', ec='none')); ax.add_patch(Polygon([P, Q, R], fc='none', ec='black', lw=1.6)); ax.plot([P[0], Dd[0]], [P[1], 0], color='#c0392b', lw=1.5)
def angle(c, a, b, r):   # arc at c between the directions of a and b
    u, v = sorted((math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])) % 360 for p in (a, b)))
    ax.add_patch(Wedge(c, r, u, v, fc='#9cc3ea', ec=BLUE, lw=1))
angle(P, Q, R, 1.0); angle(Dd, P, R, 1.0)
for p, t, o in ((P, 'P', (0, 0.7)), (Q, 'Q', (-0.6, -0.3)), (R, 'R', (0.6, -0.3)), (Dd, 'D', (0, -0.6))): note(ax, p[0] + o[0], p[1] + o[1], t, 14)
note(ax, 6, -0.6, '12 cm', 12); note(ax, 14.2, -0.6, '4 cm', 12); note(ax, 16.1, 4, 'PR = ?', 12, '#c0392b')
note(ax, 8, -2.1, r'$PR^2=DR\times QR=4\times16=64$,  PR = 8 cm', 13)
save(fig, ax, f'{D}/Q26_sol.png')

# Q35 - playground 30 x 10 with a 2 m track outside
fig, ax = new(6.4, 3.6)
ax.add_patch(Rectangle((-2, -2), 34, 14, fc='#f3d9a8', ec='black', lw=1.4)); ax.add_patch(Rectangle((0, 0), 30, 10, fc='#d7ecc8', ec='black', lw=1.4))
note(ax, 15, 5, 'playground', 13); note(ax, 15, 8.9, 'l', 13, BLUE); note(ax, 28.9, 5, 'b', 13, BLUE); note(ax, 15, 11, 'track 2 m wide, area 176 m²', 11)
dim(ax, 30, 3, 32, 3, ''); note(ax, 34.3, 3, '2 m', 11, BLUE)
note(ax, 15, -4.2, r'$4(l+b+4)=176$,  $l+b=40$,  perimeter = 80 m', 13)
save(fig, ax, f'{D}/Q35_sol.png')

# Q43 - one cone into 8 cones
fig, ax = new(6.6, 4)
cone(ax, 0, 2.1, 2.4, 'R', '', 'H'); arrow(ax, 2.8, 1, 4, 1)
for i in range(4): cone(ax, 5.2 + i * 1.7, 0.7, 2.7, '', '')
note(ax, 5.55, -0.45, 'R/3', 11, BLUE); ax.plot([5.2, 5.2], [0, 2.7], color=BLUE, lw=1, ls='--'); note(ax, 4.75, 1.9, 'h', 12, BLUE); note(ax, 11.6, 1, '. . .', 16); note(ax, 7.8, 3.2, '8 equal cones', 12, BLUE)
note(ax, 5, -1.5, r'$R^2H=8\times\dfrac{R^2}{9}\times h$,  $h=\dfrac{9H}{8}$', 14)
save(fig, ax, f'{D}/Q43_sol.png')
