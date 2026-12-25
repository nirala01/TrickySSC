# Figures of set08 (27 Nov 2026 Shift 1): everything is redrawn, no pictures of the PDF are needed.  python3 set08/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
D = os.path.join(H, 'fig'); s3 = 3 ** .5
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
fig, ax = new(8, 2.3)
for k, cs in enumerate(([(-.6, 0, .45), (0, 0, .45), (.6, 0, .45)], [(-.42, .4, .36), (.42, .4, .36), (0, -.38, .36)], [(0, 0, .95), (-.42, 0, .36), (.42, 0, .36)], [(-.35, 0, .95), (-.35, 0, .45), (1.05, 0, .36)])):
    for x, y, r in cs: circ(ax, (3 * k + x, y), r, lw=1.7)
    note(ax, 3 * k, -1.3, f'({k + 1})', 14)
save(fig, ax, f'{D}/Q8_stem.png')
# Q9: two rows; every row = list of (x, y, shape, dark); c circle, d diamond, p pentagon, h hexagon
K = '#555555'
def sh(ax, x, y, t, dark):
    fc = K if dark else 'white'; ng = lambda n, r, a=0: Polygon([(x + r * math.sin(math.radians(a + 360 * k / n)), y + r * math.cos(math.radians(a + 360 * k / n))) for k in range(n)], fc=fc, ec='black', lw=1.4)
    ax.add_patch({'c': lambda: Circle((x, y), .1, fc=fc, ec='black', lw=1.4), 'd': lambda: Polygon([(x, y + .33), (x + .27, y), (x, y - .33), (x - .27, y)], fc=fc, ec='black', lw=1.4), 'p': lambda: ng(5, .16), 'h': lambda: ng(6, .16)}[t]())
def im9(ax, X, Y, up, lo):
    ax.add_patch(Rectangle((X, Y), 2.4, 2, fc='white', ec='black', lw=1.8))
    for r, S in ((1.0, up), (.05, lo)):
        for j, s in enumerate(S): t, dk = s[0], s[1] == '1'; sh(ax, X + (.26, .66, 1.02, 1.38, 1.74, 2.14)[j], Y + r + (.5 if t == 'd' else .22), t, dk)
U, L = ['c0', 'd1', 'p1', 'p1', 'd0', 'c1'], ['h1', 'd0', 'c0', 'c1', 'd1', 'h0']
fig, ax = new(8.6, 4.4); ax.text(0, 4.95, 'Image X', fontsize=12); im9(ax, 0, 2.8, U, L); ax.text(0, 2.3, 'Image Y', fontsize=12)
O = [(U[::-1], L[::-1]), None, (['p1', 'd0', 'c1', 'c0', 'd1', 'p1'], ['c1', 'd1', 'h0', 'h1', 'd0', 'c0']), (['p1', 'd1', 'c0', 'c1', 'd0', 'p1'], ['c0', 'd0', 'h1', 'h0', 'd1', 'c1'])]
for k, o in enumerate(O):
    X = k * 2.65
    if o: im9(ax, X, .15, *o)
    else:      # printed upside down: diamonds below the small shapes, rows changed
        ax.add_patch(Rectangle((X, .15), 2.4, 2, fc='white', ec='black', lw=1.8))
        for r, S in ((1.0, L), (.05, U)):
            for j, s in enumerate(S): sh(ax, X + (.26, .66, 1.02, 1.38, 1.74, 2.14)[j], .15 + r + (.45 if s[0] == 'd' else .73), s[0], s[1] == '1')
    note(ax, X + 1.2, -.15, str(k + 1), 14)
save(fig, ax, f'{D}/Q9_stem.png')
# Q10: hexagon with side 1 (flat top); holes of the folded paper
hx = [cp(60 * k) for k in range(6)]; h2 = s3 / 2; G = '#c4c4c4'
def hexa(ax, x, y, fc): ax.add_patch(Polygon([(x + a, y + b) for a, b in hx], fc=fc, ec='black', lw=1.6))
def dots(ax, x, y, P):
    for a, b in P: ax.add_patch(Circle((x + a, y + b), .05, fc='black', zorder=5))
c1, c2, c3 = (-.8, -.12), (-.13, -.13), (-.43, -.76)
fold = [(-1, 0), (0, 0), (0, -h2), (-.5, -h2)]; F4 = lambda P: [(s * a, t * b) for a, b in P for s in (1, -1) for t in (1, -1)]
fig, ax = new(7.4, 3.9)
for k in range(4):
    x = 2.8 * k; hexa(ax, x, 2.4, G if k == 0 else 'white')
    if k: ax.add_patch(Polygon([(x + a, 2.4 + b) for a, b in (fold if k > 1 else [(-1, 0), (1, 0), (.5, -h2), (-.5, -h2)])], fc=G, ec='none')); hexa(ax, x, 2.4, 'none'); seg(ax, (x - 1, 2.4), (x + (1 if k == 1 else 0), 2.4), ls='--', lw=1.3)
    if k > 1: seg(ax, (x, 2.4), (x, 2.4 - h2), ls='--', lw=1.3)
    if k == 3: dots(ax, x, 2.4, [c1, c2, c3])
    hexa(ax, x, 0, G); note(ax, x, -1.2, str(k + 1), 15)
sq, corner, side = F4([c2]), F4([c3]), F4([c1]); pr = F4([(-.36, -.78), (-.5, -.68)])
dots(ax, 0, 0, [(0, .19), (0, -.19), (.19, 0), (-.19, 0)] + corner + side); dots(ax, 2.8, 0, sq + pr + [(-.8, 0), (.8, 0)]); dots(ax, 5.6, 0, sq + pr + side); dots(ax, 8.4, 0, sq + corner + side); save(fig, ax, f'{D}/Q10_stem.png')
def die(ax, x, top, lf, rt):
    u, v = (-.87, .5), (.87, .5); p = lambda i, j, k: (x + i * u[0] + j * v[0], i * u[1] + j * v[1] + k)
    for f in ([p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)], [p(0, 0, 0), p(0, 1, 0), p(0, 1, 1), p(0, 0, 1)], [p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)]): ax.add_patch(Polygon(f, fc='white', ec='black', lw=1.7))
    note(ax, x - .435, .75, lf, 19); note(ax, x + .435, .75, rt, 19); note(ax, x, 1.5, top, 19)
fig, ax = new(4.4, 2.3); die(ax, 0, '3', '6', '5'); die(ax, 2.4, '3', '2', '4'); save(fig, ax, f'{D}/Q17_stem.png')
def v24(out, sol):
    fig, ax = new(4.8, 3.9); F, S, E = (0, .62), (-.58, -.3), (.58, -.3)
    if sol:
        for c in (S, E): circ(ax, c, 1, fc='#f3c98b', col='none')
    for c in (F, S, E): circ(ax, c, 1, lw=1.7)
    for x, y, t in ((0, 1.15, 111), (-.62, .32, 119), (.62, .32, 99), (0, .02, 79), (-1.05, -.55, 131), (0, -.72, 87), (1.05, -.55, 109)): note(ax, x, y, str(t), 13)
    note(ax, 0, 1.78, 'French', 13); ax.text(-1.65, -.35, 'Spanish', fontsize=13, ha='right', va='center'); ax.text(1.65, -.35, 'English', fontsize=13, va='center'); save(fig, ax, out)
v24(f'{D}/Q24_stem.png', 0); v24(f'{D}/Q24_sol.png', 1)
def bx(ax, x, top, fr, sd):
    w, h, d = 1.5, 1.2, .5; ax.add_patch(Rectangle((x, 0), w, h, fc='white', ec='black', lw=1.7)); ax.add_patch(Polygon([(x, h), (x + d, h + d), (x + w + d, h + d), (x + w, h)], fc='white', ec='black', lw=1.7)); ax.add_patch(Polygon([(x + w, 0), (x + w + d, d), (x + w + d, h + d), (x + w, h)], fc='white', ec='black', lw=1.7))
    note(ax, x + w / 2, h / 2, fr, 16); note(ax, x + w / 2 + d / 2, h + d / 2, top, 14); note(ax, x + w + d / 2, h / 2 + d / 2, sd, 13)
fig, ax = new(6.8, 2)
for x, t in ((0, ('J5', 'P5', 'K5')), (2.7, ('U5', 'K5', 'W5')), (5.4, ('O5', 'U5', 'P5'))): bx(ax, x, *t)
save(fig, ax, f'{D}/Q25_stem.png')
X = ['140-149', '150-159', '160-169', '170-179', '180-189']; V = [4, 12, 18, 9, 3]; fig, ax = plt.subplots(figsize=(6.2, 3.8)); ax.plot(X, V, '-o', color='#1f4e9c')
for k, v in enumerate(V): ax.text(k, v + .9, str(v), ha='center', fontsize=11)
ax.set_ylim(0, 21); ax.set_yticks(range(0, 21, 2)); ax.set_xlabel('Height range (cm)'); ax.set_ylabel('Number of students'); ax.grid(axis='y', color='#ccc', lw=.7)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q59_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# ---- solution figures
fig, ax = new(3.6, 3.6); circ(ax, (0, 0), 1); a, b, c, d = cp(205), cp(335), cp(60), cp(120); poly(ax, [(0, 0), a, b]); poly(ax, [(0, 0), c, d], '#f8e3c5'); labels(ax, [(a[0] - .1, a[1] - .08, 'A'), (b[0] + .1, b[1] - .08, 'B'), (c[0] + .08, c[1] + .1, 'D'), (d[0] - .08, d[1] + .1, 'C'), (.13, 0, 'O')]); note(ax, 0, -.28, 'larger angle', 10, BLUE); note(ax, 0, .6, 'smaller', 10, RED); save(fig, ax, f'{D}/Q51_sol.png')
fig, ax = new(4.4, 3.4); A, B, C = (2, 3.35), (0, 0), (4, 0)
A = (2, 2 / math.tan(math.radians(40))); la, lb, lc = 4, math.dist(A, C), math.dist(A, B); I = tuple((la * A[i] + lb * B[i] + lc * C[i]) / (la + lb + lc) for i in (0, 1)); poly(ax, [A, B, C]); circ(ax, I, I[1], col=BLUE, lw=1.1); seg(ax, I, B, RED); seg(ax, I, C, RED); ax.plot(*I, 'o', color=RED); labels(ax, [(A[0], A[1] + .2, 'A'), (-.2, -.15, 'B'), (4.2, -.15, 'C'), (I[0], I[1] + .2, 'I')]); note(ax, 2, .55, '130°', 11, RED); note(ax, 2, A[1] - .5, '80°', 11); save(fig, ax, f'{D}/Q52_sol.png')
fig, ax = new(6, 2.8); poly(ax, [(0, 0), (4, 0), (0, 3)]); note(ax, 2, -.35, '4x', 13, BLUE); note(ax, -.35, 1.5, '3x', 13, BLUE); note(ax, 1.15, .9, 'S', 14); arrow(ax, 3, 2.6, 4.3, 2.6); poly(ax, [(6, 0), (9.6, 0), (6, 3.6)], '#f8e3c5'); note(ax, 7.8, -.35, '0.9 × 4x', 13, BLUE); note(ax, 5.2, 1.7, '1.2 × 3x', 12, BLUE); note(ax, 7.1, 1.05, '1.08 S', 14, RED); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(3.6, 3.6); ax.add_patch(FancyArrowPatch((-1.3, 0), (.9, 0), arrowstyle='-|>', mutation_scale=12, color='black')); ax.add_patch(FancyArrowPatch((0, -.5), (0, 1.8), arrowstyle='-|>', mutation_scale=12, color='black')); seg(ax, (-.7, -.4), (.3, 1.6), lw=1.4); seg(ax, (-.5, 0), (0, 1), RED, 2.6); ax.plot([-.5, 0], [0, 1], 'o', color=RED); note(ax, .3, .95, 'A (0, 1)', 11); note(ax, -.85, .15, 'B (−½, 0)', 11); note(ax, -.55, .62, '√5/2', 12, RED); save(fig, ax, f'{D}/Q61_sol.png')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1); ax.add_patch(Wedge((0, 0), 1, 0, 90, fc='#9cc3ea', ec='black', lw=1.4)); ax.add_patch(Rectangle((0, 0), .1, .1, fc='none', ec='black')); note(ax, .45, .45, '25π', 14); note(ax, .5, -.11, '10 cm', 11, BLUE); note(ax, -.4, -.4, 'whole = 100π', 11); save(fig, ax, f'{D}/Q65_sol.png')
fig, ax = new(4.8, 3); ax.add_patch(Rectangle((0, 0), 20, 12, fc=FILL, ec='black', lw=1.5)); note(ax, 10, -1.2, '5x = 20 m', 13, BLUE); note(ax, -2.4, 6, '3x = 12 m', 11, BLUE); note(ax, 10, 6, 'Area = 240 m²', 13, RED); save(fig, ax, f'{D}/Q66_sol.png')
fig, ax = new(3.7, 3.6); P = [cp(22.5 + 45 * k) for k in range(8)]; poly(ax, P)
for q in P: seg(ax, (0, 0), q, '#8aa4c8', .8)
m = (0, -math.cos(math.radians(22.5))); seg(ax, (0, 0), m, RED, 2); note(ax, .24, -.55, 'apothem', 10, RED); note(ax, 0, m[1] - .12, 'side = 160 ÷ 8 = 20 m', 11, BLUE); save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(3.6, 3.6); cone(ax, 0, 1.5, 3, '', '', None); seg(ax, (0, 0), (0, 3), RED, 1.4, '--'); note(ax, -.3, 1.2, 'h', 14, RED); note(ax, .75, -.2, '5 cm', 11, BLUE); note(ax, 1.25, 1.7, '13 cm', 12, BLUE); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(4.4, 3.6); q = [(4 * a, 1.4 * b) for a, b in hx]; ht = 5; up = [(a, b + ht) for a, b in q]
for k in (3, 4, 5): poly(ax, [q[k], q[(k + 1) % 6], up[(k + 1) % 6], up[k]], FILL if k != 5 else '#c7d9f1')
poly(ax, up, '#eef4fc'); note(ax, 0, -1.8, '4 cm', 12, BLUE); note(ax, 5.1, 2.5, '9 cm', 12, BLUE); note(ax, 0, 5, 'base = 24√3 cm²', 11, RED); save(fig, ax, f'{D}/Q69_sol.png')
fig, ax = new(3.5, 3.5); r = 145 ** .5; circ(ax, (0, 0), r); seg(ax, (-9, -8), (9, -8), lw=1.7); seg(ax, (0, 0), (0, -8), RED, 1.6); seg(ax, (0, 0), (9, -8), BLUE, 1.6); ax.add_patch(Rectangle((0, -8), .8, .8, fc='none', ec='black')); note(ax, -1.6, -4, '8 m', 12, RED); note(ax, 4.5, -9.3, '9 m', 12); note(ax, 5.6, -3.2, 'r', 14, BLUE); note(ax, 0, .9, 'O', 13); save(fig, ax, f'{D}/Q74_sol.png')
