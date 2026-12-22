# Solution figures of Set 31: Q31 Q34 Q45 Q47 Q52 Q66.  python3 set31/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
# Q31 - cylinder
fig, ax = new(4.6, 5.2); cylinder(ax, 0, 0, 1.3, 3.2, '6 m', '15 m'); note(ax, 1.3, -0.95, 'V/CSA = r/2 = 3, r = 6 m', 12); note(ax, 1.3, -1.4, 'TSA = 565.2 + 226.08 = 791.28 m²', 12); save(fig, ax, f'{D}/Q31_sol.png')
# Q34 - two cylinders
fig, ax = new(6.4, 5.6); cylinder(ax, 0, 0, 1, 1.6, 'r', 'h'); cylinder(ax, 4.4, 0, 0.85, 3.98, '0.85r', '2.49h'); arrow(ax, 2.3, 0.8, 3, 0.8); note(ax, 2.9, -0.85, 'Volume: 0.85² × 2.49 = 1.799 times (+80%)', 12.5); save(fig, ax, f'{D}/Q34_sol.png')
bisect_quad(f'{D}/Q45_sol.png', ['∠STR = 42.5°, ∠R + ∠S = 2 × 137.5° = 275°', '∠P + ∠Q = 85° = 8x + 9x, x = 5°   (not to scale)'])
right_tri(f'{D}/Q47_sol.png', 4, 4, 'd', '15 m', '', '45°', low='tan 45° = 15/d, d = 15 m')
path(f'{D}/Q52_sol.png', [(0, 0), (0, -47), (-65, -47), (-65, 18), (12, 18), (12, 0)], ['47 km', '65 km', '65 km', '77 km', '18 km'], back='12 km west', sides=[1, 1, 1, 1, 1], soff=(-5, 4), eoff=(6, 0), boff=(-3, -7, 'left'))
path(f'{D}/Q66_sol.png', [(0, 0), (0, 15), (18, 15), (18, -8), (-8, -8), (-8, 0)], ['15 km', '18 km', '23 km', '26 km', '8 km'], back='8 km east', sides=[1, 1, 1, -1, 1], soff=(1.6, 1), eoff=(-1.8, 1.4), boff=(0, 1.6, 'center'))
