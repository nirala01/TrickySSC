# Solution figures of Set 30: Q25 Q42 Q43 Q47 Q58 Q77 (Q25_stem.png is the figure of the PDF, redrawn).  python3 set30/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)
RED = '#c0392b'
# Q25 stem - as printed (the picture in the PDF is only 217 x 48 px)
fig, ax = new(6, 1.6); ax.plot([0.12, 0.53, 1.18], [0.42, 0.07, 0.38], 'k', lw=2.6); ax.plot([0.53, 2.7], [0.07, 0.12], 'k', lw=2.6); ax.add_patch(Circle((0.1, 0.47), 0.055, fc='black')); save(fig, ax, f'{D}/Q25_stem.png')
# Q25 - three right-hand planes, same height
fig, ax = new(7, 3.6); ax.plot([-1.6, 0, 1.6], [1.6, 0, 1.6], 'k', lw=1.8); ax.plot([0, 3.6], [0, 1.6], color=BLUE, lw=1.8); ax.plot([0, 6], [0, 0], color=RED, lw=1.8); ax.plot([-1.6, 5], [1.6, 1.6], 'k--', lw=0.8); ax.add_patch(Circle((-1.5, 1.72), 0.12, fc='black'))
note(ax, 1.55, 1.85, 'equal slope', 10.5); note(ax, 3.9, 1.85, 'Case-I: longer path', 10.5, BLUE); note(ax, 4.4, -0.25, 'Case-II (flat): moves forever', 10.5, RED); note(ax, -2.35, 1.3, 'same\nheight', 10.5); save(fig, ax, f'{D}/Q25_sol.png')
# Q42 - point in a rectangle
fig, ax = new(5.8, 4.8); W, Hh = 5.0, 3.4; P = (2.6, 2.3); V = {'A': (0, Hh), 'B': (W, Hh), 'C': (W, 0), 'D': (0, 0)}
ax.add_patch(Rectangle((0, 0), W, Hh, fc=FILL, ec='black', lw=1.5)); ax.plot(*P, 'o', color='black'); note(ax, P[0] - 0.02, P[1] - 0.35, 'P', 13)
for k, t, c in (('A', '86', BLUE), ('C', '79', BLUE), ('B', '49', RED), ('D', 'PD', RED)):
    ax.plot(*zip(P, V[k]), color=c, lw=1.4); note(ax, (P[0] + V[k][0]) / 2, (P[1] + V[k][1]) / 2 + 0.24, t, 12, c); note(ax, V[k][0] + (0.25 if V[k][0] else -0.25), V[k][1], k, 13)
note(ax, W / 2, -0.5, 'PA² + PC² = PB² + PD²', 12.5); note(ax, W / 2, -0.95, '7396 + 6241 − 2401 = 11236 = 106²   (not to scale)', 12); save(fig, ax, f'{D}/Q42_sol.png')
# Q43 - layer of paint
fig, ax = new(5, 5); ax.add_patch(Circle((0, 0), 1.75, fc='#f3c98b', ec='black', lw=1.3)); ax.add_patch(Circle((0, 0), 1.4, fc=FILL, ec='black', lw=1.3)); ax.plot([0, 1.4], [0, 0], color=BLUE, lw=1.3); note(ax, 0.7, 0.17, '7 cm', 12, BLUE); m = 1.75 * math.cos(math.radians(130)), 1.75 * math.sin(math.radians(130)); ax.plot([0, m[0]], [0, m[1]], color='#c0392b', lw=1.3); note(ax, -0.1, 0.85, '7.5 cm', 12, '#c0392b')
note(ax, 0, -2.1, 'Layer = (4/3)π(7.5³ − 7³)', 12.5); note(ax, 0, -2.5, '= 330.52 ≈ 331 cm³', 12.5); save(fig, ax, f'{D}/Q43_sol.png')
# Q47 - hollow sphere to cone
fig, ax = new(6.8, 5.4); ax.add_patch(Circle((0, 1.6), 1.3, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Circle((0, 1.6), 0.78, fc='white', ec='black', lw=1.3)); ax.plot([0, 0.78], [1.6, 1.6], color=BLUE, lw=1.2); note(ax, 0.38, 1.77, '6', 12, BLUE); ax.plot([0, -0.92], [1.6, 0.68], color=RED, lw=1.2); note(ax, -0.25, 1.08, '10', 12, RED)
arrow(ax, 1.6, 1.6, 2.6, 1.6, 'melted'); cone(ax, 4.2, 0.9, 4.3, '8', '', 'h'); note(ax, 2.2, -0.8, '4 × (1000 − 216) = 64h', 12.5); note(ax, 2.2, -1.2, 'h = 49 cm   (not to scale)', 12.5); save(fig, ax, f'{D}/Q47_sol.png')
path(f'{D}/Q58_sol.png', [(0, 0), (-10, 0), (-10, -8), (-15, -8), (-15, -16), (0, -16), (0, -20)], ['10 km', '8 km', '5 km', '8 km', '15 km', '4 km'], end='D', sides=[-1, 1, -1, -1, -1, 1], soff=(1, 1), eoff=(-1.2, -0.6))
path(f'{D}/Q77_sol.png', [(0, 0), (-18, 0), (-18, 26), (-48, 26), (-48, -42), (-79, -42), (-79, 0), (-95, 0)], ['18 km', '26 km', '30 km', '68 km', '31 km', '42 km', '16 km'], start='Y', end='Z', back='95 km east', sides=[1, -1, -1, -1, 1, 1, -1], soff=(5, 5), eoff=(-5, 5), boff=(19, -19, 'center'), bshift=(0, -4))
