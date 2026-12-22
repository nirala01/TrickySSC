# Solution figures of Set 90: Q33 Q38 Q39 Q46 Q53 Q80.  python3 set90/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
fig, ax = new(6.4, 4.6); cuboid(ax, 0, 0, 5, 4, 4, "10 cm", "8 cm", "8 cm", "2 × 8 × (10 + 8) = 288 cm²"); note(ax, 2.5, 2, "80 cm²", 12); note(ax, 5.8, 2.8, "64 cm²", 12); save(fig, ax, f"{D}/Q33_sol.png")
fig, ax = new(4.6, 5.4); cuboid(ax, 0, 0, 1.6, 5, 0.6, "21 cm", "219 cm", "2 cm"); note(ax, 0.8, -0.95, "9198 ÷ (21 × 2) = 219 cm", 12.5); note(ax, 0.8, -1.4, "(not to scale)", 10); save(fig, ax, f"{D}/Q38_sol.png")
bisect_quad(f"{D}/Q39_sol.png", ["∠I + ∠J = 11° + 79° = 90°", "∠LZK = 90° ÷ 2 = 45°"], names="IJKLZ")
right_tri(f"{D}/Q46_sol.png", 6, 3.464, "60√3 m", "60 m", "", "30°", foot="car", low="60 × 1.7 = 102 m", w=6, h=4)
path(f"{D}/Q53_sol.png", [(0, 0), (-60, 0), (-60, 55), (4, 55), (4, -16), (0, -16)], ["60 km", "55 km", "64 km", "71 km", "4 km"], sides=[-1, 1, 1, 1, 1], back="16 km north", soff=(-4, 4), eoff=(-4, -4), boff=(-3, -1, "right"))
path(f"{D}/Q80_sol.png", [(0, 0), (12, 0), (12, -10), (15, -10), (15, -15), (-3, -15), (-3, 0)], ["12 km", "10 km", "3 km", "5 km", "18 km", "15 km"], start="K", end="Z", sides=[1, -1, 1, 1, 1, 1], back="3 km west", rev=True, soff=(0.3, -1.3), eoff=(-1.2, 0), boff=(0, 1.2, "center"))
