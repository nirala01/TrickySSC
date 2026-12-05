S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first (BODMAS)
\( 34 + 21 = 55 \).
Step 2: Multiply
\( 55 \times 2 = 110 \).
Step 3: Add and subtract from left to right
\( 86 + 57 = 143 \), \( 143 - 110 = 33 \), \( 33 + 63 = 96 \).
Step 4: Final subtraction
\( 96 - 19 = 77 \).""", trick=r"Bracket → × → left to right: 143 − 110 + 63 − 19 = 77.")
S[42] = dict(raw=r"""Step 1: Do the multiplication and division first
\( 22 \times 2 = 44 \) and \( 33 \div 3 = 11 \).
Step 2: Rewrite the expression
\( 89 - 47 + 44 + 11 + 28 - 14 \).
Step 3: Add and subtract from left to right
\( 89 - 47 = 42 \), \( 42 + 44 = 86 \), \( 86 + 11 = 97 \).
Step 4: Finish
\( 97 + 28 - 14 = 111 \).""", trick=r"× and ÷ first (44, 11), then 42 + 44 + 11 + 28 − 14 = 111.")
S[43] = dict(raw=r"""Step 1: Area of the first wall
\( 20 \times 15 = 300 \) m².
Step 2: Area of the second wall
\( 30 \times 20 = 600 \) m².
Step 3: Use direct proportion
\( \dfrac{T_2}{6} = \dfrac{600}{300} = 2 \Rightarrow T_2 = 12 \) hours.
Step 4: Check
Double the area needs double the time: \( 6 \times 2 = 12 \) hours.""", trick=r"Area doubles (300 → 600) → time doubles: 12 hours.")
S[44] = dict(raw=r"""Step 1: Write the two times
Original speed 40 km/h, new speed 50 km/h. Time at 40 km/h \( = \dfrac{d}{40} \), at 50 km/h \( = \dfrac{d}{50} \).
Step 2: Form the equation
\( \dfrac{d}{40} - \dfrac{d}{50} = 1 \).
Step 3: Solve
\( \dfrac{5d - 4d}{200} = 1 \Rightarrow d = 200 \) km.
Step 4: Check
\( \dfrac{200}{40} = 5 \) h and \( \dfrac{200}{50} = 4 \) h — exactly 1 hour less ✓.""", trick=r"d = (s₁ × s₂ × Δt) ÷ (s₂ − s₁) = 40 × 50 × 1 ÷ 10 = 200 km.")
S[45] = dict(raw=r"""Step 1: First replacement
Taking out 12 ml of 60 ml and adding water keeps \( \dfrac{60 - 12}{60} = \dfrac{4}{5} \) of the salt.
Step 2: Second replacement
Taking out 15 ml of 60 ml and adding water keeps \( \dfrac{60 - 15}{60} = \dfrac{3}{4} \) of the salt.
Step 3: Final concentration
\( 70\% \times \dfrac{4}{5} \times \dfrac{3}{4} = 70\% \times \dfrac{3}{5} = 42\% \).
Step 4: Check with amounts
Salt at the start \( = 42 \) ml; after step 1 \( = 33.6 \) ml; after step 2 \( = 33.6 \times \dfrac{3}{4} = 25.2 \) ml; \( \dfrac{25.2}{60} = 42\% \) ✓.""", trick=r"Final % = 70 × (48/60) × (45/60) = 70 × 0.8 × 0.75 = 42%.")
S[46] = dict(raw=r"""Step 1: Take a common denominator of 24
\( \dfrac{7}{12} = \dfrac{14}{24} \).
Step 2: Convert the options
\( \dfrac{2}{3} = \dfrac{16}{24} \), \( \dfrac{5}{8} = \dfrac{15}{24} \), \( \dfrac{11}{8} = \dfrac{33}{24} \), \( \dfrac{13}{24} \).
Step 3: Compare the numerators with 14
16, 15 and 33 are larger than 14; only 13 is smaller.
Step 4: Answer
\( \dfrac{13}{24} \) is less than \( \dfrac{14}{24} = \dfrac{7}{12} \), so \( \dfrac{13}{24} \) is the smaller fraction.""", trick=r"7/12 = 14/24; only 13/24 is below it.")
S[47] = dict(raw=r"""Step 1: Estimate the middle number
\( 4845^{1/3} \) is about 17, since \( 17 \times 17 \times 17 = 4913 \).
Step 2: Try the odd numbers around 17
\( 15 \times 17 \times 19 \).
Step 3: Multiply
\( 15 \times 17 = 255 \), \( 255 \times 19 = 4845 \) ✓.
Step 4: Answer
The numbers are 15, 17 and 19; the smallest is 15.""", trick=r"Last digit 5 → one number ends in 5; 15 × 17 × 19 = 4845.")
S[48] = dict(raw=r"""Step 1: Form the equation
\( x + x^{3} = 350 \).
Step 2: Estimate
\( 7^{3} = 343 \), which is very close to 350.
Step 3: Test x = 7
\( 7 + 343 = 350 \) ✓.
Step 4: Rule out the others
\( 8 + 512 = 520 \), \( 9 + 729 = 738 \), \( 12 + 1728 = 1740 \) — all too big. The number is 7.""", trick=r"Nearest cube below 350 is 343 = 7³; 7 + 343 = 350.")
S[49] = dict(raw=r"""Step 1: Pair the squares to use \( a^{2} - b^{2} = (a + b)(a - b) \)
\( (41^{2} - 29^{2}) + (38^{2} - 36^{2}) \).
Step 2: First pair
\( (41 + 29)(41 - 29) = 70 \times 12 = 840 \).
Step 3: Second pair
\( (38 + 36)(38 - 36) = 74 \times 2 = 148 \).
Step 4: Add
\( 840 + 148 = 988 \). Check: \( 1444 + 1681 - 841 - 1296 = 988 \) ✓.""", trick=r"(41² − 29²) + (38² − 36²) = 840 + 148 = 988.")
S[50] = dict(raw=r"""Step 1: Find the side
\( a^{2} = 36 \Rightarrow a = 6 \) cm.
Step 2: Perimeter formula
Perimeter of a square \( = 4a \).
Step 3: Calculate
\( 4 \times 6 = 24 \) cm.
Step 4: Answer
The perimeter is 24 cm.""", trick=r"Side = √36 = 6 → perimeter 4 × 6 = 24 cm.")
S[51] = dict(raw=r"""Step 1: Find the side
\( a^{2} = 144 \Rightarrow a = 12 \) cm.
Step 2: Diagonal formula
Diagonal of a square \( = a\sqrt{2} \).
Step 3: Calculate
\( 12\sqrt{2} \) cm.
Step 4: Check
Diagonal² \( = 2a^{2} = 288 \), and \( (12\sqrt{2})^{2} = 144 \times 2 = 288 \) ✓.""", trick=r"Side 12 → diagonal 12√2 cm.")
S[52] = dict(raw=r"""Step 1: Perimeter formula
Perimeter \( = 2(l + b) \).
Step 2: Put in the values
\( 2(12 + b) = 40 \).
Step 3: Solve
\( 12 + b = 20 \Rightarrow b = 8 \) cm.
Step 4: Check
\( 2(12 + 8) = 40 \) cm ✓.""", trick=r"l + b = 40 ÷ 2 = 20 → b = 20 − 12 = 8 cm.")
S[53] = dict(raw=r"""Step 1: Use the formula for the sum of squares
\( 1^{2} + 2^{2} + \ldots + n^{2} = \dfrac{n(n + 1)(2n + 1)}{6} \).
Step 2: Sum up to 25
\( \dfrac{25 \times 26 \times 51}{6} = 5525 \).
Step 3: Sum up to 10
\( \dfrac{10 \times 11 \times 21}{6} = 385 \).
Step 4: Subtract
\( 5525 - 385 = 5140 \).""", trick=r"Σ(1–25) − Σ(1–10) = 5525 − 385 = 5140.")
S[54] = dict(raw=r"""Step 1: Total for 5 days
\( 220 \times 5 = 1100 \).
Step 2: Total for the first 4 days
\( 220 + 175 + 185 + 190 = 770 \).
Step 3: Expenditure on the 5th day
\( 1100 - 770 = 330 \).
Step 4: Check
\( \dfrac{770 + 330}{5} = 220 \) ✓. He spent ₹330 on the 5th day.""", trick=r"5 × 220 − (220 + 175 + 185 + 190) = 1100 − 770 = 330.")
S[55] = dict(raw=r"""Step 1: Average of consecutive numbers
For 13 consecutive numbers the average is the middle (7th) number: \( x = a + 6 \).
Step 2: New set
The new numbers start at \( a + 7 \), so each number is 7 more than the matching number in the old set.
Step 3: New average
Adding 7 to every number adds 7 to the average: new average \( = x + 7 \).
Step 4: Check
New middle number \( = (a + 7) + 6 = a + 13 = x + 7 \) ✓.""", trick=r"Shift every number by 7 → average shifts by 7: x + 7.")
S[56] = dict(raw=r"""Step 1: Write "A percent of A"
\( \dfrac{A}{100} \times A = 729 \).
Step 2: Simplify
\( \dfrac{A^{2}}{100} = 729 \).
Step 3: Solve for \( A^{2} \)
\( A^{2} = 729 \times 100 = 72900 \).
Step 4: Check
\( A = 270 \), and 270% of 270 \( = 2.7 \times 270 = 729 \) ✓.""", trick=r"A² ÷ 100 = 729 → A² = 72900.")
S[57] = dict(raw=r"""Step 1: Take the ratio as amounts
Let SP \( = 13 \) and CP \( = 10 \) units.
Step 2: Profit
\( 13 - 10 = 3 \) units.
Step 3: Profit percentage
\( \dfrac{3}{10} \times 100 = 30\% \).
Step 4: Answer
The profit is 30 percent.""", trick=r"SP to CP is 13 to 10 → profit 3 on 10 = 30%.")
S[58] = dict(raw=r"""Step 1: Work done in man-days
\( 12 \times 10 = 120 \) man-days finish \( \dfrac{1}{2} \) of the work, so the whole work \( = 240 \) man-days.
Step 2: Work needed now
\( \dfrac{1}{3} \times 240 = 80 \) man-days.
Step 3: Men needed in 20 days
\( \dfrac{80}{20} = 4 \) men.
Step 4: Check with the formula
\( \dfrac{M_1 D_1}{W_1} = \dfrac{M_2 D_2}{W_2} \Rightarrow \dfrac{12 \times 10}{1/2} = \dfrac{M_2 \times 20}{1/3} \Rightarrow M_2 = 4 \) ✓.""", trick=r"Whole work = 240 man-days; 1/3 = 80 → 80 ÷ 20 = 4 men.")
S[59] = dict(raw=r"""Step 1: Time for B
A takes 5 times as long as B, and A takes 100 days, so B takes \( \dfrac{100}{5} = 20 \) days.
Step 2: One day's work of A and B together
\( \dfrac{1}{100} + \dfrac{1}{20} = \dfrac{1 + 5}{100} = \dfrac{6}{100} \). C works at the same rate as A and B together: \( \dfrac{6}{100} \) per day.
Step 3: All three together
\( \dfrac{6}{100} + \dfrac{6}{100} = \dfrac{12}{100} \) of the work per day.
Step 4: Days needed
\( \dfrac{100}{12} = \dfrac{25}{3} \) days \( = 8\dfrac{1}{3} \) days.""", trick=r"A + B = 6/100 per day, C the same → 12/100 → 25/3 days.")
S[60] = dict(raw=r"""Step 1: Split 300 in the ratio \( 3 : 2 \)
Boys \( = \dfrac{3}{5} \times 300 = 180 \), girls \( = 120 \).
Step 2: Add the new boys
\( 180 + 30 = 210 \).
Step 3: Check
Girls are unchanged at 120; new total \( = 330 \).
Step 4: Answer
There are now 210 boys in the school.""", trick=r"Boys = 3/5 × 300 = 180; + 30 = 210.")
