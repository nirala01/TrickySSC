S = {}
S[1] = dict(raw=r"""Step 1: Check the given equation
\( 14 \times 8 \div 12 + 64 - 2 = 112 \div 12 + 62 \approx 71.33 \neq 108 \).
Step 2: Try swapping 2 and 12
The equation becomes \( 14 \times 8 \div 2 + 64 - 12 \).
Step 3: Simplify (BODMAS)
\( 112 \div 2 = 56 \); \( 56 + 64 - 12 = 108 \) ✓.
Step 4: Conclusion
Swapping 2 and 12 balances the equation.""", trick=r"Look for a swap that turns \( \div 12 \) into an easy division: \( 112 \div 2 = 56 \).")
S[2] = dict(raw=r"""Step 1: Find the differences
\( 452 - 326 = 126 \), \( 678 - 452 = 226 \), \( 1004 - 678 = 326 \).
Step 2: Pattern
The differences rise by 100 each time: 126, 226, 326, 426, …
Step 3: Missing term
\( 1004 + 426 = 1430 \).
Step 4: Check
\( 1430 + 526 = 1956 \), \( 1956 + 626 = 2582 \) ✓.""", trick=r"Differences 126, 226, 326, … → next 426.")
S[3] = dict(raw=r"""-> Convection is heat transfer by the actual movement of a fluid (liquid or gas).
-> Warm fluid becomes lighter and rises, while cooler fluid sinks, setting up convection currents.
-> Sea breeze, land breeze and boiling water are everyday examples.
-> Conduction passes heat through direct contact in solids, and radiation needs no medium at all.
-> Reflection is the bouncing back of light or sound, not a mode of heat transfer through fluids.
## Exam Facts
-> Heat from the Sun reaches the Earth by radiation through empty space.
-> Metals are good conductors of heat; air and wood are poor conductors.""", trick=r"Fluids moving → convection; contact → conduction; no medium → radiation.")
S[4] = dict(raw=r"""Step 1: Bhanu's position from the left
\( 85 - 18 + 1 = 68 \)th.
Step 2: Positions of the two
Anusha is 30th and Bhanu is 68th from the left.
Step 3: People between them
\( 68 - 30 - 1 \).
Step 4: Answer
37 people.""", trick=r"Between \( = \) difference of positions \( - 1 = 68 - 30 - 1 = 37 \).")
S[5] = dict(raw=r"""Step 1: Formula
Angle \( = \left| 30H - \dfrac{11}{2}M \right| \).
Step 2: Put \( H = 5, M = 24 \)
\( 30 \times 5 = 150 \) and \( \dfrac{11}{2} \times 24 = 132 \).
Step 3: Difference
\( |150 - 132| = 18^{\circ} \).
Step 4: Smaller angle
\( 18^{\circ} \) is less than \( 180^{\circ} \), so it is the smaller angle.""", trick=r"\( \left| 30H - 5.5M \right| = |150 - 132| = 18^{\circ} \).")
S[6] = dict(raw=r"""Step 1: List the known terms
1st )*, 2nd &%, 3rd )*, 4th &%, 5th )*.
Step 2: Pattern
Odd positions carry )* and even positions carry &%.
Step 3: The blank
It is the 6th term — an even position.
Step 4: Answer
The 6th term is &% (and the 7th, )*, continues the pattern ✓).""", trick=r"Alternating pair: even positions → &%.")
S[7] = dict(raw=r"""Step 1: Fix the ends
U at the left end, V at the right end: U _ _ _ V.
Step 2: Place X and Y
X is 2nd from the left; Y is immediately left of V: U X _ Y V.
Step 3: Place Z
Z takes the only empty seat — the middle.
Step 4: Position of Z
Z is 3rd from the right end (also 3rd from the left).""", trick=r"Final order U X Z Y V → Z is 3rd from either end.")
S[8] = dict(raw=r"""Step 1: Study the top row
The two arrows swap sides but keep the way they point, so outward arrows become inward arrows; the face below turns upside down (smile → frown).
Step 2: Apply to the bottom row
The striped arrow (pointing left) moves to the left side and the hollow arrow (pointing right) moves to the right side, so they now point outward.
Step 3: The heart
Like the face, the heart turns upside down.
Step 4: Match
Figure 2 shows striped arrow on the left, hollow arrow on the right and an upside-down heart.""", trick=r"Arrows swap places (same direction); bottom shape flips upside down.")
S[9] = dict(raw=r"""Step 1: Maya's position from the left
\( 40 - 20 + 1 = 21 \)st.
Step 2: Interchange
After swapping, Kavya takes Maya's seat.
Step 3: Kavya's new position
21st from the left.
Step 4: Check
Maya moves to Kavya's old 22nd seat from the left.""", trick=r"After a swap, Kavya's new position = Maya's old position \( = 40 - 20 + 1 = 21 \).")
S[10] = dict(raw=r"""Step 1: Read the net
The middle row is S, &, B, @; % sits above & and N sits below B.
Step 2: Rule for a row of four
In a straight row of four faces, the 1st is opposite the 3rd and the 2nd is opposite the 4th.
Step 3: Apply
S is opposite B, and & is opposite @.
Step 4: Remaining pair
% is opposite N. So the symbol opposite & is @.""", trick=r"Row of four: skip one face to find the opposite.")
S[11] = dict(raw=r"""Step 1: Collect x-terms
\( 3.5x - 1.5x = 9.25 - 2.75 \).
Step 2: Simplify
\( 2x = 6.5 \).
Step 3: Solve
\( x = \dfrac{6.5}{2} = 3.25 \).
Step 4: Check
LHS \( = 2.75 + 11.375 = 14.125 \); RHS \( = 9.25 + 4.875 = 14.125 \) ✓.""", trick=r"\( x = \dfrac{9.25 - 2.75}{3.5 - 1.5} = 3.25 \).")
S[12] = dict(raw=r"""Step 1: Rule for a water image
With water below, the figure flips top-to-bottom; left-to-right order does not change.
Step 2: Keep the order
The characters stay in the order U, 4, P, 1, 5, B, 7.
Step 3: Flip each character upside down
U looks like ∩, P looks like b, 5 looks like a 2-like shape, and the rest flip vertically.
Step 4: Match
Figure 2 shows this. Figure 1 has P as d (a 180° turn), and figures 3 and 4 change the order.""", trick=r"Water image: same order, each character upside down (P → b).")
S[13] = dict(raw=r"""Step 1: My wife's only son
This is Arvind's son.
Step 2: Mother of that son
The mother of Arvind's son is Arvind's wife.
Step 3: Check
He says "my wife's only son", so the son belongs to Arvind and his wife.
Step 4: Relation
The woman is Arvind's wife.""", trick=r"Mother of my wife's son = my wife.")
S[14] = dict(raw=r"""Step 1: One day's work together
\( \dfrac{1}{16} + \dfrac{1}{24} = \dfrac{3 + 2}{48} = \dfrac{5}{48} \).
Step 2: Work in 8 days
\( 8 \times \dfrac{5}{48} = \dfrac{5}{6} \).
Step 3: Remaining work
\( 1 - \dfrac{5}{6} = \dfrac{1}{6} \).
Step 4: Manu alone
\( \dfrac{1}{6} \times 24 = 4 \) days.""", trick=r"Take work = 48 units: rates 3 and 2 → 40 units in 8 days → 8 left ÷ 2 = 4 days.")
S[15] = dict(raw=r"""Step 1: Present ages
Prajwal \( = 5x \), Lavanya \( = 6x \).
Step 2: After 3 years
\( \dfrac{5x + 3}{6x + 3} = \dfrac{6}{7} \).
Step 3: Solve
\( 35x + 21 = 36x + 18 \Rightarrow x = 3 \).
Step 4: Prajwal's age
\( 5 \times 3 = 15 \) years.""", trick=r"Check options: 15 and 18 → 18 and 21 → \( 6 : 7 \) ✓.")
S[16] = dict(raw=r"""Step 1: Reduce the angle
\( 450^{\circ} = 360^{\circ} + 90^{\circ} \), so it is the same as a \( 90^{\circ} \) clockwise turn.
Step 2: Effect of 90° clockwise
Top-left → top-right, top-right → bottom-right, bottom-right → bottom-left, bottom-left → top-left; vertical lines become horizontal.
Step 3: Apply
Black (bottom-left) goes to top-left; lines (top-left) go to top-right as horizontal lines; grid goes to bottom-right; dots go to bottom-left.
Step 4: Match
Figure 2 shows black at top-left, horizontal lines at top-right, dots at bottom-left and grid at bottom-right.""", trick=r"Drop full turns: \( 450^{\circ} - 360^{\circ} = 90^{\circ} \) clockwise.")
S[17] = dict(raw=r"""Step 1: Combine the statements
\( \triangle > \bigcirc \) and \( \bigcirc > \square \).
Step 2: Chain
\( \triangle > \bigcirc > \square \).
Step 3: Conclusion
So \( \triangle > \square \) is definitely true.
Step 4: Reject the others
\( \square > \triangle \) and \( \bigcirc > \triangle \) contradict the chain; \( \triangle = \square \) is impossible.""", trick=r"Same-direction signs chain: \( \triangle > \bigcirc > \square \).")
S[18] = dict(raw=r"""Step 1: Total worker-days
\( 5 \times 8 = 40 \).
Step 2: Wage per worker-day
₹400.
Step 3: Total wage
\( 40 \times 400 \).
Step 4: Answer
₹16,000.""", trick=r"Workers × days × daily wage \( = 5 \times 8 \times 400 = 16000 \).")
