S = {}
S[1] = dict(raw=r"""Step 1: Look at how each term grows
119 → 239 → 479 → 959: each term is roughly double the one before.
Step 2: Find the exact rule
\( 119 \times 2 + 1 = 239 \), \( 239 \times 2 + 1 = 479 \), \( 479 \times 2 + 1 = 959 \). The rule is ×2 + 1.
Step 3: Work backwards to the missing first term
If ? × 2 + 1 = 119, then \( ? = \dfrac{119 - 1}{2} = 59 \).
Step 4: Check
\( 59 \times 2 + 1 = 119 \) ✓, and the rule also gives 1919 → 3839 → 7679 ✓. The missing term is 59.""", trick=r"Rule ×2 + 1 → work back: (119 − 1) ÷ 2 = 59.")
S[2] = dict(raw=r"""Step 1: Compare neighbouring terms
7 → 17, 17 → 54, 54 → 111: the growth alternates between about ×2 and about ×3.
Step 2: Find the exact rule
\( 7 \times 2 + 3 = 17 \), \( 17 \times 3 + 3 = 54 \), \( 54 \times 2 + 3 = 111 \). So the multipliers alternate ×2, ×3, and 3 is always added.
Step 3: Find the missing term
Next is ×3 + 3: \( 111 \times 3 + 3 = 336 \).
Step 4: Check the rest of the series
\( 336 \times 2 + 3 = 675 \) ✓, \( 675 \times 3 + 3 = 2028 \) ✓, \( 2028 \times 2 + 3 = 4059 \) ✓. The missing term is 336.""", trick=r"Alternate ×2 + 3 and ×3 + 3 → 111 × 3 + 3 = 336.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: O, T, Y, D, ?, N, S, X. Second letters: H, N, T, Z, ?, L, R, X.
Step 2: Rule for the first letters
O (15) → T (20) → Y (25) → D (25 + 5 − 26 = 4): +5 each time. So D + 5 = I (9), and I + 5 = N ✓.
Step 3: Rule for the second letters
H (8) → N (14) → T (20) → Z (26): +6 each time. So Z + 6 = F (32 − 26 = 6), and F + 6 = L ✓.
Step 4: Answer
The missing term is IF. HI and KF break the first-letter rule, and IG breaks the second-letter rule.""", trick=r"First letters +5, second letters +6 → D → I, Z → F → IF.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: C, E, G, I, K, M, O, ?. Second letters: A, F, K, P, U, Z, E, ?.
Step 2: Rule for the first letters
C → E → G → I → K → M → O: +2 each time. So O (15) + 2 = Q (17).
Step 3: Rule for the second letters
A → F → K → P → U → Z → E: +5 each time (Z + 5 wraps to E). So E (5) + 5 = J (10).
Step 4: Answer
The missing term is QJ. QK and NJ miss one rule, and TH misses both.""", trick=r"First letters +2, second letters +5 → QJ.")
S[5] = dict(raw=r"""Step 1: Study the first given set (BR, EW, HB)
First letters B → E → H: +3 each time. Second letters R → W → B: +5 each time (W + 5 wraps to B).
Step 2: Confirm with the second set (AL, DQ, GV)
A → D → G is +3, and L → Q → V is +5. The rule is the same.
Step 3: Test the options
(OV, RA, UF): O → R → U is +3, and V → A → F is +5 ✓. (RU, TU, YZ): R → T is +2 ✗. (XF, DF, IK): X → D is +6 ✗. (GV, GZ, LE): G → G is 0 ✗.
Step 4: Answer
(OV, RA, UF) follows the same rule.""", trick=r"First letters +3, second letters +5 inside each set → (OV, RA, UF).")
S[6] = dict(raw=r"""Step 1: Study the first given set (FZ, CW, XD)
FZ → CW: F − 3 = C and Z − 3 = W. CW → XD: X is the opposite letter of C (3 + 24 = 27) and D is the opposite of W (23 + 4 = 27).
Step 2: Confirm with the second set (ZG, WD, DW)
Z − 3 = W and G − 3 = D. Then D is the opposite of W and W is the opposite of D ✓.
Step 3: Test the options
(PS, MP, NK): P − 3 = M and S − 3 = P; N is the opposite of M (13 + 14 = 27) and K is the opposite of P (16 + 11 = 27) ✓. (FZ, BC, WX): F − 3 is C, not B ✗. (EJ, DI, XR): E − 1 = D ✗. (OE, NI, HR): O − 1 = N ✗.
Step 4: Answer
(PS, MP, NK) follows the same rule.""", trick=r"Second = first − 3 (both letters); third = opposite letters of the second → (PS, MP, NK).")
S[7] = dict(raw=r"""Step 1: Find the differences between known neighbours
849 − 793 = 56, 905 − 849 = 56, 961 − 905 = 56.
Step 2: Confirm the pattern
1017 − 961 = 56 and 1073 − 1017 = 56. Every gap is +56.
Step 3: Find the missing term
\( 681 + 56 = 737 \).
Step 4: Check
\( 737 + 56 = 793 \) ✓. The missing term is 737.""", trick=r"Constant gap +56 → 681 + 56 = 737.")
S[8] = dict(raw=r"""Step 1: Fix the two ends
The row faces north, so left and right are as we see them. No one is to the left of T, so T is 1st. Only one person is to the right of S, so S is 4th.
Step 2: Place P
P and S are neighbours, so P is 3rd or 5th. P must also sit next to B. If P were 5th, its only neighbour would be S, so P is 3rd and B is 2nd.
Step 3: Place V
The only seat left is 5th, so V is 5th; V and T are then not neighbours ✓. Row: T, B, P, S, V.
Step 4: Answer the question
Between T (1st) and S (4th) sit B and P, so 2 persons.""", trick=r"T first, S fourth → T B P S V → 2 persons between T and S.")
S[9] = dict(raw=r"""Step 1: Use the facing-centre convention
Facing the centre, a person's right is the anticlockwise direction. Number the seats 0–6 anticlockwise and put J at 0, so "k to the right of J" is seat k.
Step 2: Place M and G
M is fourth to the right of J → seat 4. G is second to the left of J → seat −2 = 5.
Step 3: Place K and I
G is second to the right of K, so K = 5 − 2 = 3. I is not next to J, so I cannot take seat 1 or 6; with 1, 2 and 6 free, I = 2. H and L share seats 1 and 6 (H is not next to M, which holds either way).
Step 4: Answer the question
Third to the left of J is seat −3 = 4, which is M.""", trick=r"J = 0, right = anticlockwise: M = 4, G = 5, K = 3 → third to the left of J = seat 4 = M.")
S[10] = dict(raw=r"""Step 1: Study KH120 → GD500
K − 4 = G and H − 4 = D; the number goes 120 → 500, which is +380.
Step 2: Confirm with PO420 → LK800
P − 4 = L, O − 4 = K and 420 + 380 = 800 ✓.
Step 3: Apply the rule to JT320
J − 4 = F, T − 4 = P and \( 320 + 380 = 700 \).
Step 4: Answer
JT320 → FP700. FO600 and EO600 get the letters and the number wrong; EP700 has the first letter wrong.""", trick=r"Both letters −4, number +380 → JT320 → FP700.")
S[11] = dict(raw=r"""Step 1: Study BKL780 → YHI540
B − 3 = Y, K − 3 = H, L − 3 = I; the number goes 780 → 540, which is −240.
Step 2: Confirm with ZMO600 → WJL360
Z − 3 = W, M − 3 = J, O − 3 = L and 600 − 240 = 360 ✓.
Step 3: Apply the rule to ANP540
A − 3 = X, N − 3 = K, P − 3 = M and \( 540 - 240 = 300 \).
Step 4: Answer
ANP540 → XKM300. KXM300 has the first two letters swapped, and YKN320 and YNM320 break both rules.""", trick=r"All three letters −3, number −240 → XKM300.")
S[12] = dict(raw=r"""Step 1: Study 8439 → 8482
\( 8482 - 8439 = 43 \).
Step 2: Confirm with 39 → 82
\( 82 - 39 = 43 \) ✓. The rule is +43.
Step 3: Apply the rule to 2724
\( 2724 + 43 = 2767 \).
Step 4: Answer
The missing number is 2767; 2764, 2765 and 2766 are off by 1–3.""", trick=r"Second = first + 43 → 2724 + 43 = 2767.")
S[13] = dict(raw=r"""Step 1: Study 175 → −101
\( 175 - 276 = -101 \), so the rule is −276.
Step 2: Confirm with 923 → 647
\( 923 - 276 = 647 \) ✓.
Step 3: Apply the rule to 855
\( 855 - 276 = 579 \).
Step 4: Answer
The missing number is 579.""", trick=r"Second = first − 276 → 855 − 276 = 579.")
S[14] = dict(raw=r"""Step 1: First letters
A, E, ?, M, Q: +4 each time, so the missing first letter is E + 4 = I.
Step 2: Second letters
C, G, ?, O, S: +4 each time, so the missing second letter is G + 4 = K.
Step 3: Numbers
100, 280, ?, 640, 820: +180 each time, so the missing number is \( 280 + 180 = 460 \).
Step 4: Answer
The missing term is IK460. HK460 and JL450 break the letter rule, and IJ470 breaks both rules.""", trick=r"Letters +4, +4; numbers +180 → IK460.")
S[15] = dict(raw=r"""Step 1: First letters
W, Y, A, C, D, G: the rule is +2 (W → Y → A → C → E → G), so the fifth term should start with E, not D.
Step 2: Second letters
C, Z, W, T, P, N: the rule is −3 (C → Z → W → T → Q → N), so the fifth term should have Q, not P.
Step 3: Third letters and numbers
W, A, E, I, N, Q: the rule is +4 (… I → M → Q), so N should be M. The numbers 270, 540, 810, 1080, 1350, 1620 are all correct (+270).
Step 4: Answer
All three letters of the fifth term are wrong (it should be EQM1350), so DPN1350 is the wrong term.""", trick=r"Letters +2, −3, +4 and numbers +270 → the fifth term should be EQM1350, so DPN1350 is wrong.")
S[16] = dict(raw=r"""Step 1: Write the angle formula
The angle between the hands at H hours M minutes is \( |30H - 5.5M| \).
Step 2: Put H = 7 and the angle 150°
\( 30 \times 7 - 5.5M = 150 \Rightarrow 210 - 5.5M = 150 \).
Step 3: Solve for M
\( 5.5M = 60 \Rightarrow M = \dfrac{60}{5.5} = 10\dfrac{10}{11} \approx 10.9 \) minutes.
Step 4: Check the other case and answer
\( 5.5M - 210 = 150 \) gives M ≈ 65.5, which is past 8 o'clock, so it is rejected. The time is about 7:11.""", trick=r"(210 − 150) ÷ 5.5 = 10.9 min → about 7:11.")
S[17] = dict(raw=r"""Step 1: Find the time that passes
From 5 AM to 5 PM is 12 hours = \( 12 \times 60 = 720 \) minutes.
Step 2: Count the 5-minute blocks
\( \dfrac{720}{5} = 144 \) blocks.
Step 3: Find the total gain
The clock gains 1 second per block, so it gains 144 seconds = 2 minutes 24 seconds.
Step 4: Answer
A gaining clock runs ahead, so at the true 5 PM it shows 5:02:24 PM.""", trick=r"720 ÷ 5 = 144 s = 2 min 24 s ahead → 5:02:24.")
S[18] = dict(raw=r"""Step 1: Note what changes
Each figure has three symbols — a hollow square, a triangle and a black square — and the dividing lines switch between a plus (+) and a cross (×) every step.
Step 2: Track the symbols
Figure 1 (plus): square top-left, triangle top-right, black square bottom-right. Figure 2 (cross): square top, triangle right, black square bottom. Every symbol has moved 45° clockwise.
Step 3: Confirm and continue
Figure 3 (plus): square top-right, triangle bottom-right, black square bottom-left; figure 4 (cross): square right, triangle bottom, black square left. One more 45° clockwise move gives a plus with the square bottom-right, the triangle bottom-left and the black square top-left.
Step 4: Pick the answer figure
Only the figure with the black square top-left, the triangle bottom-left and the hollow square bottom-right (inside a plus) fits.""", trick=r"All three symbols move 45° clockwise; lines alternate + and × → fifth figure: black square top-left, triangle bottom-left, hollow square bottom-right.")
S[19] = dict(raw=r"""Step 1: Count the symbols
Circles: 5, 3, 3, 2 → the count keeps falling. Triangles: 1, 2, 3, 4 → one more each time, so the fifth figure has 5 triangles.
Step 2: Watch the line
The line is horizontal, vertical, horizontal, vertical — the whole figure turns 90° clockwise each step, so the fifth figure has a horizontal line.
Step 3: Turn figure 4 by 90° clockwise
In figure 4 the triangles are on the right of the vertical line and the circles low on the left. A 90° clockwise turn sends the right side to the bottom and the lower-left corner to the upper-left, so the triangles go below the line and a circle sits above its left end.
Step 4: Pick the answer figure
The answer figure has a horizontal line, one circle above its left end and five triangles below it. The figures with only four triangles, or with the circle on the right, do not fit.""", trick=r"Triangles 1, 2, 3, 4, 5; whole figure turns 90° clockwise → circle above-left, 5 triangles below.")
S[20] = dict(raw=r"""Step 1: Compare alternate figures
Figure 1: E S / F P T / V U. Figure 3: U S / F T P / V E. S and V stay, E and U swap corners, and P and T swap in the middle row.
Step 2: Confirm with figures 2 and 4
Figure 2: V E / T P F / U S. Figure 4: V U / P T F / E S. Again V and S stay, E and U swap, and T and P swap ✓.
Step 3: Apply the same change to figure 3
U S / F T P / V E → swap E and U, and swap T and P → E S / F P T / V U.
Step 4: Pick the answer figure
The fifth figure is E S / F P T / V U (the same as figure 1). The figures with U and E in the wrong corners, or with T and P swapped, do not fit.""", trick=r"Every second figure: E ↔ U and P ↔ T swap → figure 5 = figure 1 = E S / F P T / V U.")
