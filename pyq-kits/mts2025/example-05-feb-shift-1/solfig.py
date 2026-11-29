# Solution figures — SSC MTS 2025, 05 Feb 2026 Shift 1. One function per question: qNN(F). No words, only names/numbers/symbols.
import math


def q06(F):   # hemisphere (r = 7) recast into a cone of the same radius: h = 2r
    F.half_disc((1.1, 0.3), 1.0); F.dash((1.1, 0.3), (2.1, 0.3), color='black'); F.text((1.6, 0.08), 'r = 7 cm', size=10)
    F.arrow((2.5, 1.1), (3.3, 1.1))
    F.poly([(3.6, 0.3), (5.6, 0.3), (4.6, 2.3)]); F.dash((4.6, 0.3), (4.6, 2.3), color=F.B); F.right((4.6, 0.3), (5.6, 0.3), (4.6, 2.3), s=0.18)
    F.text((5.1, 0.08), 'r = 7 cm', size=10); F.text((5.75, 1.45), 'h = 14 cm', color=F.B, size=10, ha='left')
    F.text((2.9, -0.45), '⅔ π r³ = ⅓ π r² h   →   h = 2r', color=F.B, size=10)


def q07(F):   # hollow shell R = 18, r = 14 → balls of radius 2
    c = (1.5, 1.5)
    F.circle(c, 1.5, fill='#E5E7EB'); F.circle(c, 1.167, fill='white')
    F.seg(c, (3.0, 1.5), lw=1.1); F.text((2.0, 1.68), 'R = 18 cm', size=9)
    e = (c[0] + 1.167 * math.cos(math.radians(215)), c[1] + 1.167 * math.sin(math.radians(215)))
    F.seg(c, e, lw=1.1); F.text((1.5, 0.92), 'r = 14 cm', size=9)
    F.arrow((3.3, 1.5), (4.0, 1.5))
    F.circle((4.5, 1.5), 0.17, fill='#E5E7EB'); F.text((4.5, 1.1), '2 cm', size=9); F.text((5.15, 1.5), '× 386', color=F.B)
    F.text((2.6, -0.4), '(18³ − 14³) ÷ 2³ = 3088 ÷ 8 = 386', color=F.B, size=10)


def q08(F):   # rectangle 54 by 20 and the square of the same perimeter
    F.rect(0, 0.4, 2.7, 1.0); F.text((1.35, 0.18), '54 cm'); F.text((-0.55, 0.9), '20 cm')
    F.text((1.35, -0.25), '2 × (54 + 20) = 148 cm', size=9)
    F.rect(3.7, 0, 1.85, 1.85); F.text((4.62, -0.22), '37 cm', color=F.B); F.text((6.1, 0.92), '37 cm', color=F.B)
    F.text((4.62, 0.92), '1369 cm²', color=F.B); F.text((4.62, -0.6), '148 ÷ 4 = 37 cm', color=F.B, size=9)


def q09(F):   # rectangle 40 by 25 with a right triangle (12, 8) cut from a corner
    F.rect(0, 0, 4, 2.5); F.poly([(4, 2.5), (2.8, 2.5), (4, 1.7)], fill='#E5E7EB', hatch='///')
    F.text((2, -0.25), '40 cm'); F.text((-0.42, 1.25), '25 cm'); F.text((3.4, 2.7), '12 cm', size=10); F.text((4.4, 2.1), '8 cm', size=10)
    F.text((1.9, 1.2), '1000 − 48 = 952 cm²', color=F.B, size=10)


def q11(F):   # equilateral triangle of side 18: altitude 9√3
    B, C, A, M = (0, 0), (3.6, 0), (1.8, 3.118), (1.8, 0)
    F.poly([A, B, C]); F.dash(A, M, color=F.B); F.right(M, C, A, s=0.2)
    F.mid(B, A, '18 cm', 0.42, color=F.B); F.mid(A, C, '18 cm', 0.42, color=F.B)
    F.text((0.9, -0.25), '9 cm', size=10); F.text((2.7, -0.25), '9 cm', size=10); F.text((2.35, 1.2), '9√3 cm', color=F.B, size=10)
    F.angle(B, C, A, '60°', r=0.4, pad=0.3, size=9)
