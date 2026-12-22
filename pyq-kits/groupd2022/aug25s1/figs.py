# Figures of 25 Aug 2022 Shift 1.  python3 aug25s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
Arc = matplotlib.patches.Arc
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
venn3(f"{D}/Q35_stem.png", ["Sandalwood", "Green cardamom", "Cinnamon"], [13, 24, 19, 12, 7, 14, 45])
fig, ax = new(4.6, 3.2)
for y in (0, 1, 2): arrow(ax, -1.6, y, 1.9, y)
arrow(ax, 0, -0.9, 0, 3.1); note(ax, 0, 3.35, "proton", 13); ax.text(2.05, 1, "Magnetic field", fontsize=13, va="center"); save(fig, ax, f"{D}/Q42_stem.png")
# solution figures
fig, ax = new(5, 4); P = [(0, 0), (4.4, 0.3), (3.7, 2.9), (0.0 + 2.3 * math.cos(math.radians(63.9)), 2.3 * math.sin(math.radians(63.9)))]
def q9():   # angles 60, 100, 80, 120 in order p q r s
    a = [0, 80, 180, 240]; L = [4.0, 2.6]; A = (0, 0); B = (L[0], 0); t = math.radians(80); C = (B[0] + L[1] * math.cos(t), L[1] * math.sin(t)); u, v = math.radians(60), math.radians(180); s = C[1] / math.sin(u); return [A, B, C, (s * math.cos(u), C[1])]
P = q9(); ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6))
for x, y, t in ((0.6, 0.25, "p = 60°"), (3.45, 0.25, "q = 100°"), (3.75, 2.3, "r = 80°"), (2.1, 2.3, "s = 120°")): note(ax, x + (0.25 if "p" in t else 0), y, t, 11.5, BLUE)
note(ax, 2.2, -0.5, "3p + 2r = 180° + 160° = 340°", 12.5); save(fig, ax, f"{D}/Q9_sol.png")
fig, ax = new(5.4, 3.4); m = math.tan(math.radians(35)); X = 1.5 / m
for y in (1.5, 0): two(ax, -2, y, 4.4, y)
two(ax, -0.9 / m, -0.9, 2.4 / m, 2.4); ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=35, color=RED, lw=1.5)); note(ax, 1.55, 0.35, "∠1 = 35°", 12.5, RED)
ax.add_patch(Arc((X, 1.5), 0.9, 0.9, theta1=215, theta2=360, color=BLUE, lw=1.5)); note(ax, X + 0.75, 0.9, "∠2 = 145°", 12.5, BLUE); note(ax, 1.2, -1.35, "35° + 145° = 180°", 12.5); save(fig, ax, f"{D}/Q11_sol.png")
path(f"{D}/Q36_sol.png", [(0, 0), (0, -35), (60, -35), (60, -20), (-30, -20), (-30, 0)], ["35 m\n\n", "60 m", "15 m", "90 m", "20 m"], start="A", end="D", sides=[-1, -1, -1, -0.8, 1], back="30 m", rev=True, soff=(5, 0), eoff=(-5, 0), boff=(0, 5, "center"))
fig, ax = new(6.4, 3.6); cube(ax, 0, 0, 2.2, "18 m"); arrow(ax, 3.6, 1.2, 4.5, 1.2); cuboid(ax, 5.4, 0, 3.2, 0.9, 3.7, "27 m", "7 m", "30.8 m"); note(ax, 4.6, -1.0, "18 × 18 × 18 = 27 × 7 × w", 12.5); save(fig, ax, f"{D}/Q68_sol.png")
fig, ax = new(4, 3.8); sphere(ax, 0, 0, 1.6, "7 cm"); note(ax, 0, -2.0, "4 × (22/7) × 7 × 7 = 616 cm²", 12.5); save(fig, ax, f"{D}/Q71_sol.png")
fig, ax = new(6.4, 5.2); P = {"C": (0, 0), "B": (-20, 0), "A": (-80, 0), "E": (0, -30), "D": (-20, -30), "F": (0, -90)}
P["F"] = (0, -62); ax.plot([-80, 0], [0, 0], "k", lw=1.5); ax.plot([0, 0], [0, -62], color="#999", lw=1.2); ax.plot([-20, -20], [0, -30], color="#999", lw=1.2)
for n, (x, y) in P.items(): c = BLUE if n in "ABC" else "#777"; ax.plot(x, y, "o", color=c, ms=7); note(ax, x + (4 if n in "CEF" else -4), y + (4 if n in "ABC" else -2), n, 13, c)
for x, y, t in ((-50, 4, "60 m"), (-10, 4, "20 m"), (7, -15, "30 m"), (-27, -15, "30 m"), (7, -48, "60 m")): note(ax, x, y, t, 11)
ax.add_patch(FancyArrowPatch((-1, -5), (-79, -5), arrowstyle="-|>", mutation_scale=15, lw=1.5, color=RED, ls="--")); note(ax, -55, -10, "A is west of C", 12.5, RED); ax.add_patch(FancyArrowPatch((-75, -50), (-75, -36), arrowstyle="-|>", mutation_scale=15, lw=1.5, color="black")); note(ax, -75, -32, "N", 12); save(fig, ax, f"{D}/Q82_sol.png")
