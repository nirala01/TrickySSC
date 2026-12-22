# Figures of 8 Sep 2022 Shift 3.  RAW=WORKDIR/raw python3 sep08s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
def canvas(w, h): fig, ax = new(w, h); ax.invert_yaxis(); return fig, ax   # picture coordinates of the printed diagram
K = dict(fc="none", ec="black", lw=1.8)
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
def par(out, ans=False):
    fig, ax = new(5.4, 3.9); m = math.tan(math.radians(48)); X = 1.7 / m
    for y, a, b, n in ((1.7, "A", "B", "L"), (0, "C", "D", "M")): two(ax, -2.6, y, 3.8, y); note(ax, -2.4, y - 0.28, a, 13); note(ax, 3.5, y - 0.28, b, 13); note(ax, (X if n == "L" else 0) + 0.32, y - 0.25, n, 13)
    two(ax, -1.3 / m, -1.3, 2.9 / m, 2.9); note(ax, 2.9 / m + 0.25, 2.8, "P", 13); note(ax, -1.3 / m + 0.35, -1.25, "Q", 13)
    ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=180, theta2=228, color=RED, lw=1.5)); note(ax, -0.85, -0.32, "48°", 13, RED)
    if ans: ax.add_patch(Arc((X, 1.7), 0.8, 0.8, theta1=48, theta2=180, color=BLUE, lw=1.5)); note(ax, X - 0.55, 2.3, "132°", 13, BLUE); ax.add_patch(Arc((X, 1.7), 1.1, 1.1, theta1=0, theta2=48, color=RED, lw=1.5)); note(ax, X + 0.95, 1.98, "48°", 13, RED); note(ax, 0.6, -1.9, "∠PLA = 180° − 48° = 132°", 12.5)
    save(fig, ax, out)
par(f"{D}/Q3_stem.png"); par(f"{D}/Q3_sol.png", True)
fig, ax = canvas(5.8, 5)
for x, y, w, h in ((25, 825, 208, 197), (86, 887, 199, 198), (167, 960, 213, 208)): ax.add_patch(Rectangle((x, y), w, h, fc="none", ec="black", lw=2.6))
for x, y, t in ((55, 857, 223), (130, 935, 301), (259, 925, 97), (200, 991, 60), (126, 1054, 13), (226, 1054, 112), (320, 1115, 567)): note(ax, x, y, str(t), 13)
for y, x0, t in ((845, 233, "Teachers"), (905, 285, "PhDs"), (1006, 380, "Researchers")): ax.plot([x0, 410], [y, y], color=BLUE, lw=1.3); ax.text(416, y, t, va="center", fontsize=12.5, color=BLUE)
ax.set_xlim(20, 530); save(fig, ax, f"{D}/Q11_stem.png")
def rhombus(out, ans=False):
    fig, ax = new(4.6, 5); v = 2 * math.tan(math.radians(50)); V = {"A": (-2, 0), "B": (0, v), "C": (2, 0), "D": (0, -v)}; ax.add_patch(Polygon(list(V.values()), fc=FILL if ans else "none", ec="black", lw=1.6)); ax.plot([-2, 2], [0, 0], "k", lw=1); ax.plot([0, 0], [-v, v], "k", lw=1)
    for n, (x, y) in V.items(): note(ax, x * 1.13, y * 1.1, n, 13)
    if ans: note(ax, 1.42, 0.27, "50°", 12, RED); note(ax, 0.3, 1.5, "40°", 12); note(ax, 0.3, -1.5, "40°", 12, BLUE); note(ax, 0.3, -0.18, "90°", 11); note(ax, 0, -3.1, "∠BDC = ∠CBD = 90° − 50° = 40°", 12.5)
    save(fig, ax, out)
rhombus(f"{D}/Q15_stem.png"); rhombus(f"{D}/Q15_sol.png", True)
crop(f"{RAW}/sep08s3_18_1.png", (8, 46, 508, 170), f"{D}/Q18_stem.png", 2)
bars(f"{D}/Q19_stem.png", ["1999", "2000", "2001", "2002", "2003", "2004", "2005"], [("", [40, 25, 60, 45, 65, 50, 75])], "", "Smartphones (in lakh) sold")
bars(f"{D}/Q91_stem.png", ["2016", "2017", "2018", "2019", "2020", "2021"], [("", [240, 310, 365, 390, 425, 370])], "Amount invested in raw materials (in ₹ lakh)", "")
# solution figures
fig, ax = new(3.8, 3.8); cube(ax, 0, 0, 2.4, "16 cm"); ax.plot([2.4, 2.4 * 0.45], [0, 2.4 * 1.45], color=RED, lw=1.6, ls="--"); note(ax, 1.3, 1.3, "16√3", 13, RED); note(ax, 1.6, -1.0, "6 × 16² = 1536 cm²", 12.5); save(fig, ax, f"{D}/Q25_sol.png")
path(f"{D}/Q41_sol.png", [(0, 0), (0, 6), (-8, 6)], ["6 m", "8 m"], start="School", end="Home", sides=[-1, 1], back="south-east", rev=False, soff=(0, -0.8), eoff=(0, 0.8), boff=(-0.5, -0.5, "right"))
fig, ax = new(6, 3.6); cube(ax, 0, 0, 2, "10 cm"); cuboid(ax, 4.2, 0.4, 1.6, 0.4, 0.8, "4 cm", "1 cm", "2 cm"); arrow(ax, 3.1, 0.8, 3.7, 0.8); note(ax, 2.8, -1.1, "1000 ÷ 8 = 125 cuboids", 12.5); save(fig, ax, f"{D}/Q67_sol.png")
path(f"{D}/Q82_sol.png", [(0, 0), (0, 6), (2, 6), (2, -5), (-3, -5), (-3, -2)], ["6 km", "2 km", "11 km", "5 km", "3 km"], start="Bus-stand", end="Junction", sides=[1, 1, 1, 1, 1], back="", soff=(-2.6, 0.3), eoff=(-1.8, 0.7))
