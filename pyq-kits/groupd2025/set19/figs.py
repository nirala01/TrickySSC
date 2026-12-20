# Figures of Set 19 (redrawn): Q49 bar graph (question); solution figures Q26 Q28 Q33 Q70 Q71.  python3 set19/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q49 - grouped bar graph
Y = ['2020', '2021', '2022', '2023', '2024', '2025']
V = {'Army': [10, 20, 25, 35, 35, 40], 'Airforce': [25, 30, 40, 60, 50, 30], 'Navy': [35, 10, 10, 15, 40, 50]}
fig, ax = plt.subplots(figsize=(7.6, 4.2))
for k, ((m, v), c) in enumerate(zip(V.items(), ('#4f81bd', '#c0504d', '#9bbb59'))):
    for r, n in zip(ax.bar([i + (k - 1) * 0.26 for i in range(6)], v, 0.24, color=c, label=m), v): ax.text(r.get_x() + r.get_width() / 2, n + 1, str(n), ha='center', fontsize=10)
ax.set_xticks(range(6)); ax.set_xticklabels(Y); ax.set_ylim(0, 70); ax.set_yticks(range(0, 71, 10)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True)
ax.set_title('Soldiers recruited (in thousands)', fontsize=13, fontweight='bold', pad=28); ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q49_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q26 - lamp post and shadow
fig, ax = new(6, 5)
ax.plot([0, 250], [0, 0], 'k', lw=1.3); ax.plot([0, 0], [0, 500], 'k', lw=3); ax.plot([180, 180], [0, 140], color='#2e8b57', lw=3); ax.plot([0, 250], [500, 0], color='#c0392b', lw=1.4); ax.plot(0, 500, 'o', color='#f1c40f', ms=12)
note(ax, -58, 250, 'H = 500', 12, BLUE); note(ax, 152, 70, '140', 12, '#2e8b57'); note(ax, 90, -24, '180 cm', 12); note(ax, 215, -24, '70 cm', 12)
note(ax, 110, -75, r'$\frac{H}{250}=\frac{140}{70}$, so $H=500$ cm', 14)
save(fig, ax, f'{D}/Q26_sol.png')

# Q28 - two cylinders
fig, ax = new(6, 4)
cylinder(ax, 0, 0, 1.2, 2.4, 'r', 'h'); arrow(ax, 2.8, 1.2, 3.8, 1.2); cylinder(ax, 6.0, 0, 1.26, 2.64, '1.05r', '1.1h')
note(ax, 4, -1.0, r'$1.05^2\times1.1=1.21275$, so +21.3%', 13)
save(fig, ax, f'{D}/Q28_sol.png')

# Q33 - triangle on the plane
fig, ax = plt.subplots(figsize=(4.6, 5))
P = [(3, 2), (11, 6), (7, 14)]
ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.5)); ax.set_xlim(0, 13); ax.set_ylim(0, 16); ax.set_aspect('equal'); ax.grid(color='#ddd', lw=0.6); ax.set_axisbelow(True)
for (x, y), t, o in zip(P, ('A(3, 2)', 'B(11, 6)', 'C(7, 14)'), ((0, -0.9), (0.4, -1.0), (0, 0.7))): ax.plot(x, y, 'o', color=BLUE); ax.text(x + o[0], y + o[1], t, ha='center', va='center', fontsize=12)
ax.text(7.6, 7.3, '40 sq. units', ha='center', fontsize=13)
fig.savefig(f'{D}/Q33_sol.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q70, Q71 - paths
path(f'{D}/Q70_sol.png', [(0, 0), (0, -18), (-12, -18), (-12, 7), (1, 7), (1, 0)], ['18 km', '12 km', '25 km', '13 km', '7 km'], back='1 km', sides=[-1, -1, 1, 1, 1], soff=(-1.3, 0.3), eoff=(2.2, 0.8), boff=(0, -1.6, 'left'))
path(f'{D}/Q71_sol.png', [(0, 0), (0, -4), (6, -4), (6, -12), (0, -12)], ['4 km', '6 km', '8 km', '6 km'], back='12 km', sides=[-1, 1, 1, -1], soff=(-0.8, 0.3), eoff=(-0.9, -0.3), boff=(-0.4, -2, 'right'))
