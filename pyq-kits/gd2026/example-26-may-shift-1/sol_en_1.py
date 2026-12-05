S = {}
S[1] = dict(raw=r"""Step 1: Look at the known terms
−388, −383, −378, −373, −368, −363: each term is 5 more than the one before.
Step 2: Fix the rule
The series goes up by +5 at every step.
Step 3: Find the missing term
Going back from −388: \( -388 - 5 = -393 \). Going forward from −398: \( -398 + 5 = -393 \).
Step 4: Check
−398 → −393 → −388 → −383: every difference is +5 ✓. The missing term is −393.""", trick=r"+5 each time → −398 + 5 = −393.")
S[2] = dict(raw=r"""Step 1: Test multiplication by 3
\( -230 \times 3 = -690 \), and the next term is −693, so the rule looks like ×3 and then subtract something.
Step 2: Find what is subtracted after each ×3
\( -230 \times 3 - 3 = -693 \); \( -693 \times 3 - 1 = -2080 \); \( -2080 \times 3 - 2 = -6242 \); \( -6242 \times 3 - 3 = -18729 \); \( -18729 \times 3 - 1 = -56188 \).
Step 3: Spot the cycle
The amounts subtracted run 1, 2, 3, 1, 2, 3 … So the first two steps must be −1 and −2.
Step 4: Find the missing term
\( -25 \times 3 - 1 = -76 \). Check: \( -76 \times 3 - 2 = -230 \) ✓. The missing term is −76.""", trick=r"×3 then −1, −2, −3 repeating → −25 × 3 − 1 = −76.")
S[3] = dict(raw=r"""Step 1: Write the positions
L = 12, O = 15, R = 18, U = 21, X = 24, A = 1 (27 − 26), D = 4 (30 − 26).
Step 2: Find the rule
Each letter is 3 places after the one before: +3.
Step 3: Go one step back from L
\( 12 - 3 = 9 \), and the 9th letter is I.
Step 4: Check
I (9) → L (12) → O (15) ✓. The missing term is I; F, J and K do not fit the +3 gap.""", trick=r"+3 each time → L − 3 = I.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: Z, C, F, I, ?, O, R, U. Second letters: D, F, I, M, ?, X, E, M.
Step 2: Rule for the first letters
Z (26) → C (3) → F (6) → I (9): +3 each time, so I + 3 = L, and L + 3 = O ✓.
Step 3: Rule for the second letters
D → F (+2), F → I (+3), I → M (+4): the gap grows by 1. So M + 5 = R (18), then R + 6 = X ✓, X + 7 = E ✓, E + 8 = M ✓.
Step 4: Answer
The missing term is LR. LO breaks the second-letter rule, while JU and KR break the first-letter rule.""", trick=r"First letters +3; second letters +2, +3, +4, +5 … → LR.")
S[5] = dict(raw=r"""Step 1: Use the K clue
K sits between M and L, so the row has the block M K L or L K M.
Step 2: Use the N clue
N is second to the right of L. With L K M, the seat second to the right of L is M's seat, which is impossible. So the block is M K L, and N sits two places right of L: M K L _ N.
Step 3: Place A
That uses 5 seats exactly; the gap is filled by A: M K L A N.
Step 4: Read the ends
The left end is M and the right end is N, so M and N sit at the extreme ends.""", trick=r"K between M and L; N two right of L → M K L A N → ends M, N.")
S[6] = dict(raw=r"""Step 1: Place A
No one is elder than A, so A is the eldest.
Step 2: Chain the other clues
C is elder than D but younger than B: B > C > D. D is elder than E: D > E. F is younger than E: E > F.
Step 3: Join the chain
A > B > C > D > E > F.
Step 4: Answer
F is at the bottom, so F is the youngest boy.""", trick=r"A > B > C > D > E > F → youngest F.")
S[7] = dict(raw=r"""Step 1: Fix the lowest marks
C has the least marks. A has more marks than only D and C, so D is just above C and A is third from the bottom.
Step 2: Order the bottom three
From the bottom: C < D < A.
Step 3: Place B, E and F
B has more than F but less than E: F < B < E. These three must be above A.
Step 4: Answer
Full order from the top: E > B > F > A > D > C. The second highest is B.""", trick=r"Bottom: C, D, A; top three F < B < E → second highest B.")
S[8] = dict(raw=r"""Step 1: Grandfather's only son
The girl's grandfather's only son is her father.
Step 2: Wife of that son
The father's wife is the girl's mother.
Step 3: Only son of that wife
The only son of the girl's mother is the girl's brother.
Step 4: Answer
So the boy is the girl's brother.""", trick=r"Grandfather's only son = father → his wife = mother → her son = brother.")
S[9] = dict(raw=r"""Step 1: Compare the common start
All five words start with "Dig". "Dig" (1) is the shortest and comes first.
Step 2: Look at the fourth letter of the rest
Digest (e), Dight (h), Digit (i), Dignify (n).
Step 3: Arrange by that letter
e < h < i < n → Digest, Dight, Digit, Dignify.
Step 4: Write the order
Dig (1), Digest (2), Dight (4), Digit (5), Dignify (3) → 12453.""", trick=r"Dig first; then 4th letters e, h, i, n → 1 2 4 5 3.")
S[10] = dict(raw=r"""Step 1: Compare the third letter
Excuse has "c" in third place; the others have "e" (Exe…). Since c comes before e, Excuse (5) is first.
Step 2: Compare the fourth letter of the "Exe" words
Execute (c), Exempt (m), Exercise (r), Exert (r).
Step 3: Break the tie between Exercise and Exert
Exer-c-ise and Exer-t: c comes before t, so Exercise comes before Exert.
Step 4: Write the order
Excuse (5), Execute (4), Exempt (3), Exercise (2), Exert (1) → 54321.""", trick=r"Exc before Exe; then c, m, r(c), r(t) → 5 4 3 2 1.")
S[11] = dict(raw=r"""Step 1: Find the rule in the first pair
\( 8203 - 8150 = 53 \).
Step 2: Confirm with the last pair
\( 5102 - 5049 = 53 \). The rule is "add 53".
Step 3: Apply it to the third number
\( 5260 + 53 = 5313 \).
Step 4: Answer
The missing number is 5313.""", trick=r"Second = first + 53 → 5260 + 53 = 5313.")
S[12] = dict(raw=r"""Step 1: First letters
B (2), ?, J (10), N (14), R (18): +4 each time, so B + 4 = F.
Step 2: Second letters
F (6), ?, N (14), R (18), V (22): +4 each time, so F + 4 = J.
Step 3: Numbers
120, ?, 480, 660, 840: +180 each time, so \( 120 + 180 = 300 \).
Step 4: Answer
The missing term is FJ300; check \( 300 + 180 = 480 \) ✓.""", trick=r"Letters +4, +4; numbers +180 → FJ300.")
S[13] = dict(raw=r"""Step 1: Third letters
S, R, Q, P, O, N: −1 each time. This part fits every term.
Step 2: Second letters
K, P, M, N, O, P: from M onwards +1 each time, so the second term should have L (K + 1), not P.
Step 3: First letters and numbers
P, Q, N, M, L, K: from N onwards −1 each time, so the second term should start with O (P − 1). Numbers 200, 500, 800, 1600, 3200, 6400: ×2 from 800 on, so the second number should be 400.
Step 4: Answer
The correct second term is OLR400; QPR500 breaks three of the patterns, so it is the wrong term.""", trick=r"Letters −1, +1, −1 and numbers ×2 → the 2nd term should be OLR400, so QPR500 is wrong.")
S[14] = dict(raw=r"""Step 1: First letters
W, ?, A, C, E: +2 each time, so W + 2 = Y.
Step 2: Second letters
Z, ?, D, F, H: +2 each time, so Z + 2 = B (28 − 26 = 2).
Step 3: Third letters and numbers
A, ?, W, U, S: −2 each time, so A − 2 = Y. Numbers 400, ?, 288, 232, 176: −56 each time, so \( 400 - 56 = 344 \).
Step 4: Answer
The missing term is YBY344; check \( 344 - 56 = 288 \) ✓.""", trick=r"+2, +2, −2 on the letters and −56 on the number → YBY344.")
S[15] = dict(raw=r"""Step 1: Write the angle formula
Angle between the hands = \( \left| 30H - 5.5M \right| \), with H = 2.
Step 2: Set the angle to 90°
Between 2 and 3 the minute hand passes the hour hand first, so \( 5.5M - 60 = 90 \).
Step 3: Solve
\( 5.5M = 150 \Rightarrow M = \dfrac{150}{5.5} = \dfrac{300}{11} \approx 27.27 \) minutes.
Step 4: Answer
The hands are at 90° at about 2:27 AM.""", trick=r"5.5M − 60 = 90 → M = 300/11 ≈ 27 → 2:27.")
S[16] = dict(raw=r"""Step 1: Find the total time passed
From 7 AM on 25 May to 7 AM on 26 May is 24 hours.
Step 2: Find the total time lost
\( 24 \times 12 = 288 \) seconds.
Step 3: Convert
288 seconds = 4 minutes 48 seconds.
Step 4: Subtract from the correct time
The clock is slow, so it shows 7:00:00 − 0:04:48 = 6:55:12 AM.""", trick=r"24 × 12 s = 4 min 48 s slow → 6:55:12.")
S[17] = dict(raw=r"""Step 1: Separate the two kinds of figures
Figures 1, 3 and 5 have a diagonal cross (×); figures 2 and 4 have a plus (+). So figure 5 is a × figure.
Step 2: Track the symbols in the × figures
Figure 1: top ○, left ●, bottom ▽, right ▲. Figure 3: top ▲, left ○, bottom ●, right ▽. Each symbol has moved one place anticlockwise (top → left → bottom → right → top).
Step 3: Apply the same move to figure 3
top ▲ → left, left ○ → bottom, bottom ● → right, right ▽ → top. So figure 5 has ▽ at the top, ▲ on the left, ○ at the bottom and ● on the right.
Step 4: Match and check
Only the fourth option figure has this layout. The + figures follow the same anticlockwise move (figure 2 → figure 4), which confirms the rule.""", trick=r"× figures alternate with + figures; symbols move one place anticlockwise every two steps.")
S[18] = dict(raw=r"""Step 1: Note the six places
Each figure has six symbols: three in the top row, two in the middle row and one in the bottom row.
Step 2: Track the movement from figure 1 to figure 2
Every symbol moves one place along the path: bottom-left → middle-left → top-left → top-middle → top-right → centre → bottom-left. (X: top-left → top-middle; V: top-middle → top-right; S: top-right → centre; T: centre → bottom; □: bottom → middle-left; O: middle-left → top-left.)
Step 3: Confirm with figures 3 and 4, then apply once more
Figures 3 and 4 follow the same path. From figure 4 (T □ O / S X / V): S → top-left, T → top-middle, □ → top-right, X → bottom, V → middle-left, O → centre.
Step 4: Answer
Figure 5 is S T □ / V O / X, which is the third option figure. The second option figure has V and X swapped.""", trick=r"All six symbols move one step along the same ring of places each time.")
S[19] = dict(raw=r"""Step 1: Count the triangles
The figures have 1, 3, 5 and 7 triangles: +2 each time.
Step 2: Next count
\( 7 + 2 = 9 \) triangles in figure 5.
Step 3: Check the arrangement
Triangles alternate pointing down and up (▽ ▲ ▽ ▲ …) and fill rows of four from the top left. Nine triangles give two full rows of four and one ▽ in the third row.
Step 4: Answer
The first option figure has exactly 4 + 4 + 1 = 9 triangles in this pattern; the others have 10, 12 and 8.""", trick=r"1, 3, 5, 7 → 9 triangles, filled four to a row.")
S[20] = dict(raw=r"""Step 1: Read the letters as a ring
Read clockwise: top row left to right, then bottom-right, then bottom-left. Figure 1 gives A B C D E F.
Step 2: Track the change
Figure 2 reads B C D E F A, figure 3 reads C D E F A B, figure 4 reads D E F A B C: the ring moves one step each time.
Step 3: Next figure
Figure 5 should read E F A B C D: top row E F A B, bottom-right C, bottom-left D.
Step 4: Answer
The second option figure (E F A B with D left and C right below) matches. The third option figure swaps C and D.""", trick=r"Six letters move one step clockwise each time → E F A B / D C.")
