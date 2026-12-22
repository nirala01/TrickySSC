# Figures of 5 Sep 2022 Shift 1.  python3 sep05s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
from matplotlib.patches import FancyBboxPatch
def canvas(w, h): fig, ax = new(w, h); ax.invert_yaxis(); return fig, ax
fig, ax = canvas(6.4, 4.8); K = dict(fc="none", ec="black", lw=1.8)   # picture coordinates of the printed diagram
ax.add_patch(Rectangle((82, 50), 42, 180, **K)); ax.add_patch(Polygon([(103, 68), (156, 108), (136, 187), (66, 187), (46, 108)], **K)); ax.add_patch(Rectangle((14, 98), 172, 50, **K)); ax.add_patch(FancyBboxPatch((46, 137), 112, 60, boxstyle="round,pad=10", **K))
for x, y, t in ((103, 59, 23), (103, 85, 34), (28, 113, 11), (65, 112, 12), (103, 112, 41), (138, 112, 13), (172, 113, 14), (68, 138, 3), (103, 138, 13), (138, 138, 4), (45, 165, 7), (72, 165, 8), (103, 167, 24), (133, 165, 9), (155, 185, 10), (103, 197, 5), (103, 219, 16)): note(ax, x, y, str(t), 11.5)
for y, x0, t in ((57, 124, "Hostellers"), (87, 128, "Sportspersons"), (120, 186, "Males"), (168, 168, "Rank holders")): ax.plot([x0, 205], [y, y], color=BLUE, lw=1.2); ax.text(208, y, t, va="center", fontsize=12, color=BLUE)
ax.set_xlim(10, 270); save(fig, ax, f"{D}/Q8_stem.png")
lines(f"{D}/Q10_stem.png", ["2015", "2016", "2017", "2018", "2019"], [("Company A", [164, 225, 305, 387, 345]), ("Company B", [120, 297, 408, 432, 426]), ("Company C", [198, 278, 367, 476, 462])], "Expenditures (₹ lakh) of three companies", "", lim=560)
fig, ax = canvas(6.2, 4.8); ax.add_patch(Polygon([(112, 105), (112, 197), (236, 197)], **K)); ax.add_patch(Polygon([(208, 100), (262, 148), (246, 226), (176, 226), (156, 148)], **K)); ax.add_patch(Circle((280, 168), 46, **K)); ax.add_patch(Rectangle((140, 172), 56, 96, **K))
for x, y, t in ((128, 160, 2), (208, 128, 7), (247, 163, 3), (290, 168, 4), (153, 185, 5), (183, 185, 6), (207, 190, 1), (187, 211, 8), (165, 248, 9)): note(ax, x, y, str(t), 11.5)
for x, y, t in ((88, 160, "Walkers"), (208, 90, "Strollers"), (346, 168, "Prams"), (168, 279, "Highchairs")): note(ax, x, y, t, 12, BLUE)
ax.set_xlim(66, 366); save(fig, ax, f"{D}/Q96_stem.png")
# solution figures
fig, ax = new(4.6, 3.4); ax.add_patch(Rectangle((0, 0), 3, 2, fc=FILL, ec="black", lw=1.6)); note(ax, 1.5, -0.25, "30 cm", 13, BLUE); note(ax, 3.45, 1, "20 cm", 13, BLUE); note(ax, 1.5, 1, "area 600 = 6 × perimeter 100", 11); save(fig, ax, f"{D}/Q6_sol.png")
fig, ax = new(5, 3.8); ax.add_patch(Circle((3, 1.2), 0.3, fc="#ffd24d", ec="#c98a00")); note(ax, 3, 1.75, "Sun (east)", 12); ax.plot([0, 0], [1.2, 1.9], color="#7a4a1c", lw=6); ax.add_patch(Circle((0, 2.2), 0.5, fc="#9ccc65", ec="#558b2f")); ax.plot([0, -2], [1.2, 1.2], color="#777", lw=7, alpha=0.6); note(ax, -1.4, 0.8, "shadow (west)", 12); arrow(ax, 0, -1.4, 0, 0.6); note(ax, 1.75, -0.4, "Tamanna walks north", 12, BLUE); save(fig, ax, f"{D}/Q27_sol.png")
fig, ax = new(4, 4); sphere(ax, 0, 0, 2, ""); note(ax, 0.8, 0.22, "r = 7 cm", 12, BLUE); note(ax, 0, -2.5, "4 × 22/7 × 49 = 616 cm²", 12.5); save(fig, ax, f"{D}/Q32_sol.png")
path(f"{D}/Q34_sol.png", [(0, 0), (-50, 0), (-50, 20), (-97, 20), (-97, -55), (-50, -55), (-50, -35), (0, -35), (0, -25)], ["50 m", "20 m", "47 m", "75 m", "47 m", "20 m", "50 m", "10 m"], start="P", end="Q", sides=[1, -0.9, -0.7, -0.9, -0.7, 0.9, -0.7, -0.9], back="25 m", soff=(5, 4), eoff=(6, 3), boff=(4, 0, "left"))
fig, ax = new(5, 4); cuboid(ax, 0, 0, 3, 5 * 0.7, 4 * 0.7, "3 cm", "5 cm", "4 cm", "3 × 4 × 5 = 60 cm³"); save(fig, ax, f"{D}/Q35_sol.png")
def rhombus(out, half, given, ans, ga, aa):   # A left, B top, C right, D bottom; half = half diagonals
    fig, ax = new(4.6, 4.4); h, v = half; V = {"A": (-h, 0), "B": (0, v), "C": (h, 0), "D": (0, -v)}; ax.add_patch(Polygon(list(V.values()), fc=FILL, ec="black", lw=1.6)); ax.plot([-h, h], [0, 0], "k", lw=1); ax.plot([0, 0], [-v, v], "k", lw=1)
    for n, (x, y) in V.items(): note(ax, x * 1.12, y * 1.12, n, 13)
    note(ax, *ga, given, 12, RED); note(ax, *aa, ans, 12, BLUE); note(ax, 0.32, -0.18, "90°", 11); return fig, ax
fig, ax = rhombus("", (2, 2 * math.tan(math.radians(40))), "40°", "50°", (1.4, 0.22), (-0.28, -1.05)); note(ax, 0.35, 1.0, "50°", 12); note(ax, 0, -2.25, "∠ADB = ∠DBC = 90° − 40° = 50°", 12.5); save(fig, ax, f"{D}/Q50_sol.png")
fig, ax = new(6, 3.4)
for x0, k, t in ((0, 2, "48 cm²"), (2.8, 3, "108 cm²")): ax.add_patch(Polygon([(x0, 0), (x0 + k, 0), (x0 + 0.35 * k, 0.85 * k)], fc=FILL, ec="black", lw=1.6)); note(ax, x0 + 0.45 * k, 0.28 * k, t, 11.5); note(ax, x0 + k / 2, -0.22, str(k), 13, BLUE)
note(ax, 2.9, -0.7, "sides 2 : 3, areas 4 : 9", 12.5); save(fig, ax, f"{D}/Q57_sol.png")
