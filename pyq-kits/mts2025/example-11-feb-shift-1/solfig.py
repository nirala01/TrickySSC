# Solution figures — SSC MTS 2025, 11 Feb 2026 Shift 1. One function per question: qNN(F). No words, only names/numbers/symbols.


def q10(F):   # square of side s = 6 and rectangle of breadth s/2 = 3, length 3 + 9 = 12: both areas 36 m²
    F.rect(0, 0, 1.8, 1.8)
    F.text((0.9, 0.9), '36 m²', color=F.B, size=10)
    F.text((0.9, -0.28), 's = 6 m', color=F.B, size=10)
    F.text((-0.42, 0.9), '6 m', color=F.B, size=10)
    F.text((2.4, 0.9), '=', size=14)
    F.rect(2.9, 0.45, 3.6, 0.9)
    F.text((4.7, 0.9), '36 m²', color=F.B, size=10)
    F.text((4.7, 0.17), 's/2 + 9 = 12 m', color=F.B, size=10)
    F.text((6.65, 0.9), 's/2 = 3 m', color=F.B, size=10, ha='left')
