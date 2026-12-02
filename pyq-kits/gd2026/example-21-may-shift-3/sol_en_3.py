S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 27 + 14 = 41 \).
Step 2: Rewrite the expression
\( 92 + 38 - 41 + 76 - 35 + 19 \).
Step 3: Work from left to right
\( 92 + 38 = 130 \), \( 130 - 41 = 89 \), \( 89 + 76 = 165 \), \( 165 - 35 = 130 \), \( 130 + 19 = 149 \).
Step 4: Check by grouping
Plus terms: \( 92 + 38 + 76 + 19 = 225 \); minus terms: \( 41 + 35 = 76 \); \( 225 - 76 = 149 \) ✓.""", trick=r"Plus terms 225 − minus terms 76 = 149.")
S[42] = dict(raw=r"""Step 1: Bracket first
\( 36 \div 3 = 12 \).
Step 2: Multiplication next (BODMAS)
\( 24 \times 2 = 48 \).
Step 3: Rewrite the expression
\( 63 + 48 - 12 + 48 - 27 + 11 \).
Step 4: Add and subtract from left to right
\( 63 + 48 = 111 \), \( 111 - 12 = 99 \), \( 99 + 48 = 147 \), \( 147 - 27 = 120 \), \( 120 + 11 = 131 \).""", trick=r"Plus terms 63 + 48 + 48 + 11 = 170, minus terms 12 + 27 = 39 → 131.")
S[43] = dict(raw=r"""Step 1: Time at the original speed
\( \dfrac{240}{60} = 4 \) hours.
Step 2: New speed
25% more: \( 60 \times \dfrac{125}{100} = 75 \) km/h.
Step 3: Time at the new speed
\( \dfrac{240}{75} = 3.2 \) hours = 3 hours 12 minutes.
Step 4: Time saved
\( 4 - 3.2 = 0.8 \) hour \( = 0.8 \times 60 = 48 \) minutes.""", trick=r"Speed × 5/4 → time × 4/5: 4 h → 3.2 h, saving 0.8 h = 48 min.")
S[44] = dict(raw=r"""Step 1: Use a common denominator of 12
\( \dfrac{11}{12} \) is the target; write each option over 12.
Step 2: Work out each sum
\( \dfrac{1}{2} + \dfrac{1}{4} = \dfrac{6 + 3}{12} = \dfrac{9}{12} \); \( \dfrac{3}{4} + \dfrac{1}{4} = 1 = \dfrac{12}{12} \).
Step 3: The other two sums
\( \dfrac{1}{3} + \dfrac{7}{12} = \dfrac{4 + 7}{12} = \dfrac{11}{12} \) ✓; \( \dfrac{1}{6} + \dfrac{1}{2} = \dfrac{2 + 6}{12} = \dfrac{8}{12} \).
Step 4: Answer
Only \( \dfrac{1}{3} + \dfrac{7}{12} \) gives \( \dfrac{11}{12} \).""", trick=r"Convert everything to twelfths: 4/12 + 7/12 = 11/12.")
S[45] = dict(raw=r"""Step 1: First fraction
\( \dfrac{0.07}{0.35} = \dfrac{7}{35} = \dfrac{1}{5} = 0.2 \).
Step 2: Second fraction
\( \dfrac{0.021}{0.7} = \dfrac{21}{700} = 0.03 \).
Step 3: Subtract
\( 0.2 - 0.03 = 0.17 \).
Step 4: Check
\( 0.17 + 0.03 = 0.2 \) ✓, and \( 0.2 \times 0.35 = 0.07 \) ✓.""", trick=r"Shift the decimals together: 7/35 = 0.2, 21/700 = 0.03 → 0.17.")
S[46] = dict(raw=r"""Step 1: Formula
Diagonal of a square \( = \sqrt{a^2 + a^2} = a\sqrt{2} \) (Pythagoras theorem).
Step 2: Substitute a = 21
Diagonal \( = 21\sqrt{2} \) cm.
Step 3: Approximate value
\( 21 \times 1.414 \approx 29.7 \) cm.
Step 4: Check
\( (21\sqrt{2})^2 = 882 = 21^2 + 21^2 \) ✓. \( 21\sqrt{3} \) is the space diagonal of a cube, not of a square.""", trick=r"Square diagonal = side × √2.")
S[47] = dict(raw=r"""Step 1: Formula
Diagonal of a square \( = \sqrt{a^2 + a^2} = a\sqrt{2} \).
Step 2: Substitute a = 22
Diagonal \( = 22\sqrt{2} \) cm.
Step 3: Approximate value
\( 22 \times 1.414 \approx 31.1 \) cm.
Step 4: Check
\( (22\sqrt{2})^2 = 968 = 22^2 + 22^2 = 484 + 484 \) ✓.""", trick=r"Square diagonal = side × √2 → 22√2.")
S[48] = dict(raw=r"""Step 1: Number of terms
From 11 to 30: \( 30 - 11 + 1 = 20 \) terms.
Step 2: Sum formula for an AP
Sum \( = \dfrac{n}{2} \times (\text{first} + \text{last}) \).
Step 3: Substitute
\( \dfrac{20}{2} \times (11 + 30) = 10 \times 41 = 410 \).
Step 4: Check another way
\( (1 + 2 + \ldots + 30) - (1 + 2 + \ldots + 10) = 465 - 55 = 410 \) ✓.""", trick=r"10 pairs each adding to 41 → 410.")
S[49] = dict(raw=r"""Step 1: Number of terms
Even numbers from 16 to 96: \( \dfrac{96 - 16}{2} + 1 = 41 \) terms.
Step 2: Sum formula for an AP
Sum \( = \dfrac{n}{2} \times (\text{first} + \text{last}) \).
Step 3: Substitute
\( \dfrac{41}{2} \times (16 + 96) = 41 \times 56 = 2296 \).
Step 4: Check
The middle (21st) term is \( 16 + 20 \times 2 = 56 \), and \( 41 \times 56 = 2296 \) ✓.""", trick=r"41 terms × average 56 = 2296.")
S[50] = dict(raw=r"""Step 1: Original total
Total of 50 results \( = 50 \times N = 50N \).
Step 2: Subtract 4 from each result
Total falls by \( 50 \times 4 = 200 \): new total \( = 50N - 200 \).
Step 3: New average
\( \dfrac{50N - 200}{50} = N - 4 \).
Step 4: Rule to remember
Subtracting the same number from every value lowers the average by exactly that number.""", trick=r"Same change to every value → same change to the average: N − 4.")
S[51] = dict(raw=r"""Step 1: What we know
Only that the smallest number is 27 and the average is p; nothing fixes the other numbers.
Step 2: Test Statement I
Numbers 27, 33 give average \( \dfrac{27 + 33}{2} = 30 \), but 27, 37 give 32. So p need not be 30 — I is not always true.
Step 3: Test Statement II
With 27, 33 the largest is 33, not 54; with 27, 81 it is 81. So II is not always true.
Step 4: Conclude
Neither statement must hold, so neither I nor II is always correct.""", trick=r"One counter-example kills an “always” statement.")
S[52] = dict(raw=r"""Step 1: Prime factorise 180
\( 180 = 2^2 \times 3^2 \times 5 \).
Step 2: Formula for the number of factors
If \( N = p^a \times q^b \times r^c \), the number of factors is \( (a + 1)(b + 1)(c + 1) \).
Step 3: Substitute
\( (2 + 1)(2 + 1)(1 + 1) = 3 \times 3 \times 2 = 18 \).
Step 4: Check by pairing
1·180, 2·90, 3·60, 4·45, 5·36, 6·30, 9·20, 10·18, 12·15 → 9 pairs = 18 factors ✓.""", trick=r"Add 1 to each power and multiply: 3 × 3 × 2 = 18.")
S[53] = dict(raw=r"""Step 1: Use the LCM
A number divisible by both 9 and 3 must be divisible by \( \text{LCM}(9, 3) = 9 \).
Step 2: Largest two-digit number
99.
Step 3: Test it
\( 99 \div 9 = 11 \) and \( 99 \div 3 = 33 \) ✓.
Step 4: Reject the others
81 and 90 are multiples of 9 but smaller; 87 is not divisible by 9 (\( 8 + 7 = 15 \)).""", trick=r"Divisible by 9 ⇒ divisible by 3; largest 2-digit multiple of 9 = 99.")
S[54] = dict(raw=r"""Step 1: Write the condition
\( \dfrac{50}{100} \times SP = \dfrac{4}{5} \times CP \).
Step 2: Find the ratio
\( \dfrac{SP}{CP} = \dfrac{4}{5} \times 2 = \dfrac{8}{5} \).
Step 3: Take CP = 5, SP = 8
Profit \( = 8 - 5 = 3 \).
Step 4: Profit percentage
\( \dfrac{3}{5} \times 100 = 60\% \).""", trick=r"SP/CP = 0.8 ÷ 0.5 = 1.6 → 60% profit.")
S[55] = dict(raw=r"""Step 1: Cost price of 1 article
\( \dfrac{182}{10} = 18.2 \), i.e. ₹18.20.
Step 2: Selling price of 1 article
\( \dfrac{182}{12} = \dfrac{91}{6} \approx 15.17 \), i.e. about ₹15.17 — less than CP, so there is a loss.
Step 3: Loss on 1 article
Loss \( = \dfrac{182}{10} - \dfrac{182}{12} = 182 \times \dfrac{2}{120} = \dfrac{182}{60} \).
Step 4: Ratio of loss to CP
\( \dfrac{182}{60} \div \dfrac{182}{10} = \dfrac{10}{60} = \dfrac{1}{6} \), i.e. \( 1 : 6 \).""", trick=r"Same money buys 10 and sells 12 → loss/CP = (12 − 10)/12 = 1/6.")
S[56] = dict(raw=r"""Step 1: Find 190% of 110
\( \dfrac{190}{100} \times 110 = 209 \).
Step 2: Set up the equation
\( 540 - x = 209 \).
Step 3: Solve
\( x = 540 - 209 = 331 \).
Step 4: Check
\( 540 - 331 = 209 = 1.9 \times 110 \) ✓.""", trick=r"190% of 110 = 209; 540 − 209 = 331.")
S[57] = dict(raw=r"""Step 1: Take the tank as the LCM of 6, 8, 12 = 24 units
P1 fills \( \dfrac{24}{6} = 4 \) units/h, P2 fills \( \dfrac{24}{8} = 3 \) units/h, P3 empties \( \dfrac{24}{12} = 2 \) units/h.
Step 2: First 2 hours (P1 + P2)
\( (4 + 3) \times 2 = 14 \) units filled; \( 24 - 14 = 10 \) units left.
Step 3: All three pipes together
Net rate \( = 4 + 3 - 2 = 5 \) units/h, so the rest takes \( \dfrac{10}{5} = 2 \) hours.
Step 4: Total time
\( 2 + 2 = 4 \) hours.""", trick=r"Tank = 24 units: 14 in the first 2 h, then 10 ÷ 5 = 2 h → 4 h.")
S[58] = dict(raw=r"""Step 1: Total distance
\( 35 + 40 = 75 \) km.
Step 2: Same speed throughout
So speed \( = \dfrac{\text{total distance}}{\text{total time}} \).
Step 3: Substitute
\( \dfrac{75}{15} = 5 \) km/h.
Step 4: Check
\( \dfrac{35}{5} + \dfrac{40}{5} = 7 + 8 = 15 \) hours ✓.""", trick=r"75 km in 15 h → 5 km/h.")
S[59] = dict(raw=r"""Step 1: Take the parts
Alcohol \( = 4x \), water \( = 9x \).
Step 2: Use the difference
\( 9x - 4x = 5x = 25 \) litres → \( x = 5 \).
Step 3: Water
\( 9x = 9 \times 5 = 45 \) litres.
Step 4: Check
Alcohol \( = 20 \) litres; \( 45 - 20 = 25 \) ✓ and \( 20 : 45 = 4 : 9 \) ✓.""", trick=r"Difference 5 parts = 25 L → 1 part = 5 L → water = 45 L.")
S[60] = dict(raw=r"""Step 1: Number of ₹5 notes
\( \dfrac{575}{5} = 115 \) notes.
Step 2: Value of one ratio part
₹5 notes are 5 parts: \( \dfrac{115}{5} = 23 \) notes per part.
Step 3: Number of ₹2 notes
\( 7 \times 23 = 161 \) notes.
Step 4: Total notes
\( 161 + 115 = 276 \) (= 12 parts × 23 ✓).""", trick=r"115 notes = 5 parts → 1 part = 23 → total 12 × 23 = 276.")
