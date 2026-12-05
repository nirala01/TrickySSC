S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 91 + 6 = 97 \).
Step 2: Multiply next (BODMAS)
\( 67 \times 45 = 3015 \).
Step 3: Add and subtract from left to right
\( 32 + 97 - 18 + 3015 = 129 - 18 + 3015 = 111 + 3015 \).
Step 4: Final value
\( 111 + 3015 = 3126 \).""", trick=r"\( 67 \times 45 = 3015 \); \( 32 + 97 - 18 = 111 \) → 3126.")
S[42] = dict(raw=r"""Step 1: Solve the bracket first
\( 26 \div 2 = 13 \).
Step 2: Multiply
\( 28 \times 1 = 28 \).
Step 3: Group the positive and negative terms
Positive: \( 97 + 33 + 44 + 28 = 202 \). Negative: \( 13 + 19 = 32 \).
Step 4: Final value
\( 202 - 32 = 170 \).""", trick=r"(+) 202 − (−) 32 = 170.")
S[43] = dict(raw=r"""Step 1: Write the numbers using the HCF
Let the numbers be \( 14a \) and \( 14b \), where a and b are co-prime.
Step 2: Use the LCM
LCM \( = 14ab = 420 \Rightarrow ab = 30 \).
Step 3: Use the difference
\( 14a - 14b = 98 \Rightarrow a - b = 7 \). Co-prime pairs with product 30: (30, 1), (15, 2), (10, 3), (6, 5); only \( 10 - 3 = 7 \).
Step 4: Find the numbers
\( 14 \times 10 = 140 \) and \( 14 \times 3 = 42 \). Check: HCF 14, LCM 420, difference 98 ✓.""", trick=r"\( ab = 30 \), \( a - b = 7 \) → 10, 3 → 140 and 42.")
S[44] = dict(raw=r"""Step 1: Separate the whole numbers and the fractions
Whole numbers: \( 5 + 55 + 555 \). Fractions: \( \dfrac{1}{4} + \dfrac{1}{4} + \dfrac{1}{4} \).
Step 2: Add the whole numbers
\( 5 + 55 + 555 = 615 \).
Step 3: Add the fractions
\( \dfrac{1}{4} \times 3 = \dfrac{3}{4} \).
Step 4: Combine
\( 615 + \dfrac{3}{4} = 615\dfrac{3}{4} \).""", trick=r"615 + \( \dfrac{3}{4} \) = \( 615\dfrac{3}{4} \).")
S[45] = dict(raw=r"""Step 1: Add the whole numbers
\( 7 + 77 + 777 + 7777 = 8638 \).
Step 2: Write each fraction as a difference
\( \dfrac{1}{2} = 1 - \dfrac{1}{2} \), \( \dfrac{1}{6} = \dfrac{1}{2} - \dfrac{1}{3} \), \( \dfrac{1}{12} = \dfrac{1}{3} - \dfrac{1}{4} \), \( \dfrac{1}{20} = \dfrac{1}{4} - \dfrac{1}{5} \).
Step 3: Add the fractions
The middle terms cancel: \( 1 - \dfrac{1}{5} = \dfrac{4}{5} \).
Step 4: Combine
\( 8638 + \dfrac{4}{5} = 8638\dfrac{4}{5} \).""", trick=r"\( \dfrac{1}{n(n+1)} \) telescopes → \( 1 - \dfrac{1}{5} = \dfrac{4}{5} \).")
S[46] = dict(raw=r"""Step 1: Use the divisibility rule of 11
For 3827, (sum of digits at odd places from the right) − (sum at even places) \( = (7 + 8) - (2 + 3) = 15 - 5 = 10 \).
Step 2: Find the remainder
A difference of 10 means 3827 leaves remainder 10 on division by 11. Check: \( 11 \times 347 = 3817 \), and \( 3827 - 3817 = 10 \).
Step 3: Least number to subtract
Subtract the remainder: 10.
Step 4: Check
\( 3827 - 10 = 3817 = 11 \times 347 \) ✓. The answer is 10.""", trick=r"Remainder 10 → subtract 10 (add 1 would also work).")
S[47] = dict(raw=r"""Step 1: Split the fraction
\( \dfrac{0.456 \times 0.456}{0.000456 \times 0.000114} = \dfrac{0.456}{0.000456} \times \dfrac{0.456}{0.000114} \).
Step 2: First part
\( \dfrac{0.456}{0.000456} = 1000 \).
Step 3: Second part
\( \dfrac{0.456}{0.000114} = \dfrac{456}{0.114} = 4000 \) (since \( 114 \times 4 = 456 \)).
Step 4: Take the square root
\( \sqrt{1000 \times 4000} = \sqrt{4000000} = 2000 \).""", trick=r"\( 1000 \times 4000 = 4 \times 10^{6} \) → root = 2000.")
S[48] = dict(raw=r"""Step 1: Find the side
Perimeter \( = 4a = 80 \Rightarrow a = 20 \) cm.
Step 2: Diagonal formula
Diagonal \( = a\sqrt{2} \) (Pythagoras: \( d^{2} = a^{2} + a^{2} \)).
Step 3: Substitute
\( d = 20\sqrt{2} \) cm.
Step 4: Check
\( d^{2} = 400 + 400 = 800 \), and \( (20\sqrt{2})^{2} = 800 \) ✓.""", trick=r"Side = perimeter ÷ 4 → diagonal = side × \( \sqrt{2} \).")
S[49] = dict(raw=r"""Step 1: Find the side
Perimeter \( = 4a = 100 \Rightarrow a = 25 \) cm.
Step 2: Diagonal formula
Diagonal \( = a\sqrt{2} \).
Step 3: Substitute
\( d = 25\sqrt{2} \) cm.
Step 4: Check
\( d^{2} = 625 + 625 = 1250 \), and \( (25\sqrt{2})^{2} = 1250 \) ✓.""", trick=r"100 ÷ 4 = 25 → \( 25\sqrt{2} \).")
S[50] = dict(raw=r"""Step 1: Find the side
Perimeter \( = 4a = 160 \Rightarrow a = 40 \) cm.
Step 2: Diagonal formula
Diagonal \( = a\sqrt{2} \).
Step 3: Substitute
\( d = 40\sqrt{2} \) cm.
Step 4: Check
\( d^{2} = 1600 + 1600 = 3200 \), and \( (40\sqrt{2})^{2} = 3200 \) ✓.""", trick=r"160 ÷ 4 = 40 → \( 40\sqrt{2} \).")
S[51] = dict(raw=r"""Step 1: Count the terms
Odd numbers from 1 to 399: \( n = \dfrac{399 + 1}{2} = 200 \).
Step 2: Use the formula
Sum of the first n odd numbers \( = n^{2} \).
Step 3: Substitute
\( 200^{2} = 40000 \).
Step 4: Check with the AP formula
\( \dfrac{n}{2}(\text{first} + \text{last}) = \dfrac{200}{2}(1 + 399) = 100 \times 400 = 40000 \) ✓.""", trick=r"Sum of first n odd numbers = \( n^{2} \) → \( 200^{2} = 40000 \).")
S[52] = dict(raw=r"""Step 1: Total of all 18 boys
\( 18 \times 56 = 1008 \).
Step 2: Total of the remaining 16 boys
New average \( = 56 - 3 = 53 \); total \( = 16 \times 53 = 848 \).
Step 3: Sum of the highest and lowest
\( 1008 - 848 = 160 \).
Step 4: Their average
\( 160 \div 2 = 80 \).""", trick=r"Removed sum = \( 2 \times 56 + 16 \times 3 = 160 \) → average 80.")
S[53] = dict(raw=r"""Step 1: The number + 29 must be a common multiple
It must be divisible by 18, 12, 15 and 20.
Step 2: Find the LCM
\( 18 = 2 \times 3^{2} \), \( 12 = 2^{2} \times 3 \), \( 15 = 3 \times 5 \), \( 20 = 2^{2} \times 5 \) → LCM \( = 2^{2} \times 3^{2} \times 5 = 180 \).
Step 3: Smallest number
\( 180 - 29 = 151 \).
Step 4: Check
\( 151 + 29 = 180 \), divisible by 18, 12, 15 and 20 ✓.""", trick=r"LCM 180 − 29 = 151.")
S[54] = dict(raw=r"""Step 1: Take values
Let CP = 100, so SP = 150 (50% profit).
Step 2: New cost price
CP increases by 40%: new CP \( = 140 \).
Step 3: New selling price for 75% profit
New SP \( = 140 \times \dfrac{175}{100} = 245 \).
Step 4: Find y
\( y = \dfrac{245 - 150}{150} \times 100 = \dfrac{95}{150} \times 100 \approx 63.33 \).""", trick=r"SP 150 → 245 → \( \dfrac{95}{150} \) ≈ 63.33%.")
S[55] = dict(raw=r"""Step 1: Take values
Let CP = 100, so SP = 80 (20% loss).
Step 2: New cost price
CP increases by 30%: new CP \( = 130 \).
Step 3: New selling price for 10% loss
New SP \( = 130 \times \dfrac{90}{100} = 117 \).
Step 4: Find y
\( y = \dfrac{117 - 80}{80} \times 100 = \dfrac{37}{80} \times 100 = 46.25 \).""", trick=r"SP 80 → 117 → \( \dfrac{37}{80} \) = 46.25%.")
S[56] = dict(raw=r"""Step 1: 50% of 400
\( \dfrac{50}{100} \times 400 = 200 \).
Step 2: 80% of 500
\( \dfrac{80}{100} \times 500 = 400 \).
Step 3: Difference
\( 400 - 200 = 200 \).
Step 4: Check
\( 200 + 200 = 400 \) ✓. The number to be added is 200.""", trick=r"400 − 200 = 200.")
S[57] = dict(raw=r"""Step 1: Wages go in the ratio of work done
Working together for the same time, each person's work is proportional to their efficiency.
Step 2: Efficiency ratio
\( \text{M} : \text{S} = \dfrac{1}{18} : \dfrac{1}{27} \), which is \( 27 : 18 = 3 : 2 \) when both are multiplied by 54 (LCM of 18 and 27).
Step 3: M's share
\( \dfrac{3}{5} \times 3600 = 2160 \).
Step 4: Check
S gets \( \dfrac{2}{5} \times 3600 = 1440 \), and \( 2160 + 1440 = 3600 \) ✓. M's share is ₹2160.""", trick=r"Ratio = inverse of days → \( 3 : 2 \) → \( \dfrac{3}{5} \times 3600 = 2160 \).")
S[58] = dict(raw=r"""Step 1: Relative speed when moving towards each other
They move in opposite directions towards each other, so their speeds add.
Step 2: Find the sum of speeds
Together they cover 420 km in 6 hours: \( \dfrac{420}{6} = 70 \) km/hr.
Step 3: Speed of H
\( 70 - 50 = 20 \) km/hr.
Step 4: Check
In 6 hours G covers \( 50 \times 6 = 300 \) km and H covers \( 20 \times 6 = 120 \) km; \( 300 + 120 = 420 \) ✓.""", trick=r"Sum of speeds = 420 ÷ 6 = 70 → 70 − 50 = 20.")
S[59] = dict(raw=r"""Step 1: Selling price from the loss
25% loss: \( \text{SP} = \dfrac{3}{4}\text{CP} \).
Step 2: Selling price from the discount
Discount \( = \dfrac{1}{3}\text{MP} \), so \( \text{SP} = \text{MP} - \dfrac{1}{3}\text{MP} = \dfrac{2}{3}\text{MP} \).
Step 3: Equate
\( \dfrac{2}{3}\text{MP} = \dfrac{3}{4}\text{CP} \Rightarrow \text{MP} = \dfrac{3}{4} \times \dfrac{3}{2}\text{CP} = \dfrac{9}{8}\text{CP} \).
Step 4: Check with numbers
CP = 80 → SP = 60; MP = 90 → discount = 30 = \( \dfrac{1}{3} \) of 90 ✓.""", trick=r"\( \dfrac{2}{3}\text{MP} = \dfrac{3}{4}\text{CP} \) → MP = \( \dfrac{9}{8} \) CP.")
S[60] = dict(raw=r"""Step 1: Take values
Let CP = 100, so MP = 160.
Step 2: No loss means SP ≥ CP
The lowest allowed SP is 100.
Step 3: Maximum discount
Discount \( = 160 - 100 = 60 \).
Step 4: Discount percentage
\( \dfrac{60}{160} \times 100 = 37.5 \) percent.""", trick=r"Max discount % = \( \dfrac{60}{160} \times 100 = 37.5 \).")
