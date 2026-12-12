S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[38] = T(r"""Step 1: Decode the symbols
V = ÷, W = +, T = ×.
Step 2: Rewrite
\( (56 \div 4) + (26 \times 5) \).
Step 3: Brackets
\( 56 \div 4 = 14 \); \( 26 \times 5 = 130 \).
Step 4: Add
\( 14 + 130 = 144 \).""", r"Replace letters first, then BODMAS.")
S[39] = T(r"""Step 1: Letters
E, H, T, R, A.
Step 2: Try a word using all five
E-A-R-T-H uses each letter exactly once.
Step 3: Check the other options
OTHER needs O, HERTZ needs Z, ETHER needs two E's — not possible.
Step 4: Answer
EARTH.""", r"Options with an extra letter drop out at once.")
S[40] = T(r"""Step 1: Weekday sales
\( 1200 + 1500 + 900 = 3600 \).
Step 2: Remaining days
\( 1800 + 2100 + 2400 + 600 = 6900 \).
Step 3: Total
\( 3600 + 6900 = 10500 \).
Step 4: Answer
₹10,500.""", r"Group easy pairs: 1200 + 1800, 1500 + 2100, 900 + 600, 2400.")
S[41] = T(r"""Step 1: Shapes
Triangle = Chess, Circle = Carrom, Rectangle = Tennis.
Step 2: Only Chess
The part of the triangle outside the circle and rectangle = 9.
Step 3: Only Tennis
The part of the rectangle outside the triangle and circle = 12.
Step 4: Total
\( 9 + 12 = 21 \).""", r"'Only' = the region that touches no other shape.")
S[42] = T(r"""Step 1: Unknowns
Three unknowns: x, y, z.
Step 2: Statement I
One equation — not enough for three unknowns.
Step 3: Statements I and II together
Put x = y: \( 5x + z = 16 \) — still one equation in two unknowns, many solutions (e.g. x = 1, z = 11 or x = 2, z = 6).
Step 4: Answer
Both statements together are also not sufficient.""", r"n unknowns need n independent equations.")
S[43] = T(r"""Step 1: North–South
3 km North, then 3 km South → net 0.
Step 2: East–West
4 km East, then 2 km West → net 2 km East.
Step 3: Position
He is on the starting line, 2 km to the East.
Step 4: Answer
2 km East.""", r"Cancel opposite moves.")
S[44] = T(r"""Step 1: Read both bars each year
2019: 120 & 100; 2020: 110 & 140; 2021: 160 & 150.
Step 2: More years
2022: 180 & 170; 2023: 200 & 190; 2024: 175 & 200.
Step 3: Differences
20, 30, 10, 10, 10, 25.
Step 4: Greatest
30 in 2020.""", r"Subtract bar heights year by year.")
S[45] = T(r"""Step 1: First two legs
4 km North; turn right → East, 3 km. Position (3, 4).
Step 2: Third leg
Turn right again → South, 4 km. Position (3, 0).
Step 3: Last leg
Turn left from South → East, 5 km. Position (8, 0).
Step 4: Answer
8 km, East of A.""", r"Right from North = East; right from East = South; left from South = East.")
S[46] = T(r"""Step 1: First letters
A → M → Y → K → W: each +12 (with wrap-around). Next: W + 12 = I.
Step 2: Second letters
E → Q → C → O → A: each +12. Next: A + 12 = M.
Step 3: Third letters
L → X → J → V → H: each +12. Next: H + 12 = T.
Step 4: Answer
IMT.""", r"+12 = −14 around the alphabet.")
S[47] = T(r"""Step 1: O $ P
O is to the South of P.
Step 2: N @ O
N is to the East of O.
Step 3: Place points
P at (0, 0), O at (0, −1), N at (1, −1).
Step 4: N with respect to P
N is East and South of P → South-East. (M # N is not needed.)""", r"Use only the part of the chain that links N to P.")
S[48] = T(r"""Step 1: Find the word
The visible letters L A N … P L A … E P L … N suggest PLANE.
Step 2: Write the full series
PLANE PLANE PLANE PLANE (20 letters).
Step 3: Fill the gaps in order
Blanks at positions 1, 5, 7, 10, 14, 18, 20 → P, E, L, E, N, A, E.
Step 4: Answer
P, E, L, E, N, A, E.""", r"Guess the 5-letter word, write it four times, read the gaps.")
S[49] = T(r"""Step 1: Letters of KINGMAKER
K, I, N, G, M, A, E, R (K twice).
Step 2: MAKING, GAMER, NIKE
All their letters are present → can be formed.
Step 3: KICKER
It needs C, which is not in KINGMAKER.
Step 4: Answer
KICKER.""", r"Look for a letter that is missing (C).")
S[50] = T(r"""Step 1: First moves
500 m South → (0, −500). Left from South = East, 500 m → (500, −500).
Step 2: North
500 m North → (500, 0).
Step 3: Right turns
Right (East) 100 m → (600, 0); right (South) 800 m → (600, −800); right (West) 600 m → (0, −800).
Step 4: Answer
800 m due South of his home.""", r"Track (x, y) after every leg.")
S[51] = T(r"""Step 1: Letters of ACCOMPLISHED
A, C, C, O, M, P, L, I, S, H, E, D.
Step 2: POLISHED, SIMPLE, COMPILE
All letters available in the needed numbers → can be formed.
Step 3: COMPUTE
It needs U and T, which are not in ACCOMPLISHED.
Step 4: Answer
COMPUTE.""", r"Check for missing letters (U, T).")
S[52] = T(r"""Step 1: First leg
5 km North → (0, 5).
Step 2: Turn right
Facing East, 7 km → (7, 5).
Step 3: Turn right again
Facing South, 8 km → (7, −3).
Step 4: Direction
7 km East and 3 km South of start → South-East.""", r"Net East + net South = South-East.")
S[53] = T(r"""Step 1: Study BENEATH → AFMFBSG
B→A (−1), E→F (+1), N→M (−1), A→B (+1), T→S (−1), H→G (−1).
Step 2: Rule
Vowels +1, consonants −1. Check DREAMER → CQFBLFQ ✓.
Step 3: Apply to CAPTURE
C→B, A→B, P→O, T→S, U→V, R→Q, E→F.
Step 4: Answer
CAPTURE : BBOSVQF.""", r"Vowels forward 1, consonants back 1.")
S[54] = T(r"""Step 1: Letters of ENLIGHTENING
E(2), N(3), L, I(2), G(2), H, T.
Step 2: NIGHT, THING, LIGHT
All letters available → can be formed.
Step 3: TENNIS
It needs S, which is not in ENLIGHTENING.
Step 4: Answer
TENNIS.""", r"S is the missing letter.")
S[55] = T(r"""Step 1: Draw
Pets inside Dogs, Dogs inside Cats.
Step 2: Conclusion I — All pets are cats
Pets ⊂ Dogs ⊂ Cats → follows.
Step 3: Conclusion II — All cats are pets
Cats is the outer circle; only some cats need be pets → does not follow.
Step 4: Answer
Only Conclusion I follows.""", r"All A are B, all B are C ⇒ all A are C (not the reverse).")
S[56] = T(r"""Step 1: Letters of ADVENTURE
A, D, V, E, N, T, U, R, E.
Step 2: ADVANTAGE, BREAK
Need G / B / K or extra A — not available.
Step 3: NURSE
Needs S — not available.
Step 4: TURN
T, U, R, N are all present → can be formed.""", r"Spot the letters that are not in the word.")
S[57] = T(r"""Step 1: Total hours each needs
Anvita: \( 8 \times 3 = 24 \) hours; Maya: \( 12 \times 3 = 36 \) hours.
Step 2: Work per hour together
\( \dfrac{1}{24} + \dfrac{1}{36} = \dfrac{3 + 2}{72} = \dfrac{5}{72} \).
Step 3: Hours needed together
\( \dfrac{72}{5} = 14.4 \) hours.
Step 4: Days at 7.2 hours a day
\( \dfrac{14.4}{7.2} = 2 \) days.""", r"Convert days to hours first.")
S[58] = T(r"""Step 1: Definition
Perimeter is the total length of the boundary of a shape.
Step 2: For a polygon
It equals the sum of the lengths of all sides.
Step 3: Other options
Area is the region enclosed; a diagonal joins opposite corners; volume is space occupied.
Step 4: Answer
The sum of the lengths of all sides.""", r"Perimeter = boundary length; area = surface inside.")
S[59] = T(r"""Step 1: O's seat
O is at the right end → seat 4.
Step 2: P's seat
P is third to the left of O → seat 1.
Step 3: M between P and N
M must sit right next to P with N on its other side → M seat 2, N seat 3.
Step 4: Answer
P-M-N-O.""", r"Fix the end first, then count seats.")
S[60] = T(r"""Step 1: Rule
HCF × LCM = product of the two numbers.
Step 2: Formula
\( LCM = \dfrac{1002 \times 1314}{6} \).
Step 3: Simplify
\( 1314 \div 6 = 219 \); \( 1002 \times 219 = 219438 \).
Step 4: Answer
219438.""", r"Divide one number by the HCF first to keep numbers small.")
S[61] = T(r"""Step 1: Find the number
70% of x = 56 → \( x = \dfrac{56 \times 100}{70} = 80 \).
Step 2: Increase by 25%
\( 80 \times 1.25 \).
Step 3: Calculate
\( 80 \times 1.25 = 100 \).
Step 4: Answer
100.""", r"Shortcut: 56 × (125/70) = 100.")
S[62] = T(r"""Step 1: Let present age = x
Age after 60 years = x + 60; age 6 years ago = x − 6.
Step 2: Equation
\( x + 60 = 7(x - 6) \).
Step 3: Solve
\( x + 60 = 7x - 42 \Rightarrow 6x = 102 \Rightarrow x = 17 \).
Step 4: Check
\( 77 = 7 \times 11 \) ✓. Present age 17 years.""", r"Check options: 17 + 60 = 77 = 7 × 11.")
S[63] = T(r"""Step 1: Differences
\( 1.6 - 0.8 = 0.8 \), \( 2.4 - 1.6 = 0.8 \).
Step 2: Rule
Add 0.8 each time (multiples of 0.8).
Step 3: Missing term
\( 3.2 + 0.8 = 4.0 \).
Step 4: Verify
\( 4.0 + 0.8 = 4.8 \) ✓.""", r"0.8 × 5 = 4.0.")
S[64] = T(r"""Step 1: Definition
A prime number has exactly two factors: 1 and itself.
Step 2: Condition
It must be greater than 1.
Step 3: Reject others
2 is prime but even; 9 is odd but not prime; numbers with more than two factors are composite.
Step 4: Answer
A number greater than 1 divisible only by 1 and itself.""", r"Prime = exactly 2 factors.")
S[65] = T(r"""Step 1: Shapes in each row
Every row has one circle, one triangle and one square.
Step 2: Shadings in each row
Every row has one black, one slant-hatched and one horizontally striped figure.
Step 3: Row 1
It has a black circle and a slant-hatched triangle → missing: a square with horizontal stripes.
Step 4: Column check
Column 1 has a black triangle and hatched circle → striped square ✓. Answer: figure 3.""", r"Each shape and each shading appears once per row and column.")
S[66] = T(r"""Step 1: Smallest number
157.
Step 2: First digit
1.
Step 3: Last digit
7.
Step 4: Product
\( 1 \times 7 = 7 \).""", r"Compare hundreds digits first.")
S[67] = T(r"""Step 1: Condition I
% cannot be first → options starting with % drop out.
Step 2: Condition II
& cannot come right after $ → '$ & %' drops out.
Step 3: Check $ % &
% is not first; after $ comes %, not & ✓.
Step 4: Answer
$ % &.""", r"Test each option against both rules.")
S[68] = T(r"""Step 1: Children
Q, R, T are the three children; only one is a son.
Step 2: R's gender
R is the brother of T → R is the son.
Step 3: Q and T
So Q and T are both daughters.
Step 4: T to Q
T is Q's sister.""", r"Only one son → the rest are daughters.")
S[69] = T(r"""Step 1: Reduce the angle
\( 450^\circ = 360^\circ + 90^\circ \) → net 90° clockwise.
Step 2: Effect
The pentagon's top point turns to the right; the left (white) half goes to the top; the right (black) half goes to the bottom.
Step 3: Small symbols
The triangle at the bottom-left moves to the top-left; the dot moves into the lower black part.
Step 4: Answer
Figure 4 shows this 90° clockwise turn.""", r"Subtract full turns; then turn the figure a quarter clockwise.")
S[70] = T(r"""Step 1: Vijay from the left
\( 24 - 15 + 1 = 10 \)th.
Step 2: Vinay's position
5 places to the left of Vijay.
Step 3: Calculate
\( 10 - 5 = 5 \).
Step 4: Answer
5th from the left.""", r"Left rank = total − right rank + 1.")
S[71] = T(r"""Step 1: Water below the word
A water image flips top and bottom.
Step 2: Order of letters
Left and right do not change, so the letters stay in the order P-O-M-E-G-R-A-N-A-T-E.
Step 3: Each letter
Each letter is turned upside down (vertically inverted).
Step 4: Answer
Figure 2.""", r"Water image: same order, upside down.")
S[72] = T(r"""Step 1: Row of four
2, 4, 5, 6 in a row: faces with one face between them are opposite.
Step 2: Pairs from the row
2 is opposite 5; 4 is opposite 6.
Step 3: Remaining pair
1 (above 2) and 3 (below 6) are opposite.
Step 4: Answer
5 is opposite 2.""", r"In a straight row of four, alternate faces are opposite.")
S[73] = T(r"""Step 1: Ranks
150th from the left, 275th from the right.
Step 2: Formula
Total = left + right − 1.
Step 3: Calculate
\( 150 + 275 - 1 = 424 \).
Step 4: Answer
424.""", r"Brian is counted twice.")
S[74] = T(r"""Step 1: Find the cycle
#%&, %&#, &#% — the first symbol moves to the end each time.
Step 2: Repeat
The block of three repeats: #%&, %&#, &#%, #%&, %&#, &#%, …
Step 3: Blank
After &#% comes #%&.
Step 4: Answer
#%&.""", r"3-term cycle.")
S[133] = T(r"""Step 1: Surgeons and doctors
Every surgeon is a doctor → surgeons inside doctors.
Step 2: Doctors and humans
Every doctor is a human → doctors inside humans.
Step 3: Diagram
Three circles, one inside the other.
Step 4: Answer
Large circle (humans) ⊃ doctors ⊃ surgeons.""", r"Subset chain = concentric circles.")
S[134] = T(r"""Step 1: Morning sun
In the morning the Sun is in the East; sunlight on Reena's face → she faces East.
Step 2: 180° clockwise
East → West.
Step 3: 90° anti-clockwise
From West, a quarter-turn to the left → South.
Step 4: Answer
South.""", r"Morning sun on face = facing East.")
S[135] = T(r"""Step 1: Times
Open 10:00 AM (II); sale starts 3:00 PM (III).
Step 2: Sale ends
2 hours before closing at 8 PM → 6:00 PM (IV).
Step 3: Closing
8:00 PM (I).
Step 4: Order
II, III, IV, I.""", r"Convert every event to a clock time.")
S[136] = T(r"""Step 1: First letter
All start with F; second letters: Fa, Fi, Fl, Fo.
Step 2: Order of second letters
a < i < l < o.
Step 3: Arrange
Farmer, Fireman, Flight, Forget.
Step 4: Answer
Option with Farmer, Fireman, Flight, Forget.""", r"Second letters decide: a, i, l, o.")
S[137] = T(r"""Step 1: KXEFA → MAGIC
K→M (+2), X→A (+3), E→G (+2), F→I (+3), A→C (+2).
Step 2: Rule
Alternate +2, +3.
Step 3: Apply to MAGIC
M+2 = O, A+3 = D, G+2 = I, I+3 = L, C+2 = E.
Step 4: Answer
ODILE.""", r"Alternating shifts +2, +3.")
S[138] = T(r"""Step 1: Rule
Vowels → next letter; consonants → previous letter.
Step 2: Code ABACTERIAL
A→B, B→A, A→B, C→B, T→S, E→F, R→Q, I→J, A→B, L→K.
Step 3: Coded word
BABBSFQJBK.
Step 4: Check options
B, S, F appear; C does not appear.""", r"No vowel can become C (A→B), and only D→C, which is absent.")
S[139] = T(r"""Step 1: Only Delhi
\( 600 - 250 = 350 \).
Step 2: Only Mumbai
\( 450 - 250 = 200 \).
Step 3: Ratio
\( 350 : 200 \).
Step 4: Simplify
Divide by 50 → 7 : 4.""", r"Only = total − both.")
S[140] = T(r"""Step 1: C1 and C2
C1: \( 50 + 100 = 150 \); C2: \( 150 + 200 = 350 \).
Step 2: C3 and C4
C3: \( 25 + 100 = 125 \); C4: \( 96 + 100 = 196 \).
Step 3: C5
\( 35 + 50 = 85 \).
Step 4: Highest
C2 with 350.""", r"Add the two columns row by row.")
S[141] = T(r"""Step 1: Same year
1 May is Sunday; 25 May is 24 days later; \( 24 \div 7 \) leaves 3 → Sunday + 3 = Wednesday.
Step 2: Gap to next year's 25 May
365 days (the following year is non-leap, so February has 28 days).
Step 3: Odd days
365 = 52 weeks + 1 day.
Step 4: Answer
Wednesday + 1 = Thursday.""", r"Same date next year = +1 day (+2 if Feb 29 falls in between).")
S[142] = T(r"""Step 1: Type
Order does not matter → combination \( ^{9}C_{3} \).
Step 2: Formula
\( ^{9}C_{3} = \dfrac{9 \times 8 \times 7}{3 \times 2 \times 1} \).
Step 3: Calculate
\( \dfrac{504}{6} = 84 \).
Step 4: Answer
84 ways.""", r"Selection = combination.")
S[143] = T(r"""Step 1: First letters
Q, O, M, K, ?, G, E → −2 each → I.
Step 2: Numbers
1, 4, 9, 16, ?, 36, 49 → squares → 25.
Step 3: Last letters
A, C, F, H, ?, M, P → +2, +3, +2, +3, +2, +3 → H + 3 = K.
Step 4: Answer
I25K.""", r"Split each term into three parts.")
S[144] = T(r"""Step 1: Roses and flowers
Every rose is a flower → roses inside flowers.
Step 2: Flowers and plants
Flowers belong to the plant world → flowers inside plants.
Step 3: Diagram
Three circles, one inside another.
Step 4: Answer
Figure 1 (concentric circles).""", r"Rose ⊂ Flower ⊂ Plant.")
S[145] = T(r"""Step 1: Convert
\( \dfrac{1}{3} = 0.333\ldots \).
Step 2: List
0.34, 0.333, 0.33, 0.303.
Step 3: Ascending order
0.303 < 0.33 < 0.333 < 0.34.
Step 4: Answer
0.303, 0.33, \( \dfrac{1}{3} \), 0.34.""", r"Write all to three decimals.")
S[146] = T(r"""Step 1: Rule
Reverse value = 27 − position.
Step 2: Letter values
A = 26, R = 9, I = 18, S = 8, E = 22, S = 8.
Step 3: Add
\( 26 + 9 + 18 + 8 + 22 + 8 = 91 \).
Step 4: Answer
91.""", r"Reverse value = 27 − normal position.")
S[147] = T(r"""Step 1: Total ways
\( ^{9}C_{3} = 84 \).
Step 2: No woman (all men)
\( ^{5}C_{3} = 10 \).
Step 3: At least one woman
\( 1 - \dfrac{10}{84} = \dfrac{74}{84} \).
Step 4: Simplify
\( \dfrac{37}{42} \).""", r"At least one = 1 − none.")
S[148] = T(r"""Step 1: At 12:30
The minute hand points at 6 and that direction is South.
Step 2: Clock orientation
So 6 is South and 12 is North — the clock is in the normal position.
Step 3: At 6:00 PM
The hour hand points at 6.
Step 4: Answer
South.""", r"Find which direction '6' faces.")
S[149] = T(r"""Step 1: Check PIZZA
\( 16 + 9 + 26 + 26 + 1 = 78 \) ✓ — sum of positions.
Step 2: Check BURGER
\( 2 + 21 + 18 + 7 + 5 + 18 = 71 \) ✓.
Step 3: DRINK
\( 4 + 18 + 9 + 14 + 11 \).
Step 4: Answer
56.""", r"Code = sum of alphabet positions.")
S[150] = T(r"""Step 1: Letters
R, U, T, H, E, N, I, U, M (9 letters, U twice).
Step 2: Arrange
E, H, I, M, N, R, T, U, U.
Step 3: Middle letter
5th letter = N.
Step 4: Second to the right
7th letter = T.""", r"Middle of 9 = 5th.")
