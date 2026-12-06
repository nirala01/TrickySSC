S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 32 + 18 = 50 \).
Step 2: Multiplication
\( 27 \times 2 = 54 \).
Step 3: Add and subtract from left to right
\( 45 + 76 = 121 \); \( 121 - 50 = 71 \).
Step 4: Last addition
\( 71 + 54 = 125 \). The value is 125.""", trick=r"\( (45 + 76 + 54) - 50 = 175 - 50 = 125 \).")
S[42] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 26 + 14 = 40 \).
Step 2: Multiplication
\( 40 \times 2 = 80 \).
Step 3: Add and subtract from left to right
\( 91 - 37 = 54 \); \( 54 + 80 = 134 \); \( 134 - 61 = 73 \).
Step 4: Last addition
\( 73 + 23 = 96 \). The value is 96.""", trick=r"\( (91 + 80 + 23) - (37 + 61) = 194 - 98 = 96 \).")
S[43] = dict(raw=r"""Step 1: Cube of 2.5
\( (2.5)^{3} = 15.625 \).
Step 2: Numerator
\( 8 \times 15.625 + 1 = 125 + 1 = 126 \).
Step 3: Denominator
\( (5)^{2} - 4 = 25 - 4 = 21 \).
Step 4: Divide
\( \dfrac{126}{21} = 6 \). The value is 6.""", trick=r"\( 8 \times (2.5)^{3} = (2 \times 2.5)^{3} = 5^{3} = 125 \) → \( \dfrac{126}{21} = 6 \).")
S[44] = dict(raw=r"""Step 1: Let the number be \( x^{2} \)
Then its positive square root is x, and \( x^{2} + x = 42 \).
Step 2: Solve
\( x^{2} + x - 42 = 0 \Rightarrow (x + 7)(x - 6) = 0 \).
Step 3: Take the positive root
\( x = 6 \) (x = −7 is rejected because the root is positive).
Step 4: Find the number
Number = \( 6^{2} = 36 \). Check: \( 36 + 6 = 42 \) ✓.""", trick=r"Try options: \( 36 + \sqrt{36} = 36 + 6 = 42 \).")
S[45] = dict(raw=r"""Step 1: Use \( (a + b)^{2} + (a - b)^{2} = 2(a^{2} + b^{2}) \)
Here \( a = \sqrt{6} \) and \( b = \sqrt{2} \).
Step 2: Squares
\( a^{2} = 6 \) and \( b^{2} = 2 \), so \( a^{2} + b^{2} = 8 \).
Step 3: Numerator
\( 2 \times 8 = 16 \) (the \( 2\sqrt{12} \) terms cancel).
Step 4: Divide
\( \dfrac{16}{32} = \dfrac{1}{2} \). The value is \( \dfrac{1}{2} \).""", trick=r"\( 2(6 + 2) = 16 \) → \( \dfrac{16}{32} = \dfrac{1}{2} \).")
S[46] = dict(raw=r"""Step 1: Identify the AP
First term a = 24, common difference d = 2, last term l = 138.
Step 2: Number of terms
\( n = \dfrac{138 - 24}{2} + 1 = 57 + 1 = 58 \).
Step 3: Sum
\( S = \dfrac{n}{2}(a + l) = \dfrac{58}{2} \times 162 = 29 \times 162 \).
Step 4: Multiply
\( 29 \times 162 = 4698 \). The sum is 4698.""", trick=r"n = 58, average = (24 + 138) ÷ 2 = 81 → \( 58 \times 81 = 4698 \).")
S[47] = dict(raw=r"""Step 1: Side of the rhombus
All four sides are equal: \( 60 \div 4 = 15 \) cm.
Step 2: Use the half-diagonals
The diagonals bisect each other at right angles. Half of 24 is 12, so \( 12^{2} + h^{2} = 15^{2} \Rightarrow h^{2} = 225 - 144 = 81 \Rightarrow h = 9 \).
Step 3: Other diagonal
\( 2 \times 9 = 18 \) cm.
Step 4: Ratio
\( 24 : 18 = 4 : 3 \). The ratio of the diagonals is \( 4 : 3 \).""", trick=r"Half-diagonals 12 and 9 with side 15 (9-12-15 triple) → \( 24 : 18 = 4 : 3 \).")
S[48] = dict(raw=r"""Step 1: Take 4 common
\( 4 + 8 + \ldots + 296 = 4(1 + 2 + \ldots + 74) \), since \( 296 \div 4 = 74 \).
Step 2: Sum of the first 74 natural numbers
\( \dfrac{74 \times 75}{2} = 2775 \).
Step 3: Multiply by 4
\( 4 \times 2775 = 11100 \).
Step 4: Check
n = 74 terms, average = \( \dfrac{4 + 296}{2} = 150 \), \( 74 \times 150 = 11100 \) ✓.""", trick=r"\( 4 \times \dfrac{74 \times 75}{2} = 11100 \).")
S[49] = dict(raw=r"""Step 1: Total of the numbers
\( 11 \times 8 = 88 \).
Step 2: New total
Each number becomes 4 times, so the total becomes \( 4 \times 88 = 352 \).
Step 3: New average
\( \dfrac{352}{11} = 32 \).
Step 4: Rule check
Multiplying every number by 4 multiplies the average by 4: \( 8 \times 4 = 32 \) ✓.""", trick=r"Every number ×4 → average ×4 = 32.")
S[50] = dict(raw=r"""Step 1: Write the first set
The numbers are a, a + 1, …, a + 8.
Step 2: Its average
Average of consecutive numbers = middle term = \( a + 4 \), so \( x = a + 4 \).
Step 3: The new set
Starting from a + 5, the numbers are a + 5, …, a + 13, and the middle term is \( a + 9 \).
Step 4: Express in x
\( a + 9 = (a + 4) + 5 = x + 5 \). The new average is x + 5.""", trick=r"Every number +5 → average +5 = x + 5.")
S[51] = dict(raw=r"""Step 1: HCF rule
The HCF takes only the primes common to both numbers, each with its smaller power.
Step 2: Common primes
2, 3 and 5 appear in both; 7 is only in the first and 11 only in the second, so they are left out.
Step 3: Smaller powers
2: powers 4 and 3 → take 3; 3: powers 6 and 4 → take 4; 5: powers 3 and 1 → take 1.
Step 4: HCF
\( 2^{3} \times 3^{4} \times 5 \).""", trick=r"HCF = common primes, lowest powers → \( 2^{3} \times 3^{4} \times 5 \).")
S[52] = dict(raw=r"""Step 1: What is needed
Every student gets the same number of chips and of toffees, so the number of students must divide both 165 and 385 — the largest such number is their HCF.
Step 2: Factorise
\( 165 = 3 \times 5 \times 11 \) and \( 385 = 5 \times 7 \times 11 \).
Step 3: HCF
Common factors: \( 5 \times 11 = 55 \).
Step 4: Check
\( 165 \div 55 = 3 \) chips and \( 385 \div 55 = 7 \) toffees each ✓. The maximum number of students is 55.""", trick=r"Maximum students = HCF(165, 385) = 55.")
S[53] = dict(raw=r"""Step 1: Combine the percentages
40% of 50% = \( 0.4 \times 0.5 = 0.2 \) = 20% of the number.
Step 2: Read the condition
So 20% of the number = 160.
Step 3: Find the number
Number = \( \dfrac{160}{0.2} = 800 \).
Step 4: Answer
20% of 800 = 160. The required value is 160.""", trick=r"40% of 50% = 20% → the answer is the same 160.")
S[54] = dict(raw=r"""Step 1: Take values
Let profit = 1 unit and SP = 5 units.
Step 2: Cost price
CP = SP − profit = \( 5 - 1 = 4 \) units.
Step 3: Profit percent
Profit % = \( \dfrac{1}{4} \times 100 = 25\% \).
Step 4: Answer
The profit percentage is 25 percent.""", trick=r"Profit to SP = \( 1 : 5 \) → CP = 4 → \( \dfrac{1}{4} = 25\% \).")
S[55] = dict(raw=r"""Step 1: Work done on day 1
\( \dfrac{4}{7} \times 70 = 40 \) units.
Step 2: Work left after day 1
\( 70 - 40 = 30 \) units.
Step 3: Work done on day 2
\( \dfrac{2}{5} \times 30 = 12 \) units.
Step 4: Work left now
\( 30 - 12 = 18 \) units.""", trick=r"\( 70 \times \dfrac{3}{7} \times \dfrac{3}{5} = 18 \).")
S[56] = dict(raw=r"""Step 1: Work in woman-days
Half the work takes \( 30 \times 10 = 300 \) woman-days.
Step 2: Remaining work
The other half also needs 300 woman-days.
Step 3: Women needed in 2 days
\( \dfrac{300}{2} = 150 \) women.
Step 4: Extra women
\( 150 - 30 = 120 \) more women are required.""", trick=r"\( \dfrac{30 \times 10}{2} = 150 \) women → 150 − 30 = 120 more.")
S[57] = dict(raw=r"""Step 1: Distance to be covered
When two trains cross, the distance is the sum of their lengths: \( 400 + 600 = 1000 \) m.
Step 2: Relative speed
Opposite directions, equal speeds v: relative speed = 2v, so \( 2v = \dfrac{1000}{36} \) m/s.
Step 3: Speed of each train
\( v = \dfrac{1000}{72} = \dfrac{125}{9} \) m/s.
Step 4: Convert to km/h
\( \dfrac{125}{9} \times \dfrac{18}{5} = 50 \) km/h.""", trick=r"\( 2v = \dfrac{1000}{36} \) m/s = 100 km/h → v = 50 km/h.")
S[58] = dict(raw=r"""Step 1: Speed in still water
\( \dfrac{30}{6} = 5 \) km/h. Let the stream speed be s.
Step 2: Form the equation
\( \dfrac{72}{5 + s} + \dfrac{18}{5 - s} = 26 \).
Step 3: Test the options
s = 4: \( \dfrac{72}{9} + \dfrac{18}{1} = 8 + 18 = 26 \) ✓.
Step 4: Reject the others
s = 3: \( 9 + 9 = 18 \) ✗; s = 2: \( 10.29 + 6 \approx 16.3 \) ✗; s = 1: \( 12 + 4.5 = 16.5 \) ✗. The stream speed is 4 km/h.""", trick=r"Still water 5 km/h; s = 4 gives 72/9 + 18/1 = 26 hours.")
S[59] = dict(raw=r"""Step 1: Write SP two ways
SP = \( \dfrac{15}{17} \) of MP, and SP = CP + 40% = \( \dfrac{7}{5} \) CP.
Step 2: Equate
\( \dfrac{15}{17} \text{MP} = \dfrac{7}{5} \text{CP} \).
Step 3: Ratio
\( \dfrac{\text{MP}}{\text{CP}} = \dfrac{7}{5} \times \dfrac{17}{15} = \dfrac{119}{75} \).
Step 4: Answer
MP to CP = \( 119 : 75 \).""", trick=r"\( \dfrac{\text{MP}}{\text{CP}} = \dfrac{7 \times 17}{5 \times 15} = \dfrac{119}{75} \).")
S[60] = dict(raw=r"""Step 1: Discount
28% of ₹2000 = \( 0.28 \times 2000 = 560 \).
Step 2: Selling price
SP = \( 2000 - 560 = 1440 \) rupees.
Step 3: Profit
Profit = SP − CP = \( 1440 - 1200 = 240 \).
Step 4: Answer
The profit is ₹240.""", trick=r"SP = 72% of 2000 = 1440 → profit = 1440 − 1200 = 240.")
