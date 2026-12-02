S = {}
S[1] = dict(raw=r"""Step 1: Compare neighbouring terms
−108 ÷ −54 = 2, −216 ÷ −108 = 2, −432 ÷ −216 = 2: each term is double the one before it.
Step 2: Confirm the rule on the later terms
−864 × 2 = −1728 and −1728 × 2 = −3456 ✓, so the rule holds right up to the last given term.
Step 3: Find the missing term
Next term = −3456 × 2 = −6912.
Step 4: Reject the others
−3456 just repeats the last term, −10368 is −3456 × 3 and −20736 is −3456 × 6; none of them continues the doubling.""", trick=r"Every term × 2 → −3456 × 2 = −6912.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: D, F, H, J, L, N, P, ?. Second letters: W, C, I, O, U, A, G, ?.
Step 2: Rule for the first letters
D (4) → F (6) → H (8) → J (10) → L (12) → N (14) → P (16) is +2 each time, so the next first letter is P + 2 = R (18).
Step 3: Rule for the second letters
W (23) → C (23 + 6 − 26 = 3) → I (9) → O (15) → U (21) → A (21 + 6 − 26 = 1) → G (7) is +6 each time, so the next one is G + 6 = M (13).
Step 4: Answer
The missing term is RM. RN has the wrong second letter, and PJ and QM have the wrong first letter.""", trick=r"First letters +2, second letters +6 → P + 2 = R, G + 6 = M.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: U, Y, ?, G, K, O, S, W. Second letters: E, J, ?, T, Y, D, I, N.
Step 2: Rule for the first letters
G (7) → K (11) → O (15) → S (19) → W (23) is +4 each time. Going forward from Y (25): 25 + 4 − 26 = 3 = C, and C + 4 = G ✓.
Step 3: Rule for the second letters
T (20) → Y (25) → D (25 + 5 − 26 = 4) → I (9) → N (14) is +5 each time. From J (10): 10 + 5 = 15 = O, and O + 5 = T ✓.
Step 4: Answer
The missing term is CO. AQ and FO have the wrong first letter, and CN has the wrong second letter.""", trick=r"First letters +4, second letters +5 → Y + 4 = C, J + 5 = O.")
S[4] = dict(raw=r"""Step 1: Find the common difference
1026 − 956 = 70, 1096 − 1026 = 70, 1166 − 1096 = 70.
Step 2: Confirm the rule on the later terms
1236 − 1166 = 70, 1306 − 1236 = 70 and 1376 − 1306 = 70 ✓.
Step 3: Find the missing first term
First term = 956 − 70 = 886.
Step 4: Check
886 + 70 = 956 ✓. 876 and 866 are too small and 896 is too large to give 956.""", trick=r"Constant +70 → 956 − 70 = 886.")
S[5] = dict(raw=r"""Step 1: Find the common difference
1092 − 967 = 125, 1217 − 1092 = 125, 1342 − 1217 = 125.
Step 2: Confirm the rule on the later terms
1467 − 1342 = 125, 1592 − 1467 = 125 and 1717 − 1592 = 125 ✓.
Step 3: Find the missing first term
First term = 967 − 125 = 842.
Step 4: Check
842 + 125 = 967 ✓. 839, 840 and 841 each fall short of 967 by 1 to 3.""", trick=r"Constant +125 → 967 − 125 = 842.")
S[6] = dict(raw=r"""Step 1: Note the fixed gaps
Facing north, left and right are the reader's left and right. T _ P (P is two places right of T), R _ Q (Q is two places right of R) and R _ _ S (S is three places right of R).
Step 2: Place R
R needs three places to its right for S, so R is at position 1 or 2 of the five seats.
Step 3: Test both cases
If R = 1, then Q = 3 and S = 4, leaving seats 2 and 5 for T and P, which are three apart, not two ✗. If R = 2, then Q = 4 and S = 5, leaving seats 1 and 3: T = 1, P = 3 ✓.
Step 4: Read the right end
The order from left to right is T, R, P, Q, S, so S sits at the right end.""", trick=r"R needs room for S three places right → R second, S at the right end.")
S[7] = dict(raw=r"""Step 1: Set up the row in the persons' own left and right
Take the right end as position E. Q is second from the right, so Q = E − 1. M is seven places right of S, so M = S + 7.
Step 2: Place M using Q
Exactly two people between Q and M means they are 3 places apart. M cannot be to the right of Q (only one place is left there), so M = Q − 3 = E − 4.
Step 3: Place S, O and R
S = M − 7 = E − 11. One person between S and O on S's right gives O = S + 2 = E − 9. O is fourth to the right of R, so R = O − 4 = E − 13.
Step 4: Count eight places right of O
E − 9 + 8 = E − 1, which is Q's position.""", trick=r"Fix the right end first: Q = E − 1, M = E − 4, S = E − 11, O = E − 9 → O + 8 = Q.")
S[8] = dict(raw=r"""Step 1: Set up the row in the persons' own left and right
B is at the right end, call it position E. Exactly three people between B and N means N = E − 4.
Step 2: Place C and P
C is sixth to the left of N, so C = E − 4 − 6 = E − 10. Two people between C and P on C's right gives P = C + 3 = E − 7.
Step 3: Place L
C is second to the right of L, so L = C − 2 = E − 12.
Step 4: Count five places right of L
E − 12 + 5 = E − 7, which is P's position.""", trick=r"From the right end: N = E − 4, C = E − 10, P = E − 7, L = E − 12 → L + 5 = P.")
S[9] = dict(raw=r"""Step 1: Find the good apples
Good apples = 20 − 4 = 16.
Step 2: Write the fraction
Good apples as a fraction of the total = \( \dfrac{16}{20} = \dfrac{4}{5} \).
Step 3: Convert to a percentage
\( \dfrac{4}{5} \times 100 = 80\% \).
Step 4: Check
Rotten apples = \( \dfrac{4}{20} \times 100 = 20\% \), and 80% + 20% = 100% ✓.""", trick=r"Rotten 4 of 20 = 20% → good = 80%.")
S[10] = dict(raw=r"""Step 1: Find the rule in the first pair
8586 − 8548 = 38.
Step 2: Confirm it with the last pair
5473 − 5435 = 38 ✓, so the rule is "add 38".
Step 3: Apply it to the third number
1104 + 38 = 1142.
Step 4: Reject the others
1138 adds 34, 1140 adds 36 and 1146 adds 42; only 1142 adds exactly 38.""", trick=r"Second = first + 38 → 1104 + 38 = 1142.")
S[11] = dict(raw=r"""Step 1: Read the direction of the relation
The missing number must relate to 6993 the way 5191 relates to 5231 (and 8759 relates to 8799).
Step 2: Find the rule
5231 − 5191 = 40 and 8799 − 8759 = 40, so each fourth (or sixth) number is the third (or fifth) number + 40.
Step 3: Apply it backwards
? + 40 = 6993, so ? = 6993 − 40 = 6953.
Step 4: Check
6953 + 40 = 6993 ✓; 6950, 6952 and 6955 would give 6990, 6992 and 6995.""", trick=r"Pairs differ by +40 → 6993 − 40 = 6953.")
S[12] = dict(raw=r"""Step 1: Compare LEAK with MHYF letter by letter
L (12) → M (13) is +1, E (5) → H (8) is +3, A (1) → Y (25) is −2, K (11) → F (6) is −5.
Step 2: Confirm with RAFT → SDDO
R → S is +1, A → D is +3, F → D is −2, T → O is −5 ✓. The pattern is +1, +3, −2, −5.
Step 3: Code FIFE
F (6) + 1 = G, I (9) + 3 = L, F (6) − 2 = D, E (5) − 5 = 0 → wraps back to Z (26).
Step 4: Answer
FIFE → GLDZ.""", trick=r"Position-wise shifts +1, +3, −2, −5 → F I F E → G L D Z.")
S[13] = dict(raw=r"""Step 1: First letters
R (18) → P (16) → N (14) → L (12) is −2 each time, so next is J (10).
Step 2: Second letters
B (2) → Z (2 − 2 + 26 = 26) → X (24) → V (22) is −2 each time, so next is T (20).
Step 3: Numbers
504 → 476 → 448 → 420 is −28 each time, so next is 420 − 28 = 392.
Step 4: Answer
The missing term is JT392. KU392 and JU390 break the letter rules, and JT390 has the wrong number.""", trick=r"Both letters −2, number −28 → JT392.")
S[14] = dict(raw=r"""Step 1: Letters
First and third letters: A, B, C, D, E, F (+1). Middle letters should run Z, Y, X, W, V, U (−1).
Step 2: Numbers
10 × 1.5 = 15, 15 × 1.5 = 22.5, 22.5 × 1.5 = 33.75, 33.75 × 1.5 = 50.625, 50.625 × 1.5 = 75.9375.
Step 3: Spot the faulty term
The fifth term should be EVE50.625, but the series shows EWE50.60: the middle letter repeats W and the number is wrong.
Step 4: Answer
EWE50.60 is the wrong term; AZA10, BYB15 and CXC22.5 all fit both rules.""", trick=r"Middle letter falls Z → U; number × 1.5 → fifth term should be EVE50.625.")
S[15] = dict(raw=r"""Step 1: First letters
D, G, J, M, P, S is +3 each time ✓.
Step 2: Second and third letters
Second letters W, T, Q, N, ?, H should fall by 3: W, T, Q, N, K, H. Third letters F, I, L, O, ?, U should rise by 3: F, I, L, O, R, U.
Step 3: Numbers
20, 40, 80, 160, ?, 640 doubles each time, so the fifth number should be 320.
Step 4: Answer
The fifth term should be PKR320, but the series shows PLS330, so PLS330 is wrong.""", trick=r"+3 / −3 / +3 letters and × 2 numbers → fifth term must be PKR320.")
S[16] = dict(raw=r"""Step 1: Use the angle formula
Angle between the hands = \( \left| 30H - \dfrac{11}{2}M \right| \), with H = 10.
Step 2: Set up the equation
\( 300 - \dfrac{11}{2}M = 165 \Rightarrow \dfrac{11}{2}M = 135 \).
Step 3: Solve for the minutes
\( M = \dfrac{135 \times 2}{11} = \dfrac{270}{11} \approx 24.5 \) minutes, i.e. about 10:25.
Step 4: Check the other case
\( 300 - \dfrac{11}{2}M = -165 \) gives \( M = \dfrac{930}{11} \approx 84.5 \), which is past 11 AM, so 10:25 is the only answer.""", trick=r"30H − 5.5M = 165 → 300 − 165 = 135 → 135 ÷ 5.5 ≈ 24.5 min → about 10:25.")
S[17] = dict(raw=r"""Step 1: Find how much the watch must make up
It is 5 minutes slow, i.e. 5 × 60 = 300 seconds behind.
Step 2: Find the rate of gain
It gains 10 seconds every hour.
Step 3: Time needed
\( \dfrac{300}{10} = 30 \) hours.
Step 4: Clock time
30 hours after 12 AM (midnight) = 24 hours + 6 hours → 6:00 AM of the next day.""", trick=r"300 s ÷ 10 s per hour = 30 h → 12 AM + 30 h = 6:00 AM.")
S[18] = dict(raw=r"""Step 1: Follow the four corner symbols
Figure 1 has △ top-left, ● top-right, □ bottom-right, ▼ bottom-left. In figure 2 every symbol has moved one corner clockwise (▼ top-left, △ top-right, ● bottom-right, □ bottom-left), and figures 3 and 4 continue the same move.
Step 2: Place the corner symbols in figure 5
One more clockwise move from figure 4 (● top-left, □ top-right, ▼ bottom-right, △ bottom-left) gives △ top-left, ● top-right, □ bottom-right, ▼ bottom-left — the same as figure 1.
Step 3: Follow the shaded quarter of the circle
It moves top-left → bottom-left → bottom-right → top-right, a quarter turn anticlockwise each time, so in figure 5 it returns to the top-left.
Step 4: Match
Only one option has △ top-left, ● top-right, ▼ bottom-left, □ bottom-right with the top-left quarter shaded; the others have the corner symbols in the wrong places.""", trick=r"Corners rotate clockwise, shading rotates anticlockwise → after 4 steps the figure repeats figure 1.")
S[19] = dict(raw=r"""Step 1: Follow the line
The line turns 45° anticlockwise each step: vertical → slanting down to the right → horizontal → slanting up to the right → vertical again in figure 5.
Step 2: Count the squares and triangles
Squares: 1, 2, 3, 4 → 5 next. Triangles: 5, 4, 3, 2 → 1 next.
Step 3: Find the side of each group
The squares start on the right of the line and turn with it (right → upper right → top → upper left), so in figure 5 they are on the left; the triangle is on the right.
Step 4: Match
The answer has a vertical line with five squares on its left and one triangle on its right; the others have two triangles, the wrong sides, or a slanting line.""", trick=r"Line turns 45° anticlockwise; squares +1, triangles −1 → vertical line, 5 squares left, 1 triangle right.")
S[20] = dict(raw=r"""Step 1: Count the triangles
1, 1, 2, 2 → the count goes up by one after every two figures, so figure 5 has 3 triangles.
Step 2: Follow the shading
Black, white, black, white → the colour alternates, so figure 5 is black.
Step 3: Combine
Figure 5 = three black triangles, all pointing down like the rest.
Step 4: Match
Only one option has three black triangles; the others are all white or mixed black and white.""", trick=r"Count 1, 1, 2, 2, 3; colour black, white, black, white, black → three black triangles.")
