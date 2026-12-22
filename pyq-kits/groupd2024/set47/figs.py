# Solution figures of Set 47: Q26 Q27 Q30 Q50 Q63 Q68.  python3 set47/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
def alt_tri(out, b, l, r, h, t, k=0.05):   # base b, left side l, right side r, altitude h (all in cm)
    x = (b * b + l * l - r * r) / (2 * b); y = math.sqrt(l * l - x * x); fig, ax = new(6, 5); s = max(b, y, abs(x)); P = [(0, 0), (b, 0), (x, y)]
    ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.5)); ax.plot([x, x], [0, y], color=RED, lw=1.5, ls='--')
    if x < 0 or x > b: ax.plot([0 if x < 0 else b, x], [0, 0], 'k', lw=1, ls=':')
    note(ax, b / 2, -k * s, f'{b} cm', 12, BLUE); ax.text(x / 2 - k * s / 2, y / 2 + (k if x > 0 else -2 * k) * s / 2, f'{l} cm', ha='right', fontsize=12, color=BLUE); ax.text((x + b) / 2 + k * s / 2, y / 2 + k * s / 2, f'{r} cm', ha='left', fontsize=12, color=BLUE)
    ax.text(x + (-0.02 * s if x < 0 or x > b else 0.02 * s), y * 0.3, h, ha='right' if x < 0 else 'left', fontsize=12, color=RED); note(ax, (min(0, x) + max(b, x)) / 2, -2.6 * k * s, t, 12); save(fig, ax, out)
right_tri(f'{D}/Q26_sol.png', 2, 3.464, '5.6 m', 'wall', 'ladder L', '60°', low='cos 60° = 5.6/L, L = 11.2 m', w=4.6, h=5)
alt_tri(f'{D}/Q27_sol.png', 108, 75, 87, 'h = 60 cm', 'Area = 3240 cm² = ½ × 108 × 60')
alt_tri(f'{D}/Q30_sol.png', 18, 20, 34, 'h = 16 cm', 'Area = 144 cm² = ½ × 18 × 16')
# Q50 - athletic track
fig, ax = new(6.4, 4); r = 1.0; L = 3.14
ax.add_patch(Rectangle((0, -r), L, 2 * r, fc=FILL, ec='none')); ax.add_patch(Wedge((0, 0), r, 90, 270, fc=FILL, ec='none')); ax.add_patch(Wedge((L, 0), r, -90, 90, fc=FILL, ec='none'))
ax.plot([0, L], [r, r], 'k', lw=1.6); ax.plot([0, L], [-r, -r], 'k', lw=1.6); ax.add_patch(matplotlib.patches.Arc((0, 0), 2 * r, 2 * r, theta1=90, theta2=270, lw=1.6)); ax.add_patch(matplotlib.patches.Arc((L, 0), 2 * r, 2 * r, theta1=-90, theta2=90, lw=1.6))
ax.plot([0, 0], [-r, r], color='#888', lw=1, ls='--'); ax.plot([L, L], [-r, r], color='#888', lw=1, ls='--'); ax.plot([L, L + r], [0, 0], color=RED, lw=1.4); note(ax, L + r / 2, 0.14, 'r', 13, RED)
note(ax, L / 2, r + 0.17, '100 m', 12, BLUE); note(ax, L / 2, -r - 0.17, '100 m', 12, BLUE); note(ax, L / 2, -r - 0.5, '2πr + 200 = 400,  r = 200 × 7/44 = 31.82 m', 12); save(fig, ax, f'{D}/Q50_sol.png')
path(f'{D}/Q63_sol.png', [(0, 0), (8, 0), (8, -5), (11, -5), (11, -12), (0, -12), (0, -7)], ['8 km', '5 km', '3 km', '7 km', '11 km', '5 km'], start='M', back='7 km south', rev=True, sides=[1, 1, 1, 1, -1, -1], soff=(-0.9, 0.3), eoff=(-0.9, 0), boff=(0.5, 0, 'left'))
path(f'{D}/Q68_sol.png', [(0, 0), (0, -13), (15, -13), (15, 14), (-16, 14), (-16, 0)], ['13 km', '15 km', '27 km', '31 km', '14 km'], back='16 km east', sides=[1, -1, -1, 1, -1], soff=(2, 0.5), eoff=(-2, -1), boff=(0, 2, 'center'))
