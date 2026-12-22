# Solution figures of Set 63: Q30 Q37 Q43 Q44 Q51 Q61.  python3 set63/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
right_tri(f'{D}/Q30_sol.png', 3, 4, '108 ft', '144 ft', '', 'θ', foot='A', low='tan θ = 4/3: 3 parts = 108, 4 parts = 144')
fig, ax = new(7, 4.2); cylinder(ax, 0, 0, 1.6, 2.4, '4 cm', '6 cm'); arrow(ax, 4, 1.2, 5, 1.2); cylinder(ax, 7, 0, 0.8, 1.2, '2 cm', '3 cm'); note(ax, 1.6, -0.9, '2π × 4 × 10 = 80π', 12); note(ax, 7.8, -0.9, '2π × 2 × 5 = 20π', 12); note(ax, 4.6, -1.6, 'small : original = 20 : 80 = 1 : 4', 12.5); save(fig, ax, f'{D}/Q37_sol.png')
# Q43 - side 11 as the base; the foot of the altitude falls outside (true shape)
k = 0.08; foot = (97 ** 2 - 90 ** 2 - 121) / 22; b = 11
fig, ax = new(6.4, 5); ax.add_patch(Polygon([(0, 0), (b * k, 0), (-foot * k, 72 * k)], fc=FILL, ec='black', lw=1.5)); ax.plot([-foot * k, -foot * k], [0, 72 * k], color=RED, lw=1.6, ls='--'); ax.plot([-foot * k - 0.2, 0], [0, 0], 'k', lw=1, ls='--')
note(ax, b * k / 2, -0.3, '11 cm', 11, BLUE); ax.text(-foot * k - 0.15, 36 * k, '72 cm', ha='right', va='center', fontsize=12, color=RED); ax.text(-0.5 * foot * k - 0.15, 34 * k, '90 cm', ha='right', va='center', fontsize=11, color=BLUE); ax.text(-0.36 * foot * k + 0.35, 38 * k, '97 cm', ha='left', va='center', fontsize=11, color=BLUE)
note(ax, -1.8, -0.95, 'Area = 396 cm² = ½ × 11 × h, so h = 72 cm', 12.5); save(fig, ax, f'{D}/Q43_sol.png')
fig, ax = new(8, 3.8)
for x, a, l in ((0, 0.4, '2 cm'), (1.6, 1.4, '12 cm'), (4.3, 1.8, '16 cm'), (8.6, 2.0, '18 cm')): cube(ax, x, 0, a, l)
arrow(ax, 7.2, 1, 8.2, 1); note(ax, 3, -1.1, '8 + 1728 + 4096 = 5832 cm³', 12); note(ax, 9.8, -1.1, '18³ = 5832 cm³', 12); note(ax, 6, -1.75, 'Surface area = 6 × 18² = 1944 cm²', 12.5); save(fig, ax, f'{D}/Q44_sol.png')
path(f'{D}/Q51_sol.png', [(0, 0), (0, 3), (-4, 3), (-4, -2), (-5, -2), (-5, 0)], ['3 m', '4 m', '5 m', '1 m', '2 m'], start='House', end="Uncle", sides=[-1, -1, -1, -1, 1], soff=(0.65, -0.25), eoff=(-0.75, 0.3), back='5 m east', boff=(0.6, -0.35, 'center'))
path(f'{D}/Q61_sol.png', [(0, 0), (0, 54), (56, 54), (56, -5), (-5, -5), (-5, 0)], ['54 km', '56 km', '59 km', '61 km', '5 km'], sides=[-1, 1, 1, 1, 1], soff=(4, 1), eoff=(-3, 4), back='5 km east', boff=(-4, 12, 'right'))
