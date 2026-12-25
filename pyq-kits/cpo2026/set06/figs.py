# Figures of set06 (26 Nov 2026 Shift 2).  python3 set06/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]  (only Q11, Q21 and Q23 are cut, the rest is redrawn)
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None; s3 = 3 ** .5
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
if R:
    i = lambda n: f'{R}/i-{n}.jpg'
    stack([pic(i('011-160'), (0, 56, 150, 180), None, up=3, blur=1), pic(i('011-160'), (0, 207, 400, 340), None, up=3, blur=1)], f'{D}/Q21_stem.png')
    pic(i('007-078'), (10, 62, 160, 190), f'{D}/Q11_stem.png', up=3, blur=1.5)
    for k, n in enumerate(('007-084', '007-085', '007-086', '007-087'), 1): pic(i(n), None, f'{D}/Q11_opt{k}.png', up=3, blur=1.5)
    pic(i('012-177'), (0, 55, 215, 262), f'{D}/Q23_stem.png', up=3, blur=1, erase=[(44, 171, 51, 175)])
    for k, n in enumerate(('012-179', '012-180', '012-181', '012-182'), 1): pic(i(n), None, f'{D}/Q23_opt{k}.png', up=3, blur=1)
# Q13 Venn diagrams
V = {1: [(0, 0, 1), (-.45, 0, .38), (.45, 0, .38)], 2: [(-.55, .5, .5), (.55, .5, .5), (0, -.42, .5)], 3: [(0, 0, 1), (0, 0, .7), (0, 0, .38)], 4: [(-.7, 0, .5), (0, 0, .5), (.7, 0, .5)]}
for k, cs in V.items():
    fig, ax = new(2, 1.8)
    for x, y, r in cs: circ(ax, (x, y), r, lw=1.8)
    save(fig, ax, f'{D}/Q13_opt{k}.png')
fig, ax = new(4, 3.6)
for r, c, t, y in ((1, '#eef4fc', 'Living beings', .8), (.68, FILL, 'Animals', .48), (.34, '#9cc3ea', 'Birds', 0)): circ(ax, (0, 0), r, fc=c); note(ax, 0, y, t, 11)
save(fig, ax, f'{D}/Q13_sol.png')
# Q15 dice seen on an edge
def die(ax, x, top, lf, rt):
    u, v = (-.87, .5), (.87, .5); p = lambda i, j, k: (x + i * u[0] + j * v[0], i * u[1] + j * v[1] + k)
    for f in ([p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)], [p(0, 0, 0), p(0, 1, 0), p(0, 1, 1), p(0, 0, 1)], [p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)]): ax.add_patch(Polygon(f, fc='white', ec='black', lw=1.7))
    note(ax, x - .435, .75, lf, 19); note(ax, x + .435, .75, rt, 19); note(ax, x, 1.5, top, 19)
fig, ax = new(6.4, 2.3)
for x, t in ((0, '134'), (2.3, '153'), (4.6, '165')): die(ax, x, *t)
save(fig, ax, f'{D}/Q15_stem.png')
# Q17 hexagon with a circle
hx = [cp(30 + 60 * k, .33) for k in range(6)]      # 0 upper right, 1 top, 2 upper left, 3 lower left, 4 bottom
def row(ax, y, cells):
    for k, (lab, pos, dark) in enumerate(cells):
        ax.add_patch(Rectangle((k, y), 1, 1.15, fc='white', ec='black', lw=1.6)); c = (k + .5, y + .57); ax.add_patch(Polygon([(c[0] + a, c[1] + b) for a, b in hx], fc='white', ec='black', lw=1.5))
        if pos is not None: ax.add_patch(Circle((c[0] + pos[0], c[1] + pos[1]), .075, fc='black' if dark else 'none', ec='black', lw=1.5, zorder=4))
        note(ax, k + .5, y - .22, lab, 15)
fig, ax = new(5.6, 3.6); ax.text(0, 3.25, 'Problem figures', fontsize=11); row(ax, 2, [('A', hx[0], 0), ('B', hx[1], 1), ('C', hx[2], 0), ('D', hx[3], 1)])
ax.text(0, 1.3, 'Answer figures', fontsize=11); row(ax, .05, [('1', hx[1], 1), ('2', None, 0), ('3', (hx[2][0], 0), 0), ('4', hx[2], 1), ('5', hx[4], 0)]); save(fig, ax, f'{D}/Q17_stem.png')
# Q20 triangles: corner of the right angle, black or lined
plt.rcParams['hatch.linewidth'] = 1.6
def tri(ax, x, y, cor, dark):
    ax.add_patch(Rectangle((x, y), 1, 1, fc='white', ec='black', lw=1.6)); P = {'bl': (.12, .12), 'br': (.88, .12), 'tl': (.12, .88), 'tr': (.88, .88)}; o = {'bl': ('br', 'tl'), 'br': ('bl', 'tr'), 'tl': ('bl', 'tr'), 'tr': ('tl', 'br')}[cor]
    ax.add_patch(Polygon([(x + P[c][0], y + P[c][1]) for c in (cor, *o)], fc='black' if dark else 'white', ec='black', lw=1.4, hatch=None if dark else ('////' if cor in ('tl', 'br') else '\\\\\\\\')))
fig, ax = new(5.4, 3.6); ax.text(0, 3.15, 'Question figures', fontsize=11); tri(ax, 0, 2, 'br', 1); note(ax, 1.2, 2.5, ':', 20); tri(ax, 1.4, 2, 'bl', 1); note(ax, 2.68, 2.5, ': :', 20); tri(ax, 2.95, 2, 'tr', 0); note(ax, 4.15, 2.5, ':', 20); note(ax, 4.55, 2.5, '?', 26)
ax.text(0, 1.45, 'Answer figures', fontsize=11)
for k, (c, d) in enumerate((('br', 0), ('tr', 0), ('bl', 1), ('tl', 0))): tri(ax, k * 1.1, .3, c, d); note(ax, k * 1.1 + .5, .08, str(k + 1), 14)
save(fig, ax, f'{D}/Q20_stem.png')
# Q25 Venn with key (coordinates of the printed figure)
def v25(out, sol):
    fig, ax = new(5.4, 2.9); T = [(107, -10), (107, -141), (246, -76)]
    if sol: c = Circle((89, -52), 52, fc='#f3c98b', ec='none'); ax.add_patch(c); c.set_clip_path(Rectangle((9, -170), 98, 104, transform=ax.transData))
    ax.add_patch(Circle((89, -52), 52.5, fc='none', ec='black', lw=1.8)); ax.add_patch(Rectangle((9, -170), 133, 104, fc='none', ec='black', lw=1.8)); ax.add_patch(Polygon(T, fc='none', ec='black', lw=1.8))
    for x, y, t in ((75, -84, 'W'), (121, -45, 'X'), (121, -82, 'Y'), (119, -118, 'Z')): note(ax, x, y, t, 13)
    ax.add_patch(Polygon([(270, -30), (270, -66), (306, -48)], fc='none', ec='black', lw=1.6)); ax.add_patch(Rectangle((270, -118), 35, 28, fc='none', ec='black', lw=1.6)); ax.add_patch(Ellipse((287, -152), 34, 25, fc='none', ec='black', lw=1.6))
    for y, t in ((-48, 'Politician'), (-104, 'Officer'), (-152, 'Farmer')): ax.text(322, y, t, fontsize=13, va='center')
    save(fig, ax, out)
v25(f'{D}/Q25_stem.png', 0); v25(f'{D}/Q25_sol.png', 1)
# Q61 bent line between parallels
def v61(out, sol):
    fig, ax = new(4.4, 3); T, B2 = (2.4, 2.4), (2.4, 0); d = 1.2 / math.tan(math.radians(50)); V = (2.4 - d, 1.2)
    seg(ax, (0, 2.4), (4.2, 2.4), lw=1.8); seg(ax, (0, 0), (4.2, 0), lw=1.8); seg(ax, T, V, lw=1.8); seg(ax, V, B2, lw=1.8)
    from matplotlib.patches import Arc
    ax.add_patch(Arc(T, .9, .9, theta1=180, theta2=230, lw=1.4)); ax.add_patch(Arc(B2, .9, .9, theta1=130, theta2=180, lw=1.4)); ax.add_patch(Arc(V, .8, .8, theta1=-50, theta2=50, lw=1.4))
    for x, y, t in ((-.2, 2.4, 'A'), (4.4, 2.4, 'B'), (-.2, 0, 'C'), (4.4, 0, 'D')): note(ax, x, y, t, 14)
    note(ax, 1.72, 2.12, 'α' if not sol else 'α = 50°' if 0 else 'α', 15); note(ax, 1.72, .28, 'β', 15)
    if sol: seg(ax, (0, 1.2), (4.2, 1.2), RED, 1.3, '--'); note(ax, V[0] + .62, 1.4, 'α', 13, RED); note(ax, V[0] + .62, 1.0, 'β', 13, RED); note(ax, 3.2, 1.75, 'θ = α + β', 13, BLUE); note(ax, 3.3, .65, 'α = 50°, β = 50°', 11, BLUE)
    else: note(ax, V[0] + .6, 1.2, 'θ', 15)
    save(fig, ax, out)
v61(f'{D}/Q61_stem.png', 0); v61(f'{D}/Q61_sol.png', 1)
def fin(fig, ax, out):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True); fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
X = ['0-30', '30-60', '60-90', '90-120', '120-150', '150-180', '180-210']; A = [0, 34, 100, 85, 30, 10, 0]; E = [0, 20, 65, 120, 95, 35, 0]
fig, ax = plt.subplots(figsize=(7, 4)); ax.plot(X, A, '-o', color='#1f4e9c', label='Weekday Frequency'); ax.plot(X, E, '--s', color='#c0392b', label='Weekend Frequency')
for k in range(1, 6): ax.text(k, A[k] + (5 if A[k] > E[k] else -11), str(A[k]), ha='center', color='#1f4e9c', fontsize=11); ax.text(k, E[k] + (5 if E[k] > A[k] else -11), str(E[k]), ha='center', color='#c0392b', fontsize=11)
ax.text(0, 5, '0', ha='center', fontsize=11); ax.text(6, 5, '0', ha='center', fontsize=11); ax.set_ylim(-4, 142); ax.set_yticks(range(0, 141, 20)); ax.set_xlabel('Time Spent in Mall (Minutes)'); ax.set_ylabel('Number of Visitors'); ax.set_title('Mall Store Footfall: Weekdays vs. Weekends', fontsize=12); ax.legend(frameon=False, fontsize=10); fin(fig, ax, f'{D}/Q64_stem.png')
X = ['0-5', '5-10', '10-15', '15-20', '20-25', '25-30', '30-35']; V = [3, 6, 9, 7, 11, 6, 8]; fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.bar(range(7), V, width=1, color='#9dc3e6', edgecolor='black')
for k, v in enumerate(V): ax.text(k, v + .25, str(v), ha='center', fontsize=11)
ax.set_xticks(range(7)); ax.set_xticklabels(X); ax.set_ylim(0, 12.8); ax.set_yticks(range(0, 13, 2)); ax.set_xlabel('Marks Interval'); ax.set_ylabel('Number of students'); ax.set_title('Number of Students', fontsize=12); fin(fig, ax, f'{D}/Q65_stem.png')
# ---- solution figures
fig, ax = new(3.6, 3.2); poly(ax, [(0, 0), (2, 0), (1, s3)]); seg(ax, (1, 0), (1, s3), RED, 1.5, '--'); note(ax, 1.27, .62, '12√3', 13, RED); note(ax, 1, -.17, 'a = 24 cm', 13, BLUE); note(ax, .3, .95, '24', 13, BLUE); save(fig, ax, f'{D}/Q55_sol.png')
fig, ax = new(6, 2.9); ax.add_patch(Wedge((0, 0), 1, 180, 360, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Ellipse((0, 0), 2, .4, fc='#eef4fc', ec='black', lw=1.3)); seg(ax, (0, 0), (1, 0), BLUE); note(ax, .5, .09, 'r', 13, BLUE); arrow(ax, 1.3, 0, 2, 0)
ax.add_patch(Polygon([(2.3, -1), (4.3, -1), (3.3, 1)], fc=FILL, ec='none')); ax.add_patch(Ellipse((3.3, -1), 2, .4, fc=FILL, ec='black', lw=1.3)); seg(ax, (2.3, -1), (3.3, 1)); seg(ax, (4.3, -1), (3.3, 1)); seg(ax, (3.3, -1), (3.3, 1), RED, 1.4, '--'); seg(ax, (3.3, -1), (4.3, -1), BLUE); note(ax, 3.75, -.9, 'r', 13, BLUE); note(ax, 3.05, -.2, 'h', 13, RED); note(ax, 4.6, .3, 'h = 2r', 13, RED); save(fig, ax, f'{D}/Q57_sol.png')
fig, ax = new(3.6, 3.4); circ(ax, (0, 0), 1); ax.add_patch(Wedge((0, 0), 1, 0, 60, fc='#9cc3ea', ec='black', lw=1.4)); ax.add_patch(Wedge((0, 0), 1, 0, 60, width=.03, fc=RED, ec=RED)); note(ax, .26, .13, '60°', 11); note(ax, .5, -.12, 'r = 42 cm', 11, BLUE); c = cp(30, 1.32); note(ax, c[0], c[1], '44 cm', 12, RED); save(fig, ax, f'{D}/Q58_sol.png')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1); a, b, p = cp(250), cp(290), cp(80); seg(ax, a, b, BLUE, 2); seg(ax, (0, 0), a); seg(ax, (0, 0), b); seg(ax, p, a, RED); seg(ax, p, b, RED); note(ax, 0, .1, 'O', 12); note(ax, 0, -.42, '40°', 12); note(ax, p[0] - .4, p[1] - .4, '20°', 12, RED); note(ax, p[0], p[1] + .12, 'P', 12); note(ax, a[0] - .08, a[1] - .1, 'A', 12); note(ax, b[0] + .08, b[1] - .1, 'B', 12); save(fig, ax, f'{D}/Q59_sol.png')
fig, ax = new(5.4, 3.2); ax.add_patch(Rectangle((0, 0), 36, 20, fc='white', ec='black', lw=1.4)); ax.add_patch(Rectangle((3, 3), 30, 14, fc=FILL, ec='black', lw=1.2, ls='--'))
for x, y in ((0, 0), (33, 0), (0, 17), (33, 17)): ax.add_patch(Rectangle((x, y), 3, 3, fc='#d9d9d9', ec='black', lw=1.2)); note(ax, x + 1.5, y + 1.5, '3', 10)
note(ax, 18, 5, '30 cm', 12, BLUE); note(ax, 6.2, 10, '14 cm', 12, BLUE); note(ax, 18, 10.5, 'base of the box', 12); note(ax, 18, -1.6, '36 cm', 12); note(ax, -2.6, 10, '20 cm', 12); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(4.4, 2.8); ax.add_patch(Wedge((0, 0), 15, 180, 360, width=5, fc=FILL, ec='black', lw=1.4)); seg(ax, (0, 0), (10, 0), BLUE); seg(ax, (0, 0), cp(245, 15), RED); note(ax, 5, 1, '10 cm', 11, BLUE); c = cp(245, 6); note(ax, c[0] - 3, c[1], '15 cm', 11, RED); note(ax, 12.5, 1.1, 'rim', 11); note(ax, -12.5, 1.1, 'rim', 11); save(fig, ax, f'{D}/Q62_sol.png')
fig, ax = new(5.6, 3); cylinder(ax, 0, 0, 1, 2.6, 'r = 4', 'h = 14'); arrow(ax, 2.4, 1.3, 3.3, 1.3)
for k in range(6): ax.add_patch(Circle((3.9 + (k % 3) * .85, .85 + (k // 3) * .9), .36, fc=FILL, ec='black', lw=1.2))
note(ax, 4.75, 2.35, '21 spheres, r = 2 cm', 11, RED); save(fig, ax, f'{D}/Q63_sol.png')
fig, ax = new(3.4, 3.5); circ(ax, (0, 0), 1); a, b, c = cp(150), cp(90), cp(30); poly(ax, [(0, 0), a, b, c]); seg(ax, (0, 0), b); seg(ax, a, c, RED, 1.8); labels(ax, [(a[0] - .1, a[1] + .06, 'A'), (0, 1.12, 'B'), (c[0] + .1, c[1] + .06, 'C'), (0, -.13, 'O')]); note(ax, -.13, .2, '60°', 9); note(ax, .13, .2, '60°', 9); note(ax, 0, -.4, 'AC = 12 cm', 10, RED); note(ax, 0, -.6, 'OA = AB = BC = 4√3 cm', 10, BLUE); save(fig, ax, f'{D}/Q66_sol.png')
fig, ax = new(5.4, 4); d, R1, r1 = 12, 10, 6; t = math.degrees(math.acos((R1 - r1) / d)); P, Q = cp(t, R1), (d + cp(t, r1)[0], cp(t, r1)[1]); circ(ax, (0, 0), R1); circ(ax, (d, 0), r1); seg(ax, P, Q, RED, 1.8); seg(ax, (0, 0), P, BLUE); seg(ax, (d, 0), Q, BLUE); seg(ax, (0, 0), (d, 0)); m = cp(t, R1 - r1); seg(ax, (d, 0), m, ls='--', lw=1.1)
note(ax, 5.5, -1, '12 cm', 11); note(ax, P[0] / 2 - 1.3, P[1] / 2 + .8, '10', 12, BLUE); note(ax, Q[0] - 1.6, Q[1] / 2 + .8, '6', 12, BLUE); note(ax, (P[0] + Q[0]) / 2 + 1, (P[1] + Q[1]) / 2 + 1.1, '8√2 cm', 12, RED); save(fig, ax, f'{D}/Q67_sol.png')
fig, ax = new(5.6, 3.4); cylinder(ax, 0, 0, 1, 3, 'r = 6', '18'); arrow(ax, 2.4, 1.5, 3.2, 1.5)
for y in (-.35, .95, 2.25):
    ax.add_patch(Rectangle((3.8, y), 2, .85, fc=FILL, ec='none')); ax.add_patch(Ellipse((4.8, y), 2, .5, fc=FILL, ec='black', lw=1.2)); ax.add_patch(Rectangle((3.8, y), 2, .85, fc=FILL, ec='none')); ax.add_patch(Ellipse((4.8, y + .85), 2, .5, fc='#f3c98b' if y < 2 else '#eef4fc', ec='black', lw=1.2)); seg(ax, (3.8, y), (3.8, y + .85)); seg(ax, (5.8, y), (5.8, y + .85))
note(ax, 7.2, 1.5, '4 new\ncircles', 12, RED); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(4.4, 3.6); A, B3, C, E2 = (0, 0), (3, 0), (4.2, 1), (1.2, 1); O = (2.1, .5); T = (2.1, 3.3); M = (3.6, .5); poly(ax, [A, B3, C, E2], '#eef4fc'); poly(ax, [B3, C, T], FILL)
for q in (A, B3, C): seg(ax, q, T)
seg(ax, E2, T, ls='--', lw=1); seg(ax, O, T, RED, 1.3, '--'); seg(ax, O, M, BLUE, 1.5); seg(ax, T, M, BLUE, 1.5); note(ax, 3.2, .68, '60°', 10); note(ax, 2.6, .35, 'a/2', 12, BLUE); note(ax, 3.35, 2, 'slant = a', 11, BLUE); note(ax, 1.9, 1.6, 'H', 12, RED); note(ax, 1.5, -.22, 'a', 13); save(fig, ax, f'{D}/Q69_sol.png')
fig, ax = new(3.8, 3.5); ho = [cp(60 * k, 50 / (s3 / 2)) for k in range(6)]; hi_ = [cp(60 * k, 30 / (s3 / 2)) for k in range(6)]; poly(ax, ho); poly(ax, hi_, 'white'); seg(ax, (0, 0), (0, -30), BLUE, 1.6); seg(ax, (0, 0), cp(30, 50), RED, 1.6); note(ax, 9, -15, '30 m', 11, BLUE); note(ax, 14, 17, '50 m', 11, RED); ax.plot(0, 0, 'ko', ms=4); note(ax, 0, 40, 'floor left', 11); note(ax, -14, 0, 'stage', 11); save(fig, ax, f'{D}/Q72_sol.png')
