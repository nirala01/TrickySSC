# Solution figures of Set 67: Q37 Q40 Q42 Q53 Q72.  python3 set67/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
def tri(out, l, m, base, h, foot, sl, sr, bl, hl, low):   # base from (0, 0) to (base, 0), foot of the altitude at x = foot, height h (to scale)
    s = 6 / max(base, abs(foot) + base if foot < 0 else base); B, H, F = base * s, h * s, foot * s
    fig, ax = new(6, 4.2); ax.add_patch(Polygon([(0, 0), (B, 0), (F, H)], fc=FILL, ec="black", lw=1.6))
    if F < 0: ax.plot([F - 0.2, 0], [0, 0], "k", lw=1, ls="--")
    ax.plot([F, F], [0, H], color=RED, lw=1.6); ax.plot([F, F + 0.22, F + 0.22], [0.22, 0.22, 0], "k", lw=1)
    note(ax, F / 2 + l[0], H / 2 + l[1], sl, 12); note(ax, (F + B) / 2 + m[0], H / 2 + m[1], sr, 12); note(ax, B / 2, -0.3, bl, 12, BLUE); ax.text(F + (-0.12 if F < 0 else 0.12), H * 0.45, hl, ha="right" if F < 0 else "left", va="center", fontsize=12, color=RED)
    note(ax, B / 2 + min(F, 0) / 2, -0.85, low, 12.5); save(fig, ax, out)
def towns(out, P, roads, a, b, low):   # P: name -> (x, y), red arrow from a to b
    fig, ax = new(5.6, 4.4)
    for u, v in roads: ax.plot(*zip(P[u], P[v]), color="black", lw=1.3)
    ax.add_patch(FancyArrowPatch(P[a], P[b], arrowstyle="-|>", mutation_scale=16, lw=1.6, color=RED, ls="--", shrinkA=6, shrinkB=6))
    for n, (x, y) in P.items(): ax.plot(x, y, "o", color=BLUE); ax.text(x - 0.18, y + 0.22, n, fontsize=13, fontweight="bold", color=BLUE, ha="center", va="center")
    X = max(x for x, _ in P.values()) + 0.7; Y = max(y for _, y in P.values()); ax.add_patch(FancyArrowPatch((X, Y - 0.6), (X, Y), arrowstyle="-|>", mutation_scale=12, lw=1.2, color="black")); note(ax, X, Y + 0.15, "N", 12)
    note(ax, sum(x for x, _ in P.values()) / len(P), min(y for _, y in P.values()) - 0.5, low, 12.5); save(fig, ax, out)
fig, ax = new(6.6, 3.8)
for i in range(8): ax.add_patch(Circle((0.5 + 1.05 * (i % 4), 2.3 - 1.05 * (i // 4)), 0.45, fc=FILL, ec='black', lw=1.2))
note(ax, 2.1, 0.4, '8 spheres, r = 10 cm', 12); arrow(ax, 4.5, 1.78, 5.5, 1.78); sphere(ax, 6.9, 1.78, 0.9, ''); note(ax, 6.9, 0.4, 'R = 20 cm', 12); note(ax, 3.9, -0.25, 'R³ = 8 × 10³ = 8000', 12.5); save(fig, ax, f'{D}/Q37_sol.png')
# Q40 - cyclic quadrilateral with sides 10, 14, 8, 12 (to scale): the radius is found from the four chords
sd = [10, 14, 8, 12]; lo, hi = 7.0, 30.0
for _ in range(80):
    R = (lo + hi) / 2
    if sum(2 * math.asin(x / (2 * R)) for x in sd) > 2 * math.pi: lo = R
    else: hi = R
th, V = math.radians(215), []
for x in sd: V.append((R * math.cos(th), R * math.sin(th))); th += 2 * math.asin(x / (2 * R))
k = 0.26; V = [(x * k, y * k) for x, y in V]; fig, ax = new(5, 5.2); ax.add_patch(Circle((0, 0), R * k, fc='none', ec=BLUE, lw=1.2, ls='--')); ax.add_patch(Polygon(V, fc=FILL, ec='black', lw=1.6))
for n, (x, y) in zip('ABCD', V): note(ax, x * 1.14, y * 1.14, n, 13)
for x, a, b in zip(sd, V, V[1:] + V[:1]): note(ax, (a[0] + b[0]) / 2 * 0.8, (a[1] + b[1]) / 2 * 0.8, str(x), 12, RED)
note(ax, 0, -R * k - 0.5, 's = 22, area = √(12 × 8 × 14 × 10) = 8√210 cm²', 12); save(fig, ax, f'{D}/Q40_sol.png')
tri(f'{D}/Q42_sol.png', (-0.35, -0.3), (0.5, 0.35), 44, 21, -28, '35', '75', '44 cm', '21', 'Area 462 cm² = ½ × 44 × 21')
towns(f'{D}/Q53_sol.png', {'Y': (3, 0), 'X': (3, 2), 'Z': (0, 0), 'W': (5, 2), 'V': (0, -1.5)}, ['XY', 'ZY', 'XW', 'ZV'], 'Z', 'W', 'W is to the north-east of Z')
path(f'{D}/Q72_sol.png', [(0, 0), (0, -32), (37, -32), (37, 3), (-1, 3), (-1, 0)], ['32 km', '37 km', '35 km', '38 km', '3 km'], sides=[1, -1, -1, 1, 1], back='1 km east', soff=(3, -3), eoff=(-4, -2), boff=(-3, -7, 'right'))
