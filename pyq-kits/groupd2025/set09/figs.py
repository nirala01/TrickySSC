# Figures of Set 09 (redrawn): Q47 pie chart (question); solution figures Q40 Q45 Q49.  python3 set09/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

pie(f'{D}/Q47_stem.png', [('Operations', 25), ('Sales', 20), ('HR', 10), ('Finance', 15), ('IT', 30)], 'Percentage distribution of employees', cols=['#8EA9DB', '#F4B183', '#A9D18E', '#FFD966', '#C9A0DC'])

# Q40 - isosceles triangle 25, 25, 14
fig, ax = new(4, 4.8)
ax.add_patch(Polygon([(-0.95, 0), (0.95, 0), (0, 3.2)], fc=FILL, ec='black', lw=1.4)); ax.plot([0, 0], [0, 3.2], color=BLUE, lw=1.2, ls='--')
ax.add_patch(Rectangle((0, 0), 0.16, 0.16, fc='none', ec=BLUE, lw=1))
for x, y, t in ((0, 3.4, 'U'), (-1.12, -0.12, 'V'), (1.12, -0.12, 'W')): note(ax, x, y, t, 13)
note(ax, -0.95, 1.7, '25 cm', 11); note(ax, 0.95, 1.7, '25 cm', 11); note(ax, 0.3, 1.0, '24', 11, BLUE); note(ax, -0.5, -0.22, '7 cm', 11, BLUE); note(ax, 0.5, -0.22, '7 cm', 11, BLUE)
note(ax, 0, -0.8, r'$h=\sqrt{25^2-7^2}=24$;  Area $=\frac{1}{2}\times14\times24=168$ cm$^2$', 12)
save(fig, ax, f'{D}/Q40_sol.png')

# Q45 - cone 8, 15, 17
fig, ax = new(4.6, 4.6)
cone(ax, 0, 1.5, 2.9, '8 cm', '17 cm', '15 cm')
note(ax, 0, -0.95, r'$\frac{22}{7}\times8\,(8+17)\times14=8800$', 13)
save(fig, ax, f'{D}/Q45_sol.png')

# Q49 - trapezium
fig, ax = new(5.4, 3.6)
ax.add_patch(Polygon([(0, 0), (4.5, 0), (4.35, 1.9), (0.2, 1.9)], fc=FILL, ec='black', lw=1.4)); ax.plot([1.2, 1.2], [0, 1.9], color=BLUE, lw=1.2, ls='--'); ax.add_patch(Rectangle((1.2, 0), 0.14, 0.14, fc='none', ec=BLUE, lw=1))
note(ax, 1.65, 0.95, '20 m', 11, BLUE); note(ax, 2.25, 2.12, r'$24\sqrt{3}$ m', 12, BLUE); note(ax, 2.25, -0.25, r'$26\sqrt{3}$ m', 12, BLUE)
note(ax, 2.25, -0.85, r'Area $=\frac{1}{2}\times50\sqrt{3}\times20=500\sqrt{3}=866$ m$^2$', 12)
save(fig, ax, f'{D}/Q49_sol.png')
