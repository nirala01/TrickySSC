S = {}
S[1] = dict(raw=r"""Step 1: Look at the known terms
−32, −28, −24, −20 and then −12, −8, −4: each term is 4 more than the one before.
Step 2: Fix the rule
The series goes up by +4 at every step.
Step 3: Find the missing term
From −20: \( -20 + 4 = -16 \). Going back from −12: \( -12 - 4 = -16 \).
Step 4: Check
−20 → −16 → −12 → −8: every difference is +4 ✓. The missing term is −16.""", trick=r"+4 each time → −20 + 4 = −16.")
S[2] = dict(raw=r"""Step 1: Test multiplication by 3
\( -2 \times 3 = -6 \), and the next term is −7, so subtract 1. \( -7 \times 3 = -21 \), and the next term is −23, so subtract 2.
Step 2: Find the full rule
\( -23 \times 3 - 3 = -72 \), \( -72 \times 3 - 1 = -217 \): the rule is ×3 and then subtract 1, 2, 3 in turn.
Step 3: Find the missing term
After −1 comes −2: \( -217 \times 3 - 2 = -651 - 2 = -653 \).
Step 4: Check the remaining terms
\( -653 \times 3 - 3 = -1962 \) ✓ and \( -1962 \times 3 - 1 = -5887 \) ✓. The missing term is −653.""", trick=r"×3 then −1, −2, −3 repeating → −217 × 3 − 2 = −653.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
Y = 25, S = 19, M = 13, then ?, A = 1, U = 21, O = 15, I = 9.
Step 2: Find the gaps
Y → S → M: −6 each time. U → O → I: also −6.
Step 3: Find the missing letter
\( 13 - 6 = 7 \), which is G. Then G (7) − 6 = 1 = A ✓.
Step 4: Check the wrap-around
A (1) − 6 = −5, and \( -5 + 26 = 21 \) = U ✓. The missing term is G.""", trick=r"−6 each time (wrap past A) → M − 6 = G.")
S[4] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: ?, U, Y, C, G, K, O, S. Second letters: ?, I, O, U, A, G, M, S.
Step 2: Rule for the first letters
U (21) → Y (25) → C (29 − 26 = 3) → G (7): +4 each time. Going back, U − 4 = Q (17).
Step 3: Rule for the second letters
I (9) → O (15) → U (21) → A (27 − 26 = 1): +6 each time. Going back, I − 6 = C (3).
Step 4: Answer
The missing term is QC. QA breaks the second-letter rule, while PF and NC break the first-letter rule.""", trick=r"First letters +4, second letters +6 → work backwards from UI → QC.")
S[5] = dict(raw=r"""Step 1: Place the trio
K sits between M and L, so the block is M K L or L K M.
Step 2: Place N
N is second to the right of L. If the block were L K M, N would land on M's seat — impossible. So the block is M K L and N is two seats to the right of L.
Step 3: Build the row
The row of 5 (left to right) is M, K, L, A, N; A fills the only empty seat between L and N.
Step 4: Count
Only N sits to the right of A, so the answer is 1.""", trick=r"M K L _ N → A is fourth → one boy (N) to his right.")
S[6] = dict(raw=r"""Step 1: Place the top two
L is less than only O, so O is first and L is second.
Step 2: Place the bottom two
P is more than only Q, so Q is last (sixth) and P is fifth.
Step 3: Place N and M
N and M take the third and fourth places, and N > M, so N is third and M is fourth.
Step 4: Count
Order: O > L > N > M > P > Q. Companies with less sales than N are M, P and Q — 3 companies.""", trick=r"O > L > N > M > P > Q → three below N.")
S[7] = dict(raw=r"""Step 1: Place the tallest three
O is the tallest. M is shorter than only Q and O, so Q is second and M is third.
Step 2: Remaining boys
N, P and R take the fourth, fifth and sixth places.
Step 3: Use the second clue
P is taller than R but shorter than N, so N > P > R.
Step 4: Answer
Order: O > Q > M > N > P > R. The shortest boy is R.""", trick=r"O > Q > M > N > P > R → R shortest.")
S[8] = dict(raw=r"""Step 1: R and S
R is the son of S.
Step 2: Q and R
Q is the sister of R, so Q is also a child of S — a daughter of S.
Step 3: P and Q
P is the husband of Q, so P is the husband of S's daughter.
Step 4: Answer
The husband of one's daughter is one's son-in-law. So P is the son-in-law of S.""", trick=r"Daughter's husband = son-in-law.")
S[9] = dict(raw=r"""Step 1: Shortest word first
"Mid" is a prefix of every other word, so it comes first (5).
Step 2: Compare the fourth letter
Ignoring the hyphen, Mid-day reads "midday": the fourth letters are d (Mid-day, Middle), s (Midst) and w (Midwife).
Step 3: Break the tie between Mid-day and Middle
Fifth letters: a (midday) before l (middle), so Mid-day (1) comes before Middle (2).
Step 4: Final order
Mid, Mid-day, Middle, Midst, Midwife → 5, 1, 2, 4, 3.""", trick=r"Mid first; then d-words (midda < middl), then s, then w → 51243.")
S[10] = dict(raw=r"""Step 1: All words start with "Lu"
Compare the third letter: b (Lubricate), c (Luck, Lucrative), d (Ludicrous), g (Luggage).
Step 2: Place Lubricate first
b comes before c, d and g, so Lubricate (2) is first.
Step 3: Break the tie between Luck and Lucrative
Fourth letters: k (Luck) before r (Lucrative), so Luck (1) comes before Lucrative (3).
Step 4: Final order
Lubricate, Luck, Lucrative, Ludicrous, Luggage → 2, 1, 3, 4, 5.""", trick=r"b < c < d < g; luck before lucrative (k < r) → 21345.")
S[11] = dict(raw=r"""Step 1: First pair
\( 2971 - 2941 = 30 \).
Step 2: Second pair
\( 9731 - 9701 = 30 \). The rule is: second number = first number + 30.
Step 3: Apply the rule
\( 8877 + 30 = 8907 \).
Step 4: Check the other options
8910 (+33), 8905 (+28) and 8909 (+32) do not follow +30. The answer is 8907.""", trick=r"+30 in both pairs → 8877 + 30 = 8907.")
S[12] = dict(raw=r"""Step 1: Check the numbers
820, 701, 582, 463, 344, 225: each falls by 119 — no error here.
Step 2: Check the first letters
Y, W, T, S, Q, O. The rule −2 gives Y, W, U, S, Q, O — the third letter should be U, not T.
Step 3: Check the second letters
Z, V, Q, N, J, F. The rule −4 gives Z, V, R, N, J, F — the third letter should be R, not Q.
Step 4: Answer
Both letters of the third term are off, so TQ582 is wrong; it should be UR582.""", trick=r"Letters −2 and −4, numbers −119 → third term should be UR582.")
S[13] = dict(raw=r"""Step 1: Check the numbers
1, 2, 4, 8, 16, 32: ×2 each time — no error.
Step 2: Check the first letters
P, S, W, Y, B, E. The rule +3 gives P, S, V, Y, B, E — the third letter should be V.
Step 3: Check the second and third letters
Second: C, G, L, O, S, W; rule +4 gives C, G, K, O, S, W — should be K. Third: S, P, N, J, G, D; rule −3 gives S, P, M, J, G, D — should be M.
Step 4: Answer
All three letters of WLN4 break the rules, so WLN4 is the wrong term; it should be VKM4.""", trick=r"+3, +4, −3 on the letters, ×2 on the number → VKM4, not WLN4.")
S[14] = dict(raw=r"""Step 1: First letters
M, L, K, ?, I: −1 each time → J.
Step 2: Second letters
A, Y, W, ?, S: −2 each time (A − 2 wraps to Y) → U.
Step 3: Third letters
L, I, F, ?, Z: −3 each time → C. Check: C (3) − 3 = 0 → Z (26) ✓.
Step 4: Numbers
\( 5 \times 1.5 = 7.5 \), \( 7.5 \times 1.5 = 11.25 \), \( 11.25 \times 1.5 = 16.875 \), and \( 16.875 \times 1.5 = 25.3125 \) ✓. The missing term is JUC16.875.""", trick=r"−1, −2, −3 on the letters, ×1.5 on the number → JUC16.875.")
S[15] = dict(raw=r"""Step 1: Use the angle formula
The angle between the hands at H hours M minutes is \( \left| 30H - \dfrac{11}{2}M \right| \).
Step 2: Set the angle to zero at H = 3
\( 30 \times 3 - \dfrac{11}{2}M = 0 \Rightarrow \dfrac{11}{2}M = 90 \).
Step 3: Solve for M
\( M = \dfrac{180}{11} = 16\dfrac{4}{11} \approx 16.36 \) minutes.
Step 4: Answer
The hands overlap at about 3:16 AM.""", trick=r"Overlap after H o'clock at \( \dfrac{60H}{11} \) min → \( \dfrac{180}{11} \approx 16 \) min → 3:16.")
S[16] = dict(raw=r"""Step 1: Time passed
From 9 PM on 29 June to 9 PM on 30 June is 24 hours.
Step 2: Total loss
The clock loses 20 seconds every hour: \( 24 \times 20 = 480 \) seconds.
Step 3: Convert
\( 480 \div 60 = 8 \) minutes.
Step 4: Time shown
A slow clock shows less time: 9:00:00 PM − 8 minutes = 8:52:00 PM.""", trick=r"24 h × 20 s = 8 min slow → 8:52:00.")
S[17] = dict(raw=r"""Step 1: Track the arrow
The arrow moves clockwise around the triangle by half a side each time: top-left corner, middle of the top side, top-right corner, middle of the right side.
Step 2: Arrow in figure 5
The next half-step reaches the bottom corner, so the arrow must point up at the bottom corner.
Step 3: Track the letters
The small symbol outside the triangle in each figure goes inside the triangle in the next figure as its mirror image (left and right swapped): p becomes q, and 2 and j appear reversed.
Step 4: Choose the figure
So figure 5 has the arrow at the bottom corner and a reversed u (its tail now on the left) inside. The figure with n inside shows u turned upside down, not its mirror image, and the two figures with a side arrow are wrong.""", trick=r"Arrow moves clockwise half a side; outside letter goes inside as its mirror image.")
S[18] = dict(raw=r"""Step 1: Read each figure as three rows
Figure 1: F G / L H / K J. Figure 2: K J / F G / L H — the bottom row has moved to the top.
Step 2: Next change
Figure 3: J K / G F / H L — the rows stay in place but each row is reversed (left and right letters swap).
Step 3: The two changes alternate
Figure 4: H L / J K / G F — again the bottom row moves to the top. So figure 5 must reverse every row of figure 4.
Step 4: Build figure 5
Reversing H L / J K / G F gives L H / K J / F G. The figure with G F in the bottom row reverses only two rows, and the other two figures put letters in wrong rows.""", trick=r"Shift down, reverse, shift down, reverse → L H / K J / F G.")
S[19] = dict(raw=r"""Step 1: Track the digit 2
2 is top-left in figure 1, top-right in figure 2, bottom-right in figure 3 and bottom-left in figure 4: it moves one place clockwise each time.
Step 2: Check the other digits
3 goes top-right → bottom-right → bottom-left → top-left, and 5 and 4 move the same way: all four digits turn one place clockwise each step.
Step 3: Apply one more clockwise turn
Figure 4 is 3 | 4 over 2 | 5. Turning it clockwise: 2 goes to top-left, 3 to top-right, 4 to bottom-right, 5 to bottom-left.
Step 4: Choose the figure
Figure 5 is 2 | 3 over 5 | 4 — the same as figure 1, since four turns make a full circle. The figure with 3 | 2 on top and the ones with 4 | 5 or 2 | 4 below do not match.""", trick=r"Digits turn one place clockwise each step → four turns bring back figure 1.")
S[20] = dict(raw=r"""Step 1: Track one letter
A is top-left in figure 1, top-right in figure 2, bottom-right in figure 3 and bottom-left in figure 4.
Step 2: Fix the rule for the letters
All four letters move one corner clockwise each time (R, K and B follow the same path).
Step 3: Apply one more step
From figure 4 (R K / A B), one clockwise turn puts A top-left, R top-right, K bottom-right and B bottom-left.
Step 4: Choose the figure
The symbol in the centre changes every time and all options show ×, so the corners decide: A R over B K. The other three figures have the letters in wrong corners.""", trick=r"Letters move one corner clockwise → back to A R / B K.")
