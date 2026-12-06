S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 38 + 17 = 55 \).
Step 2: Multiplication
\( 41 \times 2 = 82 \).
Step 3: Add and subtract from left to right
\( 87 - 43 = 44 \); \( 44 + 92 = 136 \); \( 136 - 55 = 81 \).
Step 4: Last addition
\( 81 + 82 = 163 \). The value is 163.""", trick=r"\( (87 + 92 + 82) - (43 + 55) = 261 - 98 = 163 \).")
S[42] = dict(raw=r"""Step 1: Find a + b and a − b
\( a + b = 2 + 5 = 7 \), \( a - b = 2 - 5 = -3 \).
Step 2: Powers
\( 7^{5} = 16807 \); \( (-3)^{3} = -27 \).
Step 3: Numerator
\( 16807 - (-27) = 16807 + 27 = 16834 \).
Step 4: Divide by 4ab
\( 4ab = 4 \times 2 \times 5 = 40 \); \( 16834 \div 40 = 420.85 \).""", trick=r"Watch the sign: \( -(-3)^{3} = +27 \) → \( 16834 \div 40 = 420.85 \).")
S[43] = dict(raw=r"""Step 1: Value of the given fraction
\( \dfrac{13}{24} \approx 0.5417 \).
Step 2: Convert the options
\( \dfrac{26}{51} \approx 0.5098 \), \( \dfrac{27}{50} = 0.54 \), \( \dfrac{25}{46} \approx 0.5435 \), \( \dfrac{7}{13} \approx 0.5385 \).
Step 3: Compare
Only 0.5435 is more than 0.5417.
Step 4: Cross-check by cross-multiplication
\( 25 \times 24 = 600 \) and \( 13 \times 46 = 598 \); since 600 > 598, \( \dfrac{25}{46} > \dfrac{13}{24} \).""", trick=r"Cross-multiply with \( \dfrac{13}{24} \): only 25 × 24 = 600 beats 13 × 46 = 598.")
S[44] = dict(raw=r"""Step 1: Numerator
\( 0.25 \times 0.25 = 0.0625 \); \( 0.0625 + 0.015 = 0.0775 \).
Step 2: Denominator
\( 0.2 \times 0.2 = 0.04 \); \( 0.04 + 0.01 = 0.05 \).
Step 3: Divide
\( \dfrac{0.0775}{0.05} = \dfrac{775}{500} \).
Step 4: Simplify
\( \dfrac{775}{500} = 1.55 \).""", trick=r"Multiply top and bottom by 10000: \( \dfrac{775}{500} = 1.55 \).")
S[45] = dict(raw=r"""Step 1: Divisibility rule of 9
The remainder on division by 9 equals the remainder of the digit sum.
Step 2: Digit sum
\( 1 + 2 + 0 + 0 = 3 \).
Step 3: Remainder
3 divided by 9 leaves remainder 3.
Step 4: Check
\( 9 \times 133 = 1197 \); \( 1200 - 1197 = 3 \) ✓.""", trick=r"Digit sum of 1200 = 3 → remainder 3.")
S[46] = dict(raw=r"""Step 1: Area of the park
\( 15 \times 15 = 225 \) sq cm.
Step 2: Inner square
The path is 3 cm wide on every side inside, so the inner side \( = 15 - 2 \times 3 = 9 \) cm.
Step 3: Area of the inner square
\( 9 \times 9 = 81 \) sq cm.
Step 4: Area of the path
\( 225 - 81 = 144 \) sq cm.""", trick=r"Path inside a square: \( 4w(a - w) = 4 \times 3 \times 12 = 144 \).")
S[47] = dict(raw=r"""Step 1: Use the perimeter
\( 2(l + b) = 50 \Rightarrow l + b = 25 \).
Step 2: Find the breadth
\( b = 25 - 15 = 10 \) cm.
Step 3: Area
\( 15 \times 10 = 150 \) sq cm.
Step 4: Answer
The area of the rectangle is 150 sq cm.""", trick=r"Half the perimeter 25 − 15 = 10 → 15 × 10 = 150.")
S[48] = dict(raw=r"""Step 1: Perimeter formula
\( 2(l + b) = 40 \).
Step 2: Sum of length and breadth
\( l + b = \dfrac{40}{2} = 20 \) cm.
Step 3: Check with the given length
\( b = 20 - 12 = 8 \) cm, and \( 2(12 + 8) = 40 \) ✓.
Step 4: Answer
The sum of length and breadth is 20 cm.""", trick=r"l + b is always half the perimeter → 20.")
S[49] = dict(raw=r"""Step 1: Rationalise x
\( x = \dfrac{(3 + \sqrt{8})^{2}}{9 - 8} = 9 + 8 + 6\sqrt{8} = 17 + 6\sqrt{8} \).
Step 2: Rationalise y
Similarly \( y = 17 - 6\sqrt{8} \).
Step 3: Use x + y and xy
\( x + y = 34 \) and \( xy = 1 \) (y is the reciprocal of x).
Step 4: Find x² + y²
\( x^{2} + y^{2} = (x + y)^{2} - 2xy = 34^{2} - 2 = 1156 - 2 = 1154 \).""", trick=r"x and y are reciprocals: \( x + y = 2(9 + 8) = 34 \) → \( 34^{2} - 2 = 1154 \).")
S[50] = dict(raw=r"""Step 1: Identify the series
31, 33, 35, …, 203 is an AP with first term 31 and common difference 2.
Step 2: Number of terms
\( n = \dfrac{203 - 31}{2} + 1 = 86 + 1 = 87 \).
Step 3: Sum formula
\( S = \dfrac{n}{2}(a + l) = \dfrac{87}{2}(31 + 203) = \dfrac{87}{2} \times 234 \).
Step 4: Calculate
\( 87 \times 117 = 10179 \).""", trick=r"Average term \( \dfrac{31 + 203}{2} = 117 \) × 87 terms = 10179.")
S[51] = dict(raw=r"""Step 1: Total of the three values
\( 3 \times 30 = 90 \).
Step 2: Write each value in terms of the third value c
First \( = \dfrac{c}{3} \), second \( = c - 15 \), third = c.
Step 3: Form the equation
\( \dfrac{c}{3} + c - 15 + c = 90 \Rightarrow \dfrac{7c}{3} = 105 \Rightarrow c = 45 \).
Step 4: First value
\( \dfrac{45}{3} = 15 \). Check: 15 + 30 + 45 = 90 ✓.""", trick=r"Test 15: third = 45, second = 30 → total 90 ✓.")
S[52] = dict(raw=r"""Step 1: LCM of 6, 10 and 12
\( 6 = 2 \times 3 \), \( 10 = 2 \times 5 \), \( 12 = 2^{2} \times 3 \) → LCM \( = 2^{2} \times 3 \times 5 = 60 \).
Step 2: Condition
The number + 30 must be a multiple of 60.
Step 3: Smallest such number
\( 60 - 30 = 30 \).
Step 4: Check
\( 30 + 30 = 60 \), which is divisible by 6, 10 and 12 ✓. The number is 30.""", trick=r"LCM 60 − 30 = 30.")
S[53] = dict(raw=r"""Step 1: Prime factors
\( 9 = 3^{2} \), \( 16 = 2^{4} \), \( 30 = 2 \times 3 \times 5 \), \( 24 = 2^{3} \times 3 \).
Step 2: LCM
\( 2^{4} \times 3^{2} \times 5 = 720 \).
Step 3: Add the remainder
Least number \( = 720 + 6 = 726 \).
Step 4: Check
\( 726 \div 9 = 80 \) rem 6, \( 726 \div 16 = 45 \) rem 6, \( 726 \div 30 = 24 \) rem 6, \( 726 \div 24 = 30 \) rem 6 ✓.""", trick=r"Same remainder → LCM + remainder = 720 + 6 = 726.")
S[54] = dict(raw=r"""Step 1: After the donation
He keeps \( 100\% - 30\% = 70\% \) of his income.
Step 2: After the bank deposit
He deposits half of the remainder, so \( 50\% \) of 70% = 35% of the income is left.
Step 3: Form the equation
\( 35\% \) of income = ₹3500.
Step 4: Income
Income \( = \dfrac{3500 \times 100}{35} = 10000 \), i.e. ₹10000.""", trick=r"\( 0.7 \times 0.5 = 0.35 \) → \( 3500 \div 0.35 = 10000 \) → ₹10000.")
S[55] = dict(raw=r"""Step 1: Take the ratio as values
Loss = 7 units, SP = 11 units.
Step 2: Find the CP
\( CP = SP + Loss = 11 + 7 = 18 \) units.
Step 3: Loss percent
\( \dfrac{7}{18} \times 100 \).
Step 4: Calculate
\( \dfrac{700}{18} \approx 38.89\% \).""", trick=r"Loss% = \( \dfrac{L}{L + SP} \times 100 = \dfrac{7}{18} \times 100 = 38.89\% \).")
S[56] = dict(raw=r"""Step 1: Take the ratio as values
Loss = 5 units, SP = 7 units.
Step 2: Find the CP
\( CP = 7 + 5 = 12 \) units.
Step 3: Loss percent
\( \dfrac{5}{12} \times 100 \).
Step 4: Calculate
\( \dfrac{500}{12} \approx 41.67\% \).""", trick=r"\( \dfrac{5}{5 + 7} = \dfrac{5}{12} = 41.67\% \).")
S[57] = dict(raw=r"""Step 1: Time for the full tank
80 minutes.
Step 2: Time for 25%
\( 25\% \) of 80 minutes \( = \dfrac{80}{4} = 20 \) minutes.
Step 3: Convert to seconds
\( 20 \times 60 = 1200 \) seconds.
Step 4: Answer
It fills 25% of the tank in 1200 seconds.""", trick=r"Quarter of 80 min = 20 min = 1200 s.")
S[58] = dict(raw=r"""Step 1: Original speed
\( \dfrac{12}{36} \) km per minute \( = \dfrac{12}{36} \times 60 = 20 \) km/h.
Step 2: New speed
\( 20 - 8 = 12 \) km/h.
Step 3: New time
\( \dfrac{12}{12} = 1 \) hour.
Step 4: Answer
1 hour = 60 minutes.""", trick=r"20 km/h → 12 km/h; 12 km at 12 km/h = 60 min.")
S[59] = dict(raw=r"""Step 1: Take CP = 100
Loss 25% → \( SP = 75 \).
Step 2: Discount
Discount \( = \dfrac{5}{9} \times 75 = \dfrac{125}{3} \).
Step 3: Marked price
\( MP = SP + Discount = 75 + \dfrac{125}{3} = \dfrac{350}{3} \).
Step 4: CP as a percent of MP
\( \dfrac{100}{350/3} \times 100 = \dfrac{300}{350} \times 100 = \dfrac{600}{7} \approx 85.71\% \).""", trick=r"\( SP : MP = 9 : 14 \) and \( CP : SP = 4 : 3 \) → \( CP : MP = 12 : 14 = 6 : 7 \) → 85.71%.")
S[60] = dict(raw=r"""Step 1: Marked price of one article
\( \dfrac{450}{600} = 0.75 \), i.e. ₹0.75.
Step 2: Selling price of one article
After 40% discount: \( 0.75 \times 0.6 = 0.45 \), i.e. ₹0.45.
Step 3: Selling price of 18000 articles
\( 18000 \times 0.45 = 8100 \), i.e. ₹8100.
Step 4: Check with the scale factor
18000 articles are 30 times 600; \( 450 \times 30 \times 0.6 = 8100 \) ✓.""", trick=r"\( 450 \times \dfrac{18000}{600} \times 0.6 = 450 \times 30 \times 0.6 = 8100 \) → ₹8100.")
