# Figures of Set 27 (redrawn): Q46 bar graph (question); solution figures Q27 Q37 Q41 Q73 Q74.  python3 set27/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q46 - bar graph
fig, ax = plt.subplots(figsize=(7, 4)); X = range(4)
for s, v, c, l in ((-0.19, [30, 35, 40, 45], '#5b9bd5', 'Boys'), (0.19, [25, 30, 32, 38], '#ed7d31', 'Girls')):
    for r in ax.bar([x + s for x in X], v, 0.36, color=c, label=l): ax.text(r.get_x() + 0.18, r.get_height() + 0.7, str(int(r.get_height())), ha='center', fontsize=11)
ax.set_xticks(list(X)); ax.set_xticklabels(['VI', 'VII', 'VIII', 'IX']); ax.set_ylim(0, 52); ax.set_yticks(range(0, 51, 5)); ax.set_xlabel('Class'); ax.set_ylabel('Number of students')
ax.set_title('Number of boys and girls in different classes', fontsize=13, fontweight='bold', pad=28); ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.12), ncol=2, frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q27 - right triangle, legs 42.8 and 16.8
fig, ax = new(5.8, 3.6); ax.add_patch(Polygon([(0, 0), (5.35, 0), (0, 2.1)], fc=FILL, ec='black', lw=1.5)); ax.add_patch(Rectangle((0, 0), 0.25, 0.25, fc='none', ec='black', lw=1))
note(ax, -0.25, 1.05, 'b', 14, BLUE); note(ax, 2.6, -0.25, 'a', 14, BLUE); note(ax, 3.1, 1.35, '46 cm', 13, BLUE); note(ax, 2.6, -0.75, 'a − b = 26,  ab = 720,  area = 360 cm²', 13); save(fig, ax, f'{D}/Q27_sol.png')
# Q37 - parallelogram (not to scale)
fig, ax = new(6, 4.6); A, B, C, Dd = (1.3, 3), (0, 0), (5, 0), (6.3, 3); O = (3.15, 1.5)
ax.add_patch(Polygon([A, B, C, Dd], fc='none', ec='black', lw=1.5)); ax.add_patch(Polygon([A, O, Dd], fc=FILL, ec='none')); ax.plot([A[0], C[0]], [A[1], C[1]], 'k', lw=1.2); ax.plot([B[0], Dd[0]], [B[1], Dd[1]], 'k', lw=1.2); ax.plot([A[0], Dd[0]], [3, 3], 'k', lw=1.5)
for n, p, dx, dy in (('A', A, -0.2, 0.22), ('B', B, -0.25, -0.15), ('C', C, 0.22, -0.18), ('D', Dd, 0.22, 0.18), ('O', O, 0, -0.35)): note(ax, p[0] + dx, p[1] + dy, n, 14)
note(ax, 2.5, 2.72, '38°', 12, BLUE); note(ax, 4.15, 0.28, '38°', 12, BLUE); note(ax, 1.42, 2.3, '27°', 12, BLUE); note(ax, 5.05, 2.72, '46°', 12, BLUE); note(ax, 5.72, 2.2, '69°', 12, BLUE); note(ax, 3.15, 2.0, '96°', 14, '#c0392b')
note(ax, 3.15, -0.7, '∠AOD = 180° − 38° − 46° = 96°   (not to scale)', 13); save(fig, ax, f'{D}/Q37_sol.png')
# Q41 - spheres 10 : 11
fig, ax = new(6, 3.8); sphere(ax, 0, 0, 1.5, '10'); sphere(ax, 4, 0, 1.65, '11'); note(ax, 2, -2.2, 'r: 10 : 11   area: 100 : 121   volume: 1000 : 1331', 13); save(fig, ax, f'{D}/Q41_sol.png')
# Q73 Q74
path(f'{D}/Q73_sol.png', [(0, 0), (0, 18), (-15, 18), (-15, -3), (2, -3), (2, 0)], ['18 km', '15 km', '21 km', '17 km', '3 km'], back='2 km to the west', sides=[-1, -1, 1, -1, -1], soff=(-1.4, 0.2), eoff=(1.4, 0.5), boff=(-1.6, 1.6, 'right'))
path(f'{D}/Q74_sol.png', [(0, 0), (0, 16), (6, 16), (6, -1), (-4, -1), (-4, 0)], ['16 km', '6 km', '17 km', '10 km', '1 km'], back='4 km to the east', sides=[1, 1, 1, 1, 1], soff=(1.1, 0.4), eoff=(-1.1, 0.5), boff=(1.4, 1.4, 'right'))
