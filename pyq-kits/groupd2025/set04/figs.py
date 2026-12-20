# Figures of Set 04 (redrawn): Q48 two pie charts (question) and solution figures Q30 Q39 Q49 Q60.  python3 set04/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
import matplotlib.pyplot as plt
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q48 - two pie charts (clockwise from 12 o'clock, as printed)
fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.3))
cols = ['#5b9bd5', '#ed7d31', '#a5a5a5', '#ffc000', '#70ad47', '#c9a0dc']
for ax, t, vals in ((axs[0], 'Total population of\nsix villages in 2024 = 1,50,000', [25, 10, 12, 20, 15, 18]),
                    (axs[1], 'Female population of\nsix villages in 2024 = 75,000', [28, 13, 8, 16, 12, 23])):
    w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white'})
    for wd, v, n in zip(w, vals, 'PQRSTU'):
        a = math.radians((wd.theta1 + wd.theta2) / 2)
        ax.text(0.66 * math.cos(a), 0.66 * math.sin(a), f'{n}\n{v}%', ha='center', va='center', fontsize=11)
    ax.set_title(t, fontsize=12); ax.set_aspect('equal')
fig.savefig(f'{D}/Q48_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q30 - sector of 216 degrees folds into the cone
fig, ax = new(7, 3.8)
ax.add_patch(Wedge((0, 1.5), 1.5, -18, 198, fc=FILL, ec='black', lw=1.3))
note(ax, 0, 1.95, '216°', 12); note(ax, -0.85, 1.0, '15 cm', 11, BLUE); note(ax, 0.95, 1.0, '15 cm', 11, BLUE)
arrow(ax, 2.0, 1.4, 3.0, 1.4, 'fold')
cone(ax, 4.5, 0.95, 1.6, '', '15 cm'); note(ax, 4.98, 0.13, '9 cm', 10, BLUE)
note(ax, 2.3, -0.75, r'TSA $=\pi r(l+r)=\pi\times9\times(15+9)=216\pi$ cm$^2$', 12)
save(fig, ax, f'{D}/Q30_sol.png')

# Q39 - rectangle 4 x 3 with diagonal 5
fig, ax = new(4.6, 3.8)
ax.add_patch(Rectangle((0, 0), 4, 3, fc=FILL, ec='black', lw=1.4)); ax.plot([0, 4], [0, 3], color='#c0392b', lw=1.4)
note(ax, 2, -0.25, 'l = 4 cm', 11, BLUE); note(ax, 4.6, 1.5, 'b = 3 cm', 11, BLUE); note(ax, 1.7, 1.75, '5 cm', 12, '#c0392b')
note(ax, 2, -0.8, r'$(l+b)^2=25+2\times12=49\Rightarrow l+b=7$', 11); note(ax, 2, -1.25, r'Perimeter $=2\times7=14$ cm', 11)
save(fig, ax, f'{D}/Q39_sol.png')

# Q49 - parallel lines and a transversal
fig, ax = new(5, 3.6)
m = math.tan(math.radians(70))
for y in (0, 2): ax.plot([-1.6, 3], [y, y], 'k', lw=1.5)
ax.plot([-0.7 / m, 2.7 / m], [-0.7, 2.7], color=BLUE, lw=1.5)
ax.add_patch(Wedge((0, 0), 0.45, 0, 70, fc='#ffd966', ec='black')); ax.add_patch(Wedge((2 / m, 2), 0.35, 250, 360, fc='#a9d18e', ec='black'))
note(ax, 0.75, 0.3, '70°', 12); note(ax, 2 / m + 0.65, 1.65, '110°', 12)
note(ax, 0.7, -1.05, r'$70^\circ+x=180^\circ\Rightarrow x=110^\circ$', 12)
save(fig, ax, f'{D}/Q49_sol.png')

path(f'{D}/Q60_sol.png', [(0, 0), (0, 26), (-19, 26), (-19, 14), (-34, 14), (-34, -28), (5, -28), (5, 0)],
     ['26 km', '19 km', '12 km', '15 km', '42 km', '39 km', '28 km'], start='A', end='P', back='5 km (go West)',
     sides=[-1, 1, -1, 1, 1, 1, -1], soff=(-4, 0), eoff=(4, 1), boff=(8, 5, 'left'))
