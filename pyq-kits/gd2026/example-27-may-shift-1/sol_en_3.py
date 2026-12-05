S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 16 + 8 = 24 \).
Step 2: Multiplication
\( 24 \times 3 = 72 \).
Step 3: Add and subtract from left to right
\( 45 + 84 = 129 \); \( 129 - 59 = 70 \); \( 70 + 72 = 142 \).
Step 4: Last subtraction
\( 142 - 27 = 115 \). The value is 115.""", trick=r"\( (45 + 84 + 72) - (59 + 27) = 201 - 86 = 115 \).")
S[42] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 43 + 11 = 54 \).
Step 2: Multiplication
\( 54 \times 2 = 108 \).
Step 3: Add and subtract from left to right
\( 66 + 74 = 140 \); \( 140 - 52 = 88 \); \( 88 + 108 = 196 \).
Step 4: Last subtraction
\( 196 - 89 = 107 \). The value is 107.""", trick=r"\( (66 + 74 + 108) - (52 + 89) = 248 - 141 = 107 \).")
S[43] = dict(raw=r"""Step 1: Base root
\( 43^{2} = 1849 \), so \( \sqrt{18.49} = 4.3 \).
Step 2: Shift the decimal
Each time the decimal moves two places left under the root, it moves one place left in the answer: \( \sqrt{0.1849} = 0.43 \), \( \sqrt{0.001849} = 0.043 \), \( \sqrt{0.00001849} = 0.0043 \).
Step 3: Add
\( 4.3 + 0.43 + 0.043 + 0.0043 = 4.7773 \).
Step 4: Check
The last digit comes only from 0.0043, so the sum must end in 3 → 4.7773.""", trick=r"4.3 + 0.43 + 0.043 + 0.0043 = 4.7773.")
S[44] = dict(raw=r"""Step 1: Let the number be \( x^{2} \)
Then its positive square root is x, and \( x^{2} + x = 156 \).
Step 2: Solve
\( x^{2} + x - 156 = 0 \Rightarrow (x + 13)(x - 12) = 0 \).
Step 3: Take the positive root
\( x = 12 \) (x = −13 is rejected because the root is positive).
Step 4: Find the number
Number = \( 12^{2} = 144 \). Check: \( 144 + 12 = 156 \) ✓.""", trick=r"Try options: \( 144 + \sqrt{144} = 144 + 12 = 156 \).")
S[45] = dict(raw=r"""Step 1: Use \( (a + b)^{2} = a^{2} + 2ab + b^{2} \)
Here \( a = 3 \) and \( b = 4\sqrt{7} \).
Step 2: Each term
\( a^{2} = 9 \); \( 2ab = 2 \times 3 \times 4\sqrt{7} = 24\sqrt{7} \); \( b^{2} = 16 \times 7 = 112 \).
Step 3: Add
\( 9 + 112 + 24\sqrt{7} = 121 + 24\sqrt{7} \).
Step 4: Compare
\( 121 + K\sqrt{7} = 121 + 24\sqrt{7} \), so K = 24.""", trick=r"\( K = 2ab = 2 \times 3 \times 4 = 24 \).")
S[46] = dict(raw=r"""Step 1: Let the numbers be x and 2x
The first number is half of the second.
Step 2: Use the average
\( \dfrac{x + 2x}{2} = 72 \Rightarrow 3x = 144 \).
Step 3: Solve
\( x = 48 \).
Step 4: Check
The numbers are 48 and 96; \( \dfrac{48 + 96}{2} = 72 \) ✓. The first number is 48.""", trick=r"Sum = 144 in the ratio \( 1 : 2 \) → first = 144 ÷ 3 = 48.")
S[47] = dict(raw=r"""Step 1: Identify the AP
First term a = 53, common difference d = 2, last term l = 289.
Step 2: Number of terms
\( n = \dfrac{289 - 53}{2} + 1 = 118 + 1 = 119 \).
Step 3: Sum
\( S = \dfrac{n}{2}(a + l) = \dfrac{119}{2} \times 342 = 119 \times 171 \).
Step 4: Multiply
\( 119 \times 171 = 20349 \). The sum is 20349.""", trick=r"n = 119, average = (53 + 289) ÷ 2 = 171 → 119 × 171 = 20349.")
S[48] = dict(raw=r"""Step 1: Use the area
Area = \( \dfrac{1}{2} d_1 d_2 = 120 \Rightarrow d_1 d_2 = 240 \).
Step 2: Use the sum
\( d_1 + d_2 = 34 \Rightarrow d_1^{2} + d_2^{2} = 34^{2} - 2 \times 240 = 1156 - 480 = 676 \).
Step 3: Side of a rhombus
The diagonals bisect at right angles, so side = \( \dfrac{1}{2}\sqrt{d_1^{2} + d_2^{2}} = \dfrac{1}{2}\sqrt{676} = \dfrac{26}{2} \).
Step 4: Answer
Side = 13 cm (the diagonals are 24 cm and 10 cm: half-diagonals 12 and 5 give 13 ✓).""", trick=r"Diagonals 24 and 10 (sum 34, product 240) → side = \( \sqrt{12^{2} + 5^{2}} = 13 \).")
S[49] = dict(raw=r"""Step 1: Take 4 common
\( 4 + 8 + \ldots + 444 = 4(1 + 2 + \ldots + 111) \).
Step 2: Sum of the first 111 natural numbers
\( \dfrac{111 \times 112}{2} = 111 \times 56 = 6216 \).
Step 3: Multiply by 4
\( 4 \times 6216 = 24864 \).
Step 4: Check with the AP formula
n = 111, \( S = \dfrac{111}{2}(4 + 444) = 111 \times 224 = 24864 \) ✓.""", trick=r"\( 4 \times \dfrac{111 \times 112}{2} = 24864 \).")
S[50] = dict(raw=r"""Step 1: Total cost
\( 20 \times 44 = 880 \), i.e. ₹880.
Step 2: Let red hats = r, blue hats = 20 − r
\( 50(20 - r) + 35r = 880 \).
Step 3: Solve
\( 1000 - 15r = 880 \Rightarrow 15r = 120 \Rightarrow r = 8 \).
Step 4: Check
12 blue × ₹50 = ₹600 and 8 red × ₹35 = ₹280; total ₹880 ✓. There are 8 red hats.""", trick=r"Alligation: blue to red = \( (44 - 35) : (50 - 44) = 9 : 6 = 3 : 2 \) → red = 8.")
S[51] = dict(raw=r"""Step 1: Rule for fractions
HCF of fractions = \( \dfrac{\text{HCF of numerators}}{\text{LCM of denominators}} \) (fractions in lowest terms).
Step 2: Reduce the fractions
\( \dfrac{5}{12} \), \( \dfrac{15}{20} = \dfrac{3}{4} \), \( \dfrac{25}{30} = \dfrac{5}{6} \).
Step 3: HCF and LCM
HCF(5, 3, 5) = 1; LCM(12, 4, 6) = 12.
Step 4: Answer
HCF = \( \dfrac{1}{12} \).""", trick=r"Reduce first: HCF(5, 3, 5) ÷ LCM(12, 4, 6) = \( \dfrac{1}{12} \).")
S[52] = dict(raw=r"""Step 1: Same remainder rule
Least number = LCM(8, 14, 15, 20) + 5.
Step 2: Prime factors
\( 8 = 2^{3} \), \( 14 = 2 \times 7 \), \( 15 = 3 \times 5 \), \( 20 = 2^{2} \times 5 \).
Step 3: LCM
\( 2^{3} \times 3 \times 5 \times 7 = 840 \).
Step 4: Add the remainder
\( 840 + 5 = 845 \). Check: 845 ÷ 8 leaves 5, ÷ 14 leaves 5, ÷ 15 leaves 5, ÷ 20 leaves 5 ✓.""", trick=r"LCM 840 + 5 = 845.")
S[53] = dict(raw=r"""Step 1: Write the formula
Rate of tax = \( \dfrac{\text{tax}}{\text{value}} \times 100 \).
Step 2: Substitute
\( \dfrac{18}{200} \times 100 \).
Step 3: Simplify
\( \dfrac{1800}{200} = 9 \).
Step 4: Answer
The rate of tax is 9 percent.""", trick=r"₹18 on ₹200 = ₹9 on ₹100 → 9%.")
S[54] = dict(raw=r"""Step 1: Link the loss to CP
Loss = 25% of CP, and loss = CP − SP = ₹800.
Step 2: Find CP
\( \dfrac{25}{100} \times CP = 800 \Rightarrow CP = 3200 \).
Step 3: Find SP
\( SP = 3200 - 800 = 2400 \), i.e. ₹2400.
Step 4: Check
\( \dfrac{800}{3200} \times 100 = 25\% \) ✓. The selling price is ₹2400.""", trick=r"25% = ₹800 → CP ₹3200 → SP = 75% of CP = ₹2400.")
S[55] = dict(raw=r"""Step 1: Food left after 30 days
Food for 100 men for 90 days; 30 days are used, so the rest is enough for 100 men for 60 days.
Step 2: Food in man-days
\( 100 \times 60 = 6000 \) man-days remain.
Step 3: New group
\( 100 + 100 = 200 \) men.
Step 4: Days
\( \dfrac{6000}{200} = 30 \) days.""", trick=r"Men double → days halve: 60 ÷ 2 = 30.")
S[56] = dict(raw=r"""Step 1: Work done by A
\( 2 \times 5 = 10 \) units.
Step 2: Work done by B
\( 6 \times 3 = 18 \) units.
Step 3: Share wages in the ratio of work
A to B = \( 10 : 18 = 5 : 9 \); total 14 parts = ₹2800, so 1 part = ₹200.
Step 4: Shares
A = \( 5 \times 200 = 1000 \), i.e. ₹1000; B = \( 9 \times 200 = 1800 \), i.e. ₹1800.""", trick=r"Units 10 and 18 → ₹2800 ÷ 28 = ₹100 per unit → ₹1000, ₹1800.")
S[57] = dict(raw=r"""Step 1: Same units
Convert B's speed: \( 10 \times \dfrac{18}{5} = 36 \) km/h.
Step 2: Distance in one hour
A covers 25 km; B covers 36 km.
Step 3: Ratio
\( 25 : 36 \) (no common factor).
Step 4: Answer
The ratio of distances is \( 25 : 36 \).""", trick=r"m/s × 18/5 → 10 m/s = 36 km/h → \( 25 : 36 \).")
S[58] = dict(raw=r"""Step 1: Speed in metres per minute
90 km/h = 90000 m in 60 minutes = 1500 m per minute.
Step 2: Distance in 12 minutes
\( 1500 \times 12 = 18000 \) m.
Step 3: Distance covered = train + platform
Both lengths are equal, so \( 2L = 18000 \).
Step 4: Answer
\( L = 9000 \) m. The platform is 9000 m long.""", trick=r"1.5 km/min × 12 = 18 km = 2L → L = 9000 m.")
S[59] = dict(raw=r"""Step 1: Take CP = 100
30% loss → SP = 70.
Step 2: Discount
Discount = \( \dfrac{5}{9} \times 70 = \dfrac{350}{9} \).
Step 3: Marked price
MP = SP + discount = \( 70 + \dfrac{350}{9} = \dfrac{980}{9} \).
Step 4: Ratio
MP to CP = \( \dfrac{980}{9} : 100 = 980 : 900 = 49 : 45 \).""", trick=r"MP = SP × (1 + 5/9) = 70 × 14/9 → MP to CP = \( 980 : 900 = 49 : 45 \).")
S[60] = dict(raw=r"""Step 1: Selling price
25% discount on ₹4000: \( SP = 4000 \times \dfrac{75}{100} = 3000 \), i.e. ₹3000.
Step 2: Link SP to CP
20% profit means \( SP = \dfrac{120}{100} \times CP \).
Step 3: Find CP
\( CP = 3000 \times \dfrac{100}{120} = 2500 \), i.e. ₹2500.
Step 4: Check
\( 2500 \times 1.2 = 3000 \) ✓. The cost price is ₹2500.""", trick=r"\( 4000 \times \dfrac{3}{4} \times \dfrac{5}{6} = 2500 \).")
