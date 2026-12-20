# Figures of Set 32: Q47 bar graph (question, redrawn); solution figures Q30 Q44 Q49.  python3 set32/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q47 - bar graph
Y = ['1988', '1989', '1990', '1991', '1992']; fig, ax = plt.subplots(figsize=(8.4, 4.4))
for k, (n, v, c) in enumerate((('Coke', [10, 15, 25, 15, 30], '#2f5f85'), ('Pepsi', [25, 7, 20, 20, 25], '#e07b39'), ('Campa', [30, 35, 30, 25, 20], '#3b7a2a'))):
    for r in ax.bar([i + (k - 1) * 0.27 for i in range(5)], v, 0.23, color=c, label=n): ax.text(r.get_x() + 0.115, r.get_height() + 0.6, str(int(r.get_height())), ha='center', fontsize=10.5)
ax.set_xticks(range(5)); ax.set_xticklabels(Y); ax.set_ylim(0, 40); ax.set_yticks(range(0, 41, 5)); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True); ax.set_title('Sale of three cold drinks (in thousands) over 5 years in a city', fontsize=12.5, fontweight='bold')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False); fig.savefig(f'{D}/Q47_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q30 - chord
fig, ax = new(4.8, 5); ax.add_patch(Circle((0, 0), 5, fc='#eef4fc', ec='black', lw=1.5)); ax.plot([-3, 3], [-4, -4], 'k', lw=1.8); ax.plot([0, 0], [0, -4], color=BLUE, lw=1.4); ax.plot([0, 3], [0, -4], color='#c0392b', lw=1.4); ax.plot([0, 0.45, 0.45], [-3.55, -3.55, -4], 'k', lw=0.9)
ax.plot(0, 0, 'ko', ms=4); note(ax, -0.1, 0.45, 'O', 13); note(ax, -0.75, -2, '4 cm', 11.5, BLUE); note(ax, 2.35, -1.8, '5 cm', 11.5, '#c0392b'); note(ax, 1.5, -4.4, '3 cm', 11); note(ax, -1.5, -4.4, '3 cm', 11)
note(ax, -3.4, -4.15, 'A', 13); note(ax, 3.4, -4.15, 'B', 13); note(ax, 0, -5.9, 'AB = 3 + 3 = 6 cm', 12.5); save(fig, ax, f'{D}/Q30_sol.png')
# Q44 - cube
fig, ax = new(4.6, 4.6); cube(ax, 0, 0, 3, '36 cm'); note(ax, 1.5, 1.5, '36² = 1296', 12.5); note(ax, 2, -1.2, '6 equal faces: 6 × 1296 = 7776 cm²', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
# Q49 - trapezium (not to scale)
fig, ax = new(6.4, 4); ax.add_patch(Polygon([(0, 0), (7, 0), (5, 2.6), (1.8, 2.6)], fc=FILL, ec='black', lw=1.5)); ax.plot([2.4, 2.4], [0, 2.6], color=BLUE, lw=1.2, ls='--'); note(ax, 3.1, 1.3, '14.4 m', 12, BLUE)
dim(ax, 0, -0.35, 7, -0.35, '35 parts = 280 m', off=(0, -0.35)); dim(ax, 1.8, 2.9, 5, 2.9, '16 parts = 128 m', off=(0, 0.35)); note(ax, 3.5, -1.5, '280 + 128 = 408 m;  ½ × 408 × 14.4 = 2937.6 m²', 12.5); note(ax, 3.5, -2.0, '(not to scale)', 10); save(fig, ax, f'{D}/Q49_sol.png')
