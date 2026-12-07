S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
−261 → −255 is +6; −255 → −250 is +5; −250 → −243 is +7; then −243 → −237 → −231 → −225 → −219 is +6 each time.
Step 2: Fix the rule
The series should rise by 6 at every step. Only the two gaps around −250 (+5 and +7) break the rule.
Step 3: Find the correct term
\( -255 + 6 = -249 \), and \( -249 + 6 = -243 \) ✓. So −250 should have been −249.
Step 4: Check
−261, −255, −249, −243, −237, −231, −225, −219: every difference is +6 ✓. The wrong term is −250.""", trick=r"Gap is +6 throughout; +5 then +7 around −250 → it should be −249.")
S[2] = dict(raw=r"""Step 1: Test the known terms
\( -248 \times 2 - 4 = -500 \), \( -500 \times 2 - 4 = -1004 \), \( -1004 \times 2 - 4 = -2012 \).
Step 2: Fix the rule
Each term is doubled and then 4 is subtracted (×2 − 4).
Step 3: Find the missing term
\( -59 \times 2 - 4 = -118 - 4 = -122 \).
Step 4: Check with the next terms
\( -122 \times 2 - 4 = -248 \) ✓, \( -2012 \times 2 - 4 = -4028 \) ✓, \( -4028 \times 2 - 4 = -8060 \) ✓. The missing term is −122.""", trick=r"×2 − 4 each time → \( -59 \times 2 - 4 = -122 \).")
S[3] = dict(raw=r"""Step 1: Write the letter positions
U = 21, Q = 17, L = 12, F = 6, Y = 25, ?, H = 8, X = 24.
Step 2: Find the rule from the known gaps
U → Q is −4; Q → L is −5; L → F is −6; F → Y is −7 (6 − 7 = −1, and −1 + 26 = 25 = Y). The gap grows by 1 each time.
Step 3: Find the missing letter
The next gap is −8: 25 − 8 = 17 = Q.
Step 4: Check
Q − 9 = 17 − 9 = 8 = H ✓; H − 10 = −2 → −2 + 26 = 24 = X ✓. The missing letter is Q.""", trick=r"Gaps −4, −5, −6, −7, −8 (wrap after A) → Y − 8 = Q.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: ?, V, B, F, L, P, V, Z. Second letters: ?, J, D, X, R, L, F, Z.
Step 2: Rule for the first letters
V (22) → B (2) is +6; B → F (6) is +4; F → L (12) is +6; L → P (16) is +4; P → V is +6; V → Z is +4. The gaps alternate +6, +4, so the gap before V is +4 and the first letter is V − 4 = R (18).
Step 3: Rule for the second letters
J (10) → D (4) → X (24) → R (18) → L (12) → F (6) → Z (26): −6 each time. So the second letter is J + 6 = P (16).
Step 4: Answer
The missing term is RP. Check: R + 4 = V ✓ and P − 6 = J ✓.""", trick=r"First letters +4, +6 alternately; second letters −6 → V − 4 = R, J + 6 = P → RP.")
S[5] = dict(raw=r"""Step 1: First pair YJ → UE
Y (25) − 4 = U (21); J (10) − 5 = E (5).
Step 2: Third pair KB → GW
K (11) − 4 = G (7); B (2) − 5 = −3 → −3 + 26 = 23 = W ✓. The rule is first letter −4, second letter −5.
Step 3: Work back from PX
First letter = P (16) + 4 = T (20); second letter = X (24) + 5 = 29 − 26 = 3 = C.
Step 4: Check
TC → T − 4 = P ✓, C − 5 = −2 → 24 = X ✓. The missing cluster is TC.""", trick=r"Rule −4, −5; reverse it on PX → P + 4 = T, X + 5 = C → TC.")
S[6] = dict(raw=r"""Step 1: First set (YB, WY, UV)
First letters Y (25) → W (23) → U (21): −2 each. Second letters B (2) → Y (25) → V (22): −3 each (2 − 3 = −1 → 25).
Step 2: Second set (BO, ZL, XI)
First letters B (2) → Z (26) → X (24): −2 each. Second letters O (15) → L (12) → I (9): −3 each ✓.
Step 3: Test the options
(MF, KD, HX): F → D is −2 ✗. (CZ, AX, XT): Z → X is −2 ✗. (RC, PA, MZ): C → A is −2 ✗.
Step 4: Confirm the answer
(WE, UB, SY): W (23) → U (21) → S (19) is −2 each; E (5) → B (2) → Y (25) is −3 each ✓. So (WE, UB, SY) follows the same rule.""", trick=r"First letters −2, second letters −3 → only (WE, UB, SY) fits.")
S[7] = dict(raw=r"""Step 1: Is 1800 a leap year?
A century year is a leap year only if it is divisible by 400. \( 1800 \div 400 = 4.5 \), so 1800 is not a leap year.
Step 2: Days in February
In an ordinary year February has 28 days.
Step 3: Days in the other months
November = 30, July = 31, September = 30.
Step 4: Add
\( 30 + 28 + 31 + 30 = 119 \) days.""", trick=r"1800 is not divisible by 400 → Feb = 28 → 30 + 28 + 31 + 30 = 119.")
S[8] = dict(raw=r"""Step 1: Use the direct clues
All face north, so left means the left end of the row. D is to the immediate left of C → "D C" sit together. B is a neighbour of both E and C → B sits between them: "C B E" or "E B C".
Step 2: Join the two blocks
D is immediately left of C, so B cannot be on C's left. Hence the block is D C B E.
Step 3: Place A
A is third to the left of B. In a row of five this is possible only when A is at position 1 and B at position 4.
Step 4: Final row and answer
Left to right: A, D, C, B, E. Every clue is satisfied, and the middle (third) seat is taken by C.""", trick=r"D C + C B E → D C B E; A third to the left of B → A D C B E → middle = C.")
S[9] = dict(raw=r"""Step 1: Fix the top two
Sales of L is less than only O → O is the highest and L is second: O > L.
Step 2: Fix the bottom two
Sales of P is more than only Q → Q is the lowest and P is second lowest: P > Q.
Step 3: Place N and M
Only places 3 and 4 are left, and N > M. So the order is O > L > N > M > P > Q.
Step 4: Test the statements
I. M > Q — true (M is 4th, Q is 6th). II. M > L — false (L is above M). So only statement I is correct.""", trick=r"O > L > N > M > P > Q → M > Q true, M > L false → Only I.")
S[10] = dict(raw=r"""Step 1: Study the first pair
The first figure is a hexagon (6 sides) and the second is a heptagon (7 sides).
Step 2: State the rule
The second figure has one more side than the first: \( 6 + 1 = 7 \).
Step 3: Apply it to the third figure
The third figure is a square (4 sides), so the missing figure must have \( 4 + 1 = 5 \) sides — a pentagon.
Step 4: Match the option
Figure 1 is a triangle (3 sides), figure 2 a tilted square (4), figure 4 a hexagon (6). Only figure 3 is a five-sided figure.""", trick=r"Sides +1: hexagon → heptagon, so square → pentagon.")
S[11] = dict(raw=r"""Step 1: Study the first pair
First figure: Q 1 on top, R above 2 on the right, S 3 at the bottom, T above 4 on the left. Second figure: 1 Q on top, 2 above R, 3 S at the bottom, 4 above T.
Step 2: State the rule
Each letter-number pair stays on its own side, but the letter and the number exchange places.
Step 3: Apply it to the third figure
5 U (top) → U 5; 6 above V (right) → V above 6; W 7 (bottom) → 7 W; X above 8 (left) → 8 above X.
Step 4: Match the option
Figure 1 still has W 7 at the bottom, figure 3 still has 6 above V, and figure 4 still has X above 8. Only figure 2 shows U 5, V above 6, 7 W and 8 above X.""", trick=r"Every pair swaps in place: 5U → U5, 6/V → V/6, W7 → 7W, X/8 → 8/X.")
S[12] = dict(raw=r"""Step 1: First pair AKT82 → EOY164
A (1) + 4 = E (5); K (11) + 4 = O (15); T (20) + 5 = Y (25); \( 82 \times 2 = 164 \).
Step 2: Second pair LMN61 → PQS122
L (12) + 4 = P; M (13) + 4 = Q; N (14) + 5 = S (19); \( 61 \times 2 = 122 \) ✓. The rule is +4, +4, +5 for the letters and ×2 for the number.
Step 3: Apply it to CJP93
C (3) + 4 = G (7); J (10) + 4 = N (14); P (16) + 5 = U (21); \( 93 \times 2 = 186 \).
Step 4: Answer
The required cluster is GNU186.""", trick=r"Letters +4, +4, +5 and number ×2 → CJP93 → GNU186.")
S[13] = dict(raw=r"""Step 1: Compare the common letters
All five words begin with P-O-S. The fourth letter is I in Positure, Positive, Position and Pository, but S in Possibility. I comes before S, so Possibility is last.
Step 2: Compare the sixth letter of the four POSIT- words
Position (I), Positive (I), Pository (O), Positure (U). I comes before O, and O before U.
Step 3: Separate Position and Positive
Both begin with POSITI; the seventh letter is O in Position and V in Positive, so Position comes first.
Step 4: Final order
Position (3), Positive (2), Pository (5), Positure (1), Possibility (4) → 32514.""", trick=r"POSITI-O, POSITI-V, POSITO, POSITU, then POSS → 3, 2, 5, 1, 4.")
S[14] = dict(raw=r"""Step 1: First pair
\( 4244 - 4197 = 47 \).
Step 2: Second pair
\( 6679 - 6632 = 47 \). So the second number of each pair is 47 less than the first.
Step 3: Apply it to the third pair
\( ? - 47 = 2367 \Rightarrow ? = 2367 + 47 = 2414 \).
Step 4: Check
\( 2414 - 47 = 2367 \) ✓. The required number is 2414.""", trick=r"Each pair differs by 47 → \( 2367 + 47 = 2414 \).")
S[15] = dict(raw=r"""Step 1: First pair
\( 198 \times 2 = 396 \) and \( 396 - 10 = 386 \).
Step 2: Second pair
\( 502 \times 2 - 10 = 1004 - 10 = 994 \) ✓. The rule is: second number = first number × 2 − 10.
Step 3: Apply it to the third pair
\( ? \times 2 - 10 = 1600 \Rightarrow ? \times 2 = 1610 \Rightarrow ? = 805 \).
Step 4: Check
\( 805 \times 2 - 10 = 1600 \) ✓. The required number is 805.""", trick=r"Rule ×2 − 10 → \( (1600 + 10) \div 2 = 805 \).")
S[16] = dict(raw=r"""Step 1: Decode SOAK → TSWF
S (19) + 1 = T (20); O (15) + 4 = S (19); A (1) − 4 = −3 → 23 = W; K (11) − 5 = F (6).
Step 2: Confirm with PLAY → QPWT
P + 1 = Q; L (12) + 4 = P (16); A − 4 = W; Y (25) − 5 = T (20) ✓. The rule is +1, +4, −4, −5.
Step 3: Apply it to RACY
R (18) + 1 = S; A (1) + 4 = E; C (3) − 4 = −1 → 25 = Y; Y (25) − 5 = T.
Step 4: Answer
RACY is coded as SEYT.""", trick=r"Shifts +1, +4, −4, −5 → R→S, A→E, C→Y, Y→T → SEYT.")
S[17] = dict(raw=r"""Step 1: Numbers
\( 11.25 \times 1.5 = 16.875 \) and \( 16.875 \times 1.5 = 25.3125 \), so each number is 1.5 times the one before. Missing number = \( 5 \times 1.5 = 7.5 \); check \( 7.5 \times 1.5 = 11.25 \) ✓.
Step 2: First letters
E (5) → A (1) → W (23): −4 each time. From M (13): 13 − 4 = 9 = I, and I − 4 = E ✓.
Step 3: Second and third letters
Second letters S (19) → O (15) → K (11): −4 each. From A (1): 1 − 4 = −3 → 23 = W, and W − 4 = S ✓. Third letters F (6) → B (2) → X (24): −4 each. From N (14): 14 − 4 = 10 = J, and J − 4 = F ✓.
Step 4: Answer
The missing term is IWJ7.5.""", trick=r"Every letter −4, number ×1.5 → MAN5 → IWJ7.5.")
S[18] = dict(raw=r"""Step 1: First letters
I (9) → O (15) → U (21) → A (27 − 26 = 1): +6 each time. Next: A + 6 = G (7).
Step 2: Second letters
C (3) → I (9) → O (15) → U (21): +6 each time. Next: 21 + 6 = 27 − 26 = 1 = A.
Step 3: Third letters
E (5) → K (11) → Q (17) → W (23): +6 each time. Next: 23 + 6 = 29 − 26 = 3 = C.
Step 4: Numbers and answer
137, 274, 411, 548 rise by 137 each time, so the next number is \( 548 + 137 = 685 \). The missing term is GAC685.""", trick=r"Each letter +6, number +137 → AUW548 → GAC685.")
S[19] = dict(raw=r"""Step 1: Note where the arrow is
Figure 1: at the top of the circle (12 o'clock). Figure 2: at the upper left. Figure 3: at the lower left. Figure 4: at the right (3 o'clock).
Step 2: Find the movement
Top → upper left is 45° anticlockwise; upper left → lower left is 90°; lower left → right (through the bottom) is 135°. The turn grows by 45° each time, so the next turn is 180° anticlockwise.
Step 3: Find the direction of the arrow head
It points outward (figure 1), inward (figure 2), outward (figure 3), inward (figure 4) — so in the next figure it points outward.
Step 4: Match the option
180° from the right brings the arrow to the left of the circle, pointing outward, i.e. to the left. Only figure 1 shows this; figure 3 is at the left but points inward.""", trick=r"Arrow shifts 45°, 90°, 135°, 180° anticlockwise and flips out/in → left side, pointing left.")
S[20] = dict(raw=r"""Step 1: Count the symbols in each figure
Figure 1 has 2 triangles, figure 2 has 3 squares, figure 3 has 4 circles and figure 4 has 5 @ signs.
Step 2: State the rule
The number of symbols rises by one each time (2, 3, 4, 5) and the symbol changes every time.
Step 3: Find the next figure
The next figure must have \( 5 + 1 = 6 \) symbols of a new kind.
Step 4: Match the option
The option figures have 6, 7, 5 and 8 crosses in that order. Only figure 1 has exactly 6 crosses.""", trick=r"Count 2, 3, 4, 5 → next 6 symbols → the figure with 6 crosses.")
