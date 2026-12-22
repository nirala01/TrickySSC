# Figures of 23 Aug 2022 Shift 3.  python3 aug23s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RAW = os.environ.get("RAW", "/home/claude/work/raw")   # pictures taken out of the PDF (tools/adda/read.py)
def tri(ax, P, names, off): ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); [note(ax, p[0] + o[0], p[1] + o[1], n, 13) for p, n, o in zip(P, names, off)]
crop(f"{RAW}/aug23s3_15_1.png", (22, 48, 428, 264), f"{D}/Q15_stem.png", 2)
venn3(f"{D}/Q34_stem.png", ["Speakers", "Professors", "Women"], [101, 82, 92, 49, 62, 32, 15])
pie(f"{D}/Q58_stem.png", [("Education", 12), ("Ration", 36), ("Electricity", 7), ("Phones", 7), ("Health", 10), ("Rent", 20), ("Transport", 8)], "Expenditure of a house (total ₹85,200)")
# solution figures
fig, ax = new(4.4, 4); h = 4 * math.sqrt(3) / 2; tri(ax, [(2, h), (0, 0), (4, 0)], "ABC", ((0, 0.3), (-0.25, -0.15), (0.25, -0.15)))
for x, y in ((0.75, h / 2 + 0.1), (3.25, h / 2 + 0.1), (2, -0.3)): note(ax, x, y, "4", 13, BLUE)
note(ax, 2, 1.1, "4√3", 14); note(ax, 2, -0.85, "(√3/4) × 4² = 4√3", 12.5); save(fig, ax, f"{D}/Q5_sol.png")
fig, ax = new(6, 4); P = {"R": (-40, 0), "Q": (0, 0), "T": (40, 0), "S": (0, 35), "P": (0, -30)}
ax.plot([-40, 40], [0, 0], "k", lw=1.5); ax.plot([0, 0], [-30, 35], color="#999", lw=1.2)
for n, (x, y) in P.items(): ax.plot(x, y, "o", color=BLUE if n in "RQT" else "#999", ms=7); note(ax, x + 3.5, y + 4, n, 13, BLUE if n in "RQT" else "#777")
for x, y, t in ((-20, 3.5, "40 m"), (20, 3.5, "40 m"), (7, 19, "35 m"), (7, -16, "30 m")): note(ax, x, y, t, 11)
ax.add_patch(FancyArrowPatch((39, -5), (-39, -5), arrowstyle="-|>", mutation_scale=15, lw=1.5, color=RED, ls="--")); note(ax, -22, -9.5, "west", 12.5, RED); arrow(ax, 55, 18, 55, 32); note(ax, 55, 35, "N", 12); save(fig, ax, f"{D}/Q53_sol.png")
fig, ax = new(5, 5); cuboid(ax, 0, 0, 3, 4.2, 3.4, "15 m", "21 m", "17 m"); note(ax, 2.2, -0.95, "walls 1344 m² + ceiling 255 m² = 1599 m²", 12.5); save(fig, ax, f"{D}/Q65_sol.png")
fig, ax = new(5, 3.2); ax.add_patch(Polygon([(0, 0), (6, 0), (7.3, 3.4), (1.3, 3.4)], fc=FILL, ec="black", lw=1.6))
for x, y, t in ((3, -0.4, "19.5 cm"), (4.3, 3.8, "19.5 cm"), (-0.35, 1.8, "13 cm"), (7.75, 1.6, "13 cm")): note(ax, x, y, t, 12.5, BLUE)
note(ax, 3.4, -1.1, "2 × (19.5 + 13) = 65 cm", 12.5); save(fig, ax, f"{D}/Q70_sol.png")
fig, ax = new(5.8, 3.6)
for k, x, n in ((1, 0, "ABC"), (1.6, 4, "PQR")): tri(ax, [(x + 0.9 * k, 1.9 * k), (x, 0), (x + 2.4 * k, 0)], n, ((0, 0.3), (-0.2, -0.25), (0.2, -0.25)))
note(ax, 4, -0.9, "AB/PQ = BC/QR = CA/RP;  ∠A = ∠P, ∠B = ∠Q, ∠C = ∠R", 12); save(fig, ax, f"{D}/Q85_sol.png")
fig, ax = new(4.8, 4.6); s = math.sqrt(0.5)
for x, y, t, c in ((0, -1, "South (start)", BLUE), (-1, 0, "West", BLUE), (s, -s, "South-east (end)", RED)): arrow(ax, 0, 0, 2 * x, 2 * y); note(ax, 2.35 * x - (0.25 if x < 0 else -0.55 if x > 0 else 0), 2.35 * y, t, 12, c)
ax.add_patch(matplotlib.patches.Arc((0, 0), 2, 2, theta1=180, theta2=270, color=BLUE, lw=1.6)); ax.add_patch(matplotlib.patches.Arc((0, 0), 1.3, 1.3, theta1=180, theta2=315, color=RED, lw=1.8)); note(ax, -1.0, -1.0, "90°", 12, BLUE); note(ax, 0.38, -0.95, "135°", 12, RED); ax.plot([0, 0], [0, 1], color="#ccc", lw=1); note(ax, 0, 1.15, "N", 11, "#777"); save(fig, ax, f"{D}/Q91_sol.png")
