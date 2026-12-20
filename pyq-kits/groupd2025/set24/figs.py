# Figures of Set 24 (redrawn): Q47 parallel lines (question); solution figures Q39 Q47 Q53.  python3 set24/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q47 - AB || EF, ED || CB, angle BPD = 42
def q47(out, sol):
    fig, ax = new(5.6, 4.6); t = math.radians(42); u = (math.cos(t), math.sin(t)); h = 3.0
    E = (0, 0); P = (h / math.tan(t), h); Q = (2.9, 0); B = (Q[0] + P[0], h)
    def ray(a, b): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=15, lw=1.6, color='black', shrinkA=0, shrinkB=0))
    ray(E, (P[0] + 2.5 * u[0], P[1] + 2.5 * u[1])); ray(B, (-0.2, h)); ray(E, (6.6, 0)); ray(B, (Q[0] - 2.5 * u[0], -2.5 * u[1]))
    ax.add_patch(Wedge(P, 0.75, 0, 42, fc='none', ec='black', lw=1.3)); note(ax, P[0] + 1.35, P[1] + 0.42, '42°', 13)
    ax.add_patch(Wedge(Q, 0.45, 222, 360, fc='#f8d7b0' if sol else 'none', ec='#c0392b' if sol else 'black', lw=1.3))
    for n, x, y in (('E', -0.3, 0), ('P', P[0] - 0.35, h + 0.3), ('A', 0.1, h + 0.35), ('B', B[0] + 0.3, h), ('Q', Q[0] - 0.25, 0.35), ('F', 6.3, -0.4), ('D', P[0] + 2.5 * u[0] - 0.45, P[1] + 2.5 * u[1]), ('C', Q[0] - 2.5 * u[0] + 0.5, -2.5 * u[1])): note(ax, x, y, n, 15)
    if sol:
        ax.add_patch(Wedge(B, 0.75, 180, 222, fc='#9cc3ea', ec=BLUE)); note(ax, B[0] - 1.35, h - 0.45, '42°', 13, BLUE)
        ax.add_patch(Wedge(Q, 0.75, 0, 42, fc='#9cc3ea', ec=BLUE)); note(ax, Q[0] + 1.3, 0.42, '42°', 13, BLUE)
        note(ax, Q[0] + 0.75, -0.8, '138°', 14, '#c0392b'); note(ax, 3, -2.7, '∠CQF = 180° − 42° = 138°', 14)
    ax.plot([-0.6, 6.9], [-2.1, 5], alpha=0); save(fig, ax, out)
q47(f'{D}/Q47_stem.png', False); q47(f'{D}/Q47_sol.png', True)

# Q39 - cone into a sphere
fig, ax = new(6, 4.6)
cone(ax, 0, 0.9, 3.6, '', '', ''); ax.plot([0, 0], [0, 3.6], color=BLUE, lw=1, ls='--'); note(ax, -1.1, 2, '28 cm', 12, BLUE); note(ax, 0.45, -0.5, '7 cm', 12, BLUE); arrow(ax, 1.6, 1.6, 2.8, 1.6); sphere(ax, 4.4, 1.6, 0.9, 'R')
note(ax, 2.2, -1.1, r'$7^2\times28=4R^3$,  $R^3=343$,  R = 7 cm', 14)
save(fig, ax, f'{D}/Q39_sol.png')

# Q53 - towns
fig, ax = new(5.4, 4.2)
T = {'L': (0, 0), 'P': (5, 0), 'N': (5, 2.4), 'S': (2.4, 2.4), 'M': (2.4, -2)}
for a, b in (('P', 'L'), ('P', 'N'), ('N', 'S'), ('S', 'M'), ('M', 'L')): ax.plot([T[a][0], T[b][0]], [T[a][1], T[b][1]], color='#888', lw=1.1, ls=':' if a == 'M' else '-')
ax.add_patch(FancyArrowPatch(T['L'], T['S'], arrowstyle='-|>', mutation_scale=16, lw=1.8, color='#c0392b')); ax.text(0.95, 1.55, 'North-east', fontsize=12, color='#c0392b', ha='right')
for n, (x, y) in T.items(): ax.plot(x, y, 'o', color=BLUE, ms=8); note(ax, x + (-0.35 if n in 'LS' else 0.35), y + 0.3, n, 15, BLUE)
arrow(ax, 6.5, 1.7, 6.5, 2.6); note(ax, 6.5, 2.85, 'N', 12); ax.plot([-1.2, 7], [-2.4, 3.2], alpha=0)
save(fig, ax, f'{D}/Q53_sol.png')
