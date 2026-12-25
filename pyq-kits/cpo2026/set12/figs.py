# Figures of set12 (2 Dec 2026 Shift 1).  python3 set12/figs.py [folder with the pictures of the PDF: pdfimages -p -j x.pdf FOLDER/i]
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
from cutlib import pic, stack
from PIL import Image
D = os.path.join(H, 'fig'); R = sys.argv[1] if len(sys.argv) > 1 else None
def strip(o, fr, out, q=None):      # answer strip o gets the labels (1), (2).. at the fractions fr of its width
    o2 = Image.new('L', (o.width, o.height + 50), 255); o2.paste(o, (0, 0)); y0 = q.height + 24 if q else 0
    stack([q, o2] if q else [o2], out, labels=[(o.width * f, y0 + o.height + 18, f'({k + 1})') for k, f in enumerate(fr)])
if R:
    i = lambda n: f'{R}/i-{n}.jpg'
    pic(i('006-063'), (0, 58, 230, 245), f'{D}/Q11_stem.png', up=3, blur=1)
    for k, n in enumerate(('007-085', '007-086', '007-087', '007-088'), 1): pic(i(n), None, f'{D}/Q11_opt{k}.png', up=3, blur=1)
    stack([pic(i('008-100'), (0, 92, 280, 215), None), pic(i('008-100'), (0, 240, 370, 367), None)], f'{D}/Q14_stem.png')
    stack([pic(i('010-138'), (0, 92, 340, 168), None), pic(i('010-138'), (0, 195, 340, 303), None)], f'{D}/Q18_stem.png')
    pic(i('010-139'), (0, 60, 150, 162), f'{D}/Q19_stem.png', up=3)
    for k, n in enumerate(('010-145', '010-146', '010-147', '010-148'), 1): pic(i(n), None, f'{D}/Q19_opt{k}.png', up=3, blur=1)
    strip(pic(i('011-156'), (0, 50, 500, 173), None, lo=90, hi=215), (.13, .355, .59, .85), f'{D}/Q21_stem.png')
    a = pic(i('011-157'), (10, 54, 297, 129), None, up=3, blur=1, lo=130, hi=225); b = pic(i('011-157'), (298, 54, 600, 129), None, up=3, blur=1, lo=130, hi=225)
    strip(b, (.13, .375, .625, .87), f'{D}/Q22_stem.png', a)
# Q20 - Venn diagrams redrawn
def venn(k, cs):
    fig, ax = new(2.2, 2.2)
    for x, y, r in cs: ax.add_patch(Circle((x, y), r, fc='none', ec='black', lw=1.8))
    save(fig, ax, f'{D}/Q20_opt{k}.png')
venn(1, [(0, 0, 1), (1.45, 0, 1), (2.9, 0, 1)]); venn(2, [(0, 0, 2), (-.55, 0, .95), (.55, 0, .95)]); venn(3, [(-.65, .55, 1.1), (.65, .55, 1.1), (0, -.55, 1.1)]); venn(4, [(0, 0, 2), (0, 0, 1.25), (0, 0, .55)])
# Q25 - hexagon redrawn, and the two slanting lines marked for the solution
def hexa(out, sol):
    fig, ax = new(4, 4.2); s = 3 ** .5; T, UR, LR, B, LL, UL = (0, 2), (s, 1), (s, -1), (0, -2), (-s, -1), (-s, 1); k = .7
    m = lambda p, q: (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])); a, b, c, d = m(T, UL), m(T, UR), m(B, LL), m(B, LR)
    for p, q in ((T, UR), (UR, LR), (LR, B), (B, LL), (LL, UL), (UL, T), (a, b), (c, d), (a, c), (b, d), (UL, UR), (LL, LR)): ax.plot([p[0], q[0]], [p[1], q[1]], 'k', lw=1.7)
    for p, q in ((T, LR), (UL, B)): ax.plot([p[0], q[0]], [p[1], q[1]], color='#c0392b' if sol else 'black', lw=2.2 if sol else 1.7)
    if sol: note(ax, .97, .8, '11', 14, '#c0392b'); note(ax, -.97, -.8, '11', 14, '#c0392b'); note(ax, 0, -2.4, '8 + 11 + 11 = 30', 13, BLUE)
    save(fig, ax, out)
hexa(f'{D}/Q25_stem.png', 0); hexa(f'{D}/Q25_sol.png', 1)
def fin(fig, ax, out):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    fig.savefig(out, dpi=150, bbox_inches='tight', pad_inches=.15, facecolor='white'); plt.close(fig)
# Q62 histogram (equal bar widths as printed)
X = ['8–9', '9–13', '13–18', '18–24', '24–31', '31–40', '40–50']; V = [14, 20, 15, 20, 10, 12, 9]; fig, ax = plt.subplots(figsize=(6.8, 3.8)); ax.bar(range(7), V, width=1, color='#9dc3e6', edgecolor='black')
for k, v in enumerate(V): ax.text(k, v + .4, str(v), ha='center', fontsize=11)
ax.set_xticks(range(7)); ax.set_xticklabels(X); ax.set_ylim(0, 25); ax.set_xlabel('Time (in minutes)'); ax.set_ylabel('Number of employees'); fin(fig, ax, f'{D}/Q62_stem.png')
# Q64 frequency polygons
X = ['0–15', '15–30', '30–45', '45–60', '60–75', '75–90', '90–105']; wi = [0, 20, 40, 85, 50, 22, 0]; su = [0, 35, 58, 42, 18, 7, 0]; fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(X, wi, '-o', color='#1f4e9c', label='Winter'); ax.plot(X, su, '--s', color='#c0392b', label='Summer')
for k in range(7):
    ax.text(k, wi[k] + (3 if wi[k] >= su[k] else -7), str(wi[k]), ha='center', fontsize=10, color='#1f4e9c')
    if su[k]: ax.text(k - (.15 if k == 3 else 0), su[k] + (3 if su[k] > wi[k] else -7), str(su[k]), ha='center', fontsize=10, color='#c0392b')
ax.set_ylim(-8, 95); ax.set_yticks(range(0, 91, 10)); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_xlabel('Patient wait time (minutes)'); ax.set_ylabel('Number of patients'); ax.tick_params(labelsize=10); ax.legend(frameon=False); fin(fig, ax, f'{D}/Q64_stem.png')
# Q65 bar diagram
L = ['Red', 'Blue', 'Green', 'Yellow', 'Purple']; V = [50, 60, 40, 80, 70]; fig, ax = plt.subplots(figsize=(6, 3.8)); ax.bar(L, V, width=.45, color=['#d9534f', '#4f81bd', '#6aa84f', '#f1c232', '#8e7cc3'])
for k, v in enumerate(V): ax.text(k, v + 1.5, str(v), ha='center', fontsize=11)
ax.set_ylim(0, 90); ax.set_yticks(range(0, 91, 10)); ax.grid(axis='y', color='#ccc', lw=.7); ax.set_axisbelow(True); ax.set_title('Frequency (count of votes)', fontsize=12); fin(fig, ax, f'{D}/Q65_stem.png')
pie(f'{D}/Q66_stem.png', [('Canal', 45), ('Tube Well', 30), ('Tank', 15), ('Rainwater Harvesting', 10)], 'Water usage (%)')
# ---- solution figures
fig, ax = new(4, 3.7); s = 4; h = s * 3 ** .5 / 2; g = (2, h / 3); P = [(0, 0), (4, 0), (2, h)]; ax.add_patch(Polygon(P, fc=FILL, ec='black', lw=1.4)); ax.add_patch(Circle(g, 2 * h / 3, fc='none', ec='#999', lw=1.1))
for p, q in ((P[0], (3, h / 2)), (P[1], (1, h / 2)), (P[2], (2, 0))): ax.plot([p[0], q[0]], [p[1], q[1]], color=BLUE, lw=1.1)
ax.plot(*g, 'o', color='#c0392b'); note(ax, 2.55, h / 3 - .05, 'G = O', 12, '#c0392b'); save(fig, ax, f'{D}/Q52_sol.png')
fig, ax = new(4.8, 3.9); ax.add_patch(Rectangle((0, 0), 7.5, 6, fc='#d9c8a5', ec='black', lw=1.4)); ax.add_patch(Rectangle((.5, .5), 6.5, 5, fc='white', ec='black', lw=1.3)); dim(ax, 0, -.35, 7.5, -.35, '15', off=(0, -.35)); dim(ax, .5, 3.6, 7, 3.6, '13', off=(0, .35)); dim(ax, -.35, 0, -.35, 6, '12', off=(-.45, 0)); dim(ax, 1.2, .5, 1.2, 5.5, '10', off=(.45, -1)); note(ax, 7.25, 5.75, '1', 11, BLUE); save(fig, ax, f'{D}/Q58_sol.png')
fig, ax = new(4.4, 3.6); A, B, C = (0, 0), (4, 0), (0, 3); I = (1, 1); ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.4)); ax.plot([B[0], I[0], C[0]], [B[1], I[1], C[1]], color=BLUE, lw=1.4); ax.add_patch(Rectangle((0, 0), .28, .28, fc='none', ec='black'))
for (x, y), t in (((-.2, -.2), 'A'), ((4.2, -.15), 'B'), ((-.2, 3.1), 'C'), ((.8, .78), 'I')): note(ax, x, y, t, 13)
note(ax, 1.42, 1.32, '135°', 11, BLUE); note(ax, .62, .38, '90°', 10); save(fig, ax, f'{D}/Q60_sol.png')
fig, ax = new(3.8, 4); hx = [(math.cos(math.radians(60 * k)) * 1.6, math.sin(math.radians(60 * k)) * .6) for k in range(6)]; hh = 2.8
for k in (3, 4, 5): p, q = hx[k], hx[(k + 1) % 6]; ax.add_patch(Polygon([p, q, (q[0], q[1] + hh), (p[0], p[1] + hh)], fc=[FILL, '#eef4fc', '#c7d9f1'][k - 3], ec='black', lw=1.3))
ax.add_patch(Polygon([(x, y + hh) for x, y in hx], fc='#eef4fc', ec='black', lw=1.3)); note(ax, 0, -.8, 'a', 14, BLUE); dim(ax, 1.95, 0, 1.95, hh, 'h', off=(.3, 0)); save(fig, ax, f'{D}/Q61_sol.png')
fig, ax = new(6, 3.2); ax.add_patch(Polygon([(-4.5, 0), (0, 2.1), (4.5, 0), (0, -2.1)], fc=FILL, ec='black', lw=1.4)); ax.add_patch(Polygon([(-2.1, 0), (0, 2.1), (2.1, 0), (0, -2.1)], fc='#f3c98b', ec='black', lw=1.4)); ax.plot([0, 0], [-2.1, 2.1], color=BLUE); ax.plot([-4.5, 4.5], [0, 0], 'k--', lw=.9); note(ax, .5, .9, '42', 12, BLUE); note(ax, -3.1, .25, '90', 12); save(fig, ax, f'{D}/Q68_sol.png')
fig, ax = new(5.6, 3.2); cone(ax, 0, 1.2, 2.08, '', ''); note(ax, 0, -.62, 'r', 13, BLUE); note(ax, 1.15, 1.2, 'l = 2r', 12, BLUE); ax.add_patch(Wedge((4.2, 0), 1.2, 0, 180, fc=FILL, ec='black', lw=1.3)); ax.add_patch(Ellipse((4.2, 0), 2.4, .6, fc=FILL, ec='black', lw=1.2)); ax.plot([4.2, 5.4], [0, 0], color=BLUE); note(ax, 4.8, -.55, 'r', 13, BLUE); save(fig, ax, f'{D}/Q70_sol.png')
fig, ax = new(5, 3.6); B, C = (0, 0), (3.5, 0); Dp = (2, 0)
c, b = 4 * .8, 3 * .8; x = (c * c - b * b + 3.5 ** 2) / 7; A = (x, (c * c - x * x) ** .5); ax.add_patch(Polygon([A, B, C], fc=FILL, ec='black', lw=1.4)); ax.plot([A[0], 2], [A[1], 0], color='#c0392b', lw=1.5)
for (x, y), t in (((A[0], A[1] + .2), 'A'), ((-.2, -.15), 'B'), ((3.7, -.15), 'C'), ((2, -.25), 'D = E')): note(ax, x, y, t, 13)
note(ax, .9, -.2, '4', 12, BLUE); note(ax, 2.9, -.2, '3', 12, BLUE); note(ax, .85, 1.35, '4k', 12, BLUE); note(ax, 3.2, 1.2, '3k', 12, BLUE); save(fig, ax, f'{D}/Q71_sol.png')
fig, ax = new(5, 3.2); ax.add_patch(Polygon([(0, 0), (4.5, 0), (4.5, 4.5 / 3 ** .5)], fc=FILL, ec='black', lw=1.4)); ax.add_patch(Rectangle((4.22, 0), .28, .28, fc='none', ec='black')); note(ax, .85, .2, '30°', 12); dim(ax, 0, -.3, 4.5, -.3, '30 m', off=(0, -.28)); note(ax, 5.15, 1.3, r'$10\sqrt{3}$ m', 12, BLUE); save(fig, ax, f'{D}/Q75_sol.png')
