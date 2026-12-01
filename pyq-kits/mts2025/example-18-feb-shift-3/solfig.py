# Solution figures — SSC MTS 2025, 18 Feb 2026 Shift 3. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def _dir(p, deg, L):
    return (p[0] + L * math.cos(math.radians(deg)), p[1] + L * math.sin(math.radians(deg)))


def q13(F):   # AB ∥ CD: ∠CSP = ∠ARP = 115° (corresponding); ∠DSQ = ∠CSP = 115° (vertically opposite)
    R = (0.0, 0.0); S = (2.0, 0.0)
    P = (-1.2, 0.0); Q = (3.4, 0.0)
    A = _dir(R, 65, 1.6); Bp = _dir(R, 245, 1.6)
    C = _dir(S, 65, 1.6); D = _dir(S, 245, 1.6)
    F.seg(P, Q); F.seg(Bp, A); F.seg(D, C)
    for p, n, d in ((A, 'A', (0.05, 0.2)), (Bp, 'B', (-0.05, -0.2)), (C, 'C', (0.05, 0.2)), (D, 'D', (-0.05, -0.2)),
                    (P, 'P', (-0.22, 0.0)), (Q, 'Q', (0.22, 0.0)), (R, 'R', (0.2, -0.22)), (S, 'S', (0.3, 0.2))):
        F.pt(p, n, d)
    F.angle(R, A, P, '115°', r=0.35, pad=0.32, size=9)
    F.angle(S, C, R, '115°', r=0.35, color=F.B, pad=0.32, size=9)
    F.angle(S, D, Q, '115°', r=0.35, color=F.B, pad=0.32, size=9)


def q14(F):   # △PSQ ≅ △RSQ (SSS), so ∠PSQ = ∠RSQ; ∠PSQ + ∠RSQ = 360° − 150° = 210°, each = 105°
    S = (0.0, 0.0); Q = (3.0, 0.0)
    P = _dir(S, 105, 1.4); R = _dir(S, 255, 1.4)
    F.seg(P, Q); F.seg(R, Q); F.seg(S, P); F.seg(S, R); F.seg(S, Q)
    for p, n, d in ((P, 'P', (-0.15, 0.18)), (R, 'R', (-0.15, -0.18)), (S, 'S', (0.13, -0.13)), (Q, 'Q', (0.22, 0.0))):
        F.pt(p, n, d)
    F.tick(P, Q, 2); F.tick(R, Q, 2); F.tick(S, P, 1); F.tick(S, R, 1)
    F.angle(S, R, P, '150°', r=0.3, pad=0.32, size=9)
    F.angle(S, P, Q, '105°', r=0.3, color=F.B, pad=0.3, size=9)
    F.angle(S, Q, R, '105°', r=0.42, color=F.B, pad=0.32, size=9)
