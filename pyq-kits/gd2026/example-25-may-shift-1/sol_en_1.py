S = {}
S[1] = dict(raw=r"""Step 1: Find the differences between the known terms
−150 → −165 is −15, −165 → −183 is −18, −183 → −204 is −21. The gaps grow by 3 each time.
Step 2: Work out the pattern from the start
−120 → −123 is −3 and −123 → −129 is −6, so the differences are −3, −6, −9, −12, −15, −18, −21.
Step 3: Find the missing term
−129 − 9 = −138.
Step 4: Check
−138 − 12 = −150 ✓, which is the next term given. So the missing term is −138.""", trick=r"Differences −3, −6, −9 … → −129 − 9 = −138.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: ?, V, Z, D, H, L, P, T. Second letters: ?, Z, F, L, R, X, D, J.
Step 2: Rule for the first letters
V (22) → Z (26) → D (4) → H → L → P → T: +4 each time. So the first letter of the missing term is V − 4 = R (18).
Step 3: Rule for the second letters
Z (26) → F (26 + 6 − 26 = 6) → L → R → X → D → J: +6 each time. So the second letter is Z − 6 = T (20).
Step 4: Answer
The missing term is RT, and RT → VZ is +4 and +6 ✓. QQ, RU and PT break one of the two rules.""", trick=r"First letters +4, second letters +6; work backwards from VZ → RT.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: Y, D, I, N, S, ?, C, H. Second letters: A, G, M, S, Y, ?, K, Q.
Step 2: Rule for the first letters
Y (25) → D (25 + 5 − 26 = 4) → I → N → S: +5 each time. So S (19) + 5 = X (24), and X + 5 = C ✓.
Step 3: Rule for the second letters
A → G → M → S → Y: +6 each time. So Y (25) + 6 = E (31 − 26 = 5), and E + 6 = K ✓.
Step 4: Answer
The missing term is XE. XD and VE miss one rule, and AG misses both.""", trick=r"First letters +5, second letters +6 → XE.")
S[4] = dict(raw=r"""Step 1: Find the difference between consecutive terms
1023 − 932 = 91, 1114 − 1023 = 91, 1205 − 1114 = 91.
Step 2: Confirm the pattern for all terms
1296 − 1205 = 91, 1387 − 1296 = 91, 1478 − 1387 = 91. Every gap is +91.
Step 3: Find the next term
1478 + 91 = 1569.
Step 4: Answer
The missing term is 1569.""", trick=r"Constant gap +91 → 1478 + 91 = 1569.")
S[5] = dict(raw=r"""Step 1: Find the differences
562 → 628 is +66, 628 → 698 is +70, 698 → 766 is +68, then +68, +68, +68, +68.
Step 2: Spot the rule
Most gaps are +68, so the series should go up by 68 each time.
Step 3: Rebuild the start of the series
562 + 68 = 630, and 630 + 68 = 698 ✓. So the second term should be 630, not 628.
Step 4: Answer
The wrong term is 628.""", trick=r"Rule +68 → 562, 630, 698 … so 628 is wrong.")
S[6] = dict(raw=r"""Step 1: Use the facing-centre convention
When everyone faces the centre, a person's right is the anticlockwise direction and the left is clockwise.
Step 2: Place D, C and B
Fix D. Counting towards D's right, one person sits between C and D, so C is second to the right of D. B is second to the left of D.
Step 3: Place A and E
A is to the immediate right of B, so A sits between B and D. The only seat left goes to E, between C and B. Clockwise the order is D, A, B, E, C.
Step 4: Answer the question
The person to the immediate right of A is D.""", trick=r"Facing centre: right = anticlockwise. Order clockwise D, A, B, E, C → right of A = D.")
S[7] = dict(raw=r"""Step 1: Use the facing-centre convention
Facing the centre, right = anticlockwise and left = clockwise. Number the seats 0–6 clockwise and put G at 0.
Step 2: Place C and F
C is second to the right of G → seat 5. F is to the immediate right of C → seat 4.
Step 3: Place A, E, B and D
A is third to the left of E. With seats 1, 2, 3, 6 free, E at 3 gives A at 6, and E at 6 gives A at 2. B must sit next to both D and E: with E at 6 the seats beside E (5 and 0) are taken, so E = 3, A = 6, B = 2 and D = 1.
Step 4: Answer the question
Second to the left of A (two seats clockwise from 6) is seat 1, which is D.""", trick=r"Fix G, place C and F, then test E: only E = 3 lets B sit beside both D and E → answer D.")
S[8] = dict(raw=r"""Step 1: Fix F and G
The row faces north, so left and right are as we see them. Only G is to the right of F, so G is 7th and F is 6th.
Step 2: Place D
D is fourth to the left of F → position 2.
Step 3: Place A, B, C and E
A is immediately left of B, and B is not next to F or E. Positions 1, 3, 4, 5 are free; B cannot be 5 (next to F), so A = 3 and B = 4. E cannot be 5 (next to B), so E = 1 and C = 5. Row: E, D, A, B, C, F, G.
Step 4: Interchange D and C
D moves to position 5. To its right are F and G, so 2 boys sit to the right of D.""", trick=r"E D A B C F G → swap D and C → D is 5th → 2 boys on its right.")
S[9] = dict(raw=r"""Step 1: Write the condition as an equation
Let the price of one notebook be n and one pen be p. Then \( 10n = 4p \).
Step 2: Form the ratio
\( \dfrac{n}{p} = \dfrac{4}{10} \).
Step 3: Simplify
\( \dfrac{4}{10} = \dfrac{2}{5} \), so \( n : p = 2 : 5 \).
Step 4: Check
10 notebooks at 2 each cost 20, and 4 pens at 5 each cost 20 ✓.""", trick=r"10 notebooks = 4 pens → notebook to pen \( = 4 : 10 = 2 : 5 \) (the counts swap).")
S[10] = dict(raw=r"""Step 1: Find the rule in the first pair
677 − 623 = 54, so the second number is the first minus 54.
Step 2: Check with the last pair
6057 − 54 = 6003 ✓.
Step 3: Apply the rule to the third number
4042 − 54 = 3988.
Step 4: Answer
The missing number is 3988.""", trick=r"Each pair drops by 54 → 4042 − 54 = 3988.")
S[11] = dict(raw=r"""Step 1: Read the direction of the relation
Here the first number is related to the second as the third is to the fourth: 880 → 844 and 1162 → 1126.
Step 2: Find the rule
880 − 844 = 36 and 1162 − 1126 = 36, so the second number is the first minus 36.
Step 3: Work backwards for the missing number
? − 36 = 226 → ? = 226 + 36 = 262.
Step 4: Check
262 − 36 = 226 ✓. The missing number is 262.""", trick=r"Pairs drop by 36 → ? = 226 + 36 = 262.")
S[12] = dict(raw=r"""Step 1: Decode VARY → YEPV
V (22) → Y (25) is +3, A (1) → E (5) is +4, R (18) → P (16) is −2, Y (25) → V (22) is −3.
Step 2: Confirm with MIEN → PMCK
M → P +3, I → M +4, E → C −2, N → K −3 ✓. The rule is +3, +4, −2, −3.
Step 3: Apply the rule to EVEN
E + 3 = H, V + 4 = Z, E − 2 = C, N − 3 = K.
Step 4: Answer
EVEN is coded as HZCK.""", trick=r"Shifts +3, +4, −2, −3 → EVEN = HZCK.")
S[13] = dict(raw=r"""Step 1: Look at the first letters
T, S, R, Q → each goes back by 1, so the next is P.
Step 2: Look at the second letters
R, Q, P, O → each goes back by 1, so the next is N.
Step 3: Look at the numbers
60, 183, 306, 429 → +123 each time, so the next is 429 + 123 = 552.
Step 4: Answer
The missing term is PN552.""", trick=r"Letters −1, −1; number +123 → PN552.")
S[14] = dict(raw=r"""Step 1: Check the numbers
20, 150, 288, 422, 556, 690: from 288 onwards each gap is +134, so the series should be 20, 154, 288 … The second term's number is wrong.
Step 2: Check the first letters
K (11) +3 = N, N +3 = Q, Q +3 = T, T +3 = W, W +3 = Z. The second term should start with N, not O.
Step 3: Check the second and third letters
Second letters M, J, G, D, A, X fall by 3 ✓. Third letters should rise by 3: N → Q → T → W → Z → C, so the second term should end in Q, not R.
Step 4: Answer
The correct term is NJQ154, so OJR150 is the wrong term.""", trick=r"Letters +3, −3, +3 and number +134 → NJQ154 expected; OJR150 is wrong.")
S[15] = dict(raw=r"""Step 1: Check the first letters and numbers
T, W, Z, C, F, I rise by 3 ✓. The numbers 6, 12, 24, 48, 96, 192 double ✓.
Step 2: Check the second letters
From A → E → I → M the gap is +4. Working back, the second term should have A − 4 = W, and S + 4 = W ✓. The given term has U.
Step 3: Check the third letters
P → K → F → A fall by 5. Working back, the second term should have P + 5 = U, and Z − 5 = U ✓. The given term has W.
Step 4: Answer
The second term should be WWU12, so WUW12 is the wrong term.""", trick=r"Second letters +4, third letters −5 → WWU12 expected; WUW12 is wrong.")
S[16] = dict(raw=r"""Step 1: Set up the overlap condition
The minute hand gains 5.5° per minute on the hour hand. At 1:00 the hands are 30° apart.
Step 2: Time to close the gap
The hands overlap when the minute hand gains 30°: \( t = \dfrac{30}{5.5} = \dfrac{60}{11} \) minutes.
Step 3: Convert
\( \dfrac{60}{11} = 5\dfrac{5}{11} \) minutes ≈ 5 minutes 27 seconds.
Step 4: Answer
The hands overlap at about 1:05 AM.""", trick=r"Overlap after h o'clock: \( \dfrac{60h}{11} \) min → h = 1 gives about 5.45 min → 1:05.")
S[17] = dict(raw=r"""Step 1: Find the time that passes
From 6 AM to 6 PM is 12 hours = 720 minutes.
Step 2: Count the 5-minute blocks
\( \dfrac{720}{5} = 144 \) blocks.
Step 3: Total gain
\( 144 \times 2 = 288 \) seconds = 4 minutes 48 seconds.
Step 4: Answer
The clock runs fast, so at 6 PM it shows 6:04:48 PM.""", trick=r"12 h = 144 blocks of 5 min → 288 s = 4 min 48 s ahead → 6:04:48.")
S[18] = dict(raw=r"""Step 1: Describe the figures
Each figure has four pins (a triangle joined to a dot) on the four sides. A pin either has its dot towards the centre or its dot towards the edge.
Step 2: Find what changes each time
From figure 1 to 2 only the top pin flips; from 2 to 3 only the left pin flips; from 3 to 4 only the bottom pin flips. So exactly one pin flips per step, moving anticlockwise: top → left → bottom.
Step 3: Apply the next change
The next pin to flip is the right one. In figure 4 its dot is towards the centre, so in figure 5 its dot goes to the edge; the other three pins stay as in figure 4.
Step 4: Pick the figure
The answer is the figure with the top dot towards the centre, the left dot at the edge, the bottom dot towards the centre and the right dot at the edge.""", trick=r"One pin flips per step, anticlockwise (top, left, bottom) → right pin flips next.")
S[19] = dict(raw=r"""Step 1: Track the corner letters
A moves one corner clockwise each step (top-left → top-right → bottom-right → bottom-left → top-left), and so does E (bottom-right → bottom-left → top-left → top-right → bottom-right). C and H swap between two corners each step (C: top-right/bottom-right, H: bottom-left/top-left).
Step 2: Corners in figure 5
A is back at top-left, C at top-right, H at bottom-left and E at bottom-right — the same corners as in figure 1.
Step 3: Track the middle row
K alternates left/right, so it is on the left. B and D follow the same cycle two steps apart (B: middle, middle, right, left; D: right, left, middle, middle), so in figure 5 B is in the middle and D on the right — the middle row reads K B D, as in figure 1.
Step 4: Pick the figure
Figure 5 repeats figure 1: A C on top, K B D in the middle, H E at the bottom.""", trick=r"The whole pattern has a cycle of 4 → figure 5 = figure 1.")
S[20] = dict(raw=r"""Step 1: Describe the figures
Each figure has two letters in the top corners and four letters in a row below them — six letters K, L, R, T, O, P in a ring.
Step 2: Find the movement
From figure 1 to 2: the top-right letter moves to top-left, the last letter of the row moves to top-right, the row shifts one place right and the old top-left letter starts the row. Every letter moves one place round the same ring.
Step 3: Apply it to figure 4 (O T / P L K R)
T goes to top-left, R (end of the row) goes to top-right, O starts the row and P, L, K shift right → row O P L K.
Step 4: Pick the figure
Figure 5 has T and R on top and O P L K below.""", trick=r"Each letter moves one place round the ring → T R / OPLK.")
