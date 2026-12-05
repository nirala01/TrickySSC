S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first (BODMAS)
\( 39 + 16 = 55 \).
Step 2: Multiply
\( 55 \times 2 = 110 \).
Step 3: Add and subtract from left to right
\( 49 + 86 = 135 \), \( 135 - 58 = 77 \), \( 77 + 110 = 187 \).
Step 4: Finish
\( 187 - 47 = 140 \).""", trick=r"Bracket → multiply → left to right: \( 77 + 110 - 47 = 140 \).")
S[42] = dict(raw=r"""Step 1: Bracket and division first
\( 19 \times 1 = 19 \) and \( 37 \div 1 = 37 \).
Step 2: Rewrite the expression
\( 88 + 26 - 19 + 37 + 32 - 28 + 14 \).
Step 3: Add all the positive terms
\( 88 + 26 + 37 + 32 + 14 = 197 \).
Step 4: Subtract the negative terms
\( 197 - 19 - 28 = 150 \).""", trick=r"Positives 197 − negatives 47 = 150.")
S[43] = dict(raw=r"""Step 1: One-day work of A and B
A does \( \dfrac{1}{10} \) and B does \( \dfrac{1}{15} \) per day. Together: \( \dfrac{1}{10} + \dfrac{1}{15} = \dfrac{3 + 2}{30} = \dfrac{1}{6} \).
Step 2: Work done in 3 days together
\( 3 \times \dfrac{1}{6} = \dfrac{1}{2} \), so half the work is left.
Step 3: Time B takes for the rest
\( \dfrac{1}{2} \div \dfrac{1}{15} = 7.5 \) days.
Step 4: Total time
\( 3 + 7.5 = 10.5 \) days. So B takes 7.5 days and the whole work takes 10.5 days.""", trick=r"LCM 30: A = 3, B = 2 units/day; 3 days → 15 units; B does the other 15 in 7.5 days → total 10.5.")
S[44] = dict(raw=r"""Step 1: Milk fraction in each mixture
First: \( \dfrac{3}{4} \); second: \( \dfrac{5}{8} \); required: \( \dfrac{4}{6} = \dfrac{2}{3} \).
Step 2: Use alligation
First − required \( = \dfrac{3}{4} - \dfrac{2}{3} = \dfrac{1}{12} \); required − second \( = \dfrac{2}{3} - \dfrac{5}{8} = \dfrac{1}{24} \).
Step 3: Form the ratio
First to second \( = \dfrac{1}{24} : \dfrac{1}{12} = 1 : 2 \).
Step 4: Check
Mix 1 L of the first and 2 L of the second: milk \( = \dfrac{3}{4} + \dfrac{10}{8} = 2 \) L out of 3 L, i.e. \( \dfrac{2}{3} \) ✓.""", trick=r"Alligation on milk fractions \( \dfrac{3}{4}, \dfrac{5}{8} \) about \( \dfrac{2}{3} \) → \( 1 : 2 \).")
S[45] = dict(raw=r"""Step 1: Work done in the first 5 hours
8 pumps fill the tank in 15 hours, so in 5 hours they fill \( \dfrac{5}{15} = \dfrac{1}{3} \) of it. \( \dfrac{2}{3} \) is left.
Step 2: Rate with 12 pumps
One pump fills \( \dfrac{1}{8 \times 15} = \dfrac{1}{120} \) per hour, so 12 pumps fill \( \dfrac{12}{120} = \dfrac{1}{10} \) per hour.
Step 3: Time for the remaining part
\( \dfrac{2}{3} \div \dfrac{1}{10} = \dfrac{20}{3} \approx 6.67 \) hours.
Step 4: Total time
\( 5 + 6.67 = 11.67 \) hours.""", trick=r"Pump-hours: total \( 8 \times 15 = 120 \); used 40, left 80 ÷ 12 = 6.67 h → 11.67 h.")
S[46] = dict(raw=r"""Step 1: Change the mixed numbers to improper fractions
\( 4\dfrac{1}{3} = \dfrac{13}{3} \) and \( 4\dfrac{1}{2} = \dfrac{9}{2} \).
Step 2: Bring all four to the denominator 6
\( \dfrac{13}{3} = \dfrac{26}{6} \), \( \dfrac{14}{3} = \dfrac{28}{6} \), \( \dfrac{9}{2} = \dfrac{27}{6} \), \( \dfrac{29}{6} \).
Step 3: Compare the numerators
\( 29 \gt 28 \gt 27 \gt 26 \).
Step 4: Write the descending order
\( \dfrac{29}{6} \gt \dfrac{14}{3} \gt 4\dfrac{1}{2} \gt 4\dfrac{1}{3} \).""", trick=r"Denominator 6: 29, 28, 27, 26 → \( \dfrac{29}{6}, \dfrac{14}{3}, 4\dfrac{1}{2}, 4\dfrac{1}{3} \).")
S[47] = dict(raw=r"""Step 1: Estimate the middle number
The cube root of 9177 is a little above 20 (\( 20^3 = 8000 \), \( 21^3 = 9261 \)), so the middle odd number is near 21.
Step 2: Try 19, 21, 23
\( 19 \times 21 = 399 \).
Step 3: Multiply by the third number
\( 399 \times 23 = 9177 \) ✓.
Step 4: Answer
The numbers are 19, 21 and 23, so the largest is 23.""", trick=r"Last digit 7 and \( \sqrt[3]{9177} \approx 21 \) → 19 × 21 × 23 → largest 23.")
S[48] = dict(raw=r"""Step 1: List the odd numbers from 121 to 139 that are not multiples of 5
121, 123, 127, 129, 131, 133, 137, 139.
Step 2: Remove the composite numbers
\( 121 = 11^2 \), \( 123 = 3 \times 41 \), \( 129 = 3 \times 43 \), \( 133 = 7 \times 19 \).
Step 3: The primes left
127, 131, 137, 139 (none is divisible by 2, 3, 5, 7 or 11).
Step 4: Add them
\( 127 + 131 + 137 + 139 = 534 \).""", trick=r"Primes 120–140: 127, 131, 137, 139 → sum 534.")
S[49] = dict(raw=r"""Step 1: Use the identity
\( (a + b)^2 - (a - b)^2 = 4ab \).
Step 2: Put a = 380 and b = 120
\( 4 \times 380 \times 120 \).
Step 3: Regroup to match the options
\( 4 \times 380 \times 120 = (2 \times 380) \times (2 \times 120) = 760 \times 240 \).
Step 4: Check by direct working
\( 500^2 - 260^2 = 250000 - 67600 = 182400 \) and \( 760 \times 240 = 182400 \) ✓.""", trick=r"\( (a+b)^2 - (a-b)^2 = 4ab = 2a \times 2b = 760 \times 240 \).")
S[50] = dict(raw=r"""Step 1: Area of the whole park
\( 10 \times 10 = 100 \) sq cm.
Step 2: Side of the inner square
The path is 2 cm wide on every side, so the inner side is \( 10 - 2 \times 2 = 6 \) cm.
Step 3: Area of the inner square
\( 6 \times 6 = 36 \) sq cm.
Step 4: Area of the path
\( 100 - 36 = 64 \) sq cm.""", trick=r"Path inside a square: \( a^2 - (a - 2w)^2 = 100 - 36 = 64 \).")
S[51] = dict(raw=r"""Step 1: Write the formula
Area of a rectangle \( = \text{length} \times \text{breadth} \).
Step 2: Put in the values
\( 5 \times 7 \).
Step 3: Multiply
\( 5 \times 7 = 35 \).
Step 4: Answer
The area is 35 sq cm.""", trick=r"Area = l × b = \( 5 \times 7 = 35 \).")
S[52] = dict(raw=r"""Step 1: Use the perimeter formula
\( 2(l + b) = 40 \), so \( l + b = 20 \).
Step 2: Find the breadth
\( b = 20 - 12 = 8 \) cm.
Step 3: Find the area
\( 12 \times 8 = 96 \) sq cm.
Step 4: Check
\( 2(12 + 8) = 40 \) ✓.""", trick=r"Half the perimeter = 20 → b = 8 → area \( 12 \times 8 = 96 \).")
S[53] = dict(raw=r"""Step 1: Use the sum-of-squares formula
\( 1^2 + 2^2 + \ldots + n^2 = \dfrac{n(n + 1)(2n + 1)}{6} \).
Step 2: Sum up to 50
\( \dfrac{50 \times 51 \times 101}{6} = 42925 \).
Step 3: Sum up to 20
\( \dfrac{20 \times 21 \times 41}{6} = 2870 \).
Step 4: Subtract
\( 42925 - 2870 = 40055 \).""", trick=r"Sum from 21 to 50 = S(50) − S(20) = 42925 − 2870 = 40055.")
S[54] = dict(raw=r"""Step 1: Total expenditure for 5 days
\( 5 \times 150 = ₹750 \).
Step 2: Total for the first 4 days
\( 100 + 155 + 70 + 200 = ₹525 \).
Step 3: Expenditure on the 5th day
\( 750 - 525 = ₹225 \).
Step 4: Check
\( \dfrac{525 + 225}{5} = 150 \) ✓.""", trick=r"Total − known = \( 750 - 525 = 225 \).")
S[55] = dict(raw=r"""Step 1: Total age of the boys
\( 12 \times 15 = 180 \) years.
Step 2: Total age of the girls
\( 8 \times 10 = 80 \) years.
Step 3: Combined total and count
\( 180 + 80 = 260 \) years for \( 12 + 8 = 20 \) children.
Step 4: Combined average
\( \dfrac{260}{20} = 13 \) years.""", trick=r"Weighted average: \( \dfrac{12 \times 15 + 8 \times 10}{20} = 13 \).")
S[56] = dict(raw=r"""Step 1: Find 60% of 800
\( \dfrac{60}{100} \times 800 = 480 \).
Step 2: Find 30% of this
\( \dfrac{30}{100} \times 480 = 144 \).
Step 3: Reduce by it
\( 480 - 144 = 336 \).
Step 4: Shortcut check
30% less means 70% of it: \( 0.7 \times 480 = 336 \) ✓.""", trick=r"\( 800 \times 0.6 \times 0.7 = 336 \).")
S[57] = dict(raw=r"""Step 1: Cost price and selling price of one article
CP \( = \dfrac{197}{25} \), SP \( = \dfrac{197}{30} \). SP is less than CP, so there is a loss.
Step 2: Loss on one article
\( \dfrac{197}{25} - \dfrac{197}{30} = 197 \times \dfrac{6 - 5}{150} = \dfrac{197}{150} \).
Step 3: Ratio of loss to SP
\( \dfrac{197}{150} \div \dfrac{197}{30} = \dfrac{30}{150} = \dfrac{1}{5} \).
Step 4: Answer
Loss to SP \( = 1 : 5 \).""", trick=r"Same ₹197 buys 25 and sells 30 → CP to SP of one \( = 30 : 25 = 6 : 5 \) → loss to SP \( = 1 : 5 \).")
S[58] = dict(raw=r"""Step 1: Time for the whole tank
The pipe empties the full tank in 36 minutes.
Step 2: Time is proportional to the part emptied
Time for \( \dfrac{1}{4} \) of the tank \( = \dfrac{1}{4} \times 36 \).
Step 3: Calculate
\( \dfrac{36}{4} = 9 \) minutes.
Step 4: Answer
It empties one-fourth of the tank in 9 minutes.""", trick=r"\( \dfrac{1}{4} \times 36 = 9 \) minutes.")
S[59] = dict(raw=r"""Step 1: Total work in man-hours
R1: \( 18 \times 6 = 108 \) hours. R2: \( 12 \times 9 = 108 \) hours. Both need 108 hours alone.
Step 2: Combined rate
Each does \( \dfrac{1}{108} \) of the work per hour; together \( \dfrac{2}{108} = \dfrac{1}{54} \) per hour.
Step 3: Hours needed together
54 hours.
Step 4: Days at 6 hours a day
\( \dfrac{54}{6} = 9 \) days.""", trick=r"Both need 108 h alone → together 54 h → \( 54 \div 6 = 9 \) days.")
S[60] = dict(raw=r"""Step 1: Write the condition
Let the numbers be x and y: \( 0.06x + 0.04y = 2(0.02x + 0.05y) \).
Step 2: Expand the right side
\( 0.06x + 0.04y = 0.04x + 0.10y \).
Step 3: Collect like terms
\( 0.02x = 0.06y \), so \( x = 3y \).
Step 4: Ratio
\( x : y = 3 : 1 \).""", trick=r"\( 6x + 4y = 4x + 10y \) → \( 2x = 6y \) → \( 3 : 1 \).")
