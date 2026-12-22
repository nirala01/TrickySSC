# Solution figures of Set 59: Q27 Q46 Q50 Q55 Q58.  python3 set59/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
bisect_quad(f'{D}/Q27_sol.png', ['∠LZK = (∠I + ∠J)/2', '= (36° + 44°)/2 = 40°  (not to scale)'], names='IJKLZ')
# Q46 - running track, 18 m wide
fig, ax = new(7.6, 4.2); s = 1 / 30
def track(r, fc):
    a = 60 * s; r = r * s; ax.add_patch(Wedge((-a, 0), r, 90, 270, fc=fc, ec='none')); ax.add_patch(Wedge((a, 0), r, -90, 90, fc=fc, ec='none')); ax.add_patch(Rectangle((-a, -r), 2 * a, 2 * r, fc=fc, ec='none'))
    t = [math.radians(x) for x in range(-90, 91, 3)]; ax.plot([a + r * math.cos(x) for x in t], [r * math.sin(x) for x in t], 'k', lw=1.4); ax.plot([-a - r * math.cos(x) for x in t], [r * math.sin(x) for x in t], 'k', lw=1.4)
    for y in (r, -r): ax.plot([-a, a], [y, y], 'k', lw=1.4)
track(60, '#f3c98b'); track(42, 'white'); dim(ax, -2, 1.05, 2, 1.05, '120 m', off=(0, -0.25)); dim(ax, 2, 0, 2 + 42 * s, 0, '42 m', off=(0, 0.22)); dim(ax, 2 + 42 * s, 0, 4, 0, '18 m', off=(1.05, 0))
note(ax, 0, -2.5, 'Outer = 2 × 120 + 2π × (42 + 18) = 617.14 ≈ 620 m', 12.5); save(fig, ax, f'{D}/Q46_sol.png')
fig, ax = new(4.6, 4.8); sphere(ax, 0, 0, 2, '21 m'); note(ax, 0, -2.6, 'V = 4/3 × 22/7 × 21³ = 38,808 m³', 12.5); save(fig, ax, f'{D}/Q50_sol.png')
path(f'{D}/Q55_sol.png', [(0, 0), (0, -92), (59, -92), (59, -54), (87, -54), (87, 0)], ['92 km', '59 km', '38 km', '28 km', '54 km'], start='Y', end='Z', sides=[-1, -1, 1, 1, -1], soff=(-6, 4), eoff=(5, 5), back='87 km west', boff=(0, 6, 'center'))
fig, ax = new(5.6, 5)
for n, x, y in (('A', 0, 0), ('B', 2, 0), ('C', 4, 0), ('D', 2, 1.6), ('F', 4, 1.6), ('E', 4, -1.6)): ax.add_patch(Rectangle((x - 0.32, y - 0.24), 0.64, 0.48, fc='#c7d9f1' if n in 'AE' else FILL, ec='black', lw=1.3)); note(ax, x, y, n, 13)
ax.add_patch(FancyArrowPatch((0.35, -0.2), (3.6, -1.5), arrowstyle='-|>', mutation_scale=16, lw=1.6, color=RED, ls='--')); note(ax, 1.5, -1.15, 'south-east', 12, RED)
ax.add_patch(FancyArrowPatch((5.2, 1), (5.2, 1.7), arrowstyle='-|>', mutation_scale=13, lw=1.2, color='black')); note(ax, 5.2, 1.9, 'N', 12); save(fig, ax, f'{D}/Q58_sol.png')
