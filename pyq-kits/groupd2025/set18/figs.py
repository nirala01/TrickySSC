# Figures of Set 18 (redrawn): Q46 bar graph (question); solution figures Q29 Q36 Q41 Q49 Q62.  python3 set18/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q46 - grouped bar graph
F = ['Family A', 'Family B', 'Family C', 'Family D', 'Family E']
V = {'January': [120, 150, 150, 140, 110], 'February': [130, 160, 140, 155, 100], 'March': [145, 170, 130, 160, 125]}
fig, ax = plt.subplots(figsize=(7.6, 4.2))
for k, ((m, v), c) in enumerate(zip(V.items(), ('#31849b', '#3a8a3f', '#b343a4'))):
    for r, n in zip(ax.bar([i + (k - 1) * 0.26 for i in range(5)], v, 0.23, color=c, label=m), v): ax.text(r.get_x() + r.get_width() / 2, n + 2, str(n), ha='center', fontsize=9.5)
ax.set_xticks(range(5)); ax.set_xticklabels(F); ax.set_ylim(0, 190); ax.set_yticks(range(0, 181, 20)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True)
ax.set_title('Electricity Consumption (in kWh)', fontsize=13, fontweight='bold', pad=28); ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q29 - circles touching internally
fig, ax = new(4.8, 4.8)
ax.add_patch(Circle((0, 0), 5, fc='#f5f9ff', ec='black', lw=1.5)); ax.add_patch(Circle((3, 0), 2, fc='#dbe7f7', ec=BLUE, lw=1.5)); ax.plot([5, 5], [-5.4, 5.4], color='#c0392b', lw=1.8)
ax.plot([0, 5], [0, 0], 'k--', lw=1); ax.plot([0, 3], [0, 0], 'ko', ms=4)
note(ax, 0, -0.7, '$C_2$', 13); note(ax, 3, -0.7, '$C_1$', 13); note(ax, 1.4, 0.55, '$r_2-r_1$', 12, BLUE); note(ax, 0, -6.2, 'Internal touch: only 1 common tangent', 12)
save(fig, ax, f'{D}/Q29_sol.png')

# Q36 - sphere into cones
fig, ax = new(7, 3.8)
sphere(ax, 0, 1.6, 1.7, '6 cm'); arrow(ax, 2.1, 1.4, 3.2, 1.4)
cone(ax, 5.2, 1.5, 2, '3 cm', '', '4 cm'); cone(ax, 9, 1.5, 2, '3 cm', '', '4 cm'); note(ax, 11.4, 0.6, '. . .', 18)
note(ax, 5, -1.1, r'$288\pi\div12\pi=24$ cones', 14)
save(fig, ax, f'{D}/Q36_sol.png')

# Q41 - cylinder r 18, h 30
fig, ax = new(4.6, 4.6)
cylinder(ax, 0, 0, 1.3, 2.2, 'r = 18', 'h = 30')
note(ax, 1.2, -0.85, r'$\frac{h}{r+h}=\frac{5}{8}$,  $r+h=48$', 12); note(ax, 1.2, -1.45, r'TSA $-$ CSA $=2\pi r^2=2034.72$ cm$^2$', 12)
save(fig, ax, f'{D}/Q41_sol.png')

# Q49 - cliff and two ships
fig, ax = new(7, 3.8)
h = 2.49; a, b = h * math.sqrt(3), h / math.sqrt(3)
ax.plot([-a - 0.6, b + 0.8], [0, 0], color=BLUE, lw=1.4); ax.plot([0, 0], [0, h], 'k', lw=2.4); ax.plot([-a, 0, b], [0, h, 0], color='#c0392b', lw=1.4); ax.plot([-1.6, 1.4], [h, h], 'k--', lw=0.9)
note(ax, -a + 0.95, 0.22, '30°', 12); note(ax, b - 0.42, 0.22, '60°', 12); note(ax, -0.5, 1.0, '249 m', 11, BLUE)
note(ax, -a / 2, -0.35, r'$249\sqrt{3}$', 12); note(ax, b / 2, -0.35, r'$83\sqrt{3}$', 12); ax.plot([-a, b], [0, 0], 'o', color=BLUE)
note(ax, -1.2, -0.95, r'$249\sqrt{3}+83\sqrt{3}=332\sqrt{3}$ m', 13)
save(fig, ax, f'{D}/Q49_sol.png')

# Q62 - path
path(f'{D}/Q62_sol.png', [(0, 0), (-26, 0), (-26, 15), (6, 15), (6, -6), (0, -6)], ['26 km', '15 km', '32 km', '21 km', '6 km'], back='6 km', sides=[1, 1, 1, 1, 1], soff=(1.5, 2), eoff=(-2, -1), boff=(-1, 0.5, 'right'))
