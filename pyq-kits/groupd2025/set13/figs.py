# Figures of Set 13 (redrawn): Q50 bar graph (question); solution figures Q35 Q41 Q48 Q62.  python3 set13/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q50 - bar graph
M, V = ['January', 'February', 'March', 'April', 'May'], [120, 150, 180, 210, 240]
fig, ax = plt.subplots(figsize=(6.8, 3.9))
for r, v in zip(ax.bar(M, V, color='#A9C4E9', edgecolor='#156082', width=0.5), V): ax.text(r.get_x() + r.get_width() / 2, v + 5, str(v), ha='center', fontsize=11)
ax.set_ylim(0, 300); ax.set_yticks(range(0, 301, 50)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True); ax.set_title('Books Sold', fontsize=13, fontweight='bold')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q35 - three cubes into one, then two cuboids
fig, ax = new(8.4, 3.6)
for x, a, t in ((0, 0.9, '3 cm'), (1.9, 1.2, '4 cm'), (4.2, 1.5, '5 cm')): cube(ax, x, 0, a, t)
arrow(ax, 6.7, 0.9, 7.5, 0.9); cube(ax, 8.0, 0, 1.8, '6 cm')
ax.plot([8.9, 8.9, 9.71], [0, 1.8, 2.61], color='#c0392b', lw=1.8, ls='--')
note(ax, 3.2, -1.1, r'$6(9+16+25)=300$ cm$^2$', 12); note(ax, 9.2, -1.1, r'$6\times36+2\times36=288$ cm$^2$', 12); note(ax, 6.2, -1.8, '300 : 288 = 25 : 24', 13)
save(fig, ax, f'{D}/Q35_sol.png')

# Q41 - cuboid 8 x 8 x 32
fig, ax = new(4.4, 5)
w, h, d = 1.1, 3.6, 0.45
for p, c in (([(0, 0), (w, 0), (w, h), (0, h)], FILL), ([(0, h), (w, h), (w + d, h + d), (d, h + d)], '#eef4fc'), ([(w, 0), (w + d, d), (w + d, h + d), (w, h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
dim(ax, 0, -0.22, w, -0.22, '8 cm', off=(0, -0.25)); dim(ax, -0.22, 0, -0.22, h, '32 cm', off=(-0.55, 0)); note(ax, w + d + 0.25, 0.1, '8 cm', 11, BLUE)
note(ax, 0.8, -1.05, r'$l^2=2048\div32=64\Rightarrow l=8$ cm', 12); note(ax, 0.8, -1.55, r'$2(64+256+256)=1152$ cm$^2$', 12)
save(fig, ax, f'{D}/Q41_sol.png')

# Q48 - parallel lines AA' and BB', transversal CC' (C at the top). Angle CDA' = angle CEB' = 53
fig, ax = new(5.6, 4.6)
k = 1 / math.tan(math.radians(53))
def arr(p, q): ax.add_patch(FancyArrowPatch(p, q, arrowstyle='<|-|>', mutation_scale=14, lw=1.8, color='black', shrinkA=0, shrinkB=0))
arr((-2.4, 1.8), (3.8, 1.8)); arr((-2.4, 0), (3.8, 0)); arr((-1.5 * k, -1.5), (3.3 * k, 3.3))
for x, y, t in ((-2.65, 1.8, 'A'), (4.1, 1.8, "A'"), (-2.65, 0, 'B'), (4.1, 0, "B'"), (3.3 * k + 0.25, 3.3, 'C'), (-1.5 * k - 0.25, -1.55, "C'"), (1.8 * k - 0.25, 2.08, 'D'), (-0.22, 0.28, 'E')): note(ax, x, y, t, 14)
ax.add_patch(Wedge((1.8 * k, 1.8), 0.5, 0, 53, fc=FILL, ec=BLUE)); note(ax, 1.8 * k + 1.2, 2.12, '(7x − 3)°', 12, BLUE)
ax.add_patch(Wedge((0, 0), 0.45, 0, 53, fc=FILL, ec=BLUE)); note(ax, 0.85, 0.3, '53°', 12, BLUE)
ax.add_patch(Wedge((0, 0), 0.38, 233, 360, fc='#fbe3d6', ec='#c0392b')); note(ax, 0.75, -0.45, '127°', 12, '#c0392b')
note(ax, 0.8, -2.1, '7x − 3 = 180 − 127 = 53  ⇒  x = 8', 13)
save(fig, ax, f'{D}/Q48_sol.png')

# Q62 - path
path(f'{D}/Q62_sol.png', [(0, 0), (0, -17), (-12, -17), (-12, 7), (7, 7), (7, 0)], ['17 km', '12 km', '24 km', '19 km', '7 km'], back='7 km', sides=[1, 1, 1, 1, 1], soff=(-1.6, 0.4), eoff=(1.6, -0.3), boff=(0, -1.3, 'center'))
