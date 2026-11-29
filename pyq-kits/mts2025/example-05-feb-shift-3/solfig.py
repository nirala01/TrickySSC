# Solution figures — SSC MTS 2025, 05 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def q19(F):   # linear pair at C (25°), then angle sum (70°)
    A, B, C = (0, 0), (3, 0), (1.5, 2.6); D = (C[0] + 0.33 * 1.5, C[1] + 0.33 * 2.6)
    F.poly([A, B, C]); F.seg(C, D)
    F.pt(A, 'A', (-0.2, -0.1)); F.pt(B, 'B', (0.2, -0.1)); F.pt(C, 'C', (-0.25, 0.05)); F.pt(D, 'D', (0.15, 0.15))
    F.angle(B, A, C, '85°', r=0.4); F.angle(C, B, D, '155°', r=0.3, pad=0.5)
    F.angle(C, A, B, '25°', r=0.6, color=F.B, pad=0.3); F.angle(A, B, C, '70°', r=0.45, color=F.B)


def q20(F):   # linear pairs at S (55°) and R (70°), then angle sum (55°)
    S, R = (0.9, 0), (2.9, 0); t = 2 * math.sin(math.radians(70)) / math.sin(math.radians(55))
    P = (S[0] + t * math.cos(math.radians(55)), t * math.sin(math.radians(55))); Q, T = (-0.9, 0), (4.1, 0)
    F.seg(Q, T); F.seg(P, Q); F.seg(P, S); F.seg(P, R)
    F.pt(P, 'P', (0, 0.22)); F.pt(Q, 'Q', (-0.1, -0.25)); F.pt(S, 'S', (0, -0.25)); F.pt(R, 'R', (0, -0.25)); F.pt(T, 'T', (0.1, -0.25))
    F.angle(S, P, Q, r=0.22); F.text((0.3, 0.22), '125°', size=9); F.angle(R, T, P, '110°', r=0.3, pad=0.45, size=9)
    F.angle(S, R, P, '55°', r=0.45, color=F.B, pad=0.28, size=9); F.angle(R, P, S, '70°', r=0.4, color=F.B, pad=0.28, size=9)
    F.angle(P, S, R, '55°', r=0.5, color=F.B, pad=0.28, size=9)
