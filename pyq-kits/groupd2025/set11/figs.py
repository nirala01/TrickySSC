# Figures of Set 11 (redrawn): Q43 pie charts, Q45 parallel lines (questions); solution figures Q40 Q45 Q48 Q64 Q65.  python3 set11/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q43 - two pie charts. The printed class chart adds up to 90% only (20 + 25 + 30 + 15); "Others 10%" is added here. The answer does not change.
fig, axs = plt.subplots(1, 2, figsize=(8.4, 4.2))
for a, parts, t in ((axs[0], [('Class 7', 25), ('Class 8', 30), ('Class 9', 15), ('Others', 10), ('Class 6', 20)], 'Class-wise Distribution\nof Students (600)'), (axs[1], [('Girls', 40), ('Boys', 60)], 'Gender Distribution\nin Class 8 (180)')):
    w, _ = a.pie([v for _, v in parts], startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5}, colors=(['#9DC3E6', '#F4B183', '#FFD966', '#D9D9D9', '#A9D18E'] if len(parts) == 5 else ['#C9A0DC', '#8EA9DB']))
    for wd, (n, v) in zip(w, parts):
        q = math.radians((wd.theta1 + wd.theta2) / 2); a.text(0.66 * math.cos(q), 0.66 * math.sin(q), f'{n}\n{v}%', ha='center', va='center', fontsize=11)
    a.set_title(t, fontsize=12, fontweight='bold'); a.set_aspect('equal')
fig.savefig(f'{D}/Q43_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q45 - parallel lines A and B with transversal t
def lines(out, sol):
    fig, ax = new(5.2, 4)
    k = 1 / math.tan(math.radians(65))
    def arr(p, q): ax.add_patch(FancyArrowPatch(p, q, arrowstyle='<|-|>', mutation_scale=14, lw=1.8, color='black', shrinkA=0, shrinkB=0))
    arr((-2.6, 1.6), (3.2, 1.6)); arr((-2.6, 0), (3.2, 0)); arr((-1.3 * k, -1.3), (2.9 * k, 2.9))
    note(ax, 3.5, 1.6, 'A', 14); note(ax, 3.5, 0, 'B', 14); note(ax, 2.9 * k + 0.25, 2.85, 't', 14)
    ax.add_patch(Wedge((1.6 * k, 1.6), 0.42, 0, 65, fc=FILL, ec=BLUE)); note(ax, 1.6 * k + 0.8, 1.95, '65°', 13)
    ax.add_patch(Wedge((0, 0), 0.38, 65, 180, fc='#fbe3d6', ec='#c0392b')); note(ax, -0.55, 0.5, 'x' if not sol else 'x = 115°', 13) if not sol else note(ax, -1.05, 0.55, 'x = 115°', 13, '#c0392b')
    if sol: ax.add_patch(Wedge((0, 0), 0.5, 0, 65, fc=FILL, ec=BLUE)); note(ax, 0.85, 0.35, '65°', 13, BLUE); note(ax, 0.4, -1.75, 'x = 180° − 65° = 115°', 13)
    save(fig, ax, out)
lines(f'{D}/Q45_stem.png', False); lines(f'{D}/Q45_sol.png', True)

# Q40 - cylinder r 5, h 8
fig, ax = new(4.4, 4.2)
cylinder(ax, 0, 0, 1.25, 2, '5 cm', '8 cm')
note(ax, 1.2, -0.9, r'$2\pi r(r+h)=408.2\Rightarrow h=8$ cm', 12); note(ax, 1.2, -1.4, r'$V=3.14\times25\times8=628$ cm$^3$', 12)
save(fig, ax, f'{D}/Q40_sol.png')

# Q48 - sphere r 10.5
fig, ax = new(4.4, 4.6)
sphere(ax, 0, 0, 2.2, '10.5 cm')
note(ax, 0, -2.75, r'$4\pi r=132\Rightarrow r=10.5$ cm', 12); note(ax, 0, -3.4, r'$V=\frac{4}{3}\times\frac{22}{7}\times(10.5)^3=4851$ cm$^3$', 12)
save(fig, ax, f'{D}/Q48_sol.png')

# Q64, Q65 - paths
path(f'{D}/Q64_sol.png', [(0, 0), (0, -26), (-31, -26), (-31, 16), (-6, 16), (-6, 5), (8, 5), (8, 0)], ['26 km', '31 km', '42 km', '25 km', '11 km', '14 km', '5 km'], back='8 km', sides=[1, -1, 1, 1, -1, 1, 1], soff=(-2.5, 0), eoff=(3, -1), boff=(0, -2.2, 'center'))
path(f'{D}/Q65_sol.png', [(0, 0), (0, 12), (-8, 12), (-8, -2), (5, -2), (5, 0)], ['12 km', '8 km', '14 km', '13 km', '2 km'], back='5 km', sides=[-1, -1, 1, -1, -1], soff=(-1, -0.3), eoff=(0, 0.9), boff=(-0.2, 0.7, 'center'))
