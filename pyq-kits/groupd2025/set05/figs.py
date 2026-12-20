# Figures of Set 05 (redrawn): Q44 two pie charts (question) and solution figures Q32 Q42 Q43 Q62.  python3 set05/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
import matplotlib.pyplot as plt
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q44 - two pie charts (clockwise from 12 o'clock, as printed)
fig, axs = plt.subplots(2, 1, figsize=(6.4, 7.2))
cols = ['#4f81bd', '#c0504d', '#9bbb59', '#8064a2']
for ax, t, names, vals in ((axs[0], 'Sources of funds in school', ["NGO's", 'Donations', 'Internal sources', 'Government agencies'], [15, 30, 10, 45]),
                           (axs[1], 'Uses of funds by school', ['School maintenance', 'Reserved', 'Scholarship', 'Payment'], [20, 30, 20, 30])):
    w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white'})
    for wd, v in zip(w, vals):
        a = math.radians((wd.theta1 + wd.theta2) / 2)
        ax.text(0.7 * math.cos(a), 0.7 * math.sin(a), f'{v}%', ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    ax.set_title(t, fontsize=13, fontweight='bold'); ax.set_aspect('equal')
    ax.legend(w, names, loc='center left', bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=11)
fig.savefig(f'{D}/Q44_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q32 - regular 12-gon with interior and exterior angle
fig, ax = new(5, 4.8)
P = [(2 * math.cos(math.radians(-105 + 30 * i)), 2 * math.sin(math.radians(-105 + 30 * i))) for i in range(12)]
ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.4))
B = P[1]; ax.plot([B[0], B[0] + 1.6], [B[1], B[1]], 'k--', lw=1.1)
ax.add_patch(Wedge(B, 0.6, 0, 30, fc='#ffd966', ec='black')); ax.add_patch(Wedge(B, 0.35, 30, 180, fc='#a9d18e', ec='black'))
note(ax, B[0] + 1.0, B[1] + 0.2, '30°', 12); note(ax, B[0] - 0.25, B[1] + 0.6, '150°', 12)
note(ax, 0, -2.5, r'$150^\circ-30^\circ=120^\circ$;  sides $=360^\circ\div30^\circ=12$', 12)
save(fig, ax, f'{D}/Q32_sol.png')

# Q42 - cylinder
fig, ax = new(4.6, 4.4)
cylinder(ax, 0, 0, 0.7, 3.0, 'r', '24.5 cm')
note(ax, 0.6, -0.6, r'$\frac{22}{7}\times r^2\times24.5=1232\Rightarrow r=4$ cm', 12)
save(fig, ax, f'{D}/Q42_sol.png')

# Q43 - hexagon of side 21 m with a circle of radius 7 m
fig, ax = new(4.8, 4.8)
H = [(2.1 * math.cos(math.radians(60 * i)), 2.1 * math.sin(math.radians(60 * i))) for i in range(6)]
ax.add_patch(Polygon(H, fc='#cfe8c6', ec='black', lw=1.4))
for p in H: ax.plot([0, p[0]], [0, p[1]], color='#888', lw=0.7, ls='--')
ax.add_patch(Circle((0, 0), 0.7, fc='#9cc3ea', ec='black', lw=1.2)); ax.plot([0, 0.7 * math.cos(0.52)], [0, 0.7 * math.sin(0.52)], color=BLUE, lw=1.4)
note(ax, 0.95, 0.62, '7 m', 11, BLUE); note(ax, 0, -2.05, '21 m', 11, BLUE)
note(ax, 0, -2.5, r'$1144.4-154=990.4$ m$^2$', 12)
save(fig, ax, f'{D}/Q43_sol.png')

path(f'{D}/Q62_sol.png', [(0, 0), (0, -19), (-29, -19), (-29, -7), (-13, -7), (-13, -15), (-11, -15), (-11, 0)],
     ['19 km', '29 km', '12 km', '16 km', '8 km', '2 km', '15 km'], start='A', end='P', back='11 km (go East)',
     sides=[1, 1, 1, 1, -1, -0.5, -1], soff=(2, 1), eoff=(-2, 1), boff=(0, 2, 'center'))
