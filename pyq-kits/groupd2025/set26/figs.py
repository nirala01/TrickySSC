# Figures of Set 26 (redrawn): Q47 bar graph (question); solution figures Q28 Q29 Q41 Q51.  python3 set26/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q47 - bar graph
Y = ['2020', '2021', '2022', '2023', '2024']; A = [4750, 4300, 5550, 3500, 4250]; R = [3650, 5350, 4400, 4550, 5500]
fig, ax = plt.subplots(figsize=(7.4, 4.2)); X = range(5)
for s, v, c, l in ((-0.19, A, '#5b9bd5', 'ACs'), (0.19, R, '#ed7d31', 'Refrigerators')):
    for r in ax.bar([x + s for x in X], v, 0.36, color=c, label=l): ax.text(r.get_x() + 0.18, r.get_height() + 70, str(int(r.get_height())), ha='center', fontsize=11)
ax.set_xticks(list(X)); ax.set_xticklabels(Y); ax.set_ylim(0, 6300); ax.set_yticks(range(0, 6001, 1000)); ax.set_ylabel('Number of products'); ax.set_xlabel('Years'); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.13), ncol=2, frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q47_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q28
fig, ax = new(5, 4.6); cylinder(ax, 0, 0, 0.9, 3.6, '3 m', '14 m'); note(ax, 0.9, -0.75, 'CSA = 2πrh = 264 m² (one pillar)', 13); ax.plot([-1.8, 3.6], [-1, 4.2], alpha=0); save(fig, ax, f'{D}/Q28_sol.png')
# Q29 - cuboid with its diagonal
fig, ax = new(5.6, 4.6); l, h, dx, dy = 4.2, 2.5, 1.5, 1.1
V = {'a': (0, 0), 'b': (l, 0), 'c': (l + dx, dy), 'd': (dx, dy)}; T = {k: (x, y + h) for k, (x, y) in V.items()}
for p, q, s in (('a', 'b', '-'), ('b', 'c', '-'), ('c', 'd', '--'), ('d', 'a', '--')):
    ax.plot([V[p][0], V[q][0]], [V[p][1], V[q][1]], 'k' + s, lw=1.3 if s == '-' else 0.9); ax.plot([T[p][0], T[q][0]], [T[p][1], T[q][1]], 'k-', lw=1.3)
for k in V: ax.plot([V[k][0]] * 2, [V[k][1], T[k][1]], 'k--' if k == 'd' else 'k-', lw=0.9 if k == 'd' else 1.3)
ax.plot([V['a'][0], T['c'][0]], [V['a'][1], T['c'][1]], color='#c0392b', lw=2); ax.text(2.2, 2.0, '10√2 m', color='#c0392b', fontsize=13, ha='right')
note(ax, l / 2, -0.28, '10 m', 12, BLUE); note(ax, l + 1.1, 0.3, '8 m', 12, BLUE); note(ax, l + dx + 0.45, dy + h / 2, '6 m', 12, BLUE); note(ax, 2.8, -0.85, r'$\sqrt{10^2+8^2+6^2}=\sqrt{200}=14.14$ m', 13); save(fig, ax, f'{D}/Q29_sol.png')
# Q41 - arc 6.3 on radius 9: angle = 0.7 rad
fig, ax = new(5, 5); g = math.degrees(0.7); ax.add_patch(Circle((0, 0), 2, fc='none', ec='black', lw=1.3)); ax.add_patch(Wedge((0, 0), 2, 0, g, fc='#9cc3ea', ec='black', lw=1.4))
note(ax, 1, -0.2, '9 cm', 12, BLUE); ax.text(2.1, 0.8, 'arc 6.3 cm', fontsize=12, color='#c0392b'); note(ax, 0.3, -2.4, 'Area = ½ × 6.3 × 9 = 28.35 cm²', 13); ax.plot([-2.1, 3.5], [0, 0], alpha=0); save(fig, ax, f'{D}/Q41_sol.png')
# Q51 - towns
fig, ax = new(6, 3); ax.plot([0, 6], [0, 0], color='#888', lw=1.2); ax.plot([4, 4], [0, -1.4], color='#888', lw=1.2)
ax.add_patch(FancyArrowPatch((5.9, 0.75), (2.1, 0.75), arrowstyle='-|>', mutation_scale=16, lw=1.8, color='#c0392b')); note(ax, 4, 1.05, 'West', 13, '#c0392b')
for n, x, y in (('B', 0, 0), ('X', 2, 0), ('C', 4, 0), ('A', 6, 0), ('D', 4, -1.4)): ax.plot(x, y, 'o', color=BLUE, ms=8); note(ax, x + (0.35 if n == 'D' else 0.28), y + (0 if n == 'D' else -0.33), n, 15, BLUE)
arrow(ax, 7, -1.4, 7, -0.7); note(ax, 7, -0.5, 'N', 12); save(fig, ax, f'{D}/Q51_sol.png')
