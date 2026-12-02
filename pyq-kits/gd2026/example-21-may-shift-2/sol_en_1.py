S = {}
S[1] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: T, X, B, ?, J, N, R, V. Second letters: E, A, W, ?, O, K, G, C.
Step 2: Rule for the first letters
T (20) → X (24) → B (24 + 4 − 26 = 2) → ? → J (10) → N (14) → R (18) → V (22) is +4 each time, so the missing first letter is B + 4 = F (6).
Step 3: Rule for the second letters
E (5) → A (1) → W (1 − 4 + 26 = 23) → ? → O (15) → K (11) → G (7) → C (3) is −4 each time, so the missing second letter is W − 4 = S (19).
Step 4: Answer and check
The missing term is FS. Check: F + 4 = J and S − 4 = O, which gives the next term JO ✓. ES and FP each have one wrong letter, and GQ has both wrong.""", trick=r"First letters +4, second letters −4 → B + 4 = F, W − 4 = S.")
S[2] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: E, F, H, K, ?, T, Z, G. Second letters: K, E, Y, S, ?, G, A, U.
Step 2: Rule for the first letters
E → F (+1) → H (+2) → K (+3) → ? (+4) → … The gaps grow by 1, so the missing first letter is K (11) + 4 = O (15). Check: O + 5 = T, T + 6 = Z, Z + 7 = G (26 + 7 − 26 = 7) ✓.
Step 3: Rule for the second letters
K (11) → E (5) → Y (5 − 6 + 26 = 25) → S (19) is −6 each time, so the missing second letter is S − 6 = M (13). Check: M − 6 = G, G − 6 = A, A − 6 = U ✓.
Step 4: Answer
The missing term is OM. PK and OP break one of the two rules, and LM has the wrong first letter.""", trick=r"First letters +1, +2, +3, +4 …; second letters −6 → K + 4 = O, S − 6 = M.")
S[3] = dict(raw=r"""Step 1: Split each term into first and second letters
First letters: D, H, N, R, X, B, H, ?. Second letters: P, N, K, G, B, V, O, ?.
Step 2: Rule for the first letters
D (4) → H (8) is +4, H → N (14) is +6, N → R (18) is +4, R → X (24) is +6, X → B (2) is +4, B → H (8) is +6. The gaps alternate +4, +6, so the next first letter is H + 4 = L (12).
Step 3: Rule for the second letters
P (16) → N (14) is −2, N → K (11) is −3, K → G (7) is −4, G → B (2) is −5, B → V (2 − 6 + 26 = 22) is −6, V → O (15) is −7. The next gap is −8, so the next second letter is O − 8 = G (7).
Step 4: Answer
The missing term is LG. KG has the wrong first letter, and JJ and FI fit neither rule.""", trick=r"First letters +4, +6 alternately; second letters −2, −3, −4 … → H + 4 = L, O − 8 = G.")
S[4] = dict(raw=r"""Step 1: Find the rule in the first set (DA, FC, IG)
First letters: D (4) → F (6) → I (9) is +2, then +3. Second letters: A (1) → C (3) → G (7) is +2, then +4.
Step 2: Confirm on the second set (IE, KG, NK)
First letters: I (9) → K (11) → N (14) is +2, +3 ✓. Second letters: E (5) → G (7) → K (11) is +2, +4 ✓.
Step 3: Test the options
(DV, FX, IB): D → F → I is +2, +3 ✓; V (22) → X (24) → B (24 + 4 − 26 = 2) is +2, +4 ✓.
(GT, IW, LA): T → W is +3 ✗. (YO, AR, ZV): Y → A → Z goes backwards ✗. (PM, RP, WT): R → W is +5 ✗.
Step 4: Answer
Only (DV, FX, IB) follows +2, +3 in the first letters and +2, +4 in the second letters.""", trick=r"First letters +2, +3; second letters +2, +4 — remember Z wraps back to A.")
S[5] = dict(raw=r"""Step 1: When do two years have the same calendar?
Both years must start on the same day of the week and both must be ordinary years (or both leap years).
Step 2: Count odd days from 2017 to 2022
2017, 2018, 2019 give 1 odd day each, 2020 (leap) gives 2, 2021 and 2022 give 1 each: 1 + 1 + 1 + 2 + 1 + 1 = 7 odd days = 0 mod 7.
Step 3: Conclude for 2017 and 2023
After 7 odd days, 1 January 2023 falls on the same weekday as 1 January 2017 (both Sunday), and both are ordinary years, so their calendars match.
Step 4: Reject the other pairs
2016 and 2024 are leap years but 2016 starts on a Friday and 2024 on a Monday. 2015 repeats in 2026 and 2018 repeats in 2029, so 2034 and 2031 do not match them.""", trick=r"An ordinary year that comes 2 years after a leap year repeats after 6 years: 2017 → 2023.")
S[6] = dict(raw=r"""Step 1: Compare the first two figures
In the first figure the two arrows at the ends of the bar point up and the circle and the small rectangle hang below the bar. In the second figure the arrows point down and the circle and rectangle stand above the bar, in the same left-right positions.
Step 2: Name the rule
Left and right stay the same while top and bottom are exchanged, so the second figure is the water image (vertical flip) of the first.
Step 3: Apply it to the third figure
The third figure has a small square above the left end, an arrow up at the right of centre, a filled square below the centre and a circle below the right end. Flipped vertically: square below the left end, arrow DOWN at the right of centre, filled square above the centre, circle above the right end.
Step 4: Pick the figure
Only the fourth figure shows exactly this. The first figure is the unchanged third figure, the second still has the arrow pointing up, and the third has also been mirrored left-right (circle on the left).""", trick=r"Pair 1 is a water image → flip figure 3 top-to-bottom; left and right stay put.")
S[7] = dict(raw=r"""Step 1: Track the corners from figure 1 to figure 2
Corners X (top-left), B (top-right), R (bottom-left), D (bottom-right) move to bottom-right, bottom-left, top-right and top-left: each corner swaps with the diagonally opposite corner.
Step 2: Track the middle of each side
C (top) goes to the right side, E (right) to the bottom, N (bottom) to the left and H (left) to the top: the side elements turn 90° clockwise.
Step 3: Apply both moves to the third figure
Corners: ● (top-left) → bottom-right, △ (top-right) → bottom-left, ○ (bottom-left) → top-right, □ (bottom-right) → top-left. Sides: X (left) → top, F (top) → right, D (right) → bottom, H (bottom) → left.
Step 4: Pick the figure
Result: top row □ X ○, middle H … F, bottom row △ D ●. Only the first figure matches; the others misplace ● and ○ or swap X and D.""", trick=r"Corners swap diagonally, side letters move one step clockwise.")
S[8] = dict(raw=r"""Step 1: Find the rule in KP130 → JO250
K → J and P → O are −1 each, and 130 + 120 = 250.
Step 2: Confirm on PR250 → OQ370
P → O and R → Q are −1 each, and 250 + 120 = 370 ✓.
Step 3: Apply to AK100
A − 1 = Z (going back past A), K − 1 = J, and 100 + 120 = 220.
Step 4: Answer
The term is ZJ220. JZ230 reverses the letters and adds 130, ZY220 has Y instead of J, and JY210 fits nothing.""", trick=r"Each letter −1, number +120 → A → Z, K → J, 100 → 220.")
S[9] = dict(raw=r"""Step 1: Find the rule in ADE100 → HFB150
Reverse the letters: E D A. Then E + 3 = H, D + 2 = F, A + 1 = B → HFB. Number: \( 100 \times 1.5 = 150 \).
Step 2: Confirm on KPS300 → VRL450
Reverse: S P K. S + 3 = V, P + 2 = R, K + 1 = L → VRL ✓. \( 300 \times 1.5 = 450 \) ✓.
Step 3: Apply to BFG200
Reverse: G F B. G + 3 = J, F + 2 = H, B + 1 = C → JHC. Number: \( 200 \times 1.5 = 300 \).
Step 4: Answer
The term is JHC300. HCJ300 has the letters in the wrong order, and CHJ420 and HJC420 also have the wrong number.""", trick=r"Reverse the letters, add +3, +2, +1, and multiply the number by 1.5.")
S[10] = dict(raw=r"""Step 1: Find the rule in 8158 → 8205
\( 8205 - 8158 = 47 \).
Step 2: Confirm on 4911 → 4958
\( 4958 - 4911 = 47 \) ✓, so the second number is the first number + 47.
Step 3: Apply to 7854
\( 7854 + 47 = 7901 \).
Step 4: Answer
The number is 7901. 7906, 7899 and 7897 come from adding 52, 45 and 43, which do not match the rule.""", trick=r"Second number = first number + 47 → 7854 + 47 = 7901.")
S[11] = dict(raw=r"""Step 1: Look at 137 → 279
279 is just over twice 137: \( 137 \times 2 = 274 \) and \( 274 + 5 = 279 \).
Step 2: Confirm on 435 → 875
\( 435 \times 2 + 5 = 870 + 5 = 875 \) ✓, so the rule is × 2 + 5.
Step 3: Apply to 888
\( 888 \times 2 + 5 = 1776 + 5 = 1781 \).
Step 4: Answer
The number is 1781. 1778 and 1779 add only 2 or 3, and 1791 adds 15.""", trick=r"× 2, then + 5 → 888 × 2 + 5 = 1781.")
S[12] = dict(raw=r"""Step 1: Compare the sentences that share "east"
'sun rises from east' → cm pa tl pq and 'east is direction' → tl px fa. The only common word is "east" and the only common code is tl, so east = tl.
Step 2: Compare the sentences that share "sun"
'sun rises from east' → cm pa tl pq and 'sun part of solar system' → cm pr ab an tm. The only common word is "sun" and the only common code is cm, so sun = cm.
Step 3: Code "east sun"
east sun = tl cm.
Step 4: Check the other options
pq belongs to 'rises' or 'from', px to 'is' or 'direction', and an and pr to 'part of solar system', so pq px, tl an and cm pr are not the code.""", trick=r"Common word ↔ common code: east = tl, sun = cm.")
S[13] = dict(raw=r"""Step 1: First letters
Z (26), ?, T (20), Q (17), N (14): the known gaps are −3, so the missing first letter is Z − 3 = W (23), and W − 3 = T ✓.
Step 2: Second letters
A (1), ?, I (9), M (13), Q (17): the gaps are +4, so the missing second letter is A + 4 = E (5), and E + 4 = I ✓.
Step 3: Numbers
802 → 908 → 1014 is +106 each time, so the missing number is 590 + 106 = 696, and 696 + 106 = 802 ✓.
Step 4: Answer
The missing term is WE696. VE697 and XF695 have the wrong letters and number, and WD696 has the wrong second letter.""", trick=r"Letters −3 and +4, number +106 → WE696.")
S[14] = dict(raw=r"""Step 1: First letters
B, F, J, N, R, V: +4 each time ✓ in every term.
Step 2: Third letters
T, R, P, N, L, J: −2 each time ✓ in every term.
Step 3: Second letters and numbers
Second letters A, C, G, J, M, P should be +3 each time: A, D, G, J, M, P — the second term has C instead of D. Numbers 100, 120, 144, 169, 196, 225 should be the squares \( 10^2, 11^2, 12^2, 13^2, 14^2, 15^2 \) — the second term has 120 instead of \( 11^2 = 121 \).
Step 4: Answer
The wrong term is FCR120 (it should be FDR121). BAT100, NJN169 and VPJ225 all fit the rules.""", trick=r"Numbers are squares 10² … 15² → 120 should be 121, so FCR120 is wrong.")
S[15] = dict(raw=r"""Step 1: Formula
Angle between the hands = \( \left| 30H - \dfrac{11}{2}M \right| \), where H is the hour and M the minutes.
Step 2: Substitute H = 2, M = 30
\( 30 \times 2 = 60 \) and \( \dfrac{11}{2} \times 30 = 165 \).
Step 3: Find the angle
\( |60 - 165| = 105^\circ \).
Step 4: Check
At 2:30 the minute hand is at 180° and the hour hand at \( 60 + 15 = 75^\circ \); \( 180 - 75 = 105^\circ \) ✓.""", trick=r"|30H − 5.5M| = |60 − 165| = 105°.")
S[16] = dict(raw=r"""Step 1: Positions at 4 o'clock
The hour hand is at \( 4 \times 30 = 120^\circ \) and the minute hand at 0°, so the minute hand is 120° behind.
Step 2: Relative speed
The minute hand gains \( 6 - 0.5 = 5.5^\circ \) per minute on the hour hand. The gap first shrinks to 0 and then opens up on the other side, so the first 135° comes when the minute hand is 135° AHEAD.
Step 3: Gain needed
It must gain \( 120 + 135 = 255^\circ \), which takes \( \dfrac{255}{5.5} = \dfrac{510}{11} = 46\dfrac{4}{11} \) minutes.
Step 4: Answer
About 46 minutes after 4 PM (4:46:22). 41, 44 and 39 minutes give gaps of about 106°, 122° and 95°.""", trick=r"Minutes = (120 + 135) ÷ 5.5 = 46 4/11 ≈ 46.")
S[17] = dict(raw=r"""Step 1: Track the dot
Figure 1: top-right, figure 2: bottom-right, figure 3: bottom-left, figure 4: top-left. The dot moves one corner clockwise each time, so in figure 5 it returns to the top-right.
Step 2: Track the small arrow
Figure 1: bottom-left pointing right, figure 2: top-left pointing up, figure 3: top-right pointing left, figure 4: bottom-right pointing down. It moves one corner and turns 90° each time, so in figure 5 it is back at the bottom-left pointing right.
Step 3: Combine the two
The answer must have the dot in the top-right corner and a right-pointing arrow in the bottom-left corner.
Step 4: Pick the figure
Only the first figure has both. The second has the arrow pointing left, the third has the dot in the top-left, and the fourth has both wrong.""", trick=r"Dot: one corner clockwise; arrow: one corner and a quarter-turn → dot top-right, arrow bottom-left →.")
S[18] = dict(raw=r"""Step 1: Note the fixed part
Every figure has the same eight-spoke star with an arrow on the top spoke and a small circle on the top-right spoke.
Step 2: Find what changes
Figure 2 adds a filled circle on the top-left spoke, figure 3 adds a square on the left spoke, figure 4 adds an arrow on the bottom-left spoke. One new symbol is added each time, moving one spoke anticlockwise.
Step 3: Predict figure 5
The next spoke anticlockwise is the bottom spoke, so figure 5 keeps all earlier symbols and adds one new symbol (a small cup) on the bottom spoke; the right and bottom-right spokes stay plain.
Step 4: Pick the figure
Only the second figure keeps the top arrow, top-right circle, top-left filled circle, left square and bottom-left arrow and adds the bottom cup. The others move or replace earlier symbols.""", trick=r"Keep every old symbol and add one new one on the next spoke anticlockwise.")
S[19] = dict(raw=r"""Step 1: Count the triangles
The column has 1, 2, 3, 4 triangles, so figure 5 must have 5 triangles.
Step 2: Track the letters A and N
Figure 1: A top-right, N bottom-right. Figure 2: N top-right, A bottom-right (swapped). Figure 3: N top-left, A bottom-left (moved to the left side). Figure 4: A top-left, N bottom-left (swapped).
Step 3: Continue the pattern
Swap and move alternate: after the swap in figure 4, the letters now move back to the right side without swapping, so A is top-right and N bottom-right.
Step 4: Pick the figure
Only the third figure has 5 triangles with A at the top-right and N at the bottom-right. The others put the letters on the wrong side or in swapped order.""", trick=r"Triangles +1; letters swap, then shift sides, alternately → A top-right, N bottom-right.")
S[20] = dict(raw=r"""Step 1: Find the present ages
Let the ages be 3x and 8x. \( 3x + 8x = 11x = 33 \), so \( x = 3 \) and the ages are 9 and 24 years.
Step 2: Ages 5 years ago
\( 9 - 5 = 4 \) and \( 24 - 5 = 19 \).
Step 3: Ratio then
\( 4 : 19 \).
Step 4: Check
\( 4 + 19 = 23 = 33 - 10 \) ✓ (each person was 5 years younger). The other ratios do not come from 9 and 24.""", trick=r"11x = 33 → 9 and 24 → minus 5 each → \( 4 : 19 \).")
