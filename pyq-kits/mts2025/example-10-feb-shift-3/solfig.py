# Solution figures — SSC MTS 2025, 10 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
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


def q08(F):    # r = √(15² + 12²) = √369 ≈ 19.2; second chord: half-length 12, distance = √(369 − 144) = 15
    k = 0.1; r = math.sqrt(369) * k
    O = (0, 0)
    F.circle(O, r)
    yA = -12 * k; hx = 15 * k
    A = (-hx, yA); Bp = (hx, yA); M = (0, yA)
    yC = 15 * k; cx = 12 * k
    C = (-cx, yC); D = (cx, yC); N = (0, yC)
    F.seg(A, Bp); F.seg(C, D)
    F.dash(O, M); F.dash(O, N)
    F.seg(O, Bp, color=F.B); F.seg(O, D, color=F.B)
    F.right(M, Bp, O, s=0.12); F.right(N, D, O, s=0.12)
    for p, n, d in ((O, 'O', (-0.17, 0.0)), (A, 'A', (-0.18, -0.08)), (Bp, 'B', (0.18, -0.08)), (M, 'M', (0, -0.18)),
                    (C, 'C', (-0.18, 0.08)), (D, 'D', (0.18, 0.08)), (N, 'N', (0, 0.18))):
        F.pt(p, n, d, size=11)
    F.mid(M, Bp, '15', off=-0.16, size=10)
    F.mid(O, M, '12', off=0.17, size=10)
    F.mid(O, Bp, '19.2', off=-0.2, color=F.B, size=10)
    F.mid(N, D, '12', off=0.16, size=10)
    F.mid(O, N, '15', off=-0.17, color=F.B, size=10)
    F.mid(O, D, '19.2', off=-0.22, color=F.B, size=10)


def q17(F):   # AOC and AOD form a linear pair on line CD: AOC = 180° − 80° = 100°
    O = (0, 0)
    A = _dir(O, 125, 1.9); Bp = _dir(O, 305, 1.9)
    C = _dir(O, 205, 2.0); D = _dir(O, 25, 2.0)
    F.seg(A, Bp); F.seg(C, D)
    for p, n, d in ((O, 'O', (0.05, -0.28)), (A, 'A', (-0.12, 0.15)), (Bp, 'B', (0.12, -0.15)), (C, 'C', (-0.2, -0.05)), (D, 'D', (0.2, 0.05))):
        F.pt(p, n, d)
    F.angle(O, A, D, '80°', r=0.5, pad=0.3, size=10)
    F.angle(O, C, A, '100°', r=0.4, color=F.B, pad=0.35, size=10)


def q19(F):   # CED = AEF = 50° (vertically opposite); in triangle CED: ECD = 180° − 50° − 45° = 85° = angle ACD
    Bp = (0, 0); C = (1.3, 0); D = (3.5, 0)
    A = _meet(Bp, 70, C, 85)
    E = _meet(D, 135, C, 85)
    Fp = _meet(D, 135, Bp, 70)
    F.seg(Bp, D); F.seg(Bp, A); F.seg(A, C); F.seg(D, Fp)
    for p, n, d in ((A, 'A', (0, 0.22)), (Bp, 'B', (-0.2, -0.12)), (C, 'C', (0, -0.25)), (D, 'D', (0.2, -0.12)), (E, 'E', (0.22, 0.12)),
                    (Fp, 'F', (-0.22, 0.05))):
        F.pt(p, n, d)
    F.angle(Bp, C, A, '70°', r=0.3, pad=0.22, size=9)
    F.angle(E, A, Fp, '50°', r=0.22, pad=0.22, size=9)
    F.angle(D, Bp, E, '45°', r=0.45, pad=0.22, size=9)
    F.angle(E, C, D, '50°', r=0.22, color=F.B, pad=0.22, size=9)
    F.angle(C, D, A, '85°', r=0.28, color=F.B, pad=0.22, size=9)


def q20(F):   # line PX ∥ AB through P: angle between PA and PX (left) = PAB = 70° (alternate); so PC makes 70° + 30° = 100° with that
    #           line, i.e. 80° with its right part; DCP and that 80° are co-interior angles: DCP = 180° − 80° = 100°
    A = (0, 0); Bp = (3.6, 0)
    P = _dir(A, 70, 3.6)
    C = (P[0] + (P[1] - 1.5) * math.tan(math.radians(10)), 1.5)
    D = (C[0] + 2.3, C[1])
    F.seg(A, Bp); F.seg(A, P); F.seg(P, C); F.seg(C, D)
    L = (P[0] - 1.3, P[1]); R = (P[0] + 1.8, P[1])
    F.dash(L, R)
    for p, n, d in ((A, 'A', (-0.2, -0.1)), (Bp, 'B', (0.2, -0.1)), (P, 'P', (0, 0.25)), (C, 'C', (-0.22, -0.12)), (D, 'D', (0.2, -0.1)),
                    (L, 'X', (-0.2, 0)), (R, 'Y', (0.2, 0))):
        F.pt(p, n, d)
    F.angle(A, Bp, P, '70°', r=0.5, pad=0.3, size=9)
    F.angle(P, A, C, '30°', r=0.75, pad=0.3, size=9)
    F.angle(P, L, A, '70°', r=0.45, color=F.B, pad=0.3, size=9)
    F.angle(P, C, R, '80°', r=0.5, color=F.B, pad=0.3, size=9)
    F.angle(C, D, P, '100°', r=0.4, color=F.B, pad=0.35, size=9)
