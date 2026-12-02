S = {}
S[1] = dict(raw=r"""Step 1: Look at how each term grows
56 → 110 → 218 → 434 → 866: each term is roughly double the one before.
Step 2: Find the exact rule
56 × 2 − 2 = 110, 110 × 2 − 2 = 218, 218 × 2 − 2 = 434, 434 × 2 − 2 = 866. Rule: multiply by 2, then subtract 2.
Step 3: Find the missing term
866 × 2 − 2 = 1732 − 2 = 1730.
Step 4: Check with the next terms
1730 × 2 − 2 = 3458 ✓ and 3458 × 2 − 2 = 6914 ✓. So the missing term is 1730.""", trick=r"×2 − 2 every time → 866 × 2 − 2 = 1730.")
S[2] = dict(raw=r"""Step 1: Look at how each term grows
13 → 38 → 113: each term is about three times the one before.
Step 2: Find the exact rule
13 × 3 − 1 = 38, 38 × 3 − 1 = 113. Rule: multiply by 3, then subtract 1.
Step 3: Find the missing term
113 × 3 − 1 = 339 − 1 = 338.
Step 4: Check with the next terms
338 × 3 − 1 = 1013 ✓, 1013 × 3 − 1 = 3038 ✓, 3038 × 3 − 1 = 9113 ✓. So the missing term is 338.""", trick=r"×3 − 1 every time → 113 × 3 − 1 = 338.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: J, M, ?, S, V, Y, B, E. Second letters: L, R, ?, D, J, P, V, B.
Step 2: Rule for the first letters
J (10) → M (13) is +3, S → V → Y → B (25 + 3 − 26 = 2) → E are all +3, so the missing first letter is M + 3 = P (16), and P + 3 = S ✓.
Step 3: Rule for the second letters
L (12) → R (18) is +6, D → J → P → V → B (22 + 6 − 26 = 2) are all +6, so the missing second letter is R + 6 = X (24), and X + 6 = D (24 + 6 − 26 = 4) ✓.
Step 4: Answer
The missing term is PX. QA and RX have the wrong first letter, and PV has the wrong second letter.""", trick=r"First letters +3, second letters +6 → M + 3 = P, R + 6 = X.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: B, D, H, J, ?, P, T, V. Second letters: Y, A, D, F, ?, K, N, P.
Step 2: Rule for the first letters
B → D +2, D → H +4, H → J +2, then +4, +2, +4, +2: J + 4 = N (14), N + 2 = P ✓, P + 4 = T ✓, T + 2 = V ✓.
Step 3: Rule for the second letters
Y → A (25 + 2 − 26 = 1) is +2, A → D +3, D → F +2, so the next gap is +3: F (6) + 3 = I (9). Then I + 2 = K ✓, K + 3 = N ✓, N + 2 = P ✓.
Step 4: Answer
The missing term is NI. PI has the wrong first letter, NF the wrong second letter, and LH is wrong in both letters.""", trick=r"First letters +2, +4 alternately; second letters +2, +3 alternately → NI.")
S[5] = dict(raw=r"""Step 1: Find the rule in the first set (RW, OS, LO)
First letters: R (18) → O (15) → L (12) is −3 each time. Second letters: W (23) → S (19) → O (15) is −4 each time.
Step 2: Check the second set (UC, RY, OU)
First letters: U (21) → R (18) → O (15) is −3. Second letters: C (3) → Y (3 − 4 + 26 = 25) → U (21) is −4 ✓.
Step 3: Test the options
(ZY, WU, TQ): Z → W → T is −3; Y → U → Q is −4 ✓. (ND, IA, JW): N → I is −5 ✗. (TJ, OG, PC): T → O is −5 ✗. (WK, UH, OD): W → U is −2 ✗.
Step 4: Answer
Only (ZY, WU, TQ) follows −3 for the first letters and −4 for the second letters.""", trick=r"First letters −3, second letters −4 → (ZY, WU, TQ).")
S[6] = dict(raw=r"""Step 1: Find the rule in the first set (WQ, ZU, CY)
First letters: W (23) → Z (26) → C (26 + 3 − 26 = 3) is +3 each time. Second letters: Q (17) → U (21) → Y (25) is +4 each time.
Step 2: Check the second set (ST, VX, YB)
S → V → Y is +3; T (20) → X (24) → B (24 + 4 − 26 = 2) is +4 ✓.
Step 3: Test the options
(YN, BR, EV): Y → B (25 + 3 − 26 = 2) → E is +3; N → R → V is +4 ✓. (HY, KB, OD): K → O is +4 ✗. (OI, RL, VS): R → V is +4 ✗. (GA, JD, NE): J → N is +4 ✗.
Step 4: Answer
Only (YN, BR, EV) follows +3 for the first letters and +4 for the second letters.""", trick=r"First letters +3, second letters +4 → (YN, BR, EV).")
S[7] = dict(raw=r"""Step 1: Find the difference between neighbouring terms
−480 − (−566) = 86, −394 − (−480) = 86, −308 − (−394) = 86.
Step 2: Rule
Each term is 86 more than the one before.
Step 3: Find the missing term
−308 + 86 = −222.
Step 4: Check
−222 + 86 = −136 ✓, −136 + 86 = −50 ✓, −50 + 86 = 36 ✓. So the missing term is −222.""", trick=r"Add 86 each time → −308 + 86 = −222.")
S[8] = dict(raw=r"""Step 1: Fix C and A
Five seats, numbered 1 to 5 from the left (all face north, so right = towards seat 5). A is fourth to the right of C, which is possible only with C at seat 1 and A at seat 5.
Step 2: Place B
B is second to the right of C → B is at seat 3.
Step 3: Place D and E
D is to the immediate left of B → D is at seat 2. The only seat left, seat 4, goes to E.
Step 4: Answer
Order from the left: C, D, B, E, A. The person second from the left end is D.""", trick=r"Fourth to the right in a row of 5 → the two ends: C at 1, A at 5.")
S[9] = dict(raw=r"""Step 1: Place A
No one is elder than A, so A is the eldest of all six.
Step 2: Join the comparisons
C is elder than D but younger than B → B > C > D. D is elder than E → D > E. F is younger than E → E > F.
Step 3: Full order (eldest to youngest)
A > B > C > D > E > F.
Step 4: Count the boys younger than D
E and F are younger than D, so 2 boys have less age than D.""", trick=r"Chain the clues: A > B > C > D > E > F → two boys below D.")
S[10] = dict(raw=r"""Step 1: First pair AD642 → CG142
A (1) → C (3) is +2, D (4) → G (7) is +3, and 642 → 142 is −500.
Step 2: Check the second pair KO900 → MR400
K (11) → M (13) is +2, O (15) → R (18) is +3, and 900 → 400 is −500 ✓.
Step 3: Apply the rule to LP850
L (12) + 2 = N (14), P (16) + 3 = S (19), 850 − 500 = 350.
Step 4: Answer
LP850 → NS350. SN350 has the letters swapped; NT250 and ST250 break both rules.""", trick=r"Letters +2, +3; number −500 → NS350.")
S[11] = dict(raw=r"""Step 1: First pair BK90 → HG225
B (2) → H (8) is +6, K (11) → G (7) is −4, and 90 → 225 is \( 90 \times 2.5 = 225 \).
Step 2: Check the second pair DL100 → JH250
D (4) → J (10) is +6, L (12) → H (8) is −4, and \( 100 \times 2.5 = 250 \) ✓.
Step 3: Apply the rule to KW120
K (11) + 6 = Q (17), W (23) − 4 = S (19), \( 120 \times 2.5 = 300 \).
Step 4: Answer
KW120 → QS300. QT300 has the wrong second letter and SQ280 / RS260 break the rules.""", trick=r"First letter +6, second letter −4, number × 2.5 → QS300.")
S[12] = dict(raw=r"""Step 1: First pair 6505 → 6544
6544 − 6505 = 39, so the second number is the first number plus 39.
Step 2: Check the pair 55 → 94
94 − 55 = 39 ✓. The rule holds.
Step 3: Apply the rule to 8369
8369 + 39 = 8408.
Step 4: Answer
The number related to 8369 is 8408.""", trick=r"Add 39 → 8369 + 39 = 8408.")
S[13] = dict(raw=r"""Step 1: Read the pairs correctly
The third number is related to the fourth, and the fifth to the sixth — in the same way the first (?) is related to the second (218).
Step 2: Find the rule
388 − 70 = 318 and 827 − 509 = 318. So the first number of each pair is 318 more than the second.
Step 3: Apply the rule
? − 218 = 318 → ? = 218 + 318 = 536.
Step 4: Answer
The missing number is 536 (check: 536 − 218 = 318 ✓).""", trick=r"Each pair differs by 318 → 218 + 318 = 536.")
S[14] = dict(raw=r"""Step 1: First letters
Q, P, O, N, M, L — each is one letter back (−1). All correct.
Step 2: Second letters
X (24), T (20), P (16), then L (12), H (8), D (4) — each is −4. The fourth term shows K instead of L.
Step 3: Numbers
13, 26, 39, then 52, 65, 78 — each is +13. The fourth term shows 51 instead of 52.
Step 4: Answer
The fourth term should be NL52, so NK51 is the wrong term. QX13, PT26 and MH65 all fit the pattern.""", trick=r"Letters −1 and −4, numbers +13 → fourth term NL52, not NK51.")
S[15] = dict(raw=r"""Step 1: Numbers
100, 370, 640, 910, 1180, 1450 — each is +270. All correct.
Step 2: First letters
A, C, E, ?, I, K — each is +2, so the fourth first letter must be G, not F.
Step 3: Second and third letters
Second letters F, C, Z, ?, T, Q are −3 each → the fourth should be W, not X. Third letters A, E, I, ?, Q, U are +4 each → the fourth should be M, not N.
Step 4: Answer
The fourth term should be GWM910, so FXN910 is the wrong term.""", trick=r"Numbers +270, letters +2 / −3 / +4 → fourth term GWM910, not FXN910.")
S[16] = dict(raw=r"""Step 1: Positions at 7:00
The hour hand is at \( 7 \times 30 = 210^\circ \) and the minute hand at \( 0^\circ \). The angle between them is \( 210^\circ \).
Step 2: Relative speed
The minute hand gains \( 6 - 0.5 = 5.5^\circ \) per minute on the hour hand, so after m minutes the angle is \( 210 - 5.5m \).
Step 3: Set the angle to 95°
\( 210 - 5.5m = 95 \Rightarrow 5.5m = 115 \Rightarrow m = \dfrac{115}{5.5} = \dfrac{230}{11} \approx 20.9 \) minutes.
Step 4: Answer
About 21 minutes after 7:00 AM. (The second time, \( 5.5m - 210 = 95 \), gives \( m \approx 55.5 \) minutes, which is not among the options.)""", trick=r"Angle = \( 210 - 5.5m = 95 \) → \( m \approx 21 \).")
S[17] = dict(raw=r"""Step 1: Time elapsed
From 8 AM to 5 PM is 9 hours = \( 9 \times 60 = 540 \) minutes.
Step 2: Number of 6-minute blocks
\( 540 \div 6 = 90 \) blocks.
Step 3: Total time gained
\( 90 \times 2 = 180 \) seconds = 3 minutes.
Step 4: Answer
The clock runs fast, so at 5 PM it shows 5:00 + 3 minutes = 5:03.""", trick=r"9 h = 90 blocks of 6 min → 180 s = 3 min fast → 5:03.")
S[18] = dict(raw=r"""Step 1: Count the strokes in each figure
Figure 1: one vertical stroke = 1 stroke. Figure 2: one ⊓ (three strokes) = 3. Figure 3: two ⊓ = 6. Figure 4: three ⊓ and one stroke = 10.
Step 2: Find the rule
The number of strokes grows by 2, 3, 4 … (1 → 3 → 6 → 10), and the strokes keep joining into ⊓ shapes from left to right, three on the top row and then the next row.
Step 3: Next figure
10 + 5 = 15 strokes = exactly five complete ⊓ shapes: three on the top row and two on the second row.
Step 4: Check the options
Only the figure with three ⊓ above and two complete ⊓ below has 15 strokes. The others have 16, 13 and 14 strokes (an extra stroke, a missing ⊓, or a broken ⊓).""", trick=r"Strokes 1, 3, 6, 10 → next 15 = five complete ⊓ shapes.")
S[19] = dict(raw=r"""Step 1: Circles in the middle
1, 2, 3, 4 circles, alternately black and white (black, white, black, white). The fifth figure has 5 BLACK circles.
Step 2: Movement of the corner letters
Figure 1: X top-left, A top-right, T bottom-left, S bottom-right. In figure 2 X is bottom-left, A top-left, S top-right, T bottom-right — every letter has moved one corner anticlockwise.
Step 3: Continue the movement
Figures 3 and 4 follow the same anticlockwise step. After four steps every letter is back where it began, so figure 5 has X top-left, A top-right, T bottom-left, S bottom-right — the same corners as figure 1.
Step 4: Check the options
The answer shows X and A on top, T and S below, with five black circles. One option has white circles, one has A and X swapped, and one has S and T swapped.""", trick=r"Five black circles + letters back to figure 1's corners (X A / T S).")
S[20] = dict(raw=r"""Step 1: Count the triangles
Figure 1: 9 (3 + 3 + 3). Figure 2: 8 (3 + 3 + 2). Figure 3: 7 (3 + 3 + 1). Figure 4: 6 (3 + 3).
Step 2: Find the rule
One triangle is removed each time, always from the right end of the lowest row.
Step 3: Next figure
6 − 1 = 5 triangles: the top row keeps 3 and the second row drops to 2.
Step 4: Check the options
The answer has 3 triangles above and 2 below. The other options have 4, 3 and 2 triangles.""", trick=r"9, 8, 7, 6 triangles → 5 next (3 on top, 2 below).")
