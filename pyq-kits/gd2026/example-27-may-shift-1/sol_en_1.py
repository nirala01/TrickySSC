S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
−827 → −824 is +3; −824 → −819 is +5; then −819 → −814 → −809 → −804 → −799 → −794 is +5 every time.
Step 2: Fix the rule
Seven of the gaps should be equal; six of them are +5, so the series goes up by +5 each time.
Step 3: Locate the odd term
Working back from −824: \( -824 - 5 = -829 \). The first term should be −829, not −827.
Step 4: Check
−829, −824, −819, −814, −809, −804, −799, −794: every difference is +5 ✓. The wrong term is −827.""", trick=r"All gaps +5 except the first (+3) → first term −827 is wrong (should be −829).")
S[2] = dict(raw=r"""Step 1: Test multiplication by 3
\( 15 \times 3 = 45 \) and the next term is 42, so 3 is subtracted. \( 42 \times 3 = 126 \) and the next term is 123 (−3 again).
Step 2: Confirm the rule
\( 123 \times 3 - 3 = 366 \), \( 366 \times 3 - 3 = 1095 \), \( 1095 \times 3 - 3 = 3282 \) ✓. Rule: ×3 − 3.
Step 3: Find the missing term
\( 3282 \times 3 - 3 = 9846 - 3 = 9843 \).
Step 4: Check with the last term
\( 9843 \times 3 - 3 = 29529 - 3 = 29526 \) ✓. The missing term is 9843.""", trick=r"×3 − 3 each time → 3282 × 3 − 3 = 9843.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
E = 5, D = 4, A = 1, V = 22, O = 15, F = 6, U = 21, ?
Step 2: Find the gaps
5 → 4 is −1, 4 → 1 is −3, 1 → 22 is −5 (1 − 5 = −4, and −4 + 26 = 22), 22 → 15 is −7, 15 → 6 is −9.
Step 3: Continue the odd-number pattern
6 − 11 = −5, and −5 + 26 = 21 = U ✓. Next gap is −13: \( 21 - 13 = 8 \), which is H.
Step 4: Answer
The gaps are −1, −3, −5, −7, −9, −11, −13, so the missing letter is H.""", trick=r"Gaps −1, −3, −5, −7 … (wrap past A) → U − 13 = H.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: L, ?, T, X, B, F, J, N. Second letters: O, ?, Y, D, I, N, S, X.
Step 2: Rule for the first letters
T (20) → X (24) → B (28 − 26 = 2) → F → J → N: +4 each time. So the missing first letter is L + 4 = P.
Step 3: Rule for the second letters
Y (25) → D (30 − 26 = 4) → I → N → S → X: +5 each time. So the missing second letter is O + 5 = T.
Step 4: Check
P + 4 = T ✓ and T + 5 = Y ✓. The missing term is PT.""", trick=r"First letters +4, second letters +5 → L+4 = P, O+5 = T → PT.")
S[5] = dict(raw=r"""Step 1: Find the rule in the first pair
JH → HC: J (10) − 2 = H (8); H (8) − 5 = C (3).
Step 2: Check with the last pair
LZ → JU: L (12) − 2 = J (10); Z (26) − 5 = U (21) ✓. Rule: first letter −2, second letter −5.
Step 3: Work backwards for the missing cluster
The missing cluster becomes RS, so reverse the rule: R (18) + 2 = T (20); S (19) + 5 = X (24).
Step 4: Check
TX → T − 2 = R, X − 5 = S → RS ✓. The answer is TX.""", trick=r"First −2, second −5; reverse it → R+2, S+5 = TX.")
S[6] = dict(raw=r"""Step 1: Rule inside the first set (WI, TB, QU)
First letters W (23) → T (20) → Q (17): −3 each. Second letters I (9) → B (2) → U (−5 + 26 = 21): −7 each.
Step 2: Confirm with the second set (CT, ZM, WF)
C (3) → Z (0 → 26) → W (23): −3 each. T (20) → M (13) → F (6): −7 each ✓.
Step 3: Test the options
(EP, BI, YB): E (5) → B (2) → Y (−1 + 26 = 25): −3 each; P (16) → I (9) → B (2): −7 each ✓.
Step 4: Reject the others
(IF, EC, XV): I → E is −4 ✗. (HM, DJ, WC): H → D is −4 ✗. (IP, CM, BF): I → C is −6 ✗. So (EP, BI, YB) follows the rule.""", trick=r"First letters −3, second letters −7 → (EP, BI, YB).")
S[7] = dict(raw=r"""Step 1: Is 1900 a leap year?
A century year is a leap year only if it is divisible by 400. 1900 ÷ 400 is not exact, so 1900 is NOT a leap year.
Step 2: Days in each month
December = 31, February = 28 (not a leap year), March = 31, October = 31.
Step 3: Add them
\( 31 + 28 + 31 + 31 = 121 \).
Step 4: Answer
The total number of days is 121.""", trick=r"1900 is not leap (not divisible by 400) → 31 + 28 + 31 + 31 = 121.")
S[8] = dict(raw=r"""Step 1: Use "Only P is to the left of Q"
Exactly one person is to the left of Q, and that person is P. So P is first and Q is second from the left: P Q _ _ _.
Step 2: Place R
Q and R are immediate neighbours, so R is third: P Q R _ _.
Step 3: Place S and T
S and R are immediate neighbours, so S is fourth. T takes the last seat: P Q R S T.
Step 4: Answer
Facing north, the right end is the fifth seat, so T sits at the right end.""", trick=r"P Q R S T → right end = T.")
S[9] = dict(raw=r"""Step 1: The cheapest pen
"Price of no pen is less than F" means F is the cheapest.
Step 2: Build the chain
B is more than E but less than A: E < B < A. D is more than A: A < D. C is more than D: D < C.
Step 3: Full order
F < E < B < A < D < C (cheapest to costliest).
Step 4: Count between F and D
Pens costing more than F but less than D are E, B and A — that is 3 pens.""", trick=r"F < E < B < A < D < C → E, B, A = 3.")
S[10] = dict(raw=r"""Step 1: Look at the first pair
The first figure is a square inside a square; the second is a pentagon inside a square.
Step 2: Find the rule
The outer square stays the same, and the inner shape gains one side: 4 sides (square) → 5 sides (pentagon).
Step 3: Apply the rule
The third figure has a triangle (3 sides) inside a square, so the answer must have a 4-sided shape inside a square.
Step 4: Choose the figure
The square tilted on its corner (a diamond, 4 sides) fits. The triangle (3), pentagon (5) and hexagon (6) do not.""", trick=r"Inner shape gets one more side: 3 → 4 (diamond).")
S[11] = dict(raw=r"""Step 1: Look at the first pair
The first figure has a diamond (4 sides) with a triangle (3 sides) inside it; the second figure has ONE "+" symbol.
Step 2: Find the rule
The number of symbols equals the difference between the sides of the two inner shapes: \( 4 - 3 = 1 \) symbol.
Step 3: Apply the rule
The third figure has a hexagon (6 sides) with a diamond (4 sides) inside: \( 6 - 4 = 2 \), so the answer has 2 symbols.
Step 4: Choose the figure
Only the figure with two % symbols has exactly 2 symbols; the others have 3 or 5.""", trick=r"Symbols = difference of sides: 6 − 4 = 2 → % %.")
S[12] = dict(raw=r"""Step 1: First pair (KLP40 → NOS240)
K + 3 = N, L + 3 = O, P + 3 = S; 40 + 200 = 240.
Step 2: Second pair (AWV60 → DZY260)
A + 3 = D, W + 3 = Z, V + 3 = Y; 60 + 200 = 260 ✓. Rule: every letter +3, number +200.
Step 3: Apply to BDJ90
B + 3 = E, D + 3 = G, J + 3 = M; 90 + 200 = 290.
Step 4: Answer
BDJ90 → EGM290.""", trick=r"Each letter +3, number +200 → EGM290.")
S[13] = dict(raw=r"""Step 1: All words start with "Fun"
Compare what comes after "Fun": nothing (Fun), "c" (Function), "d" (Fund, Fundamental), "e" (Funeral).
Step 2: Order by the fourth letter
Fun comes first (shortest), then c, then d, then e.
Step 3: Order Fund and Fundamental
"Fund" is a prefix of "Fundamental", so Fund comes before Fundamental.
Step 4: Final order
Fun (2), Function (1), Fund (3), Fundamental (4), Funeral (5) → 2 1 3 4 5.""", trick=r"Fun < Func… < Fund < Fundamental < Fune… → 21345.")
S[14] = dict(raw=r"""Step 1: First pair
\( 5984 - 5940 = 44 \).
Step 2: Second pair
\( 9360 - 9316 = 44 \) ✓. Rule: add 44.
Step 3: Apply to 3498
\( 3498 + 44 = 3542 \).
Step 4: Answer
The missing number is 3542.""", trick=r"+44 → 3498 + 44 = 3542.")
S[15] = dict(raw=r"""Step 1: First pair
\( 726 \times 4 = 2904 \), and \( 2904 + 6 = 2910 \).
Step 2: Second pair
\( 283 \times 4 = 1132 \), and \( 1132 + 6 = 1138 \) ✓. Rule: ×4 + 6.
Step 3: Work back from 3458
\( 3458 - 6 = 3452 \), and \( 3452 \div 4 = 863 \).
Step 4: Check
\( 863 \times 4 + 6 = 3452 + 6 = 3458 \) ✓. The missing number is 863.""", trick=r"×4 + 6; reverse: (3458 − 6) ÷ 4 = 863.")
S[16] = dict(raw=r"""Step 1: Decode ROSE → UTQA
R (18) + 3 = U, O (15) + 5 = T, S (19) − 2 = Q, E (5) − 4 = A (1).
Step 2: Confirm with NOCK → QTAG
N + 3 = Q, O + 5 = T, C − 2 = A, K − 4 = G ✓. Rule: +3, +5, −2, −4.
Step 3: Apply to WAIT
W (23) + 3 = Z, A (1) + 5 = F, I (9) − 2 = G, T (20) − 4 = P.
Step 4: Answer
WAIT is coded as ZFGP.""", trick=r"+3, +5, −2, −4 → WAIT = ZFGP.")
S[17] = dict(raw=r"""Step 1: First letters
C, F, I, L, O, R: +3 each time ✓.
Step 2: Second letters
A, F, ?, P, U, Z: +5 each time, so the third term should have K (F + 5), but it has R ✗.
Step 3: Third letters and numbers
T (20), L (12), ?, V, N, F: −8 each time, so the third term should have D (12 − 8 = 4), but it has E ✗. Numbers 1500, 1286, 1072, 858, 644, 430: −214 each ✓.
Step 4: Answer
The third term should be IKD1072, so IRE1072 is the wrong term.""", trick=r"Letters +3, +5, −8 → third term should be IKD1072; IRE1072 is wrong.")
S[18] = dict(raw=r"""Step 1: Numbers
12, 243, 475, 705, 936, 1167: the gaps are 231, 232, 230, 231, 231. With +231 every time, the third number should be 474, not 475.
Step 2: First letters
Q (17), O (15), ?, K (11), I (9), G (7): −2 each, so the third should be M (13), but it is N ✗.
Step 3: Second and third letters
R, N, ?, F, B, X: −4 each → J (not K). T, N, ?, B, V, P: −6 each → H (not J).
Step 4: Answer
The third term should be MJH474, so NKJ475 is the wrong term.""", trick=r"Letters −2, −4, −6 and numbers +231 → third term should be MJH474; NKJ475 is wrong.")
S[19] = dict(raw=r"""Step 1: Count the black squares
Figures 1 to 4 have 3, 3, 2, 2 black squares at the top left — the count drops by one after every two figures.
Step 2: Count the crosses
Figures 1 to 4 have 1, 1, 2, 2 crosses at the bottom right — the count rises by one after every two figures.
Step 3: Figure 5
Figure 5 starts a new pair, so it has 2 − 1 = 1 black square and 2 + 1 = 3 crosses.
Step 4: Choose the figure
Only the figure with one black square and three crosses (×××) fits. The others have two squares, a hollow square or ÷ signs.""", trick=r"Squares 3, 3, 2, 2, 1; crosses 1, 1, 2, 2, 3.")
S[20] = dict(raw=r"""Step 1: The line
The diagonal line alternates: \, /, \, / — so figure 5 has a "\" line.
Step 2: The number of dots
The dots increase by one each time: 1, 2, 3, 4 — so figure 5 has 5 dots.
Step 3: Where the dots sit
The dots move one quarter of the circle clockwise each time: lower-left (figure 1), upper-left (figure 2), upper-right (figure 3), lower-right (figure 4). Figure 5 returns to the lower-left.
Step 4: Choose the figure
The answer is the "\" line with five dots in the lower-left half. The "\" figure with dots in the upper-right repeats figure 3's position, and the two "/" figures have the wrong line.""", trick=r"Line alternates \ /; dots +1 and move one quarter clockwise → \ with 5 dots lower-left.")
