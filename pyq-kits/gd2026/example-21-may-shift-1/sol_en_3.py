S = {}
S[41] = dict(raw=r"""Step 1: Read "of" and the bracket first
\( 24 \text{ of } 1 = 24 \times 1 = 24 \).
Step 2: Division next
\( 47 \div 1 = 47 \).
Step 3: Rewrite the expression
\( 91 - 33 + 28 + 47 + 24 \).
Step 4: Add and subtract from left to right
\( 91 - 33 = 58 \), \( 58 + 28 = 86 \), \( 86 + 47 = 133 \), \( 133 + 24 = 157 \).""", trick=r"Only ÷ 1 and of 1 — they change nothing: 91 − 33 + 28 + 47 + 24 = 157.")
S[42] = dict(raw=r"""Step 1: Bracket first
\( 36 \div 6 = 6 \).
Step 2: Multiplication next
\( 42 \times 1 = 42 \).
Step 3: Rewrite the expression
\( 93 - 6 + 29 + 42 - 14 + 18 \).
Step 4: Add and subtract from left to right
\( 93 - 6 = 87 \), \( 87 + 29 = 116 \), \( 116 + 42 = 158 \), \( 158 - 14 = 144 \), \( 144 + 18 = 162 \).""", trick=r"Add all the plus terms (93 + 29 + 42 + 18 = 182) and subtract 6 + 14 = 20 → 162.")
S[43] = dict(raw=r"""Step 1: Time at the original speed
\( \text{Time} = \dfrac{\text{Distance}}{\text{Speed}} = \dfrac{180}{60} = 3 \) hours.
Step 2: Time at the new speed
\( \dfrac{180}{90} = 2 \) hours.
Step 3: Time saved
\( 3 - 2 = 1 \) hour.
Step 4: Check with the ratio of speeds
Speeds are in the ratio \( 2 : 3 \), so times are in the ratio \( 3 : 2 \); one part of the ratio = 1 hour saved ✓.""", trick=r"180 ÷ 60 = 3 h, 180 ÷ 90 = 2 h → saves 1 hour.")
S[44] = dict(raw=r"""Step 1: Split the 36 litres in the ratio \( 2 : 1 : 1 \)
Total parts = 4. Alcohol = \( \dfrac{2}{4} \times 36 = 18 \) L, acid = 9 L, water = 9 L.
Step 2: Remove 12 litres of the mixture
12 L is \( \dfrac{12}{36} = \dfrac{1}{3} \) of the mixture, so it removes 6 L alcohol, 3 L acid and 3 L water. Left: alcohol 12 L, acid 6 L, water 6 L.
Step 3: Add 12 litres of acid
Acid becomes \( 6 + 12 = 18 \) L. Now alcohol 12 L, acid 18 L, water 6 L.
Step 4: Simplify the ratio
\( 12 : 18 : 6 = 2 : 3 : 1 \) (dividing by 6).""", trick=r"One-third drawn → 12, 6, 6 left; +12 acid → 12, 18, 6 = \( 2 : 3 : 1 \).")
S[45] = dict(raw=r"""Step 1: Equate men and women
5 men do the work in 20 days, and so do 8 women, so 5 men = 8 women, i.e. 1 woman = \( \dfrac{5}{8} \) man.
Step 2: Total work in man-days
\( 5 \times 20 = 100 \) man-days.
Step 3: Convert the new group into men
4 women = \( 4 \times \dfrac{5}{8} = \dfrac{5}{2} = 2.5 \) men, so 10 men + 4 women = 12.5 men.
Step 4: Days needed
\( \dfrac{100}{12.5} = 8 \) days.""", trick=r"5 M = 8 W → 4 W = 2.5 M; 100 man-days ÷ 12.5 men = 8 days.")
S[46] = dict(raw=r"""Step 1: Add each pair with the LCM of the denominators
\( \dfrac{1}{2} + \dfrac{1}{4} = \dfrac{2 + 1}{4} = \dfrac{3}{4} \).
Step 2: Next pair
\( \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{2 + 3}{6} = \dfrac{5}{6} \) ✓.
Step 3: Remaining pairs
\( \dfrac{1}{4} + \dfrac{1}{3} = \dfrac{3 + 4}{12} = \dfrac{7}{12} \) and \( \dfrac{1}{2} + \dfrac{1}{5} = \dfrac{5 + 2}{10} = \dfrac{7}{10} \).
Step 4: Conclusion
Only \( \dfrac{1}{3} + \dfrac{1}{2} \) gives \( \dfrac{5}{6} \).""", trick=r"5/6 has denominator 6 = LCM of 3 and 2 → 2/6 + 3/6.")
S[47] = dict(raw=r"""Step 1: Let the numbers be
\( (x - 2),\ x,\ (x + 2) \), three consecutive odd numbers.
Step 2: Estimate with the cube root
\( (x - 2) \times x \times (x + 2) = 105 \), and \( 5^3 = 125 \) is close to 105, so try x = 5.
Step 3: Check
\( 3 \times 5 \times 7 = 105 \) ✓.
Step 4: Answer
The numbers are 3, 5 and 7, so the smallest is 3.""", trick=r"105 = 3 × 5 × 7 → smallest 3.")
S[48] = dict(raw=r"""Step 1: Let the numbers be
\( (x - 2),\ x,\ (x + 2) \), three consecutive even numbers.
Step 2: Use the sum
\( 3x = 42 \Rightarrow x = 14 \), so the numbers are 12, 14, 16.
Step 3: Product of the smallest and the largest
\( 12 \times 16 = 192 \).
Step 4: Check
\( 12 + 14 + 16 = 42 \) ✓; also \( 12 \times 16 = 14^2 - 2^2 = 196 - 4 = 192 \).""", trick=r"Middle = 42 ÷ 3 = 14 → (14 − 2)(14 + 2) = 196 − 4 = 192.")
S[49] = dict(raw=r"""Step 1: Find the side
Area = side² = 81, so side = \( \sqrt{81} = 9 \) cm.
Step 2: Formula for the diagonal
Diagonal of a square = \( \text{side} \times \sqrt{2} \).
Step 3: Substitute
Diagonal = \( 9\sqrt{2} \) cm.
Step 4: Check with the area formula
Area = \( \dfrac{d^2}{2} = \dfrac{(9\sqrt{2})^2}{2} = \dfrac{162}{2} = 81 \) ✓.""", trick=r"Square: diagonal = side × √2 → 9√2.")
S[50] = dict(raw=r"""Step 1: Write the formula
Area of a rectangle = length × breadth.
Step 2: Substitute the values
\( 14 \times 9 \).
Step 3: Multiply
\( 14 \times 9 = 126 \) square cm.
Step 4: Reject the traps
63 is half the area, 252 is double it, and 120 is a near-miss guess.""", trick=r"Area = l × b = 14 × 9 = 126.")
S[51] = dict(raw=r"""Step 1: Take 7 common
\( 7 + 14 + \ldots + 140 = 7(1 + 2 + \ldots + 20) \), since \( 140 = 7 \times 20 \).
Step 2: Sum of the first 20 natural numbers
\( \dfrac{20 \times 21}{2} = 210 \).
Step 3: Multiply back
\( 7 \times 210 = 1470 \).
Step 4: Check with the AP formula
\( S = \dfrac{n}{2}(a + l) = \dfrac{20}{2}(7 + 140) = 10 \times 147 = 1470 \) ✓.""", trick=r"20 terms, average (7 + 140)/2 = 73.5 → 20 × 73.5 = 1470.")
S[52] = dict(raw=r"""Step 1: Write the formula
Perimeter of a rectangle = 2 × (length + breadth).
Step 2: Add length and breadth
\( 5 + 7 = 12 \) cm.
Step 3: Double it
\( 2 \times 12 = 24 \) cm.
Step 4: Reject the traps
35 would be the area (\( 5 \times 7 \)); 26, 28 and 34 do not equal 2(5 + 7).""", trick=r"Perimeter = 2(l + b) = 2 × 12 = 24.")
S[53] = dict(raw=r"""Step 1: Take 2 common
\( 2 + 4 + \ldots + 288 = 2(1 + 2 + \ldots + 144) \), since \( 288 = 2 \times 144 \).
Step 2: Sum of the first 144 natural numbers
\( \dfrac{144 \times 145}{2} = 72 \times 145 = 10440 \).
Step 3: Multiply back
\( 2 \times 10440 = 20880 \).
Step 4: Check with the shortcut
Sum of the first n even numbers = \( n(n + 1) = 144 \times 145 = 20880 \) ✓.""", trick=r"First n even numbers: n(n + 1) → 144 × 145 = 20880.")
S[54] = dict(raw=r"""Step 1: Total runs of all 7 players
\( 7 \times 50 = 350 \).
Step 2: Runs of the first 6 players
\( 110 + 40 + 29 + 56 + 30 + 52 = 317 \).
Step 3: Runs of the 7th player
\( 350 - 317 = 33 \).
Step 4: Count the players below 33
Only 29 and 30 are less than 33, so 2 players scored fewer runs than the 7th player.""", trick=r"7th = 350 − 317 = 33 → only 29 and 30 are below it.")
S[55] = dict(raw=r"""Step 1: Sum of the first group
\( 5 \times 43 = 215 \).
Step 2: Sum of the remaining numbers
There are \( 14 - 5 = 9 \) numbers left: \( 9 \times 57 = 513 \).
Step 3: Total sum
\( 215 + 513 = 728 \).
Step 4: Overall average
\( m = \dfrac{728}{14} = 52 \).""", trick=r"(5 × 43 + 9 × 57) ÷ 14 = 728 ÷ 14 = 52.")
S[56] = dict(raw=r"""Step 1: Let the number be N
\( 11\% \text{ of } N + 117 = 24\% \text{ of } N \).
Step 2: Collect the percentages
\( 117 = 24\% \text{ of } N - 11\% \text{ of } N = 13\% \text{ of } N \).
Step 3: Solve
\( N = \dfrac{117 \times 100}{13} = 9 \times 100 = 900 \).
Step 4: Check
11% of 900 = 99, 99 + 117 = 216, and 24% of 900 = 216 ✓.""", trick=r"117 = 13% of N → N = 117 ÷ 13 × 100 = 900.")
S[57] = dict(raw=r"""Step 1: Find the cost price
CP = SP + Loss = ₹4000 + ₹1000 = ₹5000.
Step 2: Formula for loss percentage
\( \text{Loss}\% = \dfrac{\text{Loss}}{\text{CP}} \times 100 \).
Step 3: Substitute
\( \dfrac{1000}{5000} \times 100 = 20\% \).
Step 4: Avoid the trap
Dividing by the selling price would give \( \dfrac{1000}{4000} \times 100 = 25\% \), but loss % is always on the cost price.""", trick=r"Loss % on CP: 1000 ÷ 5000 = 20%.")
S[58] = dict(raw=r"""Step 1: One day's work of each
M = \( \dfrac{1}{30} \), N = \( \dfrac{1}{70} \).
Step 2: One day's work together
\( \dfrac{1}{30} + \dfrac{1}{70} = \dfrac{7 + 3}{210} = \dfrac{10}{210} = \dfrac{1}{21} \).
Step 3: Work done in 6 days
\( 6 \times \dfrac{1}{21} = \dfrac{6}{21} = \dfrac{2}{7} \).
Step 4: Convert to a percentage
\( \dfrac{2}{7} \times 100 = \dfrac{200}{7}\% \approx 28.57\% \).""", trick=r"Together 1/21 per day → 6/21 = 2/7 = 200/7 %.")
S[59] = dict(raw=r"""Step 1: Total hours each needs
R1: \( 15 \times 6 = 90 \) hours. R2: \( 10 \times 9 = 90 \) hours.
Step 2: Work per hour together
\( \dfrac{1}{90} + \dfrac{1}{90} = \dfrac{2}{90} = \dfrac{1}{45} \), so together they need 45 hours.
Step 3: Convert to days of 6 hours
\( \dfrac{45}{6} = 7.5 \) days.
Step 4: Check
In 7.5 days of 6 hours each, R1 works 45 of his 90 hours (half the job) and R2 does the other half ✓.""", trick=r"Both need 90 hours alone → 45 hours together → 45 ÷ 6 = 7.5 days.")
S[60] = dict(raw=r"""Step 1: Let the numbers be
Boys = 3x, girls = 2x.
Step 2: Write the new ratio
\( \dfrac{3x - 3}{2x + 3} = \dfrac{2}{3} \).
Step 3: Solve
\( 3(3x - 3) = 2(2x + 3) \Rightarrow 9x - 9 = 4x + 6 \Rightarrow 5x = 15 \Rightarrow x = 3 \).
Step 4: Initial number of boys
\( 3x = 9 \). Check: boys 9 − 3 = 6, girls 6 + 3 = 9, and \( 6 : 9 = 2 : 3 \) ✓.""", trick=r"Try the options: boys 9 → girls 6 → after the change 6 and 9 = \( 2 : 3 \) ✓.")
