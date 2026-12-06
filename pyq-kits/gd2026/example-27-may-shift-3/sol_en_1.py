S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
−194 → −187 → −180 → −173 → −166 is +7 every time; −166 → −160 is +6; −160 → −152 is +8; −152 → −145 is +7.
Step 2: Fix the rule
Most gaps are +7, so the series goes up by 7 each time. The +6 and +8 around −160 show that −160 is the odd term.
Step 3: Find the correct term
\( -166 + 7 = -159 \). The sixth term should be −159, not −160.
Step 4: Check
−194, −187, −180, −173, −166, −159, −152, −145: every difference is +7 ✓. The wrong term is −160.""", trick=r"All gaps +7 except around −160 (+6, +8) → −160 is wrong (should be −159).")
S[2] = dict(raw=r"""Step 1: Test the first two steps
\( -69 \times 2 - 1 = -139 \) ✓ and \( -139 \times 3 - 1 = -418 \) ✓.
Step 2: Confirm the alternating rule
\( -418 \times 2 - 1 = -837 \) ✓. The multipliers alternate ×2, ×3, ×2, … and 1 is subtracted each time.
Step 3: Find the missing term
Next multiplier is 3: \( -837 \times 3 - 1 = -2511 - 1 = -2512 \).
Step 4: Check with the next terms
\( -2512 \times 2 - 1 = -5025 \) ✓, \( -5025 \times 3 - 1 = -15076 \) ✓, \( -15076 \times 2 - 1 = -30153 \) ✓. The missing term is −2512.""", trick=r"×2 − 1, ×3 − 1 in turn → −837 × 3 − 1 = −2512.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
?, M = 13, T = 20, Z = 26, G = 7, M = 13, T = 20, Z = 26
Step 2: Find the gaps
M → T is +7, T → Z is +6, Z → G is +7 (26 + 7 = 33, and 33 − 26 = 7), G → M is +6, M → T is +7, T → Z is +6.
Step 3: Apply the rule before M
The gaps alternate +7 and +6, and the gap just before M → T (+7) must be +6. So the first letter = 13 − 6 = 7 = G.
Step 4: Check
G, M, T, Z repeats as G, M, T, Z ✓. The missing letter is G.""", trick=r"Gaps +6, +7 in turn → the block G M T Z repeats → first term G.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: E, I, M, Q, ?, Y, C, G. Second letters: N, S, X, C, ?, M, R, W.
Step 2: Rule for the first letters
E (5) → I (9) → M (13) → Q (17): +4 each time. So the missing first letter is Q + 4 = U (21); then U + 4 = Y ✓.
Step 3: Rule for the second letters
N (14) → S (19) → X (24) → C (29 − 26 = 3): +5 each time. So the missing second letter is C + 5 = H (8); then H + 5 = M ✓.
Step 4: Answer
The missing term is UH.""", trick=r"First letters +4, second letters +5 → Q+4 = U, C+5 = H → UH.")
S[5] = dict(raw=r"""Step 1: Find the rule in the first pair
YA → CG: Y (25) + 4 = 29 − 26 = 3 = C; A (1) + 6 = 7 = G.
Step 2: Check with the last pair
RL → VR: R (18) + 4 = V (22); L (12) + 6 = R (18) ✓. Rule: first letter +4, second letter +6.
Step 3: Work backwards for the missing cluster
The missing cluster becomes TH, so reverse the rule: T (20) − 4 = P (16); H (8) − 6 = B (2).
Step 4: Check
PB → P + 4 = T, B + 6 = H → TH ✓. The answer is PB.""", trick=r"First +4, second +6; reverse it → T − 4, H − 6 = PB.")
S[6] = dict(raw=r"""Step 1: Rule inside the first set (IY, KA, PZ)
IY: I (9) → Y (25) is +16; KA: K (11) → A (27 → 1) is +16; PZ: P (16) → Z (26) is +10, i.e. −16. Also I → K is +2.
Step 2: Confirm with the second set (PS, RU, IF)
PS: +3; RU: +3; IF: I (9) → F (6) is −3. And P → R is +2 ✓. Rule: first cluster +k, second cluster +k, third cluster −k, with the first letters of the first two clusters 2 apart.
Step 3: Test the options
(EH, GJ, TQ): E → H is +3, G → J is +3, T → Q is −3, and E → G is +2 ✓.
Step 4: Reject the others
(DG, FK, VT): +3 then +5 ✗. (CD, EC, WU): +1 then −2 ✗. (QD, SH, IT): −13 then −11 ✗. So (EH, GJ, TQ) follows the rule.""", trick=r"Pattern +k, +k, −k → EH (+3), GJ (+3), TQ (−3).")
S[7] = dict(raw=r"""Step 1: Find the day on 1 March
In a leap year February has 29 days, so 1 March is 20 days after 10 February. \( 20 \div 7 \) leaves remainder 6, and Monday + 6 days = Sunday.
Step 2: Days that occur five times
March has 31 days = 4 weeks + 3 days, so the first three days of the month (Sunday, Monday, Tuesday) occur 5 times.
Step 3: Count Mondays and Thursdays
Mondays: 2, 9, 16, 23, 30 → 5. Thursdays: 5, 12, 19, 26 → 4.
Step 4: Add
\( 5 + 4 = 9 \). There are 9 Thursdays and Mondays in all.""", trick=r"1 March = Sunday → Sun, Mon, Tue ×5 → Mondays 5 + Thursdays 4 = 9.")
S[8] = dict(raw=r"""Step 1: Place L, N and A
A is fourth to the right of L in a row of 5, so L is at seat 1 and A at seat 5. N is second to the right of L → seat 3: L _ N _ A.
Step 2: Place P
P is not an immediate neighbour of L, so P cannot sit at seat 2. P takes seat 4: L _ N P A.
Step 3: Place M
M takes the remaining seat 2: L M N P A.
Step 4: Count
To the right of P (seat 4) there is only A, so 1 boy sits to the right of P.""", trick=r"L M N P A → only A is right of P → 1.")
S[9] = dict(raw=r"""Step 1: Direction rule
They face away from the centre, so "to the right" means clockwise and "to the left" means anticlockwise. Number the seats 0–6 clockwise with G3 at 0.
Step 2: Fix G6, G1 and G7
G6 is second to the left of G3 → seat \( 0 - 2 = 5 \). G1 is third to the right of G3 → seat 3. G7 is third to the right of G6 → seat \( 5 + 3 = 8 \), i.e. seat 1.
Step 3: Fill G4, G2, G5 (seats 2, 4, 6)
G4 is not next to G6 (seat 5), so G4 is not at 4 or 6 → G4 at 2. G2 is not next to G1 (seat 3), so G2 is not at 2 or 4 → G2 at 6. G5 at 4.
Step 4: Answer
Second to the left of G5 (seat 4) is seat \( 4 - 2 = 2 \), which is G4.""", trick=r"Facing outward: right = clockwise. Order clockwise: G3, G7, G4, G1, G5, G6, G2 → 2nd left of G5 = G4.")
S[10] = dict(raw=r"""Step 1: Look at the first pair
The first figure is a heptagon (7 sides) and the second is a hexagon (6 sides).
Step 2: Find the rule
The number of sides falls by one: \( 7 - 1 = 6 \).
Step 3: Apply it to the second pair
The third figure is a square standing on a corner (4 sides), so the answer must have \( 4 - 1 = 3 \) sides.
Step 4: Choose
Only the triangle has 3 sides; the pentagon has 5, the circle none and the square 4. The answer is the triangle (figure 4).""", trick=r"Sides −1: 7 → 6, so 4 → 3 = triangle.")
S[11] = dict(raw=r"""Step 1: Compare the first pair
In the first figure B is at the top, N on the left, E on the right and V at the bottom. In the second figure N is at the top, B on the right, E at the bottom and V on the left, and each letter is turned on its side.
Step 2: Find the rule
Top → right, left → top, right → bottom, bottom → left: the whole figure is rotated 90° clockwise (the letters turn with it).
Step 3: Apply it to 2, 7, 5, 6
2 (top) goes to the right, 7 (left) to the top, 5 (right) to the bottom and 6 (bottom) to the left, each digit turned 90° clockwise.
Step 4: Choose
The figure with 7 at the top, 2 on the right, 6 on the left and 5 at the bottom is figure 4.""", trick=r"Rotate the whole box 90° clockwise → 7 top, 2 right, 5 bottom, 6 left.")
S[12] = dict(raw=r"""Step 1: Rule in the first pair
CLR22 → GPW44: C (3) + 4 = G, L (12) + 4 = P, R (18) + 5 = W; \( 22 \times 2 = 44 \).
Step 2: Check with the last pair
ADJ55 → EHO110: A + 4 = E, D + 4 = H, J (10) + 5 = O (15); \( 55 \times 2 = 110 \) ✓.
Step 3: Apply to TKU33
T (20) + 4 = X, K (11) + 4 = O, U (21) + 5 = Z; \( 33 \times 2 = 66 \).
Step 4: Answer
The missing cluster is XOZ66.""", trick=r"Letters +4, +4, +5; number ×2 → XOZ66.")
S[13] = dict(raw=r"""Step 1: Compare letter by letter
All five words begin with "Rece". The fifth letters are i (Receipt), p (Receptacle, Reception) and s (Recession, Recess).
Step 2: Order by the fifth letter
i comes before p and s, so Receipt (1) is first.
Step 3: Break the ties
Receptacle vs Reception: "recept-a" comes before "recept-i" → 2 then 4. Recess vs Recession: "Recess" is the shorter word with the same start, so it comes first → 5 then 3.
Step 4: Answer
Receipt, Receptacle, Reception, Recess, Recession → 1, 2, 4, 5, 3 = 12453.""", trick=r"Rece-i < Rece-p < Rece-s; Recess before Recession → 12453.")
S[14] = dict(raw=r"""Step 1: First pair
\( 2794 - 2739 = 55 \).
Step 2: Second pair
\( 102 - 47 = 55 \) ✓. Rule: subtract 55.
Step 3: Apply to 7618
\( 7618 - 55 = 7563 \).
Step 4: Answer
The missing number is 7563.""", trick=r"Subtract 55 → 7618 − 55 = 7563.")
S[15] = dict(raw=r"""Step 1: Look for squares
121 = \( 11^{2} \) and 169 = \( 13^{2} \).
Step 2: Link them to the first numbers
\( 13 - 2 = 11 \) and \( 15 - 2 = 13 \). Rule: \( (n - 2)^{2} \).
Step 3: Apply to 19
\( (19 - 2)^{2} = 17^{2} = 289 \).
Step 4: Answer
The missing number is 289.""", trick=r"\( (n - 2)^{2} \): 19 → \( 17^{2} = 289 \).")
S[16] = dict(raw=r"""Step 1: Add the letter positions of PAID
P = 16, A = 1, I = 9, D = 4 → sum 30; code 28 = \( 30 - 2 \).
Step 2: Check with DEAR
D = 4, E = 5, A = 1, R = 18 → sum 28; code 26 = \( 28 - 2 \) ✓. Rule: sum of positions − 2.
Step 3: Apply to PEAR
P = 16, E = 5, A = 1, R = 18 → sum 40.
Step 4: Code
\( 40 - 2 = 38 \). PEAR is coded as 38.""", trick=r"Sum of positions − 2 → 16 + 5 + 1 + 18 − 2 = 38.")
S[17] = dict(raw=r"""Step 1: Numbers
1800, 1586, 1372, 1158, 944, 730: −214 each time, so every number fits.
Step 2: First letters
G, J, M, ?, S, V: +3 each → the fourth term should start with P, but it starts with O.
Step 3: Second and third letters
Second letters H, M, R, ?, B, G: +5 → W. Third letters I, A, S, ?, C, U: −8 each → K. So the fourth term should be PWK1158.
Step 4: Answer
OPD1158 breaks all three letter patterns, so it is the wrong term.""", trick=r"Letters +3, +5, −8; numbers −214 → 4th term should be PWK1158, not OPD1158.")
S[18] = dict(raw=r"""Step 1: First letters
W, Y, A, ?, E: +2 each (Y + 2 = 27 − 26 = A) → C.
Step 2: Second letters
C, E, G, ?, K: +2 each → I.
Step 3: Third letters and numbers
D, B, Z, ?, V: −2 each → X. Numbers 100, 204, 308, ?, 516: +104 each → 412.
Step 4: Answer
The missing term is CIX412 (check: C + 2 = E, I + 2 = K, X − 2 = V, 412 + 104 = 516 ✓).""", trick=r"+2, +2, −2 on letters; +104 on numbers → CIX412.")
S[19] = dict(raw=r"""Step 1: Count the squares
The chain has 1, 2, 3, 4 small squares in figures 1–4, so figure 5 must have 5 squares.
Step 2: Colour of the new square
The square added in figure 2 is black, in figure 3 white, in figure 4 black. So the square added in figure 5 must be white.
Step 3: Direction of growth
The chain grows up, then right along the top; after three squares on the top row, the next square hangs down from the right end.
Step 4: Choose
Figure 4 has five white squares with the new one hanging down at the right — it matches. Figure 1 has only four squares, figure 2 adds a black square, and figure 3 ends in a line without a square.""", trick=r"One more square each time, new square black/white in turn → 5th = five squares, new one white.")
S[20] = dict(raw=r"""Step 1: Follow the letters round the frame
From AVX/ZOL to EAV/OLX: the top row moves one box right, the top-right letter X drops to the bottom-right box, the bottom row moves one box left, Z leaves and a new letter E enters at the top-left.
Step 2: Check the rule
EAV/OLX → CEA/LXV: V drops down, O leaves, C enters ✓. CEA/LXV → ZCE/XVA: A drops down, L leaves, Z enters ✓.
Step 3: Apply it to ZCE/XVA
Top row: new letter, Z, C. E drops to the bottom-right. Bottom row: V, A, E (X leaves).
Step 4: Choose
Figure 3 shows B Z C over V A E — it fits. Figure 1 (B A C / V Z E), figure 2 (Z B C / V A E) and figure 4 (B Z E / V A C) break the order.""", trick=r"Letters move clockwise round the six boxes; one drops out, one new enters → ? Z C / V A E.")
