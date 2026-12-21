# Solution figures of Set 23: Q40 Q41 Q45 Q48 Q51 Q58.  python3 set23/figs.py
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
# Q40 - triangle 44, 35, 75 (obtuse, so the altitude falls outside the side)
s = 0.075; foot = 28.0; fig, ax = new(6.2, 4.4)   # 35² - 21² = 28²
ax.add_patch(Polygon([(foot * s, 0), ((foot + 44) * s, 0), (0, 21 * s)], fc=FILL, ec='black', lw=1.5)); ax.plot([0, foot * s], [0, 0], 'k--', lw=1); ax.plot([0, 0], [0, 21 * s], color='#c0392b', lw=1.6, ls='--')
note(ax, -0.65, 21 * s / 2, 'h = 21 cm', 11.5, '#c0392b'); note(ax, (foot + 22) * s, -0.25, '44 cm', 12); note(ax, 0.75, 0.65, '35 cm', 11.5); note(ax, 3.1, 1.2, '75 cm', 12)
note(ax, 2.4, -0.8, 's = 77,  area = √(77 × 2 × 33 × 42) = 462 cm²', 12); note(ax, 2.4, -1.2, 'h = 2 × 462 ÷ 44 = 21 cm', 12); save(fig, ax, f'{D}/Q40_sol.png')
# Q41 - cuboid 12 x 9 x 5
fig, ax = new(5.6, 4.6); L, H = 3.6, 1.5; dx, dy = 1.3, 1.0
ax.add_patch(Polygon([(0, 0), (L, 0), (L, H), (0, H)], fc=FILL, ec='black', lw=1.4)); ax.add_patch(Polygon([(L, 0), (L + dx, dy), (L + dx, H + dy), (L, H)], fc='#c7d9f1', ec='black', lw=1.4)); ax.add_patch(Polygon([(0, H), (L, H), (L + dx, H + dy), (dx, H + dy)], fc='#eef4fc', ec='black', lw=1.4))
note(ax, L / 2, H / 2, '60 cm²', 12.5); note(ax, L + dx / 2, H / 2 + dy / 2, '45 cm²', 11.5); note(ax, (L + dx) / 2, H + dy / 2, '108 cm²', 12.5)
note(ax, 2.4, -0.45, 'V² = 108 × 60 × 45 = 291600', 12.5); note(ax, 2.4, -0.9, 'V = 540 cm³  (edges 12, 9 and 5 cm)', 12.5); save(fig, ax, f'{D}/Q41_sol.png')
# Q45 - two triangles
s = 0.16; fig, ax = new(7, 4); ax.add_patch(Polygon([(0, 0), (21 * s, 0), (6 * s, 8 * s)], fc=FILL, ec='black', lw=1.5)); ax.plot([6 * s] * 2, [0, 8 * s], '--', color='#c0392b', lw=1.2)
note(ax, 21 * s / 2, -0.25, '21 cm', 11.5); note(ax, 0.1, 0.85, '10 cm', 11.5); note(ax, 2.5, 0.95, '17 cm', 11.5); note(ax, 1.4, 0.4, '8 cm', 11, '#c0392b'); note(ax, 1.7, -0.7, 'ABC = 84 cm²', 12)
x = 4.3; ax.add_patch(Polygon([(x, 0), (x + 14 * s, 0), (x + 5 * s, 5 * s)], fc=FILL, ec='black', lw=1.5)); ax.plot([x + 5 * s] * 2, [0, 5 * s], '--', color='#c0392b', lw=1.2); note(ax, x + 5 * s + 0.35, 0.27, '5 cm', 11, '#c0392b'); note(ax, x + 7 * s, -0.25, '14 cm', 11.5); note(ax, x + 7 * s, -0.7, 'XYZ = 35 cm²', 12)
note(ax, 3.2, -1.2, 'Sum = 84 + 35 = 119 cm²', 12.5); save(fig, ax, f'{D}/Q45_sol.png')
rt('Q48', 4.8, 2.77, 'h', '60 m', '30°', False, ['tan 30° = h/60', 'h = 60/√3 = 20√3 m'])
path(f'{D}/Q51_sol.png', [(0, 0), (-12, 0), (-12, -15), (8, -15), (8, 13), (0, 13)], ['12 km', '15 km', '20 km', '28 km', '8 km'], back='13 km south', sides=[-1, -1, -1, -1, -1], soff=(1.4, -1.2), eoff=(-1.5, 1.2), boff=(-0.8, 0, 'right'))
path(f'{D}/Q58_sol.png', [(0, 0), (0, -17), (18, -17), (18, 24), (-9, 24), (-9, 9), (-16, 9), (-16, 0)], ['17 km', '18 km', '41 km', '27 km', '15 km', '7 km', '9 km'], back='16 km east', sides=[1, -1, -1, -1, -1, -1, -1], soff=(2.2, 1.6), eoff=(-1.8, -1.8), boff=(-0.5, -2.2, 'center'))
