S = {}
def T(raw, trick): return dict(raw=raw, trick=trick)
S[39] = T(r"""Step 1: Count the characters available
Digits 0–9 (10) and letters A–F (6): 16 characters.
Step 2: Fill 4 places without repetition
1st place 16 ways, 2nd 15, 3rd 14, 4th 13.
Step 3: Multiply
\( 16 \times 15 \times 14 \times 13 \).
Step 4: Answer
\( 240 \times 182 = 43680 \).""", r"\( {}^{16}P_{4} = 16 \times 15 \times 14 \times 13 = 43680 \).")
S[40] = T(r"""Step 1: Compare codes 1 and 3
'sky is blue' = 642 and 'blue and beautiful' = 417.
Step 2: Common word and digit
Common word 'blue', common digit 4.
Step 3: Check with 'is'
'is' is common to codes 1 and 2 → digit 2, so 'blue' cannot be 2.
Step 4: Answer
'blue' = 4.""", r"Common word ↔ common digit.")
S[41] = T(r"""Step 1: Common start
All words begin with "Ci".
Step 2: Third letter
Cipher (p), Citizen (t), Civic (v), Civil (v): p < t < v.
Step 3: Break the tie
Civic vs Civil: 4th letters i = i, 5th letters c < l → Civic first.
Step 4: Order
Cipher, Citizen, Civic, Civil → second is Citizen.""", r"Compare letter by letter: p < t < v.")
S[42] = T(r"""Step 1: From 6:15 to 10:15
4 hours.
Step 2: From 10:15 to 10:50
35 minutes.
Step 3: Add
4 hours 35 minutes.
Step 4: Answer
The journey takes 4 h 35 min.""", r"10:50 − 6:15 = 4:35.")
S[43] = T(r"""Step 1: Codes from COAT = 6942
C = 6, O = 9, A = 4, T = 2.
Step 2: Codes from JACKET = 146542
J = 1, A = 4, C = 6, K = 5, E = 4, T = 2 → K = 5.
Step 3: Decode 6965
6 → C, 9 → O, 6 → C, 5 → K.
Step 4: Word
COCK.""", r"Letter-to-digit codes are fixed; read 6965 as C-O-C-K.")
S[44] = T(r"""Step 1: Finance share
25% of employees.
Step 2: Total employees
1700.
Step 3: Calculate
\( \dfrac{25}{100} \times 1700 = 425 \).
Step 4: Answer
425 employees.""", r"25% = one-fourth → \( 1700 \div 4 = 425 \).")
S[45] = T(r"""Step 1: Letters of ELEPHANTS
E, L, E, P, H, A, N, T, S — 9 letters.
Step 2: Alphabetical order
A, E, E, H, L, N, P, S, T.
Step 3: Centre position
For 9 letters, the centre is the 5th.
Step 4: Answer
The 5th letter is L.""", r"Middle of 9 = 5th.")
S[46] = T(r"""Step 1: Check WINDOW → DRMWLD
W↔D, I↔R, N↔M, D↔W, O↔L — each letter is replaced by its opposite (A↔Z, B↔Y, …).
Step 2: Confirm with PLANET → KOZMVG
P↔K, L↔O, A↔Z, N↔M, E↔V, T↔G ✓.
Step 3: Apply to SATURN
S↔H, A↔Z, T↔G, U↔F, R↔I, N↔M.
Step 4: Code
HZGFIM.""", r"Opposite letters: position sum = 27.")
S[47] = T(r"""Step 1: Growth in 2016 and 2017
2016: \( \dfrac{12}{120} = 10\% \); 2017: \( \dfrac{13}{132} \approx 9.8\% \).
Step 2: Growth in 2018
\( 145 \to 130 \) is a fall (negative growth).
Step 3: Growth in 2019
\( \dfrac{156 - 130}{130} = \dfrac{26}{130} = 20\% \).
Step 4: Answer
2019 has the highest growth rate.""", r"Compare (increase ÷ previous year).")
S[48] = T(r"""Step 1: Start time
15 minutes before 7:10 PM = 6:55 PM.
Step 2: Reach Meera's house and snacks
6:55 + 25 min = 7:20 PM; snacks till 7:45 PM.
Step 3: Leave for the restaurant
7:45 + 1 h 5 min = 8:50 PM.
Step 4: Reach the restaurant
8:50 + 40 min = 9:30 PM.""", r"Add each interval in order: 6:55 → 7:20 → 7:45 → 8:50 → 9:30.")
S[49] = T(r"""Step 1: Convert the fraction
\( \dfrac{3}{5} = 0.6 \).
Step 2: Write all with three decimals
0.600, 0.620, 0.602, 0.610.
Step 3: Descending order
0.620 > 0.610 > 0.602 > 0.600.
Step 4: Answer
0.62, 0.61, 0.602, \( \dfrac{3}{5} \).""", r"Pad decimals to equal length, then compare.")
S[50] = T(r"""Step 1: Letter positions of THURSDAY
T=20, H=8, U=21, R=18, S=19, D=4, A=1, Y=25.
Step 2: Odd positions → lowercase
U, S, A, Y → u, s, a, y.
Step 3: Even positions → uppercase
T, H, R, D stay capital.
Step 4: Coded word
T H u R s D a y → THuRsDay.""", r"Odd-position letters small, even-position letters capital.")
S[51] = T(r"""Step 1: Phones and Smart devices
Smartphones are smart devices, so Phones are drawn inside Smart devices.
Step 2: Laptops and Smart devices
Laptops are also smart devices, so Laptops are inside Smart devices too.
Step 3: Phones and Laptops
A phone is not a laptop, so these two circles are separate.
Step 4: Diagram
One big circle with two separate small circles inside — figure 2.""", r"Two separate subsets inside one set.")
S[52] = T(r"""Step 1: Normal position of the hour hand at 1:30
Halfway between 1 and 2 → 45° clockwise from 12.
Step 2: Find the rotation of the clock
That hand points South-West (225° from North), so the clock is turned by \( 225^{\circ} - 45^{\circ} = 180^{\circ} \).
Step 3: Minute hand at 4:30
It points at 6 → 180° from 12 on the clock face.
Step 4: Actual direction
\( 180^{\circ} + 180^{\circ} = 360^{\circ} \) → North.""", r"Clock turned upside down (180°): 6 now points North.")
S[53] = T(r"""Step 1: Equilateral and isosceles
An equilateral triangle has all sides equal, so it also has two equal sides — every equilateral triangle is isosceles.
Step 2: Isosceles and triangles
Every isosceles triangle is a triangle.
Step 3: Chain
E ⊂ I ⊂ T.
Step 4: Answer
E is inside I, and I is inside T.""", r"Equilateral ⊂ Isosceles ⊂ Triangle.")
S[54] = T(r"""Step 1: First letters
C, F, I → +3 each → L.
Step 2: Second letters
B, E, H → +3 each → K.
Step 3: Third letters
Z, W, T → −3 each → Q.
Step 4: Next term
LKQ.""", r"+3, +3, −3 pattern in the three positions.")
S[55] = T(r"""Step 1: Total days
7.
Step 2: Days starting with W or S
Wednesday, Saturday, Sunday → 3.
Step 3: Probability
\( \dfrac{3}{7} \).
Step 4: Check
Monday, Tuesday, Thursday, Friday start with other letters → 4 + 3 = 7 ✓.""", r"Count favourable days: W(1) + S(2) = 3.")
S[56] = T(r"""Step 1: Riya's range
After 20 and before 24 → 21, 22 or 23.
Step 2: Sister's range
After 21 and before 23 → only 22.
Step 3: Common date
22 is in both ranges.
Step 4: Answer
22nd March.""", r"Take the overlap of the two ranges.")
S[57] = T(r"""Step 1: Letters
L, M, N, ?, P, Q → consecutive → O.
Step 2: Numbers
22, 24, 26, ?, 30, 32 → +2 each → 28.
Step 3: Missing term
O28.
Step 4: Check
O28 → P30 ✓.""", r"Letters +1, numbers +2.")
S[58] = T(r"""Step 1: Statement I alone
PQ = PR = 5 m tells us the triangle is isosceles, but the base or height is unknown.
Step 2: Statement II alone
PO = 4 m is the height, but the base RQ is unknown.
Step 3: Both together
In right triangle POQ: \( OQ = \sqrt{5^{2} - 4^{2}} = 3 \); similarly \( RO = 3 \), so \( RQ = 6 \).
Step 4: Area
\( \dfrac{1}{2} \times 6 \times 4 = 12 \) m² — both statements together are sufficient.""", r"Isosceles + height → base by Pythagoras (3–4–5).")
S[59] = T(r"""Step 1: Letters of MISINTERPRETATION
M, I×3, S, N×2, T×3, E×2, R×2, P, A, O.
Step 2: Check STATION, PATTERN, INTEREST
All their letters are available in enough number.
Step 3: Check SECTION
It needs C.
Step 4: Answer
There is no C, so SECTION cannot be formed.""", r"Find the missing letter — C.")
S[60] = T(r"""Step 1: Start
Facing North-East.
Step 2: First right turn (90°)
North-East → South-East.
Step 3: Second and third right turns
South-East → South-West → North-West.
Step 4: Answer
He finally faces North-West.""", r"Three right turns = one left turn: NE → NW.")
S[61] = T(r"""Step 1: Letters of RESPONSIBILITY
R, E, S×2, P, O, N, I×3, B, L, T, Y.
Step 2: Check RESPONS, NOBILITY, POSSIBILITY
All letters are available (S×2 and I×3 are enough).
Step 3: Check STABILITY
It needs A.
Step 4: Answer
STABILITY cannot be formed.""", r"No A in RESPONSIBILITY.")
S[62] = T(r"""Step 1: Initial direction
Watching the sunset → facing West.
Step 2: Turn left and walk 1 km
Left of West is South → 1 km South.
Step 3: Turn right, walk 0.5 km; turn right again, walk 1 km
Right of South is West → 0.5 km West; right of West is North → 1 km North.
Step 4: Final position
She is 0.5 km West of the start, facing North.""", r"Sunset → facing West at the start.")
S[63] = T(r"""Step 1: Replace the signs
\( \div \to + \) and \( \times \to \div \): \( 12 + 23 \div 23 + 10 \).
Step 2: Division first
\( 23 \div 23 = 1 \).
Step 3: Add
\( 12 + 1 + 10 \).
Step 4: Answer
23.""", r"Replace signs, then apply BODMAS.")
S[64] = T(r"""Step 1: Letters of VOCABULARY
V, O, C, A×2, B, U, L, R, Y.
Step 2: Check ROCK and BUS
ROCK needs K and BUS needs S — not available.
Step 3: Check VERB
It needs E — not available.
Step 4: Answer
CAR (C, A, R) can be formed.""", r"Reject words with letters missing from the given word.")
S[65] = T(r"""Step 1: Rule from HTS → IVT
H+1 = I, T+2 = V, S+1 = T.
Step 2: Confirm with YRN → ZTO
Y+1 = Z, R+2 = T, N+1 = O ✓.
Step 3: Apply to GXC
G+1 = H, X+2 = Z, C+1 = D.
Step 4: Answer
HZD.""", r"+1, +2, +1.")
S[66] = T(r"""Step 1: Each term
Three consecutive letters in reverse: CBA, GFE, KJI, …
Step 2: First letters
C, G, K, O, S → +4 each.
Step 3: Next first letter
S + 4 = W.
Step 4: Next term
WVU.""", r"Reverse triplets starting at +4 steps.")
S[67] = T(r"""Step 1: First letters
L, O, R, ?, X, A → +3 each → U.
Step 2: Second letters
H, J, L, ?, P, R → +2 each → N.
Step 3: Third letters
D, F, H, ?, L, N → +2 each → J.
Step 4: Missing group
UNJ.""", r"+3, +2, +2 in the three positions.")
S[68] = T(r"""Step 1: Start at B (0, 0)
500 m East → (500, 0).
Step 2: Left (North) 550 m
→ (500, 550).
Step 3: Left (West) 500 m, then right (North) 150 m
→ (0, 550) → (0, 700).
Step 4: Answer
He is 700 m North of B.""", r"East and West cancel; North = 550 + 150 = 700.")
S[69] = T(r"""Step 1: Sales in 2020 and 2021
40000 and 30000.
Step 2: Decrease
\( 40000 - 30000 = 10000 \).
Step 3: Percentage
\( \dfrac{10000}{40000} \times 100 \).
Step 4: Answer
25%.""", r"\( \dfrac{10}{40} = 25\% \).")
S[70] = T(r"""Step 1: Gamers and Athletes
We need letters inside both the triangle and the rectangle.
Step 2: Not Coders
They must be outside the circle.
Step 3: Read the figure
S and T lie inside the triangle and the rectangle but outside the circle (M and K are inside the circle).
Step 4: Answer
S & T.""", r"Inside triangle + inside rectangle − inside circle.")
S[71] = T(r"""Step 1: Distinct letters of TRANSFORMATION
T, R, A, N, S, F, O, M, I.
Step 2: Repetition allowed
Only the letter set matters.
Step 3: Check the options
RATIO, INFORM and STATION use only these letters; FRACTION needs C.
Step 4: Answer
FRACTION cannot be formed.""", r"With repetition allowed, just look for a missing letter — C.")
S[72] = T(r"""Step 1: Total marks
\( 72 + 88 + 65 + 79 + 81 = 385 \).
Step 2: Maximum marks
500.
Step 3: Percentage
\( \dfrac{385}{500} \times 100 \).
Step 4: Answer
77%.""", r"Out of 500: divide by 5 → \( 385 \div 5 = 77 \).")
S[73] = T(r"""Step 1: Option A (A & B & D)
A north of B, B north of D → A is North of D.
Step 2: Option B (D ! B ! A)
D south of B, B south of A → A is North of D.
Step 3: Option C (A & B % D)
A north of B, B west of D → A is North-West of D.
Step 4: Option D (A & B ^ D)
A north of B, B east of D → A is North-East of D ✓.""", r"North + East → North-East.")
S[74] = T(r"""Step 1: Combine I and II
Some pumpkins are beetroots, and all beetroots are garlic → some pumpkins are garlic. Conclusion I follows.
Step 2: Conclusion II
"All garlic are pumpkins" cannot be drawn — does not follow.
Step 3: Combine II and III
All beetroots are garlic, all garlic are turnips → all beetroots are turnips. Conclusion III follows.
Step 4: Answer
Only Conclusions I and III follow.""", r"Some + All → Some; All + All → All.")
S[75] = T(r"""Step 1: Letters and positions
C1, D2, O3, P4, R5, S6, T7, U8.
Step 2: Form a word
The letters make PRODUCTS.
Step 3: Write positions
P4, R5, O3, D2, U8, C1, T7, S6 → 45328176.
Step 4: Answer
Option D.""", r"Test each option quickly — 4,5,3,2,… spells P,R,O,D.")
S[76] = T(r"""Step 1: Letters of IDENTIFICATION
I×4, D, E, N×2, T×2, F, C, A, O.
Step 2: Check ACTION, FACTION, NATION
All letters are available.
Step 3: Check DOUBT
It needs U and B.
Step 4: Answer
DOUBT cannot be formed.""", r"No U or B in IDENTIFICATION.")
S[77] = T(r"""Step 1: Legs of chairs
\( 6 \times 4 = 24 \).
Step 2: Legs of tables
\( 54 - 24 = 30 \).
Step 3: Per table
\( \dfrac{30}{3} \).
Step 4: Answer
10 legs per table.""", r"\( \dfrac{54 - 24}{3} = 10 \).")
S[78] = T(r"""Step 1: Total parts
\( 2 + 3 + 5 = 10 \).
Step 2: Least investment
2 parts.
Step 3: Fraction
\( \dfrac{2}{10} \).
Step 4: Answer
\( \dfrac{2}{10} \) (that is \( \dfrac{1}{5} \)) of the profit.""", r"Smallest share = smallest part ÷ total parts.")
S[79] = T(r"""Step 1: Split the angle
\( 225^{\circ} = 180^{\circ} + 45^{\circ} \) clockwise.
Step 2: After 180°
The tail now points left, the square sits on the right and the "G" triangle comes to the top (upside down).
Step 3: Then 45° clockwise
A tail pointing left turns to point up-left, so the square ends up at the lower right.
Step 4: Match
Figure 1 shows the tail at the upper left and the square at the lower right with the correct markings.""", r"Track the tail: right → (180°) left → (45° cw) up-left.")
S[80] = T(r"""Step 1: List the terms
1st @$, 2nd #&, 3rd @$, 4th #&, 5th @$, 6th #&.
Step 2: Pattern
Odd positions @$, even positions #&.
Step 3: The blank
It is the 7th term — odd.
Step 4: Answer
@$.""", r"Alternating pair: odd positions → @$.")
S[81] = T(r"""Step 1: Ends
E is at the right end (5th) and G is immediately left of E (4th).
Step 2: H
H is 3rd from the right → 3rd from the left too.
Step 3: F, I, H block
I is immediately left of H (2nd) and F is immediately left of I (1st).
Step 4: Answer
Order F I H G E → 2nd from the left is I.""", r"Fix the right end first, then build F-I-H.")
S[82] = T(r"""Step 1: Suraj's position
24th from the left.
Step 2: Abhay's position
Suraj is 4th to the right of Abhay → Abhay is \( 24 - 4 = 20 \)th from the left.
Step 3: From the right
\( 55 - 20 + 1 \).
Step 4: Answer
36th from the right.""", r"Right position = total − left position + 1.")
S[83] = T(r"""Step 1: Interchange + and ×
\( 32 \times 80 + 4 - 7 \).
Step 2: Multiply first
\( 32 \times 80 = 2560 \).
Step 3: Add and subtract
\( 2560 + 4 - 7 \).
Step 4: Answer
2557.""", r"Swap signs, then BODMAS.")
S[84] = T(r"""Step 1: Rule
Total = rank from top + rank from bottom − 1.
Step 2: Put values
\( 9 + 25 - 1 \).
Step 3: Calculate
33.
Step 4: Answer
33 students.""", r"Top + bottom − 1.")
S[85] = T(r"""Step 1: Two-thirds of 60
\( \dfrac{2}{3} \times 60 = 40 \).
Step 2: Equation
\( \dfrac{x}{2} = 40 \).
Step 3: Solve
\( x = 80 \).
Step 4: Check
Half of 80 = 40 ✓.""", r"\( x = 2 \times \dfrac{2}{3} \times 60 = 80 \).")
S[86] = T(r"""Step 1: Study the shading
The black parts of the four small squares together form a large diamond around the centre of the big square.
Step 2: Known squares
Top-left, top-right and bottom-left squares each have their two triangles that face the centre shaded.
Step 3: Missing square
The bottom-right square must have its top and left triangles shaded (the ones facing the centre).
Step 4: Match
Figure 2 has the top and left triangles black.""", r"Complete the symmetric central diamond.")
S[87] = T(r"""Step 1: Distance
To cross a pillar the train covers its own length: 399 m.
Step 2: Speed in m/s
\( \dfrac{399}{57} = 7 \) m/s.
Step 3: Convert
\( 7 \times \dfrac{18}{5} \).
Step 4: Answer
25.2 km/h.""", r"m/s × 3.6 = km/h.")
S[88] = T(r"""Step 1: Formula
Squares in an \( n \times n \) grid \( = 1^{2} + 2^{2} + \dots + n^{2} \).
Step 2: For n = 7
\( 1 + 4 + 9 + 16 + 25 + 36 + 49 \).
Step 3: Use the sum formula
\( \dfrac{n(n+1)(2n+1)}{6} = \dfrac{7 \times 8 \times 15}{6} \).
Step 4: Answer
140 squares.""", r"\( \dfrac{7 \times 8 \times 15}{6} = 140 \).")
S[89] = T(r"""Step 1: Present sum
\( 58 + 20 = 78 \).
Step 2: Each was 4 years younger
Total reduction \( 2 \times 4 = 8 \).
Step 3: Sum 4 years ago
\( 78 - 8 \).
Step 4: Answer
70 years.""", r"Subtract 4 for each person.")
S[90] = dict(raw=r"""-> Tides are the regular rise and fall of sea level.
-> They are caused mainly by the gravitational pull of the Moon on the Earth's oceans.
-> The Sun's gravity also affects tides, but less, because it is much farther away.
-> Spring tides (very high) occur at new moon and full moon; neap tides (low range) at the first and third quarters.
-> Heat, wind and pressure do not cause regular tides.
## Exam Facts
-> Most places get two high tides and two low tides in about 24 hours 50 minutes.
-> The Gulf of Khambhat (Gujarat) has a high tidal range suitable for tidal energy.""", trick=r"Tides → Moon's gravity (Sun adds spring/neap effect).")
S[91] = T(r"""Step 1: Differences
\( 45.5 - 42 = 3.5 \), \( 49 - 45.5 = 3.5 \).
Step 2: Pattern
The series adds 3.5 each time.
Step 3: Missing term
\( 49 + 3.5 = 52.5 \).
Step 4: Check
\( 52.5 + 3.5 = 56 \) ✓.""", r"Constant difference 3.5.")
S[92] = T(r"""Step 1: Mirror position
The mirror XY stands vertically to the right of the word.
Step 2: Rule
A vertical mirror reverses left and right: the order of the letters reverses and each letter is flipped sideways.
Step 3: Apply to FUN
N comes first (as И), then U, then F (flipped).
Step 4: Match
Figure 3 shows this. Figure 1 flips each letter but keeps the order; figure 4 is an upside-down (water) image.""", r"Vertical mirror → reverse the order and flip each letter.")
S[93] = T(r"""Step 1: Ravi's two sons
They are Ravi's children.
Step 2: Their only sister
She is also Ravi's child.
Step 3: Gender
She is a girl.
Step 4: Relation
She is Ravi's daughter.""", r"Sister of my sons = my daughter.")
S[94] = T(r"""Step 1: Together per day
\( \dfrac{1}{20} \).
Step 2: Anu per day
\( \dfrac{1}{40} \).
Step 3: Siri per day
\( \dfrac{1}{20} - \dfrac{1}{40} = \dfrac{1}{40} \).
Step 4: Answer
Siri alone takes 40 days.""", r"\( \dfrac{20 \times 40}{40 - 20} = 40 \).")
