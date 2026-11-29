# Solution figures — SSC MTS 2025, 05 Feb 2026 Shift 2. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def q16(F):   # 3 : 4 : 5 with perimeter 54 → 13.5, 18, 22.5 (right-angled)
    O, X, Y = (0, 0), (3.6, 0), (0, 2.7)
    F.poly([O, X, Y]); F.right(O, X, Y)
    F.text((1.8, -0.3), '4k = 18 cm', color=F.B); F.text((-0.85, 1.35), '3k = 13.5 cm', color=F.B)
    F.text((2.05, 1.55), '5k = 22.5 cm', color=F.B, ha='left')
    F.text((1.8, -0.8), '½ × 18 × 13.5 = 121.5 cm²', color=F.B, size=10)


def q17(F):   # right angle at A: base 15, height 13
    A, B, C = (0, 0), (3.75, 0), (0, 3.25)
    F.poly([A, B, C]); F.right(A, B, C)
    F.pt(A, 'A', (-0.2, -0.2)); F.pt(B, 'B', (0.2, -0.1)); F.pt(C, 'C', (0, 0.22))
    F.text((1.9, -0.3), '15 cm'); F.text((-0.5, 1.6), '13 cm'); F.angle(A, B, C, '90°', r=0.0001, pad=0.62, size=9)
    F.text((1.9, -0.85), '½ × 15 × 13 = 97.5 cm²', color=F.B, size=10)


def q19(F):   # exterior angle at D of the big triangle ABD = (x + y) + z
    C, D = (2.6, 0), (4.2, 0); t = 1.6 * math.sin(math.radians(40)) / math.sin(math.radians(35))
    A = (C[0] + t * math.cos(math.radians(105)), t * math.sin(math.radians(105))); B = (0.5, 0); Z = (5.2, 0)
    F.seg(B, Z); F.seg(A, B); F.seg(A, C); F.seg(A, D)
    F.pt(A, 'A', (0, 0.22)); F.pt(B, 'B', (-0.2, -0.1)); F.pt(C, 'C', (0, -0.25)); F.pt(D, 'D', (0, -0.25))
    F.angle(B, C, A, 'z', r=0.35, pad=0.25); F.angle(A, B, C, 'x', r=0.4, pad=0.22); F.angle(A, C, D, 'y', r=0.55, pad=0.2, size=9)
    F.angle(C, D, A, '105°', r=0.25, pad=0.42, size=9); F.angle(D, Z, A, '140°', r=0.25, pad=0.45, size=9)
    F.angle(D, A, C, '40°', r=0.5, color=F.B, pad=0.3, size=9)
    F.text((2.8, -0.75), 'y = 35°,  x + z = 105°,  x + y + z = 140°', color=F.B, size=10)


def q20(F):   # corresponding angle at P, equal sides PQ = QR give the same angle at R (drawn wider than scale)
    d = (math.cos(math.radians(70)), math.sin(math.radians(70)))
    A, B, C, D = (0, 2.6), (4.2, 2.6), (0, 0.2), (4.2, 0.2); Q = (2.1, 2.6)
    P = (Q[0] - 2.4 / d[1] * d[0], 0.2); R = (2 * Q[0] - P[0], 0.2)
    S = (Q[0] + 0.9 * d[0], Q[1] + 0.9 * d[1]); T = (P[0] - 0.8 * d[0], P[1] - 0.8 * d[1])
    F.seg(A, B); F.seg(C, D); F.seg(S, T); F.seg(Q, R); F.tick(P, Q); F.tick(Q, R)
    for p, n, o in ((A, 'A', (-0.2, 0)), (B, 'B', (0.2, 0)), (C, 'C', (-0.2, 0)), (D, 'D', (0.2, 0)), (S, 'S', (0.1, 0.2)),
                    (T, 'T', (-0.05, -0.22)), (Q, 'Q', (-0.25, 0.2)), (P, 'P', (-0.25, 0.2)), (R, 'R', (0.25, 0.2))):
        F.pt(p, n, o)
    F.angle(Q, B, S, '82°', r=0.4, pad=0.3, size=9)
    F.angle(P, R, Q, '82°', r=0.4, color=F.B, pad=0.3, size=9); F.angle(R, Q, P, '82°', r=0.4, color=F.B, pad=0.3, size=9)
