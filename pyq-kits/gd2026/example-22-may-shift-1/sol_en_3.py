S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 38 + 21 = 59 \).
Step 2: Multiply
\( 59 \times 2 = 118 \).
Step 3: Add and subtract from left to right
\( 67 + 89 = 156 \), \( 156 - 53 = 103 \), \( 103 + 118 = 221 \).
Step 4: Last subtraction
\( 221 - 96 = 125 \).""", trick=r"\( 67 + 89 - 53 = 103 \); \( 103 + 118 - 96 = 125 \).")
S[42] = dict(raw=r"""Step 1: "of" means multiplication and is done first
\( 19 \text{ of } 2 = 19 \times 2 = 38 \).
Step 2: Division
\( 42 \div 6 = 7 \).
Step 3: Rewrite the expression
\( 96 + 38 - 38 + 7 + 28 - 16 \).
Step 4: Simplify
\( +38 \) and \( -38 \) cancel: \( 96 + 7 + 28 - 16 = 115 \).""", trick=r"\( +38 - 38 = 0 \) → \( 96 + 7 + 28 - 16 = 115 \).")
S[43] = dict(raw=r"""Step 1: Convert the limits to decimals
\( 2\dfrac{1}{4} = 2.25 \) and \( 2\dfrac{3}{4} = 2.75 \). We need a number between 2.25 and 2.75, i.e. a fractional part between 0.25 and 0.75.
Step 2: Check the fractional parts
\( \dfrac{9}{10} = 0.9 \), \( \dfrac{5}{8} = 0.625 \), \( \dfrac{7}{9} \approx 0.78 \), \( \dfrac{5}{6} \approx 0.83 \).
Step 3: Compare
Only 0.625 lies between 0.25 and 0.75; the others are all more than 0.75.
Step 4: Answer
\( 2\dfrac{5}{8} = 2.625 \) lies between \( 2\dfrac{1}{4} \) and \( 2\dfrac{3}{4} \).""", trick=r"Fractional part must be between \( \dfrac{1}{4} \) and \( \dfrac{3}{4} \) → only \( \dfrac{5}{8} \).")
S[44] = dict(raw=r"""Step 1: Find each square root
\( \sqrt{169} = 13 \), \( \sqrt{121} = 11 \), \( \sqrt{64} = 8 \).
Step 2: Multiply first (BODMAS)
\( 13 \times 11 = 143 \).
Step 3: Add
\( x = 143 + 8 = 151 \).
Step 4: Find 2x
\( 2x = 2 \times 151 = 302 \).""", trick=r"\( x = 13 \times 11 + 8 = 151 \) → \( 2x = 302 \).")
S[45] = dict(raw=r"""Step 1: Formula
Perimeter of a square = \( 4 \times \text{side} \).
Step 2: Put in the value
\( 4 \times \text{side} = 40 \).
Step 3: Solve
\( \text{side} = \dfrac{40}{4} = 10 \) cm.
Step 4: Check
\( 4 \times 10 = 40 \) cm ✓.""", trick=r"Side = perimeter ÷ 4 = \( \dfrac{40}{4} = 10 \).")
S[46] = dict(raw=r"""Step 1: Formula
Area of a rectangle = length × breadth.
Step 2: Put in the values
Length = 9 cm, breadth = 4 cm.
Step 3: Multiply
\( 9 \times 4 = 36 \).
Step 4: Answer
Area = 36 square cm.""", trick=r"\( l \times b = 9 \times 4 = 36 \).")
S[47] = dict(raw=r"""Step 1: Rules
Divisible by 4 → the last two digits form a multiple of 4. Divisible by 9 → the sum of the digits is a multiple of 9.
Step 2: Test divisibility by 4
4170: 70 is not a multiple of 4 ✗. 4128 (28), 4092 (92) and 4032 (32) pass.
Step 3: Test divisibility by 9
Digit sums: 4128 → 15 ✗, 4092 → 15 ✗, 4032 → \( 4 + 0 + 3 + 2 = 9 \) ✓.
Step 4: Answer
4032 is divisible by both 4 and 9: \( 4032 = 36 \times 112 \).""", trick=r"Last two digits ÷ 4 and digit sum ÷ 9 → 4032.")
S[48] = dict(raw=r"""Step 1: \( \sqrt{1156} \)
\( 34^2 = 1156 \), so \( \sqrt{1156} = 34 \).
Step 2: \( \sqrt{0.36} \)
\( 0.6^2 = 0.36 \), so \( \sqrt{0.36} = 0.6 \).
Step 3: \( \sqrt{0.0025} \)
\( 0.05^2 = 0.0025 \), so \( \sqrt{0.0025} = 0.05 \).
Step 4: Add
\( 34 + 0.6 + 0.05 = 34.65 \).""", trick=r"Halve the decimal places: \( \sqrt{0.36} = 0.6 \), \( \sqrt{0.0025} = 0.05 \).")
S[49] = dict(raw=r"""Step 1: Smallest 4-digit number
The smallest 4-digit number is 1000.
Step 2: Divide by 36
\( 1000 \div 36 = 27 \) remainder 28 (since \( 36 \times 27 = 972 \)).
Step 3: Next multiple
\( 36 \times 28 = 1008 \).
Step 4: Answer
1008 is the smallest 4-digit number divisible by 36. 1016, 1028 and 1036 are not multiples of 36.""", trick=r"\( 1000 + (36 - 28) = 1008 \).")
S[50] = dict(raw=r"""Step 1: What we know
The smallest number is 25 and the average is p. The average must be at least 25, but nothing more is fixed.
Step 2: Test Statement I
Numbers 25, 30 give \( p = \dfrac{25 + 30}{2} = 27.5 \), and 25, 35 give \( p = \dfrac{25 + 35}{2} = 30 \). So p need not be 27 — Statement I is not always true.
Step 3: Test Statement II
Numbers 25, 26, 40 have 40 as the largest. So 35 need not be the largest — Statement II is not always true.
Step 4: Answer
Neither statement is always correct. (Even if p = 27 were given, the largest number could be anything above 27.)""", trick=r"Only “smallest = 25” is known → nothing else is fixed → neither.")
S[51] = dict(raw=r"""Step 1: The number + 17 must be a common multiple of 5, 6 and 8
So find LCM(5, 6, 8).
Step 2: LCM
\( 5 = 5 \), \( 6 = 2 \times 3 \), \( 8 = 2^3 \) → LCM = \( 2^3 \times 3 \times 5 = 120 \).
Step 3: Smallest number
Number + 17 = 120, so number = \( 120 - 17 = 103 \).
Step 4: Check
\( 103 + 17 = 120 \), and 120 is divisible by 5, 6 and 8 ✓.""", trick=r"LCM − 17 = \( 120 - 17 = 103 \).")
S[52] = dict(raw=r"""Step 1: Divisible by both 8 and 7
The number must be a multiple of LCM(8, 7) = \( 8 \times 7 = 56 \).
Step 2: Two-digit multiples of 56
\( 56 \times 1 = 56 \); \( 56 \times 2 = 112 \) is a 3-digit number.
Step 3: Check the other options
84 is not divisible by 8, 88 is not divisible by 7, and 98 is not divisible by 8.
Step 4: Answer
56 is the largest (and only) two-digit number divisible by both 8 and 7.""", trick=r"LCM = 56; next multiple 112 has 3 digits → 56.")
S[53] = dict(raw=r"""Step 1: Take a value for B
Let B = 100, so A = \( \dfrac{1}{5} \times 100 = 20 \).
Step 2: Find the difference
\( B - A = 100 - 20 = 80 \).
Step 3: Percentage less (compare with B)
\( \dfrac{80}{100} \times 100 = 80\% \).
Step 4: Answer
A is 80 percent less than B.""", trick=r"\( 1 - \dfrac{1}{5} = \dfrac{4}{5} = 80\% \).")
S[54] = dict(raw=r"""Step 1: Profit
Profit = SP − CP = ₹920 − ₹800 = ₹120.
Step 2: Formula
Profit % = \( \dfrac{\text{Profit}}{\text{CP}} \times 100 \).
Step 3: Calculate
\( \dfrac{120}{800} \times 100 = 15\% \).
Step 4: Answer
The profit percentage is 15 percent.""", trick=r"\( \dfrac{120}{800} = \dfrac{3}{20} = 15\% \).")
S[55] = dict(raw=r"""Step 1: Take CP = 100
At 40% loss, SP = 60.
Step 2: Reduce both by 50%
New CP = 50, new SP = 30.
Step 3: New loss
Loss = \( 50 - 30 = 20 \); loss % = \( \dfrac{20}{50} \times 100 = 40\% \).
Step 4: Answer
The loss percentage stays 40 percent — reducing CP and SP by the same percentage does not change the profit or loss percentage.""", trick=r"Same % change in CP and SP → loss % unchanged = 40%.")
S[56] = dict(raw=r"""Step 1: Express all marks in terms of Q
Let Q = x. P = 20% less = 0.8x, R = 50% less = 0.5x.
Step 2: Use the total
\( x + 0.8x + 0.5x = 2.3x = 2300 \Rightarrow x = 1000 \).
Step 3: Marks
Q = 1000, R = 500 (and P = 800; \( 1000 + 800 + 500 = 2300 \) ✓).
Step 4: Difference
Q − R = \( 1000 - 500 = 500 \).""", trick=r"\( 2.3x = 2300 \) → Q − R = \( 0.5x = 500 \).")
S[57] = dict(raw=r"""Step 1: Total work in man-days
\( 25 \times 60 = 1500 \) man-days.
Step 2: Half the work
50% of 1500 = 750 man-days.
Step 3: Days for 15 men
\( \dfrac{750}{15} = 50 \) days.
Step 4: Check with the formula
\( \dfrac{M_1 D_1}{W_1} = \dfrac{M_2 D_2}{W_2} \): \( \dfrac{25 \times 60}{1} = \dfrac{15 \times D}{0.5} \Rightarrow D = 50 \) ✓.""", trick=r"\( \dfrac{25 \times 60 \times 0.5}{15} = 50 \).")
S[58] = dict(raw=r"""Step 1: Total work done by each = one-day work × days
R: \( 1 \times 4 = 4 \), M: \( 2 \times 6 = 12 \), T: \( 3 \times 8 = 24 \).
Step 2: Ratio of shares
Payment is shared in the ratio of work done: \( 4 : 12 : 24 = 1 : 3 : 6 \), total 10 parts.
Step 3: M's share
\( \dfrac{3}{10} \times 540 = 162 \).
Step 4: Check
R gets 54, M 162, T 324; \( 54 + 162 + 324 = 540 \) ✓. M gets ₹162.""", trick=r"Work = rate × days → \( 4 : 12 : 24 \) → M = \( \dfrac{12}{40} \times 540 = 162 \).")
S[59] = dict(raw=r"""Step 1: Convert the speed to m/s
\( 72 \times \dfrac{5}{18} = 20 \) m/s.
Step 2: Distance to cover
Train + platform = \( 180 + 120 = 300 \) m.
Step 3: Time
\( \dfrac{300}{20} = 15 \) seconds.
Step 4: Answer
The train crosses the platform in 15 seconds.""", trick=r"\( \dfrac{180 + 120}{20} = 15 \) s.")
S[60] = dict(raw=r"""Step 1: Convert the speed
60 km/hr = 1 km per minute = 1000 m per minute.
Step 2: Distance covered in 10 minutes
\( 1000 \times 10 = 10000 \) m.
Step 3: This distance = train + platform
Both are equal (L each), so \( 2L = 10000 \Rightarrow L = 5000 \) m.
Step 4: Answer
The platform is 5000 metres long.""", trick=r"60 km/hr = 1 km/min → 10 km = 2L → L = 5000 m.")
