# Figures of Set 25 (redrawn): Q49 two pie charts (question); solution figures Q30 Q46 Q48.  python3 set25/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q49 - pies with the number of students
C = ['#4f81bd', '#c0504d', '#9bbb59', '#8064a2', '#4bacc6']; N = ['Sports', 'Music', 'Art', 'Dance', 'Drama']
fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.2))
for ax, t, v in ((axs[0], 'Year 2023 (Total students = 540)', [180, 135, 90, 75, 60]), (axs[1], 'Year 2024 (Total students = 600)', [210, 150, 120, 75, 45])):
    w, _ = ax.pie(v, colors=C, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
    for wd, x in zip(w, v):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.7 * math.cos(a), 0.7 * math.sin(a), str(x), ha='center', va='center', fontsize=12, color='white', fontweight='bold')
    ax.set_title(t, fontsize=12, fontweight='bold'); ax.set_aspect('equal')
fig.legend(w, N, loc='lower center', ncol=5, frameon=False, fontsize=12)
fig.savefig(f'{D}/Q49_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q30
fig, ax = new(5, 4.6); cone(ax, 0, 1.5, 3.6, '', ''); ax.plot([0, 0], [0, 3.6], color=BLUE, lw=1, ls='--')
note(ax, -0.62, 1.2, '12 cm', 12, BLUE); note(ax, 0.75, 0.2, '5 cm', 12, BLUE); note(ax, 1.2, 1.95, '13 cm', 12, BLUE); note(ax, 0, -0.95, r'$l=\sqrt{5^2+12^2}=13$,  CSA = π × 5 × 13 = 65π', 13); save(fig, ax, f'{D}/Q30_sol.png')
# Q48
fig, ax = new(5, 4.6); cone(ax, 0, 1.8, 3.3, '', ''); ax.plot([0, 0], [0, 3.3], color=BLUE, lw=1, ls='--')
note(ax, -0.75, 0.9, '21.93 cm', 12, BLUE); note(ax, 0.9, 0.2, '12 cm', 12, BLUE); note(ax, 1.4, 1.85, '25 cm', 12, BLUE); note(ax, 0, -1.05, r'$h=\sqrt{25^2-12^2}=\sqrt{481}=21.93$ cm', 13); save(fig, ax, f'{D}/Q48_sol.png')
# Q46
fig, ax = new(4.8, 4.8); P = [(2 * math.cos(math.radians(60 * k)), 2 * math.sin(math.radians(60 * k))) for k in range(6)]
ax.add_patch(Circle((0, 0), 2, fc='none', ec='black', lw=1.4)); ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.4))
ax.add_patch(Polygon([(0, 0), P[0], P[1]], fc='#9cc3ea', ec=BLUE, lw=1.2)); note(ax, 1, -0.22, 'r', 14, BLUE); note(ax, 0.3, 1.0, 'r', 14, BLUE); note(ax, 1.3, 0.75, 'r', 14, BLUE); note(ax, 0, -2.45, 'side = radius = r;  2πr : 6r = π : 3', 13); save(fig, ax, f'{D}/Q46_sol.png')
