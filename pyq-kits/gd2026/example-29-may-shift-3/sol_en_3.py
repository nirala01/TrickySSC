S = {}
S[41] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 78 + 45 = 123 \).
Step 2: Multiplication
\( 64 \times 2 = 128 \).
Step 3: Subtract
\( 123 - 128 = -5 \).
Step 4: Add
\( -5 + 93 = 88 \). The value is 88.""", trick=r"\( (123 + 93) - 128 = 216 - 128 = 88 \).")
S[42] = dict(raw=r"""Step 1: Bracket first (BODMAS)
\( 61 + 18 = 79 \).
Step 2: Multiplication
\( 79 \times 2 = 158 \).
Step 3: Work from left to right
\( 87 - 45 = 42 \); \( 42 + 158 = 200 \).
Step 4: Last subtraction
\( 200 - 49 = 151 \). The value is 151.""", trick=r"\( (87 + 158) - (45 + 49) = 245 - 94 = 151 \).")
S[43] = dict(raw=r"""Step 1: Count the terms
The denominators are \( 3 = 1 \times 3 \), \( 15 = 3 \times 5 \), \( 35 = 5 \times 7 \), 63, 99 and \( 143 = 11 \times 13 \) — 6 terms in all.
Step 2: Add the whole parts
\( 666 \times 6 = 3996 \).
Step 3: Add the fractions
Use \( \dfrac{1}{n(n+2)} = \dfrac{1}{2}\left(\dfrac{1}{n} - \dfrac{1}{n+2}\right) \). The middle terms cancel, so the sum is \( \dfrac{1}{2}\left(1 - \dfrac{1}{13}\right) = \dfrac{1}{2} \times \dfrac{12}{13} = \dfrac{6}{13} \).
Step 4: Combine
\( 3996 + \dfrac{6}{13} = 3996\dfrac{6}{13} \).""", trick=r"6 terms → \( 666 \times 6 = 3996 \); fractions telescope to \( \dfrac{1}{2}\left(1 - \dfrac{1}{13}\right) = \dfrac{6}{13} \).")
S[44] = dict(raw=r"""Step 1: Form the equation
Let the positive square root of the number be \( x \). Then the number is \( x^2 \) and \( x^2 + x = 56 \).
Step 2: Solve
\( x^2 + x - 56 = 0 \Rightarrow (x + 8)(x - 7) = 0 \). The root is positive, so \( x = 7 \).
Step 3: Find the number
Number = \( 7^2 = 49 \). Check: \( 49 + 7 = 56 \) ✓.
Step 4: Square of the number
\( 49^2 = 2401 \).""", trick=r"\( 49 + 7 = 56 \) → number 49 → \( 49^2 = 2401 \).")
S[45] = dict(raw=r"""Step 1: Rule for 3
A number is divisible by 3 if the sum of its digits is divisible by 3. Digit sums: 10010 → 2, 10131 → 6, 10340 → 8, 10233 → 9. So only 10131 and 10233 pass.
Step 2: Rule for 11
A number is divisible by 11 if (sum of digits at odd places) − (sum of digits at even places) is 0 or a multiple of 11.
Step 3: Test the two numbers
10131: \( (1 + 1 + 1) - (0 + 3) = 0 \) ✓. 10233: \( (1 + 2 + 3) - (0 + 3) = 3 \) ✗.
Step 4: Check
\( 10131 \div 33 = 307 \) exactly. So 10131 is divisible by both 3 and 11.""", trick=r"Digit sum 6 (÷3 ✓) and alternate-digit difference 0 (÷11 ✓) → 10131.")
S[46] = dict(raw=r"""Step 1: First root
\( \sqrt{1024} = 32 \), because \( 32^2 = 1024 \).
Step 2: Second root
\( \sqrt{0.49} = 0.7 \), because \( 0.7^2 = 0.49 \).
Step 3: Third root
\( \sqrt{0.0049} = 0.07 \), because \( 0.07^2 = 0.0049 \).
Step 4: Add
\( 32 + 0.7 + 0.07 = 32.77 \).""", trick=r"Halve the decimal places under the root: \( 32 + 0.7 + 0.07 = 32.77 \).")
S[47] = dict(raw=r"""Step 1: Side of the rhombus
All four sides are equal, so side = \( 116 \div 4 = 29 \) cm.
Step 2: Use the diagonals
The diagonals of a rhombus bisect each other at right angles, so half of the given diagonal = \( 40 \div 2 = 20 \) cm, and each side is the hypotenuse of a right triangle (see the figure).
Step 3: Find the other diagonal
Half of the other diagonal = \( \sqrt{29^2 - 20^2} = \sqrt{841 - 400} = \sqrt{441} = 21 \) cm, so the other diagonal = 42 cm.
Step 4: Area
Area = \( \dfrac{1}{2} \times d_1 \times d_2 = \dfrac{1}{2} \times 40 \times 42 = 840 \) sq cm.""", trick=r"Side 29, half-diagonal 20 → triplet 20-21-29 → other diagonal 42 → \( \dfrac{1}{2} \times 40 \times 42 = 840 \).")
S[48] = dict(raw=r"""Step 1: Identify the series
1, 3, 5, 7, …, 355 are consecutive odd numbers starting from 1.
Step 2: Number of terms
\( n = \dfrac{355 + 1}{2} = 178 \).
Step 3: Use the formula
The sum of the first \( n \) odd numbers is \( n^2 \).
Step 4: Calculate
\( 178^2 = (180 - 2)^2 = 32400 - 720 + 4 = 31684 \).""", trick=r"Sum of first \( n \) odd numbers = \( n^2 \); \( n = 178 \) → \( 178^2 = 31684 \).")
S[49] = dict(raw=r"""Step 1: Sum of the numbers
Average = N, so the sum of the 25 numbers = \( 25N \).
Step 2: Effect of dividing each number
When each number is divided by 9, the sum is also divided by 9, so the new sum = \( \dfrac{25N}{9} \).
Step 3: New average
New average = \( \dfrac{25N}{9} \div 25 = \dfrac{N}{9} \).
Step 4: Rule to remember
If every number is divided (or multiplied) by a constant, the average is divided (or multiplied) by the same constant.""", trick=r"Every number ÷ 9 → average ÷ 9 → \( \dfrac{N}{9} \).")
S[50] = dict(raw=r"""Step 1: Total age of 9 persons
\( 9 \times 12 = 108 \) years.
Step 2: Total age of 10 persons
The average stays 12, so the total = \( 10 \times 12 = 120 \) years.
Step 3: Age of the 10th person
\( 120 - 108 = 12 \) years.
Step 4: Check
\( (108 + 12) \div 10 = 12 \) ✓. A new member leaves the average unchanged only when his age equals the average.""", trick=r"Average unchanged → new person's age = the average = 12.")
S[51] = dict(raw=r"""Step 1: What is asked
The smallest number that is a multiple of 6, 8, 15 and 9 is their LCM.
Step 2: Prime factors
\( 6 = 2 \times 3 \), \( 8 = 2^3 \), \( 15 = 3 \times 5 \), \( 9 = 3^2 \).
Step 3: Take the highest powers
LCM = \( 2^3 \times 3^2 \times 5 = 8 \times 9 \times 5 = 360 \).
Step 4: Check
\( 360 \div 6 = 60 \), \( 360 \div 8 = 45 \), \( 360 \div 15 = 24 \), \( 360 \div 9 = 40 \) ✓. 180 and 240 fail (180 is not divisible by 8, 240 is not divisible by 9).""", trick=r"LCM = \( 2^3 \times 3^2 \times 5 = 360 \).")
S[52] = dict(raw=r"""Step 1: Convert to centimetres
5 m = 500 cm, 3 m 20 cm = 320 cm, 9 m 40 cm = 940 cm.
Step 2: What is asked
The greatest length that measures all three exactly is their HCF.
Step 3: Find the HCF
\( 500 = 20 \times 25 \), \( 320 = 20 \times 16 \), \( 940 = 20 \times 47 \). The numbers 25, 16 and 47 have no common factor.
Step 4: Answer
HCF = 20, so the greatest possible length is 20 cm.""", trick=r"HCF (500, 320, 940) = 20 → 20 cm.")
S[53] = dict(raw=r"""Step 1: Total mixture
\( 17 + 8 = 25 \) kg.
Step 2: Fraction of water
\( \dfrac{8}{25} \).
Step 3: Convert to percentage
\( \dfrac{8}{25} \times 100 = 32 \) per cent.
Step 4: Check
Milk = \( \dfrac{17}{25} \times 100 = 68 \) per cent, and \( 32 + 68 = 100 \) ✓.""", trick=r"\( \dfrac{8}{25} \) → multiply top and bottom by 4 → 32 per cent.")
S[54] = dict(raw=r"""Step 1: Meaning of the difference
There is a loss, so CP − SP = loss = ₹504.
Step 2: Find the cost price
Loss = 18 per cent of CP, so \( \dfrac{18}{100} \times CP = 504 \Rightarrow CP = \dfrac{504 \times 100}{18} = 2800 \).
Step 3: Find the selling price
SP = \( 2800 - 504 = 2296 \).
Step 4: Check
SP is 82 per cent of CP: \( 2800 \times \dfrac{82}{100} = 2296 \) ✓. The selling price is ₹2296.""", trick=r"18% ↔ ₹504 → 1% = ₹28 → SP = 82% = ₹2296.")
S[55] = dict(raw=r"""Step 1: One day's work of each
M does \( \dfrac{1}{40} \) and N does \( \dfrac{1}{80} \) of the work in a day.
Step 2: One day's work together
\( \dfrac{1}{40} + \dfrac{1}{80} = \dfrac{3}{80} \).
Step 3: Work done in 8 days
\( 8 \times \dfrac{3}{80} = \dfrac{24}{80} = \dfrac{3}{10} \), i.e. 30 per cent.
Step 4: Work left
\( 100 - 30 = 70 \) per cent.""", trick=r"Total 80 units: M = 2, N = 1 per day → 8 days = 24 units = 30% → 70% left.")
S[56] = dict(raw=r"""Step 1: Write the conditions
Let the daily work of P, Q and R be p, q and r. Then \( q + r = 5p \) and \( p + r = 3q \).
Step 2: Express the total through P and through Q
\( p + q + r = p + 5p = 6p \), and also \( p + q + r = q + 3q = 4q \).
Step 3: Use the time together
Together they finish in 6 days, so \( p + q + r = \dfrac{1}{6} \) of the work per day. Hence \( 4q = \dfrac{1}{6} \Rightarrow q = \dfrac{1}{24} \).
Step 4: Answer and check
Q alone takes 24 days. Check: \( p = \dfrac{1}{36} \), so \( r = \dfrac{1}{6} - \dfrac{1}{36} - \dfrac{1}{24} = \dfrac{7}{72} \); \( q + r = \dfrac{10}{72} = 5p \) ✓.""", trick=r"P + R = 3Q → Q does \( \dfrac{1}{4} \) of the team's work → Q alone = \( 6 \times 4 = 24 \) days.")
S[57] = dict(raw=r"""Step 1: Convert the time
6 hours 30 minutes = 6.5 hours.
Step 2: Find the distance
Distance = speed × time = \( 10 \times 6.5 = 65 \) km.
Step 3: Speed of the cycle
Speed = \( \dfrac{65}{5} = 13 \) km/hr.
Step 4: Check
\( 13 \times 5 = 65 \) km ✓. The speed of the cycle is 13 km/hr.""", trick=r"Same distance: \( 10 \times 6.5 = 65 \) → \( 65 \div 5 = 13 \) km/hr.")
S[58] = dict(raw=r"""Step 1: Speed of the boat in still water
Downstream speed = boat + stream, so boat = \( 28 - 6 = 22 \) km/hr.
Step 2: Upstream speed
Upstream speed = boat − stream = \( 22 - 6 = 16 \) km/hr.
Step 3: Time for each part
Downstream: \( \dfrac{280}{28} = 10 \) hours. Upstream: \( \dfrac{80}{16} = 5 \) hours.
Step 4: Total time
\( 10 + 5 = 15 \) hours.""", trick=r"Upstream = downstream − 2 × stream = \( 28 - 12 = 16 \) → \( 10 + 5 = 15 \) hours.")
S[59] = dict(raw=r"""Step 1: Selling price
Profit is 30 per cent of the cost price: SP = \( 2000 \times \dfrac{130}{100} = 2600 \).
Step 2: Discount
Discount = MP − SP = \( 3000 - 2600 = 400 \).
Step 3: Discount percentage
Discount per cent is always on the marked price: \( \dfrac{400}{3000} \times 100 = \dfrac{40}{3} \).
Step 4: Value
\( \dfrac{40}{3} \approx 13.33 \) per cent.""", trick=r"SP = 2600 → discount 400 on 3000 → \( \dfrac{40}{3} \approx 13.33 \) per cent.")
S[60] = dict(raw=r"""Step 1: Assume the cost price
Let CP = 100. Then MP = \( 100 + 45 = 145 \).
Step 2: Condition for no loss
There is no loss as long as SP is not below CP, so the lowest allowed SP is 100.
Step 3: Maximum discount
Maximum discount = \( 145 - 100 = 45 \).
Step 4: Discount percentage
\( \dfrac{45}{145} \times 100 = \dfrac{900}{29} \approx 31.03 \) per cent.""", trick=r"Maximum discount = \( \dfrac{45}{145} \times 100 \approx 31.03 \) per cent.")
