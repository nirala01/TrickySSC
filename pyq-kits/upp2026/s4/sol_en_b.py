S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[132] = T(r"""Step 1: Ratio
Smaller : larger = 5 : 7.
Step 2: Value of one part
Larger = 7 parts = 21 → 1 part = 3.
Step 3: Smaller number
\( 5 \times 3 = 15 \).
Step 4: Answer
15.""", r"Find one part from the known number.")
S[133] = T(r"""Step 1: Multiply the digits
\( 6 \times 25 = 150 \).
Step 2: Count decimal places
0.006 has 3, 0.0025 has 4 → 7 decimal places.
Step 3: Place the point
\( 150 \times 10^{-7} = 0.000015 \).
Step 4: Standard form
\( 0.000015 = 1.5 \times 10^{-5} \).""", r"Multiply as whole numbers, then add the decimal places.")
S[134] = T(r"""Step 1: Distance in part 1
\( 80 \times 3 = 240 \) km.
Step 2: Distance in part 2
\( 120 \times 5 = 600 \) km.
Step 3: Totals
Distance 840 km, time 8 hours.
Step 4: Average speed
\( \dfrac{840}{8} = 105 \) km/h.""", r"Average speed = total distance ÷ total time.")
S[135] = T(r"""Step 1: Formula
\( A = P\left(1 + \dfrac{R}{100}\right)^{T} \).
Step 2: Values
\( A = 2500 \times (1.08)^{2} \).
Step 3: Calculate
\( 1.08^{2} = 1.1664 \); \( 2500 \times 1.1664 = 2916 \).
Step 4: Answer
₹2,916.""", r"8% for 2 years = 8 + 8 + 0.64 = 16.64% → 2500 × 1.1664.")
S[136] = T(r"""Step 1: Middle of the list
For 10 consecutive odd numbers, the average 54 lies midway between the 5th and 6th numbers.
Step 2: 5th and 6th numbers
They are 53 and 55.
Step 3: 7th number
\( 55 + 2 = 57 \).
Step 4: Sum of 5th and 7th
\( 53 + 57 = 110 \).""", r"Even count: average sits between the two middle terms.")
S[137] = T(r"""Step 1: Perimeter of the square
Fencing = perimeter = 2440 m.
Step 2: Side
\( \dfrac{2440}{4} = 610 \) m.
Step 3: Area
\( 610^{2} = 372100 \) m².
Step 4: Answer
3,72,100 m².""", r"Side = perimeter ÷ 4; area = side².")
S[138] = T(r"""Step 1: Multiplication and division
\( 25 \times 18 = 450 \); \( 660 \div 30 = 22 \).
Step 2: Left side
\( 450 - 22 = 428 \).
Step 3: Solve for V
\( 3V + 14 = 428 \Rightarrow 3V = 414 \).
Step 4: Answer
\( V = 138 \).""", r"BODMAS: ×, ÷ before −.")
S[139] = T(r"""Step 1: Alcohol in 27 L
\( \dfrac{4}{9} \times 27 = 12 \) L.
Step 2: Water in 27 L
\( \dfrac{5}{9} \times 27 = 15 \) L.
Step 3: Add 10 L water
Water becomes \( 15 + 10 = 25 \) L.
Step 4: New ratio
Alcohol : water = 12 : 25.""", r"Alcohol stays fixed; only water changes.")
S[140] = T(r"""Step 1: F's marks
20.
Step 2: 30% of F
\( 0.30 \times 20 = 6 \).
Step 3: E's marks
\( 20 + 6 = 26 \).
Step 4: Answer
26.""", r"30% more = × 1.3.")
S[141] = T(r"""Step 1: Selling price
₹50 for 20 apples.
Step 2: Relation
SP = CP × 1.25 (25% profit).
Step 3: Cost price
\( CP = \dfrac{50}{1.25} = 40 \).
Step 4: Answer
₹40.""", r"CP = SP × 100 / (100 + profit%).")
S[142] = T(r"""Step 1: Cost price
\( CP = SP + \text{loss} = 1500 + 300 = 1800 \).
Step 2: Loss
₹300.
Step 3: Loss percentage
\( \dfrac{300}{1800} \times 100 = 16.67\% \).
Step 4: Answer
CP ₹1,800, loss 16.67%.""", r"Loss % is always on cost price.")
S[143] = T(r"""Step 1: Same remainder rule
The required number divides the differences of the numbers.
Step 2: Differences
\( 595 - 415 = 180 \), \( 775 - 595 = 180 \), \( 775 - 415 = 360 \).
Step 3: HCF
HCF(180, 180, 360) = 180.
Step 4: Check
415 = 2×180 + 55, 595 = 3×180 + 55, 775 = 4×180 + 55 → same remainder 55 ✓.""", r"Greatest divisor with equal remainders = HCF of differences.")
S[144] = T(r"""Step 1: Exponent
\( 3 \times 4 \times 5 \times 2 = 120 \).
Step 2: Unit digit of base
234529 ends in 9.
Step 3: Cycle of 9
\( 9^{odd} \) ends in 9, \( 9^{even} \) ends in 1.
Step 4: Answer
120 is even → unit digit 1.""", r"Powers of 9: odd → 9, even → 1.")
S[145] = T(r"""Step 1: LCM
LCM(18, 24, 36) = 72.
Step 2: Largest 3-digit number
999.
Step 3: Divide
\( 999 \div 72 = 13 \) remainder 63.
Step 4: Answer
\( 999 - 63 = 936 \) (= 72 × 13).""", r"Largest n-digit multiple = 999… − remainder.")
S[146] = T(r"""Step 1: Formula
\( V = \dfrac{4}{3}\pi r^{3} \).
Step 2: Cube the radius
\( 9.21^{3} \approx 781.23 \).
Step 3: Multiply
\( \dfrac{4}{3} \times 3.14 \times 781.23 \approx 4.1867 \times 781.23 \approx 3270.75 \).
Step 4: Answer
3270.75 cm³.""", r"Estimate: r ≈ 9.2 → r³ ≈ 780 → × 4.19 ≈ 3268, closest is 3270.75.")
S[147] = T(r"""Step 1: Y's capital-time
\( 8000 \times 12 = 96000 \).
Step 2: Z's capital-time
Z joins after 4 months → 8 months: \( 3500 \times 8 = 28000 \).
Step 3: Ratio
\( 96000 : 28000 = 96 : 28 \).
Step 4: Simplify
Divide by 4 → 24 : 7.""", r"Profit ∝ capital × months.")
S[148] = T(r"""Step 1: Prime factors
250 = \( 2 \times 5^{3} \); 500 = \( 2^{2} \times 5^{3} \); 1000 = \( 2^{3} \times 5^{3} \); 1050 = \( 2 \times 3 \times 5^{2} \times 7 \).
Step 2: Highest powers
\( 2^{3}, 3, 5^{3}, 7 \).
Step 3: Multiply
\( 8 \times 3 \times 125 \times 7 = 21000 \).
Step 4: Answer
21000.""", r"LCM(1000, 1050) is enough, since 250 and 500 divide 1000.")
S[149] = T(r"""Step 1: Formula
\( SI = \dfrac{P \times R \times T}{100} \).
Step 2: Values
\( 1050 = \dfrac{3500 \times 6 \times T}{100} \).
Step 3: Simplify
\( 1050 = 210\,T \).
Step 4: Answer
\( T = 5 \) years.""", r"Yearly interest = 6% of 3500 = 210; 1050 ÷ 210 = 5.")
S[150] = T(r"""Step 1: Convert
\( \dfrac{9}{7} \approx 1.286 \), \( \dfrac{4}{3} \approx 1.333 \).
Step 2: Convert
\( \dfrac{3}{2} = 1.5 \), \( \dfrac{5}{6} \approx 0.833 \).
Step 3: Compare
1.5 is the largest value.
Step 4: Answer
\( \dfrac{3}{2} \).""", r"Excess over 1: 2/7, 1/3, 1/2 — the biggest excess wins.")
