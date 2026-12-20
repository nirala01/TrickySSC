# Figures of Set 23 (redrawn): Q46 two pie charts (question); solution figures Q28 Q45 Q49 Q72 Q73 Q74.  python3 set23/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q46 - sources and uses of funds
C = ['#4f81bd', '#c0504d', '#9bbb59', '#8064a2']
fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.3))
for ax, T, N, V in ((axs[0], 'Sources of funds in school', ["NGO's", 'Donations', 'Internal sources', 'Government agencies'], [15, 30, 10, 45]), (axs[1], 'Uses of funds by school', ['School maintenance', 'Reserved', 'Scholarship', 'Payment'], [20, 30, 20, 30])):
    w, _ = ax.pie(V, colors=C, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
    for wd, k in zip(w, V):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.68 * math.cos(a), 0.68 * math.sin(a), f'{k}%', ha='center', va='center', fontsize=12.5, color='white', fontweight='bold')
    ax.legend(w, N, loc='upper center', bbox_to_anchor=(0.5, 0.02), ncol=2, frameon=False, fontsize=11); ax.set_title(T, fontsize=13.5, fontweight='bold')
fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q28 - triangle before and after
fig, ax = new(6.4, 4)
for x0, b, h, bl, hl in ((0, 4, 2.5, 'b', 'h'), (6.6, 3, 3.5, '0.75b', '1.4h')):
    ax.add_patch(Polygon([(x0, 0), (x0 + b, 0), (x0 + 0.35 * b, h)], fc=FILL, ec='black', lw=1.5))
    ax.plot([x0 + 0.35 * b] * 2, [0, h], color=BLUE, lw=1.1, ls='--'); note(ax, x0 + 0.35 * b + 0.45, 0.45 * h - 0.2, hl, 12, BLUE); note(ax, x0 + b / 2, -0.35, bl, 12, BLUE)
arrow(ax, 4.6, 1.2, 6, 1.2); note(ax, 4.8, -1.2, r'area: $1.4\times0.75=1.05$, so +5%', 14)
save(fig, ax, f'{D}/Q28_sol.png')

# Q45 - tank with the cube and the cuboid
fig, ax = new(6.8, 4)
ax.add_patch(Rectangle((0, 0), 8, 3, fc='#cfe3f7', ec='none')); ax.add_patch(Rectangle((0, 3), 8, 0.237, fc='#7fb2e5', ec='none'))
ax.plot([0, 0, 8, 8], [5, 0, 0, 5], 'k', lw=1.6); ax.plot([0, 8], [3, 3], color=BLUE, lw=1, ls='--')
ax.add_patch(Rectangle((1.2, 0), 2, 2, fc='#f3c98b', ec='black', lw=1.3)); note(ax, 2.2, 1, '20 cm\ncube', 11)
ax.add_patch(Rectangle((4.4, 0), 2.6, 1, fc='#f3c98b', ec='black', lw=1.3)); note(ax, 5.7, 0.5, '26 × 13 × 10', 11)
note(ax, 9.2, 3.12, 'rise 2.37 cm', 11, BLUE); dim(ax, -0.3, 0, -0.3, 3, '30 cm', off=(-0.75, 0)); note(ax, 4, -0.4, 'base 80 cm × 60 cm', 12)
note(ax, 4, -1.3, r'rise $=\dfrac{8000+3380}{80\times60}\approx2.37$ cm', 14)
save(fig, ax, f'{D}/Q45_sol.png')

# Q49 - regular decagon
fig, ax = new(6, 4.4)
p = [(2.4 * math.cos(math.radians(-108 + 36 * i)), 2.4 * math.sin(math.radians(-108 + 36 * i))) for i in range(10)]
ax.add_patch(Polygon(p, fc=FILL, ec='black', lw=1.6))
A, B, Cc = p[0], p[1], p[2]; ext = (B[0] + 1.7, B[1]); ax.plot([B[0], ext[0]], [B[1], ext[1]], 'k', lw=1.1, ls='--')
ax.add_patch(Wedge(B, 0.45, 36, 180, fc='#9cc3ea', ec=BLUE)); ax.add_patch(Wedge(B, 0.85, 0, 36, fc='#f8d7b0', ec='#c0392b'))
note(ax, B[0] - 0.35, B[1] + 0.72, '144°', 12, BLUE); note(ax, B[0] + 1.25, B[1] + 0.3, '36°', 12, '#c0392b')
note(ax, 0.3, -3.1, r'$n=\dfrac{360}{36}=10$,  $p:r=144:36=4:1$,  $10+4+1=15$', 13)
save(fig, ax, f'{D}/Q49_sol.png')

# Q72, Q73, Q74 - paths
path(f'{D}/Q72_sol.png', [(0, 0), (0, -5), (-7, -5), (-7, -7), (2, -7), (2, 0)], ['5 km', '7 km', '2 km', '9 km', '7 km'], back='2 km', sides=[1, -1, -1, -1, -1], soff=(-0.6, 0.2), eoff=(0.6, 0.2), boff=(0, 0.5, 'center'))
path(f'{D}/Q73_sol.png', [(0, 0), (0, 17), (16, 17), (16, -5), (-3, -5), (-3, 0)], ['17 km', '16 km', '22 km', '19 km', '5 km'], back='3 km', sides=[-1, 1, 1, -1, 1], soff=(1.3, 0.2), eoff=(-1.4, 0.2), boff=(0, 1.3, 'center'))
path(f'{D}/Q74_sol.png', [(0, 0), (0, 13), (-8, 13), (-8, -8), (5, -8), (5, 0)], ['13 km', '8 km', '21 km', '13 km', '8 km'], back='5 km', sides=[1, -1, -1, -1, -1], soff=(-1.1, 0.2), eoff=(1.1, 0.2), boff=(0, 1.2, 'center'))
