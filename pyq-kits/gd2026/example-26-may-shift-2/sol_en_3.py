S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 36 + 12 = 48 \).
Step 2: Multiply
\( 78 \times 2 = 156 \).
Step 3: Add and subtract from left to right
\( 156 - 59 = 97 \), \( 97 + 64 = 161 \), \( 161 - 48 = 113 \).
Step 4: Answer
The value is 113.""", trick=r"156 − 59 + 64 − 48 = 113.")
S[42] = dict(raw=r"""Step 1: Solve the bracket first
\( 39 + 27 = 66 \).
Step 2: Multiply
\( 45 \times 2 = 90 \).
Step 3: Add and subtract from left to right
\( 74 + 88 = 162 \), \( 162 - 66 = 96 \), \( 96 + 90 = 186 \), \( 186 - 91 = 95 \).
Step 4: Answer
The value is 95.""", trick=r"162 − 66 + 90 − 91 = 95.")
S[43] = dict(raw=r"""Step 1: Root of the first term
\( \sqrt{30.25} = 5.5 \) because \( 55^{2} = 3025 \).
Step 2: Roots of the other terms
Each time the decimal moves 2 places, the root moves 1 place: \( \sqrt{0.3025} = 0.55 \), \( \sqrt{0.003025} = 0.055 \), \( \sqrt{0.00003025} = 0.0055 \).
Step 3: Add
\( 5.5 + 0.55 + 0.055 + 0.0055 = 6.1105 \).
Step 4: Answer
The value is 6.1105.""", trick=r"√3025 = 55 → 5.5 + 0.55 + 0.055 + 0.0055 = 6.1105.")
S[44] = dict(raw=r"""Step 1: Form the equation
Let the number be \( x \). Then \( x + \sqrt{x} = 30 \).
Step 2: Substitute
Put \( \sqrt{x} = y \): \( y^{2} + y - 30 = 0 \), i.e. \( (y + 6)(y - 5) = 0 \).
Step 3: Take the positive root
\( y = 5 \) (the square root is positive), so \( x = 5^{2} = 25 \).
Step 4: Check
\( 25 + \sqrt{25} = 25 + 5 = 30 \) ✓. The number is 25.""", trick=r"Try the options: 25 + 5 = 30.")
S[45] = dict(raw=r"""Step 1: Find the first root
\( \sqrt{18.49} = 4.3 \) because \( 43^{2} = 1849 \).
Step 2: Find the second root
\( \sqrt{29 + x^{2}} = 19.3 - 4.3 = 15 \).
Step 3: Square both sides
\( 29 + x^{2} = 225 \), so \( x^{2} = 196 \).
Step 4: Answer
\( x = \sqrt{196} = 14 \). Check: \( 29 + 196 = 225 = 15^{2} \) ✓.""", trick=r"4.3 + 15 = 19.3 → 29 + x² = 225 → x = 14.")
S[46] = dict(raw=r"""Step 1: Formula for the sum of cubes
\( 1^{3} + 2^{3} + \ldots + n^{3} = \left( \dfrac{n(n + 1)}{2} \right)^{2} \).
Step 2: Sum up to 40
\( \left( \dfrac{40 \times 41}{2} \right)^{2} = 820^{2} = 672400 \).
Step 3: Sum up to 10
\( \left( \dfrac{10 \times 11}{2} \right)^{2} = 55^{2} = 3025 \).
Step 4: Subtract
\( 672400 - 3025 = 669375 \).""", trick=r"(Sum 1→40)² − (Sum 1→10)² = 820² − 55² = 669375.")
S[47] = dict(raw=r"""Step 1: Recognise the AP
First term \( a = 4 \), common difference \( d = 4 \), last term 328.
Step 2: Number of terms
\( n = \dfrac{328}{4} = 82 \).
Step 3: Sum formula
\( S = \dfrac{n}{2}(a + l) = \dfrac{82}{2}(4 + 328) = 41 \times 332 \).
Step 4: Answer
\( 41 \times 332 = 13612 \).""", trick=r"4(1 + 2 + … + 82) = 4 × 3403 = 13612.")
S[48] = dict(raw=r"""Step 1: Old total
\( 11 \times 12 = 132 \).
Step 2: Each number becomes 5 times
The new total is \( 132 \times 5 = 660 \).
Step 3: New average
\( \dfrac{660}{11} = 60 \).
Step 4: Shortcut check
Multiplying every number by 5 multiplies the average by 5: \( 12 \times 5 = 60 \) ✓.""", trick=r"Every number × 5 → average × 5 = 60.")
S[49] = dict(raw=r"""Step 1: Property of a parallelogram
Adjacent angles of a parallelogram add up to \( 180^{\circ} \) (they are co-interior angles between parallel sides).
Step 2: Write the equation
\( 95^{\circ} + x = 180^{\circ} \).
Step 3: Solve
\( x = 180^{\circ} - 95^{\circ} = 85^{\circ} \).
Step 4: Answer
The adjacent angle is 85°.""", trick=r"Adjacent angles sum to 180° → 180 − 95 = 85.")
S[50] = dict(raw=r"""Step 1: List the odd numbers between 4 and 24
5, 7, 9, …, 23.
Step 2: Count them
\( n = \dfrac{23 - 5}{2} + 1 = 10 \).
Step 3: Average of an AP
Average = \( \dfrac{\text{first} + \text{last}}{2} = \dfrac{5 + 23}{2} = 14 \).
Step 4: Check
Sum = \( 10 \times 14 = 140 \), and \( 5 + 7 + \ldots + 23 = 140 \) ✓. The average is 14.""", trick=r"Average of an AP = (5 + 23) ÷ 2 = 14.")
S[51] = dict(raw=r"""Step 1: Write every fraction in lowest terms first
\( \dfrac{24}{81} = \dfrac{8}{27} \) (divide by 3); \( \dfrac{8}{9} \) and \( \dfrac{16}{27} \) are already in lowest terms.
Step 2: Use the formula
HCF of fractions = \( \dfrac{\text{HCF of numerators}}{\text{LCM of denominators}} \).
Step 3: Apply it to 8/9, 16/27, 8/27
HCF(8, 16, 8) = 8 and LCM(9, 27, 27) = 27, so the HCF is \( \dfrac{8}{27} \).
Step 4: Check
\( \dfrac{8}{9} \div \dfrac{8}{27} = 3 \), \( \dfrac{16}{27} \div \dfrac{8}{27} = 2 \), \( \dfrac{24}{81} \div \dfrac{8}{27} = 1 \): all whole numbers ✓. (Using 24/81 without reducing gives the smaller common factor 8/81 — the trap.)""", trick=r"Reduce 24/81 to 8/27 first → HCF(8, 16, 8) ÷ LCM(9, 27, 27) = 8/27.")
S[52] = dict(raw=r"""Step 1: Write the numbers using the ratio
Let the numbers be \( 5k \) and \( 6k \).
Step 2: Use the HCF
5 and 6 have no common factor, so the HCF of \( 5k \) and \( 6k \) is \( k \). Hence \( k = 4 \).
Step 3: Find the numbers
\( 5 \times 4 = 20 \) and \( 6 \times 4 = 24 \).
Step 4: Sum
\( 20 + 24 = 44 \).""", trick=r"(5 + 6) × HCF = 11 × 4 = 44.")
S[53] = dict(raw=r"""Step 1: Relation between SP and CP at a loss
SP = \( \text{CP} \times \dfrac{100 - \text{loss}\%}{100} \).
Step 2: Substitute
\( 336 = \text{CP} \times \dfrac{70}{100} \).
Step 3: Solve
CP = \( \dfrac{336 \times 100}{70} = 480 \).
Step 4: Check
30% of ₹480 = ₹144, and \( 480 - 144 = 336 \) ✓. The cost price is ₹480.""", trick=r"70% = 336 → 100% = 480.")
S[54] = dict(raw=r"""Step 1: Failed percentage
\( 100\% - 60\% = 40\% \) failed.
Step 2: Total students
\( 40\% = 30000 \), so total = \( \dfrac{30000 \times 100}{40} = 75000 \).
Step 3: Passed students
\( 60\% \) of 75000 = \( 45000 \).
Step 4: Check
\( 45000 + 30000 = 75000 \) ✓. 45000 students passed.""", trick=r"40% = 30000 → 60% = 45000.")
S[55] = dict(raw=r"""Step 1: Work left after day 1
\( 1 - \dfrac{5}{8} = \dfrac{3}{8} \).
Step 2: Work done on day 2
\( \dfrac{1}{3} \times \dfrac{3}{8} = \dfrac{1}{8} \), so the work left is \( \dfrac{3}{8} - \dfrac{1}{8} = \dfrac{2}{8} = \dfrac{1}{4} \).
Step 3: Equate to 10 units
\( \dfrac{1}{4} \) of the total work = 10 units.
Step 4: Total work
Total = \( 10 \times 4 = 40 \) units.""", trick=r"3/8 left, then 2/3 of it = 1/4 → 10 × 4 = 40.")
S[56] = dict(raw=r"""Step 1: Work done by A
\( 4 \times 3 = 12 \) units.
Step 2: Work done by B
\( 6 \times 2 = 12 \) units.
Step 3: Wages are shared in the ratio of work done
\( 12 : 12 = 1 : 1 \), so the wages are shared equally.
Step 4: Shares
\( \dfrac{5400}{2} = 2700 \) each — ₹2700 for A and ₹2700 for B.""", trick=r"12 units each → equal shares of 5400 → 2700, 2700.")
S[57] = dict(raw=r"""Step 1: Bring both speeds to km/hr
\( 18 \) m/s \( = 18 \times \dfrac{18}{5} = 64.8 \) km/hr.
Step 2: Distance in one hour
A covers 40 km and B covers 64.8 km.
Step 3: Form the ratio
\( 40 : 64.8 = 400 : 648 \).
Step 4: Simplify
Divide by 8: \( 400 : 648 = 50 : 81 \).""", trick=r"18 m/s = 64.8 km/hr → \( 40 : 64.8 = 50 : 81 \).")
S[58] = dict(raw=r"""Step 1: Crossing the pole
Length of train \( L = 8v \), where v is the speed in m/s.
Step 2: Crossing the platform
\( L + 490 = 15v \).
Step 3: Subtract
\( 15v - 8v = 490 \), so \( 7v = 490 \) and \( v = 70 \) m/s.
Step 4: Length
\( L = 8 \times 70 = 560 \) m. So the train is 560 m long and runs at 70 m/s.""", trick=r"Extra 7 s covers the platform → v = 490 ÷ 7 = 70, L = 8 × 70 = 560.")
S[59] = dict(raw=r"""Step 1: SP in terms of CP
At 25% loss, SP = \( \dfrac{3}{4} \text{CP} \).
Step 2: MP in terms of SP
Discount = \( \dfrac{5}{11} \) SP, and MP = SP + discount = \( \dfrac{16}{11} \text{SP} \).
Step 3: MP in terms of CP
MP = \( \dfrac{16}{11} \times \dfrac{3}{4} \text{CP} = \dfrac{12}{11} \text{CP} \).
Step 4: Ratio
\( \text{MP} : \text{CP} = 12 : 11 \).""", trick=r"Take CP = 44: SP = 33, discount = 15, MP = 48 → \( 48 : 44 = 12 : 11 \).")
S[60] = dict(raw=r"""Step 1: Marked price of one article
After a 30% discount, SP = 70% of MP: \( \text{MP} = \dfrac{50 \times 100}{70} = \dfrac{500}{7} \).
Step 2: Cost price of one article
A 25% profit means SP = 125% of CP: \( \text{CP} = \dfrac{50 \times 100}{125} = 40 \).
Step 3: Profit if sold at MP
Profit = \( \dfrac{500}{7} - 40 = \dfrac{220}{7} \).
Step 4: Profit percentage
\( \dfrac{220}{7} \div 40 \times 100 = \dfrac{550}{7} \approx 78.57\% \).""", trick=r"CP = 40, MP = 500/7 → profit % = 550/7 ≈ 78.57%.")
