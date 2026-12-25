# Figures of set02 (9 Dec 2025 Shift 2): everything is redrawn, no pictures of the PDF are needed.  python3 set02/figs.py
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'tools'))
from solfig import *
D = os.path.join(H, 'fig'); s3 = 3 ** .5; os.makedirs(D, exist_ok=True); F = lambda n: f'{D}/Q{n}.png'
# Q10: strip + wide rectangle + circle + star; the options are windows of the same drawing, wrong ones with extra lines
TP, RT, BT, LF = (.03, 1.16), (1.16, 0), (.03, -1.16), (-1.1, 0); IN = [(-.28, .28), (.33, .28), (.33, -.28), (-.28, -.28)]
def q10(ax, lw, rect=True, strip=((-.28, .33), -1.85, 2.38), lower=True, clip=None):
    n0 = len(ax.lines); (xa, xb), y0, y1 = strip
    L(ax, (xa, y0), (xa, y1), (xb, y1), (xb, y0), (xa, y0), lw=lw)
    if rect: L(ax, (-1.61, 0), (-1.61, 1.53), (1.67, 1.53), (1.67, 0), (-1.61, 0), lw=lw)
    L(ax, *[(.03 + 1.31 * math.cos(t * math.pi / 180), 1.27 * math.sin(t * math.pi / 180)) for t in range(0, 361, 2)], lw=lw)
    L(ax, LF, TP, RT, BT, LF, lw=lw); L(ax, TP, IN[0], LF, IN[3], BT, IN[2], RT, IN[1], TP, lw=lw)
    if clip:
        p = Polygon(clip, fc='none', ec='none'); ax.add_patch(p); [l.set_clip_path(p) for l in ax.lines[n0:]]
def win(ax, x0, x1, y0, y1): ax.set_xlim(x0 - .1, x1 + .1); ax.set_ylim(y0 - .1, y1 + .1)
def out(fig, n): fig.savefig(F(n), dpi=150, bbox_inches='tight', pad_inches=.1, facecolor='white'); plt.close(fig); print(n)
box = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
fig, ax = new(3.4, 4.2); q10(ax, 2); win(ax, -1.61, 1.67, -1.85, 2.38); out(fig, '10_stem')
W = 2.6
fig, ax = new(2.7, 1.5); q10(ax, W, rect=False, clip=box(-1.35, 1.42, 0, 1.35)); arc = [(.03 + 1.31 * math.cos(t * math.pi / 180), 1.27 * math.sin(t * math.pi / 180)) for t in range(0, 181, 2)]
cover = [(-.28, 1.23), (.33, 1.23)]; 
for l in list(ax.lines)[:1]: l.remove()
[L(ax, (x, 0), (x, 1.27 * math.sqrt(1 - ((x - .03) / 1.31) ** 2)), lw=W) for x in (-.28, .33)]; L(ax, *arc, arc[0], lw=W); w = 1.31 * math.sqrt(1 - (.64 / 1.27) ** 2); L(ax, (.03 - w, .64), (.03 + w, .64), lw=W); win(ax, -1.3, 1.36, 0, 1.27); out(fig, '10_opt1')
fig, ax = new(1.6, 2.8); q10(ax, W, clip=box(-1.61, -.28, -1.27, 1.53)); yb = 1.27 * math.sqrt(1 - (.31 / 1.31) ** 2); L(ax, (-1.61, 0), (-1.61, 1.53), (-.28, 1.53), (-.28, -yb), lw=W); L(ax, (-1.61, 1.53), (-.28, .16), lw=W); L(ax, (-1.61, 0), (-.28, 0), lw=W); win(ax, -1.61, -.28, -1.27, 1.53); out(fig, '10_opt2')
fig, ax = new(2.4, 2); q10(ax, W, clip=box(-.28, 1.67, 0, 1.53)); L(ax, *box(-.28, 1.67, 0, 1.53), (-.28, 0), lw=W); win(ax, -.28, 1.67, 0, 1.53); out(fig, '10_opt3')
fig, ax = new(1.8, 2.7); q10(ax, W, rect=False, clip=box(-.55, .7, -1.4, 0)); (xa, xb) = (-.28, .33); f = lambda x: -1.27 * math.sqrt(1 - ((x - .03) / 1.31) ** 2)
L(ax, (-.55, f(-.55)), (-.55, 0), (.7, 0), (.7, f(.7)), lw=W); L(ax, (-.55, -.41), (.7, -.41), lw=W); L(ax, (xa, 0), (xa, -1.85), (xb, -1.85), (xb, 0), lw=W); win(ax, -.55, .7, -1.85, 0); out(fig, '10_opt4')
# Q11: small boxes above and below the diagonal
U = {3: [(.17, .83), (.48, .83), (.17, .55)], 2: [(.17, .8), (.17, .5)], 4: [(.17, .7), (.17, .42), (.4, .62), (.64, .86)]}
def q11(ax, x, up, lo, flip=False, t=''):
    g = (lambda a: x + 1 - a) if flip else (lambda a: x + a); L(ax, (x, 0), (x + 1, 0), (x + 1, 1), (x, 1), (x, 0), lw=1.8)
    if t: note(ax, x + .5, .5, '?', 20); return
    L(ax, (g(0), 0), (g(1), 1), lw=1.8)
    for a, b in U[up]: ax.add_patch(Rectangle((g(a) - .09, b - .065), .18, .13, fc='white', ec='black', lw=1.6))
    for a, b in ({4: [(.83, .55), (.83, .27), (.6, .37), (.36, .13)], 3: [(.83, .5), (.83, .2), (.52, .17)]}[lo]): ax.add_patch(Rectangle((g(a) - .09, b - .065), .18, .13, fc='white', ec='black', lw=1.6))
fig, ax = new(7.4, 1.6); [q11(ax, 1.08 * i, u, l) for i, (u, l) in enumerate(((3, 4), (2, 3), (3, 4), (2, 3)))]; q11(ax, 4.32, 0, 0, t='?'); save(fig, ax, F('11_stem'))
for i, (u, l, f) in enumerate(((3, 4, False), (4, 3, True), (4, 3, False), (2, 3, True))): fig, ax = new(1.8, 1.8); q11(ax, 0, u, l, f); save(fig, ax, F(f'11_opt{i + 1}'))
# Q32: four shapes in a box
def q32(ax, x, seq):
    L(ax, (x, 0), (x + 4.4, 0), (x + 4.4, 2), (x, 2), (x, 0), lw=1.6)
    if seq == '?': note(ax, x + 2.2, 1, '?', 26); return
    for i, c in enumerate(seq):
        cx, a = x + .65 + 1.03 * i, .42; P = {'t': [(-a, -a), (a, -a), (0, a + .06)], 's': [(-a, -a), (a, -a), (a, a), (-a, a)], 'p': [(-a, -a), (a, -a), (a, .08), (0, a + .04), (-a, .08)]}
        if c == 'c': circ(ax, (cx, 1), a, lw=1.8)
        else: ax.add_patch(Polygon([(cx + u, 1 + v) for u, v in P[c]], fc='none', ec='black', lw=1.8))
fig, ax = new(8, 1.2); [q32(ax, 4.7 * i, q) for i, q in enumerate(('ctsp', 'tspc', 'spct', '?'))]; save(fig, ax, F('32_stem'))
for i, q in enumerate(('pcts', 'ptsc', 'tscp', 'ptcs')): fig, ax = new(2.8, 1.4); q32(ax, 0, q); save(fig, ax, F(f'32_opt{i + 1}'))
# Q33: shape with crossing lines -> smaller shape inside, lines only between the two shapes
T3 = [(-1, -.75), (1, -.75), (0, .85)]; frame = lambda ax, x: L(ax, (x - 1.4, -1.1), (x + 1.4, -1.1), (x + 1.4, 1.1), (x - 1.4, 1.1), (x - 1.4, -1.1), lw=1.2)
def q33(ax, x, k):
    frame(ax, x); S = lambda *p, lw=1.6: L(ax, *[(x + a, b) for a, b in p], lw=lw)
    if k in ('1', '2', 'C'): S(*T3, T3[0])
    if k == '1': S(T3[0], (.5, .05)); S(T3[1], (-.5, .05))
    if k == '2': I = [(-.4, -.32), (.4, -.32), (0, .42)]; S(*I, I[0]); S(T3[0], I[0]); S(T3[1], I[1]); S((-.5, .05), (-.22, .02)); S((.5, .05), (.22, .02))
    if k == 'C': I = [(-.5, -.42), (.5, -.42), (0, .38)]; S(*I, I[0]); [S(a, b) for a, b in zip(T3, I)]
    if k in 'A3D': circ(ax, (x, 0), .95, lw=1.6)
    if k in 'AD': circ(ax, (x, 0), .55, lw=1.6)
    if k in '3D': S((-.95, 0), (.95, 0)); S((0, -.95), (0, .95))
    if k == 'A': [S((.95 * a, .95 * b), (.55 * a, .55 * b)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    if k == 'B': O, I = box(-1, 1, -.75, .75), box(-.35, .35, -.23, .23); S(*O, O[0]); S(*I, I[0]); [S(a, b) for a, b in zip(O, I)]
    if k == '?': note(ax, x, 0, '?', 28)
fig, ax = new(7.4, 1.7)
for i, k in enumerate('123?'): q33(ax, 3.7 * i, k); note(ax, 3.7 * i, -1.4, str(i + 1), 12)
for x, t in ((1.85, ':'), (5.55, '::'), (9.25, ':')): note(ax, x, 0, t, 20)
save(fig, ax, F('33_stem'))
for i, k in enumerate('ABCD'): fig, ax = new(2.1, 1.7); q33(ax, 0, k); save(fig, ax, F(f'33_opt{i + 1}'))
# Q34: rectangle, middle line, two slants on the left and four on the right
def q34(ax, lw=1.8):
    L(ax, (0, 0), (3, 0), (3, 2), (0, 2), (0, 0), lw=lw); L(ax, (1.5, 0), (1.5, 2), lw=lw)
    for m, e in ((2, 1.37), (1.36, .77)): L(ax, (1.5, m), (0, e), lw=lw)
    for m, e in ((2, 1.54), (1.36, .95), (.84, .47), (.38, 0)): L(ax, (1.5, m), (3, e), lw=lw)
fig, ax = new(4.2, 2.9); q34(ax); save(fig, ax, F('34_stem'))
fig, ax = new(4.6, 3.4); q34(ax, 1.4); note(ax, .75, -.25, 'left: 6 − 1 = 5', 12, BLUE); note(ax, 2.3, -.25, 'right: 15 − 2 = 13', 12, RED); note(ax, 1.5, 2.25, 'whole rectangle: 1    total = 19', 12)
for x, y in ((.4, 1.82), (2.62, 1.84), (1.95, .1)): note(ax, x, y, '△', 13, RED)
save(fig, ax, F('34_sol'))
# Q36: two arrows in a box
def q36(ax, x, l, r):
    L(ax, (x, 0), (x + 2, 0), (x + 2, 1.7), (x, 1.7), (x, 0), lw=1.4)
    if l == '?': note(ax, x + 1, .85, '?', 26); return
    for cx, d in ((x + .6, l), (x + 1.4, r)):
        if d: u, v = {'R': (.32, 0), 'L': (-.32, 0), 'U': (0, .4), 'D': (0, -.4)}[d]; ax.add_patch(FancyArrowPatch((cx - u, .85 - v), (cx + u, .85 + v), arrowstyle='-|>', mutation_scale=16, lw=2, color='black', shrinkA=0, shrinkB=0))
fig, ax = new(7, 1.6); [q36(ax, 2.25 * i, *q) for i, q in enumerate(('RD', 'UU', 'LD', '??'))]; save(fig, ax, F('36_stem'))
for i, q in enumerate((('D', 'U'), ('', 'U'), ('', 'D'), ('R', ''))): fig, ax = new(1.9, 1.7); q36(ax, 0, *q); save(fig, ax, F(f'36_opt{i + 1}'))
# ---- solution figures
def tri_h(n, b, h, la, items, size=(4.4, 3)):
    fig, ax = new(*size); L(ax, (0, 0), (b, 0), (0, h), (0, 0)); rmark(ax, 0, 0, .05 * b); [note(ax, x, y, t, 12, c) for x, y, t, c in items]; save(fig, ax, F(n))
fig, ax = new(4.6, 4.2); d = 30 * s3; L(ax, (-6, 0), (d + 10, 0)); L(ax, (0, 0), (0, 90), lw=3); L(ax, (d, 0), (d, 60), lw=3); L(ax, (0, 90), (d, 60), col=BLUE); L(ax, (0, 90), (d, 0), col=RED); L(ax, (0, 90), (d + 8, 90), ls='--', lw=1); L(ax, (0, 60), (d, 60), ls='--', lw=1)
angle(ax, (0, 90), 16, -30, 0, '30°', 1.45, col=BLUE); angle(ax, (0, 90), 30, -60, 0); note(ax, 26, 54, '60°', 12, RED); note(ax, -9, 45, '90 m', 12); note(ax, -9, 75, '30', 12, BLUE); note(ax, d + 9, 30, '60 m', 12); note(ax, d / 2, -6, '30√3 m', 12, BLUE); save(fig, ax, F('105_sol'))
def cub(ax, l, b, h, ll, lb, lh):
    dx, dy = b * .55, b * .4; poly(ax, box(0, l, 0, h)); poly(ax, [(0, h), (l, h), (l + dx, h + dy), (dx, h + dy)], '#eef4fc'); poly(ax, [(l, 0), (l + dx, dy), (l + dx, h + dy), (l, h)], '#c7d9f1')
    note(ax, l / 2, -.35, ll, 12, BLUE); ax.text(l + dx / 2 + .15, dy / 2 - .1, lb, fontsize=12, color=BLUE, va='top'); ax.text(-.15, h / 2, lh, fontsize=12, color=BLUE, ha='right', va='center'); return dx, dy
fig, ax = new(3.6, 4.2); dx, dy = cub(ax, 2, 2.6, 4.6, '3 cm', '4 cm', '12 cm'); L(ax, (0, 0), (2 + dx, 4.6 + dy), col=RED, ls='--', lw=1.8); ax.text(1.35, 2.2, '13 cm', color=RED, fontsize=12, bbox=dict(fc='white', ec='none', pad=1)); save(fig, ax, F('106_sol'))
fig, ax = new(5.4, 2.9); sphere(ax, 0, 0, 2, '12 cm'); arrow(ax, 2.3, 0, 3.4, 0); [ax.add_patch(Circle((3.9 + .75 * i, .75 - .75 * j), .33, fc=FILL, ec='black', lw=1.1)) for i in range(3) for j in range(3)]; note(ax, 4.65, -1.45, '2 cm each', 12, BLUE); note(ax, 4.65, 1.5, '6³ = 216', 13, RED); save(fig, ax, F('107_sol'))
fig, ax = new(6, 3); sphere(ax, 0, 0, 2, '7 cm'); arrow(ax, 2.3, 0, 3.5, 0); hemi(ax, 5, 1.2, ''); note(ax, 5, .6, '3.5 cm', 12, BLUE); note(ax, 5, 1.2, '16 hemispheres', 13, RED); save(fig, ax, F('108_sol'))
fig, ax = new(4.4, 3.4); cub(ax, 4, 3, 2, '4x', '3x', '2x ≈ 6.34 cm'); note(ax, 2, 1, '24x³ = 768', 13); save(fig, ax, F('109_sol'))
fig, ax = new(4.8, 3.8); dx, dy = cub(ax, 5, 4, 2.5, '100 cm', '80 cm', '50 cm'); [L(ax, (i, 0), (i, 2.5), lw=.7, col=BLUE) for i in range(1, 5)]; [L(ax, (0, j), (5, j), lw=.7, col=BLUE) for j in (1, 2)]; note(ax, 2.5, 2.5 + dy + .4, '34000 ÷ 400 = 85 tiles', 13, RED); save(fig, ax, F('110_sol'))
def cone_(ax, x, r, h, lr, lh, f=FILL):
    ax.add_patch(Polygon([(x - r, 0), (x + r, 0), (x, h)], fc=f, ec='none')); ax.add_patch(Ellipse((x, 0), 2 * r, .5 * r, fc=f, ec='black', lw=1.3)); L(ax, (x - r, 0), (x, h), (x + r, 0), lw=1.3); L(ax, (x, h), (x, 0), (x + r, 0), col=BLUE, lw=1.2, ls='--'); note(ax, x + r / 2, -.25 * r - .3, lr, 12, BLUE); ax.text(x - r * .75 - .1, h * .55, lh, ha='right', fontsize=12, color=BLUE)
fig, ax = new(5.2, 3.4); cone_(ax, 0, 1.5, 4, 'r', 'h'); arrow(ax, 1.9, 1.2, 3.2, 1.2); [cone_(ax, 4.4 + 1.6 * i, .5, 1.33, 'r/3', 'h/3', GOLD) for i in range(2)]; note(ax, 5.3, 2.4, '27 small cones', 13, RED); save(fig, ax, F('111_sol'))
fig, ax = new(3.6, 3.6); frustum(ax, 2, 4.2, 1 / 3); note(ax, 0, 3.15, '1', 13); note(ax, 0, 1.2, '26', 15); dim(ax, 2.4, 0, 2.4, 2.8, '2h/3', (.55, 0)); dim(ax, 2.4, 2.8, 2.4, 4.2, 'h/3', (.5, 0)); note(ax, 0, -1, '1 : (1 + 26) = 1 : 27', 12, RED); save(fig, ax, F('112_sol'))
def pyrh(n, h, la, lh, ll, lhalf):
    fig, ax = new(4, 4); pyr(ax, 3, h, la, ll, lh)
    if lhalf: note(ax, 2.35, .4, lhalf, 11, BLUE)
    save(fig, ax, F(n))
pyrh('115_sol', 3.4, '6 cm', '12 cm', '', '')
fig, ax = new(3.6, 3.6); P = ng(0, 0, 5, 1.6, 36)[::-1]; poly(ax, P)
for i in range(5):
    (x0, y0), (x1, y1) = P[i], P[(i + 1) % 5]; a = math.degrees(math.atan2(y1 - y0, x1 - x0)); e = cp(a, .9); L(ax, (x1, y1), (x1 + e[0], y1 + e[1]), ls='--', lw=1.2)
    x2, y2 = P[(i + 2) % 5]; b = math.degrees(math.atan2(y2 - y1, x2 - x1)); a, b = (a, b) if (b - a) % 360 < 180 else (b, a); angle(ax, (x1, y1), .4, a, b)
note(ax, 0, 0, 'total turn\n360° = 2π', 12, RED); save(fig, ax, F('116_sol'))
pyrh('118_sol', 3, '10 cm', '12 cm', '13 cm', '5')
fig, ax = new(3, 3); circ(ax, (0, 0), 2, FILL); L(ax, (0, 0), (2, 0), col=BLUE); note(ax, 1, .25, '7 cm', 12, BLUE); note(ax, 0, -1, '154 cm²', 13); note(ax, 0, -2.35, 'circumference 44 cm', 12); save(fig, ax, F('121_sol'))
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 2.4, GOLD); circ(ax, (0, 0), 2, 'white'); L(ax, (0, 0), (2, 0), col=BLUE); note(ax, 1, .25, '10 m', 12, BLUE); L(ax, (0, 0), cp(130, 2.4), col=RED); note(ax, -.35, 1.15, '12 m', 12, RED); note(ax, 0, -1, 'path = 44π m²', 12); save(fig, ax, F('123_sol'))
fig, ax = new(4.6, 2.5); poly(ax, box(0, 2, 0, 2)); L(ax, (1, 0), (1, 2), ls='--'); arrow(ax, 2.3, 1, 3.4, 1); poly(ax, box(3.8, 4.8, 0, 2), GOLD); note(ax, 1, -.3, 'a', 13, BLUE); note(ax, 4.3, -.3, 'a/2', 13, BLUE); note(ax, 5.05, 1, 'a', 13, BLUE); note(ax, 1, 2.3, 'a²', 13); note(ax, 4.3, 2.3, 'a²/2', 13); save(fig, ax, F('124_sol'))
fig, ax = new(3.4, 3.2); poly(ax, box(0, 3, 0, 3), 'white'); poly(ax, box(0, 2, 0, 2)); note(ax, 1, 1, '100', 14); note(ax, 2.3, 2.5, '225', 14, RED); note(ax, 1, -.25, '10', 12, BLUE); note(ax, 3.25, 1.5, '15', 12, RED); save(fig, ax, F('125_sol'))
fig, ax = new(3.2, 3.2); poly(ax, [(0, 0), (4, 0), (4, 3), (3, 4), (0, 4)]); L(ax, (3, 4), (4, 4), (4, 3), ls='--', lw=1.2); note(ax, 3.5, 4.3, '5', 12, RED); note(ax, 4.3, 3.5, '5', 12, RED); note(ax, 2, -.3, '20 cm', 12, BLUE); note(ax, 1.9, 1.9, '387.5 cm²', 13); save(fig, ax, F('126_sol'))
fig, ax = new(3.2, 3); P = ng(0, 0, 6, 2, 30); poly(ax, P); poly(ax, [(0, 0), P[2], P[3]], GOLD); [L(ax, (0, 0), p, lw=1, col=BLUE) for p in P]; note(ax, 0, -1.2, '25 cm²', 12); save(fig, ax, F('127_sol'))
fig, ax = new(5, 3); L(ax, (-.3, 0), (6.1, 0)); L(ax, (0, 0), (0, 3.2), lw=3); L(ax, (0, 3.2), (3.2 * s3, 0), col=BLUE); L(ax, (0, 3.2), (3, 3.2), ls='--', lw=1); angle(ax, (0, 3.2), 1, -30, 0, '30°', 1.4); angle(ax, (3.2 * s3, 0), 1, 150, 180, '30°', 1.4); note(ax, -.65, 1.6, '100 m', 12, BLUE); note(ax, 2.6, -.35, '100√3 = 173.2 m', 12, RED); save(fig, ax, F('130_sol'))
def tank(ax, x, r, h, w, rl, hl, wl, side=1):
    e = .22 * r; ax.add_patch(Rectangle((x - r, 0), 2 * r, w, fc='#9cc3ea', ec='none')); ax.add_patch(Ellipse((x, 0), 2 * r, 2 * e, fc='#9cc3ea', ec='black', lw=1.3)); ax.add_patch(Ellipse((x, w), 2 * r, 2 * e, fc='#cfe3f7', ec='black', lw=1.2)); ax.add_patch(Ellipse((x, h), 2 * r, 2 * e, fc='none', ec='black', lw=1.3))
    L(ax, (x - r, 0), (x - r, h), lw=1.3); L(ax, (x + r, 0), (x + r, h), lw=1.3); L(ax, (x, h), (x + r, h), col=BLUE); note(ax, x + r / 2, h + e + .22, rl, 12, BLUE); ax.text(x - r - .15, h / 2, hl, ha='right', va='center', fontsize=12, color=BLUE); ax.text(x + r + .15, w / 2, wl, va='center', fontsize=12, color=RED)
fig, ax = new(6.4, 3.4); tank(ax, 0, .9, 4, 2, 'r', 'h', 'h/2'); tank(ax, 4.9, 1.8, 2, .5, '2r', 'h/2', 'h/8 = 25%'); save(fig, ax, F('131_sol'))
fig, ax = new(3.4, 4.6); cylinder(ax, -2, 0, 2, 6, '', '12 cm'); ax.add_patch(Polygon([(-1, 6), (1, 6), (0, 9)], fc=GOLD, ec='none')); ax.add_patch(Ellipse((0, 6), 2, .5, fc=GOLD, ec='black', lw=1.2)); L(ax, (-1, 6), (0, 9), (1, 6), lw=1.3); L(ax, (0, 0), (2, 0), col=BLUE); note(ax, 1, -.9, '4 cm', 12, BLUE); L(ax, (0, 6), (1, 6), col=RED); note(ax, 1.35, 7.4, '6 cm', 12, RED); note(ax, 2.7, 6.2, '2 cm', 12, RED); L(ax, (2.2, 6.2), (.7, 6.02), col=RED, lw=.8); note(ax, 0, 3, '192π', 14); note(ax, -1.5, 8, '8π', 14); save(fig, ax, F('132_sol'))
fig, ax = new(3.8, 3.8); prism3(ax, 3, '', '', '', ''); note(ax, -.95, 1.5, 'h = 20 cm', 12, RED); note(ax, 2.2, 3.1, '30 cm²', 12, BLUE); save(fig, ax, F('133_sol'))
fig, ax = new(4.8, 2.8); [poly(ax, box(x, x + w, 0, 2.6), c) for x, w, c in ((0, 1.7, FILL), (1.7, 2, '#eef4fc'), (3.7, 2.3, FILL))]; [note(ax, x, -.3, t, 12, BLUE) for x, t in ((.85, '5'), (2.7, '6'), (4.85, '7'))]; note(ax, -.55, 1.3, '8 cm', 12, RED); note(ax, 3, 2.95, 'three side faces opened out: 18 × 8 = 144 cm²', 12); save(fig, ax, F('134_sol'))
fig, ax = new(3.4, 3.2); A, B, C = (0, 0), (4, 0), (2, 2 * s3); poly(ax, [A, B, C]); [L(ax, p, q, col=BLUE, lw=1.2) for p, q in ((A, (3, s3)), (B, (1, s3)), (C, (2, 0)))]; ax.plot(2, 2 / s3, 'o', color=RED); rmark(ax, 2, 0, .2); note(ax, 2.62, 1.12, 'G = H', 12, RED); labels(ax, [(-.25, -.1, 'A'), (4.25, -.1, 'B'), (2, 3.75, 'C')]); save(fig, ax, F('135_sol'))
fig, ax = new(5.4, 3.2); sphere(ax, 0, 0, 1.5, 'r'); sphere(ax, 4.3, 0, 1.95, '1.3r'); note(ax, 0, -2.4, '1', 13); note(ax, 4.3, -2.4, '1.69', 13, RED); save(fig, ax, F('136_sol'))
fig, ax = new(3.4, 4); L(ax, (-.6, 0), (7.4, 0), lw=1); L(ax, (0, -.6), (0, 9), lw=1); poly(ax, [(0, 0), (6, 0), (0, 8)]); circ(ax, (3, 4), 5, col=BLUE, ls='--', lw=1); ax.plot(3, 4, 'o', color=RED); note(ax, 4.7, 4.4, '(3, 4)', 12, RED); rmark(ax, 0, 0, .5); labels(ax, [(-.6, -.7, 'A'), (7.9, .5, 'B(6, 0)'), (-1.6, 8.5, 'C(0, 8)')], 12); save(fig, ax, F('142_sol'))
fig, ax = new(3.8, 3.6); X, Y, Z = (2, 4), (0, 0), (5, 0); m = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); A, B = m(X, Z, .25), m(X, Y, .25); poly(ax, [X, Y, Z]); L(ax, A, B, col=RED); labels(ax, [(2, 4.3, 'X'), (-.25, -.15, 'Y'), (5.25, -.15, 'Z'), (3.05, 3.05, 'A'), (1.2, 3.05, 'B')]); [note(ax, x, y, t, 12, c) for x, y, t, c in ((2.75, 3.6, '2', BLUE), (4.25, 1.6, '6', BLUE), (1.45, 3.6, '3', BLUE), (.35, 1.6, '9', RED))]; save(fig, ax, F('143_sol'))
fig, ax = new(3.4, 3.4); circ(ax, (0, 0), 2); A, B, C = cp(230, 2), cp(310, 2), cp(80, 2); L(ax, A, B); L(ax, A, (0, 0), B, col=BLUE); L(ax, A, C, B, col=RED); ax.plot(0, 0, 'ko'); angle(ax, (0, 0), .4, 230, 310, '80°', 1.8, col=BLUE); a1 = math.degrees(math.atan2(A[1] - C[1], A[0] - C[0])) % 360; a2 = math.degrees(math.atan2(B[1] - C[1], B[0] - C[0])) % 360; angle(ax, C, .5, a1, a2, '40°', 1.7); labels(ax, [(A[0] - .2, A[1] - .2, 'A'), (B[0] + .2, B[1] - .2, 'B'), (C[0] + .05, C[1] + .25, 'C'), (-.28, .05, 'O')]); save(fig, ax, F('146_sol'))
fig, ax = new(4.6, 3); circ(ax, (0, 0), 5); t = math.degrees(math.acos(5 / 13)); Q = cp(t, 5); L(ax, (0, 0), (13, 0)); L(ax, (0, 0), Q, col=RED); L(ax, Q, (13, 0), col=BLUE); u, v = cp(t + 180, .8), cp(t - 90, .8); L(ax, (Q[0] + u[0], Q[1] + u[1]), (Q[0] + u[0] + v[0], Q[1] + u[1] + v[1]), (Q[0] + v[0], Q[1] + v[1]), lw=1); note(ax, 6.7, -.8, '13 cm', 12); note(ax, 8.3, 3.4, '12 cm', 12, BLUE); note(ax, 0, 2.6, '5 cm', 12, RED); labels(ax, [(-.7, -.4, 'O'), (13.6, 0, 'P'), (Q[0] + .2, Q[1] + .8, 'T')]); save(fig, ax, F('147_sol'))
