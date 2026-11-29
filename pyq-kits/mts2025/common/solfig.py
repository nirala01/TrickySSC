"""Drawing helpers for SOLUTION figures (geometry, mensuration …). A paper folder may hold solfig.py with one function
per question, named qNN(F), that draws on the Fig it is given; figs.py calls each one and saves fig/qNN_sol.png.
Rules: no words in a figure (EN and HI share the picture) — only point names, numbers, units and symbols.
Given values are BLACK; values found in the solution are BLUE (F.B); construction lines are dashed.
"""
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon, Circle, Wedge


class Fig:
    B = '#1D4ED8'      # found in the solution
    G = '#6B7280'      # construction / helper

    def __init__(self, w=4.6, h=3.4):
        self.fig, self.ax = plt.subplots(figsize=(w, h), dpi=110)
        self.ax.set_aspect('equal'); self.ax.axis('off')

    # ---- lines and shapes
    def seg(self, p, q, lw=1.5, ls='-', color='black'):
        self.ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, ls=ls, solid_capstyle='round')

    def dash(self, p, q, color=None):
        self.seg(p, q, lw=1.2, ls=(0, (4, 3)), color=color or self.G)

    def poly(self, pts, fill='none', lw=1.5, hatch=None):
        self.ax.add_patch(Polygon(pts, closed=True, facecolor=fill, edgecolor='black', lw=lw, hatch=hatch))

    def rect(self, x, y, w, h, **k):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **k)

    def circle(self, c, r, fill='none', lw=1.5, ls='-'):
        self.ax.add_patch(Circle(c, r, facecolor=fill, edgecolor='black', lw=lw, ls=ls))

    def half_disc(self, c, r, up=True, fill='none'):
        self.ax.add_patch(Wedge(c, r, 0 if up else 180, 180 if up else 360, facecolor=fill, edgecolor='black', lw=1.5))

    def arrow(self, p, q, color='black'):
        self.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='->', lw=1.4, color=color))

    # ---- labels
    def text(self, p, s, size=11, color='black', ha='center', va='center', bold=False):
        self.ax.text(p[0], p[1], s, fontsize=size, color=color, ha=ha, va=va, fontweight='bold' if bold else 'normal')

    def pt(self, p, name, d=(0, 0), size=12):
        self.text((p[0] + d[0], p[1] + d[1]), name, size=size)

    def mid(self, p, q, s, off=0.0, color='black', size=11):
        """label at the midpoint of pq, pushed `off` units to the left of the direction p→q (negative = right)"""
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1
        self.text((mx - dy / L * off, my + dx / L * off), s, size=size, color=color)

    def angle(self, v, p1, p2, s=None, r=0.6, color='black', pad=0.35, size=10, lw=1.2):
        """arc at vertex v between the rays v→p1 and v→p2 (the smaller angle), with an optional label"""
        a1 = math.degrees(math.atan2(p1[1] - v[1], p1[0] - v[0])) % 360
        a2 = math.degrees(math.atan2(p2[1] - v[1], p2[0] - v[0])) % 360
        if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
        sweep = (a2 - a1) % 360
        self.ax.add_patch(Arc(v, 2 * r, 2 * r, theta1=a1, theta2=a1 + sweep, color=color, lw=lw))
        if s:
            b = math.radians(a1 + sweep / 2)
            self.text((v[0] + (r + pad) * math.cos(b), v[1] + (r + pad) * math.sin(b)), s, size=size, color=color)

    def right(self, v, p1, p2, s=0.3, color='black'):
        """small square marking a right angle at v"""
        def unit(p):
            dx, dy = p[0] - v[0], p[1] - v[1]; L = math.hypot(dx, dy) or 1; return dx / L * s, dy / L * s
        u, w = unit(p1), unit(p2)
        a = (v[0] + u[0], v[1] + u[1]); c = (v[0] + w[0], v[1] + w[1]); b = (a[0] + w[0], a[1] + w[1])
        self.ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color=color, lw=1.1)

    def tick(self, p, q, n=1, s=0.14):
        """n small strokes across the middle of pq (equal sides)"""
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L
        for i in range(n):
            o = (i - (n - 1) / 2) * 0.12
            cx, cy = mx + ux * o, my + uy * o
            self.ax.plot([cx - uy * s, cx + uy * s], [cy + ux * s, cy - ux * s], color='black', lw=1.2)

    def save(self, fn, pad=0.12):
        self.ax.relim(); self.ax.autoscale_view()
        self.fig.savefig(fn, bbox_inches='tight', pad_inches=pad, facecolor='white'); plt.close(self.fig)


def foot(p, a, b):
    """foot of the perpendicular from p on the line ab"""
    dx, dy = b[0] - a[0], b[1] - a[1]; t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def along(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
