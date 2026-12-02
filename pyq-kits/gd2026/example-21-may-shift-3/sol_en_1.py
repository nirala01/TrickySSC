S = {}
S[1] = dict(raw=r"""Step 1: Find the gaps between the given terms
666 − 664 = 2, 670 − 666 = 4, 676 − 670 = 6, 684 − 676 = 8.
Step 2: Spot the rule
The gaps are consecutive even numbers: +2, +4, +6, +8, so the next gaps are +10, +12, +14.
Step 3: Fill the missing term
684 + 10 = 694.
Step 4: Check with the terms after it
694 + 12 = 706 ✓ and 706 + 14 = 720 ✓. 692 and 698 break the +12 step to 706, and 691 is odd, which no even step can give.""", trick=r"Gaps 2, 4, 6, 8, 10, 12, 14 → 684 + 10 = 694.")
S[2] = dict(raw=r"""Step 1: Divide each term by the one before it
2 ÷ 1 = 2, 6 ÷ 2 = 3, 12 ÷ 6 = 2, 36 ÷ 12 = 3, 72 ÷ 36 = 2.
Step 2: Spot the rule
The multipliers alternate ×2, ×3, ×2, ×3, ×2, so the next one is ×3.
Step 3: Fill the missing term
72 × 3 = 216.
Step 4: Check with the last term
216 × 2 = 432 ✓. 108 would need ×1.5, and 324 or 648 would not give 432 with ×2.""", trick=r"×2, ×3 alternately → 72 × 3 = 216, then × 2 = 432.")
S[3] = dict(raw=r"""Step 1: Find the gaps between the given terms
−515 − (−521) = +6, −508 − (−515) = +7, −500 − (−508) = +8.
Step 2: Spot the rule
The gaps grow by 1 each time: +6, +7, +8, so the next gap is +9.
Step 3: Fill the missing term
−500 + 9 = −491.
Step 4: Check with the terms after it
−491 + 10 = −481 ✓, −481 + 11 = −470 ✓, −470 + 12 = −458 ✓. −488, −490 and −495 break this chain.""", trick=r"Gaps +6, +7, +8, +9, +10 … → −500 + 9 = −491.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: C, ?, M, Q, W, A, G, K. Second letters: H, ?, V, P, J, D, X, R.
Step 2: Rule for the first letters
M (13) → Q (17) is +4, Q → W (23) is +6, W → A (23 + 4 − 26 = 1) is +4, A → G (7) is +6, G → K (11) is +4. The gaps alternate +4, +6, so going back from M: C (3) + 4 = G (7) and G + 6 = M (13) ✓. The missing first letter is G.
Step 3: Rule for the second letters
V (22) → P (16) → J (10) → D (4) → X (4 − 6 + 26 = 24) → R (18) is −6 each time. So the missing second letter is H (8) − 6 = B (2), and B − 6 = V (2 − 6 + 26 = 22) ✓.
Step 4: Answer
The missing term is GB. GE and IC each have a wrong letter, and DB has the wrong first letter.""", trick=r"First letters +4, +6 alternately; second letters −6 → C + 4 = G, H − 6 = B.")
S[5] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: C, E, G, I, K, M, ?, Q. Second letters: L, P, T, X, B, F, ?, N.
Step 2: Rule for the first letters
C → E → G → I → K → M is +2 each time, so the missing first letter is M + 2 = O, and O + 2 = Q ✓.
Step 3: Rule for the second letters
L (12) → P (16) → T (20) → X (24) → B (24 + 4 − 26 = 2) → F (6) is +4 each time, so the missing second letter is F + 4 = J (10), and J + 4 = N ✓.
Step 4: Answer
The missing term is OJ. MJ and OG each have one wrong letter, and NL has both wrong.""", trick=r"First letters +2, second letters +4 → M + 2 = O, F + 4 = J.")
S[6] = dict(raw=r"""Step 1: Find the rule in the first set (HW, JA, LE)
First letters: H (8) → J (10) → L (12) is +2 each time. Second letters: W (23) → A (23 + 4 − 26 = 1) → E (5) is +4 each time.
Step 2: Confirm on the second set (VG, XK, ZO)
First letters: V → X → Z is +2 ✓. Second letters: G (7) → K (11) → O (15) is +4 ✓.
Step 3: Test the options
(EA, GE, II): E → G → I is +2 ✓; A → E → I is +4 ✓.
(JL, OL, QR): J → O is +5 ✗. (NX, OY, QD): N → O is +1 ✗. (JR, HS, MX): J → H goes backwards ✗.
Step 4: Answer
Only (EA, GE, II) follows +2 in the first letters and +4 in the second letters.""", trick=r"First letters +2, second letters +4 in every set.")
S[7] = dict(raw=r"""Step 1: Find the rule in the first set (DS, YL, TE)
First letters: D (4) → Y (4 − 5 + 26 = 25) → T (20) is −5 each time. Second letters: S (19) → L (12) → E (5) is −7 each time.
Step 2: Confirm on the second set (VT, QM, LF)
First letters: V (22) → Q (17) → L (12) is −5 ✓. Second letters: T (20) → M (13) → F (6) is −7 ✓.
Step 3: Test the options
(UH, PA, KT): U (21) → P (16) → K (11) is −5 ✓; H (8) → A (1) → T (1 − 7 + 26 = 20) is −7 ✓.
(HU, CR, VL): U → R is −3 ✗. (UE, PE, IX): E → E is 0 ✗. (GN, BH, UB): B → U is −7, not −5 ✗.
Step 4: Answer
Only (UH, PA, KT) follows −5 in the first letters and −7 in the second letters.""", trick=r"First letters −5, second letters −7; wrap A − 7 back to T.")
S[8] = dict(raw=r"""Step 1: Write down the given comparisons
K is shorter than L and taller than J, so J < K < L.
Step 2: Place N
No one is shorter than N, so N is the shortest: N < J < K < L.
Step 3: Place M
L is not the tallest, and only M is left, so M must be taller than L: N < J < K < L < M.
Step 4: Answer
M is the tallest. K and J are in the middle, and N is the shortest.""", trick=r"N at the bottom; L not at the top → M is the tallest.")
S[9] = dict(raw=r"""Step 1: Place S and P
P is lighter than only S, so S is 1st (heaviest) and P is 2nd.
Step 2: Place T
Exactly one boy (S) is heavier than P, so exactly one boy is lighter than T. In a list of six, T is 5th.
Step 3: Place R, V and Q
R is heavier than only V and T, so R is 4th with T (5th) and V (6th) below it. The remaining boy Q is 3rd. Order: S > P > Q > R > T > V.
Step 4: Count
Boys heavier than T but lighter than P are Q and R, so the count is 2.""", trick=r"S, P at the top; T 5th; R 4th → between P and T: Q and R = 2.")
S[10] = dict(raw=r"""Step 1: Find the rule in JB10 → KC38
J → K is +1, B → C is +1, and 10 + 28 = 38.
Step 2: Confirm on DG70 → EH98
D → E is +1, G → H is +1, and 70 + 28 = 98 ✓.
Step 3: Apply it to AF28
A + 1 = B, F + 1 = G, 28 + 28 = 56 → BG56.
Step 4: Reject the others
BH66 has H (+2) and 66; GB56 reverses the letters; GH66 changes both letters wrongly.""", trick=r"Each letter +1, number +28 → AF28 → BG56.")
S[11] = dict(raw=r"""Step 1: Find the rule in ILP90 → JJS490
I → J is +1, L → J is −2, P → S is +3, and 90 + 400 = 490.
Step 2: Confirm on AKT190 → BIW590
A → B is +1, K → I is −2, T → W is +3, and 190 + 400 = 590 ✓.
Step 3: Work backwards from KKT520
The unknown cluster is the FIRST of its pair, so undo the rule: K − 1 = J, K + 2 = M, T − 3 = Q, and 520 − 400 = 120 → JMQ120.
Step 4: Check
JMQ120 → J + 1 = K, M − 2 = K, Q + 3 = T, 120 + 400 = 520 → KKT520 ✓. JMQ220 has the wrong number and MQJ120 has the letters out of order.""", trick=r"Forward: +1, −2, +3, +400. Going back from KKT520: −1, +2, −3, −400 → JMQ120.")
S[12] = dict(raw=r"""Step 1: Find the rule in 7432 → 7484
7484 − 7432 = 52.
Step 2: Confirm on 7890 → 7942
7942 − 7890 = 52 ✓.
Step 3: Apply it to 6163
6163 + 52 = 6215.
Step 4: Reject the others
6218, 6213 and 6214 add 55, 50 and 51, not 52.""", trick=r"Second number = first + 52 → 6163 + 52 = 6215.")
S[13] = dict(raw=r"""Step 1: Find the rule in 464 → 1387
464 × 3 = 1392, and 1392 − 5 = 1387.
Step 2: Confirm on 845 → 2530
845 × 3 = 2535, and 2535 − 5 = 2530 ✓.
Step 3: Work backwards from 1864
? × 3 − 5 = 1864 → ? × 3 = 1869 → ? = 623.
Step 4: Check
623 × 3 = 1869, 1869 − 5 = 1864 ✓. 631, 615 and 617 give 1888, 1840 and 1846.""", trick=r"×3 − 5. Going back: (1864 + 5) ÷ 3 = 623.")
S[14] = dict(raw=r"""Step 1: Rule for the first letters
M (13), ?, U (21), Y (25), C (25 + 4 − 26 = 3): +4 each time, so the missing first letter is M + 4 = Q (17), and Q + 4 = U ✓.
Step 2: Rule for the second letters
Q (17), ?, G (7), B (2), W (2 − 5 + 26 = 23): −5 each time, so the missing second letter is Q − 5 = L (12), and L − 5 = G ✓.
Step 3: Rule for the numbers
96, ?, 384, 768, 1536: each number doubles, so the missing number is 96 × 2 = 192, and 192 × 2 = 384 ✓.
Step 4: Answer
The missing term is QL192. QM193 and PK191 break two parts of the rule, and RL192 has the wrong first letter.""", trick=r"Letters +4 and −5, numbers ×2 → QL192.")
S[15] = dict(raw=r"""Step 1: Check the numbers
50, 164, 276, 389, 502, 615: from 276 on the gap is 113 each time (389 − 276 = 113, 502 − 389 = 113, 615 − 502 = 113). Going back, the second number should be 276 − 113 = 163, not 164; and 163 − 113 = 50 ✓.
Step 2: Check the first letters
C, B, E, F, G, H: from E on it is +1 each time, so the second first letter should be D, not B.
Step 3: Check the middle and last letters
Middle letters H, I, F, E, D, C should go −1: H, G, F … → the second should be G, not I. Last letters M, L, O, P, Q, R should go +1: M, N, O … → the second should be N, not L.
Step 4: Answer
Every part of the second term is off; the correct term would be DGN163. So BIL164 is the wrong term, and the other four fit the rule.""", trick=r"Numbers +113, letters +1, −1, +1 → the 2nd term should be DGN163, not BIL164.")
S[16] = dict(raw=r"""Step 1: Use the clock-angle formula
Angle = \( \left| 30H - \dfrac{11}{2}M \right| \), where H = hours and M = minutes.
Step 2: Substitute H = 5, M = 20
\( 30 \times 5 = 150 \) and \( \dfrac{11}{2} \times 20 = 110 \).
Step 3: Subtract
\( 150 - 110 = 40 \) degrees.
Step 4: Check by positions
The minute hand is at \( 20 \times 6 = 120^\circ \); the hour hand is at \( 150 + 20 \times 0.5 = 160^\circ \); \( 160 - 120 = 40^\circ \) ✓.""", trick=r"θ = |30H − 5.5M| = |150 − 110| = 40°.")
S[17] = dict(raw=r"""Step 1: Gain per hour
4 seconds in 8 minutes → in 60 minutes the clock gains \( \dfrac{60}{8} \times 4 = 30 \) seconds.
Step 2: Time elapsed
From 11 AM to 11 PM is 12 hours.
Step 3: Total gain
\( 12 \times 30 = 360 \) seconds = 6 minutes.
Step 4: Time shown
The clock is fast, so it shows 11 PM + 6 minutes = 11:06:00 PM.""", trick=r"30 s per hour × 12 h = 6 min fast → 11:06:00.")
S[18] = dict(raw=r"""Step 1: Watch the stick of each pin
The black pin's stick points up, down, up, down in figures 1 to 4, and the white pin's stick points down, up, down, up. Each pin flips every step.
Step 2: Decide the next orientations
In the fifth figure the black pin must have its stick pointing UP (square at the bottom of the stick) and the white pin its stick pointing DOWN (square at the top).
Step 3: Use this to cut the options
The figure with both sticks up and the white square at the bottom (in either left-right order) fails the white pin's flip, so two options go at once.
Step 4: Decide the positions
The black pin climbs to the top edge and keeps moving right along it (top-left in figure 2, top-centre in figure 4), so it comes to the top-right; the white pin rises from the bottom-left corner to the middle of the left side. Only the fourth figure has the black pin at the top-right and the white pin on the left; the third has the black pin at the bottom-right.""", trick=r"Both pins flip their stick every step: black → stick up, white → stick down; then match the positions.")
S[19] = dict(raw=r"""Step 1: Count the circles and squares
Circles: 5, 4, 3, 2 → the next figure has 1 circle. Squares: 1, 2, 3, 4 → the next figure has 5 squares.
Step 2: See how the figure turns
The line is horizontal, vertical, horizontal, vertical, and the whole figure turns 90° anticlockwise each step: the circles go top → left → bottom → right, and the squares always sit on the opposite side of the line (bottom → right → top → left).
Step 3: Apply the turn to figure 4
In figure 4 the squares are left of the line and the circles at the top right. After one more anticlockwise turn the line is horizontal, the five squares lie below it and the single circle sits above it at the left.
Step 4: Decide the colour of the circle
At each step the circle at the leading end is removed (white, then black, then white, then black), and the one left over is white. Of the two figures with the circle above the line at the left, only the fourth has a white circle.""", trick=r"Circles 5 → 1, squares 1 → 5, figure turns 90° anticlockwise; the last circle left is white.")
S[20] = dict(raw=r"""Step 1: Count the small squares
1, 2, 3, 4 squares in figures 1 to 4 → one square is added each time, so the fifth figure has 5 squares.
Step 2: Track where each new square goes
Top-left, then bottom-left, then bottom-right, then top-right: the new square moves ANTICLOCKWISE around the corners.
Step 3: Place the fifth square
After the top-right corner, the next place going anticlockwise is the middle of the top side.
Step 4: Pick the figure
Only the second figure has exactly 5 squares: the four corners plus the top-centre. The other figures have 6 or 7 squares.""", trick=r"One square added each time, moving anticlockwise → 4 corners + top-centre.")
