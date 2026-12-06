S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
655 → 663 → 671 → 679 → 687 → 695 → 703: each step is +8.
Step 2: Fix the rule
The series is an arithmetic progression with common difference 8.
Step 3: Find the missing term
\( 703 + 8 = 711 \).
Step 4: Check
655, 663, 671, 679, 687, 695, 703, 711: every difference is +8 ✓. The missing term is 711.""", trick=r"Constant gap +8 → 703 + 8 = 711.")
S[2] = dict(raw=r"""Step 1: Test the known terms
\( -23 \times 2 - 1 = -47 \), \( -47 \times 2 - 2 = -96 \), \( -96 \times 2 - 1 = -193 \).
Step 2: Find the pattern
Each term is doubled and then 1 and 2 are subtracted alternately (−1, −2, −1, −2, …).
Step 3: Find the missing term
The next step is ×2 − 2: \( -193 \times 2 - 2 = -386 - 2 = -388 \).
Step 4: Check with the later terms
\( -388 \times 2 - 1 = -777 \) ✓, \( -777 \times 2 - 2 = -1556 \) ✓, \( -1556 \times 2 - 1 = -3113 \) ✓. The missing term is −388.""", trick=r"×2 − 1 and ×2 − 2 alternately → \( -193 \times 2 - 2 = -388 \).")
S[3] = dict(raw=r"""Step 1: Write the letter positions
F = 6, D = 4, ?, W = 23, R = 18, L = 12, E = 5, W = 23.
Step 2: Find the rule from the known gaps
F → D is −2; W → R is −5; R → L is −6; L → E is −7; E → W is −8 (5 − 8 = −3, and −3 + 26 = 23 = W). The gaps grow by 1 each time.
Step 3: Fill the gap
D − 3 = 4 − 3 = 1 = A, and then A − 4 = 1 − 4 = −3 → −3 + 26 = 23 = W ✓.
Step 4: Check
F(−2)D(−3)A(−4)W(−5)R(−6)L(−7)E(−8)W — every gap fits. The missing letter is A.""", trick=r"Gaps −2, −3, −4, … (wrap after A) → D − 3 = A.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: N, S, ?, C, H, M, R, W. Second letters: S, Y, ?, K, Q, W, C, I.
Step 2: Rule for the first letters
N (14) → S (19) → ? → C (3) → H (8) → M (13): +5 each time. Missing first letter = S + 5 = X (24); then X + 5 = 29 − 26 = 3 = C ✓.
Step 3: Rule for the second letters
S (19) → Y (25) → ? → K (11) → Q (17) → W (23): +6 each time. Missing second letter = Y + 6 = 31 − 26 = 5 = E; then E + 6 = K ✓.
Step 4: Answer
The missing term is XE.""", trick=r"First letters +5, second letters +6 → S+5 = X, Y+6 = E → XE.")
S[5] = dict(raw=r"""Step 1: Fix the known places (1 = slowest, 5 = fastest)
K is second lowest → place 2. J is slower than only one car → place 4.
Step 2: Place L, M and N
Places 1, 3 and 5 are left for L, M and N with M < L < N. So M = 1, L = 3, N = 5.
Step 3: Check J and K
J (4) is faster than K (2) ✓. Order from slowest: M, K, L, J, N.
Step 4: Answer
M is the slowest car, so no car is slower than M. The answer is 0.""", trick=r"K = 2nd, J = 4th → M < L < N fill 1, 3, 5 → M is slowest → 0.")
S[6] = dict(raw=r"""Step 1: Lowest price
No pen is cheaper than F, so F is the cheapest.
Step 2: Chain the conditions
E < B < A (B is more than E but less than A); A < D (D is more than A); D < C (C is more than D).
Step 3: Full order
F < E < B < A < D < C — C is the costliest pen.
Step 4: Count
The pens cheaper than C are F, E, B, A and D, i.e. 5 pens.""", trick=r"Chain F < E < B < A < D < C → C is top → 5 pens below it.")
S[7] = dict(raw=r"""Step 1: Count the letters of VULNERABLE
V, U, L × 2, N, E × 2, R, A, B — there is no S.
Step 2: Check the first three words
UNABLE (U, N, A, B, L, E), LEANER (L, E × 2, A, N, R) and REVEAL (R, E × 2, V, A, L) use only available letters ✓.
Step 3: Check VERBALS
VERBALS needs an S, which is not in VULNERABLE.
Step 4: Answer
VERBALS cannot be formed.""", trick=r"Look for a letter that is missing — VULNERABLE has no S → VERBALS.")
S[8] = dict(raw=r"""Step 1: Study the first pair
L A / X C becomes X L / C A: L moves from top-left to top-right, A from top-right to bottom-right, C from bottom-right to bottom-left and X from bottom-left to top-left.
Step 2: State the rule
Every element moves one corner clockwise (the same as turning the square 90° clockwise without turning the letters).
Step 3: Apply it to the third figure
9 (top-left) → top-right; ● (top-right) → bottom-right; R (bottom-right) → bottom-left; T (bottom-left) → top-left.
Step 4: Match the option
The answer figure shows T 9 on top and R ● below — figure 2.""", trick=r"Each corner element shifts one corner clockwise → T 9 / R ●.")
S[9] = dict(raw=r"""Step 1: First pair XZ480 → TV240
X (24) − 4 = T (20); Z (26) − 4 = V (22); \( 480 - 240 = 240 \).
Step 2: Second pair TO280 → PK40
T (20) − 4 = P (16); O (15) − 4 = K (11); \( 280 - 240 = 40 \). The rule is confirmed: each letter −4, number −240.
Step 3: Apply to KE300
K (11) − 4 = G (7); E (5) − 4 = A (1); \( 300 - 240 = 60 \).
Step 4: Answer
The required cluster is GA60.""", trick=r"Letters −4 each, number −240 → KE300 → GA60.")
S[10] = dict(raw=r"""Step 1: First pair KPT82 → GLO164
K (11) − 4 = G; P (16) − 4 = L (12); T (20) − 5 = O (15); \( 82 \times 2 = 164 \).
Step 2: Second pair HKI92 → DGD184
H (8) − 4 = D; K (11) − 4 = G; I (9) − 5 = D (4); \( 92 \times 2 = 184 \). Rule: −4, −4, −5 and the number ×2.
Step 3: Apply to LMJ64
L (12) − 4 = H (8); M (13) − 4 = I (9); J (10) − 5 = E (5); \( 64 \times 2 = 128 \).
Step 4: Answer
The required cluster is HIE128.""", trick=r"−4, −4, −5 on the letters, number ×2 → HIE128.")
S[11] = dict(raw=r"""Step 1: Common start
All five words begin with "PROC".
Step 2: Compare the fifth letter
Procedure (e), Procession (e), Proclaim (l), Procrastinate (r), Procreate (r). Order of the fifth letter: e < l < r.
Step 3: Break the ties
Procedure vs Procession: "proced" < "proces" (d before s). Procrastinate vs Procreate: "procra" < "procre" (a before e).
Step 4: Final order
Procedure (4), Procession (5), Proclaim (3), Procrastinate (1), Procreate (2) → 4, 5, 3, 1, 2.""", trick=r"After PROC: e (ced, ces) → l → r (ra, re) → 45312.")
S[12] = dict(raw=r"""Step 1: First pair 485 → 1450
\( 485 \times 3 = 1455 \); \( 1455 - 5 = 1450 \).
Step 2: Second pair 487 → 1456
\( 487 \times 3 = 1461 \); \( 1461 - 5 = 1456 \). Rule: ×3 − 5.
Step 3: Work back from 1228
\( 3x - 5 = 1228 \Rightarrow 3x = 1233 \Rightarrow x = 411 \).
Step 4: Check
\( 411 \times 3 - 5 = 1233 - 5 = 1228 \) ✓. The number is 411.""", trick=r"Rule ×3 − 5 → \( (1228 + 5) \div 3 = 411 \).")
S[13] = dict(raw=r"""Step 1: Decode COIFS → FTFBN
C (3) → F (6): +3; O (15) → T (20): +5; I (9) → F (6): −3; F (6) → B (2): −4; S (19) → N (14): −5.
Step 2: Confirm with FLUTE → IQRPZ
F → I (+3), L → Q (+5), U (21) → R (18) (−3), T (20) → P (16) (−4), E (5) → Z (26) (−5, wrapping back) ✓.
Step 3: Apply +3, +5, −3, −4, −5 to RINSE
R (18) → U (21); I (9) → N (14); N (14) → K (11); S (19) → O (15); E (5) → Z (26).
Step 4: Answer
RINSE is coded as UNKOZ.""", trick=r"Pattern +3, +5, −3, −4, −5 → RINSE = UNKOZ.")
S[14] = dict(raw=r"""Step 1: First letters
M (13) → K (11) → ? → G (7) → E (5): −2 each time → I (9).
Step 2: Second letters
Z (26) → X (24) → ? → T (20) → R (18): −2 each time → V (22).
Step 3: Numbers
200 → 172 → ? → 116 → 88: −28 each time → \( 172 - 28 = 144 \).
Step 4: Answer
The missing term is IV144 (check: \( 144 - 28 = 116 \) ✓).""", trick=r"Letters −2, −2; number −28 → IV144.")
S[15] = dict(raw=r"""Step 1: First letters
D (4), H (8), L (12), P (16), T (20) — +4 each time; the sixth should be X (24), but the last term has Y.
Step 2: Second letters
O (15), R (18), U (21), X (24), A (27 − 26 = 1), D (4) — +3 each time ✓.
Step 3: Third letters and numbers
G (7), E (5), C (3), A (1), Y, W — −2 each time, so the last should be W, not V. Numbers 16, 25, 36, 49, 64 are \( 4^{2}, 5^{2}, 6^{2}, 7^{2}, 8^{2} \), so the last should be \( 9^{2} = 81 \), not 80.
Step 4: Answer
The correct last term is XDW81, so YDV80 is the wrong term.""", trick=r"Squares 16, 25, 36, 49, 64 → next 81, not 80 → YDV80 is wrong.")
S[16] = dict(raw=r"""Step 1: Time passed in reality
From 6 AM on 1 January to 6 AM on 2 January = 24 hours.
Step 2: Total time lost
\( 24 \times 10 = 240 \) seconds.
Step 3: Convert
240 seconds = 4 minutes.
Step 4: Time shown
The clock is 4 minutes behind: 6:00 − 0:04 = 5:56 AM.""", trick=r"24 h × 10 s = 240 s = 4 min slow → 5:56.")
S[17] = dict(raw=r"""Step 1: Watch the central arrow
It points up, then up-right, then right, then down-right — it turns 45° clockwise each time. Next it points straight down.
Step 2: Watch the triangle
It sits at top-left, top-right, top-left, top-right — so next it is at top-left.
Step 3: Watch the circle
It sits at bottom-right, bottom-left, bottom-right, bottom-left — so next it is at bottom-right.
Step 4: Match the option
Only figure 4 has the arrow pointing down, the triangle at top-left and the circle at bottom-right.""", trick=r"Arrow turns 45° clockwise; triangle and circle swap sides in turn → arrow down, △ top-left, ○ bottom-right.")
S[18] = dict(raw=r"""Step 1: Count the triangles
1, 2, 3, 4 — one more each time, so the next figure has 5 triangles (in one column).
Step 2: Watch the arrow
Up at top-left → right at top-right → down at bottom-right → left at bottom-left: it moves round the corners clockwise and points along its path. Next it is at top-left pointing up.
Step 3: Watch the letter R
Bottom-left → top-left → top-right → bottom-right: also one corner clockwise each time. Next it is at bottom-left.
Step 4: Match the option
Figure 2 has 5 triangles, an upward arrow at top-left and R at bottom-left (figure 4 has only 4 triangles).""", trick=r"Triangles +1 → 5; arrow and R move one corner clockwise → ↑ top-left, R bottom-left.")
S[19] = dict(raw=r"""Step 1: Ages 5 years ago
A: \( 32 - 5 = 27 \); B: \( 35 - 5 = 30 \); C: \( 40 - 5 = 35 \).
Step 2: Form the ratio
\( A : B : C = 27 : 30 : 35 \).
Step 3: Simplify if possible
27, 30 and 35 have no common factor other than 1.
Step 4: Answer
The ratio was \( 27 : 30 : 35 \).""", trick=r"Subtract 5 from each age → \( 27 : 30 : 35 \).")
S[20] = dict(raw=r"""Step 1: Use the ratio 4 years ago
Let the son's present age be s. Four years ago, father − 4 = 3(s − 4), so father = 3s − 8.
Step 2: Use the sum
\( (3s - 8) + s = 84 \Rightarrow 4s = 92 \Rightarrow s = 23 \); father = 84 − 23 = 61.
Step 3: Ages after 2 years
Father 63, son 25.
Step 4: Answer
The ratio will be \( 63 : 25 \) (check: 4 years ago 57 and 19 → \( 3 : 1 \) ✓).""", trick=r"Sum 4 years ago = 84 − 8 = 76 in ratio \( 3 : 1 \) → 57, 19 → now 61, 23 → in 2 years \( 63 : 25 \).")
