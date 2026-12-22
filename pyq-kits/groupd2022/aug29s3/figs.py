# Figures of 29 Aug 2022 Shift 3.  python3 aug29s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
Arc = matplotlib.patches.Arc
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
venn3(f"{D}/Q34_stem.png", ["Painters", "Musicians", "Surgeons"], [140, 120, 100, 30, 40, 35, 10])
venn3(f"{D}/Q49_stem.png", ["Tennis", "Cricket", "Baseball"], [219, 400, 307, 170, 120, 100, 80])
fig, ax = plt.subplots(figsize=(7, 4.4)); X = range(5)   # as printed: 2020 dotted, 2021 solid, values on the points
for nm, v, ls, m, c, dy in (("2020", [75, 105, 65, 80, 70], ":", "s", COL[1], (-13, 8, -14, 8, -14)), ("2021", [90, 65, 80, 60, 90], "-", "o", COL[0], (8, -14, 8, -14, 8))):
    ax.plot(X, v, ls=ls, marker=m, color=c, lw=2.4, label=nm); [ax.annotate(str(y), (x, y), (0, d), textcoords="offset points", ha="center", fontsize=11, color=c) for x, y, d in zip(X, v, dy)]
ax.set_xticks(X, list("ABCDE")); ax.set_ylim(0, 125); ax.set_xlabel("Shops"); ax.set_ylabel("Sales (in thousand numbers)"); ax.grid(axis="y", color="#ccc", lw=0.6); [ax.spines[s].set_visible(False) for s in ("top", "right")]
ax.legend(loc="lower center", ncol=2, frameon=False); fig.savefig(f"{D}/Q54_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
# solution figures
path(f"{D}/Q11_sol.png", [(0, 0), (-25, 0), (-25, 5), (-10, 5), (-10, 0)], ["25 m", "5 m", "15 m", "5 m"], start="Start", end="End", sides=[1, 1, 1, 1], back="10 m (east)", soff=(3.4, 0), eoff=(-10.5 + 10, -7), boff=(0, -3.6, "center"), bshift=(0, -1.4))
fig, ax = new(3.8, 3.8); cube(ax, 0, 0, 2.4, "9 cm"); note(ax, 1.6, -1.0, "9 × 9 × 9 = 729 cm³", 12.5); save(fig, ax, f"{D}/Q50_sol.png")
fig, ax = new(4.6, 5); V = [(2 * math.sin(2 * math.pi * i / 13), 2 * math.cos(2 * math.pi * i / 13)) for i in range(13)]; ax.add_patch(Polygon(V, fc=FILL, ec="black", lw=1.6)); [ax.plot(*zip(V[0], V[i]), color=RED, lw=0.9) for i in range(2, 12)]
note(ax, 0, -2.4, "13 sides, 10 diagonals from one corner", 12); note(ax, 0, -2.8, "13 × 10 ÷ 2 = 65;  11 × 180° = 1980°", 12); save(fig, ax, f"{D}/Q53_sol.png")
fig, ax = new(3.8, 3.8); cube(ax, 0, 0, 2.4, "13 cm"); note(ax, 1.6, -1.0, "6 × 13² = 6 × 169 = 1014 cm²", 12.5); save(fig, ax, f"{D}/Q63_sol.png")
path(f"{D}/Q77_sol.png", [(0, 0), (-41, 0), (-41, 84), (51, 84), (51, 0), (32, 0)], ["41 m", "84 m", "92 m", "84 m", "19 m"], start="A", end="B", sides=[-1, 1, 1, 1, 0.8], back="32 m", rev=True, soff=(0, 7), eoff=(0, 7), boff=(0, -7, "center"))
fig, ax = new(4.6, 3.8); ax.add_patch(Polygon([(0, 0), (4, 0), (0, 2.6)], fc=FILL, ec="black", lw=1.6)); ax.plot([0.3, 0.3, 0], [0, 0.3, 0.3], "k", lw=1.2)
for x, y, t in ((-0.2, -0.2, "A"), (4.2, -0.15, "B"), (-0.1, 2.85, "C")): note(ax, x, y, t, 13)
note(ax, 0.75, 0.5, "90°", 13, RED); note(ax, 2, -0.7, "A = B + C, so 2A = 180° and A = 90°", 12.5); save(fig, ax, f"{D}/Q95_sol.png")
