# Figures of set01 (9 Dec 2025 Shift 1): everything is redrawn, no pictures of the PDF are needed.  python3 set01/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
D = os.path.join(H, 'fig'); s3 = 3 ** .5; s2 = 2 ** .5; os.makedirs(D, exist_ok=True); F = lambda n: f'{D}/Q{n}.png'
# Q18: figure under a horizontal mirror; the options are flips of the same drawing (fh = left-right, fv = top-bottom)
def q18(ax, x, y, k=1, fh=1, fv=1, a=0):
    P = lambda *p: [(x + k * fh * u, y + k * fv * v) for u, v in p]
    L(ax, *P((-.77, 0), (.77, 0), (1.22, -1.5), (0, -2.4), (-1.22, -1.5), (-.77, 0)), lw=2); L(ax, *P((0, 0), (-1.37, -2.7), (1.37, -2.7), (0, 0), (0, -2.7)), lw=2)
    for s in (-1, 1): L(ax, *P((0, 0), (1.03 * s, -.87)), lw=2)
    for u, v, t in ((-.93, -1.2, 'r'), (-.33, -1.5, 'b'), (.36, -1.5, 'm'), (.93, -1.13, 'p'), (-.72, -2.4, 'g'), (.66, -2.38, 'd')):
        (px, py), = P((u, v))
        if t == 'g' and a: glyph(ax, px, py, 'a', .5 * k, weight='normal')
        else: glyph(ax, px, py, t, .5 * k, fh, fv, weight='normal')
fig, ax = new(3.4, 2.6); L(ax, (-3, .12), (3, .12), lw=3); [L(ax, (-2.8 + .6 * i, .12), (-2.45 + .6 * i, .6), lw=2) for i in range(10)]; note(ax, -3.4, .15, 'M', 15); note(ax, 3.4, .15, 'N', 15); q18(ax, 0, 0); save(fig, ax, F('18_stem'))
for i, (h, v, a) in enumerate(((1, -1, 0), (-1, -1, 0), (-1, 1, 0), (1, -1, 1))): fig, ax = new(2.1, 2.1); q18(ax, 0, 0, 1, h, v, a); save(fig, ax, F(f'18_opt{i + 1}'))
# Q19: letters in shapes
SH = {'A': ng(0, 0, 4, 1), 'K': [(-.95, -.95), (.95, -.95), (0, .95)], 'E': ng(0, 0, 5, 1), 'U': star(0, 0, 4, 1.2, .38), 'I': ng(0, 0, 6, 1.1)}
def q19(ax, x, c): ax.add_patch(Polygon([(x + a, b) for a, b in SH[c]], fc='white', ec='black', lw=1.8)); note(ax, x, -.25 if c == 'K' else 0, c, 15)
fig, ax = new(6.6, 1.6); [q19(ax, 2.7 * i, c) for i, c in enumerate('AKEUI')]; save(fig, ax, F('19_stem'))
for i, c in enumerate('KIEU'): fig, ax = new(1.6, 1.6); q19(ax, 0, c); save(fig, ax, F(f'19_opt{i + 1}'))
# ---- solution figures
path(F('20_sol'), [(0, 0), (-13, 0), (-13, 7), (-22, 7), (-22, 3)], ['13 km', '7 km', '9 km', '4 km'], start='Start', end='Home', sides=[1, -1, -1, 1], soff=(-.5, 1.5), eoff=(-.6, -1.6), back=None)
fig, ax = new(4.6, 2.6); L(ax, (0, 0), (9, 0), (0, 3), (0, 0)); rmark(ax, 0, 0, .4); note(ax, 4.5, -.6, '9 km', 12, BLUE); note(ax, -1, 1.5, '3 km', 12, BLUE); note(ax, 5.4, 2.2, '√90 = 3√10 km', 12, RED); labels(ax, [(-.5, 3.4, 'Home'), (9.4, 0, 'Y')]); save(fig, ax, f'{D}/_t.png')
from PIL import Image
a, b = Image.open(F('20_sol')).convert('RGB'), Image.open(f'{D}/_t.png').convert('RGB'); c = Image.new('RGB', (max(a.width, b.width), a.height + b.height + 10), 'white'); c.paste(a, (0, 0)); c.paste(b, (0, a.height + 10)); c.save(F('20_sol')); os.remove(f'{D}/_t.png')
cuboid(F('104_sol'), 25, 20, 15, '25 cm', '20 cm', '15 cm', title='7500 cm³ = 7.5 L')
fig, ax = new(3.6, 3.4); [ax.add_patch(Rectangle((i, j), 1, 1, fc=FILL, ec='black', lw=1)) for i in range(5) for j in range(5)]; note(ax, 2.5, -.4, '30 cm = 5 pieces of 6 cm', 12, BLUE); note(ax, 2.5, 5.4, 'one face: 25 pieces', 12); save(fig, ax, F('105_sol'))
fig, ax = new(5.4, 3.2); cone(ax, 0, 1.4, 2.6, 'r', 'l = 2r', '√3 r'); hemi(ax, 4.2, 1.4, 'r', True); save(fig, ax, F('106_sol'))
fig, ax = new(3.6, 3.4); frustum(ax, 2, 4, .5); note(ax, 0, 2.45, '1', 15); note(ax, 0, 1.05, '7', 16); dim(ax, 2.4, 0, 2.4, 2, 'h/2', (.45, 0)); dim(ax, 2.4, 2, 2.4, 4, 'h/2', (.45, 0)); save(fig, ax, F('107_sol'))
fig, ax = new(4, 3.4); pyr(ax, 3, 2.6, '12 cm', '8 cm', '√28 cm'); note(ax, 3, .4, '6', 11, BLUE); save(fig, ax, F('109_sol'))
fig, ax = new(3.4, 3.4); P = ng(0, 0, 7, 2); poly(ax, P); [L(ax, P[i], P[j], lw=.8, col=BLUE) for i in range(7) for j in range(i + 2, 7) if (i, j) != (0, 6)]; note(ax, 0, -2.4, '7 sides, 14 diagonals', 12); save(fig, ax, F('110_sol'))
fig, ax = new(3, 3); circ(ax, (0, 0), 2, FILL); L(ax, (0, 0), (2, 0), col=BLUE); note(ax, 1, .25, '10 m', 12, BLUE); note(ax, 0, -1, '314 m²', 13); save(fig, ax, F('114_sol'))
fig, ax = new(3.2, 3.2); sector(ax, 0, 0, 2, 120, '10 cm', '120°', 'arc = 1/3 of the circle'); ax.add_patch(Arc((0, 0), 4, 4, theta1=0, theta2=120, color=RED, lw=3)); save(fig, ax, F('116_sol'))
def chord(out, r, half, lr, lh, ld):
    fig, ax = new(3.4, 3.4); circ(ax, (0, 0), r); d = -(r * r - half * half) ** .5; L(ax, (-half, d), (half, d)); L(ax, (0, 0), (0, d), col=RED); L(ax, (0, 0), (half, d), col=BLUE); rmark(ax, 0, d, .07 * r); ax.plot(0, 0, 'ko'); note(ax, half / 2 + .16 * r, d / 2 + .1 * r, lr, 12, BLUE); note(ax, half / 2, d - .13 * r, lh, 12, BLUE); note(ax, -.17 * r, d / 2, ld, 12, RED); note(ax, 0, .12 * r, 'O', 13); save(fig, ax, out)
chord(F('122_sol'), 10, 8, '10', '8', '6')
fig, ax = new(4.4, 2.6); poly(ax, [(0, 0), (6, 0), (4.4, 2.5), (1.4, 2.5)]); L(ax, (1.4, 0), (1.4, 2.5), col=RED, ls='--'); rmark(ax, 1.4, 0, .22); note(ax, 3, -.35, '24 cm', 13, BLUE); note(ax, 2.9, 2.85, '12 cm', 13, BLUE); note(ax, 2.15, 1.2, '10 cm', 12, RED); save(fig, ax, F('124_sol'))
fig, ax = new(3.6, 4); poly(ax, [(0, 0), (8, 0), (8, -6), (0, -6)]); q = (4, 4 * s3); poly(ax, [(0, 0), (8, 0), (12, q[1]), q], GOLD); L(ax, q, (4, 0), col=RED, ls='--'); note(ax, 5.2, 3, '4√3', 12, RED); note(ax, 1.7, .7, '60°', 11); note(ax, 4, -.7, '8 cm', 12, BLUE); note(ax, 7, -3, '6 cm', 12, BLUE); save(fig, ax, F('125_sol'))
fig, ax = new(4.2, 2.2); L(ax, (-2, 0), (4.4, 0)); L(ax, (0, 0), cp(160, 2.6)); angle(ax, (0, 0), .55, 0, 160, '160°', 1.8, col=BLUE); angle(ax, (0, 0), 1.3, 160, 180, '20°', 1.3); note(ax, 2.4, .35, 'side', 11); note(ax, 1.2, -.5, '360° ÷ 20° = 18 sides', 12); save(fig, ax, F('126_sol'))
fig, ax = new(4.8, 3)
for x, h, t, f in ((0, 2.4, '12 cm', FILL), (3.6, 3, '15 cm', GOLD)): b = [(x, 0), (x + 1.8, -.35), (x + 2.3, .5)]; T = [(u, v + h) for u, v in b]; poly(ax, [b[0], b[1], T[1], T[0]], f); poly(ax, [b[1], b[2], T[2], T[1]], f); poly(ax, T, '#eef4fc'); note(ax, x + .9, h / 2 - .2, t, 13)
note(ax, 2.8, -.9, 'same base 80 cm²', 12, BLUE); save(fig, ax, F('133_sol'))
compl(F('137_sol'), 60, '60° (2x)', '30°'); compl(F('138_sol'), 63.33, '63.33°', '26.67°'); compl(F('139_sol'), 67.5, '67.5° (3x)', '22.5°')
fig, ax = new(5.4, 3.2); cylinder(ax, 0, 0, 1, 2.4, 'r', 'h'); cylinder(ax, 4.2, 0, 1.1, 2.4, '1.1r', 'h'); note(ax, 1, -.7, '1', 13); note(ax, 5.3, -.7, '1.21', 13, RED); save(fig, ax, F('140_sol'))
fig, ax = new(5.4, 3.8); cylinder(ax, 0, 0, 1, 2, 'r', 'h'); cylinder(ax, 4.2, 0, .8, 3, '0.8r', '1.5h'); note(ax, 1, -.7, '1', 13); note(ax, 5, -.7, '0.96', 13, RED); save(fig, ax, F('141_sol'))
fig, ax = new(4, 3.8); prism3(ax, 3, '12 cm', '9 cm', '15 cm', '10 cm'); save(fig, ax, F('142_sol'))
for n, t, u in ((143, 'r = 3 cm', '3πr² = 84.85 cm²'), (144, 'r = 7 cm', '3πr² = 462 cm²'), (145, '7√2 cm', 'base = 308 cm²')): fig, ax = new(3.2, 2.4); hemi(ax, 0, 2, t); note(ax, 0, .85, u, 12); save(fig, ax, F(f'{n}_sol'))
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 2); ax.add_patch(Wedge((0, 0), 2, 0, 180, fc='#9cc3ea', ec='black', lw=1.3)); note(ax, 0, 1.05, '18π cm²', 13); angle(ax, (0, 0), .4, 0, 180); note(ax, 0, -.3, 'θ = π', 13, RED); note(ax, 1.2, -.25, '6 cm', 12, BLUE); save(fig, ax, F('146_sol'))
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 2); A, B = cp(225, 2), cp(315, 2); L(ax, A, B, lw=2); L(ax, A, (0, 0), B, col=BLUE); ax.plot(0, 0, 'ko'); L(ax, (-.17, -.17), (0, -.34), (.17, -.17), lw=1.1); note(ax, 0, -1.65, '24 cm', 12); note(ax, .95, -.6, 'r', 13, BLUE); note(ax, -.95, -.6, 'r', 13, BLUE); note(ax, 0, .3, 'O', 13); save(fig, ax, F('147_sol'))
fig, ax = new(5, 2.6); poly(ax, [(0, 0), (12, 0), (0, 5)], 'white'); poly(ax, [(0, 0), (2, 0), (2, 2), (0, 2)], GOLD); circ(ax, (2, 2), 2, col=BLUE); ax.plot(2, 2, 'o', color=RED, ms=4); note(ax, 1, 1, '4', 14); note(ax, 1, -.55, '2', 12, RED); note(ax, 6.5, -.6, '12', 13, BLUE); note(ax, -.6, 2.8, '5', 13, BLUE); note(ax, 7, 3, '13', 13, BLUE); save(fig, ax, F('148_sol'))
