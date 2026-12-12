S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[132] = T(r"""Step 1: Rule
Compound interest = Amount − Principal.
Step 2: Values
Amount ₹16,854, Principal ₹15,000.
Step 3: Subtract
\( 16854 - 15000 = 1854 \).
Step 4: Check
\( 15000 \times 1.06^{2} = 16854 \), so the period is 2 years ✓. CI = ₹1,854.""", r"CI = A − P.")
S[133] = T(r"""Step 1: Milk and water now
Milk \( = \dfrac{7}{10} \times 120 = 84 \) L; water \( = 36 \) L.
Step 2: Milk stays the same
New ratio \( 84 : w = 3 : 2 \).
Step 3: Required water
\( w = \dfrac{84 \times 2}{3} = 56 \) L.
Step 4: Water to add
\( 56 - 36 = 20 \) litres.""", r"Keep milk fixed; find new water from the ratio.")
S[134] = T(r"""Step 1: Write the expression
\( \dfrac{3}{20} \times 120 \).
Step 2: Divide
\( 120 \div 20 = 6 \).
Step 3: Multiply
\( 6 \times 3 = 18 \).
Step 4: Answer
18.""", r"\( 120 \div 20 \times 3 = 18 \).")
S[135] = T(r"""Step 1: Rule
Product = HCF × LCM.
Step 2: Equation
\( 218 \times x = 2 \times 42728 \).
Step 3: Solve
\( x = \dfrac{85456}{218} = 392 \).
Step 4: Answer
392.""", r"\( x = \dfrac{\text{HCF} \times \text{LCM}}{218} \).")
S[136] = T(r"""Step 1: Rule
The required number divides the differences of the numbers.
Step 2: Differences
\( 1245 - 1005 = 240 \), \( 1485 - 1245 = 240 \), \( 1485 - 1005 = 480 \).
Step 3: HCF of differences
\( \text{HCF}(240, 240, 480) = 240 \).
Step 4: Answer
240.""", r"Same remainder → HCF of differences.")
S[137] = T(r"""Step 1: Difference in percentage
\( 58\% - 42\% = 16\% \).
Step 2: Total votes
4500.
Step 3: Calculate
\( \dfrac{16}{100} \times 4500 = 720 \).
Step 4: Answer
Q got 720 more votes.""", r"Work with the percentage difference directly.")
S[138] = T(r"""Step 1: Write the numbers
A = a, B = a+2, …, F = a+10.
Step 2: Use A + F
\( 2a + 10 = 1586 \Rightarrow a = 788 \).
Step 3: Sum of six numbers
\( 6a + (0 + 2 + 4 + 6 + 8 + 10) = 4728 + 30 \).
Step 4: Answer
4758.""", r"Sum = 3 × (A + F) = 3 × 1586 = 4758.")
S[139] = T(r"""Step 1: Formula
\( SP = CP \times \dfrac{100 - 2.5}{100} \).
Step 2: Put the values
\( 18560 \times 0.975 \).
Step 3: Calculate
\( 18560 - 464 = 18096 \).
Step 4: Answer
₹18,096.""", r"2.5% of 18,560 = 464 → SP = 18,096.")
S[140] = T(r"""Step 1: Rule
For circles touching externally, the distance between centres = sum of radii.
Step 2: Radii
8 cm and 17 cm.
Step 3: Add
\( 8 + 17 = 25 \).
Step 4: Answer
25 cm.""", r"External touch → \( r_1 + r_2 \); internal touch → \( r_1 - r_2 \).")
S[141] = T(r"""Step 1: Formula
\( SI = \dfrac{P \times R \times T}{100} \).
Step 2: Put the values
\( \dfrac{12800 \times 7 \times 3}{100} \).
Step 3: Calculate
\( 128 \times 21 = 2688 \).
Step 4: Answer
₹2,688.""", r"1% of 12,800 = 128; × 21 = 2,688.")
S[142] = T(r"""Step 1: Divisions first
\( 450 \div 3 = 150 \); \( 625 \div 5 = 125 \).
Step 2: Write
\( 150 + 125 - 44 + 25 \).
Step 3: Add and subtract left to right
\( 275 - 44 + 25 = 256 \).
Step 4: Answer
256.""", r"BODMAS: ÷ before + and −.")
S[143] = T(r"""Step 1: Formula
Area \( = \dfrac{1}{2} \times \text{base} \times \text{height} \).
Step 2: Put the values
\( \dfrac{1}{2} \times 13.9 \times 11.3 \).
Step 3: Calculate
\( 13.9 \times 11.3 = 157.07 \); half = 78.535.
Step 4: Answer
\( \approx 78.53 \) cm².""", r"\( 13.9 \times 11.3 \div 2 \).")
S[144] = T(r"""Step 1: LCM of 7, 9 and 11
They have no common factor → \( 7 \times 9 \times 11 = 693 \).
Step 2: Add the remainder
\( 693 + 4 = 697 \).
Step 3: Check
697 ÷ 7, 9 and 11 leaves 4 each time ✓.
Step 4: Answer
697.""", r"Smallest number = LCM + common remainder.")
S[145] = T(r"""Step 1: Make b equal
\( a : b = 3 : 2 = 12 : 8 \).
Step 2: Second ratio
\( b : c = 8 : 7 \).
Step 3: Combine
\( a : b : c = 12 : 8 : 7 \).
Step 4: Check
\( 12 : 8 = 3 : 2 \) ✓ and \( 8 : 7 \) ✓.""", r"Equalise the common term b.")
S[146] = T(r"""Step 1: Total of 12 numbers
\( 12 \times 62 = 744 \).
Step 2: Middle three (5th, 6th, 7th)
\( 744 - 4 \times 64 - 5 \times 60 = 744 - 256 - 300 = 188 \).
Step 3: Use the relations
Let 6th = x; 5th = x + 8; 7th = x + 7 → \( 3x + 15 = 188 \Rightarrow x = 57.67 \).
Step 4: Average of 6th and 7th
\( \dfrac{57.67 + 64.67}{2} \approx 61.17 \).""", r"Isolate the middle three numbers first.")
S[147] = T(r"""Step 1: Ratio of investments
\( 18000 : 24000 : 30000 = 3 : 4 : 5 \).
Step 2: Value of one part
\( \dfrac{14400}{12} = 1200 \).
Step 3: Difference between W and V
\( 5 - 4 = 1 \) part.
Step 4: Answer
₹1,200.""", r"Difference of parts × one part.")
S[148] = T(r"""Step 1: Take CP = 100
SP = 112 (12% profit).
Step 2: Marked price
\( 0.95 \times MP = 112 \Rightarrow MP = \dfrac{112}{0.95} \approx 117.9 \).
Step 3: Profit without discount
\( 117.9 - 100 = 17.9 \).
Step 4: Answer
About 18%.""", r"\( \dfrac{112}{95} \times 100 \approx 118 \) → ≈ 18%.")
S[149] = T(r"""Step 1: Collect x terms
\( 0.04 + 0.11 = 0.5x - 0.2x \).
Step 2: Simplify
\( 0.15 = 0.3x \).
Step 3: Solve
\( x = \dfrac{0.15}{0.3} = 0.5 \).
Step 4: Check
LHS \( = 0.14 \); RHS \( = 0.25 - 0.11 = 0.14 \) ✓.""", r"\( x = \dfrac{0.04 + 0.11}{0.5 - 0.2} = 0.5 \).")
S[150] = T(r"""Step 1: Speeds
Car = c km/h, train = 1.5c km/h.
Step 2: Time difference
Train's running time is 25 min less: \( \dfrac{80}{c} - \dfrac{80}{1.5c} = \dfrac{25}{60} \).
Step 3: Simplify
\( \dfrac{80}{c} \times \dfrac{1}{3} = \dfrac{5}{12} \Rightarrow \dfrac{80}{c} = \dfrac{5}{4} \).
Step 4: Solve
\( c = 64 \) km/h.""", r"Check option: car 64 → 75 min; train 96 → 50 min; difference 25 min ✓.")
