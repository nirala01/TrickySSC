# Figures of Set 14 (redrawn): Q49 two pie charts (question); solution figures Q31 Q41 Q47 Q63.  python3 set14/figs.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(D, exist_ok=True)

# Q49 - two pie charts
fig, axs = plt.subplots(1, 2, figsize=(8.4, 4.2))
for a, v, t in ((axs[0], [20, 28, 22, 30], 'Population in 2021'), (axs[1], [28, 22, 30, 20], 'Population in 2022')):
    w, _ = a.pie(v, startangle=90, counterclock=False, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5}, colors=['#9DC3E6', '#F4B183', '#A9D18E', '#C9A0DC'])
    for wd, n, x in zip(w, 'ABCD', v):
        q = math.radians((wd.theta1 + wd.theta2) / 2); a.text(0.62 * math.cos(q), 0.62 * math.sin(q), f'{n}\n{x}%', ha='center', va='center', fontsize=12)
    a.set_title(t, fontsize=13, fontweight='bold'); a.set_aspect('equal')
fig.savefig(f'{D}/Q49_stem.png', dpi=150, bbox_inches='tight', pad_inches=0.15, facecolor='white'); plt.close(fig)

# Q31 - cube 24 with a 9 x 9 groove along one face
fig, ax = new(5, 4.6)
a, d, g, x0 = 2.4, 1.0, 0.9, 0.75
f = [(0, 0), (a, 0), (a, a), (x0 + g, a), (x0 + g, a - g), (x0, a - g), (x0, a), (0, a)]
ax.add_patch(Polygon(f, fc=FILL, ec='black', lw=1.3)); sh = lambda p: (p[0] + d, p[1] + d)
for p, c in (([(a, 0), (a + d, d), (a + d, a + d), (a, a)], '#c7d9f1'), ([(0, a), (x0, a), sh((x0, a)), sh((0, a))], '#eef4fc'), ([(x0 + g, a), (a, a), sh((a, a)), sh((x0 + g, a))], '#eef4fc')):
    ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
ax.add_patch(Polygon([(x0, a - g), (x0 + g, a - g), (x0 + g, a), (x0, a)], fc='#f7d9c4', ec='black', lw=1.3))
ax.add_patch(Polygon([(x0, a), (x0 + g, a), (x0 + g + d, a + d), (x0 + d, a + d)], fc='#fbe9dc', ec='black', lw=1.3, ls='--'))
note(ax, x0 + g / 2, a - g / 2, '9 × 9', 11); note(ax, x0 + g / 2 + d / 2, a + d / 2, 'cavity', 10)
dim(ax, 0, -0.22, a, -0.22, '24 cm', off=(0, -0.25)); dim(ax, a + 0.2, -0.05, a + d + 0.2, d - 0.05, '24 cm', off=(0.5, -0.15))
note(ax, 1.6, -1.1, r'$24^3-9\times9\times24=13824-1944=11880$ cm$^3$', 12)
save(fig, ax, f'{D}/Q31_sol.png')

# Q41 - cuboid 45 x 25 x 10
fig, ax = new(6, 3.6)
w, h, d = 4.5, 1.0, 1.2
for p, c in (([(0, 0), (w, 0), (w, h), (0, h)], FILL), ([(0, h), (w, h), (w + d, h + d), (d, h + d)], '#eef4fc'), ([(w, 0), (w + d, d), (w + d, h + d), (w, h)], '#c7d9f1')): ax.add_patch(Polygon(p, fc=c, ec='black', lw=1.3))
dim(ax, 0, -0.22, w, -0.22, '9k = 45 cm', off=(0, -0.28)); dim(ax, -0.2, 0, -0.2, h, '2k = 10 cm', off=(-0.95, 0)); note(ax, w + d + 0.45, 0.35, '5k = 25 cm', 11, BLUE)
note(ax, 2.8, -1.15, r'$90k^3=11250\Rightarrow k=5$', 12); note(ax, 2.8, -1.7, r'$2(1125+250+450)=3650$ cm$^2$', 12)
save(fig, ax, f'{D}/Q41_sol.png')

# Q47 - similar triangles
fig, ax = new(6.4, 3.8)
for x, s, n, t in ((0, 0.7, 'ABC', '7'), (3.6, 0.9, 'PQR', '9')):
    P = [(x + 1.3 * s, 3 * s), (x, 0), (x + 3.6 * s, 0)]
    ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.5))
    for (px, py), c, o in zip(P, n, ((0, 0.22), (-0.2, -0.15), (0.2, -0.15))): note(ax, px + o[0], py + o[1], c, 14)
    note(ax, x + 0.65 * s - 0.25, 1.5 * s + 0.05, t, 13, BLUE)
note(ax, 3.4, -0.85, r'Areas $=7^2:9^2=49:81$', 13)
save(fig, ax, f'{D}/Q47_sol.png')

# Q63 - path
path(f'{D}/Q63_sol.png', [(0, 0), (0, 22), (11, 22), (11, -3), (-6, -3), (-6, 0)], ['22 km', '11 km', '25 km', '17 km', '3 km'], back='6 km', sides=[-1, 1, 1, 1, 1], soff=(1.8, 0.2), eoff=(-1.4, 1.3), boff=(0, 1.3, 'center'))
