# Solution figures — SSC MTS 2025, 10 Feb 2026 Shift 1. One function per question: qNN(F). No words, only names/numbers/symbols.


def q09(F):   # √(a² + b²) = 25 with a = 15: the 15–20–25 right triangle, other number 20
    A, B, C = (0, 0), (4.0, 0), (0, 3.0)
    F.poly([A, B, C]); F.right(A, B, C)
    F.mid(A, C, '15', off=0.35)
    F.mid(B, A, '20', off=0.35, color=F.B)
    F.mid(B, C, '25', off=-0.4)
    F.text((2.0, -1.05), '25² − 15² = 625 − 225 = 400 = 20²', color=F.B, size=10)
