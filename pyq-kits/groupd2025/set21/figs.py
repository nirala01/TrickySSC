# Figures of Set 21 (redrawn): Q46 bar graph (question); solution figures Q37 Q38 Q42 Q59.  python3 set21/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q46 - income and expenditure
V = {'Income': [210, 190, 170, 150, 250], 'Expenditure': [260, 220, 180, 90, 280]}
fig, ax = plt.subplots(figsize=(7, 4.2))
for k, ((m, v), c) in enumerate(zip(V.items(), ('#d9534f', '#4caf50'))):
    for r, n in zip(ax.bar([i + (k - 0.5) * 0.3 for i in range(5)], v, 0.26, color=c, label=m), v): ax.text(r.get_x() + r.get_width() / 2, n + 4, str(n), ha='center', fontsize=10.5)
ax.set_xticks(range(5)); ax.set_xticklabels(list('ABCDE')); ax.set_xlabel('Company'); ax.set_ylim(0, 310); ax.set_yticks(range(0, 301, 50)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True)
ax.set_title('Income and Expenditure (in million ₹)', fontsize=13, fontweight='bold', pad=28); ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q37 - two spheres
fig, ax = new(6, 4)
sphere(ax, 0, 0, 1.2, ''); note(ax, 0.6, -0.5, '7 cm', 11, BLUE); sphere(ax, 5, 0, 2.4, '14 cm')
note(ax, 0, 1.6, 'weight 1', 12); note(ax, 5, 2.75, 'weight 8', 12)
note(ax, 2.6, -3.1, r'$4\times\frac{22}{7}\times(14^2-7^2)=1848$ cm$^2$', 14)
save(fig, ax, f'{D}/Q37_sol.png')

# Q38 - trapezium with the diagonal AC
fig, ax = new(6, 4)
A, B, Cc, Dd = (0, 0), (16, 0), (11, 7), (3, 7)
ax.add_patch(Polygon([A, B, Cc], fc=FILL, ec='none')); ax.add_patch(Polygon([A, Cc, Dd], fc='#f8e3c0', ec='none')); ax.add_patch(Polygon([A, B, Cc, Dd], fc='none', ec='black', lw=1.6)); ax.plot([0, 11], [0, 7], color='#c0392b', lw=1.5)
ax.plot([11, 11], [0, 7], color=BLUE, lw=1.1, ls='--'); note(ax, 11.6, 3, 'h', 13, BLUE)
for p, t, o in ((A, 'A', (-0.7, -0.3)), (B, 'B', (0.7, -0.3)), (Cc, 'C', (0.4, 0.8)), (Dd, 'D', (-0.4, 0.8))): note(ax, p[0] + o[0], p[1] + o[1], t, 14)
note(ax, 8, -0.8, '16 cm', 12); note(ax, 7, 7.7, '8 cm', 12); note(ax, 8, -2.3, 'Same height h:  areas = 16 : 8 = 2 : 1', 13)
save(fig, ax, f'{D}/Q38_sol.png')

# Q42 - two cylinders
fig, ax = new(6, 4)
cylinder(ax, 0, 0, 1.3, 1.3, 'r', 'h'); arrow(ax, 3.0, 0.7, 4.0, 0.7); cylinder(ax, 6.4, 0, 1.56, 1.43, '1.2r', '1.1h')
note(ax, 4.4, -1.1, r'$1.2^2\times1.1=1.584$, so +58.4%', 13)
save(fig, ax, f'{D}/Q42_sol.png')

# Q59 - path
path(f'{D}/Q59_sol.png', [(0, 0), (0, -23), (15, -23), (15, 6), (-4, 6), (-4, 0)], ['23 km', '15 km', '29 km', '19 km', '6 km'], back='4 km', sides=[1, -1, -1, -1, 1], soff=(1.6, 0.4), eoff=(-1.7, -0.6), boff=(0, -1.6, 'center'))
