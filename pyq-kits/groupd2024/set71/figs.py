# Solution figures of Set 71: Q39 Q44 Q45 Q46 Q79 Q80.  python3 set71/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
def towns(out, P, roads, a, b, low):   # P: name -> (x, y), red arrow from a to b
    fig, ax = new(5.6, 4.4)
    for u, v in roads: ax.plot(*zip(P[u], P[v]), color="black", lw=1.3)
    ax.add_patch(FancyArrowPatch(P[a], P[b], arrowstyle="-|>", mutation_scale=16, lw=1.6, color=RED, ls="--", shrinkA=6, shrinkB=6))
    for n, (x, y) in P.items(): ax.plot(x, y, "o", color=BLUE); ax.text(x - 0.18, y + 0.22, n, fontsize=13, fontweight="bold", color=BLUE, ha="center", va="center")
    X = max(x for x, _ in P.values()) + 0.7; Y = max(y for _, y in P.values()); ax.add_patch(FancyArrowPatch((X, Y - 0.6), (X, Y), arrowstyle="-|>", mutation_scale=12, lw=1.2, color="black")); note(ax, X, Y + 0.15, "N", 12)
    note(ax, sum(x for x, _ in P.values()) / len(P), min(y for _, y in P.values()) - 0.5, low, 12.5); save(fig, ax, out)
right_tri(f'{D}/Q39_sol.png', 29.6, 29.6, '29.6 m', 'h', '', '45°', low='tan 45° = 1, so h = 29.6 m')
fig, ax = new(6.8, 3.8); sphere(ax, 1.2, 1.5, 1.2, 'r'); note(ax, 1.2, 0, '13440 cm³', 12); arrow(ax, 2.7, 1.5, 4.2, 1.5, '20% lost')
for i in range(20): ax.add_patch(Circle((4.7 + 0.55 * (i % 5), 2.4 - 0.55 * (i // 4 if False else i // 5)), 0.22, fc=FILL, ec='black', lw=1))
note(ax, 5.8, 0.25, '64 balls: 10752 cm³', 12); note(ax, 3.6, -0.6, '10752 ÷ 0.8 = 13440 = (4/3)πr³, r ≈ 15 cm', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
fig, ax = new(4.6, 4.2); cube(ax, 0, 0, 2.6, '31 m'); note(ax, 1.8, -1.1, 'Volume = 31³ = 29,791 m³', 12.5); save(fig, ax, f'{D}/Q45_sol.png')
bisect_quad(f'{D}/Q46_sol.png', ['∠HXG = (∠E + ∠F)/2', '= (52° + 37°)/2 = 44.5°'], names='EFGHX')
towns(f'{D}/Q79_sol.png', {'F': (0, 0), 'I': (0, 1.6), 'H': (2, 1.6), 'J': (4, 1.6), 'G': (4, 3.2)}, ['FI', 'IH', 'HJ', 'JG'], 'G', 'F', 'F is to the south-west of G')
path(f'{D}/Q80_sol.png', [(0, 0), (24, 0), (24, -50), (-27, -50), (-27, 13), (0, 13)], ['24 km', '50 km', '51 km', '63 km', '27 km'], sides=[-1, 1, 1, 1, 1], back='13 km south', soff=(-4, -3), eoff=(4, 2), boff=(3, 1, 'left'))
