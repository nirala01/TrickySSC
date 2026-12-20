# Figures of Set 29 (redrawn): Q44 two pie charts (question); solution figures Q28 Q40 Q41.  python3 set29/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q44 - two pie charts
fig, axs = plt.subplots(1, 2, figsize=(8.4, 4))
for ax, ttl, vals in ((axs[0], 'School A Budget', [33.3, 66.7]), (axs[1], 'School B Budget', [25.5, 74.5])):
    w, _ = ax.pie(vals, colors=['#F4978E', '#7FB3F5'], startangle=90, counterclock=True, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
    for wd, v, n in zip(w, vals, ('Teacher\nSalaries', 'Other\nSpending')):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.55 * math.cos(a), 0.55 * math.sin(a), f'{v}%\n{n}', ha='center', va='center', fontsize=10.5)
    ax.set_title(ttl, fontsize=12, fontweight='bold'); ax.set_aspect('equal')
fig.subplots_adjust(wspace=0.05)
fig.savefig(f'{D}/Q44_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q28 - two chords meeting inside a circle
fig, ax = new(5.6, 5.4); R = 2; P = {k: (R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for k, a in (('A', 150), ('C', 204), ('B', 340), ('D', 28))}
ax.add_patch(Circle((0, 0), R, fc='none', ec='black', lw=1.4))
for a, b in (('A', 'B'), ('C', 'D')): ax.plot([P[a][0], P[b][0]], [P[a][1], P[b][1]], 'k', lw=1.5)
for a, c in (('A', BLUE), ('C', BLUE), ('B', '#c0392b'), ('D', '#c0392b')): ax.plot([0, P[a][0]], [0, P[a][1]], color=c, lw=1, ls='--')
(x1, y1), (x2, y2), (x3, y3), (x4, y4) = P['A'], P['B'], P['C'], P['D']
t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / ((x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)); E_ = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
ax.plot(0, 0, 'o', color='black', ms=4); ax.plot(*E_, 'o', color='black', ms=4)
for k, (dx, dy) in (('A', (-0.25, 0.15)), ('C', (-0.25, -0.15)), ('B', (0.25, -0.15)), ('D', (0.25, 0.15))): note(ax, P[k][0] + dx, P[k][1] + dy, k, 14)
note(ax, -0.05, -0.28, 'O', 13); note(ax, E_[0] - 0.05, E_[1] + 0.3, 'E', 13); note(ax, -0.95, -0.05, '54°', 12, BLUE); note(ax, 1.45, 0.0, '48°', 12, '#c0392b'); note(ax, E_[0] + 0.55, E_[1] + 0.03, '51°', 13)
note(ax, 0, -2.6, '∠BED = ½(arc BD + arc AC) = ½(48° + 54°) = 51°', 12.5); save(fig, ax, f'{D}/Q28_sol.png')
# Q40 - cube
fig, ax = new(4.6, 4.2); cube(ax, 0, 0, 2.4, '65 cm'); note(ax, 1.7, -1.1, 'TSA = 6 × 65² = 6 × 4,225 = 25,350 cm²', 12.5); ax.plot([-1.4, 4.8], [0, 0], alpha=0); save(fig, ax, f'{D}/Q40_sol.png')
# Q41 - cylinder
fig, ax = new(5.4, 4.8); cylinder(ax, 0, 0, 1.0, 3.5, '2 m', '7 m'); note(ax, 1, -0.8, 'V = (22/7) × 2² × 7 = 88 m³ = 88,000 L', 12.5); note(ax, 1, -1.3, '90% left = 79,200 L;  milk = 79,200 ÷ 4 = 19,800 L', 12.5); ax.plot([-2.6, 4.6], [-1.4, 4.2], alpha=0); save(fig, ax, f'{D}/Q41_sol.png')
