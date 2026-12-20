# Figures of Set 35: Q46 bar graph (question, redrawn); solution figures Q26 Q29 Q35 Q49.  python3 set35/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q46 - grouped bars
fig, ax = plt.subplots(figsize=(8.4, 4.6))
for k, (n, v, c) in enumerate((('X', [12, 15, 18, 6, 9, 12], '#5b9bd5'), ('Y', [24, 18, 27, 33, 21, 15], '#ed7d31'), ('Z', [15, 21, 3, 6, 12, 18], '#a5a5a5'))):
    ax.bar([i + (k - 1) * 0.25 for i in range(6)], v, 0.22, color=c, label=n)
    for i, y in enumerate(v): ax.text(i + (k - 1) * 0.25, y + 0.5, str(y), ha='center', fontsize=9.5)
ax.set_xticks(range(6)); ax.set_xticklabels(list('ABCDEF')); ax.set_ylim(0, 37); ax.set_yticks(range(0, 37, 3)); ax.set_ylabel('Sales in lakhs'); ax.set_xlabel('Branches'); ax.set_title('Sales', fontsize=14); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=3, frameon=False); fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q26 - tower at 45°
fig, ax = new(4.8, 4.8); ax.add_patch(Polygon([(0, 0), (4, 0), (4, 4)], fc=FILL, ec='black', lw=1.4)); ax.plot([4, 4], [0, 4], 'k', lw=4); ax.plot([3.7, 3.7, 4], [0, 0.3, 0.3], 'k', lw=0.9); note(ax, 0.85, 0.3, '45°', 12, BLUE); note(ax, 2, -0.35, '20 m', 13); note(ax, 4.75, 2, 'h = 20 m', 13, '#c0392b'); note(ax, 2, -1.0, 'tan 45° = 1, so height = distance', 12.5); save(fig, ax, f'{D}/Q26_sol.png')
# Q29 - corresponding angles of 70°
fig, ax = new(6, 4.6); k = 1 / math.tan(math.radians(70))
for y in (0, 2): ax.plot([-2.4, 3.4], [y, y], 'k', lw=1.5)
ax.plot([-1.3 * k, 3.3 * k], [-1.3, 3.3], color=BLUE, lw=1.5)
for y, t in ((0, '(5x − 30)° = 70°'), (2, '(3x + 10)° = 70°')):
    ax.add_patch(Wedge((y * k, y), 0.5, 0, 70, fc='#f3c98b', ec='black', lw=1)); note(ax, y * k + 1.75, y + 0.3, t, 12)
note(ax, 0.5, -1.8, '3x + 10 = 5x − 30,  x = 20', 12.5); save(fig, ax, f'{D}/Q29_sol.png')
# Q35 - triangle 14, 21, 29
fig, ax = new(6.4, 4); a, b, c = 14, 21, 29; x = (a * a - b * b + c * c) / (2 * c); h = math.sqrt(a * a - x * x)
ax.add_patch(Polygon([(0, 0), (c, 0), (x, h)], fc=FILL, ec='black', lw=1.5)); note(ax, x / 2 - 1.9, h / 2 + 0.6, '14 cm', 12.5); note(ax, (x + c) / 2 + 1.9, h / 2 + 0.6, '21 cm', 12.5); note(ax, c / 2, -1.4, '29 cm', 12.5)
note(ax, c / 2, -3.8, 's = 32;  area = √(32 × 18 × 11 × 3) = 137.87 cm²', 12.5); save(fig, ax, f'{D}/Q35_sol.png')
# Q49 - cuboid 17 x 6 x 5
fig, ax = new(6.4, 3.8); w, hh, dx, dy = 5.1, 1.5, 1.2, 0.9
for p, c in (([(0, 0), (w, 0), (w, hh), (0, hh)], FILL), ([(0, hh), (w, hh), (w + dx, hh + dy), (dx, hh + dy)], '#eef4fc'), ([(w, 0), (w + dx, dy), (w + dx, hh + dy), (w, hh)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
dim(ax, 0, -0.25, w, -0.25, 'l', off=(0, -0.28), size=13); dim(ax, -0.25, 0, -0.25, hh, '5 cm', off=(-0.6, 0)); note(ax, w + dx / 2 + 0.3, dy / 2 - 0.2, 'b', 13, BLUE)
note(ax, 3, -1.15, 'Surface: 2(lb + 5 × 23) = 434, so lb = 102 cm²', 12.5); note(ax, 3, -1.65, 'Volume = 102 × 5 = 510 cm³', 12.5); save(fig, ax, f'{D}/Q49_sol.png')
