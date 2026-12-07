S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 55 + 12 = 67 \).
Step 2: Multiplication
\( 27 \times 2 = 54 \).
Step 3: Work from left to right
\( 88 - 43 = 45 \); \( 45 + 67 = 112 \); \( 112 - 54 = 58 \).
Step 4: Last addition
\( 58 + 96 = 154 \). The value is 154.""", trick=r"\( (88 + 67 + 96) - (43 + 54) = 251 - 97 = 154 \).")
S[42] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 38 + 26 = 64 \).
Step 2: Multiplication
\( 64 \times 2 = 128 \).
Step 3: Add the positive terms
\( 63 + 89 + 51 + 17 = 220 \).
Step 4: Subtract
\( 220 - 128 = 92 \). The value is 92.""", trick=r"\( (63 + 89 + 51 + 17) - 128 = 220 - 128 = 92 \).")
S[43] = dict(raw=r"""Step 1: Use an identity
\( a^4 - b^4 = (a^2 + b^2)(a^2 - b^2) \).
Step 2: Cancel
\( \dfrac{a^4 - b^4}{a^2 + b^2} = a^2 - b^2 \), with \( a = 0.8 \) and \( b = 0.5 \).
Step 3: Square
\( (0.8)^2 = 0.64 \) and \( (0.5)^2 = 0.25 \).
Step 4: Subtract
\( 0.64 - 0.25 = 0.39 \).""", trick=r"\( \dfrac{a^4 - b^4}{a^2 + b^2} = a^2 - b^2 = 0.64 - 0.25 = 0.39 \).")
S[44] = dict(raw=r"""Step 1: Form the equation
Let the number be \( x \). Then \( x + x^3 = 130 \).
Step 2: Try small cubes
\( 4^3 = 64 \) and \( 64 + 4 = 68 \) — too small; \( 5^3 = 125 \) and \( 125 + 5 = 130 \) ✓.
Step 3: Only one answer
\( x + x^3 \) keeps increasing as \( x \) increases, so no other positive number gives 130.
Step 4: Check the options
2 gives \( 2 + 8 = 10 \), 3 gives \( 3 + 27 = 30 \), 6 gives \( 6 + 216 = 222 \). The number is 5.""", trick=r"Cube near 130 is 125 = \( 5^3 \); \( 125 + 5 = 130 \) → 5.")
S[45] = dict(raw=r"""Step 1: First root
\( \sqrt{625} = 25 \), because \( 25^2 = 625 \).
Step 2: Second root
\( \sqrt{0.25} = 0.5 \), because \( 0.5^2 = 0.25 \).
Step 3: Third root
\( \sqrt{0.0004} = 0.02 \), because \( 0.02^2 = 0.0004 \).
Step 4: Add
\( 25 + 0.5 + 0.02 = 25.52 \).""", trick=r"Halve the decimal places under the root: \( 25 + 0.5 + 0.02 = 25.52 \).")
S[46] = dict(raw=r"""Step 1: Find the other diagonal
Area of a rhombus = \( \dfrac{1}{2} \times d_1 \times d_2 \), so \( 384 = \dfrac{1}{2} \times 24 \times d_2 \Rightarrow d_2 = \dfrac{768}{24} = 32 \) cm.
Step 2: Halve the diagonals
The diagonals bisect each other at right angles, so the halves are \( 24 \div 2 = 12 \) cm and \( 32 \div 2 = 16 \) cm (see the figure).
Step 3: Use Pythagoras
Each side is the hypotenuse of a right triangle with legs 12 cm and 16 cm: side = \( \sqrt{12^2 + 16^2} = \sqrt{144 + 256} = \sqrt{400} = 20 \) cm.
Step 4: Check
With diagonals 24 cm and 32 cm, area = \( \dfrac{1}{2} \times 24 \times 32 = 384 \) sq cm ✓. The side is 20 cm.""", trick=r"\( d_2 = \dfrac{2 \times 384}{24} = 32 \); side = \( \sqrt{12^2 + 16^2} = 20 \) (a 3-4-5 triangle × 4).")
S[47] = dict(raw=r"""Step 1: Formula for the sum of cubes
\( 1^3 + 2^3 + \ldots + n^3 = \left(\dfrac{n(n+1)}{2}\right)^2 \).
Step 2: Sum up to 25
\( \left(\dfrac{25 \times 26}{2}\right)^2 = 325^2 = 105625 \).
Step 3: Sum up to 10
\( \left(\dfrac{10 \times 11}{2}\right)^2 = 55^2 = 3025 \).
Step 4: Subtract
\( 11^3 + \ldots + 25^3 = 105625 - 3025 = 102600 \).""", trick=r"\( 325^2 - 55^2 = (325 - 55)(325 + 55) = 270 \times 380 = 102600 \).")
S[48] = dict(raw=r"""Step 1: Count the terms
The terms are \( 2 \times 1, 2 \times 2, \ldots, 2 \times 195 \), because \( 390 \div 2 = 195 \). So there are 195 terms.
Step 2: Formula
Sum of the first n even numbers = \( n(n + 1) \).
Step 3: Substitute
\( 195 \times 196 \).
Step 4: Multiply
\( 195 \times 196 = 195 \times 200 - 195 \times 4 = 39000 - 780 = 38220 \).""", trick=r"Sum of first n even numbers = \( n(n+1) = 195 \times 196 = 38220 \).")
S[49] = dict(raw=r"""Step 1: Write the two averages
Average of l and m = \( \dfrac{l + m}{2} \); average of m and n = \( \dfrac{m + n}{2} \).
Step 2: Form the equation
\( \dfrac{l + m}{2} - \dfrac{m + n}{2} = 32 \).
Step 3: Simplify
\( \dfrac{l - n}{2} = 32 \), because m cancels.
Step 4: Solve
\( l - n = 64 \).""", trick=r"Common term cancels → difference of l and n = \( 2 \times 32 = 64 \).")
S[50] = dict(raw=r"""Step 1: Total of all 25 observations
\( 25 \times 48 = 1200 \).
Step 2: Totals of the two groups
First 10: \( 10 \times 50 = 500 \). Last 16: \( 16 \times 45 = 720 \).
Step 3: Find the overlap
\( 10 + 16 = 26 \), one more than 25 — so the 10th observation is counted in both groups.
Step 4: Value of the 10th observation
\( 500 + 720 - 1200 = 20 \).""", trick=r"(First 10 total + last 16 total) − total of 25 = \( 500 + 720 - 1200 = 20 \).")
S[51] = dict(raw=r"""Step 1: Factorise
\( 15 = 3 \times 5 \), \( 25 = 5 \times 5 \), \( 35 = 5 \times 7 \).
Step 2: Common factors
The only prime factor common to all three numbers is 5.
Step 3: HCF
HCF = 5.
Step 4: Check
\( 15 \div 5 = 3 \), \( 25 \div 5 = 5 \), \( 35 \div 5 = 7 \), and 3, 5, 7 have no common factor ✓. The HCF is 5.""", trick=r"All are multiples of 5, and 3, 5, 7 share nothing more → HCF 5.")
S[52] = dict(raw=r"""Step 1: Area of the floor
Each tile is a square of side 100 cm, so 6 tiles cover \( 6 \times 100 \times 100 = 60000 \) sq cm.
Step 2: Whole tiles only
The floor is completely tiled, so both its length and breadth must be whole multiples of 100 cm.
Step 3: Possible shapes
6 tiles can be arranged as \( 1 \times 6 \) or \( 2 \times 3 \), giving floors of \( 100 \times 600 \) cm or \( 200 \times 300 \) cm.
Step 4: Check the options
\( 150 \times 450 \) and \( 250 \times 200 \) are not multiples of 100 on both sides, and \( 200 \times 400 = 80000 \) sq cm would need 8 tiles. Only \( 100 \times 600 \) is possible.""", trick=r"Sides must be multiples of 100 and area \( 6 \times 10000 \) → \( 100 \times 600 \).")
S[53] = dict(raw=r"""Step 1: Let the number be N
\( \dfrac{3}{7} \times \dfrac{70}{100} \times N = 900 \).
Step 2: Simplify the fraction
\( \dfrac{3}{7} \times \dfrac{70}{100} = \dfrac{210}{700} = \dfrac{3}{10} \).
Step 3: Solve
\( \dfrac{3}{10} \times N = 900 \Rightarrow N = \dfrac{900 \times 10}{3} = 3000 \).
Step 4: Check
70% of 3000 = 2100, and \( \dfrac{3}{7} \times 2100 = 900 \) ✓. The number is 3000.""", trick=r"\( \dfrac{3}{7} \) of 70% = 30% → \( 900 \div 0.3 = 3000 \).")
S[54] = dict(raw=r"""Step 1: Relation between SP and CP
With a 25% loss, SP = \( 75\% \) of CP.
Step 2: Find CP
\( 0.75 \times \text{CP} = 150 \Rightarrow \text{CP} = \dfrac{150}{0.75} = 200 \).
Step 3: Find the loss
Loss = CP − SP = \( 200 - 150 = 50 \).
Step 4: Check
\( \dfrac{50}{200} \times 100 = 25\% \) ✓. The loss is ₹50.""", trick=r"Loss = \( \dfrac{25}{75} \times \text{SP} = \dfrac{1}{3} \times 150 = 50 \).")
S[55] = dict(raw=r"""Step 1: Total work in man-days
\( 8 \times 48 = 384 \) man-days for the whole work.
Step 2: Half the work
\( \dfrac{1}{2} \times 384 = 192 \) man-days.
Step 3: Men needed in 16 days
\( \dfrac{192}{16} = 12 \) men.
Step 4: Check with \( \dfrac{M_1 D_1}{W_1} = \dfrac{M_2 D_2}{W_2} \)
\( \dfrac{8 \times 48}{1} = \dfrac{M_2 \times 16}{1/2} \Rightarrow M_2 = \dfrac{384}{32} = 12 \) ✓.""", trick=r"\( M_2 = \dfrac{8 \times 48 \times \dfrac{1}{2}}{16} = 12 \).")
S[56] = dict(raw=r"""Step 1: Write the efficiencies
Let P, Q and R be the work done per day. Q + R = 6P and P + R = 2Q.
Step 2: Express everything in P
From Q + R = 6P: P + Q + R = 7P. From P + R = 2Q: P + Q + R = 3Q. So \( 3Q = 7P \Rightarrow Q = \dfrac{7P}{3} \).
Step 3: Use the 4 days together
P + Q + R finish the work in 4 days, so \( 7P = \dfrac{1}{4} \Rightarrow P = \dfrac{1}{28} \) of the work per day, and \( Q = \dfrac{7}{3} \times \dfrac{1}{28} = \dfrac{1}{12} \).
Step 4: Days for Q alone
Q does \( \dfrac{1}{12} \) of the work per day, so Q alone needs 12 days. (Check: \( 3Q = 7P \) gives P + Q + R = \( \dfrac{3}{12} = \dfrac{1}{4} \) ✓.)""", trick=r"P + Q + R = 3Q → Q alone takes \( 3 \times 4 = 12 \) days.")
S[57] = dict(raw=r"""Step 1: Convert the time
9 hours 30 minutes = 9.5 hours.
Step 2: Find the distance
Distance = speed × time = \( 12 \times 9.5 = 114 \) km.
Step 3: Speed of the cycle
\( \dfrac{114}{6} = 19 \) km/hr.
Step 4: Check
\( 19 \times 6 = 114 \) km ✓. The cycle's speed is 19 km/hr.""", trick=r"Same distance → speed × time constant: \( \dfrac{12 \times 9.5}{6} = 19 \).")
S[58] = dict(raw=r"""Step 1: First part of the journey
Time for 80 km at 40 km/hr = \( \dfrac{80}{40} = 2 \) hours.
Step 2: Second part
Distance at 60 km/hr for 3 hours = \( 60 \times 3 = 180 \) km.
Step 3: Totals
Total distance = \( 80 + 180 = 260 \) km; total time = \( 2 + 3 = 5 \) hours.
Step 4: Average speed
\( \dfrac{260}{5} = 52 \) km/hr.""", trick=r"Average speed = total distance ÷ total time = \( \dfrac{260}{5} = 52 \).")
S[59] = dict(raw=r"""Step 1: Take CP = 100
A 20% profit gives SP = 120.
Step 2: Find the discount
Discount = \( \dfrac{3}{5} \times 120 = 72 \).
Step 3: Find the MP
MP = SP + discount = \( 120 + 72 = 192 \).
Step 4: CP as a percent of MP
\( \dfrac{100}{192} \times 100 = 52.083\ldots \approx 52.08\% \).""", trick=r"CP 100 → SP 120 → MP = \( 120 \times \dfrac{8}{5} = 192 \) → \( \dfrac{100}{192} = 52.08\% \).")
S[60] = dict(raw=r"""Step 1: Find the CP
MP is 50% more than CP: \( 1.5 \times \text{CP} = 1500 \Rightarrow \text{CP} = 1000 \).
Step 2: Profit
45% of 1000 = 450.
Step 3: Selling price
SP = \( 1000 + 450 = 1450 \).
Step 4: Check
Discount = \( 1500 - 1450 = 50 \), which is about 3.33% of the MP, and profit = \( \dfrac{450}{1000} = 45\% \) ✓. The SP is ₹1450.""", trick=r"CP = \( \dfrac{1500}{1.5} = 1000 \) → SP = \( 1000 \times 1.45 = 1450 \).")
