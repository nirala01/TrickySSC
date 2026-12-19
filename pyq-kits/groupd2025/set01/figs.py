# Figures of Set 01 (redrawn): Q47 pie chart (question) and solution figures Q38 Q41 Q45 Q50 Q74.  python3 set01/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q47 - pie chart as printed (clockwise from 12 o'clock)
pie(f'{D}/Q47_stem.png', [('B.Sc', 30), ('MBBS', 6), ('MBA', 26), ('Pharmacy', 13), ('B.Tech', 7), ('B.Ed', 18)], 'Total number of students = 6800')

# Q38 - cylinder melted into a sphere
fig, ax = new(7, 3.2)
cylinder(ax, 0, 0, 1.0, 3.0, 'r = 16 cm', 'h = 72 cm')
arrow(ax, 2.4, 1.5, 3.5, 1.5, 'melt &\nrecast')
sphere(ax, 5.0, 1.5, 1.35, 'R = 24 cm')
note(ax, 2.6, -0.55, r'$\pi r^2 h=\frac{4}{3}\pi R^3 \Rightarrow R^3=13824 \Rightarrow R=24$')
save(fig, ax, f'{D}/Q38_sol.png')

# Q41 - cube of side (2x - 5)
fig, ax = new(4.6, 3.6)
cube(ax, 0, 0, 2.2, 'a = 2x − 5')
note(ax, 1.5, -0.75, r'TSA $=6a^2=6(2x-5)^2=24x^2-120x+150$')
save(fig, ax, f'{D}/Q41_sol.png')

# Q45 - cube in a vessel, water rises
fig, ax = new(5.6, 4)
vessel(ax, 0, 0, 3.2, 3.2, water=1.9, rise=0.75, cube_side=1.5, base='25 cm × 25 cm', cube_lbl='20 cm', rise_lbl='h = 8000/625 = 12.8 cm')
save(fig, ax, f'{D}/Q45_sol.png')

# Q50 - sector of 30 degrees in a circle of radius 8
fig, ax = new(4.4, 4.2)
sector(ax, 0, 0, 2, 30, 'r = 8 cm', r'$\theta=30^\circ$', r'Area $=\frac{30}{360}\times 64\pi=\frac{16\pi}{3}$')
save(fig, ax, f'{D}/Q50_sol.png')

# Q74 - route of Rajesh
path(f'{D}/Q74_sol.png', [(0, 0), (51, 0), (51, -56), (-5, -56), (-5, 9), (0, 9)], ['51 km', '56 km', '56 km', '65 km', '5 km'],
     start='A', end='P', back='9 km (go South)', sides=[-1, 1, 1, 1, 1], soff=(3, -5), eoff=(3, 4))
