# Figures of 29 Sep 2022 Shift 3.  RAW=WORKDIR/raw python3 sep29s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
fig, ax = plt.subplots(figsize=(6.8, 4)); v = [700, 820, 750, 950, 450, 880, 1000]; ax.plot(range(7), v, marker="o", color=COL[0], lw=2.4); [ax.annotate(str(y), (x, y), (0, -17 if x in (2, 4) else 9), textcoords="offset points", ha="center", fontsize=11) for x, y in enumerate(v)]
ax.set_xticks(range(7), range(2016, 2023)); ax.set_ylim(0, 1200); ax.set_yticks(range(0, 1201, 200)); ax.grid(axis="y", color="#ccc", lw=0.7); ax.set_ylabel("Sale (in thousands)"); ax.set_xlabel("Year"); ax.set_title("Sale of a shopkeeper (in thousands)", fontsize=13); [ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.savefig(f"{D}/Q8_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
bars(f"{D}/Q73_stem.png", ["X", "Y", "Z", "A"], [("Phones", [48, 52, 60, 44])], ylabel="Number of phones sold", w=5.8, h=4.2, lim=68)
crop(f"{RAW}/sep29s3_75_1.png", (0, 52, 232, 114), f"{D}/Q75_stem.png", 3)
def three(out, ans=False):
    fig, ax = new(6, 4.2); O = (0, 0); P = (1.6 / math.tan(math.radians(35)), 1.6); Q = (1.6 / math.tan(math.radians(43)), -1.6); L, Rr = -1.9, 4.2
    for y, a, b in ((1.6, "A", "B"), (0, "E", "F"), (-1.6, "C", "D")): ax.plot([L, Rr], [y, y], "k", lw=1.7); note(ax, L - 0.25, y, a, 13); note(ax, Rr + 0.25, y, b, 13)
    for X, n, dy in ((P, "P", 0.28), (Q, "Q", -0.28)): ax.plot([0, X[0]], [0, X[1]], "k", lw=1.7); note(ax, X[0], X[1] + dy, n, 13)
    note(ax, 0.02, -0.33, "O", 13)
    ax.add_patch(Arc(P, 1.3, 1.3, theta1=180, theta2=215, color=RED, lw=1.5)); note(ax, P[0] - 1.0, 1.3, "35°", 12, RED); ax.add_patch(Arc(Q, 1.3, 1.3, theta1=137, theta2=180, color=RED, lw=1.5)); note(ax, Q[0] - 0.95, -1.25, "43°", 12, RED)
    if ans: ax.add_patch(Arc(O, 0.9, 0.9, theta1=35, theta2=180, color=BLUE, lw=1.6)); note(ax, -0.35, 0.65, "145°", 12, BLUE); ax.add_patch(Arc(O, 1.2, 1.2, theta1=180, theta2=317, color=BLUE, lw=1.6)); note(ax, -0.45, -0.85, "137°", 12, BLUE); note(ax, 1.1, -2.3, "145° + 137° = 282°", 12.5)
    save(fig, ax, out)
three(f"{D}/Q95_stem.png"); three(f"{D}/Q95_sol.png", True)
fig, ax = new(5.6, 3.8); cuboid(ax, 0, 0, 4.5, 1.8, 3, "15 m", "6 m", "10 m", "2 × 150 = 2 × 25 × 6;  V = 900 m³"); save(fig, ax, f"{D}/Q2_sol.png")
path(f"{D}/Q6_sol.png", [(0, 0), (12, 0), (12, 5), (0, 5), (0, 0.6)], ["12 m", "5 m", "12 m", "5 m (south)"], start="Start", end="", sides=[-0.7, -1, 0.7, -1.8], soff=(-0.6, -1.3), eoff=(0, 0))
fig, ax = new(4.6, 4.4); V = [(2 * math.cos(math.radians(18 + 36 * i)), 2 * math.sin(math.radians(18 + 36 * i))) for i in range(10)]; V = [(2 * math.cos(math.radians(36 * i + 0)), 2 * math.sin(math.radians(36 * i + 0))) for i in range(10)]; V = [(2 * math.cos(math.radians(36 * i - 72)), 2 * math.sin(math.radians(36 * i - 72))) for i in range(10)]
ax.add_patch(Polygon(V, fc=FILL, ec="black", lw=1.7)); a, b = V[9], V[0]; ax.plot([b[0], b[0] + 1.1], [b[1], b[1]], "k--", lw=1.1); ax.add_patch(Arc(b, 0.9, 0.9, theta1=0, theta2=36, color=RED, lw=1.5)); ax.add_patch(Arc(b, 0.8, 0.8, theta1=36, theta2=180, color=BLUE, lw=1.5)); note(ax, b[0] + 0.8, b[1] + 0.24, "36°", 12, RED); note(ax, b[0] - 0.12, b[1] + 0.68, "144°", 12, BLUE); note(ax, 0, -2.4, "n = 360° ÷ 36° = 10", 12.5); save(fig, ax, f"{D}/Q14_sol.png")
path(f"{D}/Q24_sol.png", [(0, 0), (-1, 0), (-1, -2), (-2, -2)], ["1 km (west)", "2 km (south)", "1 km (west)"], start="Start", end="Now", sides=[-1, 2.1, -1], soff=(0.1, -0.22), eoff=(-0.05, -0.22))
fig, ax = new(4, 4); ax.add_patch(Circle((0, 0), 2, fc=FILL, ec="black", lw=1.7)); ax.plot([-2, 2], [0, 0], color=BLUE, lw=1.6); note(ax, 0, 0.25, "38.5 cm", 12.5, BLUE); note(ax, 0, -2.45, "22/7 × 38.5 = 121 cm", 12.5); save(fig, ax, f"{D}/Q44_sol.png")
