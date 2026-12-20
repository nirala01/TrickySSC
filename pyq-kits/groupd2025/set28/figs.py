# Figures of Set 28 (redrawn): Q49 two pie charts (question); solution figures Q43 Q45 Q48 Q74.  python3 set28/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
COLS = ['#8EA9DB', '#F4B183', '#BFBFBF', '#FFD966', '#A9D18E']

# Q49 - two pie charts
fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.4))
for ax, ttl, vals in ((axs[0], "March month's salary: ₹34,000", [40, 22, 18, 13, 7]), (axs[1], "April month's salary: ₹35,000", [35, 20, 5, 15, 25])):
    w, _ = ax.pie(vals, colors=COLS, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
    for wd, v, n in zip(w, vals, 'ABCDE'):
        a = math.radians((wd.theta1 + wd.theta2) / 2); r = 0.68 if v > 6 else 0.8
        ax.text(r * math.cos(a), r * math.sin(a), f'{n}\n{v}%', ha='center', va='center', fontsize=10)
    ax.set_title(ttl, fontsize=12, fontweight='bold'); ax.set_aspect('equal')
fig.legend(w, ['A - Education', 'B - Savings', 'C - Grocery', 'D - Electricity and Phone Bills', 'E - Miscellaneous'], loc='lower center', ncol=3, frameon=False, fontsize=10.5)
fig.subplots_adjust(bottom=0.2, top=0.9, wspace=0.05)
fig.savefig(f'{D}/Q49_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q43 - cube and cuboid
fig, ax = new(7.2, 3.8); cube(ax, 0, 0, 2.2, '5 cm'); note(ax, 1.5, 3.6, 'Box A: 6 × 5² = 150 cm²', 12)
x, y, l, h, dx, dy = 5, 0, 3.2, 1.6, 1.1, 0.8
for pts, c in (([(x, y), (x + l, y), (x + l, y + h), (x, y + h)], FILL), ([(x, y + h), (x + l, y + h), (x + l + dx, y + h + dy), (x + dx, y + h + dy)], '#eef4fc'), ([(x + l, y), (x + l + dx, y + dy), (x + l + dx, y + h + dy), (x + l, y + h)], '#c7d9f1')): ax.add_patch(Polygon(pts, fc=c, ec='black', lw=1.3))
note(ax, x + l / 2, -0.3, '6 cm', 11, BLUE); note(ax, x + l + dx + 0.5, dy + h / 2, '3 cm', 11, BLUE); note(ax, x + l + 0.95, 0.2, '4 cm', 11, BLUE); note(ax, x + 2.2, 3.6, 'Box B: 2(24 + 12 + 18) = 108 cm²', 12)
note(ax, 4.3, -1.1, 'A: 150 × 1.10 × ₹10 = ₹1,650      B: 108 × 1.15 × ₹10 = ₹1,242', 12); save(fig, ax, f'{D}/Q43_sol.png')
# Q45 - two equal circles with a common external tangent
fig, ax = new(6.4, 3.6); r = 1.2
for cx in (0, 2 * r): ax.add_patch(Circle((cx, 0), r, fc=FILL, ec='black', lw=1.3)); ax.plot(cx, 0, 'o', color=BLUE, ms=5); ax.plot([cx, cx], [0, r], color=BLUE, lw=1.2)
ax.plot([-1.6, 2 * r + 1.6], [r, r], 'k', lw=1.5); ax.plot([0, 2 * r], [0, 0], color='#c0392b', lw=1.8, ls='--')
note(ax, -0.15, 0.55, 'r', 13, BLUE); note(ax, 2 * r + 0.15, 0.55, 'r', 13, BLUE); note(ax, r, r + 0.25, 'tangent = 2r', 12); note(ax, r, -0.45, 'd = 2r', 12, '#c0392b')
note(ax, -0.3, -0.05, 'P', 12); note(ax, 2 * r + 0.3, -0.05, 'Q', 12); note(ax, r, -1.75, 'Equal radii: the centres and the points of contact form a rectangle, so d = tangent = 2r', 11); save(fig, ax, f'{D}/Q45_sol.png')
# Q48 - two spheres
fig, ax = new(6.4, 3.8); sphere(ax, 0, 0, 1.5, '7 cm'); sphere(ax, 4, 0, 1.1, 'R'); note(ax, 0, 1.9, 'Area = 4π × 7² = 196π', 12); note(ax, 4, 1.9, 'Volume = (4/3)πR³', 12)
note(ax, 2, -2.2, '(4/3)πR³ = 196π   →   R³ = 147   →   R = ∛147 cm', 13); save(fig, ax, f'{D}/Q48_sol.png')
# Q74 - path with left turns
path(f'{D}/Q74_sol.png', [(0, 0), (0, 6), (-8, 6), (-8, -4), (4, -4), (4, 0)], ['6 km', '8 km', '10 km', '12 km', '4 km'], start='A', end='B', back='4 km to the west', sides=[-1, 1, 1, 1, 1], soff=(-1.0, 0.5), eoff=(0.9, 0.5), boff=(0, -0.9, 'center'))
