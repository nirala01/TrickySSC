# Solution figures of Set 87: Q26 Q28 Q42 Q45 Q64 Q71.  python3 set87/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
def towns(out, pts, lines, low, red=None, w=5.6, h=4.2):   # places as dots, black lines between them, red arrow = the direction asked
    fig, ax = new(w, h)
    for a, b, t, o in lines: ax.plot(*zip(pts[a], pts[b]), color="black", lw=1.5); note(ax, (pts[a][0] + pts[b][0]) / 2 + o[0], (pts[a][1] + pts[b][1]) / 2 + o[1], t, 11.5)
    if red: ax.add_patch(FancyArrowPatch(pts[red[0]], pts[red[1]], arrowstyle="-|>", mutation_scale=16, lw=1.7, color=RED, ls="--"))
    for n, (x, y) in pts.items(): ax.plot(x, y, "o", color=BLUE, ms=7); note(ax, x, y + (0.32 if y > 0.5 else -0.32), n, 13, BLUE)
    X = max(x for x, _ in pts.values()) + 0.8; Y = max(y for _, y in pts.values())
    ax.add_patch(FancyArrowPatch((X, Y - 0.6), (X, Y), arrowstyle="-|>", mutation_scale=12, lw=1.2, color="black")); note(ax, X, Y + 0.22, "N", 12)
    note(ax, sum(x for x, _ in pts.values()) / len(pts), min(y for _, y in pts.values()) - 0.85, low, 12.5); save(fig, ax, out)
right_tri(f"{D}/Q26_sol.png", 5, 5, "20 m", "20 m", "", "45°", low="tan 45° = 1, height = 20 m")
fig, ax = new(5.6, 4.6); P = [(-3.2, 0), (0, -2.4), (3.2, 0), (0, 2.4)]; ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); ax.plot([-3.2, 3.2], [0, 0], color=RED, lw=1.4); ax.plot([0, 0], [-2.4, 2.4], color=RED, lw=1.4)
ax.plot([0.2, 0.2, 0], [0, 0.2, 0.2], "k", lw=1); note(ax, 1.6, -0.25, "16 cm", 12, RED); note(ax, -0.5, 1.0, "12 cm", 12, RED); note(ax, 2.15, 1.45, "20 cm", 12, BLUE); note(ax, 0, -2.9, "½ × 24 × 32 = 384 cm²", 12.5); save(fig, ax, f"{D}/Q28_sol.png")
bisect_quad(f"{D}/Q42_sol.png", ["∠A + ∠B = 62° + 19° = 81°", "∠DOC = 81° ÷ 2 = 40.5°"], names="ABCDO")
fig, ax = new(5, 6)   # section of the solid, to scale
ax.add_patch(Rectangle((-1.4, 0), 2.8, 4.8, fc=FILL, ec="black", lw=1.6)); ax.add_patch(Polygon([(-0.7, 4.8), (0.7, 4.8), (0, 2.4)], fc="white", ec=RED, lw=1.6)); ax.add_patch(Wedge((0, 0), 1.4, 0, 180, fc="white", ec=RED, lw=1.6)); ax.plot([-1.37, 1.37], [0, 0], color="white", lw=2.4)
dim(ax, -1.75, 0, -1.75, 4.8, "48 cm", off=(-0.5, 0)); dim(ax, 0, 4.98, 0.7, 4.98, "7 cm", off=(0, 0.2)); ax.plot([0, 0], [2.4, 4.8], color=BLUE, lw=1, ls="--"); note(ax, 0, 2.15, "24 cm deep", 11, BLUE); note(ax, 0.85, 3.5, "25 cm", 11, RED); dim(ax, 0, -0.2, 1.4, -0.2, "14 cm", off=(0, -0.22))
note(ax, 0, -0.95, "4224 + 1232 + 550 + 462 = 6468 cm²", 12.5); save(fig, ax, f"{D}/Q45_sol.png")
towns(f"{D}/Q64_sol.png", {"B": (0, 3), "A": (5, 3), "C": (5, 0), "D": (2, 0), "E": (2, 1.4)}, [("B", "A", "", (0, 0)), ("A", "C", "", (0, 0)), ("C", "D", "", (0, 0)), ("D", "E", "", (0, 0))], "A is to the north-east of E", red=("E", "A"))
towns(f"{D}/Q71_sol.png", {"A": (0, 0), "B": (4.2, 0), "C": (4.2, 2.8), "D": (0, 2.8)}, [("A", "B", "6 km", (0, -0.28)), ("B", "C", "4 km", (0.5, 0)), ("C", "D", "6 km", (0, 0.28))], "D is to the north of A", red=("A", "D"))
