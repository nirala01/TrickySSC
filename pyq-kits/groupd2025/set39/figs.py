# Figures of Set 39: Q49 pie charts (question, redrawn); solution figures Q38 Q45 Q48 Q73 Q74.  python3 set39/figs.py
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

# Q49 - two pie charts
C = ['#8fb0e6', '#f6a96c', '#c4c4c4', '#ffd966', '#a9d18e']
pies(f'{D}/Q49_stem.png', [('Students Enrolled = 10000', list(zip('ABCDE', (15, 20, 25, 15, 25))), C), ('Candidates Passed = 5500', list(zip('ABCDE', (20, 18, 30, 10, 22))), C)])
# Q38 - cone and cylinder
fig, ax = new(6, 4); cone(ax, 0, 1.2, 3, '', '', 'h₁'); note(ax, 0.6, 0.2, 'r', 11, BLUE); arrow(ax, 1.7, 1, 2.9, 1); cylinder(ax, 4.2, 0, 1.2, 1, 'r', 'h₂'); note(ax, 2.6, -1.0, '⅓πr²h₁ = πr²h₂,  so  h₁ : h₂ = 3 : 1', 13); save(fig, ax, f'{D}/Q38_sol.png')
# Q45 - two cubes joined
fig, ax = new(6, 3.6); cube(ax, 2.5, 0, 2.5, '6 cm'); d = 0.45 * 2.5
for p, c in (([(0, 0), (2.5, 0), (2.5, 2.5), (0, 2.5)], FILL), ([(0, 2.5), (2.5, 2.5), (2.5 + d, 2.5 + d), (d, 2.5 + d)], '#eef4fc')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
dim(ax, 0, -0.25, 2.5, -0.25, '6 cm', off=(0, -0.25)); note(ax, 3, -1.25, '12 − 2 = 10 faces;  10 × 36 = 360 cm²', 13); save(fig, ax, f'{D}/Q45_sol.png')
# Q48 - SAS
fig, ax = new(6.8, 3.4)
for x0, (a, b, c) in ((0, 'DEF'), (5.2, 'XYZ')):
    P = {a: (x0 + 1.2, 2.4), b: (x0, 0), c: (x0 + 3.6, 0)}; ax.add_patch(Polygon(list(P.values()), fc=FILL, ec='black', lw=1.5)); ax.plot(*zip(P[a], P[c]), color='#c0392b', lw=2.4); ax.plot(*zip(P[b], P[c]), color=BLUE, lw=2.4)
    ax.add_patch(Wedge(P[c], 0.75, 135, 180, fc='#f3c98b', ec='black', lw=1)); note(ax, P[a][0], 2.75, a, 13); note(ax, P[b][0] - 0.3, -0.1, b, 13); note(ax, P[c][0] + 0.3, -0.1, c, 13)
note(ax, 4.5, -0.8, 'DF = XZ,  ∠F = ∠Z,  EF = YZ :  SAS', 13); save(fig, ax, f'{D}/Q48_sol.png')
# Q73, Q74 - paths (small moves near the start are drawn larger than to scale)
path(f'{D}/Q73_sol.png', [(0, 0), (12, 0), (12, -7), (-3, -7), (-3, 5), (0, 5)], ['12 km', '7 km', '13 km', '12 km', '1 km'], start='A', end='P', back='5 km south', sides=[-1, 1, 1, 1, 1], soff=(-0.9, -0.9), eoff=(1.0, 0.5), boff=(0.5, 0, 'left'))
path(f'{D}/Q74_sol.png', [(0, 0), (11, 0), (11, 12), (-12, 12), (-12, -7), (0, -7)], ['11 km', '12 km', '23 km', '19 km', '12 km'], start='A', end='P', back='7 km north', sides=[1, -1, 1, 1, -1], soff=(-1.3, 1.0), eoff=(1.4, -0.4), boff=(0.7, 0, 'left'))
