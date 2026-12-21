# Solution figures of Set 27: Q26 Q28 Q44 Q46 Q60 Q73.  python3 set27/figs.py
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
# Q26 - rectangle
fig, ax = new(5.4, 3.8); ax.add_patch(Rectangle((0, 0), 4, 2, fc=FILL, ec='black', lw=1.5)); note(ax, 2, 2.25, '2b = 4 cm', 12.5, BLUE); note(ax, 4.75, 1, 'b = 2 cm', 12.5, BLUE)
note(ax, 2, -0.4, 'Perimeter = 2(2b + b) = 6b = 12', 12.5); note(ax, 2, -0.85, 'b = 2 cm,  l = 4 cm', 12.5); save(fig, ax, f'{D}/Q26_sol.png')
bis('Q28', '28°', 56, '∠P + ∠Q = 2 × ∠STR = 56°,  3 : 4', '∠P = 24°, ∠Q = 32°,  difference 8°')
# Q44 - largest cone in a cube
fig, ax = new(5.6, 5.4); a = 3.0; d = 1.1; e = (a + d) / 2
for p, c in (([(0, 0), (a, 0), (a, a), (0, a)], 'none'), ([(0, a), (a, a), (a + d, a + d), (d, a + d)], 'none'), ([(a, 0), (a + d, d), (a + d, a + d), (a, a)], 'none')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.4))
ax.plot([0, d, a + d], [0, d, d], 'k--', lw=0.8); ax.plot([d, d], [d, a + d], 'k--', lw=0.8); cx, cy = e, d / 2; ax.add_patch(Ellipse((cx, cy), a, d * 0.8, fc=FILL, ec=BLUE, lw=1.4)); ax.add_patch(Polygon([(cx - a / 2, cy), (cx + a / 2, cy), (cx, cy + a)], fc=FILL, ec='none', alpha=0.6))
ax.plot([cx - a / 2, cx, cx + a / 2], [cy, cy + a, cy], color=BLUE, lw=1.5); ax.plot([cx, cx], [cy, cy + a], '--', color='#c0392b', lw=1.2); ax.plot([cx, cx + a / 2], [cy, cy], color='#c0392b', lw=1.2); note(ax, cx - 0.4, cy + 1.0, '21', 12, '#c0392b'); note(ax, cx + 0.65, cy - 0.17, '10.5', 11, '#c0392b')
note(ax, a / 2, -0.25, '21 cm', 12); note(ax, e, -0.75, 'Cube 9261 − cone 2425.5', 12.5); note(ax, e, -1.2, '= 6835.5 cm³', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
rt('Q46', 2.1, 3.64, '210 m', 'd', '60°', True, ['tan 60° = 210/d', 'd = 210/√3 = 70√3 m'])
path(f'{D}/Q60_sol.png', [(0, 0), (9, 0), (9, 3), (13, 3), (13, -5), (0, -5)], ['9 km', '3 km', '4 km', '8 km', '13 km'], back='5 km north', sides=[1, 1, 1, -1, -1], soff=(-0.8, 0.6), eoff=(-0.9, -0.3), boff=(0.4, 0, 'left'))
path(f'{D}/Q73_sol.png', [(0, 0), (70, 0), (70, 45), (-8, 45), (-8, -31), (0, -31)], ['70 km', '45 km', '78 km', '76 km', '8 km'], back='31 km north', sides=[1, -1, -1, -1, -1], soff=(4, 5), eoff=(6, -3), boff=(3, 0, 'left'))
