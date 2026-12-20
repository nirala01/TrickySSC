# Figures of Set 41: Q44 bar graph (question, redrawn); solution figures Q34 Q43 Q45 Q72.  python3 set41/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q44 - grouped bars
fig, ax = plt.subplots(figsize=(8.4, 4.6)); Y = range(1991, 1997)
for k, (n, v, c) in enumerate((('A', [50, 40, 55, 45, 60, 50], '#5b9bd5'), ('B', [55, 60, 50, 55, 50, 55], '#ed7d31'), ('C', [45, 50, 60, 60, 45, 40], '#a5a5a5'))):
    ax.bar([i + (k - 1) * 0.27 for i in range(6)], v, 0.25, color=c, label=n)
    for i, y in enumerate(v): ax.text(i + (k - 1) * 0.27, y + 0.8, str(y), ha='center', fontsize=10)
ax.set_xticks(range(6)); ax.set_xticklabels([str(y) for y in Y]); ax.set_ylim(0, 72); ax.set_yticks(range(0, 71, 10)); ax.set_title('Production of scooters by three companies in a year (in 1000s)', fontsize=12.5, fontweight='bold'); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.09), ncol=3, frameon=False); fig.savefig(f'{D}/Q44_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q34 - rhombus
fig, ax = new(5.6, 4.6); ax.add_patch(Polygon([(-4, 0), (0, 3), (4, 0), (0, -3)], fc=FILL, ec='black', lw=1.5)); ax.plot([-4, 4], [0, 0], color=BLUE, lw=1.2); ax.plot([0, 0], [-3, 3], color=BLUE, lw=1.2); ax.plot([0.3, 0.3, 0], [0, 0.3, 0.3], 'k', lw=0.9)
note(ax, 1.7, -0.35, '20', 12, BLUE); note(ax, -0.4, 1.2, '15', 12, BLUE); note(ax, 2.45, 1.85, '25 cm', 12.5, '#c0392b'); note(ax, 0, -3.7, 'Area = ½ × 30 × 40 = 600 cm²;  Perimeter = 4 × 25 = 100 cm', 12); save(fig, ax, f'{D}/Q34_sol.png')
# Q43 - water in two tanks
fig, ax = new(6.6, 4.2); cylinder(ax, 0, 0, 0.7, 3, '', '20 cm'); note(ax, 0.7, -0.6, 'r = 7 cm', 12, BLUE); arrow(ax, 1.8, 1.4, 3.0, 1.4); cylinder(ax, 5.2, 0, 1.4, 0.75, '', 'h'); note(ax, 6.6, -0.75, 'r = 14 cm', 12, BLUE)
note(ax, 3.6, -1.4, '7² × 20 = 14² × h,  so  h = 5 cm', 13); save(fig, ax, f'{D}/Q43_sol.png')
# Q45 - congruent triangles
fig, ax = new(6.8, 3.6); h = 2.2; bx = h / math.tan(math.radians(43)); L = bx + h / math.tan(math.radians(68))
for x0, (p, q, s) in ((0, 'XYZ'), (5.0, 'FDE')):
    ax.add_patch(Polygon([(x0, 0), (x0 + L, 0), (x0 + bx, h)], fc=FILL, ec='black', lw=1.5)); ax.plot([x0, x0 + L], [0, 0], color='#c0392b', lw=2.4)
    note(ax, x0 - 0.25, -0.1, p, 13); note(ax, x0 + L + 0.25, -0.1, q, 13); note(ax, x0 + bx, h + 0.3, s, 13); note(ax, x0 + L / 2, -0.35, '23 cm', 12, '#c0392b'); note(ax, x0 + 0.75, 0.25, '43°', 11, BLUE); note(ax, x0 + L - 0.45, 0.25, '68°', 11, BLUE); note(ax, x0 + bx - 0.05, h - 0.5, '69°', 11, BLUE)
note(ax, 4.1, -1.1, 'X ↔ F,  Y ↔ D,  Z ↔ E :  DF = 23 cm,  ∠E = 69°', 13); save(fig, ax, f'{D}/Q45_sol.png')
# Q72 - path
path(f'{D}/Q72_sol.png', [(0, 0), (0, -17), (-25, -17), (-25, 7), (4, 7), (4, 0)], ['17 km', '25 km', '24 km', '29 km', '7 km'], start='A', end='P', back='4 km west', sides=[1, 1, 1, 1, 1], soff=(-1.8, 0.6), eoff=(2.0, 0), boff=(0.3, -1.9, 'left'))
