# Figures of set01 (23 Nov 2026 Shift 2).  python3 set01/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None
if R:      # figures cut from the paper
    i = lambda n: f'{R}/i-{n}.jpg'
    pic(i('004-012'), (0, 58, 450, 185), f'{D}/Q2_stem.png')
    for k, n in enumerate(('004-017', '004-018', '004-019', '005-031'), 1): pic(i(n), None, f'{D}/Q2_opt{k}.png', up=1, trim=False)
    pic(i('006-058'), (0, 34, 180, 111), f'{D}/Q10_stem.png', up=3)
    stack([pic(i('009-117'), (0, 98, 300, 222), None), pic(i('009-117'), (0, 246, 380, 372), None)], f'{D}/Q16_stem.png')
    stack([pic(i('010-134'), (0, 90, 330, 160), None), pic(i('010-134'), (0, 190, 330, 300), None)], f'{D}/Q18_stem.png')
    stack([pic(i('011-150'), (0, 92, 420, 186), None), pic(i('011-150'), (0, 214, 420, 332), None)], f'{D}/Q19_stem.png')
    pic(i('012-167'), (0, 60, 480, 198), f'{D}/Q21_stem.png')
    a = pic(i('013-182'), (0, 72, 110, 172), None); b = pic(i('013-182'), (0, 200, 350, 307), None, pad=10)
    w = b.width
    from PIL import Image
    b2 = Image.new('L', (b.width, b.height + 50), 255); b2.paste(b, (0, 0))
    y = a.height + 24 + b.height + 18
    stack([a, b2], f'{D}/Q23_stem.png', labels=[(w * f, y, t) for f, t in ((.14, '(1)'), (.375, '(2)'), (.625, '(3)'), (.875, '(4)'))])
    q = pic(i('014-198'), (0, 80, 345, 212), None); o = pic(i('014-198'), (360, 80, 705, 212), None)
    o2 = Image.new('L', (o.width, o.height + 50), 255); o2.paste(o, (0, 0)); y = q.height + 24 + o.height + 18
    stack([q, o2], f'{D}/Q25_stem.png', labels=[(o.width * f, y, t) for f, t in ((.15, '(1)'), (.383, '(2)'), (.617, '(3)'), (.85, '(4)'))])

# Q53 - bar graph redrawn
fig, ax = plt.subplots(figsize=(6.6, 3.8)); L = ['Health', 'Education', 'Defence', 'Agriculture', 'Infrastructure']; V = [1200, 1500, 2000, 1100, 1800]
b = ax.bar(L, V, width=0.42, color='#4f81bd'); ax.set_ylim(0, 2500); ax.set_yticks(range(0, 2501, 500)); ax.grid(axis='y', color='#bbb', lw=.7); ax.set_axisbelow(True)
for r, v in zip(b, V): ax.text(r.get_x() + r.get_width() / 2, v + 40, str(v), ha='center', fontsize=10)
ax.set_title('Allocation (₹ crore)', fontsize=12); ax.tick_params(labelsize=10)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q53_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# Q66 - pie chart redrawn
pie(f'{D}/Q66_stem.png', [('Engineering', 35), ('Sales', 25), ('Marketing', 15), ('HR', 10), ('Operations', 15)], 'Percentage of employees')
# Q63 - triangle with D on AB
def tri63(out, sol):
    fig, ax = new(4.4, 3.9); B, C, A = (0, 0), (4.4, 0), (2.2, 3.6); Dp = tuple(B[k] + .6 * (A[k] - B[k]) for k in (0, 1))
    ax.add_patch(Polygon([A, B, C], fc='none', ec='black', lw=1.5)); ax.plot([Dp[0], C[0]], [Dp[1], C[1]], 'k', lw=1.5)
    for (x, y), t, dx, dy in ((A, 'A', 0, .22), (B, 'B', -.2, -.12), (C, 'C', .2, -.12), (Dp, 'D', -.24, .1)): note(ax, x + dx, y + dy, t, 14)
    from matplotlib.patches import Arc
    a1 = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])) % 360; a2 = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])) % 360
    ax.add_patch(Arc(A, .9, .9, theta1=a1, theta2=a2, lw=1.4)); b1 = math.degrees(math.atan2(Dp[1] - C[1], Dp[0] - C[0]))
    ax.add_patch(Arc(C, 1.1, 1.1, theta1=b1, theta2=180, lw=1.4))
    if sol:
        note(ax, .02, 1.0, '8', 12, BLUE); note(ax, -.35, 2.1, 'AB = 72', 12, BLUE); note(ax, 2.2, -.3, r'BC = $\sqrt{72\times 8}$ = 24', 12, BLUE)
    save(fig, ax, out)
tri63(f'{D}/Q63_stem.png', 0); tri63(f'{D}/Q63_sol.png', 1)
# Q51 - prism, height h and 2h
fig, ax = new(5.6, 4)
for x, h, t, v in ((0, 1.5, 'h', 'V'), (3.2, 3.0, '2h', '2V')):
    b = [(x, 0), (x + 1.5, 0), (x + 1.9, .6)]; tp = [(p[0], p[1] + h) for p in b]
    ax.add_patch(Polygon([b[0], b[1], tp[1], tp[0]], fc=FILL, ec='black', lw=1.3)); ax.add_patch(Polygon([b[1], b[2], tp[2], tp[1]], fc='#c7d9f1', ec='black', lw=1.3))
    ax.add_patch(Polygon(tp, fc='#eef4fc', ec='black', lw=1.3)); dim(ax, x - .25, 0, x - .25, h, t, off=(-.3, 0)); note(ax, x + .75, -.35, v, 14)
save(fig, ax, f'{D}/Q51_sol.png')
# Q57 - Euler line
fig, ax = new(5.6, 1.6); ax.plot([0, 6], [0, 0], 'k', lw=1.5)
for x, t in ((0, 'O'), (2, 'G'), (6, 'H')): ax.plot(x, 0, 'o', color='#c0392b'); note(ax, x, .35, t, 14)
dim(ax, 0, -.35, 2, -.35, '4.5 cm', off=(0, -.3)); dim(ax, 2, -.35, 6, -.35, '2 × 4.5 = 9 cm', off=(0, -.3)); save(fig, ax, f'{D}/Q57_sol.png')
# Q61 - tower, 30 and 60 degrees
fig, ax = new(5.6, 3.8); h = 3.0; r3 = 3 ** .5
ax.plot([-.3, h * r3 + .5], [0, 0], 'k', lw=1.2); ax.add_patch(Rectangle((-.22, 0), .22, h, fc='#e8e8e8', ec='black'))
for d, a, n in ((h / r3, '60°', 'Y'), (h * r3, '30°', 'X')): ax.plot([0, d], [h, 0], color=BLUE, lw=1.3); note(ax, d - .62 if a == '30°' else d - .38, .2, a, 11); note(ax, d, -.25, n, 13)
dim(ax, h / r3, -.6, h * r3, -.6, '50 m', off=(0, -.25)); note(ax, -.55, h / 2, 'h', 14, BLUE); save(fig, ax, f'{D}/Q61_sol.png')
# Q68 - square path
fig, ax = new(4.2, 4.2); ax.add_patch(Rectangle((0, 0), 6, 6, fc='#d9c8a5', ec='black', lw=1.4)); ax.add_patch(Rectangle((.5, .5), 5, 5, fc='#d5ecd0', ec='black', lw=1.4))
dim(ax, 0, -.3, 6, -.3, '100 m', off=(0, -.3)); dim(ax, .5, 3, 5.5, 3, 'a', off=(0, .3)); note(ax, 6.75, 3, 'a/10', 12, BLUE)
ax.add_patch(FancyArrowPatch((6.35, 3), (5.75, 3), arrowstyle='-|>', mutation_scale=12, color=BLUE)); save(fig, ax, f'{D}/Q68_sol.png')
# Q72 - two circles touching externally
fig, ax = new(8, 4.2); s = .2; A = (0, 0); B = (17 * s, 0); P = (-20 * s, 0); Q = (30 * s, 0)
ax.add_patch(Circle(A, 12 * s, fc='none', ec='black', lw=1.4)); ax.add_patch(Circle(B, 5 * s, fc='none', ec='black', lw=1.4)); ax.plot([P[0], Q[0]], [0, 0], 'k', lw=1.3)
S = (-12 * s * 12 / 20, 12 * s * 16 / 20); T = (B[0] + 5 * s * 5 / 13, 5 * s * 12 / 13)
for a, b in ((P, S), (A, S), (Q, T), (B, T)): ax.plot([a[0], b[0]], [a[1], b[1]], color=BLUE, lw=1.4)
for (x, y), t, dx, dy in ((P, 'P', -.2, .2), (A, 'A', .1, -.25), (B, 'B', 0, -.25), (Q, 'Q', .2, .2), (S, 'S', -.15, .25), (T, 'T', .12, .22)): note(ax, x + dx, y + dy, t, 13)
note(ax, -2.95, 1.25, '16', 12, BLUE); note(ax, -.45, 1.15, '12', 12, BLUE); note(ax, 5.1, .75, '12', 12, BLUE); note(ax, 3.35, .5, '5', 12, BLUE)
dim(ax, P[0], -2.7, 0, -2.7, '20', off=(0, -.28)); dim(ax, 0, -2.7, B[0], -2.7, '17', off=(0, -.28)); dim(ax, B[0], -2.7, Q[0], -2.7, '13', off=(0, -.28)); save(fig, ax, f'{D}/Q72_sol.png')

# Q22 - redrawn (the paper has a rough scan). U / W = the two directions of the cut, C / V = corner cuts
SH = {'U': [(-.075, .02), (.035, -.07), (.06, .06)], 'W': [(-.06, -.06), (.075, -.02), (-.02, .07)], 'V': [(-.075, -.05), (.06, -.055), (.02, .07)], 'C': [(-.05, .06), (-.02, -.07), (.075, .045)]}
def cuts(ax, L, x0=0, r=1.0):
    for k, x, y in L: ax.add_patch(Polygon([(x0 + x + r * a, 1 - y - r * b) for a, b in SH[k]], fc='black', ec='none'))
O = {1: [('W', .2, .12), ('W', .09, .25), ('U', .38, .26), ('U', .24, .41), ('W', .78, .13), ('U', .87, .22), ('W', .73, .57), ('W', .59, .73), ('U', .88, .74), ('U', .75, .87), ('W', .11, .81), ('U', .2, .89)],
     2: [('W', .21, .11), ('W', .09, .25), ('U', .52, .12), ('U', .38, .27), ('U', .23, .42), ('U', .1, .56), ('V', .87, .11), ('W', .88, .44), ('W', .74, .58), ('W', .59, .73), ('W', .45, .88), ('U', .89, .75), ('U', .75, .88), ('C', .13, .89)],
     3: [('U', .36, .12), ('U', .23, .25), ('U', .1, .38), ('W', .54, .29), ('W', .41, .43), ('W', .28, .57), ('U', .85, .15), ('U', .71, .47), ('U', .58, .6), ('U', .45, .74), ('W', .89, .65), ('W', .76, .79), ('W', .63, .91), ('C', .16, .89)],
     4: [('U', .35, .1), ('U', .22, .22), ('U', .1, .35), ('W', .55, .15), ('W', .42, .28), ('W', .29, .42), ('W', .16, .55), ('C', .85, .15), ('U', .82, .45), ('U', .7, .57), ('U', .56, .71), ('U', .43, .84), ('W', .9, .65), ('W', .77, .78), ('W', .65, .9), ('V', .17, .86)]}
for k, L in O.items():
    fig, ax = new(1.9, 1.9); ax.add_patch(Rectangle((0, 0), 1, 1, fc='none', ec='black', lw=2)); cuts(ax, L, r=.8); save(fig, ax, f'{D}/Q22_opt{k}.png')
fig, ax = new(8, 2.8); a = .47
def ln(x0, P, st='-'): ax.plot([x0 + x for x, y in P], [1 - y for x, y in P], 'k', lw=2, ls=st if st == '-' else (0, (3, 2)))
def ar(x0, p, q): ax.add_patch(FancyArrowPatch((x0 + p[0], 1 - p[1]), (x0 + q[0], 1 - q[1]), arrowstyle='-|>', mutation_scale=16, lw=1.8, color='black'))
ln(0, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]); ln(0, [(0, a), (a, 0)], '--'); ln(0, [(1 - a, 1), (1, 1 - a)], '--'); ar(0, (.12, .12), (.38, .38)); ar(0, (.88, .88), (.62, .62))
ln(1.6, [(a, 0), (1, 0), (1, 1 - a), (1 - a, 1), (0, 1), (0, a), (a, 0)]); ln(1.6, [(0, a), (0, 0), (a, 0)], '--'); ln(1.6, [(1 - a, 1), (1, 1), (1, 1 - a)], '--'); m = a / 2
ln(1.6, [(m, m), (1 - m, 1 - m)], '--'); ar(1.6, (.38, .62), (.64, .36))
ln(3.2, [(m, m), (a, 0), (1, 0), (1, 1 - a), (1 - m, 1 - m), (m, m)]); ln(3.2, [(m, m), (0, a), (0, 0), (a, 0)], '--'); ln(3.2, [(0, a), (0, 1), (1, 1), (1, 1 - a)], '--'); ln(3.2, [(1 - m, 1 - m), (1 - a, 1)], '--')
cuts(ax, [('U', .55, .1), ('U', .41, .24), ('V', .9, .09), ('W', .91, .41), ('W', .76, .56)], 3.2, .8)
for x, t in ((.5, 'X'), (2.1, 'Y'), (3.7, 'Z')): note(ax, x, -.15, t, 14)
save(fig, ax, f'{D}/Q22_stem.png')
