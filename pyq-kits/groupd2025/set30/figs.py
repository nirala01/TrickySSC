# Figures of Set 30 (redrawn): Q45 two bar graphs (question); solution figures Q41 Q46 Q49 Q53 Q73.  python3 set30/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q45 - two bar graphs
S = ['Mathematics', 'General\nScience', 'English', 'Social\nScience', 'Computer\nScience']
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
for ax, ttl, v, c in ((axs[0], 'Average Marks (BOYS)', [72, 68, 75, 70, 82], '#4f81bd'), (axs[1], 'Average Marks (GIRLS)', [78, 74, 80, 76, 88], '#c0504d')):
    for r in ax.bar(range(5), v, 0.5, color=c): ax.text(r.get_x() + 0.25, r.get_height() + 1, str(int(r.get_height())), ha='center', fontsize=11)
    ax.set_xticks(range(5)); ax.set_xticklabels(S, fontsize=9.5); ax.set_ylim(0, 100); ax.set_yticks(range(0, 101, 10)); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True); ax.set_title(ttl, fontsize=13, fontweight='bold')
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.subplots_adjust(wspace=0.18)
fig.savefig(f'{D}/Q45_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q41 - cube with a small cube cut from a corner (oblique view: x right, y up, z back)
fig, ax = new(5.6, 5); a, s, kz = 3.0, 1.0, 0.45
pr = lambda x, y, z: (x + kz * z, y + kz * z)
front = [pr(0, 0, 0), pr(a, 0, 0), pr(a, a - s, 0), pr(a - s, a - s, 0), pr(a - s, a, 0), pr(0, a, 0)]
top = [pr(0, a, 0), pr(a - s, a, 0), pr(a - s, a, s), pr(a, a, s), pr(a, a, a), pr(0, a, a)]
side = [pr(a, 0, 0), pr(a, a - s, 0), pr(a, a - s, s), pr(a, a, s), pr(a, a, a), pr(a, 0, a)]
for p, c in ((front, FILL), (top, '#eef4fc'), (side, '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
floor = [pr(a - s, a - s, 0), pr(a, a - s, 0), pr(a, a - s, s), pr(a - s, a - s, s)]; back = [pr(a - s, a - s, s), pr(a, a - s, s), pr(a, a, s), pr(a - s, a, s)]; wall = [pr(a - s, a - s, 0), pr(a - s, a - s, s), pr(a - s, a, s), pr(a - s, a, 0)]
for p, c in ((back, '#f7d9a8'), (floor, '#fbe8c6'), (wall, '#eec98c')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.1))
dim(ax, 0, -0.3, a, -0.3, '7 cm', off=(0, -0.3)); ax.text(a + kz * a + 0.15, a + 0.2, 'cut: edge 7/3 cm', fontsize=11, color='#c0392b', ha='left'); ax.plot([a + 0.25, a + kz * a + 0.1], [a - 0.2, a + 0.2], color='#c0392b', lw=0.9)
note(ax, 2.4, -1.3, '3 small faces removed, 3 equal faces added', 12.5); note(ax, 2.4, -1.8, 'Surface area stays 6 × 7² = 294 cm²', 12.5); ax.plot([-0.3, 6.6], [0, 0], alpha=0); save(fig, ax, f'{D}/Q41_sol.png')
# Q46 - triangle with DE parallel to AC
fig, ax = new(5.8, 5); B, A, C = (2.6, 4.2), (0, 0), (5.6, 0); f = 5 / 19; Dp = (B[0] + f * (A[0] - B[0]), B[1] + f * (A[1] - B[1])); Ep = (B[0] + f * (C[0] - B[0]), B[1] + f * (C[1] - B[1]))
ax.add_patch(Polygon([A, B, C], fc='#eef4fc', ec='black', lw=1.5)); ax.add_patch(Polygon([B, Dp, Ep], fc='#9cc3ea', ec='black', lw=1.3))
for n, p, dx, dy in (('A', A, -0.25, -0.1), ('B', B, 0, 0.25), ('C', C, 0.25, -0.1), ('D', Dp, -0.28, 0.05), ('E', Ep, 0.28, 0.05)): note(ax, p[0] + dx, p[1] + dy, n, 14)
note(ax, 1.75, 3.85, '5 cm', 11, BLUE); note(ax, 0.55, 1.75, '14 cm', 11, BLUE); note(ax, 2.6, 3.4, '25', 12); note(ax, 2.8, 1.3, '361 − 25 = 336', 12)
note(ax, 2.8, -0.7, 'BD : BA = 5 : 19, so areas 25 : 361;  △BDE : ADEC = 25 : 336', 12); save(fig, ax, f'{D}/Q46_sol.png')
# Q49 - room
fig, ax = new(6.6, 4.2); l, h, dx, dy = 4.6, 1.6, 1.3, 0.9
V = {'a': (0, 0), 'b': (l, 0), 'c': (l + dx, dy), 'd': (dx, dy)}; T = {k: (x, y + h) for k, (x, y) in V.items()}
ax.add_patch(Polygon([V['a'], V['b'], V['c'], V['d']], fc='#f7d9a8', ec='none'))
for p, q, st in (('a', 'b', '-'), ('b', 'c', '-'), ('c', 'd', '--'), ('d', 'a', '--')):
    ax.plot([V[p][0], V[q][0]], [V[p][1], V[q][1]], 'k' + st, lw=1.3 if st == '-' else 0.9); ax.plot([T[p][0], T[q][0]], [T[p][1], T[q][1]], 'k-', lw=1.3)
for k_ in V: ax.plot([V[k_][0]] * 2, [V[k_][1], T[k_][1]], 'k--' if k_ == 'd' else 'k-', lw=0.9 if k_ == 'd' else 1.3)
note(ax, l / 2, -0.28, 'l = 21 m', 12, BLUE); note(ax, l + 1.25, 0.25, 'b = 7 m', 12, BLUE); note(ax, l + dx + 0.65, dy + h / 2, 'h = 6 m', 12, BLUE); note(ax, l / 2 + 0.65, 0.45, 'floor', 12)
note(ax, 3, -1.0, '2 × 6 × (l + b) = 336  →  l + b = 28  →  b = 7, l = 21', 12.5); note(ax, 3, -1.5, 'Floor = 21 × 7 = 147 m²', 12.5); save(fig, ax, f'{D}/Q49_sol.png')
# Q53 - towns
fig, ax = new(6.2, 4.2); ax.plot([0, 4.4], [0, 0], color='#888', lw=1.2); ax.plot([0, 0], [-1.5, 1.7], color='#888', lw=1.2)
ax.add_patch(FancyArrowPatch((4.3, 0.1), (0.12, 1.62), arrowstyle='-|>', mutation_scale=16, lw=1.8, color='#c0392b')); note(ax, 2.6, 1.15, 'North-west', 13, '#c0392b')
for n, x, y, dx, dy in (('X', 0, 0, -0.3, -0.05), ('Y', 2.2, 0, 0, -0.33), ('A', 4.4, 0, 0.1, -0.33), ('L', 0, 1.7, -0.3, 0), ('M', 0, -1.5, -0.3, 0)): ax.plot(x, y, 'o', color=BLUE, ms=8); note(ax, x + dx, y + dy, n, 15, BLUE)
arrow(ax, 5.3, 0.9, 5.3, 1.6); note(ax, 5.3, 1.8, 'N', 12); save(fig, ax, f'{D}/Q53_sol.png')
# Q73 - path with right turns
path(f'{D}/Q73_sol.png', [(0, 0), (18, 0), (18, -13), (-9, -13), (-9, 10), (0, 10)], ['18 km', '13 km', '27 km', '23 km', '9 km'], start='A', end='P', back='10 km to the south', sides=[-1, -1, -1, -1, 1], soff=(-1.6, -1.8), eoff=(1.8, 1.6), boff=(1.2, 0, 'left'))
