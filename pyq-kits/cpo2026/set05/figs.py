# Figures of set05 (25 Nov 2026 Shift 3): everything is redrawn, no pictures of the PDF are needed.  python3 set05/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
D = os.path.join(H, 'fig'); G = '#c9c9c9'; s3 = 3 ** .5
cp = lambda d, r=1: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
# Q9 Venn (coordinates of the printed figure, y turned)
def v9(out, sol):
    fig, ax = new(4.2, 3.8)
    if sol: c = Circle((84, -186), 82, fc='#f3c98b', ec='none'); ax.add_patch(c); c.set_clip_path(Rectangle((43, -400), 260, 188, transform=ax.transData))
    circ(ax, (84, -186), 82, lw=1.8); ax.add_patch(Polygon([(15, -144), (208, -144), (208, -338)], fc='none', ec='black', lw=1.8)); ax.add_patch(Rectangle((43, -395), 257, 183, fc='none', ec='black', lw=1.8))
    for x, y, t in ((108, -176, 8), (187, -166, 34), (31, -195, 50), (70, -237, 44), (126, -231, 6), (178, -265, 16), (124, -348, 30)): note(ax, x, y, str(t), 15)
    save(fig, ax, out)
v9(f'{D}/Q9_stem.png', 0); v9(f'{D}/Q9_sol.png', 1)
# Q10: bar, two arrows (dark = which arrow has the dark tail: 'u' or 'd'), crown with hexagon; m = mirrored, inv = crown upside down
def f10(out, dark, m=0, inv=0):
    fig, ax = new(2.3, 2); X = lambda x: 3 - x if m else x
    P = lambda pts, fc='white', lw=2: ax.add_patch(Polygon([(X(a), b) for a, b in pts], fc=fc, ec='black', lw=lw))
    ax.add_patch(Rectangle((0, 0), 3, 2.5, fc='white', ec='black', lw=2)); P([(.35, .3), (.6, .3), (.6, 2.15), (.35, 2.15)])
    for y, k in ((1.7, 'u'), (.7, 'd')):
        P([(.6, y - .08), (.95, y - .08), (.95, y - .19), (1.4, y), (.95, y + .19), (.95, y + .08), (.6, y + .08)])
        if k == dark: P([(.6, y - .08), (.8, y - .08), (.8, y + .08), (.6, y + .08)], 'black', 1)
    Y = lambda y: 2.4 - y if inv else y
    ax.add_patch(Polygon([(X(1.55), Y(1.6)), (X(1.55), Y(.8)), (X(2.5), Y(.8)), (X(2.5), Y(1.6)), (X(2.03), Y(.8))], fc='none', ec='black', lw=2)); c = (X(2.03), Y(1.45))
    ax.add_patch(Polygon([(c[0] + .22 * math.sin(math.radians(60 * k)), c[1] + .22 * math.cos(math.radians(60 * k))) for k in range(6)], fc='black')); save(fig, ax, out)
f10(f'{D}/Q10_stem.png', 'u'); f10(f'{D}/Q10_opt1.png', 'd'); f10(f'{D}/Q10_opt2.png', 'd', 0, 1); f10(f'{D}/Q10_opt3.png', 'd', 1); f10(f'{D}/Q10_opt4.png', 'u', 1)
# Q11: triangle of side 2, folds along the middle triangle; hole near its upper left corner
A, B, C, L, Rr, M = (1, s3), (0, 0), (2, 0), (.5, s3 / 2), (1.5, s3 / 2), (1, 0); hole = (.7, s3 / 2 - .13)
def refl(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy); f = (a[0] + t * dx, a[1] + t * dy); return (2 * f[0] - p[0], 2 * f[1] - p[1])
H4 = [hole, refl(hole, L, Rr), refl(hole, L, M), refl(hole, Rr, M)]
def pan(ax, dx, shade, dash, arr=None, h=()):
    s = lambda p: (p[0] + dx, p[1]); ax.add_patch(Polygon([s(A), s(B), s(C)], fc='white', ec='black', lw=1.6)); ax.add_patch(Polygon([s(p) for p in shade], fc=G, ec='none')); ax.add_patch(Polygon([s(A), s(B), s(C)], fc='none', ec='black', lw=1.6))
    for p, q in dash: seg(ax, s(p), s(q), ls='--', lw=1.5)
    if arr: ax.add_patch(FancyArrowPatch(s(arr[0]), s(arr[1]), arrowstyle='-|>', mutation_scale=14, lw=1.5, color='black'))
    for p in h: ax.add_patch(Circle(s(p), .055, fc='white', ec='black', lw=1.4, zorder=5))
fig, ax = new(7.4, 1.7)
pan(ax, 0, [A, B, C], [(L, Rr)], ((1, 1.1), (1, .55))); pan(ax, 2.6, [B, C, Rr, L], [(L, Rr), (L, M)], ((.5, .3), (1.05, .62))); pan(ax, 5.2, [L, Rr, C, M], [(L, Rr), (L, M), (Rr, M)], ((1.5, .3), (.95, .62))); pan(ax, 7.8, [L, Rr, M], [(L, Rr), (L, M), (Rr, M)], None, [hole]); save(fig, ax, f'{D}/Q11_stem.png')
near = lambda p, q, t: (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])); g = (1, s3 / 3)
O = {1: [hole, H4[1], refl(H4[2], A, M), near(B, g, .22)], 2: [hole, near(A, g, .24), near(B, g, .22), near(C, g, .22)], 3: [hole, H4[1], H4[2], (1.36, .38)], 4: H4}
for k, h in O.items(): fig, ax = new(1.9, 1.7); pan(ax, 0, [A, B, C], [], None, h); save(fig, ax, f'{D}/Q11_opt{k}.png')
fig, ax = new(3, 2.7); pan(ax, 0, [A, B, C], [(L, Rr), (L, M), (Rr, M)], None, H4)
for p in H4[1:]: seg(ax, hole, p, RED, 1.1, ':')
save(fig, ax, f'{D}/Q11_sol.png')
# Q19 dice (view on an edge); numbers follow the faces
def die(ax, x, top, lf, rt):
    a = (x, 0); u, v = (-.87, .5), (.87, .5); h = 1; p = lambda i, j, k: (x + i * u[0] + j * v[0], i * u[1] + j * v[1] + k * h)
    for f in ([p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)], [p(0, 0, 0), p(0, 1, 0), p(0, 1, 1), p(0, 0, 1)], [p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)]): ax.add_patch(Polygon(f, fc='white', ec='black', lw=1.7))
    note(ax, x - .435, .75, lf, 19); note(ax, x + .435, .75, rt, 19); note(ax, x, 1.5, top, 19)
fig, ax = new(4.4, 2.3); die(ax, 0, '1', '2', '6'); die(ax, 2.5, '3', '2', '5'); save(fig, ax, f'{D}/Q19_stem.png')
# Q24 Venn with key
def v24(out, sol):
    fig, ax = new(5.6, 3)
    if sol: c = Circle((146, -187), 50, fc='#f3c98b', ec='none'); ax.add_patch(c); c.set_clip_path(Polygon([(92, -74), (10, -206), (176, -206)], transform=ax.transData))
    circ(ax, (146, -187), 50, lw=1.8); ax.add_patch(Polygon([(92, -74), (10, -206), (176, -206)], fc='none', ec='black', lw=1.8)); ax.add_patch(Rectangle((149, -233), 99, 99, fc='none', ec='black', lw=1.8))
    for x, y, t in ((72, -172, 'X'), (124, -172, 'Y'), (177, -165, 'M'), (157, -195, 'O'), (134, -221, 'Z')): note(ax, x, y, t, 13)
    ax.add_patch(Polygon([(285, -101), (268, -134), (301, -134)], fc='none', ec='black', lw=1.6)); ax.add_patch(Rectangle((269, -187), 32, 27, fc='none', ec='black', lw=1.6)); ax.add_patch(Ellipse((285, -219), 32, 25, fc='none', ec='black', lw=1.6))
    for y, t in ((-119, 'DC'), (-173, 'SP'), (-219, 'ADC')): ax.text(316, y, t, fontsize=13, va='center')
    save(fig, ax, out)
v24(f'{D}/Q24_stem.png', 0); v24(f'{D}/Q24_sol.png', 1)
# Q25 three positions of a die
def bx(ax, x, top, fr, sd):
    w, h, d = 1.5, 1.2, .42; ax.add_patch(Rectangle((x, 0), w, h, fc='white', ec='black', lw=1.7)); ax.add_patch(Polygon([(x, h), (x + d, h + d), (x + w + d, h + d), (x + w, h)], fc='white', ec='black', lw=1.7)); ax.add_patch(Polygon([(x + w, 0), (x + w + d, d), (x + w + d, h + d), (x + w, h)], fc='white', ec='black', lw=1.7))
    note(ax, x + w / 2, h / 2, fr, 16); note(ax, x + w / 2 + d / 2, h + d / 2, top, 14); note(ax, x + w + d / 2, h / 2 + d / 2, sd, 13)
fig, ax = new(6.6, 2)
for x, t in ((0, ('55', '88', '11')), (2.6, ('99', '11', '22')), (5.2, ('77', '22', '99'))): bx(ax, x, *t)
save(fig, ax, f'{D}/Q25_stem.png')
def fin(fig, ax, out):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True); fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
X = ['140-149', '150-159', '160-169', '170-179', '180-189']; V = [4, 12, 18, 9, 3]; fig, ax = plt.subplots(figsize=(6.2, 3.8)); ax.plot(X, V, '-o', color='#1f4e9c')
for k, v in enumerate(V): ax.text(k, v + .9, str(v), ha='center', fontsize=11)
ax.set_ylim(0, 21); ax.set_yticks(range(0, 21, 2)); ax.set_xlabel('Height range (cm)'); ax.set_ylabel('Number of students'); fin(fig, ax, f'{D}/Q62_stem.png')
X = ['0-24', '25-49', '50-74', '75-99', '100-124']; V = [5, 12, 15, 6, 2]; fig, ax = plt.subplots(figsize=(6.2, 3.8)); ax.bar(range(5), V, width=1, color='#9dc3e6', edgecolor='black')
for k, v in enumerate(V): ax.text(k, v + .3, str(v), ha='center', fontsize=11)
ax.set_xticks(range(5)); ax.set_xticklabels(X); ax.set_ylim(0, 17); ax.set_yticks(range(0, 17, 2)); ax.set_xlabel('Sales transactions in a day'); ax.set_ylabel('Number of days'); ax.set_title('Daily Sales Transactions in a Small Shop', fontsize=12); fin(fig, ax, f'{D}/Q65_stem.png')
# ---- solution figures
fig, ax = new(3.2, 3.2); circ(ax, (0, 0), 1); c = cp(115); poly(ax, [(-1, 0), (1, 0), c]); ax.plot(0, 0, 'ko', ms=4); labels(ax, [(-1.13, 0, 'A'), (1.13, 0, 'B'), (c[0] - .05, c[1] + .13, 'C'), (0, -.14, 'O')]); note(ax, c[0] + .04, c[1] - .27, '90°', 12, RED); save(fig, ax, f'{D}/Q51_sol.png')
fig, ax = new(3.8, 3.4); P = [(0, 0), (6, 0), (3, 3 * s3)]; poly(ax, P)
for p, q in ((P[0], (4.5, 1.5 * s3)), (P[1], (1.5, 1.5 * s3)), (P[2], (3, 0))): seg(ax, p, q, BLUE)
ax.plot(3, s3, 'o', color=RED); note(ax, 4.15, s3 - .12, 'G = H', 13, RED); note(ax, 3, -.4, '6', 12); save(fig, ax, f'{D}/Q52_sol.png')
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 1); a, b = cp(225), cp(315); poly(ax, [(0, 0), a, b]); m = (0, a[1]); seg(ax, (0, 0), m, RED, 1.6); note(ax, .2, -.4, '8 cm', 11, RED); note(ax, -.5, -.3, 'r', 14, BLUE); note(ax, .5, -.3, 'r', 14, BLUE); note(ax, -.13, -.28, '45°', 9); note(ax, 0, .12, 'O', 12); ax.add_patch(Rectangle((0, a[1]), .08, .08, fc='none', ec='black')); save(fig, ax, f'{D}/Q54_sol.png')
# Q55: PA = 12, PB = 8, PC = 18 drawn to scale; angle APC = 40 deg
ang = 40; Pp = (0, 0); Bb, Cc = (8, 0), (18, 0); Aa = cp(ang, 12)
ox = 13; oy = (Aa[0] ** 2 + Aa[1] ** 2 - 2 * ox * Aa[0] - (64 - 2 * ox * 8)) / (2 * Aa[1]); r = math.dist((ox, oy), Bb)
fig, ax = new(5.6, 4); circ(ax, (ox, oy), r); seg(ax, Pp, Cc); seg(ax, Pp, cp(ang, 15)); seg(ax, Aa, Bb); t = 3 / 5; Dd = (Aa[0] + t * (Bb[0] - Aa[0]), Aa[1] + t * (Bb[1] - Aa[1])); seg(ax, Pp, (Dd[0] * 1.35, Dd[1] * 1.35), RED); ax.plot(*Dd, 'o', color=RED)
labels(ax, [(-.7, -.5, 'P'), (Aa[0] - .5, Aa[1] + .9, 'A'), (8, -.9, 'B'), (18.7, -.6, 'C'), (Dd[0] + .9, Dd[1] - .5, 'D')]); note(ax, 3.9, 4.6, '12', 13, BLUE); note(ax, 4.6, -.8, '8', 13, BLUE); note(ax, 13.5, -.8, 'PC = 18', 11); save(fig, ax, f'{D}/Q55_sol.png'); print('tangent check', abs((Aa[0] * (ox - Aa[0]) + Aa[1] * (oy - Aa[1]))) < 1e-6)
fig, ax = new(3.4, 3.2); hx = [cp(60 * k) for k in range(6)]
for n in range(5): ax.add_patch(Polygon(hx, fc=[FILL, '#eef4fc'][n % 2], ec='black', lw=1.3)); hx = [((hx[k][0] + hx[(k + 1) % 6][0]) / 2, (hx[k][1] + hx[(k + 1) % 6][1]) / 2) for k in range(6)]
note(ax, 0, 0, '...', 13); save(fig, ax, f'{D}/Q56_sol.png')
fig, ax = new(4.8, 3); d = (4.6, 1.3); T = [(0, 0), (2, 0), (0, 2.4)]; U = [(x + d[0], y + d[1]) for x, y in T]
poly(ax, [T[1], U[1], U[2], T[2]], '#eef4fc'); poly(ax, T); seg(ax, T[0], U[0], ls='--', lw=1); seg(ax, U[0], U[1], ls='--', lw=1); seg(ax, U[0], U[2], ls='--', lw=1); note(ax, 1, -.3, '5', 13, BLUE); note(ax, -.3, 1.2, '12', 13, BLUE); note(ax, 1.4, 1.35, '13', 13, RED); note(ax, 4.7, .3, '10 cm', 12, BLUE); save(fig, ax, f'{D}/Q59_sol.png')
fig, ax = new(3.6, 3.2); ax.add_patch(Wedge((0, 0), 1, 15, 165, fc=FILL, ec='black', lw=1.5)); p, q = cp(15, .5), cp(165, .5); note(ax, p[0] + .03, p[1] - .13, '12 cm', 11, BLUE); note(ax, q[0] - .03, q[1] - .13, '12 cm', 11, BLUE); note(ax, 0, .2, '150°', 12); note(ax, 0, 1.12, 'arc = 31.4 cm', 12, RED); save(fig, ax, f'{D}/Q69_sol.png')
fig, ax = new(3.8, 3.4); cone(ax, 0, 1.6, 1.68 * 1.3, '', '', '21'); note(ax, .8, -.22, 'r = 20', 11, BLUE); note(ax, 1.3, 1.3, '29', 13, RED); save(fig, ax, f'{D}/Q70_sol.png')
rtri(f'{D}/Q71_sol.png', 24, 7, '24 cm', '7 cm', '25 cm', (5, 2.4))
fig, ax = new(6, 2.4); poly(ax, [(0, 0), (4, 0), (5, 2.13), (1, 2.13)]); seg(ax, (1, 0), (1, 2.13), RED, 1.4, '--'); poly(ax, [(6.4, 0), (10.4, 0), (10.4, 2.13), (6.4, 2.13)]); note(ax, 1.75, 1, '8 cm', 12, RED); note(ax, 2, -.32, '15 cm', 12, BLUE); note(ax, 8.4, -.32, '15 cm', 12, BLUE); note(ax, 8.4, 1, 'h = 8 cm', 12, RED); save(fig, ax, f'{D}/Q74_sol.png')
