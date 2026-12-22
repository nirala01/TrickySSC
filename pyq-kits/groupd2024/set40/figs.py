# Solution figures of Set 40: Q32 Q34 Q49 Q50 Q60 Q79.  python3 set40/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
# Q32 - rectangle
fig, ax = new(6, 4); ax.add_patch(Rectangle((0, 0), 17, 9, fc=FILL, ec='black', lw=1.5)); note(ax, 8.5, 4.5, '153 m²', 14); note(ax, 8.5, -1, 'l = 17 m', 12, BLUE); note(ax, 19, 4.5, 'b = 9 m', 12, BLUE); note(ax, 8.5, -2.9, '12 × 12 = 144 = 153 − 9;  20 × 11 = 220 = 153 + 67', 12); save(fig, ax, f'{D}/Q32_sol.png')
bisect_quad(f'{D}/Q34_sol.png', ['∠STR = 10.5°, ∠R + ∠S = 2 × 169.5° = 339°', '∠P + ∠Q = 21° = 3x + 4x, x = 3°   (not to scale)'])
# Q49 - equilateral triangle
fig, ax = new(4.8, 4.6); ax.add_patch(Polygon([(0, 0), (8, 0), (4, 6.93)], fc=FILL, ec='black', lw=1.5)); note(ax, 4, -0.6, '8 cm', 12, BLUE); note(ax, 1, 3.8, '8 cm', 12, BLUE); note(ax, 7, 3.8, '8 cm', 12, BLUE); note(ax, 4, 2.4, '16√3 cm²', 13); note(ax, 4, -1.6, 'Perimeter = 3 × 8 = 24 cm', 12.5); save(fig, ax, f'{D}/Q49_sol.png')
right_tri(f'{D}/Q50_sol.png', 2, 3.464, 'shadow x', 'pole √3x', 'sun ray', 'θ', low='tan θ = √3, θ = 60°', w=4.6, h=5)
path(f'{D}/Q60_sol.png', [(0, 0), (21, 0), (21, 11), (-4, 11), (-4, -5), (0, -5)], ['21 km', '11 km', '25 km', '16 km', '4 km'], back='5 km north', sides=[1, -1, -1, -1, -1], soff=(-1, 1.2), eoff=(1.5, -0.6), boff=(0.8, 0, 'left'))
path(f'{D}/Q79_sol.png', [(0, 0), (0, 49), (-51, 49), (-51, -5), (13, -5), (13, 0)], ['49 km', '51 km', '54 km', '64 km', '5 km'], back='13 km west', sides=[-1, -1, -1, -1, -1], soff=(-4, -0.5), eoff=(1, 4), boff=(-6, 9, 'left'))
