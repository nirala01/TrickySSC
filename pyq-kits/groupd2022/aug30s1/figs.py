# Figures of 30 Aug 2022 Shift 1.  RAW=WORKDIR/raw python3 aug30s1/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
crop(f"{RAW}/aug30s1_18_1.png", (12, 52, 215, 256), f"{D}/Q18_stem.png", 3)
venn3(f"{D}/Q19_stem.png", ["Actors", "Models", "Females"], [180, 150, 290, 28, 46, 70, 17])
P = [("Industry", 62), ("Education", 48), ("Military", 64), ("Transportation", 55), ("Health", 77), ("Debt interest", 54)]
fig, ax = plt.subplots(figsize=(5.6, 4.6)); w, _ = ax.pie([v for _, v in P], colors=["#8EA9DB", "#F4B183", "#BFBFBF", "#FFD966", "#9DC3E6", "#A9D18E"], startangle=120, counterclock=False, wedgeprops={"edgecolor": "white", "linewidth": 1.5})
for wd, (n, v) in zip(w, P): a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.62 * math.cos(a), 0.62 * math.sin(a), f"{v}°", ha="center", va="center", fontsize=13); ax.text(1.12 * math.cos(a), 1.12 * math.sin(a), n, ha="left" if math.cos(a) > 0 else "right", va="center", fontsize=12)
ax.set_title("Expenditure on various sectors by country ABC", fontsize=12); fig.savefig(f"{D}/Q96_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
# solution figures
fig, ax = new(4.8, 3.8); V = [(0, 0), (4.6, 0), (1.6, 3)]; ax.add_patch(Polygon(V, fc=FILL, ec="black", lw=1.6)); G = (sum(x for x, _ in V) / 3, sum(y for _, y in V) / 3)
for i in range(3): (a, b), (c, d) = V[(i + 1) % 3], V[(i + 2) % 3]; ax.plot([V[i][0], (a + c) / 2], [V[i][1], (b + d) / 2], color=RED, lw=1.3)
ax.plot(*G, "o", color=BLUE, ms=7); note(ax, G[0] + 0.35, G[1] + 0.3, "G", 14, BLUE)
for (x, y), t, o in zip(V, "ABC", ((-0.2, -0.15), (0.2, -0.15), (0, 0.22))): note(ax, x + o[0], y + o[1], t, 13)
note(ax, 2.3, -0.55, "Medians meet at G, the centroid", 12.5); save(fig, ax, f"{D}/Q4_sol.png")
fig, ax = new(5.2, 3.4); m = math.tan(math.radians(72)); X = 2 / m
for y in (2, 0): ax.plot([-2, 3.2], [y, y], "k", lw=1.6)
ax.plot([-0.7 / m, 2.7 / m], [-0.7, 2.7], color=BLUE, lw=1.8); ax.add_patch(Arc((X, 2), 1, 1, theta1=252, theta2=360, color=RED, lw=1.5)); note(ax, X + 0.75, 1.55, "108°", 13, RED); ax.add_patch(Arc((0, 0), 1, 1, theta1=0, theta2=72, color=BLUE, lw=1.5)); note(ax, 0.8, 0.4, "72°", 13, BLUE); note(ax, 0.6, -1.1, "2 : 3 of 180° = 72° and 108°", 12.5); save(fig, ax, f"{D}/Q28_sol.png")
fig, ax = new(4, 4); sphere(ax, 0, 0, 2, ""); note(ax, 0.8, 0.22, "r = 13 cm", 12, BLUE); note(ax, 0, -2.5, "r² = 169, so r = 13 cm", 12.5); save(fig, ax, f"{D}/Q32_sol.png")
path(f"{D}/Q60_sol.png", [(0, 0), (-98, 0), (-98, -54), (14, -54), (14, 0)], ["98 m", "54 m", "112 m", "54 m"], start="A", end="B", sides=[1, -1.1, -1, -1.1], back="14 m", soff=(0, 10), eoff=(0, 10), boff=(-10, -10, "center"))
path(f"{D}/Q90_sol.png", [(0, 0), (-83, 0), (-83, 240), (64, 240), (64, 0)], ["83 m", "240 m", "147 m", "240 m"], start="S", end="Q", sides=[-0.9, 1.4, 1, 1.4], back="64 m", rev=True, soff=(0, 16), eoff=(0, -16), boff=(0, -16, "center"))
fig, ax = new(5.4, 3.2); ax.add_patch(Polygon([(-3, 0), (0, 1.25), (3, 0), (0, -1.25)], fc=FILL, ec="black", lw=1.6)); ax.plot([-3, 3], [0, 0], color=RED, lw=1.2, ls="--"); ax.plot([0, 0], [-1.25, 1.25], color=RED, lw=1.2, ls="--"); note(ax, 1.4, -0.2, "6", 13, RED); note(ax, 0.3, 0.5, "2.5", 13, RED); note(ax, 1.95, 0.85, "6.5 cm", 13, BLUE); note(ax, 0, -1.7, "4 × 6.5 = 26 cm", 13); save(fig, ax, f"{D}/Q92_sol.png")
