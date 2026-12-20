# Figures of Set 20 (redrawn): Q43 pie chart (question); solution figures Q27 Q44 Q48 Q61 Q72.  python3 set20/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q43 - pie chart in degrees
N, V, C = ['Accounts Department', 'Production Department', 'HR Department', 'IT Department', 'Marketing Department'], [50.4, 136.8, 36, 57.6, 79.2], ['#5b8fd0', '#e08a86', '#a9c96b', '#a08cc0', '#5fb9cf']
fig, ax = plt.subplots(figsize=(6.8, 4))
w, _ = ax.pie(V, colors=C, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
for wd, k in zip(w, V):
    a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.7 * math.cos(a), 0.7 * math.sin(a), f'{k}°', ha='center', va='center', fontsize=12)
ax.legend(w, N, loc='center left', bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=11.5)
fig.savefig(f'{D}/Q43_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q27 - similar 30-60-90 triangles, AB : DE = 2 : 3
fig, ax = new(6.8, 4)
def tri(x0, h, names, side):   # right angle at the bottom left, 30 degrees at the bottom right
    b = h / 2; a = h * math.sqrt(3) / 2
    ax.add_patch(Polygon([(x0, 0), (x0 + a, 0), (x0, b)], fc=FILL, ec='black', lw=1.5)); ax.add_patch(Rectangle((x0, 0), 0.14, 0.14, fc='none', ec=BLUE))
    note(ax, x0 + a + 0.16, -0.12, names[0], 13); note(ax, x0 - 0.14, b + 0.14, names[1], 13); note(ax, x0 - 0.16, -0.14, names[2], 13)
    note(ax, x0 + a - 0.55, 0.12, '30°', 10, BLUE); note(ax, x0 + 0.17, b - 0.36, '60°', 10, BLUE); note(ax, x0 + a / 2 + 0.14, b / 2 + 0.2, side, 13, '#c0392b')
tri(0, 2, 'ABC', '2'); tri(2.6, 3, 'DEF', '3')
note(ax, 2.5, -0.6, r'areas $=2^2:3^2=4:9$', 14)
save(fig, ax, f'{D}/Q27_sol.png')

# Q44 - cuboid 2 x 4 x 6
fig, ax = new(5.6, 4)
w, h, dx, dy = 6, 2, 2, 1.4
for p, c in (([(0, 0), (w, 0), (w, h), (0, h)], FILL), ([(0, h), (w, h), (w + dx, h + dy), (dx, h + dy)], '#eef4fc'), ([(w, 0), (w + dx, dy), (w + dx, h + dy), (w, h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.4))
ax.plot([0, w + dx], [0, h + dy], color='#c0392b', lw=1.6, ls='--'); note(ax, 4.6, 1.15, r'$\sqrt{56}$', 13, '#c0392b')
note(ax, 3, -0.4, '3x = 6', 12, BLUE); note(ax, -0.95, 1, 'x = 2', 12, BLUE); note(ax, w + dx / 2 + 0.95, 0.35, '2x = 4', 12, BLUE)
note(ax, 3.6, -1.2, r'$14x^2=56$, $x=2$;  volume $=2\times4\times6=48$', 13)
save(fig, ax, f'{D}/Q44_sol.png')

# Q48 - one sphere into 64
fig, ax = new(6.6, 3.8)
sphere(ax, 0, 0, 2, '8 cm'); arrow(ax, 2.5, 0, 3.7, 0)
for i in range(4): ax.add_patch(Circle((4.8 + i * 1.3, 0), 0.5, fc=FILL, ec='black', lw=1.3))
note(ax, 6.75, 1.0, '64 spheres, r = 2 cm', 13, BLUE); note(ax, 9.75, 0, '. . .', 16)
note(ax, 4.4, -2.8, r'$r=\dfrac{8}{\sqrt[3]{64}}=2$ cm,  surface $=4\pi\times2^2=16\pi$ cm$^2$', 13)
save(fig, ax, f'{D}/Q48_sol.png')

# Q61, Q72 - paths
path(f'{D}/Q61_sol.png', [(0, 0), (0, 34), (44, 34), (44, -12), (-7, -12), (-7, 0)], ['34 km', '44 km', '46 km', '51 km', '12 km'], back='7 km', sides=[-1, 1, 1, -1, 1], soff=(4, 0), eoff=(-4, 1), boff=(0, 2.6, 'center'))
path(f'{D}/Q72_sol.png', [(0, 0), (-4, 0), (-4, 6), (-14, 6), (-14, 0)], ['4 m', '6 m', '10 m', '6 m'], start='Hotel', end='House', back='14 m', sides=[-1, -1, -1, -1], soff=(1.5, 0.7), eoff=(-1.9, -0.6), boff=(-2, -0.8, 'center'))
