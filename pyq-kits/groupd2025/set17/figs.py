# Figures of Set 17 (redrawn): Q50 two pie charts (question); solution figures Q31 Q32 Q48 Q62.  python3 set17/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q50 - two pie charts
N, C = ['Travel', 'Film/Music', 'Books', 'Clothes'], ['#5b9bd5', '#ed7d31', '#a5a5a5', '#ffc000']
fig, axs = plt.subplots(1, 2, figsize=(8.2, 4))
for ax, y, v in zip(axs, ('2020', '2025'), ([36, 21, 19, 24], [29, 33, 22, 16])):
    w, _ = ax.pie(v, colors=C, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1}); ax.set_title(y, fontsize=14)
    for wd, k in zip(w, v):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.62 * math.cos(a), 0.62 * math.sin(a), f'{k}%', ha='center', va='center', fontsize=12)
fig.legend(w, N, loc='lower center', ncol=4, frameon=False, fontsize=12)
fig.savefig(f'{D}/Q50_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q31 - chord 10, radius 13
fig, ax = new(4.6, 4.8)
ax.add_patch(Circle((0, 0), 13, fc='#f5f9ff', ec='black', lw=1.5)); ax.plot(0, 0, 'ko', ms=4)
ax.plot([-5, 5], [-12, -12], color='#c0392b', lw=1.8); ax.plot([0, 0], [0, -12], color=BLUE, lw=1.5); ax.plot([0, 5], [0, -12], color='black', lw=1.3); ax.add_patch(Rectangle((0, -12), 1, 1, fc='none', ec=BLUE))
note(ax, 0, 1.4, 'O', 14); note(ax, -1.7, -6, '12', 13, BLUE); note(ax, 4.2, -5.6, '13', 13); note(ax, -2.6, -11, '5', 12, '#c0392b')
note(ax, 0, -15.6, r'$d=\sqrt{13^2-5^2}=12$ cm', 13)
save(fig, ax, f'{D}/Q31_sol.png')

# Q32 - painted cuboid 15 x 12 x 9 small cubes
fig, ax = new(6, 4.2)
w, h, dx, dy = 5, 3, 1.9, 1.25
for p, c in (([(0, 0), (w, 0), (w, h), (0, h)], FILL), ([(0, h), (w, h), (w + dx, h + dy), (dx, h + dy)], '#eef4fc'), ([(w, 0), (w + dx, dy), (w + dx, h + dy), (w, h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='#c0392b', lw=2.2))
note(ax, w / 2, -0.4, '15 cubes: 13 without corners', 11, BLUE); note(ax, -1.25, h / 2, '9 cubes:\n7 without\ncorners', 11, BLUE); note(ax, w + dx + 0.75, 0.35, '12 cubes:\n10 without\ncorners', 11, BLUE)
note(ax, w / 2 + 0.6, -1.15, r'$4\times(13+10+7)=120$ cubes on the 12 edges', 13)
save(fig, ax, f'{D}/Q32_sol.png')

# Q48 - sector 72 degrees
fig, ax = new(4.4, 4.8)
sector(ax, 0, 0, 2, 72, '9 cm', '72°', r'$\frac{72}{360}\times\frac{22}{7}\times81=50.91$ cm$^2$')
save(fig, ax, f'{D}/Q48_sol.png')

# Q62 - path
path(f'{D}/Q62_sol.png', [(0, 0), (31, 0), (31, -39), (-20, -39), (-20, -35), (-8, -35), (-8, -20), (0, -20)], ['31 km', '39 km', '51 km', '4 km', '12 km', '15 km', '8 km'], back='20 km', sides=[1, 1, 1, 1, 1, -1, 1], soff=(-3, 2), eoff=(3, -2.5), boff=(2, 0, 'left'))
