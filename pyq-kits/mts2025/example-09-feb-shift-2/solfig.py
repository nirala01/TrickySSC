# Solution figures — SSC MTS 2025, 09 Feb 2026 Shift 2. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def q18(F):   # AOD and AOC form a linear pair on line CD: AOC = 180° − 75° = 105°
    O = (2.3, 1.5)
    C, D = (0.1, 1.5), (4.5, 1.5)
    a = math.radians(75)
    A = (O[0] + 1.6 * math.cos(a), O[1] + 1.6 * math.sin(a))
    Bp = (O[0] - 1.6 * math.cos(a), O[1] - 1.6 * math.sin(a))
    F.seg(C, D); F.seg(A, Bp)
    for p, n, o in ((A, 'A', (0.05, 0.2)), (Bp, 'B', (-0.05, -0.2)), (C, 'C', (-0.2, 0)), (D, 'D', (0.2, 0)), (O, 'O', (0.18, -0.22))):
        F.pt(p, n, o)
    F.angle(O, D, A, '75°', r=0.45)
    F.angle(O, A, C, '105°', r=0.55, color=F.B, pad=0.4)


def q20(F):   # dashed line through P parallel to AB: 55° (alternate) and 180° − 115° = 65° (co-interior); APC = 180° − 55° − 65° = 60°
    A = (0, 0); Bp = (3.8, 0)
    P = (A[0] + 3.2 * math.cos(math.radians(55)), A[1] + 3.2 * math.sin(math.radians(55)))
    C = (P[0] + 1.8 * math.cos(math.radians(-65)), P[1] + 1.8 * math.sin(math.radians(-65)))
    D = (5.0, C[1])
    E = (P[0] - 1.6, P[1]); Fq = (P[0] + 2.8, P[1])
    F.seg(A, Bp); F.seg(A, P); F.seg(P, C); F.seg(C, D)
    F.dash(E, Fq, color=F.B)
    for p, n, o in ((A, 'A', (-0.2, -0.12)), (Bp, 'B', (0.2, -0.05)), (P, 'P', (0, 0.25)), (C, 'C', (-0.08, -0.25)), (D, 'D', (0.2, 0))):
        F.pt(p, n, o)
    F.angle(A, Bp, P, '55°', r=0.45)
    F.angle(C, D, P, '115°', r=0.3, pad=0.3, size=9)
    F.angle(P, A, E, '55°', r=0.35, color=F.B, pad=0.3)
    F.angle(P, Fq, C, '65°', r=0.35, color=F.B, pad=0.3)
    F.angle(P, C, A, '60°', r=0.75, color=F.B, pad=0.3)
