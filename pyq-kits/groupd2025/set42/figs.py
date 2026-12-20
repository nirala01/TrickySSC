# Figures of Set 42: Q45 bar graph (question, redrawn); solution figures Q41 Q44 Q46 Q72.  python3 set42/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q45 - grouped bars
fig, ax = plt.subplots(figsize=(8.4, 4.6))
for k, (n, v, c) in enumerate((('Science', [240, 260, 280, 300, 320], '#5b9bd5'), ('Commerce', [200, 220, 240, 260, 280], '#ed7d31'), ('Arts', [180, 200, 210, 230, 250], '#70ad47'))):
    ax.bar([i + (k - 1) * 0.25 for i in range(5)], v, 0.22, color=c, label=n)
    for i, y in enumerate(v): ax.text(i + (k - 1) * 0.25, y + 4, str(y), ha='center', fontsize=9.5)
ax.set_xticks(range(5)); ax.set_xticklabels([str(y) for y in range(2020, 2025)]); ax.set_ylim(0, 350); ax.set_yticks(range(0, 351, 50)); ax.set_title('Number of Students Enrolled in three Different Courses', fontsize=13); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.09), ncol=3, frameon=False); fig.savefig(f'{D}/Q45_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q41 - cuboid 8k x 5k x 3k
fig, ax = new(6, 3.8); l, h, d = 4.8, 1.8, 1.3
for p, c in (([(0, 0), (l, 0), (l, h), (0, h)], FILL), ([(0, h), (l, h), (l + d, h + d), (d, h + d)], '#eef4fc'), ([(l, 0), (l + d, d), (l + d, h + d), (l, h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
note(ax, l / 2, -0.3, '8k = 24 cm', 12, BLUE); note(ax, -0.95, h / 2, '3k = 9 cm', 12, BLUE); note(ax, l + 1.75, 0.4, '5k = 15 cm', 12, BLUE); note(ax, 3, -1.0, '158k² = 1422,  k = 3;  Volume = 24 × 15 × 9 = 3240 cm³', 12.5); save(fig, ax, f'{D}/Q41_sol.png')
# Q44 - bisectors of angles A and B (angle C is drawn larger than 8°)
fig, ax = new(5, 4.6); A, B, C = (0, 0), (4, 0), (2.4, 5); dist = math.dist; a, b, c = dist(B, C), dist(A, C), dist(A, B); s = a + b + c; O = tuple((a * A[i] + b * B[i] + c * C[i]) / s for i in (0, 1))
ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.5))
for P in (A, B): ax.plot(*zip(P, O), color='#c0392b', lw=1.6)
for t, x, y in (('A', -0.25, -0.1), ('B', 4.25, -0.1), ('C', 2.4, 5.3), ('O', O[0], O[1] + 0.3)): note(ax, x, y, t, 13)
note(ax, O[0], O[1] - 0.5, '94°', 12, BLUE); note(ax, 2, -0.6, '∠AOB = 90° + ∠C/2,  so  ∠C = 2 × 4° = 8°', 12.5); note(ax, 2, -1.05, '(not to scale)', 10.5); save(fig, ax, f'{D}/Q44_sol.png')
# Q46 - road roller
fig, ax = new(6.4, 3.6); ax.add_patch(Rectangle((0, -0.9), 3.2, 1.8, fc=FILL, ec='none')); ax.plot([0, 3.2], [0.9, 0.9], 'k', lw=1.4); ax.plot([0, 3.2], [-0.9, -0.9], 'k', lw=1.4); ax.add_patch(Ellipse((0, 0), 0.7, 1.8, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((3.2, 0), 0.7, 1.8, fc='#eef4fc', ec='black', lw=1.4)); ax.plot([3.2, 3.2], [-0.9, 0.9], color=BLUE, lw=1.4)
note(ax, 4.35, 0, 'd = 0.56 m', 12, BLUE); dim(ax, 0, 1.2, 3.2, 1.2, '0.8 m', off=(0, 0.25)); note(ax, 1.9, -1.5, 'One turn = πdh = 22/7 × 0.56 × 0.8 = 1.408 m²', 12.5); note(ax, 1.9, -2.0, '955 turns = 1344.64 m²', 12.5); save(fig, ax, f'{D}/Q46_sol.png')
# Q72 - path
path(f'{D}/Q72_sol.png', [(0, 0), (7, 0), (7, -5), (11, -5), (11, -11), (0, -11)], ['7 km', '5 km', '4 km', '6 km', '11 km'], start='Y', end='E', back='11 km north', sides=[1, 1, 1, 1, -1], soff=(-0.9, 0.4), eoff=(-0.9, -0.4), boff=(0.4, 0, 'left'))
