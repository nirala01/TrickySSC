# Solution figures — SSC MTS 2025, 06 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def q19(F):   # corresponding angle RSD = 82°, then vertically opposite angle QSC = 82°
    d = (math.cos(math.radians(82)), math.sin(math.radians(82)))
    A, Bp, C, D = (0, 2), (4.4, 2), (0, 0.4), (4.4, 0.4)
    R = (2.3, 2); S = (R[0] - 1.6 / d[1] * d[0], 0.4)
    P = (R[0] + 1.4 * d[0], R[1] + 1.4 * d[1]); Q = (S[0] - 1.3 * d[0], S[1] - 1.3 * d[1])
    F.seg(A, Bp); F.seg(C, D); F.seg(P, Q)
    for p, n, o in ((A, 'A', (-0.2, 0)), (Bp, 'B', (0.2, 0)), (C, 'C', (-0.2, 0)), (D, 'D', (0.2, 0)), (P, 'P', (0.12, 0.18)),
                    (Q, 'Q', (-0.1, -0.2)), (R, 'R', (-0.28, 0.2)), (S, 'S', (-0.28, 0.2))):
        F.pt(p, n, o)
    F.angle(R, P, Bp, '82°', r=0.45)
    F.angle(S, R, D, '82°', r=0.45, color=F.B)
    F.angle(S, C, Q, '82°', r=0.45, color=F.B)


def q20(F):   # alternate angle CED = 32°, exterior angle ACD = 43° + 32° = 75°
    c32, s32 = math.cos(math.radians(32)), math.sin(math.radians(32))
    c43, s43 = math.cos(math.radians(43)), math.sin(math.radians(43))
    D, E = (0, 0), (4, 0)
    t = 4 / (c43 + s43 / s32 * c32)
    C = (t * c43, t * s43)
    A = (E[0] - 4.6 * c32, E[1] + 4.6 * s32); B = (3.7, A[1])
    F.seg(A, B); F.seg(A, E); F.seg(D, E); F.seg(D, C)
    for p, n, o in ((A, 'A', (-0.2, 0.05)), (B, 'B', (0.2, 0.05)), (C, 'C', (0.12, 0.28)), (D, 'D', (-0.2, 0)), (E, 'E', (0.2, 0))):
        F.pt(p, n, o)
    F.angle(A, B, C, '32°', r=0.7, pad=0.3)
    F.angle(D, E, C, '43°', r=0.6, pad=0.32)
    F.angle(E, D, C, '32°', r=0.75, color=F.B, pad=0.32)
    F.angle(C, A, D, '75°', r=0.4, color=F.B, pad=0.36)
    F.text((2.0, -0.55), '43° + 32° = 75°', color=F.B, size=10)
