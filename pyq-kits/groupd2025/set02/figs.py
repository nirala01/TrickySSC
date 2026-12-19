# Figures of Set 02 (redrawn): Q50 bar graph (question) and solution figures Q30 Q31 Q32 Q45 Q53.  python3 set02/figs.py
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from solfig import *
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(D, exist_ok=True)

hbar(f'{D}/Q50_stem.png', ['2018', '2019', '2020', '2021', '2022', '2023'], [48, 40, 32, 25, 16, 40], 'Sales of cellular phones over the years')

# Q30 - equal chords AB = AC = 7 in a circle of radius 5
fig, ax = new(4.8, 4.8)
R = 2.0; k = R / 5; h = 4.9 * k; bm = math.sqrt(24.99) * k
ax.add_patch(Circle((0, 0), R, fc='none', ec='black', lw=1.3))
A, B, C, O, Mp = (0, R), (-bm, R - h), (bm, R - h), (0, 0), (0, R - h)
ax.plot(*zip(A, B), 'k', lw=1.3); ax.plot(*zip(A, C), 'k', lw=1.3); ax.plot(*zip(B, C), color='#c0392b', lw=1.6)
ax.plot([0, 0], [R, -R], color=BLUE, lw=1, ls='--')
for p, t, o in ((A, 'A', (0, 0.18)), (B, 'B', (-0.2, 0)), (C, 'C', (0.2, 0)), (O, 'O', (0.15, -0.1)), (Mp, 'M', (0.15, 0.13))):
    ax.plot(*p, 'o', color='black', ms=3); note(ax, p[0] + o[0], p[1] + o[1], t, 12)
note(ax, -0.55, R - h / 2 + 0.1, '7', 11); note(ax, 0.55, R - h / 2 + 0.1, '7', 11); note(ax, 0.32, -0.75, 'R = 5', 11, BLUE)
note(ax, 0, -R - 0.35, r'$AB^2 = 2R\cdot AM \Rightarrow AM=4.9,\ BC = 2\sqrt{49-24.01} = 9.998$', 11)
save(fig, ax, f'{D}/Q30_sol.png')

# Q31 - cone with l = 2r
fig, ax = new(4.2, 4); cone(ax, 0, 1.2, 2.1, 'r', 'l = 2r')
note(ax, 0, -0.75, r'$\pi r l=\frac{2}{3}\pi r(l+r)\Rightarrow l=2r$', 12); save(fig, ax, f'{D}/Q31_sol.png')

# Q32 - cone r 17, l 25
fig, ax = new(4.2, 4); cone(ax, 0, 1.36, 2.0, 'r = 17 cm', 'l = 25 cm')
note(ax, 0, -0.75, r'TSA $=\pi r(l+r)=\frac{22}{7}\times17\times42=2244$ cm$^2$', 11); save(fig, ax, f'{D}/Q32_sol.png')

# Q45 - lighthouse, angles of depression 30 and 60
fig, ax = new(6, 3.6)
tower(ax, 150, 86.6, 259.8, 0.016, r'60°', r'30°', 'h = 150 m', r'$100\sqrt{3} = 170$ m')
note(ax, 2.5, 3.0, r'$d_1=\frac{150}{\sqrt{3}},\ d_2=150\sqrt{3}$', 11)
save(fig, ax, f'{D}/Q45_sol.png')

# Q53 - Ajay's route: N 10, W 30, N 20, W 10
path(f'{D}/Q53_sol.png', [(0, 0), (0, 10), (-30, 10), (-30, 30), (-40, 30)], ['10 m', '30 m', '20 m', '10 m'],
     start='Start', end='Faces West', sides=[-1, 1, -1, 1], soff=(3, -4), eoff=(-2, 5))
