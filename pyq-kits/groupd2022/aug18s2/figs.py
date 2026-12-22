# Figures of 18 Aug 2022 Shift 2.  python3 aug18s2/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RAW = os.environ.get("RAW", "/home/claude/work/raw")   # pictures taken out of the PDF (tools/adda/read.py)
def tri(ax, P, names, off): ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); [note(ax, p[0] + o[0], p[1] + o[1], n, 13) for p, n, o in zip(P, names, off)]
fig, ax = new(4.4, 3.6); a = math.radians(66); arrow(ax, 0, 0, 4, 0); arrow(ax, 0, 0, 0, 4); arrow(ax, 0, 0, 4 * math.cos(a), 4 * math.sin(a)); ax.plot([0.3, 0.3, 0], [0, 0.3, 0.3], "k", lw=1); note(ax, 1.4, 0.8, "66°", 14, BLUE); note(ax, 0.42, 2.3, "24°", 13, RED); note(ax, 1.9, -0.55, "66° + 24° = 90°", 12.5); save(fig, ax, f"{D}/Q15_sol.png")
fig, ax = new(4.4, 4.2); P = [(2 * math.cos(math.radians(22.5 + 45 * i)), 2 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]; ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); (x0, y0), (x1, y1) = P[5], P[6]
ax.plot([x1, x1 + 1.2], [y1, y1], "k--", lw=1.3); note(ax, x1 - 0.2, y1 + 0.42, "135°", 12.5, BLUE); note(ax, x1 + 0.75, y1 + 0.25, "45°", 12.5, RED); note(ax, 0, -2.5, "360° ÷ 45° = 8 sides", 12.5); save(fig, ax, f"{D}/Q17_sol.png")
fig, ax = new(5.2, 1.8); ax.plot([0, 27], [0, 0], "k", lw=2)
for x, n in ((0, "A"), (11, "B"), (27, "C")): ax.plot(x, 0, "o", color=BLUE, ms=8); note(ax, x, 1.6, n, 13)
dim(ax, 0, -1.2, 11, -1.2, "x + 3 = 11", off=(0, -1.3)); dim(ax, 11, -1.2, 27, -1.2, "2x = 16", off=(0, -1.3)); dim(ax, 0, 3.4, 27, 3.4, "4x − 5 = 27", off=(0, 1.3)); save(fig, ax, f"{D}/Q31_sol.png")
fig, ax = new(6, 2.8); ax.add_patch(Rectangle((0, 0), 63, 16, fc=FILL, ec="black", lw=1.6)); ax.plot([0, 63], [0, 16], color=RED, lw=1.6); note(ax, 30, 10.5, "65 m", 12.5, RED); note(ax, 31, -3, "63 m", 12.5, BLUE); note(ax, 67.5, 8, "16 m", 12.5, BLUE); note(ax, 31, -9, "2 × (63 + 16) = 158 m", 12.5); save(fig, ax, f"{D}/Q43_sol.png")
fig, ax = new(4.4, 4); A, B, C = (0, 2), (2, 3), (3, 1); ax.add_patch(Polygon([A, B, C], fc=FILL, ec="black", lw=1.6)); arrow(ax, -0.4, 0, 3.9, 0); arrow(ax, 0, -0.4, 0, 3.8)
for p, t, o in ((A, "(0, 2)", (-0.45, 0.1)), (B, "(2, 3)", (0.1, 0.25)), (C, "(3, 1)", (0.45, -0.1))): ax.plot(*p, "o", color=BLUE); note(ax, p[0] + o[0], p[1] + o[1], t, 12)
note(ax, 1.65, 2.0, "2.5", 13, BLUE); save(fig, ax, f"{D}/Q66_sol.png")
path(f"{D}/Q89_sol.png", [(0, 0), (0, -42), (-9, -42), (-9, -12), (-28, -12)], ["42 m", "2 m", "30 m", "10 m"], start="Start", end="Q", sides=[1, 1, 1, -1], soff=(0, 3), eoff=(-3, 0))
path(f"{D}/Q94_sol.png", [(0, 0), (-50, 0), (-50, 70), (-65, 70), (-65, 40), (-30, 40), (-30, 30), (0, 30)], ["50 m", "70 m", "15 m", "30 m", "          35 m", "10 m", "30 m"], start="Bus stop", end="School", sides=[1, 1, -1, -1, 1, 1, -1], back="30 m", soff=(10, -5), eoff=(8, 6), boff=(3, 0, "left"))
