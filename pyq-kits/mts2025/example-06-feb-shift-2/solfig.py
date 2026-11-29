# Solution figures — SSC MTS 2025, 06 Feb 2026 Shift 2. One function per question: qNN(F). No words, only names/numbers/symbols.
import math
from solfig import along


def q04(F):   # angle bisector AD: BD : DC = AB : AC = 2 : 3
    B, C, A, D = (0, 0), (5, 0), (1.52, 2.35), (2, 0)
    F.poly([A, B, C]); F.dash(A, D, color=F.B)
    F.pt(A, 'A', (0, 0.22)); F.pt(B, 'B', (-0.2, -0.1)); F.pt(C, 'C', (0.2, -0.1)); F.pt(D, 'D', (0, -0.25))
    F.mid(B, A, '28 cm', 0.42); F.mid(A, C, '42 cm', 0.42)
    F.mid(B, D, '20 cm', -0.25, color=F.B); F.mid(D, C, '30 cm', -0.25, color=F.B)
    F.angle(A, B, D, r=0.45); F.angle(A, D, C, r=0.55)
    F.text((2.5, -0.75), 'BD : DC = 28 : 42 = 2 : 3', color=F.B, size=10)


def q13(F):   # rectangle 9 by 6
    F.rect(0, 0, 4.5, 3)
    F.text((2.25, -0.3), '9 cm'); F.text((4.95, 1.5), '6 cm', color=F.B)
    F.text((2.25, 1.5), '54 cm²'); F.text((2.25, -0.8), '2 × (9 + 6) = 30 cm', color=F.B, size=10)


def q15(F):   # rectangle with diagonal 13: 5, 12, 13
    F.rect(0, 0, 4.8, 2); F.dash((0, 2), (4.8, 0), color='black'); F.right((0, 0), (1, 0), (0, 1))
    F.text((-0.45, 1), '5 cm'); F.mid((0, 2), (4.8, 0), '13 cm', 0.3)
    F.text((2.4, -0.3), '12 cm', color=F.B); F.text((2.4, -0.8), '5 × 12 = 60 cm²', color=F.B, size=10)


def q16(F):   # rectangle 24 by 8, diagonal 8√10
    F.rect(0, 0, 4.8, 1.6); F.dash((0, 0), (4.8, 1.6), color=F.B); F.right((4.8, 0), (3.8, 0), (4.8, 1))
    F.text((2.4, -0.3), '3b = 24 cm', color=F.B); F.text((5.45, 0.8), 'b = 8 cm', color=F.B)
    F.mid((0, 0), (4.8, 1.6), '8√10 cm', 0.3, color=F.B)


def q19(F):   # corresponding angle 74°, then linear pair 106°
    d = (math.cos(math.radians(74)), math.sin(math.radians(74)))
    A, Bp, C, D = (0, 2), (4.4, 2), (0, 0.4), (4.4, 0.4)
    R = (2.3, 2); S = (R[0] - 1.6 / d[1] * d[0], 0.4)
    P = (R[0] + 1.4 * d[0], R[1] + 1.4 * d[1]); Q = (S[0] - 1.15 * d[0], S[1] - 1.15 * d[1])
    F.seg(A, Bp); F.seg(C, D); F.seg(P, Q)
    for p, n, o in ((A, 'A', (-0.2, 0)), (Bp, 'B', (0.2, 0)), (C, 'C', (-0.2, 0)), (D, 'D', (0.2, 0)), (P, 'P', (0.1, 0.2)),
                    (Q, 'Q', (-0.05, -0.22)), (R, 'R', (-0.25, 0.2)), (S, 'S', (-0.25, 0.2))):
        F.pt(p, n, o)
    F.angle(R, P, Bp, '74°', r=0.45); F.angle(S, R, D, '74°', r=0.45, color=F.B); F.angle(S, D, Q, '106°', r=0.35, color=F.B, pad=0.42)


def q20(F):   # line XY through C parallel to AB and DE: 60° + 60° + 60° = 180°
    A, B = (0, 2), (1.3, 2); C = (B[0] + 1.8 * 0.5, B[1] - 1.8 * 0.866)
    D = (C[0] + 3.0 * 0.5, C[1] + 3.0 * 0.866); E = (D[0] + 1.6, D[1])
    X, Y = (C[0] - 1.7, C[1]), (C[0] + 1.9, C[1])
    F.seg(A, B); F.seg(B, C); F.seg(C, D); F.seg(D, E); F.dash(X, Y)
    for p, n, o in ((A, 'A', (-0.2, 0)), (B, 'B', (0.05, 0.22)), (C, 'C', (0, -0.25)), (D, 'D', (-0.05, 0.22)), (E, 'E', (0.2, 0)),
                    (X, 'X', (-0.2, 0)), (Y, 'Y', (0.2, 0))):
        F.pt(p, n, o)
    F.angle(B, A, C, '120°', r=0.3, pad=0.42); F.angle(D, E, C, '120°', r=0.3, pad=0.42)
    F.angle(C, X, B, '60°', r=0.55, color=F.B, pad=0.3, size=9); F.angle(C, Y, D, '60°', r=0.55, color=F.B, pad=0.3, size=9)
    F.angle(C, B, D, '60°', r=0.85, color=F.B, pad=0.3)
