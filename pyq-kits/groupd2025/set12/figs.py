# Figures of Set 12 (redrawn): Q47 line graph (question); solution figures Q39 Q41 Q49 Q66.  python3 set12/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q47 - line graph
A, B, M = [200, 250, 270, 260, 300, 320], [230, 280, 210, 280, 290, 350], ['January', 'February', 'March', 'April', 'May', 'June']
fig, ax = plt.subplots(figsize=(7.4, 4.2))
ax.plot(M, A, color='#156082', lw=2.4, marker='o', ms=5, label='Product A'); ax.plot(M, B, color='#E97132', lw=2.4, marker='s', ms=5, label='Product B')
for i, (a, b) in enumerate(zip(A, B)):
    for v, o, c in ((a, b, '#156082'), (b, a, '#C4501B')): ax.annotate(str(v), (i, v), textcoords='offset points', xytext=(0, 10 if v > o else -17), ha='center', fontsize=10.5, color=c)
ax.set_ylim(0, 400); ax.set_yticks(range(0, 401, 50)); ax.grid(axis='y', color='#ccc', lw=0.7); ax.set_axisbelow(True); ax.set_ylabel('Units'); ax.set_title('Monthly Sales of two Products (Product A and Product B)', fontsize=12, fontweight='bold')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False)
fig.savefig(f'{D}/Q47_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q39 - cylinder and cone
fig, ax = new(5.8, 4.2)
cylinder(ax, 0, 0, 0.9, 2.7, '5 cm', '15 cm'); arrow(ax, 2.2, 1.2, 3.3, 1.2, '60%'); cone(ax, 5.0, 1.44, 2.28, '8 cm', '15 cm')
note(ax, 2.8, -0.95, r'$\pi\times8\times l=0.6\times2\pi\times5\,(5+15)=120\pi\Rightarrow l=15$ cm', 12)
save(fig, ax, f'{D}/Q39_sol.png')

# Q41 - trapezium
fig, ax = new(4.6, 4.8)
ax.add_patch(Polygon([(0, 0), (1.55, 0), (1.5, 3.7), (0.05, 3.7)], fc=FILL, ec='black', lw=1.4)); ax.plot([0.75, 0.75], [0, 3.7], color=BLUE, lw=1.2, ls='--'); ax.add_patch(Rectangle((0.75, 0), 0.14, 0.14, fc='none', ec=BLUE, lw=1))
note(ax, 0.78, 3.93, '29 cm', 12, BLUE); note(ax, 0.78, -0.23, '31 cm', 12, BLUE); note(ax, 1.15, 1.85, '74 cm', 11, BLUE)
note(ax, 0.78, -0.8, r'$\frac{1}{2}\,(29+31)\times x=2220\Rightarrow x=74$', 12)
save(fig, ax, f'{D}/Q41_sol.png')

# Q49 - tank, inside and outside
fig, ax = new(6, 4.4)
for x, t, s in ((0, 'Inside: 1078 m$^2$', False), (4.6, 'Outside: 1034 m$^2$', True)):
    cylinder(ax, x, 0, 1, 3, '7 m', '21 m')
    if s: ax.add_patch(Rectangle((x, 2.72), 2, 0.28, fc='white', ec='#c0392b', lw=1, hatch='///')); note(ax, x + 2.95, 2.8, '1 m strip\nnot painted', 10, '#c0392b'); note(ax, x + 1, 1.3, '20 m\npainted', 11)
    note(ax, x + 1, -0.65, t, 12)
note(ax, 3.2, -1.25, '1078 × ₹5 + 1034 × ₹7 = ₹12,628', 13)
save(fig, ax, f'{D}/Q49_sol.png')

# Q66 - path
path(f'{D}/Q66_sol.png', [(0, 0), (0, -19), (13, -19), (13, 5), (-9, 5), (-9, 0)], ['19 km', '13 km', '24 km', '22 km', '5 km'], back='9 km', sides=[1, -1, -1, -1, -1], soff=(1.6, 0.3), eoff=(-1.4, -1), boff=(0, -1.2, 'center'))
