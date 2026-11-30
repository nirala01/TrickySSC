# Solution figures — SSC MTS 2025, 09 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def _dir(p, deg, L):
    return (p[0] + L * math.cos(math.radians(deg)), p[1] + L * math.sin(math.radians(deg)))


def q08(F):   # OM ⟂ AB bisects the chord: AM = 10; triangle AOB is right-angled isosceles, r = 10√2, OM = AM = 10
    O = (0, 0); r = 2.6
    A = _dir(O, 225, r); Bp = _dir(O, 315, r)
    M = ((A[0] + Bp[0]) / 2, (A[1] + Bp[1]) / 2)
    F.circle(O, r)
    F.seg(A, Bp); F.seg(O, A); F.seg(O, Bp)
    F.dash(O, M, color=F.B)
    F.right(M, Bp, O, s=0.17, color=F.B)
    F.angle(O, A, Bp, '90°', r=0.35, pad=0.22, size=9)
    for p, n, d in ((O, 'O', (0, 0.25)), (A, 'A', (-0.25, -0.12)), (Bp, 'B', (0.25, -0.12)), (M, 'M', (0, 0.25 - 0.55))):
        F.pt(p, n, d)
    F.text((M[0] + 0.75, M[1] - 0.3), '20 cm', size=10)
    F.mid(O, A, r'$10\sqrt{2}$', off=0.35, color=F.B)
    F.text((M[0] + 0.22, M[1] + 0.75), '10', size=10, color=F.B)


def q18(F):   # dashed line through E parallel to AB: 180° − 100° = 80° and 180° − 140° = 40° (co-interior); x = 80° + 40° = 120°
    E = (0, 0)
    A = _dir(E, 80, 1.6); C = _dir(E, -40, 1.6)
    Bp = (4.0, A[1]); D = (4.0, C[1]); Fq = (3.2, 0)
    F.seg(A, Bp); F.seg(C, D); F.seg(E, A); F.seg(E, C)
    F.dash(E, Fq, color=F.B)
    for p, n, d in ((A, 'A', (-0.1, 0.22)), (Bp, 'B', (0.2, 0)), (C, 'C', (-0.1, -0.24)), (D, 'D', (0.2, 0)), (E, 'E', (-0.22, 0))):
        F.pt(p, n, d)
    F.angle(A, Bp, E, '100°', r=0.3, pad=0.3, size=9)
    F.angle(C, E, D, '140°', r=0.3, pad=0.3, size=9)
    F.angle(E, Fq, A, '80°', r=0.45, color=F.B, pad=0.25, size=9)
    F.angle(E, C, Fq, '40°', r=0.45, color=F.B, pad=0.25, size=9)
    F.angle(E, C, A, 'x = 120°', r=0.85, color=F.B, pad=0.55, size=10)


def q19(F):   # dashed line through P parallel to AB: 70° with PA (alternate) and 180° − 110° = 70° with PC (co-interior); APC = 180° − 70° − 70° = 40°
    A = (0, 0); Bp = (3.6, 0)
    P = _dir(A, 70, 3.0)
    C = _dir(P, -70, 1.2)
    D = (4.2, C[1])
    E = (P[0] - 1.4, P[1]); Fq = (P[0] + 1.8, P[1])
    F.seg(A, Bp); F.seg(A, P); F.seg(P, C); F.seg(C, D)
    F.dash(E, Fq, color=F.B)
    for p, n, d in ((A, 'A', (-0.2, -0.1)), (Bp, 'B', (0.2, -0.05)), (P, 'P', (0, 0.25)), (C, 'C', (-0.05, -0.25)), (D, 'D', (0.2, 0))):
        F.pt(p, n, d)
    F.angle(A, Bp, P, '70°', r=0.45)
    F.angle(C, D, P, '110°', r=0.3, pad=0.3, size=9)
    F.angle(P, A, E, '70°', r=0.35, color=F.B, pad=0.3, size=9)
    F.angle(P, Fq, C, '70°', r=0.35, color=F.B, pad=0.3, size=9)
    F.angle(P, C, A, '40°', r=0.7, color=F.B, pad=0.25, size=9)


def q20(F):   # PQ ∥ BC: angle B = APQ = 75° (corresponding), angle PCB = QPC = 45° (alternate); in triangle PBC, CPB = 180° − 75° − 45° = 60°
    Bp = (0, 0); C = (4.0, 0)
    u = (math.cos(math.radians(75)), math.sin(math.radians(75)))
    v = (math.cos(math.radians(135)), math.sin(math.radians(135)))
    # P = s·u = C + t·v
    det = u[0] * (-v[1]) - (-v[0]) * u[1]
    s = (C[0] * (-v[1]) - (-v[0]) * C[1]) / det
    P = (s * u[0], s * u[1])
    A = (4.2 * u[0], 4.2 * u[1])
    t = P[1] / A[1]
    Q = (C[0] + (A[0] - C[0]) * t, P[1])
    F.poly([A, Bp, C]); F.seg(P, Q); F.seg(P, C)
    for p, n, d in ((A, 'A', (0, 0.25)), (Bp, 'B', (-0.22, -0.12)), (C, 'C', (0.22, -0.12)), (P, 'P', (-0.25, 0.05)), (Q, 'Q', (0.25, 0.05))):
        F.pt(p, n, d)
    F.angle(P, A, Q, '75°', r=0.35, pad=0.25, size=9)
    F.angle(P, Q, C, '45°', r=0.6, pad=0.25, size=9)
    F.angle(P, C, Bp, '60°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(Bp, C, P, '75°', r=0.4, color=F.B, pad=0.25, size=9)
    F.angle(C, P, Bp, '45°', r=0.7, color=F.B, pad=0.25, size=9)
