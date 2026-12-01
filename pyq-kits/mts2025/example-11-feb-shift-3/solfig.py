# Solution figures — SSC MTS 2025, 11 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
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


def q07(F):   # OM ⊥ AB: AM = 12, OM = 5, so OA = 13; ON ⊥ CD: CN = 9, ON = √(169 − 81) = √88 = 2√22
    r = 13.0
    O = (0.0, 0.0)
    F.circle(O, r)
    M = (0.0, 5.0); A = (-12.0, 5.0); Bp = (12.0, 5.0)
    d = math.sqrt(88); N = (0.0, -d); C = (-9.0, -d); D = (9.0, -d)
    F.seg(A, Bp); F.seg(C, D)
    F.seg(O, M); F.seg(O, A, color=F.B)
    F.dash(O, N, color=F.B); F.dash(O, C, color=F.B)
    F.right(M, Bp, O, s=0.9); F.right(N, D, O, s=0.9)
    for p, n, d0 in ((O, 'O', (0.9, 0.0)), (A, 'A', (-1.0, 0.4)), (Bp, 'B', (1.0, 0.4)), (M, 'M', (0.0, 1.0)),
                     (C, 'C', (-1.0, -0.4)), (D, 'D', (1.0, -0.4)), (N, 'N', (0.0, -1.1))):
        F.pt(p, n, d0)
    F.mid(M, Bp, '12', off=0.9, size=10)
    F.mid(O, M, '5', off=-0.9, size=10)
    F.mid(O, A, '13', off=1.0, color=F.B, size=10)
    F.mid(N, D, '9', off=-0.9, size=10)
    F.mid(O, N, '2√22', off=2.6, color=F.B, size=10)
    F.mid(O, C, '13', off=-1.0, color=F.B, size=10)


def q18(F):   # ∠ACB = 180° − 120° = 60°; exterior angle: ∠BAC = 120° − 65° = 55°
    Bp = (0.0, 0.0); C = (3.0, 0.0); D = (4.4, 0.0)
    A = _meet(Bp, 65, C, 120)
    F.seg(Bp, D); F.seg(Bp, A); F.seg(A, C)
    for p, n, d in ((A, 'A', (0, 0.25)), (Bp, 'B', (-0.2, -0.18)), (C, 'C', (0, -0.25)), (D, 'D', (0.2, -0.15))):
        F.pt(p, n, d)
    F.angle(Bp, C, A, '65°', r=0.45, pad=0.28, size=9)
    F.angle(C, D, A, '120°', r=0.35, pad=0.3, size=9)
    F.angle(C, A, Bp, '60°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(A, Bp, C, '55°', r=0.4, color=F.B, pad=0.28, size=9)


def q19(F):   # reflex angle inside at V = 360° − 150° = 210°; angle sum of the quadrilateral: Q = 360° − 70° − 20° − 210° = 60°
    V = (0.0, 0.0)
    Tp = _dir(V, 112, 1.6); U = _dir(V, 248, 1.6)
    R = _meet(Tp, 292 + 70, U, 68 - 20)
    F.poly([Tp, V, U, R])
    for p, n, d in ((Tp, 'T', (-0.15, 0.2)), (V, 'V', (-0.05, 0.42)), (U, 'U', (-0.15, -0.2)), (R, 'R', (0.22, 0.0))):
        F.pt(p, n, d)
    F.angle(Tp, V, R, '70°', r=0.4, pad=0.28, size=9)
    F.angle(U, V, R, '20°', r=0.55, pad=0.3, size=9)
    F.angle(V, Tp, U, '150°', r=0.2, pad=0.3, size=9)
    # reflex angle inside the figure at V, drawn as the arc on the right side of V
    from matplotlib.patches import Arc
    a1 = math.degrees(math.atan2(U[1] - V[1], U[0] - V[0])) % 360
    a2 = math.degrees(math.atan2(Tp[1] - V[1], Tp[0] - V[0])) % 360
    F.ax.add_patch(Arc(V, 0.8, 0.8, theta1=a1, theta2=a2 + 360 if a2 < a1 else a2, color=F.B, lw=1.2))
    F.text((V[0] + 0.24, V[1] - 0.02), '210°', size=8, color=F.B)
    F.angle(R, Tp, U, 'Q = 60°', r=0.5, color=F.B, pad=0.55, size=9)


def q20(F):   # AB ∥ EF: ∠PEQ = ∠APE = 60° (alternate); ED ∥ CB: ∠EQC = ∠PEF = 60°
    t = 1 / math.tan(math.radians(60))
    E = (0.0, 0.0); P = (2 * t, 2.0); Dp = _dir(P, 60, 0.8)
    Bp = (3.0, 2.0); Q = (3.0 - 2 * t, 0.0); C = _dir(Q, 240, 0.9)
    A = (-0.4, 2.0); Fp = (3.4, 0.0)
    F.seg(A, Bp); F.seg(E, Fp); F.seg(E, Dp); F.seg(Bp, C)
    for p, n, d in ((A, 'A', (-0.2, 0)), (P, 'P', (-0.05, 0.22)), (Bp, 'B', (0.2, 0.05)), (Dp, 'D', (0.12, 0.15)),
                    (E, 'E', (-0.2, 0)), (Q, 'Q', (0.15, -0.22)), (Fp, 'F', (0.2, 0)), (C, 'C', (-0.15, -0.15))):
        F.pt(p, n, d)
    F.angle(P, A, E, '60°', r=0.35, pad=0.3, size=9)
    F.angle(E, P, Fp, '60°', r=0.35, color=F.B, pad=0.3, size=9)
    F.angle(Q, E, C, '60°', r=0.35, color=F.B, pad=0.3, size=9)
