S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 74 - 23 = 51 \).
Step 2: Add from the left
\( 91 + 51 = 142 \); \( 142 + 64 = 206 \).
Step 3: Subtract
\( 206 - 58 = 148 \).
Step 4: Last addition
\( 148 + 35 = 183 \). The value is 183.""", trick=r"\( (91 + 51 + 64 + 35) - 58 = 241 - 58 = 183 \).")
S[42] = dict(raw=r"""Step 1: First bracket
\( 0.86 \div 0.04 = \dfrac{86}{4} = 21.5 \), and \( 21.5^{2} = 462.25 \).
Step 2: Second part
\( (3.5 + 0.5)^{3} = 4^{3} = 64 \) and \( (2.5 - 0.5)^{3} = 2^{3} = 8 \); \( 64 \div 8 = 8 \).
Step 3: Add inside the big bracket
\( 462.25 + 8 = 470.25 \).
Step 4: Multiply by 2
\( 470.25 \times 2 = 940.5 \). The value is 940.5.""", trick=r"\( 21.5^{2} = 462.25 \); \( 4^{3} \div 2^{3} = 8 \); \( (462.25 + 8) \times 2 = 940.5 \).")
S[43] = dict(raw=r"""Step 1: Spot the pattern
Each fraction is one less than 1 by a unit fraction: \( \dfrac{7}{8} = 1 - \dfrac{1}{8} \), \( \dfrac{10}{11} = 1 - \dfrac{1}{11} \), \( \dfrac{11}{12} = 1 - \dfrac{1}{12} \), \( \dfrac{13}{14} = 1 - \dfrac{1}{14} \).
Step 2: Compare what is taken away
\( \dfrac{1}{8} > \dfrac{1}{11} > \dfrac{1}{12} > \dfrac{1}{14} \).
Step 3: Biggest amount taken away gives the smallest fraction
\( \dfrac{7}{8} \) loses the most from 1, so it is the smallest.
Step 4: Check with decimals
\( \dfrac{7}{8} = 0.875 \), \( \dfrac{10}{11} \approx 0.909 \), \( \dfrac{11}{12} \approx 0.917 \), \( \dfrac{13}{14} \approx 0.929 \) ✓. The smallest is \( \dfrac{7}{8} \).""", trick=r"Numerator 1 less than denominator → smaller denominator gives the smaller fraction → \( \dfrac{7}{8} \).")
S[44] = dict(raw=r"""Step 1: Change the limits to decimals
\( \dfrac{13}{6} \approx 2.167 \) and \( \dfrac{9}{4} = 2.25 \).
Step 2: Check the first two options
\( \dfrac{31}{14} \approx 2.214 \) — inside the range ✓. \( \dfrac{15}{7} \approx 2.143 \) — below 2.167 ✗.
Step 3: Check the last two options
\( \dfrac{19}{8} = 2.375 \) and \( \dfrac{25}{9} \approx 2.778 \) — both above 2.25 ✗.
Step 4: Confirm by cross-multiplying
\( 13 \times 14 = 182 < 6 \times 31 = 186 \), so \( \dfrac{13}{6} < \dfrac{31}{14} \); \( 31 \times 4 = 124 < 9 \times 14 = 126 \), so \( \dfrac{31}{14} < \dfrac{9}{4} \) ✓. The answer is \( \dfrac{31}{14} \).""", trick=r"Range 2.167 to 2.25 → only \( \dfrac{31}{14} \approx 2.21 \) fits.")
S[45] = dict(raw=r"""Step 1: Use the identity
\( (a + b)^{2} + (a - b)^{2} = 2(a^{2} + b^{2}) \).
Step 2: Put the values
\( a = \sqrt{8} \Rightarrow a^{2} = 8 \); \( b = \sqrt{2} \Rightarrow b^{2} = 2 \).
Step 3: Numerator
\( 2(8 + 2) = 20 \).
Step 4: Divide
\( \dfrac{20}{60} = \dfrac{1}{3} \). The value is \( \dfrac{1}{3} \).""", trick=r"\( (a + b)^{2} + (a - b)^{2} = 2(a^{2} + b^{2}) = 2 \times 10 = 20 \); \( \dfrac{20}{60} = \dfrac{1}{3} \).")
S[46] = dict(raw=r"""Step 1: Formula
Area of a rectangle = length × breadth.
Step 2: Put the values
\( 54 = 6 \times \text{breadth} \).
Step 3: Solve
Breadth = \( \dfrac{54}{6} = 9 \) cm.
Step 4: Check
\( 6 \times 9 = 54 \) ✓. The breadth is 9 cm.""", trick=r"Breadth = \( \dfrac{\text{Area}}{\text{Length}} = \dfrac{54}{6} = 9 \).")
S[47] = dict(raw=r"""Step 1: Find the breadth
Breadth = \( \dfrac{80}{10} = 8 \) cm.
Step 2: Formula for perimeter
Perimeter = 2(length + breadth).
Step 3: Put the values
\( 2(10 + 8) = 2 \times 18 = 36 \) cm.
Step 4: Check
\( 10 \times 8 = 80 \) ✓. The perimeter is 36 cm.""", trick=r"b = \( \dfrac{80}{10} = 8 \) → P = \( 2(10 + 8) = 36 \).")
S[48] = dict(raw=r"""Step 1: Total of the numbers
\( 11 \times 6 = 66 \).
Step 2: Each number becomes 5 times
The new total = \( 66 \times 5 = 330 \).
Step 3: New average
\( \dfrac{330}{11} = 30 \).
Step 4: Shortcut check
When every number is multiplied by 5, the average is also multiplied by 5: \( 6 \times 5 = 30 \) ✓.""", trick=r"Multiply every number by k → average × k → \( 6 \times 5 = 30 \).")
S[49] = dict(raw=r"""Step 1: Total of 11 ages
\( 11 \times 15 = 165 \) years.
Step 2: Total of 12 ages
The average stays 15, so the total = \( 12 \times 15 = 180 \) years.
Step 3: Age of the 12th person
\( 180 - 165 = 15 \) years.
Step 4: Reason
A new value leaves the average unchanged only when it equals the average itself, so the 12th person is 15 years old.""", trick=r"Average unchanged → the new member's age = the average = 15.")
S[50] = dict(raw=r"""Step 1: Change all lengths to cm
6 m = 600 cm; 2 m 70 cm = 270 cm; 11 m 20 cm = 1120 cm.
Step 2: Factorise
\( 600 = 2^{3} \times 3 \times 5^{2} \); \( 270 = 2 \times 3^{3} \times 5 \); \( 1120 = 2^{5} \times 5 \times 7 \).
Step 3: Take the common factors (HCF)
Common factors: one 2 and one 5 → HCF = \( 2 \times 5 = 10 \).
Step 4: Check
\( 600 \div 10 = 60 \), \( 270 \div 10 = 27 \), \( 1120 \div 10 = 112 \) — all exact ✓. The greatest length is 10 cm.""", trick=r"Greatest measuring length = HCF(600, 270, 1120) = 10 cm.")
S[51] = dict(raw=r"""Step 1: Total mixture
\( 7 + 21 = 28 \) kg.
Step 2: Fraction of water
\( \dfrac{7}{28} = \dfrac{1}{4} \).
Step 3: Change to percent
\( \dfrac{1}{4} \times 100 = 25\% \).
Step 4: Check
Milk = \( \dfrac{21}{28} = 75\% \); \( 25\% + 75\% = 100\% \) ✓. Water is 25 percent.""", trick=r"Water to milk = \( 1 : 3 \) → water = \( \dfrac{1}{4} = 25\% \).")
S[52] = dict(raw=r"""Step 1: Find the loss
Loss = 20% of ₹6000 = \( \dfrac{20}{100} \times 6000 = 1200 \).
Step 2: Selling price
SP = CP − loss = \( 6000 - 1200 = 4800 \).
Step 3: Shortcut
SP = \( 6000 \times \dfrac{80}{100} = 4800 \).
Step 4: Check
\( \dfrac{1200}{6000} \times 100 = 20\% \) ✓. The selling price is ₹4800.""", trick=r"20% loss → SP = 80% of CP = \( 0.8 \times 6000 = 4800 \).")
S[53] = dict(raw=r"""Step 1: Let the income be x
After donating 40%, he has 60% of x = 0.6x.
Step 2: Bank deposit
He deposits 60% of 0.6x, so 40% of 0.6x is left: \( 0.4 \times 0.6x = 0.24x \).
Step 3: Form the equation
\( 0.24x = 10800 \Rightarrow x = \dfrac{10800}{0.24} = 45000 \).
Step 4: Check
Donation = 18000, left 27000; deposit = 60% of 27000 = 16200; left \( 27000 - 16200 = 10800 \) ✓. The income is ₹45000.""", trick=r"Left = \( 0.6 \times 0.4 = 0.24 \) of income → \( \dfrac{10800}{0.24} = 45000 \).")
S[54] = dict(raw=r"""Step 1: Take SP and CP in the ratio
SP = 6 units, CP = 5 units.
Step 2: Profit
Profit = \( 6 - 5 = 1 \) unit.
Step 3: Profit percent
\( \dfrac{1}{5} \times 100 = 20\% \).
Step 4: Check
\( 5 \times 1.2 = 6 \) ✓. The profit is 20 percent.""", trick=r"SP to CP = \( 6 : 5 \) → profit = \( \dfrac{1}{5} = 20\% \).")
S[55] = dict(raw=r"""Step 1: Total work as the LCM
LCM of 28, 35 and 42 = 420 units.
Step 2: One-day work
A = \( \dfrac{420}{28} = 15 \), B = \( \dfrac{420}{35} = 12 \), C = \( \dfrac{420}{42} = 10 \) units per day; together \( 15 + 12 + 10 = 37 \) units per day.
Step 3: Work to be done
\( \dfrac{3}{7} \times 420 = 180 \) units.
Step 4: Time
\( \dfrac{180}{37} \) days (about 4.86 days).""", trick=r"Total 420, together 37 per day, \( \dfrac{3}{7} \) of 420 = 180 → \( \dfrac{180}{37} \) days.")
S[56] = dict(raw=r"""Step 1: Efficiencies
Take the work as LCM(18, 27, 54) = 54 units. X does 3, Y does 2 and Z does 1 unit per day.
Step 2: Wages are shared in the ratio of work done
They work together for the same days, so the wages are in the ratio \( X : Y : Z = 3 : 2 : 1 \).
Step 3: Value of one part
X's share = 3 parts = ₹7200, so 1 part = ₹2400.
Step 4: Find the difference
Y + Z = 3 parts = ₹7200; X + Z = 4 parts = ₹9600. Difference = \( 9600 - 7200 = 2400 \). The difference is ₹2400.""", trick=r"(X + Z) − (Y + Z) = X − Y = 3 − 2 = 1 part = \( \dfrac{7200}{3} = 2400 \).")
S[57] = dict(raw=r"""Step 1: First part of the journey
Distance = \( 50 \times 3 = 150 \) km.
Step 2: Second part of the journey
Distance = \( 20 \times 7 = 140 \) km.
Step 3: Total distance
\( 150 + 140 = 290 \) km.
Step 4: Check
Total time = 10 hours, average speed = \( \dfrac{290}{10} = 29 \) km/h, which lies between 20 and 50 ✓. The distance is 290 km.""", trick=r"\( 50 \times 3 + 20 \times 7 = 150 + 140 = 290 \).")
S[58] = dict(raw=r"""Step 1: Speed in still water
\( \dfrac{25}{5} = 5 \) km/h.
Step 2: Form the equation
Let the stream speed be s. Then \( \dfrac{56}{5 + s} + \dfrac{24}{5 - s} = 19 \).
Step 3: Test the options
s = 3: \( \dfrac{56}{8} + \dfrac{24}{2} = 7 + 12 = 19 \) ✓. (s = 4 gives \( \dfrac{56}{9} + 24 \), far more than 19.)
Step 4: Answer
Downstream speed 8 km/h, upstream speed 2 km/h; the speed of the stream is 3 km/h.""", trick=r"Boat 5 km/h; try s = 3 → \( \dfrac{56}{8} + \dfrac{24}{2} = 7 + 12 = 19 \) ✓.")
S[59] = dict(raw=r"""Step 1: Take CP = 100
MP = 160% of 100 = 160.
Step 2: Selling price
SP = 70% of 160 = \( 0.7 \times 160 = 112 \).
Step 3: Profit
Profit = \( 112 - 100 = 12 \).
Step 4: Profit percent
\( \dfrac{12}{100} \times 100 = 12\% \). The profit is 12 percent.""", trick=r"\( 1.6 \times 0.7 = 1.12 \) → 12% profit.")
S[60] = dict(raw=r"""Step 1: Take CP = 100
MP is 50% more, so MP = 150.
Step 2: Condition for no loss
The largest discount is when SP = CP = 100.
Step 3: Discount
Discount = \( 150 - 100 = 50 \).
Step 4: Discount percent on MP
\( \dfrac{50}{150} \times 100 = 33.33\% \). The maximum discount is 33.33 percent.""", trick=r"Max discount = \( \dfrac{\text{markup}}{100 + \text{markup}} \times 100 = \dfrac{50}{150} \times 100 = 33.33\% \).")
