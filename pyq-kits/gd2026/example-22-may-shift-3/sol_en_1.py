S = {}
S[1] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: M, N, P, S, W, B, H, ?. Second letters: Q, K, E, Y, S, M, G, ?.
Step 2: Rule for the first letters
M (13) → N (14) is +1, N → P +2, P → S +3, S → W +4, W (23) → B (23 + 5 − 26 = 2) +5, B → H (8) +6. The next gap is +7: H + 7 = O (15).
Step 3: Rule for the second letters
Q (17) → K (11) → E (5) → Y (5 − 6 + 26 = 25) → S → M → G: −6 each time. So the next letter is G (7) − 6 = A (1).
Step 4: Answer
The missing term is OA. OZ has the wrong second letter, and LD and PA have the wrong first letter.""", trick=r"First letters +1, +2, +3 … (+7 next); second letters −6 → OA.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: W, Y, ?, D, G, I, L, N. Second letters: O, M, ?, F, A, U, N, F.
Step 2: Rule for the first letters
W (23) → Y (25) is +2, D → G +3, G → I +2, I → L +3, L → N +2. So the gaps go +2, +3 alternately: Y + 3 = B (25 + 3 − 26 = 2), and B + 2 = D ✓.
Step 3: Rule for the second letters
O (15) → M (13) is −2; F (6) → A (1) is −5, A → U (1 − 6 + 26 = 21) is −6, U → N (14) is −7, N → F (6) is −8. The gaps are −2, −3, −4, −5, −6, −7, −8, so the missing letter is M − 3 = J (10), and J − 4 = F ✓.
Step 4: Answer
The missing term is BJ. YJ and AK have the wrong first letter, and BH has the wrong second letter.""", trick=r"First letters +2, +3 alternately; second letters −2, −3, −4 … → BJ.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: E, ?, L, O, S, V, Z, C. Second letters: R, ?, K, F, Z, S, K, B.
Step 2: Rule for the first letters
L (12) → O (15) +3, O → S +4, S → V +3, V → Z +4, Z → C (26 + 3 − 26 = 3) +3. So the gaps go +3, +4 alternately: E (5) + 3 = H (8), and H + 4 = L ✓.
Step 3: Rule for the second letters
K (11) → F (6) is −5, F → Z (6 − 6 + 26 = 26) is −6, Z → S is −7, S → K is −8, K → B is −9. Working back, R → ? is −3 and ? → K is −4: R (18) − 3 = O (15), and O − 4 = K ✓.
Step 4: Answer
The missing term is HO. GM and IO have the wrong first letter, and HL has the wrong second letter.""", trick=r"First letters +3, +4 alternately; second letters −3, −4, −5 … → HO.")
S[4] = dict(raw=r"""Step 1: Find the rule in the first set (LX, OC, RH)
First letters: L (12) → O (15) → R (18) is +3 each time. Second letters: X (24) → C (24 + 5 − 26 = 3) → H (8) is +5 each time.
Step 2: Check the second set (FB, IG, LL)
F → I → L is +3; B (2) → G (7) → L (12) is +5 ✓.
Step 3: Test the options
(OI, RN, US): O → R → U is +3; I (9) → N (14) → S (19) is +5 ✓. (FX, LA, MF): F → L is +6 ✗. (TP, ZS, AX): T → Z is +6 ✗. (BD, BG, IL): B → B is 0 ✗.
Step 4: Answer
Only (OI, RN, US) follows +3 for the first letters and +5 for the second letters.""", trick=r"First letters +3, second letters +5 → (OI, RN, US).")
S[5] = dict(raw=r"""Step 1: Count the days from 7 May to 7 October 2008
7 May → 7 June: 31 days (May has 31); → 7 July: 30 (June); → 7 August: 31 (July); → 7 September: 31 (August); → 7 October: 30 (September).
Step 2: Add them
31 + 30 + 31 + 31 + 30 = 153 days.
Step 3: Find the odd days
153 = 7 × 21 + 6, so there are 6 odd days.
Step 4: Move forward from Wednesday
Wednesday + 6 days = Tuesday. So 7 October 2008 was a Tuesday.""", trick=r"Odd days = 153 mod 7 = 6 → Wednesday + 6 = Tuesday.")
S[6] = dict(raw=r"""Step 1: Compare the first pair of figures
The first figure has 4 solid triangles pointing down at the top and 3 triangles pointing up at the bottom.
Step 2: Find the change
The second figure has 3 triangles at the top and 2 at the bottom — one mark fewer in each row; the kind and direction of the marks stay the same.
Step 3: Apply the change to the third figure
The third figure has 4 "T" marks at the top and 2 upside-down "T" marks at the bottom. One fewer in each row gives 3 "T" marks at the top and 1 upside-down "T" at the bottom.
Step 4: Pick the figure
The answer is the figure with three T's at the top and a single upside-down T at the bottom. The others keep 4 or 2 marks in a row or turn the top marks upside down.""", trick=r"Top −1, bottom −1 → TTT on top, one ⊥ below.")
S[7] = dict(raw=r"""Step 1: Note where each letter sits in the first figure
X, Y, Z run along the top; R is in the middle of the right side; N is in the bottom-right corner.
Step 2: Find the change in the second figure
Every letter moves ONE place clockwise round the border: X → top-middle, Y → top-right, Z → middle-right, R → bottom-right, N → bottom-middle. Two new symbols fill the empty left side (middle-left and bottom-left).
Step 3: Apply the same move to the third figure
Q, A, E on top, I at middle-right, U at bottom-right become: Q at top-middle, A at top-right, E at middle-right, I at bottom-right, U at bottom-middle, with new symbols at middle-left and bottom-left.
Step 4: Pick the figure
Only one figure shows Q A on top, E on the right, and U, I in the bottom row with an upright 5 and O on the left. The others have a wrong letter (F or J), a mirrored 5, or E and I in each other's places.""", trick=r"All letters move one step clockwise round the border → QA / E / U I.")
S[8] = dict(raw=r"""Step 1: Study TK400 → NW308
T (20), K (11) → N (14), W (23). N = K + 3 and W = T + 3: the two letters swap places and each moves +3. 400 − 92 = 308.
Step 2: Check with VL700 → OY608
V (22), L (12) → O (15), Y (25): O = L + 3, Y = V + 3 ✓. 700 − 92 = 608 ✓.
Step 3: Apply the rule to LG500
Swap the letters: G, L. Add 3: G (7) + 3 = J (10), L (12) + 3 = O (15). Number: 500 − 92 = 408.
Step 4: Answer
LG500 → JO408. OK408 does not swap the letters, OJ418 and JP410 get the number or a letter wrong.""", trick=r"Swap the two letters, +3 each, number −92 → JO408.")
S[9] = dict(raw=r"""Step 1: Study WDK120 → UBI360
W → U, D → B, K → I: each letter moves −2. 120 + 240 = 360.
Step 2: Check with ZXR500 → XVP740
Z → X, X → V, R → P: −2 each ✓. 500 + 240 = 740 ✓.
Step 3: Apply the rule to RFK180
R − 2 = P, F − 2 = D, K − 2 = I → PDI. Number: 180 + 240 = 420.
Step 4: Answer
RFK180 → PDI420. DIP420 and IDP400 jumble the letters, PID380 has the wrong order and number.""", trick=r"Each letter −2, number +240 → PDI420.")
S[10] = dict(raw=r"""Step 1: Read the relation carefully
The first number is related to the second as the missing number (fifth) is related to the sixth.
Step 2: Find the rule from the first pair
9332 − 9285 = 47, so the second number = first number + 47.
Step 3: Check with the second pair
8622 + 47 = 8669 ✓.
Step 4: Find the missing number
? + 47 = 9333 → ? = 9333 − 47 = 9286.""", trick=r"Second = first + 47 → ? = 9333 − 47 = 9286.")
S[11] = dict(raw=r"""Step 1: Find the rule from the first pair
131 → −190: −190 − 131 = −321, so the second number = first number − 321.
Step 2: Check with the third pair
208 − 321 = −113 ✓.
Step 3: Apply the rule to 353
353 − 321 = 32.
Step 4: Answer
The missing number is 32.""", trick=r"Subtract 321 → 353 − 321 = 32.")
S[12] = dict(raw=r"""Step 1: Compare UPPER with XUMAM
U (21) → X (24) +3; P (16) → U (21) +5; P (16) → M (13) −3; E (5) → A (1) −4; R (18) → M (13) −5.
Step 2: Confirm with XENIA → AJKEV
X (24) → A (24 + 3 − 26 = 1) +3; E → J +5; N → K −3; I → E −4; A (1) → V (1 − 5 + 26 = 22) −5 ✓.
Step 3: Apply +3, +5, −3, −4, −5 to SCARF
S (19) + 3 = V; C (3) + 5 = H; A (1) − 3 = X (1 − 3 + 26 = 24); R (18) − 4 = N; F (6) − 5 = A.
Step 4: Answer
SCARF is coded as VHXNA.""", trick=r"Position-wise shifts +3, +5, −3, −4, −5 → VHXNA.")
S[13] = dict(raw=r"""Step 1: First letters
R (18) → O (15) → L (12) → I (9): −3 each time, so the next is I − 3 = F (6).
Step 2: Second letters
B (2) → Y (2 − 3 + 26 = 25) → V → S: −3 each time, so the next is S (19) − 3 = P (16).
Step 3: Numbers
30 → 190 → 350 → 510: +160 each time, so the next is 510 + 160 = 670.
Step 4: Answer
The missing term is FP670.""", trick=r"Both letters −3, number +160 → FP670.")
S[14] = dict(raw=r"""Step 1: Check the letters
First letters R, S, T, U, V (+1); second letters X, W, V, U, T (−1); third letters L, M, N, O, P (+1). All letter parts are correct.
Step 2: Find the number rule
20 → 30 → 45 → 67.5: each number is 1.5 times the one before (20 × 1.5 = 30, 30 × 1.5 = 45, 45 × 1.5 = 67.5).
Step 3: Check the last number
67.5 × 1.5 = 101.25, but the series shows 110.25.
Step 4: Answer
The wrong term is VTP110.25 (it should be VTP101.25).""", trick=r"Numbers ×1.5: 67.5 × 1.5 = 101.25, not 110.25.")
S[15] = dict(raw=r"""Step 1: Use the clock-angle formula
Angle between the hands = |30H − 5.5M|, where H = 1 and M = 50.
Step 2: Calculate
|30 × 1 − 5.5 × 50| = |30 − 275| = 245°.
Step 3: Smaller and reflex angle
245° is more than 180°, so the smaller angle is 360° − 245° = 115° and the reflex angle is 245°.
Step 4: Answer
The question asks for the reflex angle, which is 245°. (115°, the smaller angle, is not among the options.)""", trick=r"|30H − 5.5M| = |30 − 275| = 245° → reflex angle 245°, smaller angle 115°.")
S[16] = dict(raw=r"""Step 1: Condition for opposite hands
The hands are opposite when the angle between them is 180°.
Step 2: Write the equation
At 1 o'clock the hour hand is 30° ahead. The minute hand gains 5.5° per minute, so it must gain 30° + 180° = 210°.
Step 3: Solve
Minutes = 210 ÷ 5.5 = 420/11 = 38 2/11 ≈ 38.2 minutes.
Step 4: Answer
The hands are opposite at about 1:38 AM.""", trick=r"(30 + 180) ÷ 5.5 = 38 2/11 min → 1:38.")
S[17] = dict(raw=r"""Step 1: Note the three symbols
Each figure has an eight-spoke star carrying a hollow circle, a filled dot and an arrow head at the ends of three spokes.
Step 2: Track the movement
Figure 1: circle at top, arrow at right, dot at bottom. Figure 2: circle top-right, arrow bottom-right, dot bottom-left. Figure 3: circle right, arrow bottom, dot left. Figure 4: circle bottom-right, arrow bottom-left, dot top-left. Each symbol moves 45° (one spoke) clockwise every time.
Step 3: Predict the fifth figure
One more step clockwise: circle at the bottom, arrow at the left, dot at the top.
Step 4: Pick the figure
Only one figure has the dot at the top, the arrow pointing left and the circle at the bottom.""", trick=r"All three symbols rotate 45° clockwise each step.")
S[18] = dict(raw=r"""Step 1: Count the zigzag lines
Figure 1 has 1 zigzag, figure 2 has 2, figure 3 has 3, figure 4 has 4 — so figure 5 must have 5.
Step 2: Note the direction
The zigzags are vertical in figures 1 and 3 and horizontal in figures 2 and 4, so figure 5 has vertical zigzags.
Step 3: Note the length pattern
In figures 3 and 4 the lines form a staircase — each new line is longer than the one before. So figure 5 has 5 vertical lines of increasing length.
Step 4: Pick the figure
Only one figure has five vertical zigzags in a staircase; the others have four lines or five lines of equal length.""", trick=r"Lines 1, 2, 3, 4 → 5; vertical and horizontal alternate.")
S[19] = dict(raw=r"""Step 1: Identify the three lines
Each figure has three horizontal lines: an arrow pointing left, an arrow pointing right and a line ending in a small hook (half circle).
Step 2: Track the hook
Figure 1: hook on the bottom line at the left; figure 2: top line at the right; figure 3: middle line at the left; figure 4: bottom line at the right. The hook moves bottom → top → middle → bottom → …, and its side alternates left, right.
Step 3: Predict the fifth figure
The hook must be on the TOP line, at the LEFT end, with the two arrows on the lines below.
Step 4: Pick the figure
Only one figure has the hook on the top line at the left; in every other figure the hook is on the middle or bottom line.""", trick=r"Hook: bottom → top → middle → bottom → top; side L, R, L, R → L.")
S[20] = dict(raw=r"""Step 1: Find the present ages
Ratio \( 7 : 8 \) with sum 75: one part \( = \dfrac{75}{15} = 5 \). Ages are \( 7 \times 5 = 35 \) and \( 8 \times 5 = 40 \) years.
Step 2: Go back 10 years
\( 35 - 10 = 25 \) and \( 40 - 10 = 30 \).
Step 3: Form the ratio
\( 25 : 30 \).
Step 4: Simplify
Divide by 5: \( 5 : 6 \).""", trick=r"Parts of 5 → 35, 40 → 10 years ago 25, 30 → \( 5 : 6 \).")
