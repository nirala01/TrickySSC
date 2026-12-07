S = {}
S[1] = dict(raw=r"""Step 1: Find the differences
−837 → −833 → −829 is +4 each time; −821 → −817 → −813 → −809 is also +4 each time.
Step 2: Fix the rule
The series rises by 4 at every step.
Step 3: Find the term that breaks the rule
After −829 the next term should be \( -829 + 4 = -825 \), but the series shows −824.
Step 4: Check
\( -825 + 4 = -821 \) ✓, which matches the next given term. So −824 is the wrong term; the correct term is −825.""", trick=r"Constant +4: −837, −833, −829, −825 (not −824), −821 …")
S[2] = dict(raw=r"""Step 1: Test the first pair
\( 87 \times 3 = 261 \) and \( 261 - 3 = 258 \) ✓.
Step 2: Test the later terms
\( 2310 \times 3 - 3 = 6927 \) ✓ and \( 6927 \times 3 - 3 = 20778 \) ✓. So the rule is ×3 − 3.
Step 3: Find the missing term
\( 258 \times 3 - 3 = 774 - 3 = 771 \).
Step 4: Check
\( 771 \times 3 - 3 = 2313 - 3 = 2310 \) ✓. The missing term is 771.""", trick=r"Each term = previous × 3 − 3 → 258 × 3 − 3 = 771.")
S[3] = dict(raw=r"""Step 1: Write the letter positions
Q = 17, S = 19, ?, Y = 25, C = 3, E = 5, I = 9, K = 11, O = 15.
Step 2: Find the gaps
Y → C is +4 (25 + 4 = 29 − 26 = 3), C → E is +2, E → I is +4, I → K is +2, K → O is +4. The gaps alternate +2, +4.
Step 3: Find the missing letter
Q → S is +2, so S → ? must be +4: \( 19 + 4 = 23 \) = W.
Step 4: Check
W → Y is +2 ✓ (23 + 2 = 25). The series Q, S, W, Y, C, E, I, K, O follows +2, +4 alternately. The missing letter is W.""", trick=r"Gaps +2, +4 alternately → S + 4 = W.")
S[4] = dict(raw=r"""Step 1: Split each term
First letters: Z, C, F, I, L, O, ?, U. Second letters: Q, W, C, I, O, U, ?, G.
Step 2: Rule for the first letters
Z (26) → C (29 − 26 = 3) → F (6) → I (9) → L (12) → O (15): +3 each time. So the first letter is O + 3 = R (18).
Step 3: Rule for the second letters
Q (17) → W (23) → C (29 − 26 = 3) → I (9) → O (15) → U (21): +6 each time. So the second letter is U + 6 = 27 − 26 = 1 = A.
Step 4: Check
RA → next term: R + 3 = U ✓ and A + 6 = G ✓, giving UG. The missing term is RA.""", trick=r"First letters +3, second letters +6 → O + 3 = R, U + 6 = A → RA.")
S[5] = dict(raw=r"""Step 1: Write the clues
D has the minimum runs. B and C are both more than F but less than E: F < B, F < C, B < E, C < E.
Step 2: Place D
D is the lowest of all, so D < F.
Step 3: Build the order
E > (B and C) > F > D. B and C can be in either order, but both stay between E and F.
Step 4: Find the top scorer
E is more than B and C, and they are more than F and D. So E has scored the maximum runs.""", trick=r"E > B, C > F > D → E is at the top.")
S[6] = dict(raw=r"""Step 1: Read the 'only' clues
"L is less than only O" → O is first and L is second. "P is more than only Q" → Q is last (6th) and P is 5th.
Step 2: Place N and M
Third and fourth places are left for N and M. N is more than M, so N is 3rd and M is 4th.
Step 3: Write the full order
O > L > N > M > P > Q.
Step 4: Count
Companies with more sales than M: O, L and N — that is 3 companies.""", trick=r"'Less than only O' → 2nd; 'more than only Q' → 5th; N > M → M is 4th → 3 above M.")
S[7] = dict(raw=r"""Step 1: Count the letters of TERRESTRIAL
T × 2, E × 2, R × 3, S × 1, I × 1, A × 1, L × 1. There is no D in the word.
Step 2: Check ALERTS and LITERS
ALERTS needs A, L, E, R, T, S — all present ✓. LITERS needs L, I, T, E, R, S — all present ✓.
Step 3: Check EASIER
EASIER needs E twice, A, S, I, R — the word has two E's, so it can be formed ✓.
Step 4: Check RELATED
RELATED needs a D (and also two E's and an L, A, T, R). TERRESTRIAL has no D, so RELATED cannot be formed.""", trick=r"Look for a letter not in the given word: TERRESTRIAL has no D → RELATED.")
S[8] = dict(raw=r"""Step 1: Note the positions in the first figure
Left: T, top: L, right: triangle, bottom: circle.
Step 2: Compare with the second figure
Left: circle, top: T, right: L, bottom: triangle. T moved left → top, L moved top → right, the triangle moved right → bottom and the circle moved bottom → left. Every element moves one place clockwise.
Step 3: Apply the rule to the third figure
Third figure: left T, top A, right M, bottom C. After one clockwise move: left C, top T, right A, bottom M.
Step 4: Match the options
Only the figure with T at the top, C on the left, A on the right and M at the bottom fits; it is the third figure.""", trick=r"Every element shifts one place clockwise → T top, A right, M bottom, C left.")
S[9] = dict(raw=r"""Step 1: Study DK400 → CL372
D (4) − 1 = C (3); K (11) + 1 = L (12); \( 400 - 28 = 372 \).
Step 2: Check with JF178 → IG150
J (10) − 1 = I (9); F (6) + 1 = G (7); \( 178 - 28 = 150 \) ✓. Rule: first letter −1, second letter +1, number −28.
Step 3: Apply to RU128
R (18) − 1 = Q (17); U (21) + 1 = V (22); \( 128 - 28 = 100 \).
Step 4: Answer
The cluster is QV100.""", trick=r"−1 / +1 / −28 → RU128 → QV100.")
S[10] = dict(raw=r"""Step 1: Study the letters of BQR → USC
Reverse BQR to get RQB. Then R (18) + 3 = U (21), Q (17) + 2 = S (19), B (2) + 1 = C (3) → USC.
Step 2: Study the number and check with RFS200 → VHS300
\( 120 \times 1.5 = 180 \). Reverse RFS → SFR; S + 3 = V, F + 2 = H, R + 1 = S → VHS ✓, and \( 200 \times 1.5 = 300 \) ✓.
Step 3: Apply to AKT60
Reverse AKT → TKA. T (20) + 3 = W (23), K (11) + 2 = M (13), A (1) + 1 = B (2) → WMB. Number: \( 60 \times 1.5 = 90 \).
Step 4: Answer
The cluster is WMB90.""", trick=r"Reverse the letters, then +3, +2, +1; number × 1.5 → TKA → WMB, 60 → 90.")
S[11] = dict(raw=r"""Step 1: Common start
All five words begin with "inexp". Compare the letters after it: inexpE-, inexpE-, inexpE-, inexpR-, inexpE-.
Step 2: Inexpressible goes last
"inexpr" comes after "inexpe", so Inexpressible (4) is last.
Step 3: Order the "inexpe-" words
Next letters: inexpeD-ient, inexpeN-sive, inexpeR-ience, inexpeR-t. D < N < R, so Inexpedient (3), then Inexpensive (2).
Step 4: Experience or expert?
"inexperi-" vs "inexpert": I comes before T, so Inexperience (1) comes before Inexpert (5). Order: 3, 2, 1, 5, 4.""", trick=r"inexpeD < inexpeN < inexpeRI < inexpeRT < inexpR → 32154.")
S[12] = dict(raw=r"""Step 1: Study 78 → −241
\( 78 - 319 = -241 \).
Step 2: Check with 162 → −157
\( 162 - 319 = -157 \) ✓. So the rule is: subtract 319.
Step 3: Apply to 223
\( 223 - 319 = -96 \).
Step 4: Answer
The missing number is −96.""", trick=r"Second = first − 319 → 223 − 319 = −96.")
S[13] = dict(raw=r"""Step 1: Study CURIA → FYQFV
C → F (+3), U → Y (+4), R → Q (−1), I → F (−3), A → V (−5, going back past A to Z).
Step 2: Check with DALES → GEKBN
D → G (+3), A → E (+4), L → K (−1), E → B (−3), S → N (−5) ✓.
Step 3: Apply to APNEA
A + 3 = D, P + 4 = T, N − 1 = M, E − 3 = B, A − 5 = V.
Step 4: Answer
APNEA is coded as DTMBV.""", trick=r"+3, +4, −1, −3, −5 letter by letter → DTMBV.")
S[14] = dict(raw=r"""Step 1: First letters
P (16), ?, L (12), J (10), H (8): −2 each time, so the missing first letter is N (14).
Step 2: Second letters
C (3), ?, Y (25), W (23), U (21): −2 each time; C − 2 = 1 = A. So the second letter is A.
Step 3: Numbers
356, ?, 300, 272, 244: −28 each time, so \( 356 - 28 = 328 \).
Step 4: Check
NA328 → N − 2 = L ✓, A − 2 = Y ✓, \( 328 - 28 = 300 \) ✓. The missing term is NA328.""", trick=r"Letters −2, −2; number −28 → NA328.")
S[15] = dict(raw=r"""Step 1: First letters
D, ?, F, G, H: +1 each time, so the missing first letter is E.
Step 2: Second and third letters
A, ?, C, D, E → B; S, ?, U, V, W → T. So the letters are EBT.
Step 3: Numbers
106, ?, 288, 379, 470: \( 379 - 288 = 91 \) and \( 470 - 379 = 91 \), so the step is +91: \( 106 + 91 = 197 \).
Step 4: Check
\( 197 + 91 = 288 \) ✓. The missing term is EBT197.""", trick=r"Each letter +1, number +91 → EBT197.")
S[16] = dict(raw=r"""Step 1: Find how fast the clock runs
It loses 15 minutes every hour, so in 1 real hour it shows only 45 minutes (\( \dfrac{3}{4} \) hour).
Step 2: Time shown on the clock in 10 real hours
\( 10 \times \dfrac{3}{4} = 7.5 \) hours, that is 7 hours 30 minutes.
Step 3: Find when it was set right
The clock shows 5 PM after moving 7 h 30 min, so it was set right at 5:00 PM − 7 h 30 min = 9:30 AM.
Step 4: Actual time now
Real time = 9:30 AM + 10 hours = 7:30 PM.""", trick=r"Clock gains only 7.5 h in 10 h → real time is 2.5 h ahead of 5 PM → 7:30 PM.")
S[17] = dict(raw=r"""Step 1: Centre symbol
The circle in the middle shows a horizontal line, then a vertical line, then horizontal, then vertical. So the fifth figure must have a horizontal line (⊖).
Step 2: Small squares — what changes
From figure 1 to 2 only the top-left square flips its slash; from 2 to 3 only the middle-left square flips; from 3 to 4 only the bottom-left square flips. The square that flips moves one place anticlockwise round the border each time.
Step 3: Next change
After top-left, middle-left and bottom-left, the next square to flip is bottom-middle. In figure 4 it shows "\" (like N), so in figure 5 it shows "/" (like Z). All other squares stay as in figure 4.
Step 4: Match the options
Fifth figure: top row / / \, middle row / ⊖ \, bottom row \ / /. Only the second figure has the ⊖ centre with exactly this pattern.""", trick=r"Centre line alternates (— | — | —); one square flips each time, moving anticlockwise → bottom-middle flips next.")
S[18] = dict(raw=r"""Step 1: Count the dots
Figure 1 has 1 dot, figure 2 has 2, figure 3 has 3, figure 4 has 4. The fifth figure must have 5 dots.
Step 2: See where the dots sit
Each figure is divided by a line, and the dots are in one part: top (triangle), left (circle), bottom (pentagon), right (rectangle). The dotted part turns 90° anticlockwise each time.
Step 3: Next position
After top → left → bottom → right, the dotted part comes back to the top. So the 5 dots must be in the upper (smaller) part of the triangle.
Step 4: Match the options
First figure: dots at the top but 6 dots ✗. Second and third figures: dots in the lower part ✗. Fourth figure: 5 dots in the upper part ✓.""", trick=r"Dots 1 → 2 → 3 → 4 → 5; dotted part goes top, left, bottom, right, top → 5 dots at the top.")
S[19] = dict(raw=r"""Step 1: Take the ages in the ratio
Let the ages be 15x and 8x years.
Step 2: Use the difference
\( 15x - 8x = 7x = 14 \Rightarrow x = 2 \).
Step 3: Elder student's age
\( 15x = 15 \times 2 = 30 \) years.
Step 4: Check
Younger = \( 8 \times 2 = 16 \) years; \( 30 - 16 = 14 \) ✓ and \( 30 : 16 = 15 : 8 \) ✓. The elder student is 30 years old.""", trick=r"Ratio gap 7 parts = 14 → 1 part = 2 → 15 parts = 30.")
S[20] = dict(raw=r"""Step 1: Take the ages in the ratio
Present age of P = 14x, age at marriage = 11x.
Step 2: Use the 12-year gap
\( 14x - 11x = 3x = 12 \Rightarrow x = 4 \). So P is 56 now and was 44 at marriage.
Step 3: Son's present age
\( \dfrac{1}{4} \times 44 = 11 \) years.
Step 4: Age after 3 years
\( 11 + 3 = 14 \) years.""", trick=r"3 parts = 12 → 1 part = 4 → marriage age 44 → son 11 → after 3 years 14.")
