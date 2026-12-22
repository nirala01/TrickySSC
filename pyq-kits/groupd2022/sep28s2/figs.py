# Figures of 28 Sep 2022 Shift 2.  RAW=WORKDIR/raw python3 sep28s2/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
fig, ax = plt.subplots(figsize=(5.6, 4)); v = [50, 250, 150]; ax.plot(range(3), v, marker="o", color=COL[0], lw=2.4); [ax.annotate(str(y), (x, y), (0, 9), textcoords="offset points", ha="center", fontsize=12) for x, y in enumerate(v)]
ax.set_xticks(range(3), "ABC"); ax.set_xlim(-0.5, 2.5); ax.set_ylim(0, 280); ax.set_yticks(range(0, 251, 50)); ax.grid(axis="y", color="#ccc", lw=0.7); ax.set_ylabel("Number of sweatshirts"); ax.set_xlabel("Stores"); [ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.savefig(f"{D}/Q36_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
pie(f"{D}/Q76_stem.png", [("P", 30), ("Q", 35), ("R", 20), ("S", 15)])
crop(f"{RAW}/sep28s2_94_1.png", (0, 28, 250, 131), f"{D}/Q94_stem.png", 3)
fig, ax = new(4.6, 3); ax.add_patch(Rectangle((0, 0), 4, 2, fc=FILL, ec="black", lw=1.6)); note(ax, 2, -0.3, "2b = 14 cm", 12.5, BLUE); note(ax, 4.75, 1, "b = 7 cm", 12.5, BLUE); note(ax, 2, 1, "6b = 42 cm", 12.5); save(fig, ax, f"{D}/Q35_sol.png")
fig, ax = new(8, 3)
def lab(p, t, o): note(ax, p[0] + o[0], p[1] + o[1], t, 11.5)
for x0, P, t in ((0, [(0, 0), (2.4, 0), (3, 1.6), (0.6, 1.6)], "Parallelogram: diagonals bisect"), (4.2, [(0, 0), (2.6, 0), (2.6, 1.6), (0, 1.6)], "Rectangle: every angle 90°"), (8.2, [(0, 1), (0.8, 1.8), (2.6, 1), (0.8, 0.2)], "Kite: diagonals at 90°")):
    P = [(x + x0, y) for x, y in P]; ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); note(ax, x0 + 1.4, -0.45, t, 9)
    if x0 != 4.2: ax.plot(*zip(P[0], P[2]), color=BLUE, lw=1.2); ax.plot(*zip(P[1], P[3]), color=BLUE, lw=1.2)
    else: [ax.add_patch(Rectangle(q, 0.18, 0.18, fc="none", ec=RED, lw=1.1)) for q in ((x0, 0), (x0 + 2.42, 0), (x0, 1.42), (x0 + 2.42, 1.42))]
ax.add_patch(Rectangle((9.0, 1), 0.18, 0.18, fc="none", ec=RED, lw=1.1)); save(fig, ax, f"{D}/Q41_sol.png")
fig, ax = new(4, 4.6); cylinder(ax, 0, 0, 1, 2, "35 cm", "70 cm"); note(ax, 1, -0.75, "base 3850 cm² × 70 cm = 269500 cm³", 11.5); save(fig, ax, f"{D}/Q63_sol.png")
fig, ax = new(4.6, 4.4); P = [(2 * math.cos(math.radians(22.5 + 45 * i)), 2 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]; ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.7)); a, b = P[5], P[6]
ax.plot([b[0], b[0] + 1.2], [b[1], b[1]], "k--", lw=1.1); ax.add_patch(matplotlib.patches.Arc(b, 0.7, 0.7, theta1=0, theta2=45, color=RED, lw=1.5)); ax.add_patch(matplotlib.patches.Arc(b, 0.9, 0.9, theta1=45, theta2=180, color=BLUE, lw=1.5)); note(ax, b[0] + 0.7, b[1] + 0.25, "45°", 12, RED); note(ax, b[0] - 0.2, b[1] + 0.72, "135°", 12, BLUE); note(ax, 0, -2.4, "180° − 360°/8 = 135°", 12.5); save(fig, ax, f"{D}/Q66_sol.png")
path(f"{D}/Q82_sol.png", [(0, 0), (0, 10), (9, 10), (9, 3), (18, 3), (18, -4)], ["north", "east", "south", "east", "south"], start="Start", end="Now", sides=[1.7, 1, -1.7, 1, -1.7], soff=(0, -1.4), eoff=(0, -1.4))
fig, ax = new(5.6, 4); PT = {"C": (0, 2), "D": (4, 2), "E": (2, 0), "F": (-2, 0)}; ax.plot([0, 4], [2, 2], "k", lw=1.5); ax.plot([2, 2], [2, 0], "k--", lw=1.1); ax.plot([0, -2], [2, 0], "k--", lw=1.1)
for n, (x, y) in PT.items(): ax.plot(x, y, "o", color=BLUE); note(ax, x, y + (0.3 if y else -0.32), n, 13)
ax.add_patch(FancyArrowPatch(PT["F"], PT["E"], arrowstyle="-|>", mutation_scale=15, lw=1.7, color=RED)); note(ax, 0.2, 0.25, "east", 12, RED); ax.add_patch(FancyArrowPatch((4.7, 0.2), (4.7, 1), arrowstyle="-|>", mutation_scale=12, lw=1.2, color="black")); note(ax, 4.7, 1.2, "N", 12); save(fig, ax, f"{D}/Q89_sol.png")
fig, ax = new(4, 4); sphere(ax, 0, 0, 2, ""); note(ax, 0.9, 0.22, "9 cm", 12, BLUE); ax.text(0, -2.5, r"$4 \times \frac{22}{7} \times 81 = 1018\frac{2}{7}$ cm²", ha="center", va="center", fontsize=13); save(fig, ax, f"{D}/Q99_sol.png")
