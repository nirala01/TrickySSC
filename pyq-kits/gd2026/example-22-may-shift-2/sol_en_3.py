S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 33 + 27 = 60 \).
Step 2: Multiply
\( 60 \times 2 = 120 \).
Step 3: Add and subtract from left to right
\( 94 + 36 = 130 \), \( 130 - 58 = 72 \), \( 72 + 120 = 192 \).
Step 4: Last subtraction
\( 192 - 91 = 101 \).""", trick=r"\( 94 + 36 - 58 = 72 \); \( 72 + 120 - 91 = 101 \).")
S[42] = dict(raw=r"""Step 1: Bracket first
\( 39 \div 3 = 13 \).
Step 2: "of" means multiplication
\( 33 \text{ of } 1 = 33 \times 1 = 33 \).
Step 3: Rewrite the expression
\( 72 + 89 - 13 + 26 - 14 + 33 \).
Step 4: Simplify
Positives: \( 72 + 89 + 26 + 33 = 220 \). Negatives: \( 13 + 14 = 27 \). Value \( = 220 - 27 = 193 \).""", trick=r"Add all positives (220), subtract all negatives (27) → 193.")
S[43] = dict(raw=r"""Step 1: Total work in man-hours
Work \( = \) men \( \times \) days \( \times \) hours per day \( = 8 \times 18 \times 6 = 864 \) man-hours.
Step 2: Set up the new situation
Let M men finish it in 12 days at 8 hours a day: \( M \times 12 \times 8 = 96M \).
Step 3: Equate the work
\( 96M = 864 \Rightarrow M = \dfrac{864}{96} = 9 \).
Step 4: Answer
9 men are required.""", trick=r"\( M_1D_1H_1 = M_2D_2H_2 \): \( 8 \times 18 \times 6 = M \times 12 \times 8 \) → \( M = 9 \).")
S[44] = dict(raw=r"""Step 1: Bracket first
\( \dfrac{1}{3} \times \dfrac{2}{5} = \dfrac{2}{15} \).
Step 2: Take the LCM of 6 and 15
LCM \( = 30 \): \( \dfrac{5}{6} = \dfrac{25}{30} \) and \( \dfrac{2}{15} = \dfrac{4}{30} \).
Step 3: Subtract
\( \dfrac{25}{30} - \dfrac{4}{30} = \dfrac{21}{30} \).
Step 4: Simplify
\( \dfrac{21}{30} = \dfrac{7}{10} \).""", trick=r"\( 0.8333 - 0.1333 = 0.7 = \dfrac{7}{10} \).")
S[45] = dict(raw=r"""Step 1: Convert the limits to decimals
\( 3\dfrac{1}{5} = 3.2 \) and \( 3\dfrac{3}{5} = 3.6 \). We need a fractional part between 0.2 and 0.6.
Step 2: Check the fractional parts of the options
\( \dfrac{7}{11} \approx 0.64 \), \( \dfrac{2}{5} = 0.4 \), \( \dfrac{7}{10} = 0.7 \), \( \dfrac{9}{11} \approx 0.82 \).
Step 3: Compare
Only 0.4 lies between 0.2 and 0.6; the other three are all more than 0.6.
Step 4: Answer
\( 3\dfrac{2}{5} = 3.4 \) lies between \( 3\dfrac{1}{5} \) and \( 3\dfrac{3}{5} \) — it is exactly in the middle.""", trick=r"Between \( \dfrac{1}{5} \) and \( \dfrac{3}{5} \) the middle is \( \dfrac{2}{5} \) → \( 3\dfrac{2}{5} \).")
S[46] = dict(raw=r"""Step 1: Count the terms
From 21 to 60 there are \( 60 - 21 + 1 = 40 \) terms.
Step 2: Formula for an AP sum
Sum \( = \dfrac{n}{2} \times (\text{first} + \text{last}) \).
Step 3: Substitute
Sum \( = \dfrac{40}{2} \times (21 + 60) = 20 \times 81 \).
Step 4: Calculate
\( 20 \times 81 = 1620 \).""", trick=r"Sum 1 to 60 minus sum 1 to 20: \( 1830 - 210 = 1620 \).")
S[47] = dict(raw=r"""Step 1: Formula for area
Area of a square \( = \text{side}^2 \).
Step 2: Find the side
\( \text{side}^2 = 64 \Rightarrow \text{side} = \sqrt{64} = 8 \) cm.
Step 3: Formula for perimeter
Perimeter \( = 4 \times \text{side} \).
Step 4: Calculate
Perimeter \( = 4 \times 8 = 32 \) cm.""", trick=r"Perimeter \( = 4\sqrt{\text{area}} = 4 \times 8 = 32 \).")
S[48] = dict(raw=r"""Step 1: Find the side
\( \text{side}^2 = 121 \Rightarrow \text{side} = \sqrt{121} = 11 \) cm.
Step 2: Formula for the diagonal
Diagonal of a square \( = \text{side} \times \sqrt{2} \).
Step 3: Substitute
Diagonal \( = 11\sqrt{2} \) cm.
Step 4: Check with area
Area \( = \dfrac{\text{diagonal}^2}{2} = \dfrac{(11\sqrt{2})^2}{2} = \dfrac{242}{2} = 121 \) ✓.""", trick=r"Diagonal \( = \sqrt{2 \times \text{area}} = \sqrt{242} = 11\sqrt{2} \).")
S[49] = dict(raw=r"""Step 1: Identify the AP
28, 30, 32, …, 108: first term 28, common difference 2.
Step 2: Count the terms
\( n = \dfrac{108 - 28}{2} + 1 = 40 + 1 = 41 \).
Step 3: Formula for the sum
Sum \( = \dfrac{n}{2} \times (\text{first} + \text{last}) = \dfrac{41}{2} \times (28 + 108) \).
Step 4: Calculate
\( \dfrac{41}{2} \times 136 = 41 \times 68 = 2788 \).""", trick=r"Average term \( = \dfrac{28 + 108}{2} = 68 \); \( 41 \times 68 = 2788 \).")
S[50] = dict(raw=r"""Step 1: Key idea
If the same number M is subtracted from every number, the average also falls by exactly M.
Step 2: Write the equation
New average \( = 54 - M \).
Step 3: Use the given new average
\( 54 - M = 42 \).
Step 4: Solve
\( M = 54 - 42 = 12 \). (Check with totals: \( 24 \times 54 - 24M = 24 \times 42 \Rightarrow 24M = 288 \Rightarrow M = 12 \).)""", trick=r"Subtract M from each → average drops by M: \( 54 - 42 = 12 \).")
S[51] = dict(raw=r"""Step 1: Total marks of 20 boys
\( 20 \times 44 = 880 \).
Step 2: Total marks of the remaining 18 boys
New average \( = 44 - 4 = 40 \), so total \( = 18 \times 40 = 720 \).
Step 3: Sum of the highest and lowest marks
\( 880 - 720 = 160 \).
Step 4: Their average
\( \dfrac{160}{2} = 80 \).""", trick=r"\( 880 - 720 = 160 \) for two boys → average 80.")
S[52] = dict(raw=r"""Step 1: Prime factorisation
\( 84 = 2^2 \times 3 \times 7 \).
Step 2: Odd factors have no factor 2
So the odd factors are exactly the factors of \( 3 \times 7 = 21 \).
Step 3: Count them
Factors of 21: 1, 3, 7, 21. Formula: \( (1 + 1)(1 + 1) = 4 \).
Step 4: Answer
84 has 4 odd factors (out of \( (2 + 1)(1 + 1)(1 + 1) = 12 \) factors in all).""", trick=r"Drop the power of 2: odd factors of 84 = factors of 21 = 4.")
S[53] = dict(raw=r"""Step 1: Key idea
If a number leaves the same remainder with all of them, it divides the differences between them exactly.
Step 2: Find the differences
\( 127 - 91 = 36 \), \( 199 - 127 = 72 \), \( 235 - 199 = 36 \).
Step 3: HCF of the differences
HCF\( (36, 72, 36) = 36 \).
Step 4: Check
\( 91 = 2 \times 36 + 19 \), \( 127 = 3 \times 36 + 19 \), \( 199 = 5 \times 36 + 19 \), \( 235 = 6 \times 36 + 19 \) — remainder 19 every time ✓.""", trick=r"Same remainder → HCF of differences: HCF\( (36, 72) = 36 \).")
S[54] = dict(raw=r"""Step 1: Formula
Profit \( = \) CP \( \times \dfrac{\text{Profit}\%}{100} \).
Step 2: Substitute
Profit \( = 450 \times \dfrac{20}{100} \).
Step 3: Calculate
\( 450 \times 0.2 = 90 \).
Step 4: Answer
The profit is ₹90 (and SP \( = 450 + 90 = 540 \)).""", trick=r"20% = one-fifth → \( \dfrac{450}{5} = 90 \).")
S[55] = dict(raw=r"""Step 1: The difference is the profit
SP − CP \( = 100 \), and this profit is 40% of CP.
Step 2: Find CP
\( 40\% \) of CP \( = 100 \Rightarrow \) CP \( = \dfrac{100 \times 100}{40} = 250 \).
Step 3: Find SP
SP \( = 250 + 100 = 350 \).
Step 4: Check
\( \dfrac{100}{250} \times 100 = 40\% \) ✓. The selling price is ₹350.""", trick=r"40% → 100 means CP 250, SP \( = 250 + 100 = 350 \).")
S[56] = dict(raw=r"""Step 1: Let the numbers be a (first) and b (second)
\( a + b = \dfrac{40}{25}a = 1.6a \).
Step 2: Find b
\( b = 1.6a - a = 0.6a \).
Step 3: Convert to a percentage
\( \dfrac{b}{a} \times 100 = 0.6 \times 100 = 60\% \).
Step 4: Answer
The second number is 60% of the first.""", trick=r"\( \dfrac{40}{25} - 1 = \dfrac{15}{25} = 60\% \).")
S[57] = dict(raw=r"""Step 1: Work done by each
A: \( 7 \times 2 = 14 \) units. B: \( 5 \times 4 = 20 \) units.
Step 2: Wages are shared in the ratio of work done
Ratio of A to B \( = 14 \) to \( 20 \) \( = 7 \) to \( 10 \); total \( 34 \) units.
Step 3: Value of one unit
\( \dfrac{4250}{34} = 125 \).
Step 4: Difference of shares
A gets \( 14 \times 125 = 1750 \), B gets \( 20 \times 125 = 2500 \). Difference \( = 2500 - 1750 = 750 \).""", trick=r"Difference of work \( = 20 - 14 = 6 \) units \( \times 125 = 750 \).")
S[58] = dict(raw=r"""Step 1: Total distance
\( 44 + 76 = 120 \) km.
Step 2: Total time
30 hours, at one constant speed.
Step 3: Formula
Speed \( = \dfrac{\text{Distance}}{\text{Time}} \).
Step 4: Calculate
Speed \( = \dfrac{120}{30} = 4 \) km/hr.""", trick=r"Same speed → total distance ÷ total time \( = \dfrac{120}{30} = 4 \).")
S[59] = dict(raw=r"""Step 1: Cross-multiply
\( 5(4x + 3y) = 14(4x - 3y) \).
Step 2: Expand
\( 20x + 15y = 56x - 42y \).
Step 3: Collect terms
\( 15y + 42y = 56x - 20x \Rightarrow 57y = 36x \).
Step 4: Ratio
\( \dfrac{x}{y} = \dfrac{57}{36} \), i.e. \( x : y = 57 : 36 \) (which also equals \( 19 : 12 \)).""", trick=r"Componendo–dividendo: \( \dfrac{8x}{6y} = \dfrac{19}{9} \) → \( \dfrac{x}{y} = \dfrac{57}{36} \).")
S[60] = dict(raw=r"""Step 1: Take values from the ratio
Expenditure \( = 7 \) parts, savings \( = 2 \) parts, so income \( = 9 \) parts.
Step 2: Increase in savings
Savings rise by \( \dfrac{1}{3} \) of income \( = \dfrac{1}{3} \times 9 = 3 \) parts. New savings \( = 2 + 3 = 5 \).
Step 3: New expenditure
Income is unchanged, so expenditure \( = 9 - 5 = 4 \) parts.
Step 4: New ratio
Expenditure to savings \( = 4 \) to \( 5 \), i.e. \( 4 : 5 \).""", trick=r"Income 9: savings \( 2 + 3 = 5 \), expenditure \( 9 - 5 = 4 \) → \( 4 : 5 \).")
