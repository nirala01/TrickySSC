# Figures of Set 34: Q45 two pie charts (question, redrawn); solution figures Q42 Q48 Q50 Q74.  python3 set34/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q45 - two pie charts
fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.6))
for ax, t, v in zip(axs, ('School A', 'School B'), ([30, 26, 22, 22], [28, 27, 25, 20])):
    w, _ = ax.pie(v, colors=['#7fa8d9', '#e59a94', '#b9d48a', '#b7a3cf'], startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1.2})
    for wd, n, x in zip(w, ('Mathematics', 'Science', 'English', 'History'), v):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.6 * math.cos(a), 0.6 * math.sin(a), f'{n}\n{x}%', ha='center', va='center', fontsize=11)
    ax.set_title(t, fontsize=14, fontweight='bold')
fig.subplots_adjust(wspace=0.02); fig.savefig(f'{D}/Q45_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q42 - sphere cut into four equal pieces
fig, ax = new(7, 4.2); ax.add_patch(Circle((0, 0), 1.6, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((0, 0), 0.9, 3.2, fc='none', ec='#c0392b', lw=1.3, ls='--')); ax.add_patch(Ellipse((0, 0), 3.2, 0.9, fc='none', ec='#c0392b', lw=1.3, ls='--')); note(ax, 0, -2.0, 'two cuts through the centre', 11.5)
arrow(ax, 1.9, 0, 2.9, 0); c = (4.2, -0.1)
ax.add_patch(Wedge(c, 1.6, 0, 90, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse(c, 0.01, 0.01, fc='k')); note(ax, 5.0, 0.6, 'πr²', 13); note(ax, 4.9, -0.45, 'flat ½πr²', 11.5, BLUE); note(ax, 3.35, 0.75, 'flat ½πr²', 11.5, BLUE); note(ax, 4.6, -2.0, 'one piece = πr² + ½πr² + ½πr² = 2πr²', 11.5)
note(ax, 2.2, -2.8, '4 pieces = 8πr², twice the sphere (4πr²), so 8 litres', 12.5); save(fig, ax, f'{D}/Q42_sol.png')
# Q48 - sector: angle = (11/3)/7 rad = 30°
fig, ax = new(5, 5.2); ax.add_patch(Circle((0, 0), 2.2, fc='none', ec='#999', lw=1)); ax.add_patch(Wedge((0, 0), 2.2, 30, 60, fc='#9cc3ea', ec='black', lw=1.4)); note(ax, 1.25, 0.35, '7 cm', 12, BLUE); note(ax, 2.35, 1.85, 'arc = 11/3 cm', 12, '#c0392b')
note(ax, 0, -2.7, '2 × area = arc × radius', 12.5); note(ax, 0, -3.15, '= 11/3 × 7 = 77/3 cm²', 12.5); save(fig, ax, f'{D}/Q48_sol.png')
# Q50 - two cylinders of the same volume
fig, ax = new(6.6, 4.6); cylinder(ax, 0, 0, 0.9, 3.2, '3', '16'); cylinder(ax, 4.3, 0, 1.2, 1.8, '4', '9'); arrow(ax, 2.2, 1.2, 3.0, 1.2); note(ax, 3, -0.9, '3² × 16 = 4² × 9 = 144', 12.5); note(ax, 3, -1.4, 'Fall in height = 7/16 = 43.75%', 12.5); save(fig, ax, f'{D}/Q50_sol.png')
# Q74 - path with right turns
path(f'{D}/Q74_sol.png', [(0, 0), (0, 6), (5, 6), (5, -5), (-3, -5), (-3, 0)], ['6 km', '5 km', '11 km', '8 km', '5 km'], start='A', end='B', back='3 km east', sides=[1, 1, 1, -1, 1], soff=(0.8, 0), eoff=(-0.8, 0.3), boff=(0.35, -0.9, 'left'))
