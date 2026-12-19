# Figures of Set 03 (redrawn): Q50 two pie charts (question) and solution figures Q27 Q43 Q48 Q49 Q76 Q77.  python3 set03/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
import matplotlib.pyplot as plt
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q50 - two pie charts (clockwise from 12 o'clock, as printed)
names = ['Salaries', 'Marketing', 'Research', 'Transport', 'Miscellaneous']
cols = ['#5b9bd5', '#ed7d31', '#a5a5a5', '#ffc000', '#4472c4']
fig, axs = plt.subplots(2, 1, figsize=(6.4, 7.2))
for ax, yr, vals in ((axs[0], 2024, [40, 20, 15, 10, 15]), (axs[1], 2025, [35, 25, 20, 10, 10])):
    w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white'})
    for wd, v in zip(w, vals):
        a = math.radians((wd.theta1 + wd.theta2) / 2)
        ax.text(0.65 * math.cos(a), 0.65 * math.sin(a), f'{v}%', ha='center', va='center', fontsize=11, fontweight='bold')
    ax.set_title(f'Percentage wise expenditure distribution in {yr}', fontsize=11, fontweight='bold'); ax.set_aspect('equal')
    ax.legend(w, names, loc='center left', bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=10)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q27 - cylinder r +20%, h -10%
fig, ax = new(6, 3.4)
cylinder(ax, 0, 0, 0.8, 2.4, 'r', 'h')
arrow(ax, 2.0, 1.2, 3.0, 1.2, 'r × 1.2,\nh × 0.9')
cylinder(ax, 4.9, 0, 0.96, 2.16, '1.2r', '0.9h')
note(ax, 3.2, -0.6, r'$V\propto r^2h:\ 1.44\times0.9=1.296\Rightarrow +29.6\%$', 12)
save(fig, ax, f'{D}/Q27_sol.png')

# Q43 - tower, point A 40 m away, balloon above A
fig, ax = new(5, 4.6)
s = 0.04; h = 40 / math.sqrt(3); up = 40 * math.sqrt(3)
ax.plot([-0.5, 2.3], [0, 0], 'k', lw=1.2); ax.add_patch(Rectangle((-0.25, 0), 0.25, h * s, fc='#e8e8e8', ec='black'))
T = (0, h * s); A = (40 * s, 0); Bl = (40 * s, (h + up) * s)
ax.plot(*zip(T, A), color=BLUE, lw=1.1); ax.plot(*zip(T, Bl), color=BLUE, lw=1.1)
ax.plot([0, 40 * s + 0.3], [h * s, h * s], 'k', lw=0.8, ls='--'); ax.plot([40 * s, 40 * s], [0, (h + up) * s], 'k', lw=0.8, ls=':')
ax.add_patch(Circle(Bl, 0.12, fc='#f5b7b1', ec='#c0392b'))
note(ax, 0.55, h * s - 0.18, '30°', 10); note(ax, 0.5, h * s + 0.22, '60°', 10)
note(ax, A[0] + 0.15, -0.2, 'A', 12); note(ax, 0.8, -0.25, '40 m', 10)
note(ax, A[0] + 0.85, h * s / 2, r'$\frac{40}{\sqrt{3}}$', 12, BLUE); note(ax, A[0] + 0.85, h * s + up * s / 2, r'$40\sqrt{3}$', 12, BLUE)
note(ax, 1.0, -0.75, r'Height above A $=\frac{40}{\sqrt{3}}+40\sqrt{3}=\frac{160}{\sqrt{3}}$', 11)
save(fig, ax, f'{D}/Q43_sol.png')

# Q48 - SAS: included angle at Y and Q
fig, ax = new(6.4, 2.8)
for dx, (a, b, c) in ((0, ('X', 'Y', 'Z')), (3.4, ('P', 'Q', 'R'))):
    P1, P2, P3 = (dx + 0.6, 1.8), (dx, 0), (dx + 2.4, 0)
    ax.add_patch(Polygon([P1, P2, P3], fc=FILL, ec='black', lw=1.3))
    ax.plot([P1[0], P2[0]], [P1[1], P2[1]], color='#c0392b', lw=2.4); ax.plot([P2[0], P3[0]], [P2[1], P3[1]], color='#2e7d32', lw=2.4)
    ax.add_patch(Wedge(P2, 0.35, 0, 71.6, fc='#ffd966', ec='black'))
    note(ax, P1[0], P1[1] + 0.2, a, 12); note(ax, P2[0] - 0.15, P2[1] - 0.15, b, 12); note(ax, P3[0] + 0.15, P3[1] - 0.15, c, 12)
note(ax, 2.9, -0.6, r'$XY=PQ,\ YZ=QR,\ \angle XYZ=\angle PQR \Rightarrow$ SAS', 12)
save(fig, ax, f'{D}/Q48_sol.png')

# Q49 - quarter sector of radius 28
fig, ax = new(4.4, 4.2)
sector(ax, 0, 0, 2, 90, 'r = 28 m', r'$90^\circ$', r'Boundary $=28+28+44=100$ m; $\times3\times15=$ ₹4500')
save(fig, ax, f'{D}/Q49_sol.png')

path(f'{D}/Q76_sol.png', [(0, 0), (0, 22), (-24, 22), (-24, -16), (17, -16), (17, 0)], ['22 km', '24 km', '38 km', '41 km', '16 km'],
     start='A', end='P', back='17 km (go West)', sides=[1, 1, 1, 1, 1], soff=(-3, -3), eoff=(4, 3), boff=(0, -4, 'center'))
path(f'{D}/Q77_sol.png', [(0, 0), (-29, 0), (-29, -11), (17, -11), (17, 25), (12, 25), (12, 16), (0, 16)],
     ['29 km', '11 km', '46 km', '36 km', '5 km', '9 km', '12 km'], start='A', end='P', back='16 km (go South)',
     sides=[1, -1, -1, -1, -1, -1, 1], soff=(3, -4), eoff=(-3, 4), boff=(-3, 0, 'right'))
