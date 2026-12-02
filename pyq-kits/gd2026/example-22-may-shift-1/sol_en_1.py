S = {}
S[1] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: K, P, U, Z, E, ?, O, T. Second letters: Z, U, P, K, F, ?, V, Q.
Step 2: Rule for the first letters
K (11) → P (16) → U (21) → Z (26) → E (26 + 5 − 26 = 5) is +5 each time, so the missing first letter is E + 5 = J (10), and J + 5 = O ✓.
Step 3: Rule for the second letters
Z (26) → U (21) → P (16) → K (11) → F (6) is −5 each time, so the missing second letter is F − 5 = A (1), and A − 5 = V (1 − 5 + 26 = 22) ✓.
Step 4: Answer
The missing term is JA. JZ has the wrong second letter, and MA and HB have the wrong first letter.""", trick=r"First letters +5, second letters −5 → E + 5 = J, F − 5 = A.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: ?, Z, F, J, P, T, Z, D. Second letters: ?, M, J, F, A, U, N, F.
Step 2: Rule for the first letters
Z → F is +6, F → J is +4, J → P is +6, P → T is +4, T → Z is +6, Z → D is +4. The gaps alternate +4, +6, so the gap before Z is +4: the missing first letter is Z (26) − 4 = V (22).
Step 3: Rule for the second letters
M → J is −3, J → F is −4, F → A is −5, A → U is −6, U → N is −7, N → F is −8. The gaps grow by 1, so the gap before M is −2: the missing second letter is M (13) + 2 = O (15).
Step 4: Answer
The missing term is VO. VM has the wrong second letter, and UP and SO have the wrong first letter.""", trick=r"First letters +4, +6 alternately; second letters −2, −3, −4 … → VO.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: T, V, ?, C, H, N, U, C. Second letters: U, T, ?, O, K, F, Z, S.
Step 2: Rule for the first letters
T → V is +2, C → H is +5, H → N is +6, N → U is +7, U → C (21 + 8 − 26 = 3) is +8. The gaps grow by 1, so V + 3 = Y and Y + 4 = C (25 + 4 − 26 = 3) ✓.
Step 3: Rule for the second letters
U → T is −1, then −2, −3, −4 …: T − 2 = R, R − 3 = O ✓, O − 4 = K ✓, K − 5 = F ✓, F − 6 = Z ✓, Z − 7 = S ✓.
Step 4: Answer
The missing term is YR. YP has the wrong second letter, and ZU and XR have the wrong first letter.""", trick=r"First letters +2, +3, +4 …; second letters −1, −2, −3 … → YR.")
S[4] = dict(raw=r"""Step 1: Find the rule in the first set (WA, AF, EK)
First letters: W (23) → A (23 + 4 − 26 = 1) → E (5) is +4 each time. Second letters: A (1) → F (6) → K (11) is +5 each time.
Step 2: Confirm on the second set (DS, HX, LC)
First letters: D → H → L is +4 ✓. Second letters: S (19) → X (24) → C (24 + 5 − 26 = 3) is +5 ✓.
Step 3: Test the options
(BD, FI, JN): B → F → J is +4 ✓; D → I → N is +5 ✓.
(CP, IT, LY): C → I is +6 ✗. (MH, PL, VQ): M → P is +3 ✗. (VQ, AU, EZ): V → A is +5 ✗.
Step 4: Answer
Only (BD, FI, JN) follows +4 in the first letters and +5 in the second letters.""", trick=r"First letters +4, second letters +5 in every set.")
S[5] = dict(raw=r"""Step 1: Find the day of 1 January 1916
1 January 1916 was a Saturday, and 1916 is a leap year (divisible by 4), so February has 29 days.
Step 2: Find the first day of June
Days from 1 Jan to 1 Jun = 31 + 29 + 31 + 30 + 31 = 152 = 21 weeks + 5 days. Saturday + 5 = Thursday. June has 30 days, so only the first two weekdays of the month (Thursday and Friday) occur five times. Wednesdays in June: 7, 14, 21, 28 — only four.
Step 3: Find the first day of December
Days from 1 Jan to 1 Dec = 152 + 30 + 31 + 31 + 30 + 31 + 30 = 335 = 47 weeks + 6 days. Saturday + 6 = Friday. December has 31 days, so Friday, Saturday and Sunday occur five times. Wednesdays in December: 6, 13, 20, 27 — only four.
Step 4: Answer
Neither June nor December 1916 had five Wednesdays.""", trick=r"A 30-day month repeats its first 2 days five times, a 31-day month its first 3 days.")
S[6] = dict(raw=r"""Step 1: Look at the first pair
The first figure has 4 separate line segments inside the frame; in the second figure these 4 lines join up to make a closed 4-sided figure (a square).
Step 2: State the rule
Number of separate lines in the first figure = number of sides of the closed figure in the second.
Step 3: Apply it to the third figure
The third figure has 3 separate vertical lines, so the answer must show a closed figure with 3 sides — a triangle.
Step 4: Check the options
Figure 1 is a triangle ✓. The pentagon (5 sides), rectangle (4 sides) and circle (no straight sides) do not match. So figure 1 is the answer.""", trick=r"Count the loose lines → that many sides in the closed figure: 3 lines → triangle.")
S[7] = dict(raw=r"""Step 1: Number the border places clockwise
TL, TM, TR (top row), then MR, BR, BM, BL, ML going round.
Step 2: Find the rule in the first pair
8 7 6 are at TL, TM, TR and C, B at MR, BR. In the second figure 8 is at TR, 7 at MR, 6 at BR, C at BM, B at BL. Every character moves two places clockwise (a quarter turn of the positions, letters stay upright).
Step 3: Apply it to the third figure
5 at ML → TM; E at MR → BM; 4 at BL → TL; 2 at BM → ML; 3 at BR → BL. So the top row reads 4 5, the left side has 2, and the bottom row reads 3 E.
Step 4: Check the options
Figure 1 shows exactly 4 5 / 2 / 3 E ✓. Figure 3 puts 2 in the bottom row, and figures 2 and 4 put 2 at the top or 4 on the left side — wrong.""", trick=r"Move every character two border places clockwise.")
S[8] = dict(raw=r"""Step 1: Find the rule in the first pair (ZX212 → UW326)
Z (26) → U (21) is −5, X (24) → W (23) is −1, and 212 → 326 is +114.
Step 2: Confirm on the second pair (LK420 → GJ534)
L (12) → G (7) is −5 ✓, K (11) → J (10) is −1 ✓, and 420 → 534 is +114 ✓.
Step 3: Apply it to VT312
V (22) − 5 = Q (17), T (20) − 1 = S (19), 312 + 114 = 426. The answer is QS426.
Step 4: Eliminate the others
SR416 and QT406 have the wrong number, and SQ426 has the letters in the wrong order.""", trick=r"Letters −5, −1; number +114 → QS426.")
S[9] = dict(raw=r"""Step 1: Find the rule in the first pair (ZKP500 → WHM260)
Z → W, K → H, P → M: each letter moves −3. 500 → 260 is −240.
Step 2: Confirm on the second pair (LTJ700 → IQG460)
L → I, T → Q, J → G: −3 each ✓. 700 − 240 = 460 ✓.
Step 3: Apply it to YXU600
Y − 3 = V, X − 3 = U, U − 3 = R; 600 − 240 = 360. The answer is VUR360.
Step 4: Eliminate the others
UUR260 and VVR260 have a wrong letter and the wrong number; VUS360 has S instead of R.""", trick=r"Every letter −3, number −240 → VUR360.")
S[10] = dict(raw=r"""Step 1: First pair
1747 − 1693 = 54, so the second number is the first minus 54.
Step 2: Second pair
2564 − 2510 = 54 ✓ — the same rule.
Step 3: Apply it to 4929
4929 − 54 = 4875.
Step 4: Check
4881, 4874 and 4872 give differences of 48, 55 and 57, not 54.""", trick=r"Subtract 54 → 4929 − 54 = 4875.")
S[11] = dict(raw=r"""Step 1: First pair
994 − 765 = 229, so the second number is the first plus 229.
Step 2: Last pair
920 − 691 = 229 ✓ — the same rule.
Step 3: Apply it to 942
942 + 229 = 1171.
Step 4: Check
1165, 1185 and 1183 give differences of 223, 243 and 241, not 229.""", trick=r"Add 229 → 942 + 229 = 1171.")
S[12] = dict(raw=r"""Step 1: Compare AEGIS with CJFEN letter by letter
A (1) → C (3) is +2, E (5) → J (10) is +5, G (7) → F (6) is −1, I (9) → E (5) is −4, S (19) → N (14) is −5.
Step 2: Confirm with DELLS → FJKHN
D → F +2, E → J +5, L → K −1, L → H −4, S → N −5 ✓ — the same position-wise shifts.
Step 3: Code BEAKS
B + 2 = D, E + 5 = J, A − 1 = Z (wraps back), K − 4 = G, S − 5 = N → DJZGN.
Step 4: Answer
BEAKS is coded as DJZGN. The other options break the shifts in one or more places.""", trick=r"Shifts +2, +5, −1, −4, −5 by position → DJZGN.")
S[13] = dict(raw=r"""Step 1: First letters
K (11) → H (8) → E (5) → B (2) is −3 each time, so next is B − 3 = Y (2 − 3 + 26 = 25).
Step 2: Second letters
P (16) → T (20) → X (24) → B (24 + 4 − 26 = 2) is +4 each time, so next is B + 4 = F.
Step 3: Numbers
94 → 200 → 306 → 412 is +106 each time, so next is 412 + 106 = 518.
Step 4: Answer
The missing term is YF518. ZG518, XF518 and YE518 each have at least one wrong letter.""", trick=r"First −3, second +4, number +106 → YF518.")
S[14] = dict(raw=r"""Step 1: First letters
K, ?, O, Q, S: +2 each time, so the missing first letter is K + 2 = M.
Step 2: Second and third letters
Second: P, ?, T, V, X (+2) → R. Third: T, ?, P, N, L (−2) → R.
Step 3: Numbers
225, ?, 433, 537, 641: the gap is +104, so 225 + 104 = 329, and 329 + 104 = 433 ✓.
Step 4: Answer
The missing term is MRR329. MQR328, NSR330 and LQR332 break the letter or the number pattern.""", trick=r"+2, +2, −2 on letters, +104 on numbers → MRR329.")
S[15] = dict(raw=r"""Step 1: Use the angle formula
At h hours m minutes, angle = \( |30h - 5.5m| \). Here h = 10, so 30h = 300.
Step 2: Set the angle to 15°
\( 300 - 5.5m = 15 \Rightarrow 5.5m = 285 \Rightarrow m = \dfrac{285}{5.5} \approx 51.8 \).
Step 3: The other case
\( 5.5m - 300 = 15 \Rightarrow m \approx 57.3 \) (about 10:57), which is not among the options.
Step 4: Answer
m ≈ 51.8 minutes, so the time is about 10:52.""", trick=r"\( m = \dfrac{2}{11}(300 - 15) \approx 51.8 \) → 10:52.")
S[16] = dict(raw=r"""Step 1: Use the angle formula
Angle = \( |30h - 5.5m| \). Here h = 3, so 30h = 90.
Step 2: The minute hand must be ahead
For 110°: \( 5.5m - 90 = 110 \Rightarrow 5.5m = 200 \).
Step 3: Solve
\( m = \dfrac{200}{5.5} = 36\dfrac{4}{11} \approx 36.4 \) minutes. (The case \( 90 - 5.5m = 110 \) gives a negative m.)
Step 4: Answer
The hands are 110° apart at about 3:36 PM.""", trick=r"\( m = \dfrac{2}{11}(90 + 110) \approx 36.4 \) → 3:36.")
S[17] = dict(raw=r"""Step 1: Squares at the top
2, 3, 4, 5 small squares — one more each time, so the fifth figure has 6 squares. With five filling the top row, the sixth goes down the right side.
Step 2: Circles on the right
5, 4, 3, 2 circles — one fewer each time, so the fifth figure has 1 circle.
Step 3: Triangle
Up, down, up, down — so the fifth figure has the triangle pointing up.
Step 4: Answer
Figure 4 has 6 squares (5 on top + 1 below at the right), an upward triangle and one circle ✓. Figures 1 and 2 have only 5 squares, and figure 3 has the triangle pointing down.""", trick=r"Squares +1, circles −1, triangle flips → 6 squares, 1 circle, ▲.")
S[18] = dict(raw=r"""Step 1: Corner dots
The two black dots are at the bottom, then the left, then the top, then the right — they move one side clockwise each time. So in the fifth figure they are at the bottom again (bottom-left and bottom-right).
Step 2: The arrow shape
The ⊓-shaped arrow turns 45° clockwise in every step: ⊓ (arrow on the left, pointing down) → tilted → ⊐ → tilted again.
Step 3: The fifth figure
Four turns of 45° = 180° from the first figure: the shape becomes ⊔ (open at the top) and the arrow, now on the right end, points up.
Step 4: Answer
Figure 4 shows ⊔ with the arrow on the right pointing up and black dots at the bottom ✓. Figure 3 has the dots at the top, and figures 1 and 2 are not turned far enough.""", trick=r"Shape turns 45° clockwise; black dots move one side clockwise.")
S[19] = dict(raw=r"""Step 1: Watch the whole figure
Vertical → tilted 45° → horizontal → tilted 135°: the complete figure turns 45° clockwise each step.
Step 2: The fifth figure
Four steps = 180° from the first figure, so the first figure appears upside down.
Step 3: Turn the first figure through 180°
The two cross-bars move to the bottom, the arrow now points left, and the small square goes to the upper left.
Step 4: Answer
Figure 4 matches this ✓. Figure 1 is the mirror image (square and arrow on the right), and figures 2 and 3 are only partly turned.""", trick=r"45° clockwise per step → fifth = first turned 180°.")
S[20] = dict(raw=r"""Step 1: Write the ages in ratio form
Let M = 2k and S = 5k.
Step 2: Use the difference
S − M = 3k = 9, so k = 3: M = 6 years, S = 15 years.
Step 3: Ages after 12 years
M = 6 + 12 = 18, S = 15 + 12 = 27.
Step 4: New ratio
\( 18 : 27 = 2 : 3 \).""", trick=r"3 parts = 9 → 1 part = 3; \( (6 + 12) : (15 + 12) = 2 : 3 \).")
