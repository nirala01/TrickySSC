# Figures of Set 37: Q48 pie charts (question, redrawn); solution figures Q40 Q47 Q50 Q74.  python3 set37/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

def pies(out, charts, fmt="{}%"):
    fig, axs = plt.subplots(1, len(charts), figsize=(4.3 * len(charts), 4.1)); axs = [axs] if len(charts) == 1 else axs
    for ax, (title, parts, cols) in zip(axs, charts):
        w, _ = ax.pie([v for _, v in parts], colors=cols, startangle=90, counterclock=False, wedgeprops={"edgecolor": "white", "linewidth": 1})
        for wd, (_, v) in zip(w, parts):
            a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.68 * math.cos(a), 0.68 * math.sin(a), fmt.format(v), ha="center", va="center", fontsize=12)
        ax.set_title(title, fontsize=12.5, fontweight="bold"); ax.set_aspect("equal")
        ax.legend(w, [n for n, _ in parts], loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=min(len(parts), 4 if len(parts) > 5 else 5), frameon=False, fontsize=10.5, columnspacing=1, handlelength=1)
    fig.savefig(out, dpi=150, bbox_inches="tight", pad_inches=0.15, facecolor="white"); plt.close(fig); print(out)

# Q48 - two pie charts
C = ['#8fb0e6', '#f6a96c', '#c4c4c4']
pies(f'{D}/Q48_stem.png', [('SCHOOL A', [('Science', 30), ('Commerce', 25), ('Arts', 45)], C), ('SCHOOL B', [('Science', 40), ('Commerce', 30), ('Arts', 30)], C)])
# Q40 - rhombus
fig, ax = new(5.4, 5.2); ax.add_patch(Polygon([(-6, 0), (0, 8), (6, 0), (0, -8)], fc=FILL, ec='black', lw=1.5)); ax.plot([-6, 6], [0, 0], color=BLUE, lw=1.3); ax.plot([0, 0], [-8, 8], color=BLUE, lw=1.3)
ax.add_patch(Rectangle((0, 0), 0.6, 0.6, fc='none', ec='black', lw=1)); note(ax, -3, -0.7, '6 cm', 12, BLUE); note(ax, 1.2, 3, '8 cm', 12, BLUE); note(ax, 4.5, 4.6, '10 cm', 12); note(ax, 0, -9.3, 'Half of the area = ½ × ½ × 12 × 16 = 48 cm²', 12.5); save(fig, ax, f'{D}/Q40_sol.png')
# Q47 - chord perpendicular to the diameter
fig, ax = new(5.2, 5.2); h = math.sqrt(24); ax.add_patch(Circle((0, 0), 5, fc='#eef4fc', ec='black', lw=1.5)); ax.plot([-5, 5], [0, 0], 'k', lw=1.4); ax.plot([1, 1], [-h, h], color=BLUE, lw=1.6); ax.plot([0, 1], [0, h], color='#c0392b', lw=1.2, ls='--'); ax.plot(0, 0, 'ko', ms=4)
ax.add_patch(Rectangle((1, 0), 0.4, 0.4, fc='none', ec='black', lw=1))
for x, y, t in ((-5.5, 0, 'A'), (5.5, 0, 'B'), (1.2, h + 0.5, 'P'), (1.2, -h - 0.5, 'Q'), (1.4, -0.5, 'X'), (-0.3, -0.5, 'O')): note(ax, x, y, t, 13)
note(ax, -2.6, 0.4, '6 cm', 11.5, BLUE); note(ax, 3.2, 0.4, '4 cm', 11.5, BLUE); note(ax, -0.2, 2.8, '5', 12, '#c0392b'); note(ax, 1.75, 2.3, '√24', 12, BLUE); note(ax, 0, -6.5, 'PQ = 2√24 = 4√6 cm', 13); save(fig, ax, f'{D}/Q47_sol.png')
# Q50 - closed cylinder
fig, ax = new(4.8, 4.4); cylinder(ax, 0, 0, 1.12, 2.88, '0.56 m', '1.44 m'); note(ax, 1.12, -0.95, '2πr(r + h) = 2 × 22/7 × 0.56 × 2 = 7.04 m²', 12); note(ax, 1.12, -1.4, 'Cost = 7.04 × 90 = ₹633.60', 12); save(fig, ax, f'{D}/Q50_sol.png')
# Q74 - path (the way back is drawn a little above the line)
path(f'{D}/Q74_sol.png', [(0, 0), (0, -6), (-11, -6), (-11, -3), (-16, -3), (-16, 0)], ['6 km', '11 km', '3 km', '5 km', '3 km'], start='L', end='Z', back='16 km east', sides=[1, 1, -1, 1, 1], soff=(1.0, 0.6), eoff=(-1.0, 0.6), boff=(0, 0.9, 'center'))
