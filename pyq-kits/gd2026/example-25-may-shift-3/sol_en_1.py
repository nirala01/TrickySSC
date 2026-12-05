S = {}
S[1] = dict(raw=r"""Step 1: Compare neighbouring terms
29 → 58 → 116 → 232: each term is exactly twice the one before.
Step 2: Confirm the rule
\( 29 \times 2 = 58 \), \( 58 \times 2 = 116 \), \( 116 \times 2 = 232 \). The rule is ×2.
Step 3: Find the missing term
\( 232 \times 2 = 464 \).
Step 4: Check with the next terms
\( 464 \times 2 = 928 \) ✓, \( 928 \times 2 = 1856 \) ✓, \( 1856 \times 2 = 3712 \) ✓. The missing term is 464.""", trick=r"Each term doubles → 232 × 2 = 464.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: A, D, G, ?, M, P, S, V. Second letters: O, S, W, ?, E, I, M, Q.
Step 2: Rule for the first letters
A (1) → D (4) → G (7): +3 each time. So G + 3 = J (10), and J + 3 = M ✓.
Step 3: Rule for the second letters
O (15) → S (19) → W (23): +4 each time. So W + 4 = A (27 − 26 = 1), and A + 4 = E ✓.
Step 4: Answer
The missing term is JA. JB and ID break one rule, LA breaks the first-letter rule.""", trick=r"First letters +3, second letters +4 → G → J, W → A → JA.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: F, H, ?, L, N, P, R, T. Second letters: F, I, ?, O, R, U, X, A.
Step 2: Rule for the first letters
F (6) → H (8) → … → L (12): +2 each time. So H + 2 = J (10).
Step 3: Rule for the second letters
F (6) → I (9) → … → O (15): +3 each time. So I + 3 = L (12), and L + 3 = O ✓.
Step 4: Answer
The missing term is JL. LL and KO break the first-letter rule, and JJ breaks the second-letter rule.""", trick=r"First letters +2, second letters +3 → H → J, I → L → JL.")
S[4] = dict(raw=r"""Step 1: Find the differences we already know
842 → 836 is −6, 836 → 828 is −8, 828 → 818 is −10, 818 → 806 is −12, 806 → 792 is −14.
Step 2: Spot the pattern
The differences grow by 2 each time: −6, −8, −10, −12, −14. Going backwards, the earlier ones must be −2 and −4.
Step 3: Find the missing term
\( 848 - 2 = 846 \).
Step 4: Check
\( 846 - 4 = 842 \) ✓. The missing term is 846.""", trick=r"Differences −2, −4, −6, … → 848 − 2 = 846.")
S[5] = dict(raw=r"""Step 1: Find the differences
−61 → −69 (−8), −69 → −79 (−10), −79 → −91 (−12), −91 → −105 (−14).
Step 2: Continue the pattern
The differences grow by 2, so the next one is −16: \( -105 - 16 = -121 \).
Step 3: Compare with the series
The series shows −120 instead of −121. Check the rest with −121: \( -121 - 18 = -139 \) ✓ and \( -139 - 20 = -159 \) ✓.
Step 4: Answer
Only −120 breaks the pattern; it should be −121. The wrong term is −120.""", trick=r"Differences −8, −10, −12, −14, −16 … → −105 − 16 = −121, so −120 is wrong.")
S[6] = dict(raw=r"""Step 1: Fix L and place A
All face north, so "right" means towards the right end of the row. A is fourth to the right of L; in a row of 5 this puts L at position 1 and A at position 5.
Step 2: Place N
N is second to the right of L → position 3.
Step 3: Place P and M
Positions 2 and 4 are left. P is not next to L, so P cannot be at 2 → P = 4 and M = 2.
Step 4: Count
Row (left to right): L, M, N, P, A. To the right of M sit N, P and A → 3 boys.""", trick=r"L _ N _ A; P not beside L → L M N P A → 3 boys right of M.")
S[7] = dict(raw=r"""Step 1: Set the direction
Facing the centre, "right" means anticlockwise. Number the 7 seats anticlockwise and put L at seat 0; M is third to the right → seat 3.
Step 2: Place K, G and J
G is second to the right of K and second to the left of J, so going anticlockwise: K, _, G, _, J. With seats 0 and 3 taken, the only fits are (K 2, G 4, J 6) or (K 4, G 6, J 1).
Step 3: Use the other conditions
Case 1 (K 2, G 4, J 6): seats 1 and 5 are left. I is not next to J (seats 5 and 0), so I = 1 and H = 5; M (3) is not next to H (5) ✓.
Case 2 (K 4, G 6, J 1): seats 2 and 5 are left; I cannot be at 2 (next to J), so H = 2, which sits next to M ✗.
Step 4: Answer
Only case 1 works. M at seat 3 has K (seat 2) and G (seat 4) beside it → G and K.""", trick=r"Facing centre, right = anticlockwise; K _ G _ J fits only as K2 G4 J6 → M's neighbours are G and K.")
S[8] = dict(raw=r"""Step 1: Chain the first two clues
F is third to the left of A, and G is third to the left of F: G _ _ F _ _ A. That fills all 7 places: G = 1, F = 4, A = 7.
Step 2: Place C
C is second to the right of F → position 6.
Step 3: Place E, D and B
Positions 2, 3 and 5 are left. E is immediately left of D, so E = 2, D = 3, and B = 5.
Step 4: Check the pairs
Row: G E D F B C A. D (3) and F (4) are neighbours ✓. F–G, A–B and B–G are not adjacent. The answer is D and F.""", trick=r"G _ _ F _ _ A fills the row → G E D F B C A → D and F sit together.")
S[9] = dict(raw=r"""Step 1: Add the fractions spent
\( \dfrac{1}{3} + \dfrac{1}{4} = \dfrac{4 + 3}{12} = \dfrac{7}{12} \).
Step 2: Fraction left
\( 1 - \dfrac{7}{12} = \dfrac{5}{12} \).
Step 3: Amount left
\( \dfrac{5}{12} \times 24000 = 10000 \).
Step 4: Check
Rent \( = 8000 \), groceries \( = 6000 \), left \( = 24000 - 14000 = 10000 \) ✓. He has ₹10,000 left.""", trick=r"Left = 5/12 of 24000 = ₹10,000.")
S[10] = dict(raw=r"""Step 1: Study the first pair
\( 7164 - 7109 = 55 \), so the second number is the first + 55.
Step 2: Confirm with the last pair
\( 2790 - 2735 = 55 \) ✓. The rule is +55.
Step 3: Apply the rule
\( 6293 + 55 = 6348 \).
Step 4: Answer
The missing number is 6348.""", trick=r"Both pairs differ by 55 → 6293 + 55 = 6348.")
S[11] = dict(raw=r"""Step 1: Study the second pair
\( 3388 - 3345 = 43 \), so the second number is the first − 43.
Step 2: Confirm with the third pair
\( 724 - 681 = 43 \) ✓. The rule is −43.
Step 3: Apply the rule
\( 1244 - 43 = 1201 \).
Step 4: Answer
The missing number is 1201.""", trick=r"Both pairs drop by 43 → 1244 − 43 = 1201.")
S[12] = dict(raw=r"""Step 1: Compare LUSH with OXVK
L → O, U → X, S → V, H → K: each letter moves 3 places forward.
Step 2: Confirm with FERN → IHUQ
F → I, E → H, R → U, N → Q: again +3 each.
Step 3: Code SLUM
S → V, L → O, U → X, M → P.
Step 4: Answer
SLUM is coded as VOXP.""", trick=r"Every letter +3 → SLUM → VOXP.")
S[13] = dict(raw=r"""Step 1: First letters
K (11), ?, Q (17), T (20), W (23): +3 each time, so the missing first letter is N (14).
Step 2: Second letters
Q (17), ?, Y (25), C (29 − 26 = 3), G (7): +4 each time, so the missing second letter is U (21).
Step 3: Numbers
121, ?, 81, 64, 49 are \( 11^{2}, ?, 9^{2}, 8^{2}, 7^{2} \), so the missing number is \( 10^{2} = 100 \).
Step 4: Answer
The missing term is NU100.""", trick=r"Letters +3 and +4, numbers 11², 10², 9² … → NU100.")
S[14] = dict(raw=r"""Step 1: First letters
A, D, ?, J, M, P: +3 each time, so the third term should start with G, not H.
Step 2: Second and third letters
Second: Z, W, ?, Q, N, K is −3 each → T. Third: A, D, ?, J, M, P is +3 each → G.
Step 3: Numbers
100, 234, ?, 502, 636, 770: +134 each time → \( 234 + 134 = 368 \), not 369.
Step 4: Answer
The third term should be GTG368, so HUG369 is the wrong term.""", trick=r"Letters +3 / −3 / +3, numbers +134 → GTG368 should replace HUG369.")
S[15] = dict(raw=r"""Step 1: First and second letters
First: P, S, V, Y, B, E (+3) ✓. Second: C, Z, W, T, Q, N (−3) ✓.
Step 2: Third letters
S, V, Y, B, E, ?: +3 each time → the last should be H, but ENI has I.
Step 3: Numbers
760, 894, 1028, 1162, 1296: +134 each time → the last should be \( 1296 + 134 = 1430 \), not 1400.
Step 4: Answer
The last term should be ENH1430, so ENI1400 is the wrong term.""", trick=r"Third letters +3 and numbers +134 → last term ENH1430, so ENI1400 is wrong.")
S[16] = dict(raw=r"""Step 1: Position of the minute hand
At 30 minutes the minute hand is at the 6, i.e. \( 30 \times 6 = 180^{\circ} \) from 12.
Step 2: Position of the hour hand
The hour hand moves \( 0.5^{\circ} \) per minute: \( 6 \times 30 + 30 \times 0.5 = 180 + 15 = 195^{\circ} \).
Step 3: Find the angle
\( 195 - 180 = 15^{\circ} \).
Step 4: Formula check
\( \left| 30H - \dfrac{11}{2}M \right| = \left| 180 - 165 \right| = 15^{\circ} \) ✓.""", trick=r"θ = |30H − 5.5M| = |180 − 165| = 15°.")
S[17] = dict(raw=r"""Step 1: Time passed
From 3 AM to 3 PM is 12 hours \( = 12 \times 60 = 720 \) minutes.
Step 2: Number of 2-minute blocks
\( \dfrac{720}{2} = 360 \) blocks; the clock gains 1 second in each.
Step 3: Total gain
\( 360 \) seconds \( = 6 \) minutes.
Step 4: Time shown
\( 3{:}00{:}00 + 6 \) minutes \( = 3{:}06{:}00 \) PM.""", trick=r"720 min ÷ 2 = 360 s = 6 min fast → 3:06:00 PM.")
S[18] = dict(raw=r"""Step 1: Orientation
The figure alternates: it opens to the right in figures 1 and 3 and to the left in figures 2 and 4, so figure 5 must open to the right. All four options do, so look at the three pins on the curve (top, side, bottom).
Step 2: Read the pins
Figure 1 (right-facing): square pin at the top, open pins at the side and bottom. Figure 3 (right-facing): all three pins open. Figure 4: the side and bottom pins are squares.
Step 3: Compare the options
Option figure 1: top open, side square, bottom open. Option 2: side and bottom squares. Option 3: all open (repeats figure 3). Option 4: only the bottom square.
Step 4: Choose
The right-facing figures 1, 3, 5 must each differ from the one before, and the official answer takes the square to the side pin (top open, bottom open, free bracket on the right). Note: the four given figures do not show one clean rule for the squares, so the official key is carried.""", trick=r"Open-right, open-left alternate → fig 5 opens right; official key: square on the side pin only.")
S[19] = dict(raw=r"""Step 1: Read each figure as two columns of three letters
Fig 1: left A F E, right B C D. Fig 2: left E A F, right D B C. Fig 3: left D B C, right E A F. Fig 4: left C D B, right F E A.
Step 2: Find the two moves
1 → 2: each column moves down one place (the bottom letter goes to the top). 2 → 3: the two columns swap sides. 3 → 4: each column moves down one place again.
Step 3: Apply the next move (swap the columns)
Fig 4 left C D B, right F E A → fig 5 left F E A, right C D B.
Step 4: Read the answer row by row
F C / E D / A B — the figure in option 1.""", trick=r"Alternate: columns slide down one, then left and right columns swap → F C / E D / A B.")
S[20] = dict(raw=r"""Step 1: Track the corner letters
Fig 1: P (top-left), R (top-right), F (bottom-right), A (bottom-left).
Step 2: Find the move
In fig 2, P is top-right, R bottom-right, F bottom-left, A top-left: every letter moves one corner clockwise. Figs 3 and 4 follow the same move.
Step 3: Apply it to fig 4
Fig 4: R top-left, F top-right, A bottom-right, P bottom-left → fig 5: P top-left, R top-right, F bottom-right, A bottom-left.
Step 4: Centre symbol and answer
The centre symbol changes every time and all options show ×, so the letters decide: P R / A F — the figure in option 1 (the same corners as fig 1).""", trick=r"Letters move one corner clockwise each step → after 4 moves back to fig 1's P R / A F.")
