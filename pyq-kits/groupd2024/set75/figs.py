# Solution figures of Set 75: Q26 Q39 Q48 Q51 Q80.  python3 set75/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = "#c0392b"
def tri(out, l, m, base, h, foot, sl, sr, bl, hl, low):   # base from (0, 0) to (base, 0), foot of the altitude at x = foot, height h (to scale)
    s = 6 / max(base, abs(foot) + base if foot < 0 else base); B, H, F = base * s, h * s, foot * s
    fig, ax = new(6, 4.2); ax.add_patch(Polygon([(0, 0), (B, 0), (F, H)], fc=FILL, ec="black", lw=1.6))
    if F < 0: ax.plot([F - 0.2, 0], [0, 0], "k", lw=1, ls="--")
    ax.plot([F, F], [0, H], color=RED, lw=1.6); ax.plot([F, F + 0.22, F + 0.22], [0.22, 0.22, 0], "k", lw=1)
    note(ax, F / 2 + l[0], H / 2 + l[1], sl, 12); note(ax, (F + B) / 2 + m[0], H / 2 + m[1], sr, 12); note(ax, B / 2, -0.3, bl, 12, BLUE); ax.text(F + (-0.12 if F < 0 else 0.12), H * 0.45, hl, ha="right" if F < 0 else "left", va="center", fontsize=12, color=RED)
    note(ax, B / 2 + min(F, 0) / 2, -0.85, low, 12.5); save(fig, ax, out)
tri(f'{D}/Q26_sol.png', (-0.35, 0.1), (0.2, 0.35), 84, 40, 9, '41', '85', '84 cm', '40', 'Area 1680 cm² = ½ × 84 × 40')
fig, ax = new(4.4, 4.4); sphere(ax, 0, 0, 1.7, '30 cm'); note(ax, 0, -2.2, '4π × 30² = 3600π cm²', 12.5); save(fig, ax, f'{D}/Q39_sol.png')
fig, ax = new(7.6, 3.8); cuboid(ax, 0, 0, 1.6, 2, 0.8, 'l', 'h', 'b', 'V = l × b × h'); arrow(ax, 2.9, 1.2, 4.1, 1.2); cuboid(ax, 5.2, 0, 2.0, 2.8, 1.07, '5l/4', '7h/5', '4b/3', '5/4 × 4/3 × 7/5 V = 7/3 V'); save(fig, ax, f'{D}/Q48_sol.png')
path(f'{D}/Q51_sol.png', [(0, 0), (45, 0), (45, -48), (-6, -48), (-6, 15), (0, 15)], ['45 km', '48 km', '51 km', '63 km', '6 km'], sides=[-1, 1, 1, 1, 1], back='15 km south', soff=(4, -5), eoff=(4, 2), boff=(3, 1, 'left'))
path(f'{D}/Q80_sol.png', [(0, 0), (0, -83), (31, -83), (31, -38), (-24, -38), (-24, 0), (-40, 0)], ['83 km', '31 km', '45 km', '               55 km', '38 km', '16 km'], start='Y', end='Z', sides=[-1, -1, -1, -1, -1, 1], back='40 km east', bshift=(0, 5), soff=(5, 0), eoff=(-5, 0), boff=(0, 11, 'center'))
