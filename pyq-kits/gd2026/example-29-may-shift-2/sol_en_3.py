S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 29 + 21 = 50 \).
Step 2: Multiplication
\( 36 \times 2 = 72 \).
Step 3: Add and subtract from left to right
\( 87 - 43 = 44 \); \( 44 + 68 = 112 \); \( 112 - 50 = 62 \).
Step 4: Last addition
\( 62 + 72 = 134 \). The value is 134.""", trick=r"\( (87 + 68 + 72) - (43 + 50) = 227 - 93 = 134 \).")
S[42] = dict(raw=r"""Step 1: Innermost brackets
\( 6 + 2 = 8 \), \( 5 - 3 = 2 \), \( 12 \div 4 = 3 \), \( 7 - 2 = 5 \), \( 9 - 3 = 6 \), \( 2 + 1 = 3 \).
Step 2: Square brackets
\( 8 \times 2 = 16 \); \( 3 \times 5 = 15 \); \( 6 \times 3 = 18 \).
Step 3: Curly bracket
\( 16 + 15 = 31 \).
Step 4: Divide
\( 31 \div 18 = \dfrac{31}{18} \). It cannot be simplified, as 31 is prime.""", trick=r"Top \( 16 + 15 = 31 \), bottom \( 6 \times 3 = 18 \) → \( \dfrac{31}{18} \).")
S[43] = dict(raw=r"""Step 1: Value of the given fraction
\( \dfrac{9}{16} = 0.5625 \).
Step 2: Convert the options
\( \dfrac{11}{20} = 0.55 \), \( \dfrac{5}{8} = 0.625 \), \( \dfrac{27}{50} = 0.54 \), \( \dfrac{13}{32} = 0.40625 \).
Step 3: Compare
Only 0.625 is more than 0.5625.
Step 4: Cross-check by cross-multiplication
\( 5 \times 16 = 80 \) and \( 9 \times 8 = 72 \); since 80 > 72, \( \dfrac{5}{8} > \dfrac{9}{16} \).""", trick=r"\( \dfrac{5}{8} = \dfrac{10}{16} > \dfrac{9}{16} \).")
S[44] = dict(raw=r"""Step 1: Convert to decimals
\( \dfrac{11}{5} = 2.2 \), \( 2\dfrac{1}{4} = 2.25 \), \( \dfrac{13}{6} \approx 2.167 \), \( \dfrac{21}{10} = 2.1 \).
Step 2: Compare the whole parts
All four values lie between 2 and 3, so compare the fractional parts.
Step 3: Fractional parts
0.2, 0.25, 0.167 and 0.1 — the smallest is 0.1.
Step 4: Answer
\( \dfrac{21}{10} = 2.1 \) is the smallest.""", trick=r"Each is 2 + something: \( \dfrac{1}{5}, \dfrac{1}{4}, \dfrac{1}{6}, \dfrac{1}{10} \) → \( \dfrac{1}{10} \) smallest.")
S[45] = dict(raw=r"""Step 1: Area of the whole park
\( 9 \times 9 = 81 \) sq cm.
Step 2: Side of the inner square
The path runs along all four sides inside, so the inner side = \( 9 - 2 \times 0.5 = 8 \) cm (see the figure).
Step 3: Area of the inner square
\( 8 \times 8 = 64 \) sq cm.
Step 4: Area of the path
\( 81 - 64 = 17 \) sq cm.""", trick=r"Path inside a square: \( 4w(a - w) = 4 \times 0.5 \times 8.5 = 17 \).")
S[46] = dict(raw=r"""Step 1: Formula
Area of a rectangle = length × breadth.
Step 2: Find the breadth
\( 54 = 9 \times b \Rightarrow b = \dfrac{54}{9} = 6 \) cm.
Step 3: Add length and breadth
\( 9 + 6 = 15 \) cm.
Step 4: Check
\( 9 \times 6 = 54 \) ✓. The sum is 15 cm.""", trick=r"\( b = 54 \div 9 = 6 \) → \( 9 + 6 = 15 \).")
S[47] = dict(raw=r"""Step 1: Use the identity
\( a^{2} - b^{2} = (a + b)(a - b) \).
Step 2: Sum and difference
\( 82.5 + 69.5 = 152 \); \( 82.5 - 69.5 = 13 \).
Step 3: Numerator
\( 152 \times 13 = 1976 \).
Step 4: Divide by 26
\( \dfrac{1976}{26} = 76 \).""", trick=r"\( \dfrac{152 \times 13}{26} = \dfrac{152}{2} = 76 \).")
S[48] = dict(raw=r"""Step 1: Effect of multiplying every number
If every number is multiplied by C, the average is also multiplied by C.
Step 2: Write the equation
\( 30 \times C = 120 \).
Step 3: Solve
\( C = \dfrac{120}{30} = 4 \).
Step 4: Check with totals
Old total \( 8 \times 30 = 240 \); new total \( 240 \times 4 = 960 = 8 \times 120 \) ✓.""", trick=r"Average × C → \( C = 120 \div 30 = 4 \).")
S[49] = dict(raw=r"""Step 1: Total of all 35 observations
\( 35 \times 52 = 1820 \).
Step 2: Totals of the two groups
First 14: \( 14 \times 54 = 756 \). Last 22: \( 22 \times 54 = 1188 \).
Step 3: Spot the overlap
14 + 22 = 36, one more than 35, so the 14th observation is counted in both groups.
Step 4: Find the 14th observation
\( 756 + 1188 - 1820 = 1944 - 1820 = 124 \).""", trick=r"Overlap = \( 54 \times 36 - 52 \times 35 = 1944 - 1820 = 124 \).")
S[50] = dict(raw=r"""Step 1: Write the numbers
In ratio \( 7 : 9 \), the numbers are 7k and 9k.
Step 2: Use the HCF
7 and 9 have no common factor, so the HCF of 7k and 9k is k. Hence k = 7.
Step 3: The numbers
\( 7 \times 7 = 49 \) and \( 9 \times 7 = 63 \).
Step 4: Sum
\( 49 + 63 = 112 \).""", trick=r"Sum = \( (7 + 9) \times \) HCF \( = 16 \times 7 = 112 \).")
S[51] = dict(raw=r"""Step 1: Total mixture
\( 20 + 5 = 25 \) kg.
Step 2: Water in the mixture
5 kg.
Step 3: Percentage
\( \dfrac{5}{25} \times 100 = 20 \) percent.
Step 4: Check
Milk is \( \dfrac{20}{25} \times 100 = 80 \) percent; \( 80 + 20 = 100 \) ✓.""", trick=r"Water ÷ total = \( \dfrac{5}{25} = \dfrac{1}{5} = 20 \) percent.")
S[52] = dict(raw=r"""Step 1: Compare SP and CP
SP = ₹3000 is less than CP = ₹4500, so there is a loss.
Step 2: Loss
\( 4500 - 3000 = 1500 \), i.e. ₹1500.
Step 3: Loss percentage
\( \dfrac{1500}{4500} \times 100 = 33.33 \) percent.
Step 4: Answer
The loss is \( 33\dfrac{1}{3} \) percent ≈ 33.33 percent.""", trick=r"Loss is \( \dfrac{1}{3} \) of CP → \( 33\dfrac{1}{3} \) percent.")
S[53] = dict(raw=r"""Step 1: 30 percent of 1000
\( \dfrac{30}{100} \times 1000 = 300 \).
Step 2: Write the condition
300 is 20 percent more than A, so \( 1.2A = 300 \).
Step 3: Solve
\( A = \dfrac{300}{1.2} = 250 \).
Step 4: Check
20 percent of 250 is 50; \( 250 + 50 = 300 \) ✓.""", trick=r"\( A = 300 \times \dfrac{5}{6} = 250 \).")
S[54] = dict(raw=r"""Step 1: Set up the equation
Let the cost price be C. Profit at ₹1200 = 1200 − C; loss at ₹600 = C − 600. So \( 1200 - C = 29(C - 600) \).
Step 2: Solve for C
\( 1200 - C = 29C - 17400 \Rightarrow 30C = 18600 \Rightarrow C = 620 \).
Step 3: Profit at ₹1200
\( 1200 - 620 = 580 \), i.e. ₹580 (check: loss at ₹600 is ₹20, and \( 29 \times 20 = 580 \) ✓).
Step 4: Profit percentage
\( \dfrac{580}{620} \times 100 = \dfrac{2900}{31} \approx 93.55 \) percent.""", trick=r"\( C = \dfrac{1200 + 29 \times 600}{30} = 620 \) → profit \( \dfrac{580}{620} \approx 93.55 \) percent.")
S[55] = dict(raw=r"""Step 1: Time for the whole work
40 percent in 24 days → 100 percent in \( 24 \times \dfrac{100}{40} = 60 \) days.
Step 2: Time for 75 percent
\( 60 \times \dfrac{75}{100} = 45 \) days.
Step 3: Cross-check with unitary method
1 percent takes \( \dfrac{24}{40} = 0.6 \) day; 75 percent takes \( 75 \times 0.6 = 45 \) days.
Step 4: Answer
A will complete 75 percent of the work in 45 days.""", trick=r"\( 24 \times \dfrac{75}{40} = 45 \) days.")
S[56] = dict(raw=r"""Step 1: Assign efficiencies
A is twice as efficient as B: A does 2 units a day, B does 1 unit a day.
Step 2: Work done by A
A works for 3 days: \( 2 \times 3 = 6 \) units.
Step 3: Work done by B
B works for 6 days: \( 1 \times 6 = 6 \) units.
Step 4: Ratio
\( 6 : 6 = 1 : 1 \).""", trick=r"Work = efficiency × days: \( 2 \times 3 = 1 \times 6 \) → \( 1 : 1 \).")
S[57] = dict(raw=r"""Step 1: Distance to cover
To cross each other, the trains together cover the sum of their lengths: 700 m.
Step 2: Relative speed
In opposite directions the speeds add: 70 m/s (given as the total speed).
Step 3: Time
\( \text{time} = \dfrac{700}{70} = 10 \) seconds.
Step 4: Answer
The trains cross each other in 10 seconds.""", trick=r"Opposite directions: \( \dfrac{L_{1} + L_{2}}{s_{1} + s_{2}} = \dfrac{700}{70} = 10 \) s.")
S[58] = dict(raw=r"""Step 1: Set up the speeds
Let the speed of the boat in still water be b km/hr. Upstream = b − 4, downstream = b + 4.
Step 2: Equation for total time
\( \dfrac{80}{b - 4} + \dfrac{80}{b + 4} = 15 \).
Step 3: Test the options
For b = 12: \( \dfrac{80}{8} + \dfrac{80}{16} = 10 + 5 = 15 \) ✓.
Step 4: Confirm by solving
\( 80 \times 2b = 15(b^{2} - 16) \Rightarrow 15b^{2} - 160b - 240 = 0 \Rightarrow 3b^{2} - 32b - 48 = 0 \Rightarrow (b - 12)(3b + 4) = 0 \), so b = 12 km/hr.""", trick=r"Try the options: b = 12 gives 80 ÷ 8 + 80 ÷ 16 = 10 + 5 = 15 h.")
S[59] = dict(raw=r"""Step 1: Selling price
20 percent profit on ₹15000: \( 15000 \times 1.2 = 18000 \), i.e. ₹18000.
Step 2: Link SP and MP
A 25 percent discount means SP = 75 percent of MP: \( 0.75 \times MP = 18000 \).
Step 3: Marked price
\( MP = \dfrac{18000}{0.75} = 24000 \), i.e. ₹24000.
Step 4: Check
25 percent of 24000 is 6000; \( 24000 - 6000 = 18000 \) ✓.""", trick=r"\( MP = 15000 \times \dfrac{6}{5} \times \dfrac{4}{3} = 24000 \) → ₹24000.")
S[60] = dict(raw=r"""Step 1: Marked price of one article
\( \dfrac{300}{20} = 15 \), i.e. ₹15.
Step 2: Price after 40 percent discount
\( 15 \times 0.6 = 9 \), i.e. ₹9 each.
Step 3: Number of articles for ₹45
\( \dfrac{45}{9} = 5 \).
Step 4: Answer
5 articles can be purchased.""", trick=r"\( 15 \times 0.6 = 9 \) → \( 45 \div 9 = 5 \) articles.")
