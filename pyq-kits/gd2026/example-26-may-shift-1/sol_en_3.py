S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 37 + 19 = 56 \).
Step 2: Multiply
\( 56 \times 2 = 112 \).
Step 3: Add and subtract from left to right
\( 66 + 28 = 94 \), \( 94 - 33 = 61 \), \( 61 + 112 = 173 \), \( 173 - 49 = 124 \).
Step 4: Answer
The value is 124.""", trick=r"Bracket, then ×, then ± → 61 + 112 − 49 = 124.")
S[42] = dict(raw=r"""Step 1: Bracket and division
\( 29 \div 1 = 29 \).
Step 2: Multiplication
\( 24 \times 1 = 24 \).
Step 3: Add and subtract from left to right
\( 73 + 24 + 29 = 126 \), \( 126 - 17 = 109 \), \( 109 + 46 = 155 \), \( 155 - 26 = 129 \).
Step 4: Answer
The value is 129.""", trick=r"73 + 24 + 29 − 17 + 46 − 26 = 129.")
S[43] = dict(raw=r"""Step 1: The bells ring together after the LCM of the intervals
\( 18 = 2 \times 3^{2} \), \( 24 = 2^{3} \times 3 \), \( 32 = 2^{5} \).
Step 2: Find the LCM
\( \text{LCM} = 2^{5} \times 3^{2} = 32 \times 9 = 288 \) minutes.
Step 3: Convert to hours
288 minutes = 4 hours 48 minutes.
Step 4: Add to the start time
3:00 PM + 4 h 48 min = 7:48 PM.""", trick=r"LCM(18, 24, 32) = 288 min = 4 h 48 min → 7:48 PM.")
S[44] = dict(raw=r"""Step 1: Both buses are back together after the LCM of 48 and 72
\( 48 = 2^{4} \times 3 \), \( 72 = 2^{3} \times 3^{2} \).
Step 2: Find the LCM
\( \text{LCM} = 2^{4} \times 3^{2} = 16 \times 9 = 144 \) minutes.
Step 3: Convert
144 minutes = 2 hours 24 minutes.
Step 4: Answer
They return together for the first time after 2 hours 24 minutes.""", trick=r"LCM(48, 72) = 144 min = 2 h 24 min.")
S[45] = dict(raw=r"""Step 1: Take a common denominator
LCM of 6, 8, 12 and 20 is 120.
Step 2: Convert each fraction
\( \dfrac{5}{6} = \dfrac{100}{120} \), \( \dfrac{7}{8} = \dfrac{105}{120} \), \( \dfrac{11}{12} = \dfrac{110}{120} \), \( \dfrac{17}{20} = \dfrac{102}{120} \).
Step 3: Compare the numerators
\( 110 > 105 > 102 > 100 \).
Step 4: Answer
\( \dfrac{11}{12} \) is the largest.""", trick=r"Each fraction is 1 − 1/n: 1/12 is the smallest gap, so 11/12 is the largest.")
S[46] = dict(raw=r"""Step 1: Multiply as whole numbers
\( 3 \times 4 = 12 \).
Step 2: Count the decimal places
0.003 has 3 decimal places and 0.04 has 2: total 5.
Step 3: Place the decimal point
12 with 5 decimal places → 0.00012.
Step 4: Check
\( 0.003 \times 0.04 = \dfrac{3}{1000} \times \dfrac{4}{100} = \dfrac{12}{100000} = 0.00012 \) ✓.""", trick=r"3 × 4 = 12; 3 + 2 = 5 decimal places → 0.00012.")
S[47] = dict(raw=r"""Step 1: Use the identity
\( (\sqrt{a} + \sqrt{b})^{2} = a + b + 2\sqrt{ab} \).
Step 2: Match with the expression
We need \( a + b = 8 \) and \( ab = 15 \); so a = 5 and b = 3.
Step 3: Write as a perfect square
\( 8 + 2\sqrt{15} = (\sqrt{5} + \sqrt{3})^{2} \).
Step 4: Take the root and check
\( \sqrt{8 + 2\sqrt{15}} = \sqrt{3} + \sqrt{5} \). Check: \( (\sqrt{3} + \sqrt{5})^{2} = 3 + 5 + 2\sqrt{15} \) ✓.""", trick=r"Two numbers with sum 8 and product 15 → 5, 3 → √3 + √5.")
S[48] = dict(raw=r"""Step 1: Use the identity
\( (a + b)^{2} - 4ab = (a - b)^{2} \).
Step 2: Put a = 42 and b = 31
\( (42 + 31)^{2} - 4 \times 42 \times 31 = (42 - 31)^{2} = 11^{2} \).
Step 3: Take the square root
\( \sqrt{11^{2}} = 11 \).
Step 4: Check
\( 73^{2} = 5329 \), \( 4 \times 42 \times 31 = 5208 \), \( 5329 - 5208 = 121 = 11^{2} \) ✓.""", trick=r"√((a + b)² − 4ab) = a − b = 42 − 31 = 11.")
S[49] = dict(raw=r"""Step 1: Find the side
\( \text{side}^{2} = 49 \Rightarrow \text{side} = 7 \) cm.
Step 2: Perimeter formula
Perimeter of a square = \( 4 \times \text{side} \).
Step 3: Calculate
\( 4 \times 7 = 28 \) cm.
Step 4: Answer
The perimeter is 28 cm.""", trick=r"√49 = 7 → 4 × 7 = 28.")
S[50] = dict(raw=r"""Step 1: Area formula
Area of a square = \( \text{side}^{2} \).
Step 2: Set up
\( \text{side}^{2} = 121 \).
Step 3: Take the square root
\( \text{side} = \sqrt{121} = 11 \) cm.
Step 4: Check
\( 11 \times 11 = 121 \) ✓. The side is 11 cm.""", trick=r"√121 = 11.")
S[51] = dict(raw=r"""Step 1: Write what is known
\( lb = 60 \) and \( l^{2} + b^{2} = 13^{2} = 169 \).
Step 2: Find l + b
\( (l + b)^{2} = l^{2} + b^{2} + 2lb = 169 + 120 = 289 \Rightarrow l + b = 17 \).
Step 3: Perimeter
\( 2(l + b) = 2 \times 17 = 34 \) cm.
Step 4: Check
l = 12 and b = 5: \( 12 \times 5 = 60 \) and \( \sqrt{144 + 25} = 13 \) ✓.""", trick=r"(l + b)² = d² + 2 × area = 289 → l + b = 17 → perimeter 34.")
S[52] = dict(raw=r"""Step 1: Formula for the sum of cubes
\( 1^{3} + 2^{3} + \ldots + n^{3} = \left( \dfrac{n(n + 1)}{2} \right)^{2} \).
Step 2: Put n = 25
\( \dfrac{25 \times 26}{2} = 325 \).
Step 3: Square it
\( 325^{2} = 105625 \).
Step 4: Answer
The sum is 105625 (it must be a perfect square, which rules out the other options).""", trick=r"Sum of cubes = (sum of numbers)² = 325² = 105625.")
S[53] = dict(raw=r"""Step 1: Total age at the start
\( 16 \times 22 = 352 \) years.
Step 2: Two boys leave
\( 352 - (20 + 21) = 311 \) years, with 14 boys left.
Step 3: One boy joins
\( 311 + 34 = 345 \) years, with 15 boys.
Step 4: New average
\( \dfrac{345}{15} = 23 \) years.""", trick=r"352 − 41 + 34 = 345; 345 ÷ 15 = 23.")
S[54] = dict(raw=r"""Step 1: Take CP = 100
Then SP = 140 (40% profit).
Step 2: Apply the increases
New CP = \( 100 \times 1.25 = 125 \). New SP must give 20% profit: \( 125 \times 1.2 = 150 \).
Step 3: Find y
SP rises from 140 to 150: \( y = \dfrac{10}{140} \times 100 = \dfrac{50}{7} \approx 7.14 \).
Step 4: Answer
y ≈ 7.14 percent.""", trick=r"CP 100 → 125, SP 140 → 150; 10/140 = 7.14%.")
S[55] = dict(raw=r"""Step 1: Cost and selling price of one article
CP = \( \dfrac{208}{35} \), SP = \( \dfrac{208}{40} \). SP is less than CP, so there is a loss.
Step 2: Loss on one article
\( \dfrac{208}{35} - \dfrac{208}{40} = 208 \times \dfrac{40 - 35}{1400} = \dfrac{208}{280} \).
Step 3: Ratio of loss to SP
\( \dfrac{208}{280} \div \dfrac{208}{40} = \dfrac{40}{280} = \dfrac{1}{7} \).
Step 4: Answer
The ratio of the loss on 1 article to the SP of 1 article is \( 1 : 7 \).""", trick=r"Same money buys 35 and sells 40 → loss/SP = (40 − 35)/35 = 1/7.")
S[56] = dict(raw=r"""Step 1: Write the condition
Let the smaller number be S and the larger L: \( 0.25S = 0.10L \).
Step 2: Find the ratio
\( \dfrac{S}{L} = \dfrac{10}{25} = \dfrac{2}{5} \), so \( S : L = 2 : 5 \).
Step 3: Use the sum
7 parts = 2380 → 1 part = 340.
Step 4: Larger number
\( L = 5 \times 340 = 1700 \).""", trick=r"25% of S = 10% of L → S/L = 2/5 → 2380 × 5/7 = 1700.")
S[57] = dict(raw=r"""Step 1: One day's work
M: \( \dfrac{1}{45} \), N: \( \dfrac{1}{90} \).
Step 2: Together in one day
\( \dfrac{1}{45} + \dfrac{1}{90} = \dfrac{2 + 1}{90} = \dfrac{1}{30} \).
Step 3: Work in 10 days
\( 10 \times \dfrac{1}{30} = \dfrac{1}{3} \).
Step 4: As a percentage
\( \dfrac{1}{3} \times 100 = 33.33 \) percent.""", trick=r"Together 30 days → 10 days = 1/3 = 33.33%.")
S[58] = dict(raw=r"""Step 1: Let the boat's speed in still water be b km/hr
Upstream speed = b − 5, downstream speed = b + 5.
Step 2: Write the time equation
\( \dfrac{90}{b - 5} + \dfrac{90}{b + 5} = 24 \).
Step 3: Test the options
b = 10: \( \dfrac{90}{5} + \dfrac{90}{15} = 18 + 6 = 24 \) ✓.
Step 4: Answer
The speed of the boat in still water is 10 km/hr (b = 12 gives \( \dfrac{90}{7} + \dfrac{90}{17} \approx 18.2 \), too small).""", trick=r"Check options: b = 10 → 90/5 + 90/15 = 24 ✓.")
S[59] = dict(raw=r"""Step 1: Write SP in two ways
SP = \( \dfrac{13}{15} \) of MP, and SP = 130% of CP.
Step 2: Equate
\( \dfrac{13}{15}\,\text{MP} = \dfrac{130}{100}\,\text{CP} \).
Step 3: Find the ratio
\( \dfrac{\text{MP}}{\text{CP}} = \dfrac{130}{100} \times \dfrac{15}{13} = \dfrac{3}{2} \).
Step 4: Answer
The ratio of MP to CP is \( 3 : 2 \).""", trick=r"13/15 MP = 1.3 CP → MP/CP = 1.3 × 15/13 = 3/2.")
S[60] = dict(raw=r"""Step 1: Selling price after discount
\( 2000 \times \dfrac{90}{100} = 1800 \).
Step 2: Relate SP and CP
60% profit → SP = \( 1.6 \times \text{CP} \).
Step 3: Find CP
\( \text{CP} = \dfrac{1800}{1.6} = 1125 \).
Step 4: Answer
The cost price is ₹1125.""", trick=r"SP = 1800 = 160% of CP → CP = 1125.")
