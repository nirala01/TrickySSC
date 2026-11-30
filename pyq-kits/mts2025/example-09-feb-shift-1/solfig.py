# Solution figures — SSC MTS 2025, 09 Feb 2026 Shift 1. One function per question: qNN(F). No words, only names/numbers/symbols.


def q09(F):   # rectangle 36 m by 49 m and the square of the same area: side 42 m
    F.rect(0, 0, 3.6, 4.9); F.text((1.8, -0.35), '36 m'); F.text((-0.8, 2.45), '49 m')
    F.text((1.8, 2.45), '1764 m²', color=F.B, size=10)
    F.text((5.0, 2.45), '=', size=14)
    F.rect(6.0, 0.35, 4.2, 4.2); F.text((8.1, -0.0), '42 m', color=F.B); F.text((10.95, 2.45), '42 m', color=F.B)
    F.text((8.1, 2.45), '1764 m²', color=F.B, size=10)
    F.text((5.1, -0.95), '√1764 = 42', color=F.B, size=10)
