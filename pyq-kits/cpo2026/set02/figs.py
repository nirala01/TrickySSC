# Figures of set02 (23 Nov 2026 Shift 3).  python3 set02/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
from PIL import Image
from matplotlib.patches import Arc
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None
if R:
    i = lambda n: f'{R}/i-{n}.jpg'
    pic(i('006-057'), (0, 55, 200, 175), f'{D}/Q9_stem.png', up=3, blur=1)
    for k, n in enumerate(('006-066', '006-067', '007-078', '007-079'), 1): pic(i(n), None, f'{D}/Q9_opt{k}.png', up=3, blur=1)
    pic(i('009-116'), (0, 50, 480, 230), f'{D}/Q15_stem.png')
    pic(i('009-118'), (0, 30, 300, 250), f'{D}/Q17_stem.png')
    for k, n in enumerate(('009-127', '009-128', '010-138', '010-139'), 1): pic(i(n), None, f'{D}/Q17_opt{k}.png')
    stack([pic(i('010-136'), (0, 92, 300, 210), None, blur=.6), pic(i('010-136'), (0, 238, 300, 337), None, blur=.6)], f'{D}/Q18_stem.png')
    stack([pic(i('011-156'), (0, 52, 140, 172), None), pic(i('011-156'), (0, 200, 400, 330), None)], f'{D}/Q21_stem.png')
    pic(i('012-172'), (0, 130, 215, 290), f'{D}/Q22_stem.png', up=3, lo=150, hi=215)
    q = pic(i('012-173'), (0, 92, 330, 180), None); o = pic(i('012-173'), (0, 222, 370, 295), None); o2 = Image.new('L', (o.width, o.height + 50), 255); o2.paste(o, (0, 0))
    y = q.height + 24 + o.height + 18; stack([q, o2], f'{D}/Q23_stem.png', labels=[(o.width * (.105 + .198 * k), y, f'({k + 1})') for k in range(5)])
# Q13 - Venn diagrams redrawn
def venn(k, cs, w=2.2, h=2.2):
    fig, ax = new(w, h)
    for x, y, r in cs: ax.add_patch(Circle((x, y), r, fc='none', ec='black', lw=1.8))
    save(fig, ax, f'{D}/Q13_opt{k}.png')
venn(1, [(0, 0, 2), (-.95, 0, .8), (.95, 0, .8)]); venn(2, [(0, 0, 2), (-.55, 0, .85), (.55, 0, .85)]); venn(3, [(0, 0, 1), (1.45, 0, 1), (2.9, 0, 1)]); venn(4, [(-.7, 1, 1), (.7, 1, 1), (0, -1.05, 1)])
# Q61
def bend(out, sol):
    fig, ax = new(4.6, 3); t = math.radians(40); P = (0, 0); u = (1.35 / math.tan(t), 1.35); v = (1.1 / math.tan(math.radians(50)), -1.1)
    ax.plot([-1.6, 3.6], [u[1]] * 2, 'k', lw=1.6); ax.plot([-1.6, 3.6], [v[1]] * 2, 'k', lw=1.6); ax.plot([u[0], 0, v[0]], [u[1], 0, v[1]], 'k', lw=1.6)
    for (x, y), s in (((-1.8, u[1]), 'A'), ((3.8, u[1]), 'B'), ((-1.8, v[1]), 'C'), ((3.8, v[1]), 'D')): note(ax, x, y, s, 14)
    ax.add_patch(Arc(u, .8, .8, theta1=180, theta2=220, lw=1.3)); ax.add_patch(Arc(v, .8, .8, theta1=130, theta2=180, lw=1.3)); ax.add_patch(Arc(P, .8, .8, theta1=-50, theta2=40, lw=1.3))
    note(ax, u[0] - .65, u[1] - .24, 'α', 13); note(ax, v[0] - .55, v[1] + .25, 'β', 13); note(ax, .62, -.12 if not sol else .0, 'θ', 13)
    if sol:
        ax.plot([-1.6, 3.6], [0, 0], color=BLUE, lw=1.2, ls='--'); note(ax, 1.25, .3, '40°', 12, BLUE); note(ax, .95, -.42, '50°', 12, BLUE)
    save(fig, ax, out)
bend(f'{D}/Q61_stem.png', 0); bend(f'{D}/Q61_sol.png', 1)
# Q64 - frequency polygons redrawn
X = ['0-30', '30-60', '60-90', '90-120', '120-150', '150-180', '180-210']; wd = [0, 34, 110, 85, 30, 10, 0]; we = [0, 20, 65, 140, 95, 35, 0]
fig, ax = plt.subplots(figsize=(7, 4)); ax.plot(X, wd, '-o', color='#1f4e9c', label='Weekday'); ax.plot(X, we, '--s', color='#c0392b', label='Weekend')
for k in range(7):
    ax.text(k + (-.12 if k == 4 else 0), wd[k] + (6 if wd[k] >= we[k] else -11), str(wd[k]), ha='center', fontsize=10, color='#1f4e9c')
    if we[k]: ax.text(k, we[k] + (6 if we[k] > wd[k] else -12), str(we[k]), ha='center', fontsize=10, color='#c0392b')
ax.set_ylim(-14, 160); ax.set_yticks(range(0, 161, 20)); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_xlabel('Time spent in mall (minutes)'); ax.set_ylabel('Number of visitors'); ax.tick_params(labelsize=10); ax.legend(frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q64_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# Q69 - histogram redrawn
V = [2, 5, 8, 12, 18, 20, 15, 10, 6, 4]; fig, ax = plt.subplots(figsize=(7, 3.8)); ax.bar([10 * k + 5 for k in range(10)], V, width=10, color='#9dc3e6', edgecolor='black')
for k, v in enumerate(V): ax.text(10 * k + 5, v + .4, str(v), ha='center', fontsize=11)
ax.set_xticks(range(0, 101, 10)); ax.set_ylim(0, 25); ax.set_xlim(0, 100); ax.set_xlabel('Marks'); ax.set_ylabel('Number of students'); ax.tick_params(labelsize=10)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig(f'{D}/Q69_stem.png', dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# ---- solution figures
fig, ax = new(4, 3.6); s = 4; h = s * 3 ** .5 / 2; ax.add_patch(Polygon([(0, 0), (s, 0), (s / 2, h)], fc=FILL, ec='black', lw=1.4)); ax.plot([s / 2] * 2, [0, h], color=BLUE, ls='--'); note(ax, s / 2 + .5, h / 2 - .3, r'$18\sqrt{3}$', 12, BLUE); note(ax, s / 2, -.3, 'a = 36 cm', 12); save(fig, ax, f'{D}/Q54_sol.png')
fig, ax = new(3.6, 3.6); ax.add_patch(Rectangle((0, 0), 4, 4, fc='#eef4fc', ec='black', lw=1.4)); ax.add_patch(Circle((2, 2), 2, fc='#9cc3ea', ec='black', lw=1.3)); ax.plot([2, 4], [2, 2], color=BLUE); note(ax, 3, 2.25, 'r = 7', 12, BLUE); dim(ax, 0, -.3, 4, -.3, '14 cm', off=(0, -.3)); save(fig, ax, f'{D}/Q57_sol.png')
fig, ax = new(6, 4.6); sphere(ax, 0, 1.6, 1.2, 'R = 5'); arrow(ax, 1.6, 1.6, 2.7, 1.6); cone(ax, 4.2, .75, 4.4, '', ''); note(ax, 4.2, -.55, 'r = 2.5', 11, BLUE); ax.plot([4.2, 4.2], [0, 4.4], color=BLUE, ls='--', lw=1); note(ax, 5.35, 2.3, 'h = 80 cm', 11, BLUE); save(fig, ax, f'{D}/Q58_sol.png')
fig, ax = new(3.8, 3.8); r = 2; A, B, C = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (240, 300, 80)]; ax.add_patch(Circle((0, 0), r, fc='none', ec='black', lw=1.4)); ax.plot([A[0], B[0]], [A[1], B[1]], 'k', lw=1.4)
ax.plot([A[0], 0, B[0]], [A[1], 0, B[1]], color=BLUE); ax.plot([A[0], C[0], B[0]], [A[1], C[1], B[1]], color='#c0392b'); note(ax, 0, -.6, '60°', 12, BLUE); note(ax, C[0] - .1, C[1] - 1.02, '30°', 11, '#c0392b'); note(ax, 0, .2, 'O', 12)
for p, t in ((A, 'A'), (B, 'B'), (C, 'P')): note(ax, p[0] * 1.13, p[1] * 1.13, t, 13)
save(fig, ax, f'{D}/Q59_sol.png')
fig, ax = new(4.8, 3.8); ax.add_patch(Rectangle((0, 0), 6, 5, fc='#d9c8a5', ec='black', lw=1.4)); ax.add_patch(Rectangle((.5, .5), 5, 4, fc='white', ec='black', lw=1.3)); dim(ax, .5, 2.5, 5.5, 2.5, '10', off=(0, .3)); dim(ax, 1, .5, 1, 4.5, '8', off=(.3, .9)); dim(ax, 0, -.35, 6, -.35, '10 + 2x = 12', off=(0, -.35)); note(ax, 5.75, 4.75, 'x', 12, BLUE); note(ax, .25, 2.5, 'x', 12, BLUE); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(5, 3); ax.add_patch(Wedge((0, 0), 3, 180, 360, fc='#9cc3ea', ec='black', lw=1.3)); ax.add_patch(Wedge((0, 0), 2, 180, 360, fc='white', ec='black', lw=1.3)); ax.plot([-2, 2], [0, 0], 'k--', lw=.9); dim(ax, 0, .3, 3, .3, 'R = 30', off=(0, .3)); dim(ax, -2, .3, 0, .3, 'r = 20', off=(0, .3)); save(fig, ax, f'{D}/Q62_sol.png')
fig, ax = new(6.4, 2.8)
for a in range(4):
    for b in range(4): ax.add_patch(Circle((a * .7, b * .7), .3, fc=FILL, ec='black'))
note(ax, 1.05, -.75, '64 × (r = 1)', 12); arrow(ax, 2.7, 1, 3.7, 1); sphere(ax, 5.2, 1, 1.2, 'R = 4'); save(fig, ax, f'{D}/Q63_sol.png')
fig, ax = new(5.4, 3.4); r = 1.3; d = r / math.sin(math.radians(15)); T = (r * math.cos(math.radians(75)), r * math.sin(math.radians(75))); ax.add_patch(Circle((0, 0), r, fc='none', ec='black', lw=1.4))
for sg in (1, -1): ax.plot([d, T[0]], [0, sg * T[1]], 'k', lw=1.4); ax.plot([0, T[0]], [0, sg * T[1]], color=BLUE, lw=1.4)
for x, y, t in ((-.25, 0, 'O'), (d + .25, 0, 'P'), (T[0], T[1] + .3, 'A'), (T[0], -T[1] - .3, 'B')): note(ax, x, y, t, 13)
note(ax, d - 1.35, 0, '30°', 11); note(ax, .55, 0, '150°', 11, BLUE); note(ax, T[0] + .38, T[1] - .32, '90°', 9); note(ax, T[0] + .38, -T[1] + .32, '90°', 9); save(fig, ax, f'{D}/Q65_sol.png')
fig, ax = new(5, 3.4); r = 2; ax.add_patch(Circle((0, 0), r, fc='none', ec='black', lw=1.4)); ax.add_patch(Circle((r, 0), r, fc='none', ec='black', lw=1.4)); hh = r * 3 ** .5 / 2; ax.plot([1, 1], [-hh, hh], color='#c0392b', lw=1.6); ax.plot([0, r], [0, 0], 'k', lw=1.2); ax.plot([0, 1], [0, hh], color=BLUE)
note(ax, -.2, -.2, 'O', 12); note(ax, r + .25, -.2, "O'", 12); note(ax, .3, .95, 'r', 13, BLUE); note(ax, .5, -.25, 'r/2', 11); note(ax, 1.42, .75, r'$r\sqrt{3}$', 12, '#c0392b'); save(fig, ax, f'{D}/Q66_sol.png')
fig, ax = new(5.4, 4.6); cylinder(ax, 0, 0, .9, 3.6, 'r = 8', '24'); arrow(ax, 2.2, 1.8, 3.1, 1.8)
for k in range(4):
    y = k * 1.25; ax.add_patch(Rectangle((3.6, y), 1.8, .7, fc=FILL, ec='none')); ax.add_patch(Ellipse((4.5, y), 1.8, .45, fc=FILL, ec='black')); ax.plot([3.6] * 2, [y, y + .7], 'k'); ax.plot([5.4] * 2, [y, y + .7], 'k'); ax.add_patch(Ellipse((4.5, y + .7), 1.8, .45, fc='#9cc3ea', ec='black'))
save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(4.2, 4.2); V0 = (2, 4.5); B3 = [(0, 0), (3, -.6), (4.2, .7)]; f = 2 / 3; m3 = [(V0[0] + f * (x - V0[0]), V0[1] + f * (y - V0[1])) for x, y in B3]
ax.add_patch(Polygon([V0, B3[0], B3[1]], fc=FILL, ec='black', lw=1.3)); ax.add_patch(Polygon([V0, B3[1], B3[2]], fc='#c7d9f1', ec='black', lw=1.3)); ax.plot([B3[0][0], B3[2][0]], [B3[0][1], B3[2][1]], 'k--', lw=1); ax.add_patch(Polygon(m3, fc='#f3c98b', ec='black', lw=1.3, alpha=.9))
dim(ax, 4.9, .05, 4.9, 1.55, '3 cm', off=(.55, 0)); dim(ax, 4.9, 1.55, 4.9, 4.5, '6 cm', off=(.55, 0)); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(4.4, 4); hx = lambda a: [(a / math.cos(math.pi / 6) * math.cos(math.radians(60 * k)), a / math.cos(math.pi / 6) * math.sin(math.radians(60 * k))) for k in range(6)]
ax.add_patch(Polygon(hx(2), fc='#d9c8a5', ec='black', lw=1.4)); ax.add_patch(Polygon(hx(1.65), fc='#d5ecd0', ec='black', lw=1.4)); ax.add_patch(FancyArrowPatch((-.5, 0), (-.5, -2), arrowstyle='<->', mutation_scale=12, color=BLUE)); note(ax, -.85, -.8, '50', 12, BLUE); ax.add_patch(FancyArrowPatch((.5, 0), (.5, -1.65), arrowstyle='<->', mutation_scale=12, color='#c0392b')); note(ax, .85, -.8, '45', 12, '#c0392b'); ax.plot([-.7, .7], [0, 0], 'k', lw=.8); ax.plot(0, 0, 'ko', ms=3); note(ax, 1.75, 1.72, '5 m', 11); save(fig, ax, f'{D}/Q72_sol.png')
