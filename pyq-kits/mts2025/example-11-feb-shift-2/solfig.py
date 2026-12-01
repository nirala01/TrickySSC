# Solution figures — SSC MTS 2025, 11 Feb 2026 Shift 2. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def _dir(p, deg, L):
    return (p[0] + L * math.cos(math.radians(deg)), p[1] + L * math.sin(math.radians(deg)))


def _meet(p, a, q, b):
    """intersection of the ray from p at angle a (degrees) and the ray from q at angle b"""
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
    vx, vy = math.cos(math.radians(b)), math.sin(math.radians(b))
    det = ux * (-vy) - (-vx) * uy
    s = ((q[0] - p[0]) * (-vy) - (-vx) * (q[1] - p[1])) / det
    return (p[0] + s * ux, p[1] + s * uy)


def q18(F):   # EF ∥ AB ∥ CD through E: AEF = 180° − 120° = 60°, CEF = 180° − 140° = 40° (co-interior); x = 60° + 40° = 100°
    E = (0.0, 0.0)
    A = _dir(E, 60, 2.2); C = _dir(E, 320, 2.0)
    Bp = (A[0] + 2.8, A[1]); D = (C[0] + 3.4, C[1])
    Fp = (E[0] + 2.4, E[1])
    F.seg(A, Bp); F.seg(C, D); F.seg(E, A); F.seg(E, C)
    F.dash(E, Fp)
    for p, n, d in ((A, 'A', (0, 0.22)), (Bp, 'B', (0.2, 0.05)), (C, 'C', (0, -0.24)), (D, 'D', (0.2, -0.05)), (E, 'E', (-0.22, 0)),
                    (Fp, 'F', (0.2, 0))):
        F.pt(p, n, d)
    F.angle(A, Bp, E, '120°', r=0.3, pad=0.3, size=9)
    F.angle(C, D, E, '140°', r=0.3, pad=0.3, size=9)
    F.angle(E, A, Fp, '60°', r=0.45, color=F.B, pad=0.28, size=9)
    F.angle(E, Fp, C, '40°', r=0.45, color=F.B, pad=0.28, size=9)


def q20(F):   # XY ∥ BC through A: XAB = ABC = 40° (alternate); DE ∥ XY, so DAY = 180° − 130° = 50° (co-interior); BAD = 180° − 40° − 50° = 90°
    Bp = (0.0, 0.0); C = (3.6, 0.0)
    A = _dir(Bp, 40, 2.9)
    D = _dir(A, 310, 1.7)
    E = (D[0] + 1.8, D[1])
    X = (A[0] - 1.4, A[1]); Y = (A[0] + 1.6, A[1])
    F.seg(Bp, C); F.seg(Bp, A); F.seg(A, D); F.seg(D, E)
    F.arrow((C[0] - 0.4, C[1]), C); F.arrow((E[0] - 0.4, E[1]), E)
    F.dash(X, Y)
    for p, n, d in ((A, 'A', (0, 0.24)), (Bp, 'B', (-0.2, -0.1)), (C, 'C', (0.2, -0.1)), (D, 'D', (-0.05, -0.25)), (E, 'E', (0.2, -0.1)),
                    (X, 'X', (-0.2, 0)), (Y, 'Y', (0.2, 0))):
        F.pt(p, n, d)
    F.angle(Bp, C, A, '40°', r=0.45, pad=0.25, size=9)
    F.angle(D, E, A, '130°', r=0.25, pad=0.3, size=9)
    F.angle(A, X, Bp, '40°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(A, D, Y, '50°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(A, Bp, D, '90°', r=0.35, color=F.B, pad=0.3, size=9)
