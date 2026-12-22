# Figures of 17 Aug 2022 Shift 1.  python3 aug17s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RAW = os.environ.get("RAW", "/home/claude/work/raw")   # pictures taken out of the PDF (tools/adda/read.py)
def tri(ax, P, names, off): ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); [note(ax, p[0] + o[0], p[1] + o[1], n, 13) for p, n, o in zip(P, names, off)]
venn3(f"{D}/Q6_stem.png", ["Medal winners", "Gymnasts", "Girls"], [12, 23, 25, 8, 16, 14, 11])
crop(f"{RAW}/aug17s1_27_1.png", (22, 33, 216, 198), f"{D}/Q27_stem.png", 3)
def para(out, sol=False):
    fig, ax = new(5, 3.4); P = [(0, 0), (6, 0), (7, 3.6), (1, 3.6)]; ax.add_patch(Polygon(P, fc=FILL if sol else "none", ec="black", lw=1.6)); ax.plot([0, 7], [0, 3.6], "k", lw=1.3); ax.plot([6, 1], [0, 3.6], "k", lw=1.3)
    for (x, y), n, o in zip(P + [(3.5, 1.8)], "ABCDO", ((-0.3, -0.2), (0.3, -0.2), (0.3, 0.2), (-0.3, 0.2), (0, 0.4))): note(ax, x + o[0], y + o[1], n, 13)
    L = ("5", "3", "5", "3") if sol else ("x + 3", "y + 2", "2x + y", "3y")
    for x, y, t in zip((1.35, 4.95, 5.75, 1.9), (1.15, 1.25, 2.5, 2.4), L): note(ax, x, y, t, 12.5, BLUE)
    if sol: note(ax, 3.4, -0.8, "y = 1, x = 2: OA = OC = 5, OB = OD = 3", 12.5)
    save(fig, ax, out)
para(f"{D}/Q33_stem.png"); para(f"{D}/Q33_sol.png", True)
bars(f"{D}/Q47_stem.png", ["2012", "2013", "2014", "2015", "2016"], [("", [11.7, 18.2, 14.5, 12.6, 18.9])], "Production of an organisation", "Production (in tons)", lim=21, w=5.8, h=3.9)
pie(f"{D}/Q84_stem.png", [("Direct labour cost", 24), ("Direct material cost", 30), ("Advertisement", 10), ("Manufacturing cost", 28), ("Transportation", 8)], "Expenditure on a scientific calculator")
# solution figures
fig, ax = new(5.4, 3.8); cube(ax, 0, 0, 3, "2 m"); ax.add_patch(Rectangle((-2.6, 2.1), 2.6, 0.35, fc="#9cc3ea", ec="black", lw=1.1)); arrow(ax, -2.4, 2.75, -0.6, 2.75); note(ax, -1.5, 3.1, "2 m/s", 12); note(ax, -1.4, 1.75, "radius 3.5 cm", 11.5, BLUE); note(ax, 1, -1.05, "8 m³ ÷ 0.0077 m³ per second ≈ 1039 s ≈ 17.3 min", 12); save(fig, ax, f"{D}/Q42_sol.png")
path(f"{D}/Q46_sol.png", [(0, 0), (0, 200), (-300, 200), (-300, 600), (-1300, 600)], ["200 m", "300 m", "400 m", "1 km"], start="Start", end="End", sides=[-1, 1, 1, -1], soff=(0, -60), eoff=(0, -70))
fig, ax = new(4.8, 3.8); h = 3; b = h / math.tan(math.radians(70)); A, B, C = (b, h), (0, 0), (2 * b, 0); tri(ax, [A, B, C], "ABC", ((0.35, 0.15), (-0.25, -0.15), (0.25, -0.15))); u = math.radians(110); ax.plot([A[0], A[0] + 1.6 * math.cos(u)], [A[1], A[1] + 1.6 * math.sin(u)], "k--", lw=1.4)
for x, y, t, c in ((b, h - 0.75, "40°", RED), (0.42, 0.28, "70°", RED), (2 * b - 0.42, 0.28, "70°", RED), (b - 0.95, h + 0.05, "140°", BLUE)): note(ax, x, y, t, 12, c)
note(ax, b, -0.75, "180° − 40° = 140° = 70° + 70°", 12.5); save(fig, ax, f"{D}/Q76_sol.png")
path(f"{D}/Q82_sol.png", [(0, 0), (0, 200), (-300, 200), (-300, 600), (0, 600)], ["200 m", "300 m", "400 m", "300 m"], start="Start", end="End", sides=[-1, -1, 1, 1], back="600 m", rev=True, soff=(0, -45), eoff=(50, 30), boff=(20, 80, "left"), bshift=(8, 0))
fig, ax = new(4, 4); cube(ax, 0, 0, 3, "6 cm"); note(ax, 1.5, 1.5, "perimeter\n24 cm", 12); note(ax, 2, -1.0, "6 × 6 × 6 = 216 cm³", 12.5); save(fig, ax, f"{D}/Q94_sol.png")
