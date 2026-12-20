# Figures of Set 16 (redrawn): Q50 line graph (question); solution figures Q29 Q39 Q43 Q62.  python3 set16/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q50 - line graph (March is not printed in the paper)
M, V = ['October', 'November', 'December', 'January', 'February'], [10, 12, 15, 12, 10]
fig, ax = plt.subplots(figsize=(6.6, 3.9))
ax.plot(M, V, color='#5b9bd5', lw=2.2, marker='o', ms=4)
for i, v in enumerate(V): ax.text(i, v + 0.5, f'{v}%', ha='center', fontsize=11)
ax.set_ylim(0, 17); ax.set_yticks(range(0, 17, 2)); ax.set_yticklabels([f'{k}%' for k in range(0, 17, 2)]); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True); ax.set_title('Profit %', fontsize=13, fontweight='bold')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q29 - direct common tangent, R = 25, r = 5, d = 29
fig, ax = new(6, 4.6)
R, r, d = 25, 5, 29; c = (R - r) / d; s = math.sqrt(1 - c * c); A, B = (0, 0), (d, 0); P, Q = (R * c, R * s), (d + r * c, r * s); T = ((R - r) * c, (R - r) * s)
for (x, y), k in ((A, R), (B, r)): ax.add_patch(Circle((x, y), k, fc='none', ec='black', lw=1.4)); ax.plot(x, y, 'ko', ms=4)
ax.plot([P[0] - 5 * s, Q[0] + 4 * s], [P[1] + 5 * c, Q[1] - 4 * c], color='#c0392b', lw=1.8)
ax.plot([0, P[0]], [0, P[1]], color=BLUE, lw=1.2); ax.plot([d, Q[0]], [0, Q[1]], color=BLUE, lw=1.2); ax.plot([0, d], [0, 0], 'k--', lw=1.1); ax.plot([d, T[0]], [0, T[1]], color='#2e8b57', lw=1.2, ls='--')
note(ax, 12, -2.2, '29 cm', 12); note(ax, 4.6, 8.2, '20', 12, BLUE)
note(ax, (P[0] + Q[0]) / 2 + 3, (P[1] + Q[1]) / 2 + 3, '21 cm', 13, '#c0392b')
note(ax, 12, -28.5, r'$L=\sqrt{29^2-(25-5)^2}=\sqrt{441}=21$ cm', 13)
save(fig, ax, f'{D}/Q29_sol.png')

# Q39 - two cubes
fig, ax = new(6, 3.6)
cube(ax, 0, 0, 1.5, 'side 3'); cube(ax, 4, 0, 2.0, 'side 4')
note(ax, 1, -0.95, 'volume 27', 12); note(ax, 5.2, -0.95, 'volume 64', 12); note(ax, 3.1, -1.6, r'area: $6\times3^2:6\times4^2=9:16$', 13)
save(fig, ax, f'{D}/Q39_sol.png')

# Q43 - cone r 13, h 84
fig, ax = new(4.2, 5)
cone(ax, 0, 1.5, 3.6, '13 m', '85 m', '84 m')
note(ax, 0, -0.75, r'$l=\sqrt{84^2+13^2}=85$ m', 12); note(ax, 0, -1.2, r'$E=3.14\times13\times85\times40=138788$', 12)
save(fig, ax, f'{D}/Q43_sol.png')

# Q62 - path
path(f'{D}/Q62_sol.png', [(0, 0), (0, 25), (-15, 25), (-15, -1), (4, -1), (4, 0)], ['25 km', '15 km', '26 km', '19 km', '1 km'], back='4 km', sides=[-1, -1, 1, -1, -1], soff=(-1.8, 0), eoff=(1.9, 1.3), boff=(0.2, 1.3, 'center'))
