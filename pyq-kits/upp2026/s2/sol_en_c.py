S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[96] = T(r"""Step 1: Distance to cover
To pass the driver (a point) of the faster train, the slower train covers only its own length: 800 m.
Step 2: Relative speed (opposite directions)
\( 80 + 60 = 140 \) km/h \( = 140 \times \dfrac{5}{18} = \dfrac{350}{9} \) m/s.
Step 3: Time
\( 800 \div \dfrac{350}{9} = \dfrac{7200}{350} \).
Step 4: Answer
\( \approx 20.57 \) seconds.""", r"Point object → only one train's length: \( \dfrac{800 \times 18}{140 \times 5} \approx 20.57 \) s.")
S[97] = T(r"""Step 1: Fencing means perimeter
Perimeter of a square \( = 4 \times \text{side} \).
Step 2: Put the value
\( 4 \times 2800 \).
Step 3: Calculate
\( 11200 \).
Step 4: Answer
11,200 metres of fencing.""", r"\( 4 \times 2800 = 11200 \) m.")
S[98] = T(r"""Step 1: Formula
\( C = 2\pi r \).
Step 2: Put the values
\( C = 2 \times 3.14 \times 92.8 \).
Step 3: Calculate
\( 6.28 \times 92.8 = 582.784 \).
Step 4: Round
\( \approx 582.78 \) cm.""", r"\( 6.28 \times 92.8 = 582.784 \).")
S[99] = T(r"""Step 1: Check 146689
\( 383^{2} = 146689 \) ✓.
Step 2: Check 121801 and 103041
\( 349^{2} = 121801 \) ✓ and \( 321^{2} = 103041 \) ✓.
Step 3: Check 100109
\( 316^{2} = 99856 \) and \( 317^{2} = 100489 \), so 100109 lies between two squares.
Step 4: Answer
100109 is not a perfect square.""", r"Test the nearest squares: \( 316^{2} = 99856 \), \( 317^{2} = 100489 \) → 100109 lies between.")
S[100] = T(r"""Step 1: Interest from Rohan
\( \dfrac{4000 \times 12 \times 3}{100} = 1440 \).
Step 2: Interest from Priyanka
\( \dfrac{5000 \times 12 \times 2}{100} = 1200 \).
Step 3: Add
\( 1440 + 1200 \).
Step 4: Answer
₹2,640.""", r"36% of 4000 + 24% of 5000 \( = 1440 + 1200 = 2640 \).")
S[101] = T(r"""Step 1: Innermost roots
\( \sqrt{225} = 15 \); \( \sqrt{154 + 15} = \sqrt{169} = 13 \).
Step 2: Next layers
\( \sqrt{108 + 13} = \sqrt{121} = 11 \); \( \sqrt{25 + 11} = \sqrt{36} = 6 \).
Step 3: Outer root
\( \sqrt{10 + 6} = \sqrt{16} = 4 \).
Step 4: Final value
\( \dfrac{8 \times 4}{\sqrt[3]{8}} = \dfrac{32}{2} = 16 \).""", r"Work from the inside out: 15 → 13 → 11 → 6 → 4.")
S[102] = T(r"""Step 1: Rule
The LCM of monomials takes each variable with its highest power.
Step 2: Powers of x
\( x^{2} \) and \( x^{1} \) → highest \( x^{2} \).
Step 3: Powers of y
\( y^{1} \) and \( y^{3} \) → highest \( y^{3} \).
Step 4: LCM
\( x^{2}y^{3} \).""", r"LCM → highest powers; HCF → lowest powers.")
S[103] = T(r"""Step 1: Formula
\( A = P\left(1 + \dfrac{r}{100}\right)^{n} \).
Step 2: Put the values
\( A = 1500 \times (1.05)^{2} \).
Step 3: Calculate
\( 1.05^{2} = 1.1025 \); \( 1500 \times 1.1025 = 1653.75 \).
Step 4: Answer
₹1,653.75.""", r"Year by year: \( 1500 \to 1575 \to 1653.75 \).")
S[104] = T(r"""Step 1: Take CP = 100
Marked price \( = 100 + 160 = 260 \).
Step 2: Apply 25% discount
SP \( = 260 \times \dfrac{75}{100} = 195 \).
Step 3: Profit
\( 195 - 100 = 95 \).
Step 4: Profit percent
\( 95\% \).""", r"\( 2.6 \times 0.75 = 1.95 \) → 95% profit.")
S[105] = T(r"""Step 1: Total parts
\( 5 + 2 = 7 \).
Step 2: One part
\( \dfrac{35}{7} = 5 \) litres.
Step 3: Milk
\( 5 \times 5 = 25 \) litres.
Step 4: Check
Water \( = 10 \) litres; \( 25 + 10 = 35 \) ✓.""", r"Milk \( = \dfrac{5}{7} \times 35 = 25 \).")
S[106] = T(r"""Step 1: Take the number as 100
After a 20% rise: 120.
Step 2: Decrease by 20%
\( 120 \times 0.8 = 96 \).
Step 3: Change
\( 96 - 100 = -4 \).
Step 4: Answer
A net 4% decrease.""", r"\( +x\% \) then \( -x\% \) → net loss \( \dfrac{x^{2}}{100}\% = 4\% \).")
S[107] = T(r"""Step 1: Simplify the left side
\( 13450 + 12846 - 1230 = 25066 \).
Step 2: Simplify the right side
\( 23670 + 987 = 24657 \).
Step 3: Equation
\( 25066 - K = 24657 \).
Step 4: Solve
\( K = 25066 - 24657 = 409 \).""", r"\( K = \text{LHS sum} - \text{RHS sum} \).")
S[108] = T(r"""Step 1: Investment ratio
\( 20000 : 30000 = 2 : 3 \).
Step 2: Total parts
\( 2 + 3 = 5 \).
Step 3: One part
\( \dfrac{15000}{5} = 3000 \).
Step 4: K's share
\( 3 \times 3000 = 9000 \). (Both invested for the same 8 months, so time does not change the ratio.)""", r"K's share \( = \dfrac{3}{5} \times 15000 = 9000 \).")
S[109] = T(r"""Step 1: Count decimal places in each number
0.2 → 1, 0.03 → 2, 0.004 → 3.
Step 2: Total decimal places
\( 1 + 2 + 3 = 6 \).
Step 3: Multiply the digits
\( 2 \times 3 \times 4 = 24 \).
Step 4: Product
\( 0.000024 \) — 6 digits to the right of the decimal point.""", r"Add the decimal places: \( 1 + 2 + 3 = 6 \).")
S[110] = T(r"""Step 1: Rule
Product of two numbers \( = \) HCF \( \times \) LCM.
Step 2: Put the values
\( 108 \times x = 4 \times 5940 \).
Step 3: Solve
\( x = \dfrac{23760}{108} = 220 \).
Step 4: Check
\( \text{HCF}(108, 220) = 4 \) ✓.""", r"\( x = \dfrac{\text{HCF} \times \text{LCM}}{108} = 220 \).")
S[111] = T(r"""Step 1: Formula
\( SP = CP \times \dfrac{100 + \text{Profit}\%}{100} \).
Step 2: Put the values
\( 40000 \times \dfrac{115}{100} \).
Step 3: Calculate
\( 46000 \).
Step 4: Answer
₹46,000.""", r"15% of 40,000 = 6,000 → SP ₹46,000.")
S[112] = T(r"""Step 1: Division method
\( 452 = 234 \times 1 + 218 \).
Step 2: Continue
\( 234 = 218 \times 1 + 16 \); \( 218 = 16 \times 13 + 10 \).
Step 3: Continue
\( 16 = 10 + 6 \); \( 10 = 6 + 4 \); \( 6 = 4 + 2 \); \( 4 = 2 \times 2 + 0 \).
Step 4: HCF
The last non-zero remainder is 2.""", r"\( 234 = 2 \times 3^{2} \times 13 \), \( 452 = 2^{2} \times 113 \) → common factor only 2.")
S[113] = T(r"""Step 1: Letters of ESTABLISHMENT
E, S, T, A, B, L, I, S, H, M, E, N, T.
Step 2: Check TABLE, SHINE, STABLE
All their letters are available.
Step 3: Check CANDLE
It needs C and D.
Step 4: Answer
There is no C or D, so CANDLE cannot be formed.""", r"Spot the missing letters (C, D).")
S[114] = T(r"""Step 1: Letters of ILLUSTRATION
I, L, L, U, S, T, R, A, T, I, O, N.
Step 2: Check STATION, TAILOR, RATION
All letters are available (two T's for STATION ✓).
Step 3: Check NATIVE
It needs V and E.
Step 4: Answer
NATIVE cannot be formed.""", r"Look for letters not in the word — V and E.")
S[115] = T(r"""Step 1: Use coordinates
Start at (0, 0); 40 m North → (0, 40).
Step 2: Right turn (now facing East)
60 m → (60, 40).
Step 3: Right turn again (facing South)
80 m → (60, −40).
Step 4: Left turn (facing East)
30 m → (90, −40). He is East and South of the start → South-East.""", r"Net 90 m East and 40 m South → South-East.")
S[116] = T(r"""Step 1: Compare ILGDC and KNIFE
I→K, L→N, G→I, D→F, C→E: each letter +2.
Step 2: Check QUMPB → SWORD
Q→S, U→W, M→O, P→R, B→D: +2 ✓.
Step 3: Apply to DPMLB
D→F, P→R, M→O, L→N, B→D.
Step 4: Answer
FROND.""", r"Each letter +2.")
S[117] = T(r"""Step 1: Place Q at (0, 0)
Q's home is 20 km south of P, so P is at (0, 20).
Step 2: Place R
R is 21 km east of Q: (21, 0).
Step 3: P from R
P − R \( = (-21, 20) \): 21 km west and 20 km north.
Step 4: Direction
North-West.""", r"West + North → North-West.")
S[118] = T(r"""Step 1: Highest temperature
38°C (Day 4).
Step 2: Lowest temperature
29°C (Day 3).
Step 3: Range formula
Range = Highest − Lowest.
Step 4: Answer
\( 38 - 29 = 9^{\circ}\mathrm{C} \).""", r"Range = max − min.")
S[119] = T(r"""Step 1: First move
8 km East.
Step 2: Right turn
Facing East, a right turn means South: 6 km South.
Step 3: Right triangle
Shortest distance \( = \sqrt{8^{2} + 6^{2}} = \sqrt{100} \).
Step 4: Answer
10 km.""", r"6–8–10 triplet.")
S[120] = T(r"""Step 1: First letters
L, M, O, R → +1, +2, +3, so next +4 → V; then V + 5 → A ✓ (wrap around).
Step 2: Second letters
A, C, F, J → +2, +3, +4, so next +5 → O; then O + 6 → U ✓.
Step 3: Missing term
VO.
Step 4: Check
The series reads LA, MC, OF, RJ, VO, AU ✓.""", r"Both letters move with growing gaps (+1, +2, … and +2, +3, …).")
S[121] = T(r"""Step 1: Rule
Before words starting with "r", the negative prefix "in-" becomes "ir-".
Step 2: Apply
ir + replaceable → irreplaceable.
Step 3: Meaning
Irreplaceable means impossible to replace.
Step 4: Reject the others
"Orreplaceable", "disreplaceable" and "inreplaceable" are not English words.""", r"in- → ir- before r (irregular, irrelevant, irreplaceable).")
S[122] = T(r"""Step 1: Identify the rectangle
The rectangle stands for Lime juice.
Step 2: "Only Lime"
We need the region inside the rectangle but outside both the triangle and the circle.
Step 3: Read the figure
Only the number 6 lies in that region (5 is shared with the triangle, 2 and 4 with the circle).
Step 4: Answer
6 people like only Lime juice.""", r"Only one shape → the part of that shape touching no other shape.")
S[123] = T(r"""Step 1: Letters of DETERMINATION
D, E, T, E, R, M, I, N, A, T, I, O, N.
Step 2: Check VITAMIN, GRAPES, TIMBER
They need V, G/P/S and B — not available.
Step 3: Check TERMINATION
T, E, R, M, I, N, A, T, I, O, N — two T's, two I's and two N's are all available.
Step 4: Answer
TERMINATION can be formed.""", r"Look for missing letters; then count repeats.")
S[124] = T(r"""Step 1: Letters of CONSERVATION
C, O, N, S, E, R, V, A, T, I, O, N.
Step 2: Check ENTRY, GENERAL, LITTLE
They need Y, G/L and L — not available.
Step 3: Check CREATION
C, R, E, A, T, I, O, N — all available.
Step 4: Answer
CREATION can be formed.""", r"Reject words with letters not present (Y, G, L).")
S[125] = T(r"""Step 1: Draw the diagram
Swans ⊂ Fishes ⊂ Crabs.
Step 2: Conclusion 1
All swans are inside Crabs → "All swans are crabs" follows.
Step 3: Conclusion 2
If all swans are crabs, then some crabs are swans (conversion) → follows.
Step 4: Answer
Both conclusions follow.""", r"All A are B + All B are C → All A are C, and so Some C are A.")
S[126] = T(r"""Step 1: Statement I alone
Knowing one side (6) does not fix the triangle's shape, so the area is unknown.
Step 2: Statement II alone
An equilateral triangle with no side length has no fixed area.
Step 3: Both together
Side 6 and equilateral: \( \text{Area} = \dfrac{\sqrt{3}}{4} \times 6^{2} = 9\sqrt{3} \).
Step 4: Answer
Both statements are required.""", r"Equilateral area needs the side: \( \dfrac{\sqrt{3}}{4}a^{2} \).")
S[127] = T(r"""Step 1: Read the graph
C1: 50 + 100; C2: 150 + 200; C3: 25 + 100; C4: 96 + 100; C5: 35 + 50.
Step 2: Combined sales
C1 = 150, C2 = 350, C3 = 125, C4 = 196, C5 = 85.
Step 3: Compare
350 is the largest.
Step 4: Answer
Branch C2.""", r"C2 has the tallest bars in both years.")
S[128] = T(r"""Step 1: Inner bracket \( 14 * 5 \)
\( 14 + 5 \times 2 = 24 \).
Step 2: \( 24 \# 24 \)
\( 24 - 24 \div 3 = 24 - 8 = 16 \).
Step 3: \( 16 \$ 9 \)
\( 16 \times 9 + 1 \).
Step 4: Answer
\( 144 + 1 = 145 \).""", r"Use BODMAS inside each defined operation.")
S[129] = T(r"""Step 1: Total distance
\( 120 + 95 + 145 + 140 = 500 \) km.
Step 2: Number of days
4.
Step 3: Average
\( \dfrac{500}{4} \).
Step 4: Answer
125 km.""", r"\( 500 \div 4 = 125 \).")
S[130] = T(r"""Step 1: Letters of NATIONAL
N, A, T, I, O, N, A, L.
Step 2: Check NATION, ANT, LOAN
All letters are available.
Step 3: Check ALONE
It needs E.
Step 4: Answer
ALONE cannot be formed.""", r"No E in NATIONAL.")
S[131] = T(r"""Step 1: Place D
D at (0, 0); D % B → B is North-East of D: (1, 1).
Step 2: B & C
C is South of B: (1, 0).
Step 3: C ^ A
A is East of C: (2, 0).
Step 4: A from D
A is straight to the right of D → East.""", r"NE then S cancels the north part; then E → East.")
S[132] = T(r"""Step 1: Rule
RAIN → NIAR and SNOW → WONS: the word is written in reverse.
Step 2: Code CLOUD
CLOUD → DUOLC.
Step 3: Second letter from the right of DUOLC
L.
Step 4: Third letter from the left of CLOUD
O. So the answer is L and O.""", r"Reverse the word, then read the positions asked.")
S[133] = T(r"""Step 1: Number part
\( 0.16 \times 0.2 = 0.032 \), \( 0.032 \times 0.3 = 0.0096 \): multipliers 0.2, 0.3, 0.4, …
Step 2: Missing number
\( 0.0096 \times 0.4 = 0.00384 \) (then \( \times 0.5 = 0.00192 \) ✓).
Step 3: Letter part
V(22), Q(17), L(12): each −5, so next \( 12 - 5 = 7 \) → G (then B ✓).
Step 4: Missing term
0.00384G.""", r"Numbers × 0.2, 0.3, 0.4 …; letters −5.")
S[134] = T(r"""Step 1: Cricket players
45.
Step 2: Those who play both
15.
Step 3: Only cricket
\( 45 - 15 \).
Step 4: Answer
30 students.""", r"Only A = A − both.")
S[135] = T(r"""Step 1: Electric vehicles and Cars
Some cars are electric and some are not, and some EVs are not cars → the circles overlap.
Step 2: Electric vehicles and Bicycles
E-bicycles are both, but most bicycles are not electric → these circles also overlap.
Step 3: Cars and Bicycles
No car is a bicycle → these circles do not touch.
Step 4: Diagram
Three circles in a chain with EV in the middle — figure 3.""", r"Middle set overlaps both; the two outer sets stay apart.")
S[136] = T(r"""Step 1: Apples and fruits
Every apple is a fruit → Apples lie inside Fruits.
Step 2: Apples and red objects
Some apples are red (others are green/yellow) → partial overlap.
Step 3: Red objects
Many red things are not apples (a red car, a rose).
Step 4: Match
Option A states exactly this; the others claim false "all" or "no overlap" relations.""", r"Apples ⊂ Fruits; Apples ∩ Red ≠ ∅; Red ⊄ Apples.")
S[137] = T(r"""Step 1: Rule
\( P(\text{not } E) = 1 - P(E) \).
Step 2: Put the value
\( 1 - 0.55 \).
Step 3: Calculate
\( 0.45 \).
Step 4: Check
\( 0.55 + 0.45 = 1 \) ✓.""", r"Complement \( = 1 - p \).")
S[138] = T(r"""Step 1: Value of \( \sqrt{2} \)
\( \sqrt{2} \approx 1.41421 \).
Step 2: Compare with four decimals
1.4100, 1.4140, 1.4142, 1.41421.
Step 3: Order
\( 1.41 < 1.414 < 1.4142 < \sqrt{2} \).
Step 4: Answer
1.41, 1.414, 1.4142, \( \sqrt{2} \).""", r"Pad with zeros to the same length before comparing.")
S[139] = T(r"""Step 1: Letters of DANGEROUS
D, A, N, G, E, R, O, U, S — 9 letters.
Step 2: Alphabetical order
A, D, E, G, N, O, R, S, U.
Step 3: Middle position
With 9 letters, the middle is the 5th.
Step 4: Answer
The 5th letter is N.""", r"Middle of 9 = 5th.")
S[140] = T(r"""Step 1: Subjects below 70
Only English (68).
Step 2: Number failed
1 out of 6 subjects.
Step 3: Percentage
\( \dfrac{1}{6} \times 100 \).
Step 4: Answer
\( \approx 16.67\% \).""", r"\( \dfrac{1}{6} = 16.67\% \).")
S[141] = T(r"""Step 1: Common word in sentences 1 and 3
"visit" → common code "pa".
Step 2: Code of "there"
"visit there" = "na pa", so "there" = "na".
Step 3: Check with "and"
"and" is common to sentences 2 and 3 → "ra".
Step 4: Answer
"there" is written as "na".""", r"Find common words to pair codes.")
S[142] = T(r"""Step 1: Total time needed
\( 5 \times 40 = 200 \) min \( = 3 \) h 20 min.
Step 2: Finish time
9:25 PM.
Step 3: Count back
9:25 PM − 3 h = 6:25 PM; − 20 min = 6:05 PM.
Step 4: Answer
She should start at 6:05 PM.""", r"9:25 − 3:20 = 6:05.")
S[143] = T(r"""Step 1: Days in February 2024
2024 is a leap year → 29 days.
Step 2: Thursdays
The 1st is a Thursday, so Thursdays fall on 1, 8, 15, 22, 29.
Step 3: Count
5 Thursdays.
Step 4: Reason
29 days = 4 weeks + 1 day, and that extra day is the starting day (Thursday).""", r"Leap February: the 1st weekday appears 5 times.")
S[144] = T(r"""Step 1: CAB
C = 3, A = 1, B = 2; sum = 6; \( 6 \times 2 = 12 \) ✓.
Step 2: LAN
L = 12, A = 1, N = 14; sum = 27; \( 27 \times 2 = 54 \) ✓.
Step 3: WAN
W = 23, A = 1, N = 14; sum = 38.
Step 4: Code
\( 38 \times 2 = 76 \).""", r"Code = 2 × (sum of letter positions).")
S[145] = T(r"""Step 1: Letters of BRIGHT
B, R, I, G, H, T — 6 different letters.
Step 2: Arrangements of 3 out of 6
\( {}^{6}P_{3} = 6 \times 5 \times 4 \).
Step 3: Calculate
120.
Step 4: Answer
120 arrangements.""", r"\( {}^{n}P_{r} = n(n-1)\dots \) → \( 6 \times 5 \times 4 = 120 \).")
S[146] = T(r"""Step 1: Start
Facing East.
Step 2: 90° clockwise, then 180° anticlockwise
East → South; South → North.
Step 3: About-turn
North → South.
Step 4: 90° clockwise
South → West.""", r"Net turn: \( +90 - 180 + 180 + 90 = 180^{\circ} \) → opposite of East = West.")
S[147] = T(r"""Step 1: Common start
All four words begin with "Na".
Step 2: Third letter
Narrate (r), National (t), Natural (t), Navigate (v): r < t < v.
Step 3: Break the tie
Nati- before Natu- (i < u).
Step 4: Order
Narrate, National, Natural, Navigate → second is National.""", r"Compare letter by letter.")
S[148] = T(r"""Step 1: Required total for 6 matches
\( 6 \times 200 = 1200 \).
Step 2: Total of five matches
\( 165 + 210 + 185 + 240 + 175 = 975 \).
Step 3: Runs needed
\( 1200 - 975 \).
Step 4: Answer
225 runs.""", r"Deviations from 200: −35, +10, −15, +40, −25 = −25 → need 200 + 25 = 225.")
S[149] = T(r"""Step 1: Today
Day before yesterday = Saturday → yesterday Sunday → today Monday.
Step 2: Tomorrow
Tuesday.
Step 3: Three days after tomorrow
Tuesday + 3 = Friday.
Step 4: Answer
Friday.""", r"Today + 4 days = Monday + 4 = Friday.")
S[150] = T(r"""Step 1: 2019 total income
\( 940 + 160 + 50 + 260 + 40 = 1450 \) crore.
Step 2: Export earnings in 2019
260 crore.
Step 3: Percentage
\( \dfrac{260}{1450} \times 100 \).
Step 4: Answer
\( \approx 17.93\% \).""", r"\( \dfrac{260}{1450} = \dfrac{26}{145} \approx 0.1793 \).")
