S = {}
S[95] = dict(raw=r"""Step 1: Let CP = x
SP = 1.25x.
Step 2: New case
New CP = 0.65x; new SP = 1.25x − 732; profit 36% ⇒ new SP = 1.36 × 0.65x = 0.884x.
Step 3: Equate
1.25x − 732 = 0.884x ⇒ 0.366x = 732.
Step 4: Cost price
x = ₹2,000.""", trick=r"Check: SP 2500; new CP 1300 × 1.36 = 1768 = 2500 − 732 ✓.")
S[96] = dict(raw=r"""Step 1: Compare letters
E→V, X→C, A→Z, M→N, I→R, N→M.
Step 2: Rule
Each letter is replaced by its opposite letter (A↔Z, B↔Y, …): sum of positions = 27.
Step 3: Apply to WRITTEN
W→D, R→I, I→R, T→G, T→G, E→V, N→M.
Step 4: Code
DIRGGVM.""", trick=r"Opposite letter = 27 − position (EJOTY rule: E↔V, I↔R, T↔G).")
S[97] = dict(raw=r"""Step 1: Rank from top
10.
Step 2: Rank from bottom
36.
Step 3: Formula
Total = top rank + bottom rank − 1.
Step 4: Total
10 + 36 − 1 = 45.""", trick=r"Sambu is counted twice, so subtract 1.")
S[98] = dict(raw=r"""Step 1: M and L
M is L's sister, so they share parents.
Step 2: O
O is M's mother, so O is also L's mother.
Step 3: K
K is L's wife.
Step 4: O to K
The husband's mother is the mother-in-law.""", trick=r"Sister's mother = brother's mother = his wife's mother-in-law.")
S[99] = dict(raw=r"""Step 1: Ratios
24 = 6×4, 120 = 24×5, 720 = 120×6.
Step 2: Pattern
Multiplier increases by 1.
Step 3: Next multiplier
7.
Step 4: Next term
720 × 7 = 5040.""", trick=r"Factorials: 3!, 4!, 5!, 6!, 7! = 5040.")
S[100] = dict(raw=r"""Step 1: Differences
486→482→478→474: each −4.
Step 2: Continue
474 − 4 = 470, 470 − 4 = 466, 466 − 4 = 462.
Step 3: Compare
The series shows 472 where 470 should be.
Step 4: Odd one
472.""", trick=r"Steady −4 series: 472 breaks it (should be 470).")
S[101] = dict(raw=r"""Step 1: Formula
Time = Distance ÷ Speed.
Step 2: Distance
250 km.
Step 3: Speed
50 km/h.
Step 4: Time
250 ÷ 50 = 5 hours.""", trick=r"250 / 50 = 5 h.")
S[102] = dict(raw=r"""Step 1: Ratios
18 = 3×6, 90 = 18×5, 360 = 90×4, 1080 = 360×3, 2160 = 1080×2.
Step 2: Pattern
Multiply by 6, 5, 4, 3, 2, 1, 0.
Step 3: Missing term
2160 × 1 = 2160.
Step 4: Check
2160 × 0 = 0 ✓.""", trick=r"Multipliers count down 6 → 0.")
S[103] = dict(raw=r"""Step 1: First differences
28, 36, 44.
Step 2: Second differences
8, 8.
Step 3: Next difference
44 + 8 = 52.
Step 4: Next term
119 + 52 = 171.""", trick=r"Gap grows by 8: 28, 36, 44, 52.")
S[104] = dict(raw=r"""Step 1: INSECT → JOTFDU
I→J, N→O, S→T, E→F, C→D, T→U.
Step 2: Rule
Each letter +1 (confirmed by HOUSEFLY → IPVTFGMZ).
Step 3: Apply to BUTTERFLY
B→C, U→V, T→U, T→U, E→F, R→S, F→G, L→M, Y→Z.
Step 4: Code
CVUUFSGMZ.""", trick=r"Every letter shifts +1.")
S[105] = dict(raw=r"""Step 1: Compare
9→K, 5→G, 4→F, 7→I.
Step 2: Rule
Digit + 2 = letter position (9+2 = 11 = K, 5+2 = 7 = G).
Step 3: Apply to 82143
8→10 = J, 2→4 = D, 1→3 = C, 4→6 = F, 3→5 = E.
Step 4: Code
JDCFE.""", trick=r"Letter number = digit + 2.")
S[106] = dict(raw=r"""Step 1: A + B + C
3 × 60 = 180.
Step 2: A + B
2 × 30 = 60.
Step 3: B + C
2 × 70 = 140.
Step 4: B
(A + B) + (B + C) − (A + B + C) = 60 + 140 − 180 = 20 kg.""", trick=r"B = 60 + 140 − 180 = 20.")
S[107] = dict(raw=r"""Step 1: Cricket or tennis
n(C ∪ T) = 15 + 15 − 5.
Step 2: Calculate
= 25.
Step 3: Neither
Total − n(C ∪ T).
Step 4: Result
40 − 25 = 15.""", trick=r"Neither = total − (A + B − both).")
S[108] = dict(raw=r"""Step 1: Amount needed for the project
₹4910 crore must reach the project.
Step 2: Agency commission
Up to 20% extra is allowed on top of this amount.
Step 3: Total to collect
\( 4910 \times 1.2 \).
Step 4: Result
₹5892 crore.""", trick=r"Project share + 20% = 4910 + 982 = 5892.")
S[109] = dict(raw=r"""Step 1: Place Z
Take Z at the origin.
Step 2: X and Y
X is north of Z; Y is east of X — so Y is north-east of Z.
Step 3: P
P is south of Z.
Step 4: P from Y
P is lower and to the left of Y — South-West.""", trick=r"Sketch a quick grid: Y top-right, P bottom-left ⇒ SW.")
S[110] = dict(raw=r"""Step 1: Ratios
12 = 1×12, 144 = 12×12.
Step 2: Pattern
Powers of 12: 12⁰, 12¹, 12², 12³, 12⁴.
Step 3: Fourth term
12³ = 1728, not 1782.
Step 4: Check last term
12⁴ = 20736 ✓ — so 1782 is wrong.""", trick=r"Powers of 12: 1728 (digits swapped in 1782).")
S[111] = dict(raw=r"""Step 1: Father of my uncle
The girl's grandfather.
Step 2: Daughter of the grandfather
Taking the uncle as her maternal uncle, the grandfather's daughter is the girl's mother.
Step 3: Son of that daughter
The boy is the son of the girl's mother — her brother.
Step 4: Girl to boy
She is his sister.""", trick=r"Grandfather's daughter = mother; mother's son = brother ⇒ girl is sister.")
S[112] = dict(raw=r"""Step 1: Find the rotation
West → South-West is a 45° turn anticlockwise.
Step 2: Apply to North
Rotate North 45° anticlockwise.
Step 3: Result
North → North-West.
Step 4: Answer
North-West.""", trick=r"Every direction shifts 45° anticlockwise.")
