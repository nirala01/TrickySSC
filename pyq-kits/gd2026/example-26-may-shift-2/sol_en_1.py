S = {}
S[1] = dict(raw=r"""Step 1: Look at the known terms
353, 356, 359, 362, 365, 368: each term is 3 more than the one before.
Step 2: Fix the rule
The series goes up by +3 at every step.
Step 3: Find the missing term
From 347: \( 347 + 3 = 350 \). Going back from 353: \( 353 - 3 = 350 \).
Step 4: Check
347 → 350 → 353 → 356: every difference is +3 ✓. The missing term is 350.""", trick=r"+3 each time → 347 + 3 = 350.")
S[2] = dict(raw=r"""Step 1: Test multiplication by 3
\( -54 \times 3 = -162 \), and the next term is −164, so the rule looks like ×3 and then subtract 2.
Step 2: Confirm the rule on the next terms
\( -164 \times 3 - 2 = -494 \); \( -494 \times 3 - 2 = -1484 \); \( -1484 \times 3 - 2 = -4454 \).
Step 3: One more check
\( -4454 \times 3 - 2 = -13364 \) ✓. The rule is ×3 − 2 throughout.
Step 4: Find the missing term
\( -13364 \times 3 - 2 = -40092 - 2 = -40094 \). The missing term is −40094.""", trick=r"×3 − 2 each time → −13364 × 3 − 2 = −40094.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
D = 4, H = 8, M = 13, Q = 17, V = 22, E = 5 (31 − 26), I = 9 (35 − 26).
Step 2: Find the gaps
D → H (+4), H → M (+5), M → Q (+4), Q → V (+5): the gaps alternate +4, +5.
Step 3: Next term after V
The next gap is +4: \( 22 + 4 = 26 \), which is Z.
Step 4: Check
Z (26) + 5 = 31 → E ✓, and E + 4 = I ✓. The missing term is Z; W, C and Y break the +4/+5 pattern.""", trick=r"Gaps +4, +5 alternate → V + 4 = Z.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: S, V, Y, B, E, H, K, ?. Second letters: X, B, F, J, N, R, V, ?.
Step 2: Rule for the first letters
S (19) → V (22) → Y (25) → B (28 − 26 = 2): +3 each time. So K (11) + 3 = N.
Step 3: Rule for the second letters
X (24) → B (2) → F (6) → J (10): +4 each time. So V (22) + 4 = Z.
Step 4: Answer
The missing term is NZ. NA breaks the second-letter rule, while KZ and QX break the first-letter rule.""", trick=r"First letters +3, second letters +4 → NZ.")
S[5] = dict(raw=r"""Step 1: Study the pair XY → DB
X (24) + 6 = 30 − 26 = 4 = D. Y (25) is opposite to B (2) because \( 25 + 2 = 27 \).
Step 2: Confirm with UE → AV
U (21) + 6 = 27 − 26 = 1 = A ✓. E (5) is opposite to V (22) because \( 5 + 22 = 27 \) ✓.
Step 3: Apply the rule backwards to WS
First letter: W (23) − 6 = 17 = Q. Second letter: opposite of S (19) is \( 27 - 19 = 8 \) = H.
Step 4: Answer
The missing cluster is QH. Check: Q + 6 = W and H ↔ S are opposite letters ✓.""", trick=r"First letter +6, second letter → its opposite (sum 27) → QH.")
S[6] = dict(raw=r"""Step 1: Study the first set (RQ, NK, JE)
First letters: R → N → J, each −4. Second letters: Q → K → E, each −6.
Step 2: Confirm with the second set (QX, MR, IL)
Q → M → I (−4 each) and X → R → L (−6 each) ✓.
Step 3: Test the sets in the options
(PJ, LD, HX): P → L → H (−4 each) and J (10) → D (4) → X (4 − 6 = −2, i.e. 24) — −6 each ✓.
Step 4: Reject the others
(NZ, IV, DP) has −5 in the first letters; (MV, JR, CL) has −3 and −7; (TX, MT, JN) has −7 and −3. Only (PJ, LD, HX) follows the rule.""", trick=r"First letters −4, second letters −6 → (PJ, LD, HX).")
S[7] = dict(raw=r"""Step 1: Find the day of 29 February
A leap year has 29 days in February. 29 February is 28 days after 1 February, and 28 days = 4 full weeks, so 29 February is also a Sunday.
Step 2: Find the day of 1 March
1 March comes right after Sunday 29 February, so it is a Monday.
Step 3: Count the extra days in March
March has 31 days = 4 weeks + 3 days. Every day occurs 4 times, and the 3 extra days are the first three days: Monday, Tuesday, Wednesday (they occur 5 times).
Step 4: Count Fridays and Saturdays
Friday and Saturday are not among the extra days, so each occurs 4 times: \( 4 + 4 = 8 \).""", trick=r"1 March = Monday; extra days Mon, Tue, Wed → Fri 4 + Sat 4 = 8.")
S[8] = dict(raw=r"""Step 1: Use the D–C clue
D is to the immediate left of C, so the block is D C.
Step 2: Use the B clue
B is the neighbour of both E and C, so B sits between them: D C B E.
Step 3: Place A
A is third to the left of B. In D C B E, the seat third to the left of B is just left of D, so A comes first: A D C B E.
Step 4: Read the ends
The left end is A and the right end is E, so A and E sit at the ends.""", trick=r"D C + B between C and E + A third left of B → A D C B E → ends A, E.")
S[9] = dict(raw=r"""Step 1: Place K
K is taller than only 3 persons, so exactly 2 persons are taller than K — K is 3rd from the top.
Step 2: Place J
J is taller than M, N and O but is not the tallest. K is already 3rd, so J must be 2nd from the top.
Step 3: Place the rest
M, N and O are below J; with K 3rd, they fill places 4 to 6. The only person left for the top place is L.
Step 4: Answer
Order from the top: L > J > K > (M, N, O). The tallest person is L.""", trick=r"K is 3rd, J is 2nd (not tallest) → L is the tallest.")
S[10] = dict(raw=r"""Step 1: Count the symbols in the first figure
The first figure has three symbols: a cross (×), a division sign (÷) and a small square.
Step 2: Find the relation
Its partner is a triangle — a shape with 3 sides. So the number of symbols = the number of sides of the shape.
Step 3: Count the symbols in the third figure
The third figure has five symbols: a triangle, a dot (circle), a minus sign, a plus sign and a diamond.
Step 4: Answer
Five symbols → a shape with 5 sides, i.e. the pentagon. The triangle, square and circle do not have 5 sides.""", trick=r"Number of symbols = number of sides → 5 symbols → pentagon.")
S[11] = dict(raw=r"""Step 1: Compare the outer shapes of the first pair
The square (4 sides) becomes a hexagon (6 sides): the outer shape gains 2 sides.
Step 2: Compare the inner lines of the first pair
The square is divided by a plain cross (one horizontal and one vertical line), and the hexagon keeps exactly the same plain cross.
Step 3: Apply to the third figure
The triangle has 3 sides, so the answer must have \( 3 + 2 = 5 \) sides — a pentagon — divided by a plain cross like the hexagon.
Step 4: Choose the figure
The pentagon with only one horizontal and one vertical line fits. The pentagon with an extra slanting line, the pentagon with extra horizontal lines and the circle do not.""", trick=r"Sides +2 (3 → 5), inside a plain cross → pentagon with a cross.")
S[12] = dict(raw=r"""Step 1: Study the first pair ART14 → EVX196
Letters: A → E, R → V, T → X, each +4. Number: \( 14^{2} = 196 \).
Step 2: Confirm with the last pair LPT17 → PTX289
L → P, P → T, T → X (+4 each) and \( 17^{2} = 289 \) ✓.
Step 3: Work backwards from RUX400
Letters −4: R → N, U → Q, X → T, giving NQT. Number: \( \sqrt{400} = 20 \).
Step 4: Answer
The missing cluster is NQT20. Check: N + 4 = R, Q + 4 = U, T + 4 = X and \( 20^{2} = 400 \) ✓.""", trick=r"Letters +4, number squared → reverse RUX400 → NQT20.")
S[13] = dict(raw=r"""Step 1: All five words begin with "Inco"
Compare the 5th letter: Incoordination has "o"; Incorporate, Incorrect, Incorrupt and Incorruption have "r". Since o comes before r, Incoordination (3) is first.
Step 2: Compare the "Incor…" words
Incorp- (Incorporate) comes before Incorr- because p comes before r, so Incorporate (2) is next.
Step 3: Compare the "Incorr…" words
Incorre- (Incorrect) comes before Incorru- (u after e), so Incorrect (1) is next.
Step 4: Last two
Incorrupt is the start of Incorruption, so the shorter word comes first: 4 then 5. Order: 3, 2, 1, 4, 5 → 32145.""", trick=r"Incoo- < Incorp- < Incorre- < Incorrupt < Incorruption → 32145.")
S[14] = dict(raw=r"""Step 1: Study the first pair
\( 5544 - 5497 = 47 \), so the second number is the first + 47.
Step 2: Confirm with the second pair
\( 6981 - 6934 = 47 \) ✓.
Step 3: Apply the rule
\( 6377 + 47 = 6424 \).
Step 4: Check
6424 − 6377 = 47, the same gap as in both examples ✓. The answer is 6424.""", trick=r"Add 47 → 6377 + 47 = 6424.")
S[15] = dict(raw=r"""Step 1: Study the first pair
Half of 614 is 307, and \( 307 + 3 = 310 \). So the rule may be ÷2 then +3.
Step 2: Confirm with the second pair
\( 308 \div 2 = 154 \), and \( 154 + 3 = 157 \) ✓.
Step 3: Apply the rule
\( 890 \div 2 = 445 \), and \( 445 + 3 = 448 \).
Step 4: Answer
The missing number is 448. The other options do not fit ÷2 + 3.""", trick=r"Half + 3 → 890 ÷ 2 + 3 = 448.")
S[16] = dict(raw=r"""Step 1: Add the letter positions of LINE
L = 12, I = 9, N = 14, E = 5: \( 12 + 9 + 14 + 5 = 40 \), and \( 40 \times 4 = 160 \) ✓.
Step 2: Confirm with BOOK
B = 2, O = 15, O = 15, K = 11: \( 2 + 15 + 15 + 11 = 43 \), and \( 43 \times 4 = 172 \) ✓.
Step 3: Apply to CORE
C = 3, O = 15, R = 18, E = 5: \( 3 + 15 + 18 + 5 = 41 \).
Step 4: Code
\( 41 \times 4 = 164 \). So CORE is coded as 164.""", trick=r"(Sum of letter positions) × 4 → CORE = 41 × 4 = 164.")
S[17] = dict(raw=r"""Step 1: Letter pattern
MOU → ? → GIO → DFL → ACI: each letter moves back 3 (G → D → A, I → F → C, O → L → I).
Step 2: Letters of the missing term
M − 3 = J, O − 3 = L, U − 3 = R, so the letters are JLR.
Step 3: Number pattern
\( 168.75 \div 112.5 = 1.5 \), \( 253.125 \div 168.75 = 1.5 \): each number is 1.5 times the one before. So \( 75 \times 1.5 = 112.5 \).
Step 4: Answer
The missing term is JLR112.5. Check: \( 112.5 \times 1.5 = 168.75 \) ✓.""", trick=r"Letters −3, number ×1.5 → JLR112.5.")
S[18] = dict(raw=r"""Step 1: First letters
F → ? → H → I → J: +1 each time, so the missing first letter is G.
Step 2: Second and third letters
Second: L → ? → J → I → H (−1 each), so K. Third: C → ? → E → F → G (+1 each), so D.
Step 3: Number pattern
\( 727 - 519 = 208 \) and \( 935 - 727 = 208 \): +208 each time. So \( 103 + 208 = 311 \).
Step 4: Answer
The missing term is GKD311. Check: \( 311 + 208 = 519 \) ✓.""", trick=r"Letters +1, −1, +1; number +208 → GKD311.")
S[19] = dict(raw=r"""Step 1: Count the arrows in each figure
Figures 1 and 2 have one arrow, figures 3 and 4 have two arrows: one arrow is added after every two figures.
Step 2: Fix the count for figure 5
Figure 5 starts a new pair, so it must have three arrows.
Step 3: Fix the shading
In the odd figures (1 and 3) the top arrow-head is shaded and the arrows below it are plain; in the even figures all heads are plain. So figure 5 has a shaded top head and two plain heads below.
Step 4: Choose the figure
The figure with three stacked arrows, a shaded top head and nothing sticking out above it matches. The figure whose shaded head has an extra line above it, and the two figures with no shaded head, do not.""", trick=r"Count 1, 1, 2, 2 → 3; odd figures have a shaded top head.")
S[20] = dict(raw=r"""Step 1: Track one letter
P is top-left in figure 1, top-right in figure 2, bottom-left in figure 3 and top-left in figure 4.
Step 2: Find the steps
All four letters rotate clockwise together: by 1 place (figure 1 → 2), by 2 places (2 → 3), by 1 place (3 → 4). So the steps go 1, 2, 1, 2 …
Step 3: Apply 2 clockwise places to figure 4 (P Q / S R)
After 1 place: S P / R Q. After 2 places: R S / Q P.
Step 4: Choose the figure
The answer has R and S on top and Q and P below (R S / Q P). The other arrangements break the 1, 2, 1, 2 rotation.""", trick=r"Clockwise 1, 2, 1, 2 places → P Q / S R moves 2 → R S / Q P.")
