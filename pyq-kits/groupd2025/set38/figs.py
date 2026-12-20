# Figures of Set 38: Q44 pie chart (question, redrawn); solution figures Q38 Q42 Q48.  python3 set38/figs.py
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

# Q44 - pie chart (numbers, not per cent)
pies(f'{D}/Q44_stem.png', [('Accidents', [('Sunday', 16), ('Monday', 22), ('Tuesday', 14), ('Wednesday', 30), ('Thursday', 45), ('Friday', 23), ('Saturday', 30)], ['#8fb0e6', '#f6a96c', '#c4c4c4', '#ffd966', '#7fd1d8', '#a9d18e', '#b7a6d9'])], fmt='{}')
# Q38 - square
fig, ax = new(4.4, 4.6); ax.add_patch(Rectangle((0, 0), 4, 4, fc=FILL, ec='black', lw=1.5)); note(ax, 2, -0.35, '564 ÷ 4 = 141 m', 12.5, BLUE); note(ax, 4.65, 2, '141 m', 12.5, BLUE); note(ax, 2, 2, '141² = 19881 m²', 13); save(fig, ax, f'{D}/Q38_sol.png')
# Q42 - cuboid 4, 8, 12
fig, ax = new(6, 4); a, b, d = 6, 2, 2.2; ax.add_patch(Polygon([(0, 0), (a, 0), (a, b), (0, b)], fc=FILL, ec='black', lw=1.4)); ax.add_patch(Polygon([(0, b), (a, b), (a + d, b + d), (d, b + d)], fc='#eef4fc', ec='black', lw=1.4)); ax.add_patch(Polygon([(a, 0), (a + d, d), (a + d, b + d), (a, b)], fc='#c7d9f1', ec='black', lw=1.4))
note(ax, a / 2, -0.4, '12 cm', 12.5, BLUE); note(ax, -0.75, b / 2, '4 cm', 12.5, BLUE); note(ax, a + d / 2 + 0.75, d / 2 - 0.25, '8 cm', 12.5, BLUE); note(ax, 4, -1.2, '4 × 8 × 12 = 384 cm³', 13); save(fig, ax, f'{D}/Q42_sol.png')
# Q48 - parallelogram
fig, ax = new(5.8, 3.6); s = 3.6; x, y = s * math.cos(math.radians(40)), s * math.sin(math.radians(40)); ax.add_patch(Polygon([(0, 0), (5.5, 0), (5.5 + x, y), (x, y)], fc=FILL, ec='black', lw=1.5))
note(ax, 1.15, 0.33, '40°', 12.5, BLUE); note(ax, 5.4, 0.4, '140°', 12.5, BLUE); note(ax, 4.4 + x, y - 0.33, '40°', 12.5, BLUE); note(ax, x + 0.15, y - 0.4, '140°', 12.5, BLUE); note(ax, 4.1, -0.7, 'Opposite angles are equal', 12.5); save(fig, ax, f'{D}/Q48_sol.png')
