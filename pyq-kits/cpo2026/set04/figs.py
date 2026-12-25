# Figures of set04 (25 Nov 2026 Shift 2).  python3 set04/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from matplotlib.patches import RegularPolygon
from cutlib import pic
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None
if R:
    i = lambda n: f'{R}/i-{n}.jpg'
    pic(i('009-133'), (12, 56, 445, 178), f'{D}/Q20_stem.png', up=3, blur=1)
G = '#8a8a8a'
def box(ax, x, y, s=2): ax.add_patch(Rectangle((x, y), s, s, fc='white', ec='black', lw=1.6))
def dots(ax, pts, fc='black', r=.07):
    for p in pts: ax.add_patch(Circle(p, r, fc=fc, ec='black', lw=1.1, zorder=5))
# Q7
def shp(ax, x, k):
    t = [(x + .4, .5), (x + 1.6, .5), (x + 1, 1.55)]; q = [(x + .5, .5), (x + 1.5, .5), (x + 1.5, 1.5), (x + .5, 1.5)]; r = [(x + .3, .55), (x + 1.7, .55), (x + 1.7, 1.45), (x + .3, 1.45)]
    if k in ('t', 'T'): poly(ax, t, 'none')
    if k == 'T': dots(ax, t)
    if k in ('q', 'Q'): poly(ax, q, 'none')
    if k == 'Q': dots(ax, q)
    if k == 'R': poly(ax, r, 'none'); dots(ax, r, 'white')
    if k == 'H': poly(ax, [(x + .5, .4), (x + 1.5, .4), (x + 1.5, 1.3), (x + .5, 1.3)], 'none'); poly(ax, [(x + .75, 1.3), (x + 1.25, 1.3), (x + 1, 1.65)], 'none')
fig, ax = new(6, 1.5)
for x, k in ((0, 't'), (2, 'T'), (5, 'q'), (7, '?')):
    box(ax, x, 0); shp(ax, x, k)
note(ax, 4.5, 1, ': :', 20); note(ax, 8, 1, '?', 24); save(fig, ax, f'{D}/Q7_stem.png')
for n, k in enumerate('RQHT', 1): fig, ax = new(1.7, 1.7); box(ax, 0, 0); shp(ax, 0, k); save(fig, ax, f'{D}/Q7_opt{n}.png')
# Q9 Venn
def venn9(out, sol):
    fig, ax = new(4.2, 3.8)
    if sol:
        c = Circle((92, -232), 88, fc='#f3c98b', ec='none'); ax.add_patch(c); r = Rectangle((118, -326), 150, 118, transform=ax.transData); c.set_clip_path(r)
    circ(ax, (92, -232), 88, lw=1.8); ax.add_patch(Polygon([(153, -100), (50, -248), (260, -248)], fc='none', ec='black', lw=1.8)); ax.add_patch(Rectangle((118, -326), 148, 118, fc='none', ec='black', lw=1.8))
    for x, y, t in ((52, -195, 9), (128, -188, 21), (188, -186, 3), (145, -228, 15), (212, -228, 12), (142, -272, 18), (225, -290, 6)): note(ax, x, y, str(t), 15)
    save(fig, ax, out)
venn9(f'{D}/Q9_stem.png', 0); venn9(f'{D}/Q9_sol.png', 1)
# Q10 arrows: rows of (kind, x, y): d/D dot white/grey, arrows u/U up, v/V down, l/L left, r/R right (capital = grey)
def arr(ax, x, y, k):
    P = [(-.09, -.35), (.09, -.35), (.09, .05), (.2, .05), (0, .38), (-.2, .05), (-.09, .05)]; f = {'u': lambda a, b: (a, b), 'v': lambda a, b: (a, -b), 'r': lambda a, b: (b, a), 'l': lambda a, b: (-b, a)}[k.lower()]
    ax.add_patch(Polygon([(x + f(a, b)[0], y + f(a, b)[1]) for a, b in P], fc=G if k.isupper() else 'white', ec='black', lw=1.3))
def f10(out, items):
    fig, ax = new(2.2, 2); ax.add_patch(Rectangle((0, 0), 2.4, 2.1, fc='white', ec='black', lw=2))
    for k, x, y in items:
        if k in 'dD': ax.add_patch(Circle((x, y), .12, fc=G if k == 'D' else 'white', ec='black', lw=1.3))
        else: arr(ax, x, y, k)
    save(fig, ax, out)
f10(f'{D}/Q10_stem.png', [('D', .3, 1.75), ('U', .68, 1.5), ('u', 1.72, 1.5), ('D', 2.1, 1.75), ('d', .3, .35), ('v', .68, .6), ('V', 1.72, .6), ('D', 2.1, .35)])
f10(f'{D}/Q10_opt1.png', [('D', .55, 1.8), ('l', .7, 1.45), ('R', 1.7, 1.45), ('D', 1.9, 1.75), ('L', .7, .65), ('r', 1.7, .65), ('D', .55, .28), ('d', 1.88, .28)])
f10(f'{D}/Q10_opt2.png', [('D', .3, 1.75), ('u', .68, 1.5), ('U', 1.72, 1.5), ('D', 2.1, 1.75), ('D', .3, .35), ('V', .68, .6), ('v', 1.72, .6), ('d', 2.1, .35)])
f10(f'{D}/Q10_opt3.png', [('d', .3, 1.75), ('u', .68, 1.5), ('U', 1.72, 1.5), ('D', 2.1, 1.75), ('D', .3, .35), ('V', .68, .6), ('v', 1.72, .6), ('D', 2.1, .35)])
f10(f'{D}/Q10_opt4.png', [('D', .3, 1.75), ('U', .68, 1.5), ('u', 1.72, 1.5), ('d', 2.1, 1.75), ('D', .3, .35), ('v', .68, .6), ('V', 1.72, .6), ('D', 2.1, .35)])
# Q11: symbols on a 3 x 3 grid (col, row from below)
def sym(ax, x, y, k):
    if k == 'o': ax.add_patch(Circle((x, y), .2, fc=G, ec='black', lw=1.2))
    if k == 't': ax.add_patch(Polygon([(x - .28, y - .2), (x + .28, y - .2), (x, y + .24)], fc='white', ec='black', lw=1.4))
    if k == '*': ax.add_patch(Polygon([(x + (.28 if j % 2 == 0 else .14) * math.sin(j * math.pi / 6), y + (.28 if j % 2 == 0 else .14) * math.cos(j * math.pi / 6)) for j in range(12)], fc=G, ec='black', lw=1.1))
    if k == 'a': ax.add_patch(Polygon([(x - .2, y), (x, y + .28), (x + .2, y)], fc=G, ec='black', lw=1.1)); ax.plot([x, x], [y, y - .28], 'k', lw=2)
    if k in 'sS': ax.add_patch(Rectangle((x - .2, y - .2), .4, .4, fc=G if k == 'S' else 'white', ec='black', lw=1.4))
    if k == 'h': ax.add_patch(Rectangle((x - .26, y - .16), .52, .32, fc='white', ec='black', lw=1.4))
    if k == '=': ax.plot([x - .24, x + .24], [y + .08] * 2, 'k', lw=1.8); ax.plot([x - .24, x + .24], [y - .08] * 2, 'k', lw=1.8)
def pan(ax, x0, items):
    ax.add_patch(Rectangle((x0, 0), 2.4, 2.4, fc='white', ec='black', lw=1.6))
    for k, c, r in items: sym(ax, x0 + .45 + .75 * c, .42 + .75 * r, k)
fig, ax = new(7, 1.9)
for n, it in enumerate(([('t', 2, 1), ('o', 1, 0)], [('o', 2, 1), ('a', 1, 0), ('t', 2, 0)], [('a', 1, 1), ('*', 0, 0), ('o', 1, 0), ('t', 2, 0)], [])): pan(ax, 2.6 * n, it)
note(ax, 9, 1.2, '?', 26); save(fig, ax, f'{D}/Q11_stem.png')
for n, it in enumerate(([('=', 0, 1), ('*', 1, 1), ('t', 2, 1), ('h', 0, 0), ('a', 1, 0), ('o', 2, 0)], [('s', 1, 1), ('o', 2, 1), ('*', 1, 0), ('a', 2, 0)], [('t', 2, 2), ('S', 1, 1), ('o', 2, 1), ('=', 0, 0), ('*', 1, 0), ('a', 2, 0)], [('*', 1, 1), ('t', 2, 1), ('s', 0, 0), ('a', 1, 0), ('o', 2, 0)]), 1):
    fig, ax = new(1.8, 1.8); pan(ax, 0, it); save(fig, ax, f'{D}/Q11_opt{n}.png')
# Q25 paper folding redrawn: motif (circle upper right, hexagon lower left, square between) in a quarter; fx / fy = flipped left-right / up-down
def motif(ax, x, y, fx=0, fy=0):
    m = lambda a, b: (x + (1 - a if fx else a), y + (1 - b if fy else b))
    ax.add_patch(Polygon([m(.36, .3), m(.7, .3), m(.7, .68), m(.36, .68)], fc='none', ec='black', lw=1.3)); ax.add_patch(Circle(m(.68, .74), .17, fc='none', ec='black', lw=1.3))
    ax.add_patch(Polygon([m(.27 + .16 * math.cos(math.radians(60 * k)), .24 + .16 * math.sin(math.radians(60 * k))) for k in range(6)], fc='none', ec='black', lw=1.3))
fig, ax = new(6.4, 2.2)
for x0 in (0, 3, 6):
    ax.add_patch(Rectangle((x0, 0), 1 if x0 == 0 else 2, 2, fc='none', ec='black', lw=1.4, ls='--'))
    if x0 == 0: ax.add_patch(Rectangle((1, 0), 1, 2, fc='white', ec='black', lw=1.8))
    else: seg(ax, (x0 + 1, 0), (x0 + 1, 2), ls='--'); ax.add_patch(Rectangle((x0 + 1, 0), 1, 1, fc='white', ec='black', lw=1.8))
arrow(ax, .4, 1, 1.5, 1); arrow(ax, 4.5, 1.5, 4.5, .5); motif(ax, 7, 0); save(fig, ax, f'{D}/Q25_stem.png')
# flips of the quarters: upper left, upper right, lower left, lower right
for n, F in enumerate((((0, 0), (0, 0), (0, 0), (0, 0)), ((1, 0), (0, 0), (1, 0), (0, 0)), ((0, 1), (0, 1), (0, 0), (0, 0)), ((1, 1), (0, 1), (1, 0), (0, 0))), 1):
    fig, ax = new(2.4, 2.4); ax.add_patch(Rectangle((0, 0), 2, 2, fc='white', ec='black', lw=1.8)); seg(ax, (1, 0), (1, 2)); seg(ax, (0, 1), (2, 1))
    for (x, y), (a, b) in zip(((0, 1), (1, 1), (0, 0), (1, 0)), F): motif(ax, x, y, a, b)
    save(fig, ax, f'{D}/Q25_opt{n}.png')
# Q75 histogram
X = [f'{10 * k}–{10 * k + 10}' for k in range(10)]; V = [2, 5, 8, 12, 18, 20, 15, 10, 6, 4]; fig, ax = plt.subplots(figsize=(7, 3.9)); ax.bar(range(10), V, width=1, color='#9dc3e6', edgecolor='black')
for k, v in enumerate(V): ax.text(k, v + .4, str(v), ha='center', fontsize=11)
ax.set_xticks(range(10)); ax.set_xticklabels(X, fontsize=9.5); ax.set_ylim(0, 25); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True); ax.set_xlabel('Marks'); ax.set_ylabel('Number of students')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q75_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# ---- solution figures
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
fig, ax = new(3.6, 3.6); circ(ax, (0, 0), 1); A, B, C = cp(230), cp(310), cp(100); poly(ax, [(0, 0), A, B]); seg(ax, C, A, RED); seg(ax, C, B, RED)
labels(ax, [(A[0] - .1, A[1] - .1, 'A'), (B[0] + .1, B[1] - .1, 'B'), (0.05, .12, 'O'), (C[0], C[1] + .13, 'P')]); note(ax, -.12, .6, '40°', 11, RED); note(ax, 0, -.2, '80°', 11, BLUE); note(ax, .36, -.65, '50°', 11, BLUE); note(ax, -.36, -.65, '50°', 11, BLUE); save(fig, ax, f'{D}/Q53_sol.png')
fig, ax = new(4.4, 3.6); P, Q, S = (1, 4), (5, 4), (3, 1); poly(ax, [P, Q, S]); seg(ax, (3, 1), (3, 4), RED); m = 2 / 3; t = ((P[0] - S[0]) * 2 + (P[1] - S[1]) * 3) / 13; ft = (S[0] + 2 * t, S[1] + 3 * t); seg(ax, P, ft, RED); ax.plot(3, 8 / 3, 'o', color=BLUE)
labels(ax, [(.75, 4.25, 'P (1, 4)'), (5.2, 4.25, 'Q (5, 4)'), (3, .7, 'R (3, 1)')], 12); note(ax, 5.2, 2.5, 'H (3, 2.67)', 12, BLUE); ax.plot([3.1, 4.45], [2.66, 2.54], color=BLUE, lw=.8, ls=':'); save(fig, ax, f'{D}/Q54_sol.png')
fig, ax = new(4, 3.4); cone(ax, 0, 1.3, 2.2, '', 'l'); note(ax, .7, -.18, 'r = 10', 11, BLUE); note(ax, -1.75, 1.3, 'curved 200π', 11, RED); note(ax, 0, -.65, 'base 100π', 11, RED); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1); A, B, C = (-1, 0), (1, 0), cp(65); poly(ax, [A, B, C]); ax.plot(0, 0, 'ko', ms=4); labels(ax, [(-1.13, 0, 'A'), (1.13, 0, 'B'), (C[0] + .06, C[1] + .13, 'C'), (0, -.14, 'O')]); note(ax, C[0] - .03, C[1] - .27, '90°', 12, RED); save(fig, ax, f'{D}/Q62_sol.png')
fig, ax = new(5.6, 3); T = [(0, 0), (4, 0), (1.3, 2.6)]
for k, dx, ar, md in ((.75, 0, '9', '3'), (1, 3.9, '16', '4')):
    p = [(dx + x * k, y * k) for x, y in T]; poly(ax, p); mid = (dx + 2 * k, 0); seg(ax, p[2], mid, RED, 1.8); note(ax, (p[2][0] + mid[0]) / 2 + .22, 1.35 * k, md, 13, RED); note(ax, dx + 2 * k, -.4, 'area ' + ar, 12, BLUE)
save(fig, ax, f'{D}/Q63_sol.png')
fig, ax = new(5.4, 2.8); circ(ax, (0, 0), 7, FILL); a = math.degrees(math.acos(7 / 25)); T = cp(a, 7); seg(ax, (0, 0), (25, 0)); seg(ax, (0, 0), T, BLUE); seg(ax, T, (25, 0), RED, 1.8); labels(ax, [(-1.2, -1.2, 'O'), (26, -.6, 'P'), (T[0], T[1] + 1.4, 'T')]); note(ax, -.6, 3.6, 'r = 7', 12, BLUE); note(ax, 15.5, 4.6, '24', 13, RED); note(ax, 15, -1.2, '25', 13); save(fig, ax, f'{D}/Q64_sol.png')
fig, ax = new(3, 3); circ(ax, (0, 0), 1, FILL); seg(ax, (0, 0), (1, 0), BLUE); note(ax, .5, -.13, 'r = 4 cm', 11, BLUE); note(ax, 0, .4, '50.24 cm²', 12); save(fig, ax, f'{D}/Q65_sol.png')
fig, ax = new(6, 2.4)
def hemi(x, r): ax.add_patch(Wedge((x, 0), r, 180, 360, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((x, 0), 2 * r, .5 * r, fc='#eef4fc', ec='black', lw=1.2)); seg(ax, (x, 0), (x + r, 0), BLUE)
hemi(0, 3); note(ax, 1.5, .3, '6 cm', 11, BLUE); arrow(ax, 3.6, -1.2, 5.4, -1.2)
for k in range(3): hemi(6.9 + 2.4 * k, 1)
note(ax, 7.5, .5, '2 cm', 11, BLUE); note(ax, 9.3, -1.8, '27 pieces', 12, RED); save(fig, ax, f'{D}/Q66_sol.png')
cuboid(f'{D}/Q67_sol.png', 12, 7, 5, '12 cm', '7 cm', '5 cm')
fig, ax = new(3.2, 3); sphere(ax, 0, 0, 2, ''); seg(ax, (-2, 0), (2, 0), BLUE); note(ax, 1, -.25, 'r = 7 m', 11, BLUE); dim(ax, -2, -2.4, 2, -2.4, '14 m', off=(0, -.35)); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(4.4, 3.8); A, B, C, E, V = (0, 0), (3, 0), (4.4, 1.2), (1.4, 1.2), (2.2, 4); O = (2.2, .6); M = (3.7, .6); poly(ax, [A, B, C, E], '#eef4fc')
for p in (A, B, C): seg(ax, p, V)
seg(ax, E, V, ls='--'); seg(ax, V, O, BLUE, ls='--'); seg(ax, O, M, BLUE); seg(ax, V, M, RED); note(ax, -.1, 2.6, 'h = 20√3', 12, BLUE); ax.plot([.55, 2.15], [2.55, 2.0], color=BLUE, lw=.8, ls=':'); note(ax, 4.6, 2.9, 'l = 15√6', 12, RED); ax.plot([4, 2.95], [2.85, 2.35], color=RED, lw=.8, ls=':'); note(ax, 1.5, -.25, 'a = 10√6', 11); note(ax, 2.95, .42, 'a/2', 10, BLUE); save(fig, ax, f'{D}/Q74_sol.png')
