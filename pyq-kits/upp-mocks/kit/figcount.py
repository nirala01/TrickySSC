"""Exact counting of triangles, squares, rectangles and straight lines in a line figure (counting-figures chapter tests).
A figure is a list of segments ((x1, y1), (x2, y2)); coordinates are ints or Fractions, so every test is exact.
    count(segs) -> dict(points, lines, triangles, rects, squares)   each shape is a tuple of its corner points
    faces(segs, size) -> list of (x, y): one point inside every smallest region (raster flood fill)
    parts(shape, faces) -> how many smallest regions the shape covers (the exam's 'single part, two parts ...' method)
Two independent counts are used by the chapter checks: this exact one and a brute-force one on the raster (count_raster)."""
from fractions import Fraction as F
from itertools import combinations

def _f(p): return (F(p[0]), F(p[1]))
def _cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
def _on(p, a, b):          # p on the closed segment ab
    return _cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])

def merge(segs):
    """join collinear segments that touch or overlap -> maximal drawn straight lines"""
    S = [tuple(sorted((_f(a), _f(b)))) for a, b in segs if _f(a) != _f(b)]
    changed = True
    while changed:
        changed = False
        for i, j in combinations(range(len(S)), 2):
            (a, b), (c, d) = S[i], S[j]
            if _cross(a, b, c) == 0 and _cross(a, b, d) == 0 and (_on(c, a, b) or _on(d, a, b) or _on(a, c, d) or _on(b, c, d)):
                pts = sorted([a, b, c, d]); S[i] = (pts[0], pts[-1]); del S[j]; changed = True; break
    return S

def _inter(s, t):
    (a, b), (c, d) = s, t
    r = (b[0]-a[0], b[1]-a[1]); q = (d[0]-c[0], d[1]-c[1]); den = r[0]*q[1] - r[1]*q[0]
    if den == 0: return None
    u = ((c[0]-a[0])*q[1] - (c[1]-a[1])*q[0]) / den; v = ((c[0]-a[0])*r[1] - (c[1]-a[1])*r[0]) / den
    if 0 <= u <= 1 and 0 <= v <= 1: return (a[0] + u*r[0], a[1] + u*r[1])
    return None

def count(segs):
    L = merge(segs); P = set()
    for a, b in L: P |= {a, b}
    for s, t in combinations(L, 2):
        x = _inter(s, t)
        if x: P.add(x)
    P = sorted(P); on = {p: frozenset(i for i, (a, b) in enumerate(L) if _on(p, a, b)) for p in P}
    con = lambda p, q: bool(on[p] & on[q])
    tri = [t for t in combinations(P, 3) if con(t[0], t[1]) and con(t[1], t[2]) and con(t[0], t[2]) and _cross(*t) != 0]
    rect = set()
    for p in P:
        for q in P:
            if q <= p or not con(p, q): continue
            for s in P:
                if s in (p, q) or not con(p, s): continue
                if (q[0]-p[0])*(s[0]-p[0]) + (q[1]-p[1])*(s[1]-p[1]) != 0: continue
                r = (q[0]+s[0]-p[0], q[1]+s[1]-p[1])
                if r in on and con(q, r) and con(s, r): rect.add(frozenset((p, q, r, s)))
    rect = [tuple(sorted(x)) for x in rect]
    def sq(x):
        a = x[0]; d = sorted((b[0]-a[0])**2 + (b[1]-a[1])**2 for b in x[1:]); return d[0] == d[1]
    return dict(points=P, lines=L, triangles=tri, rects=rect, squares=[x for x in rect if sq(x)])

# ---------- raster: smallest regions, and an independent brute-force count ----------
def _raster(segs, size=900, pad=30):
    from PIL import Image, ImageDraw
    xs = [float(c[0]) for s in segs for c in s]; ys = [float(c[1]) for s in segs for c in s]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); k = (size - 2*pad) / max(x1 - x0, y1 - y0)
    T = lambda p: (pad + (float(p[0]) - x0)*k, size - pad - (float(p[1]) - y0)*k)
    im = Image.new('L', (size, size), 255); d = ImageDraw.Draw(im)
    for a, b in segs: d.line([T(a), T(b)], fill=0, width=3)
    inv = lambda X, Y: ((X - pad)/k + x0, (size - pad - Y)/k + y0)
    return im, T, inv

def faces(segs, size=900):
    import numpy as np
    from scipy import ndimage
    im, T, inv = _raster(segs, size); a = np.array(im) > 128
    lab, n = ndimage.label(a); out = []
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    dist = ndimage.distance_transform_edt(a)
    for i in range(1, n + 1):
        if i in border: continue
        m = lab == i
        if m.sum() < 30: continue
        Y, X = np.unravel_index(np.argmax(np.where(m, dist, 0)), m.shape); out.append(inv(X, Y))
    return out

def _inside(pt, poly):
    """strictly inside a convex polygon given by its corners in any order"""
    cx = sum(float(p[0]) for p in poly)/len(poly); cy = sum(float(p[1]) for p in poly)/len(poly)
    import math
    P = sorted(((float(p[0]), float(p[1])) for p in poly), key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
    sgn = None
    for i in range(len(P)):
        a, b = P[i], P[(i+1) % len(P)]; c = (b[0]-a[0])*(pt[1]-a[1]) - (b[1]-a[1])*(pt[0]-a[0])
        if abs(c) < 1e-9: return False
        if sgn is None: sgn = c > 0
        elif (c > 0) != sgn: return False
    return True

def parts(shape, fc): return sum(_inside(f, shape) for f in fc)

def count_raster(segs, kind, size=900):
    """independent check: every set of 3 (or 4) drawn points whose sides are all black on the picture"""
    import numpy as np
    im, T, inv = _raster(segs, size); a = np.array(im) < 128
    P = count(segs)['points']      # corner candidates: every endpoint and crossing
    def drawn(p, q):
        (X1, Y1), (X2, Y2) = T(p), T(q); n = int(max(abs(X2-X1), abs(Y2-Y1))) + 1
        for t in range(n + 1):
            x = X1 + (X2-X1)*t/n; y = Y1 + (Y2-Y1)*t/n
            if not a[int(round(y)), int(round(x))]: return False
        return True
    D = {}
    ok = lambda p, q: D.setdefault((p, q), drawn(p, q))
    if kind == 'triangles':
        return sum(1 for t in combinations(P, 3) if _cross(*t) != 0 and ok(t[0], t[1]) and ok(t[1], t[2]) and ok(t[0], t[2]))
    n = 0
    for q4 in combinations(P, 4):
        # a rectangle: some ordering p,q,r,s with right angles and equal opposite sides
        for p, q, r, s in ((q4[0], q4[1], q4[3], q4[2]), (q4[0], q4[1], q4[2], q4[3]), (q4[0], q4[2], q4[1], q4[3])):
            v1 = (q[0]-p[0], q[1]-p[1]); v2 = (s[0]-p[0], s[1]-p[1])
            if v1[0]*v2[0] + v1[1]*v2[1] == 0 and (q[0]+s[0]-p[0], q[1]+s[1]-p[1]) == r and v1 != (0, 0) and v2 != (0, 0):
                if kind == 'squares' and v1[0]**2 + v1[1]**2 != v2[0]**2 + v2[1]**2: break
                if ok(p, q) and ok(q, r) and ok(r, s) and ok(s, p): n += 1
                break
    return n
