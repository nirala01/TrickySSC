S = {}
S[41] = dict(raw=r"""Step 1: Solve the bracket first
\( 32 + 19 = 51 \).
Step 2: Rewrite the expression
\( 89 + 47 - 51 + 76 - 54 + 23 \).
Step 3: Work from left to right
\( 89 + 47 = 136 \), \( 136 - 51 = 85 \), \( 85 + 76 = 161 \), \( 161 - 54 = 107 \), \( 107 + 23 = 130 \).
Step 4: Check by grouping
Positive terms: \( 89 + 47 + 76 + 23 = 235 \); negative terms: \( 51 + 54 = 105 \); \( 235 - 105 = 130 \) ✓.""", trick=r"Add all the plus terms, subtract all the minus terms: 235 − 105 = 130.")
S[42] = dict(raw=r"""Step 1: Bracket first
\( 19 \times 2 = 38 \).
Step 2: Division next (BODMAS)
\( 28 \div 4 = 7 \).
Step 3: Rewrite the expression
\( 84 + 47 - 33 + 38 + 7 - 16 \).
Step 4: Add and subtract from left to right
\( 84 + 47 = 131 \), \( 131 - 33 = 98 \), \( 98 + 38 = 136 \), \( 136 + 7 = 143 \), \( 143 - 16 = 127 \).""", trick=r"Plus terms 84 + 47 + 38 + 7 = 176, minus terms 33 + 16 = 49 → 127.")
S[43] = dict(raw=r"""Step 1: Look at what each fraction is short of 1
\( \dfrac{15}{17} = 1 - \dfrac{2}{17} \), \( \dfrac{13}{15} = 1 - \dfrac{2}{15} \), \( \dfrac{17}{19} = 1 - \dfrac{2}{19} \), \( \dfrac{19}{21} = 1 - \dfrac{2}{21} \).
Step 2: Compare the gaps
All gaps have numerator 2, so the gap is smallest when the denominator is largest: \( \dfrac{2}{21} \) is the smallest gap.
Step 3: Conclude
The fraction with the smallest gap from 1 is the largest, so \( \dfrac{19}{21} \) is the largest.
Step 4: Check with decimals
\( \dfrac{13}{15} \approx 0.867 \), \( \dfrac{15}{17} \approx 0.882 \), \( \dfrac{17}{19} \approx 0.895 \), \( \dfrac{19}{21} \approx 0.905 \) ✓.""", trick=r"Same gap (denominator − numerator = 2) → the bigger the numbers, the bigger the fraction.")
S[44] = dict(raw=r"""Step 1: Simplify each root in the numerator
\( \sqrt{20} = \sqrt{4 \times 5} = 2\sqrt{5} \) and \( \sqrt{45} = \sqrt{9 \times 5} = 3\sqrt{5} \).
Step 2: Add them
\( 2\sqrt{5} + 3\sqrt{5} = 5\sqrt{5} \).
Step 3: Divide by the denominator
\( \dfrac{5\sqrt{5}}{\sqrt{5}} = 5 \).
Step 4: Check
\( \sqrt{20} \approx 4.472 \), \( \sqrt{45} \approx 6.708 \), sum \( \approx 11.180 \), and \( 11.180 \div 2.236 \approx 5 \) ✓.""", trick=r"Divide each root by √5: √4 + √9 = 2 + 3 = 5.")
S[45] = dict(raw=r"""Step 1: Formula
Perimeter of a rectangle \( = 2(l + b) \).
Step 2: Substitute
\( l = 11 \) cm, \( b = 6 \) cm: \( 2(11 + 6) \).
Step 3: Calculate
\( 2 \times 17 = 34 \) cm.
Step 4: Check
Adding all four sides: \( 11 + 6 + 11 + 6 = 34 \) cm ✓.""", trick=r"2(11 + 6) = 34.")
S[46] = dict(raw=r"""Step 1: Formula
Perimeter \( = 2(l + b) = 36 \).
Step 2: Find l + b
\( l + b = \dfrac{36}{2} = 18 \).
Step 3: Find the breadth
\( b = 18 - 10 = 8 \) cm.
Step 4: Check
\( 2(10 + 8) = 36 \) cm ✓.""", trick=r"Half the perimeter minus the length: 18 − 10 = 8.")
S[47] = dict(raw=r"""Step 1: Use the identity
\( (a + b)^2 - (a - b)^2 = 4ab \).
Step 2: Apply it with a = 173, b = 258
Numerator \( = 4 \times 173 \times 258 \).
Step 3: Divide
\( \dfrac{4 \times 173 \times 258}{173 \times 258} = 4 \).
Step 4: Check the identity
\( (a + b)^2 = a^2 + 2ab + b^2 \) and \( (a - b)^2 = a^2 - 2ab + b^2 \); subtracting leaves \( 4ab \) ✓.""", trick=r"(a + b)² − (a − b)² = 4ab → answer 4, no big multiplication needed.")
S[48] = dict(raw=r"""Step 1: Squares inside the bracket
\( 40^2 = 1600 \) and \( 30^2 = 900 \).
Step 2: Simplify the bracket
\( 1600 + 900 - 1300 = 1200 \).
Step 3: Multiply
\( 55 \times 1200 = 66000 \).
Step 4: Check
\( 55 \times 1200 = 55 \times 12 \times 100 = 660 \times 100 = 66000 \) ✓.""", trick=r"Bracket = 2500 − 1300 = 1200; 55 × 1200 = 66000.")
S[49] = dict(raw=r"""Step 1: Formula for the sum of cubes
\( 1^3 + 2^3 + \ldots + n^3 = \left( \dfrac{n(n + 1)}{2} \right)^2 \).
Step 2: Substitute n = 40
\( \dfrac{40 \times 41}{2} = 820 \).
Step 3: Square it
\( 820^2 = 672400 \).
Step 4: Check the last digits
\( 820^2 = 82^2 \times 100 = 6724 \times 100 = 672400 \) ✓.""", trick=r"Sum of cubes = (sum of numbers)² = 820² = 672400.")
S[50] = dict(raw=r"""Step 1: Total of all 14 numbers
\( 14 \times 50 = 700 \).
Step 2: Total of the remaining 9 numbers
\( 14 - 5 = 9 \) numbers, total \( 9 \times 45 = 405 \).
Step 3: Total and average of the 5 numbers
\( 700 - 405 = 295 \), so \( x = \dfrac{295}{5} = 59 \).
Step 4: Check
\( 5 \times 59 + 9 \times 45 = 295 + 405 = 700 \) ✓.""", trick=r"(700 − 405) ÷ 5 = 59.")
S[51] = dict(raw=r"""Step 1: Prime factors
\( 20 = 2^2 \times 5 \), \( 30 = 2 \times 3 \times 5 \), \( 50 = 2 \times 5^2 \).
Step 2: Common factors
Only 2 and 5 appear in all three, each to the power 1.
Step 3: HCF
\( 2 \times 5 = 10 \).
Step 4: Check
\( 20 \div 10 = 2 \), \( 30 \div 10 = 3 \), \( 50 \div 10 = 5 \) ✓; 15 and 20 do not divide all three, and 5 is a common factor but not the highest.""", trick=r"Take out 10 from each: 2, 3, 5 have no common factor → HCF 10.")
S[52] = dict(raw=r"""Step 1: What is asked
Each student must get equal shares of both items, so the number of students must divide 280 and 420 exactly. The maximum such number is the HCF.
Step 2: Prime factors
\( 280 = 2^3 \times 5 \times 7 \) and \( 420 = 2^2 \times 3 \times 5 \times 7 \).
Step 3: HCF
\( 2^2 \times 5 \times 7 = 140 \).
Step 4: Check
\( 280 \div 140 = 2 \) chips and \( 420 \div 140 = 3 \) toffees each ✓; 100, 120 and 80 do not divide both numbers.""", trick=r"Maximum students for equal sharing = HCF(280, 420) = 140.")
S[53] = dict(raw=r"""Step 1: 70% of 60
\( \dfrac{70}{100} \times 60 = 42 \).
Step 2: 340% of 42
\( \dfrac{340}{100} \times 42 = 3.4 \times 42 \).
Step 3: Calculate
\( 3.4 \times 42 = 142.8 \).
Step 4: Check
\( 3 \times 42 = 126 \) and \( 0.4 \times 42 = 16.8 \); \( 126 + 16.8 = 142.8 \) ✓.""", trick=r"3.4 × 0.7 × 60 = 3.4 × 42 = 142.8.")
S[54] = dict(raw=r"""Step 1: Relation between SP and CP
With 12% profit, \( SP = CP \times \dfrac{112}{100} \).
Step 2: Find the cost price
\( CP = 672 \times \dfrac{100}{112} = 600 \), i.e. ₹600.
Step 3: Find the profit
Profit \( = 672 - 600 = 72 \), i.e. ₹72.
Step 4: Check
12% of ₹600 \( = 72 \) ✓.""", trick=r"Profit = SP × 12/112 = 672 × 3/28 = ₹72.")
S[55] = dict(raw=r"""Step 1: Take a convenient cost price
Let \( CP = 100 \). With 10% loss, \( SP = 90 \).
Step 2: Decrease both by 20%
New \( CP = 100 \times 0.8 = 80 \), new \( SP = 90 \times 0.8 = 72 \).
Step 3: New loss percentage
Loss \( = 80 - 72 = 8 \); loss % \( = \dfrac{8}{80} \times 100 = 10\% \).
Step 4: Reason
CP and SP are both multiplied by the same factor, so their ratio and the loss % do not change.""", trick=r"Same % change in CP and SP → profit/loss % stays the same (10%).")
S[56] = dict(raw=r"""Step 1: Maximum marks
\( 3 \times 50 = 150 \).
Step 2: Marks obtained
\( 80\% \) of 150 \( = 120 \).
Step 3: Marks in subject 1
\( 40\% \) of 120 \( = \dfrac{40}{100} \times 120 = 48 \).
Step 4: Check
48 is less than the 50 maximum for one subject ✓.""", trick=r"0.4 × 0.8 × 150 = 48.")
S[57] = dict(raw=r"""Step 1: Time taken by D for the whole work
C is 5 times as efficient as D, so D takes 5 times as long: \( 15 \times 5 = 75 \) days.
Step 2: Part of the work asked
D has to do \( \dfrac{1}{4} \) of the work.
Step 3: Time for that part
\( 75 \times \dfrac{1}{4} = 18.75 \) days.
Step 4: Check
In 18.75 days D does \( \dfrac{18.75}{75} = \dfrac{1}{4} \) of the work ✓.""", trick=r"D = 15 × 5 = 75 days; a quarter = 18.75 days.")
S[58] = dict(raw=r"""Step 1: B's work in 9 days
B does \( \dfrac{1}{27} \) per day, so in 9 days \( \dfrac{9}{27} = \dfrac{1}{3} \) of the work.
Step 2: Remaining work
\( 1 - \dfrac{1}{3} = \dfrac{2}{3} \).
Step 3: Time for A
A does the whole work in 18 days, so \( \dfrac{2}{3} \) takes \( 18 \times \dfrac{2}{3} = 12 \) days.
Step 4: Check with total work = 54 units
A = 3 units/day, B = 2 units/day. B does \( 9 \times 2 = 18 \); remaining 36 at 3 a day = 12 days ✓.""", trick=r"LCM 54: B does 18 units, A does the other 36 at 3 a day → 12 days.")
S[59] = dict(raw=r"""Step 1: Distance covered
To pass a standing man the train covers only its own length: 240 m.
Step 2: Speed in m/s
\( \dfrac{240}{18} = \dfrac{40}{3} \) m/s.
Step 3: Convert to km/h
\( \dfrac{40}{3} \times \dfrac{18}{5} = 48 \) km/h.
Step 4: Check
At 48 km/h \( = \dfrac{40}{3} \) m/s, 240 m takes \( 240 \div \dfrac{40}{3} = 18 \) s ✓.""", trick=r"km/h = (240 ÷ 18) × 3.6 = 48.")
S[60] = dict(raw=r"""Step 1: Set up the speed from each crossing
Crossing a pole: distance = L, time 10 s. Crossing the platform: distance = \( L + 400 \), time 20 s.
Step 2: Equate the speeds
\( \dfrac{L}{10} = \dfrac{L + 400}{20} \Rightarrow 2L = L + 400 \Rightarrow L = 400 \) m.
Step 3: Speed
\( \dfrac{400}{10} = 40 \) m/s.
Step 4: Check
Platform: \( \dfrac{400 + 400}{40} = 20 \) s ✓.""", trick=r"Extra 10 s covers the 400 m platform → speed 40 m/s, length 40 × 10 = 400 m.")
