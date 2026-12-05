S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first (BODMAS)
\( 29 + 19 = 48 \).
Step 2: Multiply
\( 48 \times 2 = 96 \).
Step 3: Add and subtract from left to right
\( 61 + 84 = 145 \), \( 145 - 49 = 96 \), \( 96 + 96 = 192 \).
Step 4: Final subtraction
\( 192 - 83 = 109 \).""", trick=r"Bracket → × → left-to-right: 145 − 49 + 96 − 83 = 109.")
S[42] = dict(raw=r"""Step 1: Solve the bracket and the division
\( 18 \times 1 = 18 \) and \( 39 \div 3 = 13 \).
Step 2: Rewrite the expression
\( 71 + 27 - 34 + 18 + 13 + 21 \).
Step 3: Add and subtract from left to right
\( 71 + 27 = 98 \), \( 98 - 34 = 64 \), \( 64 + 18 = 82 \).
Step 4: Finish
\( 82 + 13 + 21 = 116 \).""", trick=r"Do ÷ first (39 ÷ 3 = 13), then 98 − 34 + 18 + 13 + 21 = 116.")
S[43] = dict(raw=r"""Step 1: Find the total work in man-days and woman-days
Work = \( 8 \times 12 = 96 \) man-days = \( 12 \times 18 = 216 \) woman-days.
Step 2: Compare a man and a woman
\( 96 \text{ men} = 216 \text{ women} \Rightarrow 1 \text{ man} = \dfrac{216}{96} = 2.25 \) women.
Step 3: Convert the new team into women
\( 4 \) men + \( 6 \) women = \( 4 \times 2.25 + 6 = 15 \) women.
Step 4: Find the days
\( \dfrac{216}{15} = 14.4 \) days.""", trick=r"Total work 216 woman-days; 4 men + 6 women = 15 women → 216 ÷ 15 = 14.4.")
S[44] = dict(raw=r"""Step 1: Separate whole parts and fractions
Whole parts: \( 3 + 33 + 333 + 3333 + 33333 \) (5 terms). Fractions: \( \dfrac{1}{3} + \dfrac{1}{15} + \dfrac{1}{35} + \dfrac{1}{63} + \dfrac{1}{99} \).
Step 2: Add the whole parts
\( 3 + 33 + 333 + 3333 + 33333 = 37035 \).
Step 3: Telescope the fractions
The denominators are \( 1 \times 3, 3 \times 5, 5 \times 7, 7 \times 9, 9 \times 11 \), and \( \dfrac{1}{n(n+2)} = \dfrac{1}{2}\left(\dfrac{1}{n} - \dfrac{1}{n+2}\right) \). So the sum is \( \dfrac{1}{2}\left(1 - \dfrac{1}{11}\right) = \dfrac{1}{2} \times \dfrac{10}{11} = \dfrac{5}{11} \).
Step 4: Combine
Total = \( 37035\dfrac{5}{11} \).""", trick=r"Whole parts 37035; fractions telescope to \( \dfrac{1}{2}(1 - \dfrac{1}{11}) = \dfrac{5}{11} \).")
S[45] = dict(raw=r"""Step 1: Multiply first (BODMAS)
\( 0.6 \times 0.2 = 0.12 \).
Step 2: Rewrite the expression
\( 0.12 + 0.85 - 0.75 \).
Step 3: Add
\( 0.12 + 0.85 = 0.97 \).
Step 4: Subtract
\( 0.97 - 0.75 = 0.22 \).""", trick=r"0.12 + (0.85 − 0.75) = 0.12 + 0.10 = 0.22.")
S[46] = dict(raw=r"""Step 1: Spot the identity
\( (a - b)^{3} = a^{3} - b^{3} - 3ab(a - b) \).
Step 2: Match the terms
With \( a = 50 \) and \( b = 20 \), \( a - b = 30 \), so the expression is \( 50^{3} - 20^{3} - 3 \times 50 \times 20 \times 30 \) — exactly the identity.
Step 3: Use the short form
Value = \( (50 - 20)^{3} = 30^{3} \).
Step 4: Calculate
\( 30^{3} = 27000 \). (Check: \( 125000 - 8000 - 90000 = 27000 \) ✓.)""", trick=r"\( a^{3} - b^{3} - 3ab(a - b) = (a - b)^{3} = 30^{3} = 27000 \).")
S[47] = dict(raw=r"""Step 1: Find the side from the perimeter
Perimeter = \( 4 \times \text{side} \), so side = \( \dfrac{28}{4} = 7 \) cm.
Step 2: Recall the diagonal formula
Diagonal of a square = \( \text{side} \times \sqrt{2} \) (from Pythagoras: \( \sqrt{7^{2} + 7^{2}} \)).
Step 3: Substitute
Diagonal = \( 7\sqrt{2} \) cm.
Step 4: Check
\( 7\sqrt{2} \approx 9.9 \) cm, a little more than the side, as it should be.""", trick=r"Side = 28 ÷ 4 = 7 → diagonal = \( 7\sqrt{2} \).")
S[48] = dict(raw=r"""Step 1: Find the side from the perimeter
Side = \( \dfrac{24}{4} = 6 \) cm.
Step 2: Recall the diagonal formula
Diagonal = \( \text{side} \times \sqrt{2} \), since \( \sqrt{6^{2} + 6^{2}} = \sqrt{72} = 6\sqrt{2} \).
Step 3: Substitute
Diagonal = \( 6\sqrt{2} \) cm.
Step 4: Check
\( (6\sqrt{2})^{2} = 72 = 36 + 36 \) ✓.""", trick=r"Side = 24 ÷ 4 = 6 → diagonal = \( 6\sqrt{2} \).")
S[49] = dict(raw=r"""Step 1: Count the odd numbers
The n-th odd number is \( 2n - 1 \). For \( 2n - 1 = 295 \), \( n = 148 \).
Step 2: Recall the formula
Sum of the first n odd numbers = \( n^{2} \).
Step 3: Apply it
Sum = \( 148^{2} \).
Step 4: Calculate
\( 148^{2} = 21904 \).""", trick=r"n = (295 + 1) ÷ 2 = 148 → sum = \( 148^{2} = 21904 \).")
S[50] = dict(raw=r"""Step 1: Total age of 14 teachers
\( 14 \times 45 = 630 \) years.
Step 2: New average and new total
New average = \( 45 + 2 = 47 \); total of 15 teachers = \( 15 \times 47 = 705 \).
Step 3: Age of the new teacher
\( 705 - 630 = 75 \) years.
Step 4: Quick check
New teacher = old average + (new count × rise) = \( 45 + 15 \times 2 = 75 \) ✓.""", trick=r"Newcomer = 45 + 15 × 2 = 75.")
S[51] = dict(raw=r"""Step 1: Total marks of 15 boys
\( 15 \times 55 = 825 \).
Step 2: Total marks of the remaining 13 boys
Average falls by 1 to 54: \( 13 \times 54 = 702 \).
Step 3: Sum of the highest and the lowest marks
\( 825 - 702 = 123 \).
Step 4: Their average
\( \dfrac{123}{2} = 61.5 \).""", trick=r"825 − 13 × 54 = 123 → 123 ÷ 2 = 61.5.")
S[52] = dict(raw=r"""Step 1: Write the numbers using the HCF
Numbers in the ratio \( 3 : 5 \) with HCF 18 are \( 3 \times 18 \) and \( 5 \times 18 \) (3 and 5 have no common factor).
Step 2: Find the numbers
\( 54 \) and \( 90 \).
Step 3: Add them
\( 54 + 90 = 144 \).
Step 4: Shortcut check
Sum = \( (3 + 5) \times 18 = 144 \) ✓.""", trick=r"Sum = (3 + 5) × HCF = 8 × 18 = 144.")
S[53] = dict(raw=r"""Step 1: Find when they ring together
They ring together after every LCM of 5, 10, 15, 20, 25, 30 seconds.
Step 2: Calculate the LCM
\( 5 = 5 \), \( 20 = 2^{2} \times 5 \), \( 25 = 5^{2} \), \( 30 = 2 \times 3 \times 5 \) → LCM = \( 2^{2} \times 3 \times 5^{2} = 300 \) s = 5 minutes.
Step 3: Count the intervals in 20 minutes
\( \dfrac{20}{5} = 4 \) intervals.
Step 4: Include the first ringing
\( 4 + 1 = 5 \) times.""", trick=r"LCM = 300 s = 5 min → 20 ÷ 5 + 1 = 5.")
S[54] = dict(raw=r"""Step 1: Take values from the ratio
The ratio of profit to SP is \( 3 : 8 \), so let profit = 3 and SP = 8.
Step 2: Find the cost price
CP = SP − profit = \( 8 - 3 = 5 \).
Step 3: Profit percentage on CP
\( \dfrac{3}{5} \times 100 = 60\% \).
Step 4: Answer
The profit percentage is 60 percent.""", trick=r"Profit to SP = \( 3 : 8 \) → CP = 5 → \( \dfrac{3}{5} = 60\% \).")
S[55] = dict(raw=r"""Step 1: Money left after spending
Let the money be x. After spending 30%, \( 0.7x \) is left.
Step 2: Money left after the deposit
He deposits 60% of \( 0.7x \), so 40% remains: \( 0.4 \times 0.7x = 0.28x \).
Step 3: Form the equation
\( 0.28x = 2100 \).
Step 4: Solve
\( x = \dfrac{2100}{0.28} = 7500 \), so he had ₹7500.""", trick=r"Remaining = 70% × 40% = 28% of x = 2100 → x = 7500.")
S[56] = dict(raw=r"""Step 1: Price of one article
CP of 1 article = \( \dfrac{197}{15} \); SP of 1 article = \( \dfrac{197}{12} \).
Step 2: Profit or loss on one article
SP > CP, so there is a profit: \( \dfrac{197}{12} - \dfrac{197}{15} = 197 \times \dfrac{5 - 4}{60} = \dfrac{197}{60} \).
Step 3: Form the ratio of profit to SP
\( \dfrac{197}{60} : \dfrac{197}{12} = \dfrac{1}{60} : \dfrac{1}{12} = 1 : 5 \).
Step 4: Answer
The ratio is \( 1 : 5 \).""", trick=r"Same amount buys 15 and sells 12 → CP to SP = \( 12 : 15 = 4 : 5 \) → profit 1, SP 5 → \( 1 : 5 \).")
S[57] = dict(raw=r"""Step 1: Take the total work as the LCM of 10, 20 and 40
Total work = 40 units. A does 4 units/day, B 2 units/day, C 1 unit/day.
Step 2: Work done in the first 4 days (all three)
\( (4 + 2 + 1) \times 4 = 28 \) units.
Step 3: Remaining work
\( 40 - 28 = 12 \) units.
Step 4: Time taken by C alone
\( \dfrac{12}{1} = 12 \) days.""", trick=r"40 units; (4 + 2 + 1) × 4 = 28 → 12 left ÷ 1 = 12 days.")
S[58] = dict(raw=r"""Step 1: They move towards each other
R and P start from opposite ends at the same time, so their speeds add up.
Step 2: Relative speed
\( 55 + 35 = 90 \) km/h.
Step 3: Time to meet
\( \text{Time} = \dfrac{540}{90} = 6 \) hours.
Step 4: Check
In 6 h R covers 330 km and P covers 210 km; \( 330 + 210 = 540 \) ✓.""", trick=r"Towards each other → add speeds: 540 ÷ 90 = 6 h.")
S[59] = dict(raw=r"""Step 1: Total parts of the alloy
\( 14 + 11 = 25 \) parts.
Step 2: Value of one part
\( \dfrac{275}{25} = 11 \) kg.
Step 3: Amount of A
\( 14 \times 11 = 154 \) kg.
Step 4: Check
B = \( 11 \times 11 = 121 \) kg; \( 154 + 121 = 275 \) ✓.""", trick=r"\( 275 \times \dfrac{14}{25} = 154 \) kg.")
S[60] = dict(raw=r"""Step 1: Write the incomes and P's saving
Incomes: P = 4x, Q = 9x. P saves \( \dfrac{1}{6} \times 4x = \dfrac{2x}{3} \), so P spends \( 4x - \dfrac{2x}{3} = \dfrac{10x}{3} \).
Step 2: Find Q's expenditure
Expenditures are in the ratio \( 3 : 5 \), so Q spends \( \dfrac{10x}{3} \times \dfrac{5}{3} = \dfrac{50x}{9} \).
Step 3: Find Q's saving
\( 9x - \dfrac{50x}{9} = \dfrac{81x - 50x}{9} = \dfrac{31x}{9} \).
Step 4: Ratio of savings
Savings of P to Q = \( \dfrac{2x}{3} : \dfrac{31x}{9} = \dfrac{6x}{9} : \dfrac{31x}{9} = 6 : 31 \).""", trick=r"Take x = 9: incomes 36, 81; P saves 6, spends 30 → Q spends 50, saves 31 → \( 6 : 31 \).")
