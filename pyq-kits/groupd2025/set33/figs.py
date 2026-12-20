# Figures of Set 33: Q47 line graph (question, redrawn); solution figures Q29 Q35 Q46 Q49 Q50.  python3 set33/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q47 - line graph
M = ['Jan', 'Feb', 'Mar', 'Apr', 'May']; fig, ax = plt.subplots(figsize=(8.2, 4.6))
for n, v, c, m, o in (('City A', [320, 300, 250, 240, 200], '#c0475a', 'D', (12, 12, 12, -22, -22)), ('City B', [140, 220, 160, 280, 300], '#2fae5f', 's', (-22, 12, -22, 12, 12))):
    ax.plot(range(5), v, color=c, marker=m, lw=2, ms=7, label=n)
    for i, y in enumerate(v): ax.annotate(str(y), (i, y), textcoords='offset points', xytext=(0, o[i]), ha='center', fontsize=10.5, color=c)
ax.set_xticks(range(5)); ax.set_xticklabels(M); ax.set_ylim(0, 350); ax.set_yticks(range(0, 351, 50)); ax.set_ylabel('Number of tourists (in hundreds)'); ax.grid(axis='y', color='#bbb', lw=0.7); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False); fig.savefig(f'{D}/Q47_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
# Q29 - tower and building
fig, ax = new(5.6, 6); k = 1 / 12.5; d = 75 / math.sqrt(3) * k; H, h = 75 * k, 50 * k
ax.plot([-0.6, d + 1.4], [0, 0], 'k', lw=1.2); ax.add_patch(Rectangle((-0.45, 0), 0.45, H, fc='#e8e8e8', ec='black')); ax.add_patch(Rectangle((d, 0), 0.8, h, fc=FILL, ec='black'))
ax.plot([0, d], [H, 0], color='#c0392b', lw=1.2); ax.plot([0, d], [H, h], color=BLUE, lw=1.2); ax.plot([0, d + 0.9], [H, H], 'k--', lw=0.8); ax.plot([0, d], [h, h], color='#888', lw=0.8, ls=':')
note(ax, 1.35, H - 0.28, '30°', 11, BLUE); note(ax, 0.62, H - 1.75, '60°', 11, '#c0392b'); note(ax, -1.1, H / 2, '75 m', 12); note(ax, d + 1.4, h / 2, '50 m', 12); dim(ax, d + 0.25, h, d + 0.25, H, '25 m', off=(0.6, 0)); dim(ax, 0, -0.35, d, -0.35, '25√3 m', off=(0, -0.35))
note(ax, 1.7, -1.4, 'Pole = (75 + 50) ÷ 2 = 62.5 m', 12.5); save(fig, ax, f'{D}/Q29_sol.png')
# Q35 - 13-14-15 triangle
fig, ax = new(5.6, 5); ax.add_patch(Polygon([(0, 0), (14, 0), (5, 12)], fc=FILL, ec='black', lw=1.5)); ax.plot([5, 5], [0, 12], color=BLUE, lw=1.2, ls='--'); ax.plot([5, 5.7, 5.7], [0.7, 0.7, 0], 'k', lw=0.9)
note(ax, 1.3, 6.3, '13', 13); note(ax, 10.6, 6.3, '15', 13); note(ax, 6, 5, '12', 13, BLUE); note(ax, 2.5, -0.8, '5', 13); note(ax, 9.5, -0.8, '9', 13); note(ax, 7, -2.6, 'Area = ½ × 14 × 12 = 84 cm²', 12.5); save(fig, ax, f'{D}/Q35_sol.png')
# Q46 - tower between two points
fig, ax = new(6.6, 4); s = 0.12; h = 13.5 * math.sqrt(3) * s; L = 40.5 * s; R_ = 13.5 * s
ax.plot([-L, R_], [0, 0], 'k', lw=1.3); ax.plot([0, 0], [0, h], 'k', lw=3); ax.plot([-L, 0, R_], [0, h, 0], color=BLUE, lw=1.3); note(ax, -L + 0.95, 0.22, '30°', 11); note(ax, R_ - 0.42, 0.25, '60°', 11); note(ax, -0.3, h / 2 - 0.2, 'h', 13)
note(ax, -L / 2, -0.3, 'h√3 = 40.5 m', 11.5); note(ax, R_ / 2 + 0.1, -0.3, 'h/√3 = 13.5 m', 11.5); dim(ax, -L, -0.75, R_, -0.75, '54 m', off=(0, -0.28)); note(ax, -1.6, -1.6, '4h/√3 = 54,  h = 13.5√3 m', 12.5); save(fig, ax, f'{D}/Q46_sol.png')
# Q49 - sector: angle = 15π/(54π) × 180 = 50°
fig, ax = new(5, 5.4); ax.add_patch(Circle((0, 0), 2.2, fc='none', ec='#999', lw=1)); ax.add_patch(Wedge((0, 0), 2.2, 20, 70, fc='#9cc3ea', ec='black', lw=1.4)); note(ax, 1.25, 0.15, '54 cm', 11, BLUE); note(ax, 1.02, 1.02, '405π', 12); note(ax, 1.95, 1.95, 'arc = 15π cm', 12, '#c0392b')
note(ax, 0, -2.7, 'Area = ½ × arc × radius', 12.5); note(ax, 0, -3.15, '405π = 27 × arc,  arc = 15π cm', 12.5); save(fig, ax, f'{D}/Q49_sol.png')
# Q50 - wall
fig, ax = new(6.6, 4.8); w, hh, dx, dy = 5.4, 3.6, 0.6, 0.4
for p, c in (([(0, 0), (w, 0), (w, hh), (0, hh)], '#f0c9a8'), ([(0, hh), (w, hh), (w + dx, hh + dy), (dx, hh + dy)], '#f7dfcb'), ([(w, 0), (w + dx, dy), (w + dx, hh + dy), (w, hh)], '#dfb08a')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
for i in range(1, 9): ax.plot([0, w], [i * 0.4] * 2, color='#b98a66', lw=0.7)
for i in range(9):
    for j in range(1, 7):
        x = j * 0.9 - (0.45 if i % 2 else 0)
        if 0 < x < w: ax.plot([x, x], [i * 0.4, i * 0.4 + 0.4], color='#b98a66', lw=0.7)
dim(ax, 0, -0.3, w, -0.3, '600 cm', off=(0, -0.3)); dim(ax, -0.3, 0, -0.3, hh, '500 cm', off=(-0.6, 0)); note(ax, w + dx + 0.4, -0.05, '50 cm', 11, BLUE)
note(ax, 3, -1.3, '19/20 of the wall is brick: 1,42,50,000 cm³ ÷ 7600 = 1875 cm³', 12); note(ax, 3, -1.8, 'P × 12.5 × 7.5 = 1875,  P = 20', 12.5); save(fig, ax, f'{D}/Q50_sol.png')
