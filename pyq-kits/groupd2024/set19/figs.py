# Solution figures of Set 19: Q36 Q45 Q48 Q49 Q52 Q78.  python3 set19/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
def bis(q, half, total, l1, l2):   # bisectors of angles R and S of quadrilateral PQRS
    fig, ax = new(5.6, 4.6); P, Q, R, S = (1.3, 3.4), (4.3, 3.1), (5, 0), (0, 0); T = (2.4, 1.45)
    ax.add_patch(Polygon([P, Q, R, S], fc=FILL, ec="black", lw=1.5))
    for X in (R, S): ax.plot(*zip(X, T), color="#c0392b", lw=1.6)
    for t, x, y in (("P", 1.1, 3.65), ("Q", 4.5, 3.35), ("R", 5.25, -0.15), ("S", -0.25, -0.15), ("T", 2.4, 1.75)): note(ax, x, y, t, 13)
    note(ax, 2.4, 1.0, half, 12, BLUE); note(ax, 2.5, -0.65, l1, 12.5); note(ax, 2.5, -1.1, l2, 12.5); note(ax, 2.5, -1.5, "(not to scale)", 10.5); save(fig, ax, f"{D}/{q}_sol.png")
def rt(q, base, h, hl, bl, ang, atop, lines):   # right triangle: vertical side at x = 0; atop = the angle is one of depression
    fig, ax = new(5.6, 4.6); ax.plot([-0.3, base + 0.5], [0, 0], "k", lw=1.4); ax.plot([0, 0], [0, h], "k", lw=3); ax.plot([0, base], [h, 0], color=BLUE, lw=1.6)
    a = math.degrees(math.atan2(h, base)); ax.add_patch(Wedge((base, 0), 0.75, 180 - a, 180, fc="none", ec="#c0392b", lw=1.3)); m = math.radians(180 - a / 2)
    note(ax, base + 1.15 * math.cos(m), 1.15 * math.sin(m), ang, 12, "#c0392b"); note(ax, -0.75, h / 2, hl, 12.5); note(ax, base / 2, -0.35, bl, 12.5)
    if atop: ax.plot([0, base + 0.3], [h, h], "k--", lw=0.9); ax.add_patch(Wedge((0, h), 0.75, 360 - a, 360, fc="none", ec="#c0392b", lw=1.3)); note(ax, 1.15 * math.cos(math.radians(a / 2)), h - 1.15 * math.sin(math.radians(a / 2)), ang, 12, "#c0392b")
    for i, t in enumerate(lines): note(ax, base / 2, -0.9 - 0.45 * i, t, 12.5)
    save(fig, ax, f"{D}/{q}_sol.png")
# Q36 - open box
fig, ax = new(5.6, 4.6); L, B, H = 3.6, 1.5, 1.8; dx, dy = 1.2, 0.9
ax.add_patch(Polygon([(0, 0), (L, 0), (L, H), (0, H)], fc=FILL, ec='black', lw=1.4)); ax.add_patch(Polygon([(L, 0), (L + dx, dy), (L + dx, H + dy), (L, H)], fc='#c7d9f1', ec='black', lw=1.4))
ax.add_patch(Polygon([(0, H), (L, H), (L + dx, H + dy), (dx, H + dy)], fc='white', ec='black', lw=1.4)); note(ax, (L + dx) / 2, H + dy / 2, 'open top', 11.5)
note(ax, L / 2, -0.25, '60 cm', 12, BLUE); note(ax, L + dx / 2 + 0.4, 0.2, '40 cm', 12, BLUE); note(ax, -0.5, H / 2, '30 cm', 12, BLUE)
note(ax, 2.4, -0.8, 'Base 2400 + four walls 6000 = 8400 cm² = 0.84 m²', 12); note(ax, 2.4, -1.25, 'Cost = 0.84 × 50 = ₹42', 12); save(fig, ax, f'{D}/Q36_sol.png')
bis('Q45', '40°', 80, '∠P + ∠Q = 2 × ∠STR = 80°,  3 : 5', '∠P = 30°, ∠Q = 50°,  difference 20°')
rt('Q48', 4.8, 2.77, '42 m', 'd', '30°', True, ['tan 30° = 42/d', 'd = 42√3 = 42 × 1.7321 ≈ 72.75 m'])
# Q49 - cube inside a sphere (section through opposite edges)
fig, ax = new(5, 5); w, h = 1.7 * math.sqrt(2 / 3), 1.7 / math.sqrt(3); ax.add_patch(Circle((0, 0), 1.7, fc=FILL, ec='black', lw=1.5)); ax.add_patch(Rectangle((-w, -h), 2 * w, 2 * h, fc='white', ec='black', lw=1.4))
ax.plot([-w, w], [-h, h], color='#c0392b', lw=1.5); note(ax, 0.05, 0.42, 'a√3 = 2r', 12, '#c0392b'); note(ax, 0, -h - 0.22, 'a√2', 12, BLUE); note(ax, w + 0.17, -0.3, 'a', 12, BLUE)
note(ax, 0, -2.05, 'section through two opposite edges of the cube', 10.5); note(ax, 0, -2.45, 'a = 3.5 cm,  r = 3.5√3/2 = 7√3/4 cm', 12); note(ax, 0, -2.85, 'V = (4/3)πr³ = 539√3/8 cm³', 12); save(fig, ax, f'{D}/Q49_sol.png')
path(f'{D}/Q52_sol.png', [(0, 0), (9, 0), (9, -6), (-2, -6), (-2, 5), (0, 5)], ['9 km', '6 km', '11 km', '11 km', '2 km'], back='5 km south', sides=[1, 1, 1, 1, 1], soff=(-0.8, -0.7), eoff=(0.8, 0.6), boff=(0.4, 0, 'left'))
path(f'{D}/Q78_sol.png', [(0, 0), (0, -13), (-7, -13), (-7, -6), (-4, -6), (-4, 0)], ['13 km', '7 km', '7 km', '3 km', '6 km'], back='4 km east', sides=[1, 1, 1, 1, 1], soff=(0.9, 0.4), eoff=(-0.9, 0.4), boff=(0, 0.9, 'center'))
