# Figures of Set 40: Q50 pie charts (question, redrawn); solution figures Q41 Q46 Q47.  python3 set40/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q50 - two pie charts
N = ['Salaries', 'R&D', 'Marketing', 'Operations', 'Miscellaneous']; C = ['#8fb0e6', '#f6a96c', '#a9d18e', '#9dd7f0', '#d3a6dc']
fig, axs = plt.subplots(1, 2, figsize=(9, 4.4))
for ax, (title, vals) in zip(axs, (('2023 (Total ₹4 crore)', (30, 20, 25, 15, 10)), ('2024 (Total ₹5 crore)', (25, 25, 20, 20, 10)))):
    w, _ = ax.pie(vals, colors=C, startangle=90, counterclock=False, wedgeprops={"edgecolor": "white", "linewidth": 1})
    for wd, v in zip(w, vals):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.68 * math.cos(a), 0.68 * math.sin(a), f'{v}%', ha="center", va="center", fontsize=12)
    ax.set_title(title, fontsize=12.5, fontweight="bold"); ax.set_aspect("equal")
fig.legend(w, N, loc="lower center", ncol=5, frameon=False, fontsize=11, columnspacing=1.2, handlelength=1)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches="tight", pad_inches=0.15, facecolor="white"); plt.close(fig)
# Q41 - square with its incircle and circumcircle
fig, ax = new(5, 5.2); r = 2; R = r * 2 ** .5
ax.add_patch(Circle((0, 0), R, fc='#eef4fc', ec='black', lw=1.4)); ax.add_patch(Rectangle((-r, -r), 2 * r, 2 * r, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Circle((0, 0), r, fc='white', ec='black', lw=1.4))
ax.plot([0, r], [0, 0], color=BLUE, lw=1.6); ax.plot([0, -r], [0, r], color='#c0392b', lw=1.6); note(ax, 1.0, -0.25, 'r = 5√7', 12, BLUE); note(ax, -0.35, 1.15, 'R = 5√14', 12, '#c0392b')
note(ax, 0, -R - 0.5, 'R = √2 × r;  Area = πR² = 22/7 × 350 = 1100 cm²', 12.5); save(fig, ax, f'{D}/Q41_sol.png')
# Q46 - square
fig, ax = new(4, 3.8); ax.add_patch(Rectangle((0, 0), 3, 3, fc=FILL, ec='black', lw=1.5)); note(ax, 1.5, 1.5, '7² = 49 cm²', 14)
for x, y, o in ((1.5, -0.3, 0), (1.5, 3.3, 0)): note(ax, x, y, '7 cm', 12, BLUE)
note(ax, -0.5, 1.5, '7 cm', 12, BLUE); note(ax, 3.5, 1.5, '7 cm', 12, BLUE); note(ax, 1.5, -0.9, 'Perimeter = 4 × 7 = 28 cm', 12.5); save(fig, ax, f'{D}/Q46_sol.png')
# Q47 - sphere and hemisphere
fig, ax = new(6.4, 3.8); sphere(ax, 0, 0.6, 1.2, ''); note(ax, 0, -1.0, 'Surface area = v', 12)
ax.add_patch(Wedge((4.2, 1.2), 1.5, 180, 360, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((4.2, 1.2), 3, 0.7, fc='#eef4fc', ec='black', lw=1.4)); ax.plot([4.2, 5.7], [1.2, 1.2], color=BLUE, lw=1.4); note(ax, 4.9, 1.75, 'R/2', 12, BLUE); note(ax, 4.2, -1.0, 'Volume = ⅔π(R/2)³ = πR³/12', 12)
note(ax, 2.0, 0.6, '=', 20); note(ax, 2.1, -1.8, 'v = πR³/12,  so  12v/π = R³', 13); save(fig, ax, f'{D}/Q47_sol.png')
