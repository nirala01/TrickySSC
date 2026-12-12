S = {}
S[1] = dict(raw=r"""Step 1: Starting direction
You face West at the start.
Step 2: Break the turn
270° clockwise = 90° + 90° + 90° (three right turns).
Step 3: Turn one by one
West → North → East → South.
Step 4: Final direction
You now face South.""", trick=r"270° clockwise = 90° anticlockwise: West → South.")
S[2] = dict(raw=r"""Step 1: First move
15 m East from the start O.
Step 2: Turn left (North)
Facing East, a left turn means North; he walks 10 m.
Step 3: Turn left again (West)
Facing North, a left turn means West; he walks 15 m.
Step 4: Distance from start
The 15 m East and 15 m West cancel, so he is 10 m North of O — distance = 10 m.""", trick=r"Equal east and west walks cancel; only the 10 m north remains.")
S[3] = dict(raw=r"""Step 1: Passed from S and P
\( (16\% + 18\%) \times 5700 = 34\% \times 5700 = 1938 \).
Step 2: Enrolled from T and R
\( (8\% + 10\%) \times 8550 = 18\% \times 8550 = 1539 \).
Step 3: Find the difference
\( 1938 - 1539 \).
Step 4: Result
Difference = 399.""", trick=r"Add the percentages first: 34% of 5700 = 1938, 18% of 8550 = 1539.")
S[4] = dict(raw=r"""Step 1: Statement 1
Tray plays table tennis.
Step 2: Statement 2
Table tennis is a difficult game.
Step 3: Link the two
Tray plays table tennis, and table tennis is difficult, so Tray plays a difficult game.
Step 4: Judge the conclusion
It follows directly from both statements, so it is definitely true.""", trick=r"A is B, B is C ⇒ A is C: the conclusion is a direct chain.")
S[5] = dict(raw=r"""Step 1: Look at the dimensions
Triangle, circle and square are flat (2D) figures.
Step 2: Check the sphere
A sphere is a solid (3D) figure with volume.
Step 3: Compare
Three options are plane figures; one is a solid.
Step 4: Odd one
Sphere is different from the rest.""", trick=r"2D vs 3D: sphere is the only solid.")
S[6] = dict(raw=r"""Step 1: Decode the rule
S=19, C=3, R=18, A=1, B=2, B=2, L=12, E=5 → 19 3 18 1 2 2 12 5 = 19318122125.
Step 2: Each letter becomes its alphabet position
Write the positions side by side.
Step 3: Apply to STUNNED
S=19, T=20, U=21, N=14, N=14, E=5, D=4.
Step 4: Join
192021141454.""", trick=r"Position values written together: STUNNED → 19|20|21|14|14|5|4.")
S[7] = dict(raw=r"""Step 1: Mother of my sister
Nirmala's sister's mother is Nirmala's own mother.
Step 2: Only son of that mother
He is Nirmala's brother.
Step 3: The woman
She is the daughter of Nirmala's brother, i.e. Nirmala's niece.
Step 4: Nirmala's relation
Father's sister of the woman = Paternal Aunt (bua).""", trick=r"Sister's mother = own mother; her only son = brother; brother's daughter calls you 'bua'.")
S[8] = dict(raw=r"""Step 1: First pair
P → Q.
Step 2: Find the gap
P(16) → Q(17): +1.
Step 3: Apply to T
T(20) + 1 = 21.
Step 4: Letter
21 = U.""", trick=r"Next letter in the alphabet: T → U.")
S[9] = dict(raw=r"""Step 1: Relation in the first pair
Curtains are made of fabric (material).
Step 2: Apply to blinds
Blinds are made of horizontal or vertical slats.
Step 3: Check other options
Lifters and cords only operate blinds; covers are not their material.
Step 4: Answer
Blinds : Slats.""", trick=r"Object : material it is made of.")
S[10] = dict(raw=r"""Step 1: Relation in the first pair
Soap is used to bring cleanliness — its effect is 'clean'.
Step 2: Effect of perfume
Perfume is used to give a fresh, pleasant feeling.
Step 3: Check the options
'Neat' and 'Smart' are not effects of perfume; 'Smell' is what perfume has, not the state it brings.
Step 4: Answer
Perfume : Freshness (the effect it produces). Note: some books accept 'Smell'; the official-paper solution takes Freshness.""", trick=r"Product : the state it brings — soap → clean, perfume → freshness.")
S[11] = dict(raw=r"""Step 1: Starting direction
South-West.
Step 2: 180° turn
A 180° turn (left or right) always gives the opposite direction.
Step 3: Opposite of South-West
North-East.
Step 4: Answer
You now face North-East.""", trick=r"180° = opposite direction: SW ↔ NE.")
S[12] = dict(raw=r"""Step 1: Write the data
Outdoor O = 75, I∩O = 30, V∩O = 18, all three = 8.
Step 2: Formula for 'only O'
Only O = O − (I∩O) − (V∩O) + (all three).
Step 3: Substitute
\( 75 - 30 - 18 + 8 \).
Step 4: Result
Only outdoor = 35.""", trick=r"Only one set = set − both overlaps + triple overlap.")
S[13] = dict(raw=r"""Step 1: Identify the terms
25 = 5², 36 = 6², 49 = 7².
Step 2: Continue the squares
A = 8² = 64, 81 = 9², B = 10² = 100, 121 = 11².
Step 3: Add
B + A = 100 + 64.
Step 4: Result
164.""", trick=r"Consecutive squares 5² to 11²: missing 64 and 100.")
S[14] = dict(raw=r"""Step 1: Solve the bracket (1 > 2)
Use \( p > q = p^2 + q^3 \): \( 1^2 + 2^3 = 1 + 8 = 9 \).
Step 2: Next operation
Now 9 < 3 using \( p < q = p^3 - q^2 \).
Step 3: Substitute
\( 9^3 - 3^2 = 729 - 9 \).
Step 4: Result
720.""", trick=r"Bracket first: 9; then \( 9^3 - 3^2 = 720 \).")
S[15] = dict(raw=r"""Step 1: Mark letters
Letters: R, K, B, E, A, L, I, S, V, C, N, H, D.
Step 2: Check neighbours of each letter
B (#, 2), E (*, ?), A (?, 8), L (8, $), I ($, 4), C (!, 6), N (6, @), H (@, 1).
Step 3: Both neighbours symbols
Only E has a symbol on both sides: * E ?.
Step 4: Count
1 such letter.""", trick=r"Scan only the letters and look left and right: '* E ?' is the only match.")
S[16] = dict(raw=r"""Step 1: First letters
A, C, E → next G (+2).
Step 2: Second letters
Z, Y, X → next W (−1).
Step 3: Numbers
3, 6, 9 → next 12 (+3).
Step 4: Last letters and answer
B, D, F → next H (+2). The term is GW12H.""", trick=r"Split into 4 parts: +2, −1, +3, +2 → GW12H.")
S[17] = dict(raw=r"""Step 1: Split into two series
Odd places: 1, 9, 25, ?; even places: 1, 27, 125, 343.
Step 2: Even places
1³, 3³, 5³, 7³ — cubes of odd numbers.
Step 3: Odd places
1², 3², 5², ? — squares of odd numbers.
Step 4: Missing term
7² = 49.""", trick=r"Alternate odd squares and odd cubes: 1², 1³, 3², 3³, 5², 5³, 7², 7³.")
S[18] = dict(raw=r"""Step 1: Rule
Each next letter must come at or after the previous one in A–Z.
Step 2: Check Collops and Envelops
C-O-L: O comes after L, so not in order; E-N-V-E: E after V breaks it.
Step 3: Check Adrops
A-D-R-O: O comes before R, so not in order.
Step 4: Check Bloops
B < L < O = O < P < S — in order.""", trick=r"Read the letters left to right; the first fall in the alphabet rejects the word.")
S[19] = dict(raw=r"""Step 1: Backward people
All numbers inside the square: 11, 3, 17, 5.
Step 2: Remove the educated
11 and 3 also lie inside the triangle, so they are educated.
Step 3: Backward but not educated
17 and 5 lie in the square, outside the triangle.
Step 4: Add
17 + 5 = 22.""", trick=r"Inside the square, outside the triangle: 17 + 5 = 22.")
S[20] = dict(raw=r"""Step 1: Make the decimal places equal
0.05, 0.50, 0.25, 1.25.
Step 2: Remove the decimal
5, 50, 25, 125.
Step 3: HCF of the integers
HCF(5, 50, 25, 125) = 5.
Step 4: Put the decimal back
5 → 0.05.""", trick=r"HCF of decimals = HCF of numerators with the same decimal places: 0.05.")
S[21] = dict(raw=r"""Step 1: Rule
Number = LCM of divisors + common remainder.
Step 2: Prime factors
4 = 2², 6 = 2×3, 7, 8 = 2³, 9 = 3².
Step 3: LCM
\( 2^3 \times 3^2 \times 7 = 504 \).
Step 4: Add remainder
504 + 3 = 507.""", trick=r"LCM(4, 6, 7, 8, 9) = 504; +3 = 507.")
S[22] = dict(raw=r"""Step 1: Let CP of one table = ₹1
CP of 30 = ₹30 = SP of 40.
Step 2: SP of one table
\( \dfrac{30}{40} = ₹0.75 \).
Step 3: Loss on one table
1 − 0.75 = 0.25.
Step 4: Loss percent
\( \dfrac{0.25}{1} \times 100 = 25\% \).""", trick=r"Loss % = \( \dfrac{40 - 30}{40} \times 100 = 25\% \).")
S[23] = dict(raw=r"""Step 1: Take a convenient number
Buy 20 oranges at 4 for ₹10 = ₹50 and 20 at 5 for ₹10 = ₹40.
Step 2: Total CP
40 oranges cost ₹90.
Step 3: SP of 40 oranges
At 9 for ₹20: \( \dfrac{20}{9} \times 40 = \dfrac{800}{9} = ₹88.89 \).
Step 4: Loss percent
\( \dfrac{90 - 800/9}{90} \times 100 = \dfrac{10/9}{90} \times 100 = \dfrac{100}{81}\% = 1\tfrac{19}{81}\% \) loss.""", trick=r"Average CP per orange = ₹2.25, SP = ₹2.22…: loss = \( \dfrac{100}{81}\% \).")
S[24] = dict(raw=r"""Step 1: Alligation setup
Cheaper ₹11, dearer ₹21, mean ₹17.
Step 2: Cheaper part
Dearer − mean = 21 − 17 = 4.
Step 3: Dearer part
Mean − cheaper = 17 − 11 = 6.
Step 4: Ratio
4 : 6 = 2 : 3.""", trick=r"(21 − 17) : (17 − 11) = 4 : 6 = 2 : 3.")
S[25] = dict(raw=r"""Step 1: Doubled amount
Interest must equal the principal, i.e. 100% of P.
Step 2: SI formula
SI = \( \dfrac{P \times R \times T}{100} \).
Step 3: Substitute
\( 100 = 12.5 \times T \).
Step 4: Time
T = 8 years.""", trick=r"Time to double at SI = \( \dfrac{100}{R} = \dfrac{100}{12.5} = 8 \) years.")
S[26] = dict(raw=r"""Step 1: Work done so far
200 workers in 50 days do \( \dfrac{1}{4} \) of the work.
Step 2: Total work in man-days
\( 200 \times 50 \times 4 = 40000 \) man-days.
Step 3: Remaining work and time
\( \dfrac{3}{4} \times 40000 = 30000 \) man-days in 150 − 50 = 100 days → 300 workers needed.
Step 4: Additional workers
300 − 200 = 100.""", trick=r"\( \dfrac{M_1 D_1}{W_1} = \dfrac{M_2 D_2}{W_2} \): \( \dfrac{200 \times 50}{1/4} = \dfrac{M \times 100}{3/4} \) ⇒ M = 300.")
S[27] = dict(raw=r"""Step 1: Equal work
\( (12m + 18w) \times 10 = (9m + 18w) \times 12 \).
Step 2: Simplify
120m + 180w = 108m + 216w ⇒ 12m = 36w ⇒ 1 man = 3 women.
Step 3: Total work in woman-days
\( (36 + 18) \times 10 = 540 \).
Step 4: 2 men + 3 women
= 6 + 3 = 9 women ⇒ \( \dfrac{540}{9} = 60 \) days.""", trick=r"Convert all to women: 1 m = 3 w; work = 540 w-days; 9 w → 60 days.")
S[28] = dict(raw=r"""Step 1: Relative speed (same direction)
59 − 32 = 27 km/h.
Step 2: Convert to m/s
\( 27 \times \dfrac{5}{18} = 7.5 \) m/s.
Step 3: Distance covered
Passing a man, the faster train covers only its own length.
Step 4: Length
\( 7.5 \times 16 = 120 \) m.""", trick=r"Length = relative speed × time = 7.5 × 16 = 120 m.")
S[29] = dict(raw=r"""Step 1: Distance to cross the tunnel
67 + 33 = 100 m.
Step 2: Speed
\( \dfrac{100}{10} = 10 \) m/s.
Step 3: Crossing a man
Only the train's own length (67 m) is covered; the platform length does not matter.
Step 4: Time
\( \dfrac{67}{10} = 6.7 \) s.""", trick=r"Man on a platform = a point: time = 67 ÷ 10 = 6.7 s.")
S[30] = dict(raw=r"""Step 1: Set up
Incomes 2x and x; expenses 5y and 3y.
Step 2: Savings ratio
\( \dfrac{2x - 5y}{x - 3y} = \dfrac{4}{1} \) ⇒ 2x − 5y = 4x − 12y ⇒ 2x = 7y.
Step 3: Use total savings
Savings = 4k + k = 10000 ⇒ k = 2000, so x − 3y = 2000. With x = 3.5y: 0.5y = 2000 ⇒ y = 4000, x = 14000.
Step 4: Incomes
Nikhil = ₹28,000, Reetu = ₹14,000.""", trick=r"Check options: 28000 − 5×4000 = 8000 and 14000 − 3×4000 = 2000 → 4 : 1 and total 10000 ✓.")
S[31] = dict(raw=r"""Step 1: Let maximum marks = M
Pass marks = 20% of M + 5 = 30% of M − 20.
Step 2: Solve
10% of M = 25 ⇒ M = 250.
Step 3: Pass marks
20% of 250 + 5 = 50 + 5 = 55.
Step 4: Pass percent
\( \dfrac{55}{250} \times 100 = 22\% \).""", trick=r"Gap of 10% = 5 + 20 = 25 marks ⇒ M = 250.")
S[32] = dict(raw=r"""Step 1: Find the principal
SI for 2 years at 5% = 10% of P = 1600 ⇒ P = 16000.
Step 2: CI factor for 3 years
\( (1.05)^3 = 1.157625 \).
Step 3: Amount
\( 16000 \times 1.157625 = 18522 \).
Step 4: Compound interest
18522 − 16000 = ₹2,522.""", trick=r"CI% for 3 years at 5% = 15.7625%; 15.7625% of 16000 = 2522.")
S[33] = dict(raw=r"""Step 1: Period
12-02-2022 to 11-02-2023, counting both dates, is one full year (365 days).
Step 2: SI formula
SI = \( \dfrac{P \times R \times T}{100} \).
Step 3: Substitute
\( \dfrac{73000 \times 15 \times 1}{100} \).
Step 4: Result
₹10,950.""", trick=r"One year at 15%: 15% of 73000 = 10950.")
S[34] = dict(raw=r"""Step 1: Marked price
₹475.
Step 2: Discount rate
15%.
Step 3: Discount
\( 475 \times \dfrac{15}{100} \).
Step 4: Result
₹71.25.""", trick=r"10% = 47.5, 5% = 23.75 → 71.25.")
S[35] = dict(raw=r"""Step 1: After 10% discount
Price = 0.9 × MP.
Step 2: Add 8% sales tax
Price paid = 0.9 × 1.08 × MP = 0.972 MP.
Step 3: Equate
0.972 MP = 34020.
Step 4: Marked price
MP = \( \dfrac{34020}{0.972} = ₹35,000 \).""", trick=r"Check: 35000 × 0.9 = 31500; + 8% = 34020 ✓.")
S[36] = dict(raw=r"""Step 1: Given
\( \dfrac{x + \frac{1}{x}}{2} = m \) ⇒ \( x + \dfrac{1}{x} = 2m \).
Step 2: Square both sides
\( x^2 + \dfrac{1}{x^2} + 2 = 4m^2 \).
Step 3: Simplify
\( x^2 + \dfrac{1}{x^2} = 4m^2 - 2 \).
Step 4: Required average
\( \dfrac{4m^2 - 2}{2} = 2m^2 - 1 \).""", trick=r"Take x = 1: m = 1 and the average = 1; only \( 2m^2 - 1 \) gives 1.")
S[37] = dict(raw=r"""Step 1: 9 consecutive even numbers
They are a, a+2, …, a+16.
Step 2: First and last
First = a, last = a + 16.
Step 3: Difference
(a + 16) − a.
Step 4: Result
16 (the average 132 is not even needed).""", trick=r"Difference = 2 × (n − 1) = 2 × 8 = 16.")
S[38] = dict(raw=r"""Step 1: Original price P
At P he gets \( \dfrac{1200}{P} \) kg.
Step 2: New price
1.25P ⇒ \( \dfrac{1200}{1.25P} = \dfrac{960}{P} \) kg.
Step 3: Difference is 6 kg
\( \dfrac{1200 - 960}{P} = 6 \) ⇒ \( \dfrac{240}{P} = 6 \).
Step 4: Original price
P = ₹40 per kg.""", trick=r"25% rise ⇒ 20% less rice: 20% of the quantity = 6 kg ⇒ 30 kg ⇒ price = 1200 ÷ 30 = ₹40.")
S[39] = dict(raw=r"""Step 1: Rule for plane sections
The cross-section of a solid has as many sides as faces the plane cuts.
Step 2: Faces cut
The plane meets 6 faces of the icosahedron.
Step 3: One side per face
Each cut face gives one straight edge of the section.
Step 4: Shape
6 sides ⇒ hexagon.""", trick=r"Number of faces cut = number of sides of the section: 6 → hexagon.")
S[40] = dict(raw=r"""Step 1: Differences
7 − 4 = 3, 13 − 7 = 6, 21 − 13 = 8, 34 − 21 = 13.
Step 2: Expected pattern
Differences should be 3, 6, 9, 12 (multiples of 3).
Step 3: Correct terms
4, 7, 13, 22, 34.
Step 4: Wrong number
21 should be 22.""", trick=r"Differences ×3: 3, 6, 9, 12 — 21 breaks it.")
S[41] = dict(raw=r"""Step 1: Bottom layer
A full 3 × 3 base = 9 cubes.
Step 2: Second layer
Also a full 3 × 3 = 9 cubes.
Step 3: Third layer
3 × 3 without the 4 corners = 5 cubes.
Step 4: Top layer and total
1 cube on top; 9 + 9 + 5 + 1 = 24 cubes.""", trick=r"Count layer by layer from the bottom, including the hidden cubes that support the upper ones.")
S[42] = dict(raw=r"""Step 1: Let the numbers be
x − 2, x, x + 2.
Step 2: Sum
3x = 78.
Step 3: Middle number
x = 26.
Step 4: Second largest
The numbers are 24, 26, 28; the second largest is 26.""", trick=r"Middle of 3 consecutive numbers = sum ÷ 3 = 26.")
S[43] = dict(raw=r"""Step 1: Check KL
K(11), L(12) — consecutive.
Step 2: Check QR and FG
Q(17), R(18) and F(6), G(7) — consecutive.
Step 3: Check AZ
A(1), Z(26) — first and last letters, not consecutive.
Step 4: Odd one
AZ.""", trick=r"Three pairs are neighbours in the alphabet; AZ is opposite-letter pair.")
S[44] = dict(raw=r"""Step 1: Mirror position
The mirror XY is vertical, on the right side.
Step 2: Effect of a vertical mirror
Left and right swap; top and bottom stay the same.
Step 3: Apply
The upper triangle stays on top with the dot moving to its left; the lower triangle moves from the left to the right.
Step 4: Match
Option (B) shows exactly this.""", trick=r"Vertical mirror: flip only left ↔ right.")
S[45] = dict(raw=r"""Step 1: Outer part
Between the outer diamond and the square there are 4 triangles.
Step 2: Corners inside the square
The inner diamond cuts off 4 corner triangles of the square.
Step 3: Inside the inner diamond
The cross lines make 4 small triangles, and pairs of them make 4 half-diamond triangles.
Step 4: Total
4 + 4 + 4 + 4 = 16.""", trick=r"Count region by region: outer 4, corners 4, small 4, halves 4.")
S[46] = dict(raw=r"""Step 1: Decode 'only daughter of my mother'
For a woman, her mother's only daughter is herself.
Step 2: Read the statement
'His mother is the only daughter of my mother' ⇒ his mother is the speaker.
Step 3: Who is 'his'?
Aneesh.
Step 4: Relation
The woman is Aneesh's mother.""", trick=r"A woman's mother's only daughter = the woman herself.")
S[47] = dict(raw=r"""Step 1: Conditions
Apple next to Banana, Apple not next to Date, Cherry next to Date.
Step 2: Check (A) and (B)
In both, Apple sits beside Date — rejected.
Step 3: Check (D)
Apple (4) is beside Date (3) — rejected.
Step 4: Check (C)
1-Apple, 2-Banana, 3-Date, 4-Cherry: Apple beside Banana only, Cherry beside Date ✓.""", trick=r"Use the 'not next to' condition first to reject options quickly.")
S[48] = dict(raw=r"""Step 1: Study the pieces
All four pieces are right isosceles triangles with a small square marked at the right-angle corner.
Step 2: Join the pieces
Put the four right angles together at the centre; the hypotenuses form the outer square.
Step 3: Lines that appear
The joins form the two diagonals; the small squares' edges join into a diamond through the side mid-points.
Step 4: Match
This is figure (D): a square with both diagonals and an inner diamond.""", trick=r"Four right triangles meeting at the centre always give the X diagonals.")
S[49] = dict(raw=r"""Step 1: Check (A), (B), (D)
16, 25 = 4², 5²; 49, 81 = 7², 9²; 4, 9 = 2², 3² — perfect squares.
Step 2: Check (C)
8 = 2³, 27 = 3³ — perfect cubes.
Step 3: Compare
Three pairs are squares, one pair is cubes.
Step 4: Odd pair
8, 27.""", trick=r"Squares vs cubes: 8 and 27 are cubes.")
S[50] = dict(raw=r"""Step 1: Women and parents
Some women are parents and some are not; some parents are men — so the two circles overlap.
Step 2: Mothers
Every mother is a woman and also a parent.
Step 3: Where mothers lie
Mothers are exactly the common part of the two circles.
Step 4: Diagram
Two overlapping circles (option C) show this relation.""", trick=r"Mother = woman ∩ parent — the overlap itself.")
S[51] = dict(raw=r"""Step 1: First pair
A glove is worn on the hand.
Step 2: Same relation
A sock is worn on the …
Step 3: Answer
Foot.
Step 4: Reject others
Shoe is also worn on the foot, so it is not the body part.""", trick=r"Covering : body part it covers.")
S[52] = dict(raw=r"""Step 1: First pair
An astronaut travels in space in a spacecraft.
Step 2: Diver's medium
A diver works under water.
Step 3: Vehicle under water
A submarine moves under water.
Step 4: Answer
Diver : Submarine.""", trick=r"Person : vehicle of the same medium (space ↔ underwater).")
S[53] = dict(raw=r"""Step 1: Plane perpendicular to the axis
Gives a circle.
Step 2: Plane parallel to the axis
Gives a rectangle.
Step 3: Plane inclined (between 0° and 90°)
It cuts all generating lines, giving a closed oval curve.
Step 4: Shape
An ellipse.""", trick=r"Tilted cut of a cylinder = ellipse.")
S[54] = dict(raw=r"""Step 1: Compare CAT and DBU
C→D, A→B, T→U.
Step 2: Rule
Each letter +1.
Step 3: Apply to DOG
D→E, O→P, G→H.
Step 4: Code
EPH.""", trick=r"Next letter for every letter.")
S[55] = dict(raw=r"""Step 1: Values
A=0, B=1, C=2, D=3, E=4.
Step 2: B + E
1 + 4 = 5.
Step 3: D + A
3 + 0 = 3.
Step 4: Result
5 − 3 = 2.""", trick=r"Replace letters by digits and compute: 5 − 3 = 2.")
S[56] = dict(raw=r"""Step 1: Ratios
6 = 3×2, 18 = 6×3, 72 = 18×4, 360 = 72×5.
Step 2: Pattern
Multiply by 2, 3, 4, 5, …
Step 3: Next multiplier
6.
Step 4: Next term
360 × 6 = 2160.""", trick=r"×2, ×3, ×4, ×5, ×6.")
S[57] = dict(raw=r"""Step 1: Couples
C is married to A; the other couple must include D (father of E).
Step 2: D's wife
F is E's grandmother, so she is not D's wife; B is not male, so B is D's wife.
Step 3: B's relation
D's wife is E's mother.
Step 4: Answer
B is E's mother.""", trick=r"Father's wife (not the grandmother) = mother.")
