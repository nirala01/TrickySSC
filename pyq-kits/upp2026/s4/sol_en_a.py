S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[1] = T(r"""Step 1: North–South movement
10 km North and then 10 km South cancel out, so the net North–South shift is 0.
Step 2: East–West movement
6 km East and then 2 km West → net \( 6 - 2 = 4 \) km East.
Step 3: Combine
He is on the same horizontal line as the start, 4 km to the East.
Step 4: Answer
Shortest distance = 4 km, direction = East.""", r"Cancel opposite moves first: N 10 − S 10 = 0; E 6 − W 2 = 4 E.")
S[2] = T(r"""Step 1: What is needed
The cost of one item.
Step 2: Check statement I
Total cost of 5 identical items = 100 → one item \( = \dfrac{100}{5} = 20 \). Sufficient.
Step 3: Check statement II
The colour of the items says nothing about their cost. Not sufficient.
Step 4: Answer
Only statement I is sufficient.""", r"Colour/shape facts never give a price.")
S[3] = T(r"""Step 1: Study EAGLE : ELGAE
EAGLE written backwards is E-L-G-A-E = ELGAE.
Step 2: Confirm with BRICK : KCIRB
BRICK written backwards is K-C-I-R-B = KCIRB ✓. The rule is 'reverse the word'.
Step 3: Apply to ? : YLRAE
The missing word reversed must give YLRAE, so the word is YLRAE reversed = EARLY.
Step 4: Answer
EARLY.""", r"Second cluster = first cluster read backwards.")
S[4] = T(r"""Step 1: First letters
J, L, ?, P, R → J(10), L(12), N(14), P(16), R(18): +2 each time → N.
Step 2: Second letters
B, A, ?, Y, X → B(2), A(1), Z(26), Y(25), X(24): −1 each time, going backwards round the alphabet → Z.
Step 3: Combine
The missing term is N + Z = NZ.
Step 4: Answer
NZ.""", r"First letter +2, second letter −1 (A − 1 = Z).")
S[5] = T(r"""Step 1: Total production
\( 1500 + 2500 + 2000 + 4000 = 10000 \) units.
Step 2: Q2 production
2500 units.
Step 3: Fraction
\( \dfrac{2500}{10000} = \dfrac{1}{4} \).
Step 4: Answer
\( \dfrac{1}{4} \).""", r"Part ÷ total, then cancel zeros.")
S[6] = T(r"""Step 1: Draw the statements
Guitars lie inside Instruments, and Instruments lie inside Sitars.
Step 2: Conclusion 1 — All sitars are instruments
Sitars is the outermost circle; only some sitars must be instruments. Does not follow.
Step 3: Conclusion 2 — All guitars are sitars
Guitars ⊂ Instruments ⊂ Sitars, so every guitar is a sitar. Follows.
Step 4: Answer
Only Conclusion 2 follows.""", r"All A are B + All B are C ⇒ All A are C (never the reverse).")
S[7] = T(r"""Step 1: First letters
T, W, Z, ?, F, I → +3 each: T→W→Z→C→F→I. Missing first letter = C.
Step 2: Second letters
Z, V, R, ?, J, F → −4 each: Z→V→R→N→J→F. Missing second letter = N.
Step 3: Third letters
C, H, M, ?, W, B → +5 each: C→H→M→R→W→B. Missing third letter = R.
Step 4: Answer
CNR.""", r"Track each letter position separately: +3, −4, +5.")
S[8] = T(r"""Step 1: Movements
3 km West, then 4 km North.
Step 2: Right triangle
The two legs are 3 km and 4 km at right angles.
Step 3: Shortest distance
\( \sqrt{3^2 + 4^2} = \sqrt{25} = 5 \) km.
Step 4: Direction
She is to the West and to the North of her house → 5 km, North-West.""", r"3-4-5 triplet; W + N = North-West.")
S[9] = T(r"""Step 1: Letters of DEDICATION
D, E, I, C, A, T, O, N (repetition allowed).
Step 2: Check ACTION, NOTICE, CATION
All their letters (A, C, T, I, O, N, E) are present → can be formed.
Step 3: Check EDUCATION
It needs the letter U, which is not in DEDICATION.
Step 4: Answer
EDUCATION cannot be formed.""", r"Look for one letter that is missing from the given word.")
S[10] = T(r"""Step 1: Decode Z % U
U is to the North-East of Z.
Step 2: Decode U ^ V and V @ T
V is to the South of U, and T is to the East of V.
Step 3: Place points
Take U at (0, 0) → V at (0, −1) → T at (1, −1).
Step 4: U with respect to T
From T, U is 1 unit West and 1 unit North → North-West.""", r"Plot the chain on a grid; read the target from the reference point.")
S[11] = T(r"""Step 1: Place Manisha
Put Manisha at (0, 0); Dolly is 2 m to her West.
Step 2: Place Fina and Kareena
Fina is 3 m South of Manisha → (0, −3). Kareena is 2 m West of Fina → (−2, −3).
Step 3: Manisha from Kareena
Manisha is 2 m East and 3 m North of Kareena.
Step 4: Answer
North-East.""", r"East + North together = North-East.")
S[12] = T(r"""Step 1: Letters of ADVANTAGE
A, D, V, N, T, G, E.
Step 2: Check AGENT, GAVE, GATE
All their letters are available → can be formed.
Step 3: Check VENUE
It needs U, which is not in ADVANTAGE (and needs two E's).
Step 4: Answer
VENUE cannot be formed.""", r"Spot the missing letter (U).")
S[13] = T(r"""Step 1: Inner bracket 16 * 20
\( 16 + 20 \times 4 = 16 + 80 = 96 \).
Step 2: 35 # 96
\( 35 - 96 \div 3 = 35 - 32 = 3 \).
Step 3: 3 $ 5
\( 3 \times 5 + 21 = 15 + 21 = 36 \).
Step 4: Answer
36.""", r"Solve the innermost bracket first; follow BODMAS inside each rule.")
S[14] = T(r"""Step 1: Letters of TECHNOLOGY
T, E, C, H, N, O, L, O, G, Y (each once, O twice).
Step 2: Reject TEACH and MACHINE
Both need A (MACHINE also needs M and I) — not available.
Step 3: Reject NEST
It needs S — not available.
Step 4: Check ECHO
E, C, H, O are all present → ECHO can be formed.""", r"Check the rare letters (A, S, M) first.")
S[15] = T(r"""Step 1: East–West
6 km West, then 2 km East → net 4 km West.
Step 2: North–South
4 km North, then 3 km North → net 7 km North.
Step 3: Final position
4 km West and 7 km North of the warehouse.
Step 4: Answer
North-West.""", r"Net West + net North = North-West.")
S[16] = T(r"""Step 1: Movements
6 km North, then 8 km East — at right angles.
Step 2: Use Pythagoras
Distance \( = \sqrt{6^2 + 8^2} \).
Step 3: Calculate
\( \sqrt{36 + 64} = \sqrt{100} = 10 \) km.
Step 4: Answer
10 km.""", r"6-8-10 is a Pythagorean triplet (3-4-5 × 2).")
S[17] = T(r"""Step 1: Read screen time
Teens 8.5, Young Adults 7, Middle-aged 5.5, Seniors 4 hours.
Step 2: Lowest screen time
Seniors (4 hours).
Step 3: Read night sleep
Teens 7, Young Adults 6.5, Middle-aged 7.2, Seniors 7.5 hours → highest is Seniors.
Step 4: Answer
Seniors (55+) have both the lowest screen time and the highest sleep.""", r"Find the shortest black bar and the tallest grey bar.")
S[18] = T(r"""Step 1: Number the letters
E1, I2, N3, O4, P5, R6, T7.
Step 2: Find the word
The letters form PROTEIN.
Step 3: Write the positions
P5, R6, O4, T7, E1, I2, N3.
Step 4: Answer
5647123.""", r"Make the word first, then read each letter's number.")
S[19] = T(r"""Step 1: Only bananas
Regions that lie inside the ellipse but outside the rectangle and the triangle.
Step 2: Check each letter
E, F lie in the rectangle; D lies in the triangle; A is only in the rectangle; C is only in the triangle.
Step 3: Remaining ellipse regions
G (top of the ellipse) and B (bottom of the ellipse) are in the ellipse alone.
Step 4: Answer
B and G.""", r"'Only X' = inside X's shape, outside every other shape.")
S[20] = T(r"""Step 1: Evaluate
\( 2^5 = 32,\ 5^2 = 25,\ 4^3 = 64,\ 3^4 = 81 \).
Step 2: Largest
\( 3^4 = 81 \), then \( 4^3 = 64 \).
Step 3: Then
\( 2^5 = 32 \), then \( 5^2 = 25 \).
Step 4: Answer
\( 3^4, 4^3, 2^5, 5^2 \).""", r"Compute each power, then sort.")
S[21] = T(r"""Step 1: Type of problem
Order matters and no repetition → permutation \( ^{8}P_{5} \).
Step 2: Formula
\( ^{8}P_{5} = 8 \times 7 \times 6 \times 5 \times 4 \).
Step 3: Calculate
\( 8 \times 7 = 56;\ 56 \times 6 = 336;\ 336 \times 5 = 1680;\ 1680 \times 4 = 6720 \).
Step 4: Answer
6720 codes.""", r"nPr = product of r numbers counting down from n.")
S[22] = T(r"""Step 1: Dogs and Mammals
Every dog is a mammal → the Dogs circle lies inside the Mammals circle.
Step 2: Fish and Mammals
Fish are not mammals → the Fish circle is separate.
Step 3: Fish and Dogs
No dog is a fish → separate as well.
Step 4: Answer
One circle inside another, plus a separate circle — figure 4.""", r"Subset = circle inside circle; unrelated = separate circle.")
S[23] = T(r"""Step 1: Total income
₹57,000.
Step 2: House rent
20% of 57,000 \( = 0.20 \times 57000 = 11400 \).
Step 3: Remaining income
\( 57000 - 11400 = 45600 \).
Step 4: Answer
₹45,600 (that is, 80% of the income).""", r"Remaining = (100 − 20)% of 57,000 = 80% × 57,000.")
S[24] = T(r"""Step 1: Sample space
Two tosses → HH, HT, TH, TT = 4 outcomes.
Step 2: Complement
'No head' = TT only, probability \( \dfrac{1}{4} \).
Step 3: At least one head
\( 1 - \dfrac{1}{4} = \dfrac{3}{4} \).
Step 4: Answer
\( \dfrac{3}{4} \).""", r"At least one = 1 − none.")
S[25] = T(r"""Step 1: Decode the rule from SERENDIPITY → TDSDOEHQHUZ
S→T (+1), E→D (−1), R→S (+1), N→O (+1), I→H (−1), Y→Z (+1): consonants +1, vowels −1.
Step 2: Confirm with GLABELLA → HMZCDMMZ
G→H, L→M, A→Z, B→C, E→D ✓.
Step 3: Code INTERROBANG
I→H, N→O, T→U, E→D, R→S, R→S, O→N, B→C, A→Z, N→O, G→H → HOUDSSNCZOH.
Step 4: Seventh from the right
11 letters, so 7th from right = 5th from left = S.""", r"Vowels −1, consonants +1; kth from right = (n − k + 1)th from left.")
S[26] = T(r"""Step 1: Start
Facing North.
Step 2: Two right turns of 90°
North → East → South.
Step 3: 180° to the left
South → North.
Step 4: 180° to the right
North → South. He finally faces South.""", r"A 180° turn just reverses the direction, left or right.")
S[27] = T(r"""Step 1: Formula
\( n(A \cup B) = n(A) + n(B) - n(A \cap B) \).
Step 2: Values
\( n(A) = 28,\ n(B) = 35,\ n(A \cap B) = 12 \).
Step 3: Calculate
\( 28 + 35 - 12 = 51 \).
Step 4: Answer
51.""", r"Union = sum − common.")
S[28] = T(r"""Step 1: First letters
A, C, E, G, I → +2 each → next K.
Step 2: Second letters
D, F, H, J, L → +2 each → next N.
Step 3: Numbers
2, 6, 12, 20, 30 = 1×2, 2×3, 3×4, 4×5, 5×6 → next 6×7 = 42.
Step 4: Answer
KN42.""", r"Numbers are n(n + 1).")
S[29] = T(r"""Step 1: Values
2020 revenue = 35, 2022 revenue = 80 (₹ lakh).
Step 2: Increase
\( 80 - 35 = 45 \).
Step 3: Percentage increase
\( \dfrac{45}{35} \times 100 = 128.57\% \).
Step 4: Answer
128.57%.""", r"% increase = increase ÷ old value × 100.")
S[30] = T(r"""Step 1: Common start
All four start with 'St'.
Step 2: Third and fourth letters
Stat- (Station, Stately), Stay- (Staying), Stor- (Storage).
Step 3: Order the Stat- words
Stately (e) comes before Station (i).
Step 4: Answer
Order: Stately, Station, Staying, Storage → second is Station.""", r"Compare letter by letter until they differ.")
S[31] = T(r"""Step 1: Start day
15 May is a Monday.
Step 2: Days passed
14 June is 30 days after 15 May (16 days left in May + 14 days in June).
Step 3: Odd days
\( 30 \div 7 \) leaves remainder 2.
Step 4: Answer
Monday + 2 = Wednesday.""", r"Add the remainder of (days ÷ 7) to the start day.")
S[32] = T(r"""Step 1: Common start
All words start with 'ba'.
Step 2: Third letters
baffles (f), baggage (g), baleful (l), ballad (l).
Step 3: Order
f comes before g and l.
Step 4: Answer
baffles comes first.""", r"Third letter decides here: f < g < l.")
S[33] = T(r"""Step 1: Start
He sets off at 11:55 AM.
Step 2: First part
After 45 minutes it is 12:40 PM.
Step 3: Detour delay
15 minutes lost → 12:55 PM.
Step 4: Remaining journey
1 hour 35 minutes after 12:55 PM → 2:30 PM.""", r"Add the times one stage at a time.")
S[34] = T(r"""Step 1: Positions
S = 19, K = 11.
Step 2: Difference
\( 19 - 11 = 8 \).
Step 3: Letter at position 8
A1 B2 C3 D4 E5 F6 G7 H8.
Step 4: Answer
H.""", r"Remember EJOTY: E5, J10, O15, T20, Y25.")
S[35] = T(r"""Step 1: Convert to decimals
\( \dfrac{6}{8} = 0.75 \), \( \dfrac{13}{15} \approx 0.867 \).
Step 2: List all
0.875, 0.75, 0.872, 0.867.
Step 3: Descending order
0.875 > 0.872 > 0.867 > 0.75.
Step 4: Answer
0.875, 0.872, \( \dfrac{13}{15} \), \( \dfrac{6}{8} \).""", r"Turn every fraction into a decimal, then sort.")
S[36] = T(r"""Step 1: Real answer
The national flower of India is the Lotus.
Step 2: Find the code for Lotus
'Lotus' is called 'Sunflower'.
Step 3: Apply the code
So the Lotus will be referred to as Sunflower.
Step 4: Answer
Sunflower.""", r"Find the real answer, then replace it with its code name.")
S[37] = T(r"""Step 1: Range
Years after 1999 and before 2025.
Step 2: Leap years
2000, 2004, 2008, 2012, 2016, 2020, 2024.
Step 3: Check 2000
2000 is divisible by 400, so it is a leap year.
Step 4: Answer
7 leap years.""", r"Count multiples of 4 from 2000 to 2024: (2024 − 2000)/4 + 1 = 7.")
S[38] = T(r"""Step 1: Rule
Value = alphabet position + 2.
Step 2: Positions of INSTITUTIONALIZED
I9 N14 S19 T20 I9 T20 U21 T20 I9 O15 N14 A1 L12 I9 Z26 E5 D4 → sum = 227.
Step 3: Add 2 for each letter
17 letters → \( 227 + 17 \times 2 = 227 + 34 = 261 \).
Step 4: Answer
261.""", r"Sum of positions + 2 × (number of letters).")
S[39] = T(r"""Step 1: Ashok from the right
\( 74 - 25 + 1 = 50 \)th from the right.
Step 2: Ganesh's place
Ganesh is 9 places to the right of Ashok, i.e., closer to the right end.
Step 3: Ganesh from the right
\( 50 - 9 = 41 \).
Step 4: Answer
41st.""", r"Right rank = total − left rank + 1.")
S[40] = T(r"""Step 1: Definition
A straight angle is formed when the two arms are in one straight line.
Step 2: Measure
It measures exactly 180°.
Step 3: Other options
90° is a right angle; 45° and 60° are acute angles.
Step 4: Answer
180°.""", r"Right = 90°, straight = 180°, complete = 360°.")
S[41] = T(r"""Step 1: Daily work
Sowmika \( \dfrac{1}{40} \), Rachana \( \dfrac{1}{60} \); together \( \dfrac{1}{40} + \dfrac{1}{60} = \dfrac{5}{120} = \dfrac{1}{24} \).
Step 2: Sowmika alone for 4 days
\( 4 \times \dfrac{1}{40} = \dfrac{1}{10} \) done; \( \dfrac{9}{10} \) left.
Step 3: Time together
\( \dfrac{9}{10} \div \dfrac{1}{24} = 21.6 \) days.
Step 4: Total
\( 4 + 21.6 = 25.6 \) days.""", r"LCM 120 units: S = 3/day, R = 2/day; 12 done, 108 ÷ 5 = 21.6.")
S[42] = T(r"""Step 1: Total age of 8 people
\( 8 \times 20 = 160 \) years.
Step 2: Total age of 7 people
\( 7 \times 18 = 126 \) years.
Step 3: Age of person who left
\( 160 - 126 = 34 \) years.
Step 4: Answer
34 years.""", r"Old total − new total.")
S[43] = T(r"""Step 1: Ranks
9th from the top and 93rd from the bottom.
Step 2: Formula
Total = top rank + bottom rank − 1.
Step 3: Calculate
\( 9 + 93 - 1 = 101 \).
Step 4: Answer
101.""", r"The player is counted twice, so subtract 1.")
S[44] = T(r"""Step 1: Find the cycle
!>@, >@!, @!> — each term moves the first symbol to the end.
Step 2: Repetition
The three-term block repeats: !>@, >@!, @!>, !>@, >@!, @!>, !>@, >@!, …
Step 3: Next term
After >@! comes @!>.
Step 4: Answer
@!>.""", r"Spot the 3-term cycle and continue it.")
S[45] = T(r"""Step 1: Earning per day
\( \dfrac{9000}{25} = ₹360 \).
Step 2: Target
₹10,800.
Step 3: Days needed
\( \dfrac{10800}{360} = 30 \) days.
Step 4: Answer
30 days.""", r"Unitary method: per day first.")
S[46] = T(r"""Step 1: Mirror position
The mirror XY stands vertically to the right of the text.
Step 2: Effect of a vertical mirror
Left and right swap: the order of the characters reverses and each character is flipped sideways.
Step 3: Apply
5Y6T6UI becomes IU6T6Y5 with every character laterally inverted.
Step 4: Compare options
Option figure 1 is a water image, figure 2 keeps the order, figure 3 is turned upside down; figure 4 is the true mirror image.""", r"Vertical mirror: reverse the order AND flip each character.")
S[47] = T(r"""Step 1: Shape
A parallelogram split into two smaller parallelograms by a middle line.
Step 2: Upper part
Its diagonal makes 2 triangles.
Step 3: Lower part
Its diagonal makes 2 more triangles.
Step 4: Larger triangles
The two diagonals are parallel, so no bigger triangle forms. Total = 4.""", r"One diagonal in a quadrilateral gives 2 triangles.")
S[48] = T(r"""Step 1: Outline
A hexagon is drawn across all four quarters of the square, so the lower-right quarter must hold its lower-right corner: a slant line rising from the bottom-middle to the right side, then a vertical line up the right side.
Step 2: Diagonal lines
The long diagonal runs from the bottom-left corner to the top-right corner, so it passes only through the lower-left and upper-right quarters, not the missing one.
Step 3: Match opposite quarters
The upper-left quarter (opposite the missing one) holds only a hexagon piece; the lower-right quarter likewise holds only the hexagon piece, turned to fit.
Step 4: Answer
Figure 4 (vertical line on the right and slant to the bottom-left corner) completes the pattern.""", r"Continue each line across the gap; a line that never enters the gap cannot appear in it.")
S[49] = T(r"""Step 1: Speaker
Vinod Kumar.
Step 2: 'My only sister'
Vinod's sister.
Step 3: Father of Vinod's sister
The father of Vinod's sister is Vinod's own father.
Step 4: Answer
Father.""", r"Sister's father = my father.")
S[50] = T(r"""Step 1: Check ratios
\( 0.48 \div 0.12 = 4 \), \( 1.92 \div 0.48 = 4 \).
Step 2: Rule
Each term = previous term × 4.
Step 3: Missing term
\( 30.72 \times 4 = 122.88 \).
Step 4: Verify
\( 122.88 \times 4 = 491.52 \) ✓.""", r"Constant ratio 4.")
S[51] = T(r"""Step 1: Formula
Angle \( = \left| 30H - \dfrac{11}{2}M \right| \).
Step 2: Put H = 3, M = 38
\( 30 \times 3 = 90 \); \( \dfrac{11}{2} \times 38 = 209 \).
Step 3: Difference
\( |90 - 209| = 119^\circ \).
Step 4: Smaller angle
119° is less than 180°, so it is the smaller angle.""", r"θ = |30H − 5.5M|.")
S[52] = T(r"""Step 1: Differences
\( 103 - 82 = 21 \), \( 126 - 103 = 23 \).
Step 2: Pattern
Differences are consecutive odd numbers: 21, 23, 25, 27, 29, 31.
Step 3: Missing term
\( 126 + 25 = 151 \).
Step 4: Verify
\( 151 + 27 = 178 \), \( 178 + 29 = 207 \), \( 207 + 31 = 238 \) ✓.""", r"Differences +2 each time.")
S[53] = T(r"""Step 1: Ends
D at position 1 (left end), A at position 6 (right end).
Step 2: R and C
R is immediately left of A → position 5. C is second to the left of R → position 3.
Step 3: S and B
S is immediately left of C → position 2. B takes the only free seat, position 4.
Step 4: Answer
Order: D S C B R A. Third to the right of D = B, which is also immediate right of C.""", r"Fix the end seats first, then use 'immediate' clues.")
S[54] = T(r"""Step 1: Formula
\( M_1 D_1 H_1 = M_2 D_2 H_2 \).
Step 2: Put the values
\( 64 \times 8 \times 12 = 32 \times 15 \times H_2 \).
Step 3: Solve
\( 6144 = 480 \, H_2 \Rightarrow H_2 = 12.8 \).
Step 4: Answer
12.8 hours a day.""", r"Total work (man-hours) stays constant.")
S[55] = T(r"""Step 1: Reduce the angle
\( 450^\circ = 360^\circ + 90^\circ \); a full turn changes nothing.
Step 2: Net rotation
90° anticlockwise.
Step 3: Effect
The top of the figure goes to the left; the circle near the top-left moves to the bottom-left.
Step 4: Answer
Figure 2 shows this 90° anticlockwise turn.""", r"Subtract 360° first; 450° = 90°.")
S[56] = T(r"""Step 1: Toys per day
\( \dfrac{120}{8} = 15 \).
Step 2: Days
15 days.
Step 3: Total
\( 15 \times 15 = 225 \).
Step 4: Answer
225 toys.""", r"Unitary method.")
