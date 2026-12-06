S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
67 → 74 → 81 → 88 → 95 → 102 → 109: each step is +7.
Step 2: Fix the rule
The series is an arithmetic progression with common difference 7.
Step 3: Find the missing term
\( 109 + 7 = 116 \).
Step 4: Check
67, 74, 81, 88, 95, 102, 109, 116: every difference is +7 ✓. The missing term is 116.""", trick=r"Constant gap +7 → 109 + 7 = 116.")
S[2] = dict(raw=r"""Step 1: Test the known terms
\( -25 \times 2 - 2 = -52 \), \( -52 \times 2 - 3 = -107 \), \( -107 \times 2 - 1 = -215 \).
Step 2: Find the pattern
\( -215 \times 2 - 2 = -432 \), \( -432 \times 2 - 3 = -867 \), \( -867 \times 2 - 1 = -1735 \). Each term is ×2 and then 1, 2, 3 is subtracted in a repeating cycle.
Step 3: Work back to the first term
Before −25 (×2 − 2) the step must be ×2 − 1: \( 2x - 1 = -25 \Rightarrow 2x = -24 \Rightarrow x = -12 \).
Step 4: Check
\( -12 \times 2 - 1 = -25 \) ✓, and the cycle −1, −2, −3, −1, −2, −3, −1 runs through the whole series. The missing term is −12.""", trick=r"×2 then −1, −2, −3 in a cycle → first term = (−25 + 1) ÷ 2 = −12.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
Z = 26, V = 22, ?, K = 11, D = 4, V = 22, M = 13, C = 3.
Step 2: Find the rule from the known gaps
Z → V is −4; K → D is −7; D → V is −8 (4 − 8 = −4, and −4 + 26 = 22 = V); V → M is −9; M → C is −10. The gaps grow by 1 each time: −4, −5, −6, −7, −8, −9, −10.
Step 3: Fill the gap
V − 5 = 22 − 5 = 17 = Q, and then Q − 6 = 17 − 6 = 11 = K ✓.
Step 4: Check
Z(−4)V(−5)Q(−6)K(−7)D(−8)V(−9)M(−10)C — every gap fits. The missing letter is Q.""", trick=r"Gaps −4, −5, −6, … (wrap after A) → V − 5 = Q.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: G, I, K, M, O, Q, ?, U. Second letters: K, O, S, W, A, E, ?, M.
Step 2: Rule for the first letters
G (7) → I (9) → K (11) → M (13) → O (15) → Q (17): +2 each time. Missing first letter = Q + 2 = S (19); then S + 2 = U ✓.
Step 3: Rule for the second letters
K (11) → O (15) → S (19) → W (23) → A (27 − 26 = 1) → E (5): +4 each time. Missing second letter = E + 4 = I (9); then I + 4 = M ✓.
Step 4: Answer
The missing term is SI.""", trick=r"First letters +2, second letters +4 → Q+2 = S, E+4 = I → SI.")
S[5] = dict(raw=r"""Step 1: Place A
Only three cars are faster than A, so A is 4th fastest out of 5.
Step 2: Place S
S is faster than at least four cars, so S is the fastest (1st).
Step 3: Place T and M
T is slower than M and S but T is not the slowest. A is 4th, so T must be 2nd or 3rd; as M is faster than T, M is 2nd and T is 3rd. B is the slowest (5th).
Step 4: Count
Order: S > M > T > A > B. M is faster than T, A and B, i.e. 3 cars.""", trick=r"A 4th, S 1st, T not last and below M → S, M, T, A, B → M beats 3.")
S[6] = dict(raw=r"""Step 1: Use "A is more than only E"
A is bigger than exactly one circle, E. So E is the smallest and A is the second smallest.
Step 2: Use the C condition
F < C < B.
Step 3: Use the D condition
D is not more than F, so D < F. Combining: E < A < D < F < C < B.
Step 4: Answer
The smallest circle is E.""", trick=r"'More than only E' → E is the smallest, straight away.")
S[7] = dict(raw=r"""Step 1: Top place
P's marks are not less than anyone's, so P is the highest.
Step 2: Place U and R
U and R are above S and T but below Q. R = 400 and U = 300, so R > U.
Step 3: Full order
P > Q > R > U > S, T (S and T in some order).
Step 4: Count
Girls with more marks than R: P and Q, i.e. 2.""", trick=r"P top, Q above U and R → only P and Q beat R → 2.")
S[8] = dict(raw=r"""Step 1: A's children
A is the father of B (son) and C (daughter).
Step 2: Place D
D is the sister of B, so D is also a child of A and is female.
Step 3: Relate D and C
D and C are both daughters of A, so they are sisters.
Step 4: Answer
D is C's sister.""", trick=r"D is B's sister → another daughter of A → sister of C.")
S[9] = dict(raw=r"""Step 1: Common start
All five words begin with "Dro", so compare the fourth letter: Drown (w), Drove (v), Drop (p), Dross (s), Drone (n).
Step 2: Order the fourth letters
n < p < s < v < w.
Step 3: Write the words in order
Drone (5), Drop (3), Dross (4), Drove (2), Drown (1).
Step 4: Answer
The order is 5, 3, 4, 2, 1 → 53421.""", trick=r"Dro + n, p, s, v, w → Drone, Drop, Dross, Drove, Drown.")
S[10] = dict(raw=r"""Step 1: Common start
All five words begin with "Stru". The fifth letter decides: Struggle (g), Strung (n), Strumpet (m), Structure (c), Strumatic (m).
Step 2: First order
c < g < m < n → Structure, Struggle, then the two "Strum-" words, then Strung.
Step 3: Break the tie between Strumpet and Strumatic
After "Strum": a (Strumatic) comes before p (Strumpet).
Step 4: Answer
Structure (4), Struggle (1), Strumatic (5), Strumpet (3), Strung (2) → 41532.""", trick=r"Struc < Strug < Struma < Strump < Strun → 4 1 5 3 2.")
S[11] = dict(raw=r"""Step 1: First pair
\( 5394 - 5345 = 49 \).
Step 2: Last pair
\( 84 - 35 = 49 \). The rule is: subtract 49.
Step 3: Apply to the third number
\( 3516 - 49 = 3467 \).
Step 4: Answer
The number related to 3516 is 3467.""", trick=r"Both pairs differ by 49 → 3516 − 49 = 3467.")
S[12] = dict(raw=r"""Step 1: First letters
F (6) → C (3) → Z (26) → ? → T (20): −3 each time (C − 3 wraps to Z). Missing first letter = Z − 3 = W (23); W − 3 = T ✓.
Step 2: Second letters
V (22) → Y (25) → B (2) → ? → H (8): +3 each time. Missing second letter = B + 3 = E (5); E + 3 = H ✓.
Step 3: Numbers
200 → 319 → 438: +119 each time. Missing number = 438 + 119 = 557; 557 + 119 = 676 ✓.
Step 4: Answer
The missing term is WE557.""", trick=r"Letters −3 and +3, numbers +119 → W, E, 557.")
S[13] = dict(raw=r"""Step 1: First letters and numbers
T, S, R, Q, P, O go down by 1, and 1000, 947, 894, 841, 788, 735 go down by 53 — all fine.
Step 2: Second letters
O (15) → K (11) is −4; next should be K − 4 = G (7), but the series has H; then G − 4 = C ✓, C − 4 = Y ✓, Y − 4 = U ✓. So H should be G.
Step 3: Third letters
W (23) → P (16) is −7; next should be P − 7 = I (9), but the series has J; then I − 7 = B ✓, B − 7 = U ✓, U − 7 = N ✓. So J should be I.
Step 4: Answer
Only the third term breaks the rule (it should be RGI894). The wrong term is RHJ894.""", trick=r"Second letters −4, third letters −7 → third term should be RGI894, not RHJ894.")
S[14] = dict(raw=r"""Step 1: First letters
M (13) → K (11) → I (9) → ? → E (5): −2 each time. Missing = G (7).
Step 2: Second letters
U (21) → S (19) → Q (17) → ? → M (13): −2 each time. Missing = O (15).
Step 3: Third letters and numbers
C (3) → A (1) → Y (25) → ? → U (21): −2 each time (A − 2 wraps to Y). Missing = W (23). Numbers 750 → 614 → 478: −136 each time, so 478 − 136 = 342; 342 − 136 = 206 ✓.
Step 4: Answer
The missing term is GOW342.""", trick=r"All three letters −2, number −136 → G, O, W, 342.")
S[15] = dict(raw=r"""Step 1: Angle formula
Angle between the hands \( = 30H - \dfrac{11}{2}M \), where H = 8 and M = minutes past 8.
Step 2: Opposite hands
The hands are opposite when the angle is 180°: \( 240 - \dfrac{11}{2}M = 180 \).
Step 3: Solve
\( \dfrac{11}{2}M = 60 \Rightarrow M = \dfrac{120}{11} \approx 10.9 \) minutes.
Step 4: Answer
The time is about 8:11 PM.""", trick=r"Between H and H+1, opposite at \( \dfrac{60(H - 6)}{11} \) = \( \dfrac{120}{11} \approx 11 \) min → 8:11.")
S[16] = dict(raw=r"""Step 1: Total change
From 8 minutes slow to 4 minutes fast, the clock gains \( 8 + 4 = 12 \) minutes.
Step 2: Time taken
From 6:30 AM to 6:30 PM is 12 hours, so it gains 1 minute per hour.
Step 3: Time to correct
To show the correct time it must gain 8 minutes, which takes 8 hours.
Step 4: Answer
6:30 AM + 8 hours = 2:30 PM.""", trick=r"Gains 12 min in 12 h → needs 8 min → 8 h after 6:30 AM = 2:30 PM.")
S[17] = dict(raw=r"""Step 1: Look at the two shapes in each figure
Figure 1: big triangle on top, small circle below. Figure 2: big circle on top, small square below. Figure 3: big square on top, small semicircle below. Figure 4: big semicircle (dome) on top, small rectangle below.
Step 2: Find the rule
The small shape at the bottom of one figure becomes the big shape on top in the next figure, and a new small shape appears at the bottom.
Step 3: Apply the rule to the fifth figure
The bottom of figure 4 is a rectangle, so figure 5 must have a big rectangle on top with a new small shape below it.
Step 4: Check the options
Figure 1 has a triangle, figure 2 a vertical bar and figure 3 a square on top; only figure 4 has the horizontal rectangle on top (with a small house shape below). The answer is figure 4.""", trick=r"Bottom shape moves up and grows → rectangle on top.")
S[18] = dict(raw=r"""Step 1: Track the big black cell
Bottom-left → top-left → top-right → bottom-right: it moves one cell clockwise each time. Next it returns to bottom-left.
Step 2: Track the small square
Bottom-right → top-right → top-left → bottom-left: it moves one cell anticlockwise each time. Next it goes to bottom-right.
Step 3: Track the shading of the small square
Shaded, hollow, shaded, hollow — it alternates, so the fifth one is shaded.
Step 4: Pick the option
Black cell bottom-left and a shaded small square bottom-right: only figure 2 fits.""", trick=r"Black cell clockwise, small square anticlockwise, small square shaded/hollow in turn → figure 2.")
S[19] = dict(raw=r"""Step 1: Compare figures 1 and 2
N O / T P / S R becomes S R / N O / T P: the bottom row moves to the top (rows shift down by one).
Step 2: Compare figures 2 and 3
S R / N O / T P becomes R S / O N / P T: the two letters in each row swap places.
Step 3: Confirm the alternating rule
Figure 3 → figure 4: R S / O N / P T becomes P T / R S / O N — rows shift down again ✓. So the next step is a swap inside each row.
Step 4: Build the fifth figure
P T / R S / O N → T P / S R / N O. This is figure 1.""", trick=r"Shift rows down, swap within rows, shift, swap → T P / S R / N O.")
S[20] = dict(raw=r"""Step 1: Compare figures 1 and 2
N L / P O becomes P N / O L: every letter moves one box clockwise (N to top-right, L to bottom-right, O to bottom-left, P to top-left).
Step 2: Check the rule on the next figures
P N / O L → O P / L N → L O / N P: each time the letters move one box clockwise ✓.
Step 3: Apply once more
L O / N P → N L / P O (N to top-left, L to top-right, O to bottom-right, P to bottom-left).
Step 4: Answer
After four clockwise moves the letters are back to figure 1's layout: N L / P O, which is figure 1.""", trick=r"One box clockwise each step; four steps bring back the first figure → N L / P O.")
