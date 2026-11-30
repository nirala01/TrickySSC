# Solution figures — SSC MTS 2025, 10 Feb 2026 Shift 2. One function per question: qNN(F). No words, only names/numbers/symbols.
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


def q19(F):   # 180° − 115° = 65° at Y; PQ ∥ XA: 180° − 145° = 35° = angle POA = angle YOB (vertically opposite); YBP = 180° − 65° − 35° = 80°
    Y = (0, 0); O = (3.6, 0)
    X = (-1.3, 0); A = (5.0, 0)
    Bp = _meet(Y, -65, O, 215)
    t = 2.0 / (O[1] - Bp[1])
    P = (O[0] + (O[0] - Bp[0]) * t * 0.9, O[1] + (O[1] - Bp[1]) * t * 0.9)
    Q = (P[0] + 1.5, P[1])
    F.seg(X, A); F.seg(P, Q); F.seg(Y, Bp); F.seg(Bp, P)
    for p, n, d in ((X, 'X', (-0.2, 0)), (A, 'A', (0.2, 0)), (Y, 'Y', (-0.05, 0.25)), (O, 'O', (-0.05, 0.4)), (Bp, 'B', (0, -0.25)),
                    (P, 'P', (-0.2, 0.15)), (Q, 'Q', (0.2, 0))):
        F.pt(p, n, d)
    F.angle(Y, X, Bp, '115°', r=0.3, pad=0.38, size=9)
    F.angle(P, Q, Bp, '145°', r=0.3, pad=0.38, size=9)
    F.angle(Y, Bp, O, '65°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(O, A, P, '35°', r=0.55, color=F.B, pad=0.3, size=9)
    F.angle(O, Y, Bp, '35°', r=0.45, color=F.B, pad=0.3, size=9)
    F.angle(Bp, Y, O, '80°', r=0.35, color=F.B, pad=0.28, size=9)


def q20(F):   # in triangle ABE, ABE = 180° − 65° − 55° = 60°; AB ∥ CD with BD as transversal, so CDE = ABE = 60° (alternate); CED = BEA = 55°
    A = (-2.0, -1.2); Bp = (-2.0, 1.4)
    E = _meet(A, 25, Bp, 330)
    D = _meet(E, 330, (E[0] + 1.6, 0), 90)
    C = _meet(E, 25, (E[0] + 1.6, 0), 90)
    F.seg(A, Bp); F.seg(C, D); F.seg(Bp, D); F.seg(A, C)
    for p, n, d in ((A, 'A', (-0.2, -0.15)), (Bp, 'B', (-0.2, 0.15)), (C, 'C', (0.2, 0.12)), (D, 'D', (0.2, -0.15)), (E, 'E', (0, 0.3))):
        F.pt(p, n, d)
    F.angle(A, Bp, E, '65°', r=0.45, pad=0.28, size=9)
    F.angle(E, A, Bp, '55°', r=0.35, pad=0.28, size=9)
    F.angle(Bp, A, E, '60°', r=0.45, color=F.B, pad=0.3, size=9)
    F.angle(D, C, E, '60°', r=0.4, color=F.B, pad=0.3, size=9)
    F.angle(E, D, C, '55°', r=0.35, color=F.B, pad=0.28, size=9)
