# Figures of 26 Sep 2022 Shift 2.  python3 sep26s2/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
Arc = matplotlib.patches.Arc
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
pie(f"{D}/Q70_stem.png", [("May", 12), ("June", 18), ("July", 50), ("August", 20)], "Passes issued in 4 months (total 50)")
bars(f"{D}/Q76_stem.png", ["May", "June", "July", "August"], [("", [120, 180, 240, 140])], "", "Number of policies purchased", w=5.6, lim=300)
def par(out, ans=False):
    fig, ax = new(5.4, 3.6); d = 1.5
    for y, n in ((d, "l₁"), (0, "l₂")): two(ax, -2.4, y, 4, y); ax.text(4.2, y, n, fontsize=14, va="center")
    two(ax, -1.3, -1.3, 2.8, 2.8); ax.text(-1.55, -1.45, "p", fontsize=14)
    for x, y, t in ((1.15, 0.3, "1"), (2.0, 0.22, "2"), (1.0, -0.27, "3"), (1.85, -0.3, "4")): note(ax, x, y + d, t, 12)
    for x, y, t in ((-0.35, 0.3, "5"), (0.5, 0.22, "6"), (-0.55, -0.24, "7"), (0.3, -0.3, "8")): note(ax, x, y, t, 12)
    if ans: note(ax, 2.55, 1.2, "135°", 12.5, RED); note(ax, -1.2, -0.27, "45°", 12.5, RED); note(ax, 0.95, -0.3, "135°", 12.5, RED); note(ax, 0.9, -1.85, "5x + 35° = 135°, x = 20°", 12.5)
    save(fig, ax, out)
par(f"{D}/Q90_stem.png"); par(f"{D}/Q90_sol.png", True)
# solution figures
fig, ax = new(4.8, 3.8); ax.add_patch(Polygon([(0, 0), (4.2, 0.3), (3.4, 2.6), (0.7, 2.3)], fc=FILL, ec="black", lw=1.6)); ax.plot([0, 3.4], [0, 2.6], color=RED, lw=1.5, ls="--"); note(ax, 1.3, 1.75, "180°", 13, BLUE); note(ax, 2.6, 0.95, "180°", 13, BLUE); note(ax, 2.1, -0.5, "180° + 180° = 360°", 12.5); save(fig, ax, f"{D}/Q4_sol.png")
fig, ax = new(4.8, 4.8); ax.add_patch(Rectangle((0, 0), 4.2, 4.09, fc=FILL, ec="black", lw=1.6)); note(ax, 2.1, 4.35, "190 m", 13, BLUE); note(ax, 4.75, 2, "185 m", 13, BLUE); note(ax, 2.1, 2, "one round\n2 × (190 + 185) = 750 m", 12); note(ax, 2.1, -0.4, "3 × 750 = 2250 m", 12.5); save(fig, ax, f"{D}/Q9_sol.png")
fig, ax = new(5.6, 5.2); ax.add_patch(Rectangle((0, 0), 4.6, 1.9, fc=FILL, ec="none")); ax.add_patch(Polygon([(0, 1.9), (4.6, 1.9), (0, 3.8)], fc="#f3c98b", ec="none")); ax.plot([-0.5, 5.2], [0, 0], "k", lw=1.2); ax.plot([0, 0], [0, 3.8], "k", lw=2.4); ax.plot([4.6, 4.6], [0, 1.9], "k", lw=2.4); ax.plot([0, 4.6], [1.9, 1.9], "k--", lw=1.3); ax.plot([0, 4.6], [3.8, 1.9], "k", lw=1.3)
for x, y, t in ((-0.25, -0.25, "A"), (4.85, -0.25, "B"), (4.85, 1.95, "C"), (-0.25, 3.9, "D"), (-0.25, 1.9, "E")): note(ax, x, y, t, 13)
for x, y, t in ((2.3, -0.3, "36 m"), (-0.45, 0.95, "15 m"), (-0.45, 2.85, "15 m"), (5.05, 0.95, "15 m")): note(ax, x, y, t, 12, BLUE)
note(ax, 1.4, 2.45, "270 m²", 13); note(ax, 2.3, 0.95, "540 m²", 13); note(ax, 2.3, -0.85, "270 : 540 = 1 : 2", 12.5); save(fig, ax, f"{D}/Q25_sol.png")
fig, ax = new(6.2, 4.4); cuboid(ax, 0, 0.8, 1, 2.5, 1.5, "2", "5", "3"); arrow(ax, 2.2, 2, 3, 2); cuboid(ax, 3.9, 0, 2, 5, 3, "4", "10", "6"); note(ax, 3, -0.95, "30 → 240: 8 times", 12.5); save(fig, ax, f"{D}/Q31_sol.png")
path(f"{D}/Q72_sol.png", [(0, 0), (9, 0), (9, 5), (14, 5), (14, -3), (9, -3), (9, 0)], ["9 m", "5 m", "5 m", "8 m", "5 m", "3 m"], start="Start", end="End", sides=[1, 1, 1, 1, -1, 1], soff=(0, -1.2), eoff=(1.3, 0.7))
fig, ax = new(4.8, 4.6); s = math.sqrt(0.5)
for x, y, t, c in ((-s, s, "North-west (start)", BLUE), (s, s, "North-east", "#777"), (s, -s, "South-east (end)", RED)): arrow(ax, 0, 0, 2 * x, 2 * y); note(ax, 2.3 * x + (0.1 if x > 0 else -0.1), 2.3 * y, t, 12, c)
ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=-45, theta2=135, color=RED, lw=1.8)); note(ax, 1.15, 0, "180°", 12.5, RED); ax.plot([0, 0], [0, 1.2], color="#ccc", lw=1); note(ax, 0, 1.4, "N", 11, "#777"); save(fig, ax, f"{D}/Q94_sol.png")
