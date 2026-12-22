# Figures of 9 Sep 2022 Shift 3.  RAW=WORKDIR/raw python3 sep09s3/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from charts import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True); RAW = os.environ.get("RAW", "")
Arc = matplotlib.patches.Arc
def canvas(w, h): fig, ax = new(w, h); ax.invert_yaxis(); return fig, ax   # picture coordinates of the printed diagram
K = dict(fc="none", ec="black", lw=1.8)
def two(ax, x0, y0, x1, y1): ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>", mutation_scale=13, lw=1.5, color="black"))
fig, ax = canvas(5, 4.6); ax.add_patch(Circle((110, 237), 52, **K)); ax.add_patch(Polygon([(160, 143), (92, 247), (226, 247)], **K)); ax.add_patch(Rectangle((85, 221), 107, 93, **K))
for x, y, t in ((76, 212, 7), (139, 206, 4), (128, 234, 2), (177, 234, 8), (202, 234, 11), (105, 269, 9), (170, 287, 19)): note(ax, x, y, str(t), 12)
for x, y, t in ((72, 178, "Lecturers"), (190, 150, "Males"), (138, 324, "Eligible")): note(ax, x, y, t, 12.5, BLUE)
ax.set_xlim(45, 235); save(fig, ax, f"{D}/Q14_stem.png")
def ang(out, ans=False):
    fig, ax = new(5.6, 4.4); c = lambda a, r: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a))); B, C = c(110, 1.9), c(85, 3.1)
    ax.plot([B[0] - 2.1, B[0], 0, C[0], C[0] + 1.8], [B[1], B[1], 0, C[1], C[1]], "k", lw=1.8); ax.add_patch(FancyArrowPatch((-2.8, 0), (2.4, 0), arrowstyle="<|-|>", mutation_scale=13, lw=1.4, ls="--", color="black"))
    for (x, y), t in (((B[0] - 2.35, B[1]), "A"), ((B[0] + 0.1, B[1] + 0.25), "B"), ((C[0] - 0.1, C[1] + 0.25), "C"), ((C[0] + 2.05, C[1]), "D"), ((0, -0.3), "E"), ((-2.4, -0.3), "F"), ((2, -0.3), "G")): note(ax, x, y, t, 13)
    ax.add_patch(Arc(B, 0.7, 0.7, theta1=180, theta2=290, color=RED, lw=1.5)); note(ax, B[0] - 0.5, B[1] - 0.48, "110°", 12, RED); ax.add_patch(Arc(C, 0.7, 0.7, theta1=265, theta2=360, color=RED, lw=1.5)); note(ax, C[0] + 0.55, C[1] - 0.42, "95°", 12, RED)
    ax.add_patch(Arc((0, 0), 1.7, 1.7, theta1=85, theta2=110, color=BLUE, lw=1.5)); note(ax, -0.13, 1.1, "25°" if ans else "x°", 12, BLUE)
    if ans: ax.add_patch(Arc((0, 0), 0.8, 0.8, theta1=110, theta2=180, color="black", lw=1.2)); note(ax, -0.65, 0.35, "70°", 12); ax.add_patch(Arc((0, 0), 0.8, 0.8, theta1=0, theta2=85, color="black", lw=1.2)); note(ax, 0.65, 0.35, "85°", 12); note(ax, -0.2, -0.8, "x = 180° − 70° − 85° = 25°", 12.5)
    save(fig, ax, out)
ang(f"{D}/Q23_stem.png"); ang(f"{D}/Q23_sol.png", True)
crop(f"{RAW}/sep09s3_51_1.png", (4, 57, 151, 214), f"{D}/Q51_stem.png", 3)
fig, ax = plt.subplots(figsize=(6.6, 4.4)); X = range(4)
for nm, v, m, c, dy in (("F1", [15, 20, 10, 32], "D", COL[0], (8, 8, -16, -16)), ("F2", [12, 18, 14, 36], "s", COL[1], (-16, -16, 8, 8))):
    ax.plot(X, v, marker=m, color=c, lw=2.2, label=nm); [ax.annotate(f"{y}%", (x, y), (20 if y == 32 else 0, d), textcoords="offset points", ha="center", fontsize=11, color=c) for x, y, d in zip(X, v, dy)]
ax.set_xticks(X, ["Education", "Grocery", "Shopping", "Saving"]); ax.set_ylim(0, 42); ax.set_yticks(range(0, 41, 5), [f"{i}%" for i in range(0, 41, 5)]); ax.grid(axis="y", color="#ccc", lw=0.6); [ax.spines[s].set_visible(False) for s in ("top", "right")]; ax.legend(loc="upper left", frameon=False)
fig.savefig(f"{D}/Q54_stem.png", dpi=140, bbox_inches="tight", pad_inches=0.12, facecolor="white"); plt.close(fig)
fig, ax = canvas(5.4, 4.4); ax.add_patch(Rectangle((25, 1083), 158, 140, **K)); ax.add_patch(Polygon([(200, 1066), (128, 1176), (275, 1176)], **K)); ax.add_patch(Circle((157, 1195), 66, **K))
for x, y, t in ((80, 1112, 11), (174, 1118, 9), (212, 1120, 12), (163, 1160, 13), (196, 1160, 14), (125, 1202, 15), (160, 1243, 16)): note(ax, x, y, str(t), 12)
for x, y, t in ((50, 1233, "Maths"), (230, 1066, "Science"), (157, 1271, "Class X Students")): note(ax, x, y, t, 12.5, BLUE)
save(fig, ax, f"{D}/Q72_stem.png")
crop(f"{RAW}/sep09s3_81_1.png", (18, 60, 236, 226), f"{D}/Q81_stem.png", 3)
# solution figures
fig, ax = new(4, 4); cylinder(ax, 0, 0, 1.2, 1.9, "", "15 cm"); note(ax, 1.85, 2.4, "19.6 cm", 11.5, BLUE); note(ax, 1, -0.85, "123.2 × 15 = 1848 cm²", 12.5); save(fig, ax, f"{D}/Q6_sol.png")
fig, ax = new(4.6, 3.6); a, b = math.tan(math.radians(60)), math.tan(math.radians(70)); h = 4 / (1 / a + 1 / b); ax.add_patch(Polygon([(0, 0), (4, 0), (h / a, h)], fc=FILL, ec="black", lw=1.6))
for x, y, t in ((-0.25, -0.1, "P"), (4.25, -0.1, "Q"), (h / a, h + 0.3, "R")): note(ax, x, y, t, 13)
for x, y, t in ((0.62, 0.32, "60°"), (3.45, 0.32, "70°"), (h / a + 0.05, h - 1.05, "50°")): note(ax, x, y, t, 12, BLUE)
note(ax, 2, -0.7, "6 : 7 : 5 of 180°", 12.5); save(fig, ax, f"{D}/Q28_sol.png")
fig, ax = new(4.8, 3.8); PT = {"P": (0, 0), "T": (2, 0), "R": (0, -1.5), "Q": (-1.6, -1.5), "W": (-1.6, -2.8)}
for u, v in (("P", "T"), ("P", "R"), ("Q", "R"), ("Q", "W")): ax.plot(*zip(PT[u], PT[v]), color="#888", lw=1.3)
for n, (x, y) in PT.items(): ax.plot(x, y, "o", color=BLUE); note(ax, x - (0.3 if n in "RW" else -0.05), y + (-0.2 if n in "RW" else 0.28), n, 13)
ax.add_patch(FancyArrowPatch(PT["T"], PT["R"], arrowstyle="-|>", mutation_scale=14, lw=1.6, color=RED, ls="--")); note(ax, 1.75, -1.05, "south-west", 12, RED); ax.add_patch(FancyArrowPatch((3, -0.6), (3, 0.2), arrowstyle="-|>", mutation_scale=12, lw=1.2, color="black")); note(ax, 3, 0.4, "N", 12); save(fig, ax, f"{D}/Q49_sol.png")
path(f"{D}/Q80_sol.png", [(0, 0), (0, 30), (34, 30), (34, -11), (-13, -11), (-13, 0)], ["30 km", "34 km", "41 km", "47 km", "11 km"], start="A", end="P", sides=[1, 1, 1, 1, 1], back="13 km", soff=(3, 0), eoff=(-2.5, 1.5), boff=(0, -2.8, "center"))
fig, ax = new(4, 4); sphere(ax, 0, 0, 2, ""); note(ax, 0.8, 0.22, "r = 5 cm", 12, BLUE); note(ax, 0, -2.5, "4 × π × 25 = 100π cm²", 12.5); save(fig, ax, f"{D}/Q100_sol.png")
