# Solution figures of Set 79: Q26 Q28 Q40 Q55 Q67.  python3 set79/figs.py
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
fig, ax = new(5.6, 4.2); B, C, A = (0, 0), (6, 0), (1, 4.9); M = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)   # AB = 5, BC = 6, CA = 7 to scale
ax.add_patch(Polygon([A, B, C], fc=FILL, ec="black", lw=1.6)); ax.add_patch(Polygon([M(A, B), M(B, C), M(C, A)], fc="white", ec=RED, lw=1.6))
for p, n, o in ((A, "A", (0, 0.3)), (B, "B", (-0.25, -0.15)), (C, "C", (0.25, -0.15))): note(ax, p[0] + o[0], p[1] + o[1], n, 13)
note(ax, 0.1, 2.9, "5 cm", 12, BLUE); note(ax, 4.0, 2.95, "7 cm", 12, BLUE); note(ax, 3, -0.32, "6 cm", 12, BLUE)
note(ax, 1.4, 1.0, "3.5", 11.5, RED); note(ax, 3.62, 1.15, "2.5", 11.5, RED); note(ax, 2.0, 2.68, "3", 11.5, RED); note(ax, 3, -0.95, "3 + 2.5 + 3.5 = 9 cm", 12.5); save(fig, ax, f"{D}/Q26_sol.png")
bisect_quad(f"{D}/Q28_sol.png", ["∠W + ∠X = 74° + 58° = 132°", "∠ZOY = 132° ÷ 2 = 66°"], names="WXYZO")
fig, ax = new(6.4, 4.4); cuboid(ax, 0, 0, 5.1, 3.9, 1.5, "34 m", "26 m", "10 m", "34 × 10 × 26 = 8840 m³"); save(fig, ax, f"{D}/Q40_sol.png")
towns(f"{D}/Q55_sol.png", {"F": (0, 0), "H": (2, 0), "G": (0, 2), "I": (2, 2), "J": (3.6, 2), "K": (5.2, 2)}, [("F", "G", "", (0, 0)), ("F", "H", "", (0, 0)), ("H", "I", "", (0, 0)), ("I", "J", "", (0, 0)), ("J", "K", "", (0, 0))], "K is to the north-east of F", red=("F", "K"))
path(f"{D}/Q67_sol.png", [(0, 0), (0, 45), (44, 45), (44, -15), (-12, -15), (-12, 0)], ["45 km", "44 km", "60 km", "56 km", "15 km"], sides=[-1, 1, 1, 1, 1], back="12 km east", soff=(4, 0), eoff=(-4, 1), boff=(5, 5, "right"))
