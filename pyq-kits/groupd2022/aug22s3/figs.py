# Figures of 22 Aug 2022 Shift 3.  python3 aug22s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RAW = os.environ.get("RAW", "/home/claude/work/raw")   # pictures taken out of the PDF (tools/adda/read.py)
def tri(ax, P, names, off): ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6)); [note(ax, p[0] + o[0], p[1] + o[1], n, 13) for p, n, o in zip(P, names, off)]
def par(out, a1, a2, a3, low=""):
    fig, ax = new(5.6, 3.6); m = math.tan(math.radians(30))
    for y, n in ((1.4, "l"), (0, "m")): ax.add_patch(FancyArrowPatch((-3.4, y), (4, y), arrowstyle="<|-|>", mutation_scale=13, lw=1.4, color="black")); note(ax, 4.3, y, n, 14)
    X, Y = 1.4 / m, 0; ax.add_patch(FancyArrowPatch((-2.4, -2.4 * m), (4.4, 4.4 * m), arrowstyle="<|-|>", mutation_scale=13, lw=1.4, color="black")); note(ax, 4.65, 4.5 * m, "p", 14); Arc = matplotlib.patches.Arc
    for c, t1, t2 in (((X, 1.4), 30, 180), ((X, 1.4), 210, 360), ((0, 0), 210, 360)): ax.add_patch(Arc(c, 1, 1, theta1=t1, theta2=t2, color=RED, lw=1.5))
    note(ax, X - 0.35, 2.15, a1, 13); note(ax, X + 0.75, 0.7, a2, 13); note(ax, 0.75, -0.75, a3, 13)
    if low: note(ax, 0.4, -1.75, low, 12.5)
    save(fig, ax, out)
par(f"{D}/Q12_stem.png", "1", "x + 80°", "2x + 10°"); par(f"{D}/Q12_sol.png", "150°", "150°", "150°", "x + 80° = 2x + 10°, x = 70°")
pie(f"{D}/Q63_stem.png", [("TVs", 14), ("A.C.", 24), ("Fans", 28), ("Ovens", 8), ("Geysers", 11), ("Mixers", 15)], "Products sold in 2021 (total 16800)")
fig, ax = new(5.4, 3.2)
def res(x0, x1, y, t):
    n = 6; s = (x1 - x0) / n; xs = [x0] + [x0 + s * (i + 0.5) for i in range(n)] + [x1]; ys = [y] + [y + (0.25 if i % 2 == 0 else -0.25) for i in range(n)] + [y]; ax.plot(xs, ys, "k", lw=1.6); note(ax, (x0 + x1) / 2, y + 0.55, t, 13)
ax.plot([0, 0, 2.2], [0, 3, 3], "k", lw=1.6); res(2.2, 3.6, 3, "2 Ω"); ax.plot([3.6, 4.4], [3, 3], "k", lw=1.6); res(4.4, 5.8, 3, "2 Ω"); ax.plot([5.8, 8, 8, 4.15], [3, 3, 0, 0], "k", lw=1.6); ax.plot([0, 3.95], [0, 0], "k", lw=1.6)
ax.plot([3.95, 3.95], [-0.4, 0.4], "k", lw=1.6); ax.plot([4.15, 4.15], [-0.2, 0.2], "k", lw=3); note(ax, 4.05, -0.75, "4 V", 13); save(fig, ax, f"{D}/Q66_stem.png")
lines(f"{D}/Q73_stem.png", ["2018", "2019", "2020", "2021"], [("Value in crores", [400, 280, 350, 450]), ("Quantity in thousand containers", [180, 130, 180, 250])], "India's Rice Exports", "Quantity / Value", lim=620)
venn3(f"{D}/Q90_stem.png", ["Poets", "Teachers", "Writers"], [14, 24, 16, 28, 10, 9, 20])
# solution figures
fig, ax = new(5.6, 3.6); sphere(ax, 0, 0, 1.6, "13 cm"); sphere(ax, 4.6, 0, 1.9, "15 cm"); arrow(ax, 1.75, 0, 2.6, 0); note(ax, 2.3, -2.5, "4π(15² − 13²) = 4 × (22/7) × 56 = 704 cm²", 12.5); save(fig, ax, f"{D}/Q31_sol.png")
path(f"{D}/Q47_sol.png", [(0, 0), (0, 10), (-11, 10), (-11, 23), (-1, 23), (-1, 37), (0, 37)], ["10 m", "11 m", "13 m", "10 m", "14 m", "1 m"], start="Start", end="End", sides=[-1, 1, 1, -1, 1, 1], back="37 m", rev=True, soff=(0, -2.5), eoff=(3.8, -2.4), boff=(2.4, 5, "left"), bshift=(1, 0))
fig, ax = new(5.6, 4.4); cuboid(ax, 0, 0, 5, 4, 5, "30 cm", "24 cm", "12 cm")
for i in range(1, 5): ax.plot([i, i], [0, 4], color="#777", lw=0.9); ax.plot([i, i + 2], [4, 6], color="#777", lw=0.9)
for j in range(1, 4): ax.plot([0, 5], [j, j], color="#777", lw=0.9); ax.plot([5, 7], [j, j + 2], color="#777", lw=0.9)
ax.plot([1, 6], [5, 5], color="#777", lw=0.9); ax.plot([6, 6], [1, 5], color="#777", lw=0.9); note(ax, 3, -1.0, "cubes of 6 cm: 5 × 4 × 2 = 40", 12.5); save(fig, ax, f"{D}/Q84_sol.png")
path(f"{D}/Q93_sol.png", [(0, 0), (24, 0), (24, 26), (0, 26), (-6, 26), (-6, 32), (24, 32)], ["ran 24 m", "walked 26 m", "ran 24 m", "walked 6 m", "walked 6 m", "ran 30 m"], start="Start", end="P", sides=[-1, -2.2, 1, 1, 2.2, 1], soff=(-1, 2.2), eoff=(2, 1))
fig, ax = new(5.8, 3.8)
for k, x, n in ((1, 0, "ABC"), (1.6, 4, "PQR")):
    P = [(x + 1.1 * k, 1.9 * k), (x, 0), (x + 2.4 * k, 0)]; tri(ax, P, n, ((0, 0.3), (-0.2, -0.25), (0.2, -0.25))); ax.plot([P[0][0]] * 2, [0, P[0][1]], color=RED, lw=1.3, ls="--"); ax.plot([P[0][0], x + 1.2 * k], [P[0][1], 0], color=BLUE, lw=1.3)
note(ax, 4, -0.9, "AB/PQ = altitude ratio = median ratio = perimeter ratio", 12); note(ax, 4, -1.4, "∠A = ∠P, ∠B = ∠Q, ∠C = ∠R", 12); save(fig, ax, f"{D}/Q94_sol.png")
