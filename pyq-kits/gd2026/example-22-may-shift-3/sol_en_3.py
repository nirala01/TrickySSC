S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 34 + 26 = 60 \).
Step 2: Rewrite the expression
\( 88 + 42 - 60 + 71 - 59 + 37 \).
Step 3: Add the positive terms
\( 88 + 42 + 71 + 37 = 238 \).
Step 4: Subtract the negative terms
\( 60 + 59 = 119 \), so the value \( = 238 - 119 = 119 \).""", trick=r"Positives 238 − negatives 119 = 119.")
S[42] = dict(raw=r"""Step 1: "of" means multiplication
\( 29 \text{ of } 2 = 29 \times 2 = 58 \).
Step 2: Solve the bracket
\( 42 \div 6 = 7 \).
Step 3: Rewrite the expression
\( 64 + 58 - 19 + 7 + 35 - 18 \).
Step 4: Simplify
Positives: \( 64 + 58 + 7 + 35 = 164 \). Negatives: \( 19 + 18 = 37 \). Value \( = 164 - 37 = 127 \).""", trick=r"of → ×: 64 + 58 + 7 + 35 − 37 = 127.")
S[43] = dict(raw=r"""Step 1: Cube 2.5
\( (2.5)^3 = 2.5 \times 2.5 \times 2.5 = 15.625 \).
Step 2: Numerator
\( 8 \times 15.625 - 1 = 125 - 1 = 124 \). (Shortcut: \( 8(2.5)^3 = (2 \times 2.5)^3 = 5^3 = 125 \).)
Step 3: Denominator
\( (6)^2 - 5 = 36 - 5 = 31 \).
Step 4: Divide
\( \dfrac{124}{31} = 4 \).""", trick=r"\( 8(2.5)^3 = 5^3 = 125 \) → \( \dfrac{124}{31} = 4 \).")
S[44] = dict(raw=r"""Step 1: Find each square root
\( \sqrt{289} = 17 \), \( \sqrt{225} = 15 \), \( \sqrt{144} = 12 \).
Step 2: Multiply the first two
\( 17 \times 15 = 255 \).
Step 3: Multiply by the third
\( 255 \times 12 = 3060 \).
Step 4: Answer
\( x = 3060 \).""", trick=r"\( 17 \times 15 \times 12 = 3060 \).")
S[45] = dict(raw=r"""Step 1: Use the identity
\( (a + b)^2 + (a - b)^2 = 2(a^2 + b^2) \).
Step 2: Apply it with \( a = \sqrt{8} \), \( b = \sqrt{2} \)
\( 2(8 + 2) = 20 \).
Step 3: Divide by the denominator
\( \dfrac{20}{12\sqrt{10}} = \dfrac{5}{3\sqrt{10}} \).
Step 4: Rationalise
\( \dfrac{5}{3\sqrt{10}} \times \dfrac{\sqrt{10}}{\sqrt{10}} = \dfrac{5\sqrt{10}}{30} = \dfrac{\sqrt{10}}{6} \).""", trick=r"\( 2(a^2 + b^2) = 20 \) → \( \dfrac{20}{12\sqrt{10}} = \dfrac{\sqrt{10}}{6} \).")
S[46] = dict(raw=r"""Step 1: Formula for the diagonal of a square
Diagonal \( = \text{side} \times \sqrt{2} \).
Step 2: Why
By Pythagoras, \( d^2 = a^2 + a^2 = 2a^2 \), so \( d = a\sqrt{2} \).
Step 3: Substitute
\( d = 40\sqrt{2} \) cm.
Step 4: Check
\( d^2 = 40^2 + 40^2 = 3200 \) and \( (40\sqrt{2})^2 = 1600 \times 2 = 3200 \) ✓.""", trick=r"Diagonal of a square \( = a\sqrt{2} = 40\sqrt{2} \).")
S[47] = dict(raw=r"""Step 1: Perimeter formula
Perimeter of a square \( = 4a \).
Step 2: Find the side
\( 4a = 28 \Rightarrow a = 7 \) cm.
Step 3: Area formula
Area \( = a^2 \).
Step 4: Calculate
\( 7^2 = 49 \) sq cm.""", trick=r"\( a = \dfrac{28}{4} = 7 \) → area 49.")
S[48] = dict(raw=r"""Step 1: Divisibility rules
By 3: the sum of the digits is divisible by 3. By 4: the number formed by the last two digits is divisible by 4.
Step 2: Test 8376
Digit sum \( 8 + 3 + 7 + 6 = 24 \) (divisible by 3); last two digits 76 \( = 4 \times 19 \) ✓.
Step 3: Test the others
8123: last two digits 23 not divisible by 4. 8495: digit sum 26, not divisible by 3. 9342: 42 not divisible by 4.
Step 4: Answer
Only 8376 is divisible by both 3 and 4 (it is \( 12 \times 698 \)).""", trick=r"Digit sum for 3, last two digits for 4 → 8376.")
S[49] = dict(raw=r"""Step 1: Divisibility rules
By 3: digit sum divisible by 3. By 11: (sum of digits in odd places) − (sum in even places) is 0 or a multiple of 11.
Step 2: Test 3432
Digit sum \( 3 + 4 + 3 + 2 = 12 \) ✓. For 11: \( (3 + 3) - (4 + 2) = 0 \) ✓.
Step 3: Test the others
3312: for 11, \( (3 + 1) - (3 + 2) = -1 \) ✗. 3268: digit sum 19 ✗. 3520: digit sum 10 ✗.
Step 4: Answer
3432 is divisible by both 3 and 11 (\( 3432 = 33 \times 104 \)).""", trick=r"Digit sum 12 and alternate-sum 0 → 3432.")
S[50] = dict(raw=r"""Step 1: Find the six numbers
Six consecutive odd numbers with average 40 lie evenly around 40: 35, 37, 39, 41, 43, 45.
Step 2: Add the neighbours
The just previous odd number is 33 and the just next is 47.
Step 3: New total
Old total \( = 6 \times 40 = 240 \); new total \( = 240 + 33 + 47 = 320 \).
Step 4: New average
\( \dfrac{320}{8} = 40 \). Adding two numbers equally far below and above the average leaves it unchanged.""", trick=r"33 and 47 are symmetric about 40 → average stays 40.")
S[51] = dict(raw=r"""Step 1: Multiples of 5 up to 102
They are 5, 10, 15, …, 100.
Step 2: Use division
\( \dfrac{102}{5} = 20.4 \), so the whole-number part is 20.
Step 3: Check with the last multiple
\( 100 = 5 \times 20 \) and the next, 105, is beyond 102.
Step 4: Answer
There are 20 multiples of 5 from 1 to 102.""", trick=r"Whole-number part of \( \dfrac{102}{5} = 20.4 \) → 20.")
S[52] = dict(raw=r"""Step 1: Find when they ring together
LCM of 4, 8, 12, 16, 20, 24: \( 16 = 2^4 \), \( 24 = 2^3 \times 3 \), \( 20 = 2^2 \times 5 \) → LCM \( = 2^4 \times 3 \times 5 = 240 \) s \( = 4 \) min.
Step 2: Convert the time
18 minutes \( = 1080 \) s.
Step 3: Count the intervals
\( \dfrac{1080}{240} = 4.5 \), so they ring together 4 more times after the start.
Step 4: Add the first ringing
\( 4 + 1 = 5 \) times.""", trick=r"LCM = 4 min; \( \dfrac{18}{4} = 4.5 \) → 4 + 1 = 5.")
S[53] = dict(raw=r"""Step 1: Formula
Loss \( = \text{CP} \times \dfrac{\text{loss}\%}{100} \).
Step 2: Substitute
Loss \( = 650 \times \dfrac{10}{100} \).
Step 3: Calculate
Loss \( = 65 \).
Step 4: Answer
The loss is ₹65 (and the SP is \( 650 - 65 = 585 \)).""", trick=r"10% of 650 = 65.")
S[54] = dict(raw=r"""Step 1: Take a value for B
Let \( B = 100 \). Then \( A = \dfrac{1}{10} \times 100 = 10 \).
Step 2: Find the difference
\( B - A = 100 - 10 = 90 \).
Step 3: Percentage less (on B)
\( \dfrac{90}{100} \times 100 = 90\% \).
Step 4: Answer
A is 90 percent less than B.""", trick=r"A is \( \dfrac{1}{10} \) of B → less by \( \dfrac{9}{10} = 90\% \).")
S[55] = dict(raw=r"""Step 1: Let the initial money be \( x \)
After spending 20%, he has \( 0.8x \).
Step 2: Deposit in the bank
He deposits 70% of \( 0.8x \), so he keeps 30% of it: \( 0.3 \times 0.8x = 0.24x \).
Step 3: Form the equation
\( 0.24x = 1680 \).
Step 4: Solve
\( x = \dfrac{1680}{0.24} = 7000 \). He had ₹7,000.""", trick=r"Kept \( = 0.8 \times 0.3 = 24\% \) → \( \dfrac{1680}{0.24} = 7000 \).")
S[56] = dict(raw=r"""Step 1: What the difference means
CP − SP is the loss, so loss \( = 570 \).
Step 2: Loss as a percentage of CP
Loss \( = 25\% \) of CP \( = \dfrac{\text{CP}}{4} \).
Step 3: Form the equation
\( \dfrac{\text{CP}}{4} = 570 \).
Step 4: Solve
CP \( = 570 \times 4 = 2280 \). The cost price is ₹2,280.""", trick=r"25% of CP = 570 → CP = 4 × 570 = 2280.")
S[57] = dict(raw=r"""Step 1: Days per 1% of work
60% takes 18 days, so 1% takes \( \dfrac{18}{60} = 0.3 \) days.
Step 2: Days for 90%
\( 90 \times 0.3 = 27 \) days.
Step 3: Check with the whole work
Full work \( = \dfrac{18}{0.6} = 30 \) days, and 90% of 30 \( = 27 \) ✓.
Step 4: Answer
A will complete 90% of the work in 27 days.""", trick=r"\( 18 \times \dfrac{90}{60} = 27 \).")
S[58] = dict(raw=r"""Step 1: Convert women into men
One woman \( = 2 \) men, so 9 women \( = 18 \) men. 3 men + 9 women \( = 3 + 18 = 21 \) men.
Step 2: Total work
Work \( = 21 \times 18 = 378 \) man-days.
Step 3: Men needed in 14 days
\( M \times 14 = 378 \Rightarrow M = \dfrac{378}{14} = 27 \).
Step 4: Answer
27 men can complete the work in 14 days.""", trick=r"21 men × 18 days = 378 → \( \dfrac{378}{14} = 27 \).")
S[59] = dict(raw=r"""Step 1: Relation between speed and time
For the same distance, time \( = \dfrac{\text{distance}}{\text{speed}} \), so the time is inversely proportional to the speed.
Step 2: Ratio of speeds
\( 12 : 30 = 2 : 5 \).
Step 3: Invert for time
Time ratio \( = 5 : 2 \).
Step 4: Check with a distance
For 60 km: A takes \( \dfrac{60}{12} = 5 \) h, B takes \( \dfrac{60}{30} = 2 \) h → \( 5 : 2 \) ✓.""", trick=r"Same distance → time ratio is the speed ratio inverted: \( 5 : 2 \).")
S[60] = dict(raw=r"""Step 1: Distance in the first part
\( 15 \times 8 = 120 \) km.
Step 2: Distance in the second part
\( 20 \times 5 = 100 \) km.
Step 3: Totals
Total distance \( = 220 \) km; total time \( = 8 + 5 = 13 \) h.
Step 4: Average speed
\( \dfrac{\text{total distance}}{\text{total time}} = \dfrac{220}{13} \) km/hr \( \approx 16.9 \) km/hr.""", trick=r"Average speed \( = \dfrac{120 + 100}{8 + 5} = \dfrac{220}{13} \).")
