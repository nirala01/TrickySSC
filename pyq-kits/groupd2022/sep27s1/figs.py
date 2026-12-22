# Figures of 27 Sep 2022 Shift 1.  python3 sep27s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
Arc = matplotlib.patches.Arc
pie(f"{D}/Q6_stem.png", [("October", 40), ("November", 20), ("December", 10), ("January", 30)])
fig, ax = plt.subplots(figsize=(7, 4.4)); ax.plot(range(10), [400, 350, 350, 300, 275, 375, 300, 325, 425, 450], marker="o", color=COL[0], lw=2.4, label="LMN")
ax.set_xticks(range(10), range(2012, 2022)); ax.set_yticks(range(0, 501, 50)); ax.set_ylim(0, 500); ax.grid(axis="y", color="#ccc", lw=0.7); ax.set_ylabel("Number of trucks sold (in thousands)"); ax.set_xlabel("Years"); ax.legend(loc="lower right"); [ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.savefig(f"{D}/Q7_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
venn3(f"{D}/Q15_stem.png", ["Doctors", "Nurses", "India"], (24, 56, 90, 14, 18, 32, 10))
def par(out, ans=False):
    fig, ax = new(6, 4.4); s = math.radians(76); P = lambda x, y: x + y / math.tan(s)   # slope 76 degrees, as in the answer
    for y, n in ((0, "m"), (2.2, "l")): ax.add_patch(FancyArrowPatch((-1.6, y), (5, y), arrowstyle="<|-|>", mutation_scale=15, lw=1.7, color="black", shrinkA=0, shrinkB=0)); note(ax, 5.3, y, n, 14)
    for x, n in ((0.4, "p"), (2.7, "q")): ax.add_patch(FancyArrowPatch((P(x, -1.1), -1.1), (P(x, 3.4), 3.4), arrowstyle="<|-|>", mutation_scale=15, lw=1.7, color="black", shrinkA=0, shrinkB=0)); note(ax, P(x, 3.4) - 0.3, 3.4, n, 14)
    a = (P(0.4, 2.2), 2.2); b = (2.7, 0); ax.add_patch(Arc(a, 0.9, 0.9, theta1=76, theta2=180, color=RED, lw=1.6)); note(ax, a[0] - 0.65, a[1] + 0.5, "104°", 12.5, RED); ax.add_patch(Arc(b, 0.9, 0.9, theta1=0, theta2=76, color=BLUE, lw=1.6)); note(ax, b[0] + (1.15 if ans else 0.75), b[1] + 0.42, "x = 76°" if ans else "x", 13, BLUE)
    if ans: ax.add_patch(Arc(a, 1.1, 1.1, theta1=0, theta2=76, color=BLUE, lw=1.6)); note(ax, a[0] + 0.9, a[1] + 0.42, "76°", 12.5, BLUE)
    save(fig, ax, out)
par(f"{D}/Q22_stem.png"); par(f"{D}/Q22_sol.png", True)
fig, ax = new(6, 3.6); ax.add_patch(Circle((-3.2, 0.9), 0.45, fc="#ffd966", ec="#c0392b", lw=1.4)); note(ax, -3.2, 0.15, "Sun (west)", 11)
for x, n in ((-0.8, "Shalini"), (2.6, "Sonal")): ax.add_patch(Circle((x, 1.25), 0.2, fc=FILL, ec="black")); ax.plot([x, x], [0, 1.05], "k", lw=2.5); note(ax, x, 1.75, n, 12, BLUE)
ax.plot([-0.8, 2.6], [0, 0], color="#777", lw=6, solid_capstyle="round"); note(ax, 0.9, -0.35, "shadow → east", 11.5); ax.add_patch(FancyArrowPatch((-0.5, 1.0), (0.8, 1.0), arrowstyle="-|>", mutation_scale=16, lw=1.7, color=RED)); note(ax, 0.6, 0.65, "faces east", 11.5, RED); ax.set_xlim(-4, 3.4); save(fig, ax, f"{D}/Q58_sol.png")
path(f"{D}/Q59_sol.png", [(0, 0), (0, 9), (-17, 9), (-17, 0)], ["9 m", "17 m", "9 m (south)"], start="Start", end="End", sides=[-1, -1, -1.6], soff=(0, -1.2), eoff=(0, -1.2))
fig, ax = new(5.4, 3.6); cuboid(ax, 0, 0, 4.8, 1.6, 2.4, "12 cm", "4 cm", "6 cm", "2(72 + 24 + 48) = 288 cm²"); save(fig, ax, f"{D}/Q92_sol.png")
fig, ax = new(4.4, 4.4); V = [(2 * math.cos(math.radians(60 * i)), 2 * math.sin(math.radians(60 * i))) for i in range(6)]; ax.add_patch(Polygon(V, fc=FILL, ec="black", lw=1.7)); [ax.plot([0, x], [0, y], color=BLUE, lw=1, ls="--") for x, y in V]; note(ax, 0, -2.05, "4 cm", 12, BLUE); note(ax, 0, -2.6, "6 × 4√3 = 24√3 cm²", 12.5); save(fig, ax, f"{D}/Q93_sol.png")
fig, ax = new(5.6, 4.6); u = math.radians(48); at = lambda r: (r * math.cos(u), r * math.sin(u)); O, Q, V, P = at(6), (0, 0), at(1.7), at(4.6); d = math.dist(V, P); S = (V[0] + d * math.sin(math.radians(72)) / math.sin(math.radians(60)), V[1])
ax.plot([0, O[0]], [0, O[1]], "k", lw=1.7); ax.plot([0, 6], [0, 0], "k", lw=1.7); ax.plot([V[0], 6], [V[1], V[1]], color=BLUE, lw=1.7); ax.plot([P[0], S[0]], [P[1], S[1]], color=RED, lw=1.7)
for (x, y), n, o in ((O, "O", (-0.25, 0.1)), (Q, "Q", (-0.25, -0.1)), (V, "V", (-0.25, 0.15)), (P, "P", (-0.25, 0.15)), (S, "S", (0, -0.28)), ((6, V[1]), "T", (0.25, 0)), ((6, 0), "R", (0.25, 0))): note(ax, x + o[0], y + o[1], n, 13)
for x, y, t in ((0.75, 0.28, "48°"), (V[0] + 0.8, V[1] + 0.28, "48°"), (S[0] - 0.55, S[1] + 0.25, "60°"), (S[0] + 0.45, S[1] + 0.3, "120°"), (P[0] + 0.02, P[1] - 0.65, "72°")): note(ax, x, y, t, 11.5, RED)
note(ax, 3, -0.7, "90° − 72° = 18°", 12.5); save(fig, ax, f"{D}/Q95_sol.png")
