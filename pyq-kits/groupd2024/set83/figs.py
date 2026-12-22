# Solution figures of Set 83: Q32 Q43 Q48 Q70 Q74.  python3 set83/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
bisect_quad(f"{D}/Q32_sol.png", ["∠I + ∠J = 35° + 24° = 59°", "∠LZK = 59° ÷ 2 = 29.5°"], names="IJKLZ")
fig, ax = new(4.4, 4.4); sphere(ax, 0, 0, 1.8, "9 cm"); note(ax, 0, -2.3, "4/3 × 3.1 × 9³ = 3013.2 cm³", 12.5); save(fig, ax, f"{D}/Q43_sol.png")
fig, ax = new(6.6, 3.6); ax.add_patch(Wedge((1.4, 0), 1.3, 180, 360, fc="#9cc3ea", ec="none")); ax.add_patch(Circle((1.4, 0), 1.3, fc="none", ec="black", lw=1.6)); ax.plot([0.1, 2.7], [0, 0], color=BLUE, lw=1.2)
ax.plot([1.4, 1.4 + 1.3 * 0.6], [0, 1.3 * 0.8], color=RED, lw=1.4); note(ax, 1.25, 0.65, "3.5 cm", 11, RED); note(ax, 1.4, -0.55, "19.25 cm²", 11.5)
ax.add_patch(Rectangle((3.9, -1.3), 4.4, 1.3, fc="#9cc3ea", ec="none")); ax.plot([3.9, 8.3], [1.3, 1.3], "k", lw=1.6); ax.plot([3.9, 8.3], [-1.3, -1.3], "k", lw=1.6); arrow(ax, 4.7, -0.65, 7.5, -0.65); note(ax, 6.1, -0.3, "2 m/s, 5 min", 11.5); dim(ax, 3.9, -1.65, 8.3, -1.65, "600 m = 60,000 cm", off=(0, -0.3))
note(ax, 4.2, -2.65, "19.25 × 60,000 cm³ = 1155 litres", 12.5); save(fig, ax, f"{D}/Q48_sol.png")
path(f"{D}/Q70_sol.png", [(0, 0), (0, 8), (-3, 8), (-3, 13), (0, 13), (0, 12)], ["8 km", "3 km", "5 km", "3 km", "1 km  "], start="M", sides=[-1, 1, 1, 1, 1], back="12 km south", bshift=(0.25, 0), soff=(-1, 0), eoff=(-0.8, -0.6), boff=(0.8, 3.6, "left"))
path(f"{D}/Q74_sol.png", [(0, 0), (0, 47), (48, 47), (48, -4), (-8, -4), (-8, 0)], ["47 km", "48 km", "51 km", "56 km", "4 km"], sides=[-1, 1, 1, 1, 1], back="8 km east", soff=(4, 1), eoff=(-4, 1), boff=(3, 6, "right"))
