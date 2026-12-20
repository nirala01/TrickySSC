# Figures of Set 07 (redrawn): Q46 line graph and Q48 parallel lines (questions); solution figures Q31 Q45 Q48 Q63.  python3 set07/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

# Q46 - line graph of tourists (values as printed)
fig, ax = plt.subplots(figsize=(7.2, 4))
m = ['January', 'February', 'March', 'April', 'May']; A = [340, 300, 200, 250, 200]; B = [140, 220, 160, 300, 280]
ax.plot(m, A, color='#4f81bd', marker='D', lw=2, label='City A'); ax.plot(m, B, color='#c0504d', marker='s', lw=2, label='City B')
for i, (a, b) in enumerate(zip(A, B)):
    ua, ub = a >= b, b > a
    for v, up, c in ((a, ua, '#1f4e9c'), (b, ub, '#9c2b28')): ax.annotate(str(v), (i, v), (0, 9 if up else -18), textcoords='offset points', ha='center', fontsize=10.5, color=c)
ax.set_ylim(0, 400); ax.set_yticks(range(0, 401, 50)); ax.grid(axis='y', color='#999', lw=0.6); ax.set_axisbelow(True)
ax.set_ylabel('Number of tourists (in hundreds)', fontsize=10)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='center left', bbox_to_anchor=(1.01, 0.5), frameon=False)
fig.savefig(f'{D}/Q46_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q48 - two pairs of parallel lines; the angle between the right part of l4 and the lower part of l2 is bisected
a3, a1 = 5, 59          # slopes in degrees
u = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
def seg(ax, p, t, k0, k1):
    d = u(t); ax.add_patch(FancyArrowPatch((p[0] + k0 * d[0], p[1] + k0 * d[1]), (p[0] + k1 * d[0], p[1] + k1 * d[1]), arrowstyle='<|-|>', mutation_scale=13, lw=1.4, color='black', shrinkA=0, shrinkB=0))
    return p[0] + k1 * d[0], p[1] + k1 * d[1]
def q48(out, sol):
    fig, ax = new(6.2, 4)
    P = (1.8, 2.6); Q = (P[0] + 3.4 * u(a3)[0], P[1] + 3.4 * u(a3)[1]); R = (Q[0] - 1.7 * u(a1)[0], Q[1] - 1.7 * u(a1)[1])
    e = seg(ax, P, a1, -2.4, 1.2); ax.text(e[0] + 0.1, e[1], r'$l_1$', fontsize=13)
    e = seg(ax, Q, a1, -2.9, 1.0); ax.text(e[0] + 0.1, e[1], r'$l_2$', fontsize=13)
    e = seg(ax, P, a3, -1.6, 4.5); ax.text(e[0] + 0.05, e[1] + 0.1, r'$l_3$', fontsize=13)
    e = seg(ax, R, a3, -4.1, 2.0); ax.text(e[0] + 0.05, e[1] + 0.1, r'$l_4$', fontsize=13)
    mid = (a3 + (a1 - 180)) / 2; seg(ax, R, mid, -0.9, 0.95)
    for p in (P, Q, R): ax.plot(*p, 'ko', ms=5)
    ax.add_patch(Arc(P, 0.9, 0.9, theta1=180 + a3, theta2=180 + a1, lw=1.3)); v = u((360 + a3 + a1) / 2); ax.text(P[0] + 0.68 * v[0], P[1] + 0.68 * v[1], 'x°', fontsize=12, ha='center', va='center')
    for lo, hi, r in ((a1 - 180, mid, 0.55), (mid, a3, 0.65)):
        ax.add_patch(Arc(R, 2 * r, 2 * r, theta1=lo, theta2=hi, lw=1.3)); v = u((lo + hi) / 2); ax.text(R[0] + (r + 0.25) * v[0], R[1] + (r + 0.25) * v[1], 'Y°', fontsize=12, ha='center', va='center')
    if sol:
        ax.add_patch(Wedge(R, 0.5, 180 + a3, 180 + a1, fc='#ffd966', ec='black')); v = u((360 + a3 + a1) / 2); ax.text(R[0] + 0.75 * v[0], R[1] + 0.75 * v[1], 'x°', fontsize=12, ha='center', va='center', color='#c0392b')
        note(ax, 2.9, -0.75, r'On line $l_4$:  $x^\circ+Y^\circ+Y^\circ=180^\circ\ \Rightarrow\ 2Y^\circ+x^\circ=180^\circ$', 12)
    ax.set_xlim(-0.3, 7); ax.set_ylim(-1.1 if sol else -0.4, 4.2)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)
q48(f'{D}/Q48_stem.png', False); q48(f'{D}/Q48_sol.png', True)

# Q31 - cylinder with a conical cavity
fig, ax = new(4.6, 4.6)
cylinder(ax, 0, 0, 0.95, 2.4, '7 cm', '12 cm')
ax.add_patch(Polygon([(0, 2.4), (1.9, 2.4), (0.95, 0.8)], fc='#f3c98b', ec='black', lw=1.2, ls='--'))
ax.add_patch(Ellipse((0.95, 2.4), 1.9, 0.53, fc='#f7dcae', ec='black', lw=1.3)); ax.plot([0.95, 1.9], [2.4, 2.4], color=BLUE, lw=1.3); ax.plot([0.95, 0.95], [0.8, 2.4], color=BLUE, lw=1.1, ls='--'); note(ax, 0.62, 1.95, '8 cm', 10, BLUE)
note(ax, 0.75, -0.75, r'$\pi r^2\left(12-\frac{8}{3}\right)=154\times\frac{28}{3}=1437.33$ cm$^3$', 12)
save(fig, ax, f'{D}/Q31_sol.png')

# Q45 - triangle, base h/4
fig, ax = new(4, 4.6)
h = 3.6; b = h / 4
ax.add_patch(Polygon([(0, 0), (b, 0), (0.35, h)], fc=FILL, ec='black', lw=1.4)); ax.plot([0.35, 0.35], [0, h], color=BLUE, lw=1.2, ls='--')
note(ax, b / 2, -0.25, 'base = h/4', 11, BLUE); dim(ax, -0.35, 0, -0.35, h, 'h', off=(-0.25, 0))
note(ax, 0.3, -0.85, r'$\frac{1}{2}\times\frac{h}{4}\times h=169\Rightarrow h=26\sqrt{2}$ cm', 12)
save(fig, ax, f'{D}/Q45_sol.png')

path(f'{D}/Q63_sol.png', [(0, 0), (0, -36), (-45, -36), (-45, 5), (11, 5), (11, 0)], ['36 km', '45 km', '41 km', '56 km', '5 km'], start='A', end='P', back='11 km (go West)',
     sides=[1, -1, 1, 1, 1], soff=(-4, 1), eoff=(4, -1), boff=(8, -5, 'center'))
