# Figures of 24 Aug 2022 Shift 1.  python3 aug24s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
Arc = matplotlib.patches.Arc
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
def ring(out, dbl):   # six-membered carbon ring, dbl = sides (0 = upper right, clockwise) with a second line inside
    fig, ax = new(2.6, 2.8); V = [(math.sin(math.radians(60 * i)), math.cos(math.radians(60 * i))) for i in range(6)]
    ax.add_patch(Polygon(V, fc="none", ec="black", lw=2.6))
    for i in dbl:
        (a, b), (c, d) = V[i], V[(i + 1) % 6]; k = 0.8; p, q = (a * k, b * k), (c * k, d * k); t = 0.08
        ax.plot([p[0] + t * (q[0] - p[0]), q[0] - t * (q[0] - p[0])], [p[1] + t * (q[1] - p[1]), q[1] - t * (q[1] - p[1])], "k", lw=2.6)
    ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2); save(fig, ax, out)
for i, d in enumerate(((), (0,), (5, 1, 3), (1, 4)), 1): ring(f"{D}/Q26_opt{i}.png", d)
lines(f"{D}/Q31_stem.png", ["Jeet", "Mridul", "Shashank"], [("2015", [35, 20, 25]), ("2016", [40, 45, 50]), ("2017", [55, 30, 45])], "", "Number of units sold", lim=100)
venn3(f"{D}/Q47_stem.png", ["Carpenters", "Masons", "Tailors"], [90, 98, 95, 45, 30, 32, 18])
venn3(f"{D}/Q89_stem.png", ["drivers", "devotees", "fathers"], [41, 39, 30, 24, 27, 16, 25])
def par(out, ans=False):
    fig, ax = new(5.4, 3.6); m = math.tan(math.radians(60)); X = 1.5 / m
    for y, n in ((1.5, "l"), (0, "m")): two(ax, -2.6, y, 3.6, y); note(ax, -2.95, y, n, 14)
    two(ax, -1.25 / m, -1.25, 2.75 / m, 2.75); note(ax, 2.95 / m - 0.35, 2.75, "t", 14)
    ax.add_patch(Arc((X, 1.5), 0.9, 0.9, theta1=240, theta2=360, color=RED, lw=1.5)); note(ax, X + 0.5, 0.95, "120°", 13)
    ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=180, theta2=240, color=RED, lw=1.5)); note(ax, -0.72, -0.4, "x = 60°" if ans else "x", 13)
    if ans: ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=240, theta2=360, color=BLUE, lw=1.5)); note(ax, 0.6, -0.5, "120°", 13, BLUE); note(ax, 0.5, -1.7, "x + 120° = 180°", 12.5); ax.texts[-3].set_position((-1.1, -0.4))
    save(fig, ax, out)
par(f"{D}/Q78_stem.png"); par(f"{D}/Q78_sol.png", True)
# solution figures
fig, ax = new(5, 3.2); ax.add_patch(Wedge((0, 0), 2, 0, 180, fc=FILL, ec="black", lw=1.6)); note(ax, 0, -0.3, "21 cm", 13, BLUE); note(ax, 0, 2.3, "33 cm", 13, BLUE); note(ax, 0, -0.85, "33 + 21 = 54 cm", 13); save(fig, ax, f"{D}/Q14_sol.png")
path(f"{D}/Q19_sol.png", [(0, 0), (50, 0), (50, -30), (0, -30), (0, -40)], ["50 m", "30 m", "50 m", "10 m"], start="Start", end="End", sides=[1, 1, -1, 1], back="40 m", rev=True, soff=(-2, 3), eoff=(6, 0), boff=(-5, 6, "right"), bshift=(-3, 0))
path(f"{D}/Q56_sol.png", [(0, 0), (10, 0), (10, 10), (40, 10), (40, -5), (0, -5), (0, -10)], ["10 m", "10 m", "30 m", "15 m", "40 m", "5 m"], start="A", end="Mall", sides=[1, -1.1, 1, 1, -1, 1.1], back="10 m", rev=False, soff=(-2.5, 2), eoff=(5, 0), boff=(-3, 0, "right"), bshift=(-1.8, 0))
fig, ax = new(5.4, 3.6); h = 2.2; P = [(0, 0), (5.2, 0), (5.2 - h / math.tan(math.radians(67.5)), h), (h, h)]; ax.add_patch(Polygon(P, fc=FILL, ec="black", lw=1.6))
for (x, y), n, o in zip(P, "ABCD", ((-0.2, -0.15), (0.2, -0.15), (0.2, 0.2), (-0.2, 0.2))): note(ax, x + o[0], y + o[1], n, 13)
for x, y, t in ((0.8, 0.25, "45°"), (4.55, 0.25, "67.5°"), (3.8, 1.9, "112.5°"), (2.65, 1.9, "135°")): note(ax, x, y, t, 12, BLUE)
note(ax, 2.6, -0.6, "A + D = 180°, so AB ∥ DC", 12.5); save(fig, ax, f"{D}/Q61_sol.png")
fig, ax = new(5.4, 3); ax.add_patch(Polygon([(0, 0), (5, 0), (6.1, 2), (1.1, 2)], fc=FILL, ec="black", lw=1.6)); ax.plot([1.1, 1.1], [0, 2], color=RED, lw=1.5, ls="--"); note(ax, 2.5, -0.3, "15 cm", 13, BLUE); note(ax, 1.65, 1, "6 cm", 13, RED); note(ax, 3, -0.85, "15 × 6 = 90 cm²", 13); save(fig, ax, f"{D}/Q76_sol.png")
