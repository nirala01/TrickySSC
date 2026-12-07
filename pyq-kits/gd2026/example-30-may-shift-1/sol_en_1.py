S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
200 → 197 is −3; 191 → 188 → 185 → 182 → 179 is −3 each time.
Step 2: Fix the rule
The series falls by 3 at every step.
Step 3: Find the missing term
\( 197 - 3 = 194 \).
Step 4: Check
\( 194 - 3 = 191 \) ✓. The series 200, 197, 194, 191, 188, 185, 182, 179 has a constant difference of −3. The missing term is 194.""", trick=r"Constant −3 → 197 − 3 = 194.")
S[2] = dict(raw=r"""Step 1: Test the known terms
\( -8 \times 4 + 1 = -31 \); \( -31 \times 3 + 1 = -92 \); \( -92 \times 4 + 1 = -367 \); \( -367 \times 3 + 1 = -1100 \).
Step 2: Fix the rule
The multiplier alternates ×4 and ×3, and 1 is added each time: \( -1100 \times 4 + 1 = -4399 \), \( -4399 \times 3 + 1 = -13196 \) ✓.
Step 3: Find the first term
The step before ×4 (−8 → −31) must be ×3 + 1. So \( x \times 3 + 1 = -8 \Rightarrow 3x = -9 \Rightarrow x = -3 \).
Step 4: Check
\( -3 \times 3 + 1 = -9 + 1 = -8 \) ✓. The missing term is −3.""", trick=r"×3 + 1 and ×4 + 1 alternately; reverse the first step: \( (-8 - 1) \div 3 = -3 \).")
S[3] = dict(raw=r"""Step 1: Write the letter positions
H = 8, ?, D = 4, B = 2, Z = 26, X = 24, V = 22, T = 20.
Step 2: Find the rule
D → B is −2; B → Z is −2 (2 − 2 = 0 → 26 = Z); Z → X → V → T is −2 each time.
Step 3: Find the missing letter
\( 8 - 2 = 6 \) = F.
Step 4: Check
F − 2 = 4 = D ✓. The series H, F, D, B, Z, X, V, T moves back two letters each time. The missing letter is F.""", trick=r"Every step −2 (after B comes Z) → H − 2 = F.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: S, V, Y, B, ?, H, K, N. Second letters: X, D, J, P, ?, B, H, N.
Step 2: Rule for the first letters
S (19) → V (22) → Y (25) → B (28 − 26 = 2) → ? → H (8): +3 each time. So the first letter is B + 3 = E (5).
Step 3: Rule for the second letters
X (24) → D (30 − 26 = 4) → J (10) → P (16) → ? → B (2): +6 each time. So the second letter is P + 6 = V (22).
Step 4: Check
EV → next term: E + 3 = H ✓ and V + 6 = 28 − 26 = 2 = B ✓, giving HB. The missing term is EV.""", trick=r"First letters +3, second letters +6 → B + 3 = E, P + 6 = V → EV.")
S[5] = dict(raw=r"""Step 1: Study LT → OG
L (12) + 3 = O (15). T (20) and G (7) are opposite letters: \( 20 + 7 = 27 \).
Step 2: Check with ON → RM
O (15) + 3 = R (18). N (14) and M (13) are opposite letters: \( 14 + 13 = 27 \) ✓. So the rule is: first letter +3, second letter → its opposite letter.
Step 3: Work back from MA
First letter of ? = M (13) − 3 = J (10). Second letter of ? = the letter opposite to A: \( 27 - 1 = 26 \) = Z.
Step 4: Check
JZ → J + 3 = M ✓, Z (26) and A (1) are opposites (26 + 1 = 27) ✓. The missing cluster is JZ.""", trick=r"First letter +3, second letter opposite (sum 27) → M − 3 = J, opposite of A = Z → JZ.")
S[6] = dict(raw=r"""Step 1: First set (VR, XW, ZB)
First letters V (22) → X (24) → Z (26): +2 each. Second letters R (18) → W (23) → B (28 − 26 = 2): +5 each.
Step 2: Second set (BW, DB, FG)
First letters B (2) → D (4) → F (6): +2 each. Second letters W (23) → B (2) → G (7): +5 each ✓.
Step 3: Test the wrong options
(CS, ER, JZ): S → R is −1 ✗. (UV, WW, BC): W → B is +5 but V → W is +1 ✗. (JX, LW, QE): L → Q is +5 ✗.
Step 4: Confirm the answer
(UL, WQ, YV): U (21) → W (23) → Y (25) is +2 each; L (12) → Q (17) → V (22) is +5 each ✓. So (UL, WQ, YV) follows the same rule.""", trick=r"First letters +2, second letters +5 → only (UL, WQ, YV) fits.")
S[7] = dict(raw=r"""Step 1: Days left in July 2022
From 8 July to 31 July, both inclusive: \( 31 - 8 + 1 = 24 \) days.
Step 2: Full months August 2022 to January 2023
August 31 + September 30 + October 31 + November 30 + December 31 + January 31 = 184 days.
Step 3: February and March 2023
2023 is not a leap year, so February has 28 days; 1 to 5 March gives 5 days.
Step 4: Add
\( 24 + 184 + 28 + 5 = 241 \) days.""", trick=r"24 (July) + 184 (Aug–Jan) + 28 (Feb) + 5 (Mar) = 241.")
S[8] = dict(raw=r"""Step 1: Write the clues as inequalities
D has the minimum runs. B and C are both more than F but less than E: F < B, C < E.
Step 2: Place D
D is lowest, so D < F.
Step 3: Build the order
E > (B and C) > F > D. B and C can be in either order between E and F, but both lie between them.
Step 4: Count
Players with runs less than E but more than F: B and C — 2 players.""", trick=r"E > B, C > F > D → only B and C lie between E and F → 2.")
S[9] = dict(raw=r"""Step 1: Fix A, F and E
All face the centre, so a person's right is the anticlockwise side and left is the clockwise side. F is A's neighbour but not on A's immediate left, so F is on A's immediate right. E is the other neighbour of A, and E is also next to D. Going clockwise: F, A, E, D.
Step 2: Seats left for B, C and G
Three seats remain between D and F (going clockwise from D): seat 1 next to D, seat 2 in the middle, seat 3 next to F.
Step 3: Place G
G is not next to F, so G is not in seat 3. If G were in seat 2, both its neighbours would be B and C — but G is not next to C. So G is in seat 1 (next to D), B in seat 2 and C in seat 3 (next to F).
Step 4: Check the statements
Clockwise order: A, E, D, G, B, C, F. I: A's neighbours are F and E, so A and B are not neighbours ✗. II: going to B's right (anticlockwise) we meet G, then D — D is second to the right of B ✓. Only statement II is correct.""", trick=r"F on A's right, then E, D clockwise; G next to D, then B, C → A E D G B C F → only II.")
S[10] = dict(raw=r"""Step 1: Study the first pair
The first figure is an unshaded triangle (3 sides); the second is a shaded square (4 sides).
Step 2: State the rule
The second figure has one more side than the first, and it is shaded.
Step 3: Apply it to the third figure
The third figure is an unshaded pentagon (5 sides), so the missing figure must be a shaded figure with 6 sides — a shaded hexagon.
Step 4: Match the option
Figure 1 is a shaded pentagon, figure 2 an unshaded hexagon and figure 4 an unshaded pentagon. Only figure 3 is a shaded hexagon.""", trick=r"Sides +1 and shade it: triangle → shaded square, so pentagon → shaded hexagon.")
S[11] = dict(raw=r"""Step 1: Study the first pair
First figure: PT on top, A over B on the left, S over F on the right, KC at the bottom. Second figure: TP on top, B over A, F over S, CK at the bottom.
Step 2: State the rule
Each pair of letters is reversed in its own place: PT → TP, A/B → B/A, S/F → F/S, KC → CK.
Step 3: Apply it to the third figure
LD on top, M over N on the left, P over Q on the right, AS at the bottom → DL on top, N over M, Q over P, SA at the bottom.
Step 4: Match the option
Figure 1 shows DL, N over M, Q over P and SA ✓. Figure 2 has LD on top, figure 3 keeps M over N and AS, and figure 4 keeps P over Q. Only figure 1 fits.""", trick=r"Reverse every letter pair in place → DL / N over M / Q over P / SA.")
S[12] = dict(raw=r"""Step 1: First pair DJP64 → GFU4
D (4) + 3 = G (7); J (10) − 4 = F (6); P (16) + 5 = U (21); \( 64 = 4^3 \), so 64 → 4 (cube root).
Step 2: Check with ASU125 → DOZ5
A (1) + 3 = D (4); S (19) − 4 = O (15); U (21) + 5 = Z (26); \( 125 = 5^3 \) → 5 ✓.
Step 3: Apply to BKL216
B (2) + 3 = E (5); K (11) − 4 = G (7); L (12) + 5 = Q (17); \( 216 = 6^3 \) → 6.
Step 4: Answer
The cluster is EGQ6. The other options either jumble the letters (QGE6, EQG16) or use 16 instead of the cube root 6.""", trick=r"Letters +3, −4, +5; number → cube root → EGQ6.")
S[13] = dict(raw=r"""Step 1: Common start
All five words begin with "Disc". Compare the fifth letter: Discl- (Disclose, Disclaim) and Disco- (Discolour, Discomfit, Discomfort). l comes before o, so the two "Discl" words come first.
Step 2: Disclaim and Disclose
Discla- comes before Disclo- (a before o): Disclaim (2), then Disclose (1).
Step 3: Discolour and the "Discom" words
Discol- comes before Discom- (l before m): Discolour (3) next.
Step 4: Discomfit and Discomfort
Discomfi- comes before Discomfo- (i before o): Discomfit (4), then Discomfort (5). Order: 2, 1, 3, 4, 5 → 21345.""", trick=r"Discla < Disclo < Discol < Discomfi < Discomfo → 21345.")
S[14] = dict(raw=r"""Step 1: First pair
\( 2564 - 2511 = 53 \).
Step 2: Second pair
\( 72 - 19 = 53 \) ✓. The rule is: second number = first number − 53.
Step 3: Apply to the fifth number
\( 8941 - 53 = 8888 \).
Step 4: Check
\( 8888 + 53 = 8941 \) ✓. The answer is 8888.""", trick=r"Subtract 53 every time → 8941 − 53 = 8888.")
S[15] = dict(raw=r"""Step 1: Compare the first pair
\( 885 \times 3 = 2655 \), and \( 2655 - 9 = 2646 \). So first number = second × 3 − 9.
Step 2: Check with the third pair
\( 529 \times 3 = 1587 \), and \( 1587 - 9 = 1578 \) ✓.
Step 3: Apply to 330
\( 330 \times 3 - 9 = 990 - 9 = 981 \).
Step 4: Answer
The missing number is 981 (it is related to 330 just as 2646 is related to 885).""", trick=r"First = second × 3 − 9 → \( 330 \times 3 - 9 = 981 \).")
S[16] = dict(raw=r"""Step 1: Add the letter positions of TWO
T (20) + W (23) + O (15) = 58, and the code is 55 = 58 − 3.
Step 2: Check with FIVE
F (6) + I (9) + V (22) + E (5) = 42, and the code is 39 = 42 − 3 ✓. Rule: sum of letter positions − 3.
Step 3: Apply to GATE
G (7) + A (1) + T (20) + E (5) = 33.
Step 4: Code
\( 33 - 3 = 30 \). GATE is coded as 30.""", trick=r"Code = sum of letter positions − 3 → 33 − 3 = 30.")
S[17] = dict(raw=r"""Step 1: The numbers
899 → 756 → 613 → 470 → 327 → 184: −143 each time, so all the numbers are right.
Step 2: The first letters
C (3) → A (1) → Y (−1 + 26 = 25) → ? → U (21) → S (19): −2 each time, so the fourth term must start with W (23), not X.
Step 3: The second and third letters
Second letters Y → B → E → H → K → N: +3 each (H is right). Third letters E (5) → I (9) → M (13) → ? → U (21) → Y (25): +4 each, so the fourth term needs Q (17), not R.
Step 4: Answer
The correct fourth term is WHQ470, so XHR470 is the wrong term. CYE899, YEM613 and SNY184 all fit the rules.""", trick=r"Numbers −143 ✓; letters −2, +3, +4 → fourth term should be WHQ470, not XHR470.")
S[18] = dict(raw=r"""Step 1: First letters
C (3) → F (6) → I (9) → ? → O (15): +3 each, so L (12).
Step 2: Second and third letters
O → R → U → ? → A: +3 each, so X (24) (X + 3 = 27 − 26 = 1 = A ✓). M → P → S → ? → Y: +3 each, so V (22).
Step 3: The numbers
\( 15 \times 1.5 = 22.5 \), \( 22.5 \times 1.5 = 33.75 \), so the next number is \( 33.75 \times 1.5 = 50.625 \).
Step 4: Check
\( 50.625 \times 1.5 = 75.9375 \) ✓. The missing term is LXV50.625.""", trick=r"Each letter +3 → LXV; number ×1.5 → 50.625.")
S[19] = dict(raw=r"""Step 1: Follow the dot
The dot is at the top-left corner, then top-right, then bottom-right, then bottom-left — it moves one corner clockwise each time. So in the fifth figure it is back at the top-left.
Step 2: Look at the arrows
Each arrow has one full head and one half head. From figure 1 to figure 2 the top arrow turns round; from 2 to 3 the left arrow turns round; from 3 to 4 the bottom arrow turns round.
Step 3: Find the next change
The arrows change in the order top, left, bottom — so next the right arrow turns round. Its full head now points up, while the top arrow (full head left), left arrow (full head down) and bottom arrow (full head right) stay as in figure 4.
Step 4: Match the option
Figures 1 and 2 have the dot at the bottom-right. Figure 4 has the dot at the top-left but its bottom arrow points left. Only figure 3 has the dot at the top-left with the right arrow pointing up and the bottom arrow pointing right.""", trick=r"Dot moves one corner clockwise; one arrow turns each time (top, left, bottom, then right).")
S[20] = dict(raw=r"""Step 1: Note the flips
Figure 1 has the arrows pointing down with an open circle; figure 2 is upside down (arrows up, filled dot); figure 3 is back to arrows down with an open circle; figure 4 is upside down again. So figure 5 has arrows pointing down and an open circle.
Step 2: Count the small lines
Figure 1 has 1 small line, figure 2 has 2, figure 3 has 3 and figure 4 has 4 — one more line each time.
Step 3: Apply the rule
Figure 5 must show the arrows pointing down, an open circle and 5 small lines.
Step 4: Match the option
Figure 2 has a filled dot. Figures 1 and 3 have the open circle but more than 5 small lines. Only figure 4 has the open circle with exactly 5 small lines.""", trick=r"Flip down/up alternately and add one small line each time → arrows down, open circle, 5 lines.")
