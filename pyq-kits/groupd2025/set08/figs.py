# Figures of Set 08 (redrawn): Q50 line graph (question); solution figures Q39 Q42 Q47 Q61 Q62 Q63.  python3 set08/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
import matplotlib.pyplot as plt
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q50 - temperature line graph (values as printed)
fig, ax = plt.subplots(figsize=(6.6, 3.8))
d = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']; v = [28, 30, 32, 31, 29]
ax.plot(d, v, color='#5b9bd5', lw=3, marker='o')
for i, y in enumerate(v): ax.annotate(str(y), (i, y), (0, 9), textcoords='offset points', ha='center', fontsize=12)
ax.set_ylim(26, 33); ax.set_yticks(range(26, 34)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True)
ax.set_title('Temperature during week', fontsize=14, fontweight='bold'); ax.set_ylabel('Temperature (°C)', fontsize=10)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q39 - regular 15-gon with the 12 diagonals of one corner
fig, ax = new(4.8, 4.8)
P = [(2 * math.cos(math.radians(90 + 24 * i)), 2 * math.sin(math.radians(90 + 24 * i))) for i in range(15)]
ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.4))
for q in P[2:14]: ax.plot([P[0][0], q[0]], [P[0][1], q[1]], color=BLUE, lw=0.9)
ax.plot(*P[0], 'o', color='#c0392b'); note(ax, 0, 2.25, '12 diagonals from one corner', 11, BLUE)
note(ax, 0, -2.45, r'$n-2=2340\div180=13,\ n=15;\ \ \frac{15\times12}{2}=90$', 12)
save(fig, ax, f'{D}/Q39_sol.png')

# Q42 - sphere
fig, ax = new(4, 4)
sphere(ax, 0, 0, 1.6, 'r'); note(ax, 0, -2.0, r'$4\pi r^2=\frac{4}{3}\pi r^3\Rightarrow r=3$ units', 12)
save(fig, ax, f'{D}/Q42_sol.png')

# Q47 - closed cylinder, h = 2r
fig, ax = new(4.4, 4.4)
cylinder(ax, 0, 0, 1.2, 2.4, 'r = 7 cm', 'h = 2r\n= 14 cm')
note(ax, 0.8, -0.8, r'$6\pi r^2=924\Rightarrow r=7$ cm;  $V=154\times14=2156$ cm$^3$', 12)
save(fig, ax, f'{D}/Q47_sol.png')

# Q61: the last leg lies on the first one, so it is drawn a little to the left
path(f'{D}/Q61_sol.png', [(0, 0), (0, -15), (8, -15), (8, -20), (-1.5, -20), (-1.5, -7)], ['15 km', '8 km', '5 km', '8 km', '13 km'], start='B', end='P', back='7 km (go North)',
     sides=[1, 0.6, 1, -0.6, 1], soff=(1.3, 0.3), eoff=(-1.4, 0), boff=(-0.6, 0, 'right'))
path(f'{D}/Q62_sol.png', [(0, 0), (0, -15), (9, -15), (9, 27), (-2, 27), (-2, 10), (-12, 10), (-12, 0)], ['15 km', '9 km', '42 km', '11 km', '17 km', '10 km', '10 km'], start='A', end='P', back='12 km (go East)',
     sides=[1, -0.6, -1, -0.6, 1, -0.6, -1], soff=(2.2, 1.5), eoff=(-2.6, 0), boff=(0, -2.4, 'center'))
path(f'{D}/Q63_sol.png', [(0, 0), (0, 53), (-65, 53), (-65, -15), (2, -15), (2, 0)], ['53 km', '65 km', '68 km', '67 km', '15 km'], start='A', end='P', back='2 km (go West)',
     sides=[-1, -0.6, -1, -0.6, -1], soff=(-6, 2), eoff=(8, 2), boff=(-9, -5, 'right'))
