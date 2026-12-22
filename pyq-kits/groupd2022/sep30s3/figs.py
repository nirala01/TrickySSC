# Figures of 30 Sep 2022 Shift 3.  RAW=WORKDIR/raw python3 sep30s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
crop(f"{RAW}/sep30s3_4_1.png", (10, 38, 270, 344), f"{D}/Q4_stem.png", 2)
crop(f"{RAW}/sep30s3_68_1.png", (10, 58, 360, 166), f"{D}/Q68_stem.png", 2)
pie(f"{D}/Q12_stem.png", [("People who read fantasy", 30), ("People who read mystery", 15), ("People who read horror", 20), ("People who read fiction", 35)], cols=["#5b9bd5", "#e06666", "#7fc97f", "#b39ddb"])
venn3(f"{D}/Q38_stem.png", ["Sports", "Music", "Children"], (56, 77, 90, 14, 24, 42, 8))
fig, ax = plt.subplots(figsize=(6.6, 3.9)); v = [15, 25, 30, 35, 35, 30, 40]; ax.plot(range(7), v, marker="o", color=COL[0], lw=2.4); [ax.annotate(str(y), (x, y), (0, -17 if x == 5 else 9), textcoords="offset points", ha="center", fontsize=11.5) for x, y in enumerate(v)]
ax.set_xticks(range(7), range(2015, 2022)); ax.set_ylim(0, 50); ax.set_yticks(range(0, 51, 10)); ax.grid(axis="y", color="#ccc", lw=0.7); ax.set_ylabel("No. of cars sold (in thousands)"); ax.set_xlabel("Years"); [ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.savefig(f"{D}/Q61_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
def zed(out, ans=False):
    fig, ax = new(5, 4.4); s = math.radians(72); P = lambda y: 1 + y / math.tan(s)
    for y in (0, 2.4): ax.add_patch(FancyArrowPatch((-1.8, y), (4, y), arrowstyle="<|-|>", mutation_scale=15, lw=1.7, color="black", shrinkA=0, shrinkB=0))
    ax.plot([P(-1.1), P(3.5)], [-1.1, 3.5], "k", lw=1.7); a, b = (P(2.4), 2.4), (P(0), 0)
    ax.add_patch(Arc(a, 1, 1, theta1=180, theta2=252, color=RED, lw=1.6)); note(ax, a[0] - 0.75, 2.4 - 0.42, "72°", 13, RED); ax.add_patch(Arc(b, 1, 1, theta1=0, theta2=72, color=BLUE, lw=1.6)); note(ax, b[0] + (1.05 if ans else 0.75), 0.42, "a = 72°" if ans else "a", 13, BLUE)
    if ans: note(ax, 1.1, -1.5, "alternate interior angles are equal", 12)
    save(fig, ax, out)
zed(f"{D}/Q26_stem.png"); zed(f"{D}/Q26_sol.png", True)
fig, ax = new(6.4, 3.6); cube(ax, 0, 0, 1.6, "5 cm"); cuboid(ax, 3.6, 0, 1.6, 2.4, 0.8, "5 cm", "8 cm", "2 cm"); note(ax, 1.1, -0.95, "125 cm³", 12.5); note(ax, 4.5, -0.95, "80 cm³", 12.5); note(ax, 2.9, 0.8, "+", 20); save(fig, ax, f"{D}/Q9_sol.png")
path(f"{D}/Q21_sol.png", [(0, 0), (0, 9), (-4, 9), (-4, 11), (5, 11), (5, 0)], ["9 km", "4 km", "2 km", "9 km", "11 km"], start="A", end="M", sides=[-1, 0.7, 1, 0.7, -1.2], back="5 km", rev=True, soff=(-0.6, -0.7), eoff=(0.6, -0.7), boff=(0, 0.7, "center"))
path(f"{D}/Q56_sol.png", [(0, 0), (5, 0), (5, -5), (9, -5), (9, -3), (6, -3), (6, -1), (9, -1)], ["5 m", "5 m", "4 m", "2 m", "3 m", "2 m", "3 m (east)"], start="Start", end="Now", sides=[0.6, -1, -0.6, -1, 0.6, -1, 0.6], soff=(0, -0.7), eoff=(0.9, 0))
fig, ax = new(5, 3.4); V = [(0, 0), (4, 0), (3.65, 2), (-0.35, 2)]; ax.add_patch(Polygon(V, fc=FILL, ec="black", lw=1.6))
for (x, y), n, dx, dy in zip(V, "ABCD", (-0.2, 0.2, 0.2, -0.2), (-0.2, -0.2, 0.2, 0.2)): note(ax, x + dx, y + dy, n, 13)
for x, y, t in ((0.42, 0.25, "100°"), (3.45, 0.25, "80°"), (3.2, 1.72, "100°"), (0.12, 1.72, "80°")): note(ax, x, y, t, 12, BLUE)
note(ax, 1.9, -0.65, "x = 28;  ∠A + ∠B = 180°,  ∠C = ∠A", 12); save(fig, ax, f"{D}/Q73_sol.png")
fig, ax = new(6.6, 3.8); cuboid(ax, 0, 0, 3.2, 2.1, 1.1, "48 cm", "32 cm", "9 cm"); arrow(ax, 4.2, 1, 5.4, 1); cube(ax, 5.8, 0.2, 1.3, "12 cm"); note(ax, 6.7, -0.75, "8 cubes of 1728 cm³", 11.5); note(ax, 3.4, -1.3, "5 × 4 × 12² = 2880 cm²", 12.5); save(fig, ax, f"{D}/Q75_sol.png")
