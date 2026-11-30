# English solutions — SSC MTS 2025, held 09 Feb 2026, Shift 1
# M: Maths + Reasoning (raw, trick) · G: GA (raw, facts, trick) · E: English (context, {option: note}, trick)

M = {
1: (r"""Step 1: Solve the bracket first: \( 29 + 12 = 41 \).
Step 2: Do the multiplication next: \( 66 \times 2 = 132 \).
Step 3: The expression becomes \( 47 + 58 - 39 + 132 - 41 \).
Step 4: Positives \( 47 + 58 + 132 = 237 \); negatives \( 39 + 41 = 80 \); value \( = 237 - 80 = 157 \).""",
    r"BODMAS: Brackets → Multiplication → Addition/Subtraction. Then add all positives and subtract all negatives together."),
2: (r"""Step 1: Solve the bracket first: \( 28 + 14 = 42 \).
Step 2: The expression becomes \( 71 + 36 - 42 + 95 - 53 + 24 \).
Step 3: Positives \( 71 + 36 + 95 + 24 = 226 \); negatives \( 42 + 53 = 95 \).
Step 4: Value \( = 226 - 95 = 131 \).""",
    r"Group the positive and negative terms: \( 226 - 95 = 131 \)."),
3: (r"""Step 1: Bracket and multiplication: \( 28 \times 1 = 28 \).
Step 2: Division: \( 17 \div 1 = 17 \).
Step 3: The expression becomes \( 91 + 28 - 34 + 29 + 17 - 26 \).
Step 4: Positives \( 91 + 28 + 29 + 17 = 165 \); negatives \( 34 + 26 = 60 \); value \( = 165 - 60 = 105 \).""",
    r"Multiplying or dividing by 1 changes nothing — just add and subtract."),
4: (r"""Step 1: In 40 L with acid to water \( = 3:1 \), acid \( = 30 \) L and water \( = 10 \) L.
Step 2: 8 L of the mixture is removed. It has the same ratio, so it takes away \( 6 \) L acid and \( 2 \) L water, leaving \( 24 \) L acid and \( 8 \) L water.
Step 3: 8 L of a \( 1:3 \) solution is added: acid \( = 2 \) L and water \( = 6 \) L.
Step 4: Final acid \( = 24 + 2 = 26 \) L, water \( = 8 + 6 = 14 \) L; ratio \( = 26:14 = 13:7 \).""",
    r"Removed liquid has the same ratio as the mixture; then add the new liquid’s parts."),
5: (r"""Step 1: Cost price \( = 30 \times 475 = ₹14{,}250 \).
Step 2: Number of pens \( = 30 \times 12 = 360 \); selling price \( = 360 \times 66 = ₹23{,}760 \).
Step 3: Profit \( = 23760 - 14250 = ₹9{,}510 \).
Step 4: Profit % \( = \dfrac{9510}{14250} \times 100 \approx 66.74\% \) (a profit).""",
    r"Compare per dozen: SP of a dozen \( = 66 \times 12 = 792 \), CP \( = 475 \); profit \( = \dfrac{317}{475} \times 100 \)."),
6: (r"""Step 1: \( a:b = 3:4 \) and \( b:c = 5:7 \); b must be made the same in both.
Step 2: LCM of 4 and 5 is 20. Multiply the first ratio by 5: \( a:b = 15:20 \).
Step 3: Multiply the second ratio by 4: \( b:c = 20:28 \).
Step 4: So \( a:b:c = 15:20:28 \) and \( a:c = 15:28 \).""",
    r"\( a:c = (3 \times 5):(4 \times 7) = 15:28 \)."),
7: (r"""Step 1: Correct result \( = \dfrac{19}{18}x \); result obtained \( = \dfrac{9}{8}x \).
Step 2: Error \( = \dfrac{9}{8}x - \dfrac{19}{18}x = \dfrac{81 - 76}{72}x = \dfrac{5}{72}x \).
Step 3: Percentage error \( = \dfrac{5/72}{19/18} \times 100 = \dfrac{5}{72} \times \dfrac{18}{19} \times 100 = \dfrac{5}{76} \times 100 \).
Step 4: \( = 6.58\% \) (approximately).""",
    r"Percentage error is always taken on the correct value: \( \dfrac{\text{wrong} - \text{right}}{\text{right}} \times 100 \)."),
8: (r"""Step 1: Profit share ∝ capital × time.
Step 2: \( 18000 \times t_1 : 24000 \times t_2 = 3:4 \).
Step 3: \( 18000 : 24000 = 3:4 \) already, so \( \dfrac{3t_1}{4t_2} = \dfrac{3}{4} \Rightarrow t_1 = t_2 \).
Step 4: Ratio of time periods \( = 1:1 \).""",
    r"If the capital ratio already equals the profit ratio, the times are equal."),
9: (r"""Step 1: Area of the rectangle \( = 36 \times 49 = 1764 \) m².
Step 2: The square has the same area: \( a^2 = 1764 \).
Step 3: \( a = \sqrt{1764} = \sqrt{36} \times \sqrt{49} = 6 \times 7 \).
Step 4: Side of the square \( = 42 \) m.""",
    r"\( \sqrt{36 \times 49} = 6 \times 7 = 42 \)."),
10: (r"""Step 1: Let the number be \( n = k^2 \), so \( k^2 + k = 132 \).
Step 2: \( k(k + 1) = 132 = 11 \times 12 \), so \( k = 11 \).
Step 3: \( n = 11^2 = 121 \), a three-digit number.
Step 4: Check: \( 121 + 11 = 132 \). The number is 121.""",
    r"Only a perfect square has a whole square root — test 121 from the options."),
11: (r"""Step 1: Let income \( = 100 \); expenditure \( = 83 \), savings \( = 17 \).
Step 2: New income \( = 123 \); new expenditure \( = 83 \times 1.13 = 93.79 \).
Step 3: New savings \( = 123 - 93.79 = 29.21 \); increase \( = 29.21 - 17 = 12.21 \).
Step 4: Percentage increase \( = \dfrac{12.21}{17} \times 100 \approx 71.82\% \).""",
    r"Increase in savings \( = 23 - 0.83 \times 13 = 12.21 \) on a base of 17."),
12: (r"""Step 1: \( \dfrac{84}{108} = \dfrac{7}{9} \approx 0.778 \).
Step 2: \( \dfrac{42}{60} = 0.70 \) and \( \dfrac{70}{80} = 0.875 \).
Step 3: \( \dfrac{14}{25} = 0.56 \) and \( \dfrac{21}{40} = 0.525 \).
Step 4: Only \( \dfrac{70}{80} = 0.875 \) is greater than \( 0.778 \).""",
    r"Convert each fraction to a decimal and compare."),
13: (r"""Step 1: Solve the bracket first, left to right: \( 9.75 - 4.25 = 5.50 \).
Step 2: \( 5.50 - 3.50 = 2.00 \).
Step 3: The expression becomes \( 10.5 - 2 \).
Step 4: Value \( = 8.5 \).""",
    r"Bracket first: \( 9.75 - (4.25 + 3.50) = 9.75 - 7.75 = 2 \)."),
14: (r"""Step 1: Let the numbers be \( n \) and \( n + 2 \): \( n(n + 2) = 323 \).
Step 2: \( \sqrt{323} \approx 18 \), so try the odd numbers on both sides of 18: 17 and 19.
Step 3: \( 17 \times 19 = 323 \). ✓
Step 4: Sum \( = 17 + 19 = 36 \).""",
    r"\( 323 = 18^2 - 1 = 17 \times 19 \); sum \( = 2 \times 18 = 36 \)."),
15: (r"""Step 1: Let the number be \( x \): \( x + x^2 = 90 \).
Step 2: \( x^2 + x - 90 = 0 \Rightarrow (x + 10)(x - 9) = 0 \).
Step 3: \( x = 9 \) or \( x = -10 \); the number is positive.
Step 4: \( x = 9 \) (check: \( 9 + 81 = 90 \)).""",
    r"\( x(x + 1) = 90 = 9 \times 10 \), so \( x = 9 \)."),
16: (r"""Step 1: A number is divisible by 4 if the number formed by its last two digits is divisible by 4.
Step 2: 4844 → 44 ✓; 4732 → 32 ✓.
Step 3: 4612 → 12 ✓; 4951 → 51, and \( 51 \div 4 \) leaves 3.
Step 4: So 4951 is NOT divisible by 4 (it is odd as well).""",
    r"Any odd number can never be divisible by 4."),
17: (r"""Step 1: Divisible by 3 → digit sum divisible by 3; divisible by 4 → last two digits divisible by 4.
Step 2: 8235 and 8491 are odd, so they are not divisible by 4.
Step 3: 7582 → 82 is not divisible by 4.
Step 4: 10320 → digit sum \( = 6 \) ✓ and last two digits 20 ✓. Answer: 10320.""",
    r"Remove odd numbers first, then test the rule of 4, then the rule of 3."),
18: (r"""Step 1: First N even natural numbers: \( 2, 4, 6, \ldots, 2N \).
Step 2: Their sum \( = N(N + 1) \).
Step 3: Average \( = \dfrac{N(N + 1)}{N} = N + 1 \).
Step 4: \( N + 1 = 55 \Rightarrow N = 54 \).""",
    r"Average of the first N even numbers \( = N + 1 \)."),
19: (r"""Step 1: Sum of all 30 observations \( = 30 \times 60 = 1800 \).
Step 2: Sum of the first 15 \( = 15 \times 62 = 930 \); sum of the last 16 \( = 16 \times 55 = 880 \).
Step 3: First 15 + last 16 \( = 31 \) observations, so the 15th observation is counted twice: \( 930 + 880 = 1810 \).
Step 4: 15th observation \( = 1810 - 1800 = 10 \).""",
    r"Common term \( = (\text{sum of both groups}) - (\text{total sum}) \)."),
20: (r"""Step 1: Odd natural numbers between 6 and 44: \( 7, 9, 11, \ldots, 43 \).
Step 2: They are in AP, so the average \( = \dfrac{\text{first} + \text{last}}{2} \).
Step 3: \( = \dfrac{7 + 43}{2} = \dfrac{50}{2} \).
Step 4: Average \( = 25 \).""",
    r"Average of an AP \( = \dfrac{\text{first} + \text{last}}{2} \)."),
21: (r"""Step 1: −203 → −206 → −209 → −212: each term is 3 less than the previous one.
Step 2: Continue: −215, −218, −221 all follow the rule.
Step 3: The next term should be \( -221 - 3 = -224 \).
Step 4: The series shows −226 instead, so −226 is the wrong term.""",
    r"Constant difference −3; the last term breaks it."),
22: (r"""Step 1: Look at the series in blocks of four: Z, T, ?, G | Z, T, M, G | Z.
Step 2: The block ‘Z, T, M, G’ repeats.
Step 3: The first block must also be Z, T, M, G.
Step 4: The missing letter is M.""",
    r"Repeating block: ZTMG ZTMG Z…"),
23: (r"""Step 1: VD → EW: V (22) ↔ E (5) and D (4) ↔ W (23) are opposite letters (sum 27).
Step 2: So each letter is replaced by its opposite: V → E, D → W.
Step 3: Check GM → TN: G (7) ↔ T (20), M (13) ↔ N (14). ✓
Step 4: KB → K (11) ↔ P (16), B (2) ↔ Y (25). Answer: PY.""",
    r"Opposite pairs add up to 27: A–Z, B–Y, K–P …"),
24: (r"""Step 1: First letters: E (5), H (8), M (13), P (16), U (21), X (24) — the gaps are +3, +5, +3, +5, +3.
Step 2: Next gap is +5: \( 24 + 5 = 29 \to 29 - 26 = 3 \) = C; then \( 3 + 3 = 6 \) = F ✓ (last term FW).
Step 3: Second letters: Y (25), B (2), F (6), I (9), M (13), P (16) — the gaps are +3, +4, +3, +4, +3.
Step 4: Next gap is +4: \( 16 + 4 = 20 \) = T; then \( 20 + 3 = 23 \) = W ✓. Answer: CT.""",
    r"Split the pairs into two letter series and find each pattern separately."),
25: (r"""Step 1: EP → BK: E − 3 = B and P − 5 = K.
Step 2: Check UC → RX: U − 3 = R and C − 5 = X (3 − 5 → 24). ✓
Step 3: Apply the same rule to RK: R − 3 = O.
Step 4: K − 5 = F. Answer: OF.""",
    r"First letter −3, second letter −5."),
26: (r"""Step 1: In (LU, OX, RA): L → O → R is +3 each, and U → X → A is +3 each.
Step 2: In (WX, ZA, CD): W → Z → C is +3 each, and X → A → D is +3 each.
Step 3: So, in a set, each cluster is the previous cluster with both letters moved +3.
Step 4: (BH, EK, HN): B → E → H (+3) and H → K → N (+3). ✓ The others fail, e.g. DQ → HS is +4. Answer: (BH, EK, HN).""",
    r"Check the first letters and the second letters of the three clusters separately."),
27: (r"""Step 1: Count the days from 27 May to 28 November 2024: May 4 (28–31), June 30, July 31, August 31, September 30, October 31, November 28.
Step 2: Total \( = 4 + 30 + 31 + 31 + 30 + 31 + 28 = 185 \) days.
Step 3: Odd days \( = 185 \div 7 \) → remainder 3.
Step 4: Sunday + 3 = Wednesday. (The question takes 27 May 2024 as a Sunday.)""",
    r"Odd days = remainder after dividing the day gap by 7; move that many days forward."),
28: (r"""Step 1: Two years have the same calendar when the odd days between them total a multiple of 7 and both are of the same type (leap/ordinary).
Step 2: 1986 is an ordinary year. From 1986 to 1996: 11 years, of which 1988, 1992 and 1996 are leap years.
Step 3: Odd days \( = 8 \times 1 + 3 \times 2 = 14 \), a multiple of 7.
Step 4: 1997 is also an ordinary year, so its calendar is the same as 1986.""",
    r"For an ordinary year that is 2 years after a leap year (like 1986), the repeat comes after 11 years: \( 1986 + 11 = 1997 \)."),
29: (r"""Step 1: 3 October 2019 was a Thursday.
Step 2: From 3 Oct 2019 to 3 Oct 2025 there are 6 years, of which 2020 and 2024 give a 29 February in between.
Step 3: Odd days \( = 6 + 2 = 8 \) → remainder 1.
Step 4: Thursday + 1 = Friday. His 6th birthday falls on a Friday.""",
    r"Each ordinary year adds 1 odd day and each 29 February adds 1 more."),
30: (r"""Step 1: Only P is to the left of Q, so P is 1st and Q is 2nd from the left.
Step 2: Q and R are neighbours, so R is 3rd.
Step 3: S and R are neighbours, so S is 4th; T takes the 5th seat.
Step 4: Order: P, Q, R, S, T. R is in the middle.""",
    r"Fix the person with ‘only one to the left’ first."),
31: (r"""Step 1: Only four males are to the left of A, so A is 5th from the left.
Step 2: B is a neighbour of A and C. If B is 4th and C 3rd, seats 1, 2, 6, 7 remain and no pair is 3 apart for D and E — not possible. So B is 6th and C is 7th.
Step 3: D is third to the left of E with seats 1–4 free, so D is 1st and E is 4th.
Step 4: F is not next to E, so F is 2nd and G is 3rd. Order: D, F, G, E, A, B, C. F is 6th from the right.""",
    r"Position from right \( = 7 + 1 - \) position from left \( = 8 - 2 = 6 \)."),
32: (r"""Step 1: A is 5th from the left (four males are to his left).
Step 2: B sits between A and C; B 4th and C 3rd leaves no seats 3 apart for D and E, so B is 6th and C is 7th.
Step 3: D is third to the left of E among seats 1–4, so D is 1st and E is 4th.
Step 4: F is 2nd and G is 3rd. Order: D, F, G, E, A, B, C. D is first from the left end.""",
    r"‘Third to the left’ means two seats between them."),
33: (r"""Step 1: WK500 → UG300: W − 2 = U, K − 4 = G, \( 500 - 200 = 300 \).
Step 2: Check TO700 → RK500: T − 2 = R, O − 4 = K, \( 700 - 200 = 500 \). ✓
Step 3: The first cluster is related to AD200 in the same way, so ? → AD200 means ? − 2 = A, ? − 4 = D, ? − 200 = 200.
Step 4: ? \( = \) C (A + 2), H (D + 4), \( 200 + 200 = 400 \). Answer: CH400.""",
    r"When the unknown is the first term, reverse the rule: add instead of subtract."),
34: (r"""Step 1: ADK10 → ZCJ110: each letter −1 (A → Z, D → C, K → J) and \( 10 + 100 = 110 \).
Step 2: Check BLP60 → AKO160: B → A, L → K, P → O and \( 60 + 100 = 160 \). ✓
Step 3: ? → RIL190 by the same rule, so ? is found by reversing it: each letter +1 and number −100.
Step 4: R → S, I → J, L → M and \( 190 - 100 = 90 \). Answer: SJM90.""",
    r"Reverse the rule: letters +1, number −100."),
35: (r"""Step 1: \( 5165 - 5113 = 52 \).
Step 2: \( 8326 - 8274 = 52 \). ✓ The rule is ‘subtract 52’.
Step 3: Apply it to 1671: \( 1671 - 52 \).
Step 4: \( = 1619 \).""",
    r"Same difference in both pairs → subtract 52."),
36: (r"""Step 1: \( 948 \div 2 = 474 \) and \( 474 - 2 = 472 \).
Step 2: Check \( 600 \div 2 = 300 \) and \( 300 - 2 = 298 \). ✓
Step 3: Apply the rule to 702: \( 702 \div 2 = 351 \).
Step 4: \( 351 - 2 = 349 \).""",
    r"Rule: half of the number minus 2."),
37: (r"""Step 1: SEVEN → 19 5 22 5 14: S = 19, E = 5, V = 22, E = 5, N = 14 (positions in the alphabet).
Step 2: EIGHT → 5 9 7 8 20: E = 5, I = 9, G = 7, H = 8, T = 20. ✓
Step 3: GAME: G = 7, A = 1, M = 13, E = 5.
Step 4: Written together: 71135.""",
    r"Each letter is replaced by its alphabet position, written side by side."),
38: (r"""Step 1: CAPUT → DCSQO: C + 1 = D, A + 2 = C, P + 3 = S, U − 4 = Q, T − 5 = O.
Step 2: Check ADOBO → BFRXJ: A + 1 = B, D + 2 = F, O + 3 = R, B − 4 = X, O − 5 = J. ✓
Step 3: DESKS: D + 1 = E, E + 2 = G, S + 3 = V.
Step 4: K − 4 = G, S − 5 = N. Code: EGVGN.""",
    r"Shifts +1, +2, +3, −4, −5 letter by letter."),
39: (r"""Step 1: First letters C, E, G, I, K, M: +2 each ✓. Numbers 100, 214, 328, 442, 556, 670: +114 each ✓.
Step 2: Second letters: D (4), H (8), M (13), P (16), T (20), X (24).
Step 3: The rule is +4: D, H, L, P, T, X. The third term should have L (12), not M (13).
Step 4: So GM328 is wrong (correct term GL328).""",
    r"Check letters and numbers position by position; only one place breaks."),
40: (r"""Step 1: Numbers 50, 320, 590, 860, 1130, 1400: +270 each ✓.
Step 2: First letters M, O, Q, S, U (+2), so the sixth should be W, not U.
Step 3: Second letters P, M, J, G, D (−3), so the sixth should be A; third letters L, P, T, X, B (+4), so the sixth should be F.
Step 4: The sixth term should be WAF1400, so UZG1400 is wrong.""",
    r"Five terms agree on all three letter rules; the last one breaks every rule."),
}

G = {
41: (r"""-> When an acid reacts with a base, they neutralise each other.
-> The products are a salt and water.
-> General form: acid + base → salt + water.
-> Example: \( \text{HCl} + \text{NaOH} \to \text{NaCl} + \text{H}_2\text{O} \).
-> So the products are salt and water.""",
     ["The H⁺ ion of the acid and the OH⁻ ion of the base combine to form water.",
      "Antacids (like milk of magnesia) neutralise excess stomach acid.",
      "Acids turn blue litmus red; bases turn red litmus blue."],
     r"Acid + base → salt + water (neutralisation)."),
42: (r"""-> TRYSEM (Training of Rural Youth for Self-Employment) was launched on 15 August 1979.
-> It trained rural youth (18–35 years) from families below the poverty line in skills for self-employment.
-> It ran as a part of the Integrated Rural Development Programme (IRDP).
-> In 1999 TRYSEM was merged into the Swarnjayanti Gram Swarozgar Yojana (SGSY).
-> So TRYSEM began in 1979.""",
     ["IRDP was started in 1978–79 and extended to all blocks on 2 October 1980.",
      "SGSY (1999) was later restructured as the National Rural Livelihood Mission (Aajeevika) in 2011.",
      "DWCRA (Development of Women and Children in Rural Areas) began in 1982 as another IRDP sub-scheme."],
     r"TRYSEM → 1979 → merged into SGSY in 1999."),
43: (r"""-> The pineal gland lies in the brain.
-> The pituitary gland lies at the base of the brain.
-> The thyroid gland lies in the neck.
-> The adrenal glands sit on top of the kidneys, in the abdomen.
-> Of these, the adrenal gland is located lowest in the body.""",
     ["The adrenal gland has two parts: the outer cortex and the inner medulla.",
      "Adrenaline, the ‘fight or flight’ hormone, comes from the adrenal medulla.",
      "The pituitary gland is called the master gland."],
     r"Head → neck → abdomen: pineal/pituitary → thyroid → adrenal."),
44: (r"""-> Pulakesin II was the greatest ruler of the Chalukyas of Badami (Vatapi).
-> He defeated Harshavardhana on the banks of the Narmada (about 618–619 CE).
-> After this victory he took the title ‘Dakshinapatheshvara’ (lord of the south).
-> His victories are recorded in the Aihole inscription written by Ravikirti.
-> Kharavela was a Kalinga king, Mahapadma Nanda founded the Nanda dynasty, and Upagupta was a Buddhist monk.""",
     ["The Aihole inscription is in Sanskrit and is dated 634 CE.",
      "Harshavardhana held the title ‘Uttarapatheshvara’ (lord of the north).",
      "Pulakesin II was defeated and killed by the Pallava king Narasimhavarman I, who took the title ‘Vatapikonda’."],
     r"Pulakesin II beat Harsha → ‘lord of the south’."),
45: (r"""-> Jhanjhar is a folk dance of Jharkhand.
-> It belongs to the rich tribal and Nagpuri folk tradition of the state.
-> Other folk dances of Jharkhand include Chhau, Jhumair, Paika, Karma and Domkach.
-> Madhya Pradesh is known for dances like Matki and Jawara, and Maharashtra for Lavani and Tamasha.
-> Kerala is known for Kathakali and Mohiniyattam, not Jhanjhar. So the answer is Jharkhand.""",
     ["Chhau is performed in Jharkhand (Seraikela), Odisha (Mayurbhanj) and West Bengal (Purulia).",
      "Chhau was added to UNESCO’s list of Intangible Cultural Heritage in 2010.",
      "Jharkhand was carved out of Bihar on 15 November 2000."],
     r"Jhanjhar ↔ Jharkhand (both begin with ‘Jha’)."),
46: (r"""-> The International Kite Festival (Uttarayan) is held in Gujarat in January.
-> It coincides with Makar Sankranti, around 14 January.
-> Makar Sankranti marks the Sun’s entry into Makara (Capricorn).
-> Ahmedabad is the main centre of the festival.
-> So the festival coincides with Makar Sankranti.""",
     ["Makar Sankranti is called Pongal in Tamil Nadu and Magh Bihu (Bhogali Bihu) in Assam.",
      "In Gujarat the festival day is called Uttarayan.",
      "Makar Sankranti is one of the few Hindu festivals that follow the solar calendar."],
     r"Kites in Gujarat = Uttarayan = Makar Sankranti."),
47: (r"""-> The Battle of Plassey was fought on 23 June 1757 between Siraj-ud-Daulah and the East India Company under Robert Clive.
-> Mir Jafar, the commander of the Nawab’s army, had made a secret deal with Clive.
-> He held back his large force during the battle, which led to Siraj-ud-Daulah’s defeat.
-> After the battle the British made Mir Jafar the Nawab of Bengal.
-> Jagat Seth was a banker, not a commander, and Alivardi Khan was Siraj’s grandfather.""",
     ["Plassey (Palashi) is in the Nadia district of West Bengal.",
      "The Battle of Buxar (1764) was fought against Mir Qasim, Shuja-ud-Daulah and Shah Alam II.",
      "Mir Jafar was replaced by Mir Qasim in 1760."],
     r"Plassey 1757 → traitor Mir Jafar."),
48: (r"""-> Compressed natural gas (CNG) is widely used as a fuel in buses, autos and cars these days.
-> CNG is mainly methane stored at high pressure.
-> It burns cleaner than petrol and diesel and gives fewer pollutants.
-> Nitrogen, argon and helium are not fuels — they do not burn.
-> So CNG is the gas used as a vehicle fuel.""",
     ["Delhi converted its public buses to CNG after a Supreme Court order in 1998.",
      "LPG is mainly a mixture of propane and butane.",
      "Biogas is also mostly methane."],
     r"Vehicle gas fuel = CNG (methane)."),
49: (r"""-> The International Space Station (ISS) orbits in low Earth orbit.
-> Its height is about 400 km above the Earth’s surface.
-> It goes round the Earth about 16 times a day (once in about 90 minutes).
-> It is a joint project of NASA, Roscosmos, ESA, JAXA and CSA.
-> So the answer is about 400 km.""",
     ["The first part of the ISS was launched in 1998.",
      "Geostationary satellites orbit at about 36,000 km.",
      "Shubhanshu Shukla became the first Indian to visit the ISS in 2025 (Axiom-4 mission)."],
     r"ISS ≈ 400 km; geostationary ≈ 36,000 km."),
50: (r"""-> 8,337 candidates contested the 2024 Lok Sabha elections.
-> 797 of them were women.
-> \( \dfrac{797}{8337} \times 100 \approx 9.6\% \), i.e. about 10% of all candidates.
-> In 2019 women were about 9% of the candidates (726 women).
-> So the answer is about 10%.""",
     ["74 women were elected to the 18th Lok Sabha in 2024, fewer than 78 in 2019.",
      "The Women’s Reservation Act, 2023 (Nari Shakti Vandan Adhiniyam) reserves one-third of Lok Sabha seats for women.",
      "The 2024 general elections were held in seven phases from 19 April to 1 June 2024."],
     r"797 of 8,337 → about 10%."),
51: (r"""-> FireSat is a satellite constellation to detect wildfires from space.
-> The project is led by the Earth Fire Alliance with Muon Space.
-> It is backed by Google (through Google Research and Google.org).
-> The first FireSat satellite was launched on a SpaceX rocket in March 2025.
-> So the tech company behind FireSat is Google.""",
     ["FireSat aims to spot fires as small as about 5 m × 5 m.",
      "The full constellation is planned to have more than 50 satellites.",
      "FireSat uses AI to compare images and confirm a fire."],
     r"FireSat → wildfires → Google."),
52: (r"""-> Paper catches fire only when it reaches its ignition temperature.
-> When the cup holds water, the heat given to the paper passes on to the water.
-> Water has a high specific heat, and its temperature cannot rise above 100 °C at normal pressure.
-> So the paper stays well below its ignition temperature (about 230 °C).
-> Hence the paper cup does not burn.""",
     ["Ignition temperature is the lowest temperature at which a substance catches fire.",
      "Water is used to put out fires because it lowers the temperature below the ignition point.",
      "Substances with a very low ignition temperature, like petrol, are called inflammable."],
     r"Water takes the heat → paper never reaches ignition temperature."),
53: (r"""-> The primary sector uses natural resources directly.
-> It includes agriculture, fishing, forestry, mining and animal husbandry.
-> Manufacturing belongs to the secondary sector.
-> Trade, logistics and healthcare belong to the tertiary (service) sector.
-> So fishing is a primary sector activity.""",
     ["The primary sector is also called the agriculture and related sector.",
      "The secondary sector is also called the industrial sector.",
      "The tertiary sector has the largest share in India’s GDP."],
     r"Primary = from nature directly (farming, fishing, mining)."),
54: (r"""-> India qualified for the 1950 FIFA World Cup held in Brazil.
-> Other teams in the qualifying group withdrew, so India qualified without playing.
-> The AIFF did not send the team, citing issues such as team selection and too little practice time.
-> The cost of travel to Brazil and the importance given to the Olympics are also cited as reasons.
-> India has never played in a FIFA World Cup.""",
     ["Uruguay won the 1950 FIFA World Cup.",
      "India won the Asian Games football gold in 1951 and 1962.",
      "India finished fourth in football at the 1956 Melbourne Olympics."],
     r"Brazil 1950 → India qualified but did not go."),
55: (r"""-> Soil forms very slowly, while erosion removes the top soil.
-> Normally the two processes are in balance.
-> Deforestation removes the plant cover that binds the soil, so erosion speeds up.
-> Afforestation, organic farming and intercropping protect the soil.
-> So deforestation disturbs the balance.""",
     ["Wind and running water are the main agents of soil erosion.",
      "Gully erosion in the Chambal valley forms ravines.",
      "Contour ploughing, terrace farming and shelter belts help control erosion."],
     r"Trees hold the soil; cut them and erosion wins."),
56: (r"""-> The National Capital Goods Policy was approved by the Union Cabinet in 2016.
-> It was framed by the Department of Heavy Industry.
-> It aimed to raise capital goods production and make India a major manufacturing hub.
-> It set a target of increasing capital goods production to about ₹7.5 lakh crore by 2025.
-> So the answer is 2016.""",
     ["Capital goods are goods used to produce other goods, such as machinery.",
      "The policy supported the ‘Make in India’ programme launched in 2014.",
      "It aimed to raise employment in the sector to about 3 crore."],
     r"Capital Goods Policy → 2016."),
57: (r"""-> ‘The Day I Stopped Drinking Milk’ is a collection of true stories by Sudha Murty.
-> The stories come from her life and social work.
-> Sudha Murty is the chairperson of the Infosys Foundation (till 2021) and a Rajya Sabha member since 2024.
-> Her other books include ‘Wise and Otherwise’ and ‘The Old Man and His God’.
-> So the author is Sudha Murty.""",
     ["Sudha Murty received the Padma Shri (2006) and the Padma Bhushan (2023).",
      "She was nominated to the Rajya Sabha in March 2024.",
      "‘Three Thousand Stitches’ is another of her well-known books."],
     r"‘Milk’ book → Sudha Murty."),
58: (r"""-> ‘Shakti: The Divine Feminine’ is written by Anuja Chandramouli.
-> It retells the stories of the goddess (Shakti) from Indian mythology.
-> Anuja Chandramouli also wrote ‘Arjuna: Saga of a Pandava Warrior-Prince’.
-> Sudha Murty, Arundhati Roy and Rupa Bajwa are other Indian writers, but not of this book.
-> So the answer is Anuja Chandramouli.""",
     ["‘Kamadeva: The God of Desire’ is another book by Anuja Chandramouli.",
      "Arundhati Roy won the Booker Prize in 1997 for ‘The God of Small Things’.",
      "Rupa Bajwa wrote ‘The Sari Shop’."],
     r"Mythology retellings (Shakti, Arjuna) → Anuja Chandramouli."),
59: (r"""-> In kabaddi, a defender can stop a raider by holding him.
-> ‘Ankle hold’ and ‘knee hold’ are such defensive holds.
-> Other kabaddi terms are raid, cant, bonus line, baulk line and lona.
-> Basketball, gymnastics and swimming do not use these holds.
-> So the terms belong to kabaddi.""",
     ["A kabaddi team has 7 players on the court.",
      "The Pro Kabaddi League began in 2014.",
      "Kabaddi is the state game of Tamil Nadu, Punjab, Haryana and others."],
     r"Holds on a raider → kabaddi."),
60: (r"""-> FX-CLEAR is an electronic dealing platform for the inter-bank foreign exchange market.
-> It was launched by Clearcorp Dealing Systems on 7 August 2003.
-> Clearcorp is a subsidiary of the Clearing Corporation of India Ltd (CCIL).
-> It lets banks deal in USD/INR and other currency pairs on screen.
-> So the year is 2003.""",
     ["CCIL was set up in 2001 to clear and settle trades in government securities, forex and money markets.",
      "NDS-OM is the RBI’s platform for trading government securities.",
      "The RBI regulates the forex market under FEMA, 1999."],
     r"FX-CLEAR → Clearcorp → 2003."),
61: (r"""-> The Thousand Pillar Temple is at Hanamkonda in Telangana.
-> It was built by the Kakatiya king Rudra Deva in about 1163 CE.
-> It is dedicated to Shiva, Vishnu and Surya (a trikutalaya — three shrines).
-> It is famous for its many carved pillars and a large Nandi.
-> So the temple is in Telangana.""",
     ["The Ramappa (Rudreshwara) Temple, also Kakatiya, became a UNESCO World Heritage Site in 2021.",
      "The Kakatiya capital was Warangal (Orugallu).",
      "The Kakatiya Kala Thoranam (gateway) appears in Telangana’s state emblem."],
     r"Thousand Pillar Temple → Kakatiyas → Telangana."),
62: (r"""-> Sher Shah Suri’s tomb is at Sasaram in Bihar.
-> It stands in the middle of an artificial lake.
-> It was built in the Indo-Afghan style during 1540–1545.
-> Sikandra has Akbar’s tomb, Lahore has Jahangir’s tomb and Aurangabad has Bibi Ka Maqbara.
-> So the answer is Sasaram.""",
     ["Sher Shah defeated Humayun at Chausa (1539) and Kannauj (1540).",
      "He rebuilt the Grand Trunk Road (Sadak-e-Azam).",
      "He introduced the silver coin called the rupiya."],
     r"Sher Shah ↔ Sasaram (both begin with ‘S’)."),
63: (r"""-> Water is \( \text{H}_2\text{O} \): 2 atoms of hydrogen and 1 atom of oxygen.
-> Mass of hydrogen \( = 2 \times 1 = 2 \) u; mass of oxygen \( = 16 \) u.
-> Ratio \( = 2:16 = 1:8 \).
-> By the law of constant proportions, this ratio is the same in every sample of pure water.
-> So the mass ratio of hydrogen to oxygen is 1:8.""",
     ["The law of constant (definite) proportions was given by Joseph Proust.",
      "The law of conservation of mass was given by Antoine Lavoisier.",
      "By volume, hydrogen and oxygen combine in the ratio 2:1 to form water."],
     r"\( 2 \times 1 : 16 = 1:8 \)."),
64: (r"""-> Mendeleev arranged elements by increasing atomic mass.
-> Hydrogen resembles both alkali metals (forms H⁺) and halogens (exists as \( \text{H}_2 \), forms hydrides).
-> So Mendeleev could not give hydrogen a fixed, correct position.
-> This is one of the known limitations of his periodic table.
-> Hence the answer is hydrogen.""",
     ["Mendeleev published his periodic table in 1869.",
      "He left gaps for undiscovered elements like eka-aluminium (gallium) and eka-silicon (germanium).",
      "Moseley’s modern periodic law is based on atomic number."],
     r"Hydrogen = the element without a fixed home."),
65: (r"""-> M.S. Subbulakshmi was a Carnatic vocalist from Madurai.
-> In 1998 she became the first musician to receive the Bharat Ratna.
-> She was also the first Indian musician to get the Ramon Magsaysay Award (1974).
-> She sang at the United Nations General Assembly in 1966.
-> So she was the first musician to get the Bharat Ratna.""",
     ["Other musicians with the Bharat Ratna include Ravi Shankar (1999), Lata Mangeshkar (2001) and Bismillah Khan (2001).",
      "Sachin Tendulkar (2014) is the first sportsperson to get the Bharat Ratna.",
      "The Bharat Ratna was instituted in 1954."],
     r"First musician Bharat Ratna → M.S. Subbulakshmi, 1998."),
}

E = {
66: (r"""-> ‘Turn the tide’ means to reverse the course of events dramatically.
-> Example: A late goal turned the tide of the match.""",
     {'Turn the tide': 'means to change or reverse something dramatically. Correct.',
      'Buck the tide': 'is not a standard idiom (the idiom is ‘buck the trend’, to resist a trend).',
      'Swim with the tide': 'means to follow what most people do.',
      'Tide one over': 'means to help someone through a difficult period.'},
     r"Turn the tide = reverse the course."),
67: (r"""-> ‘Tick all the boxes’ means to meet every requirement or expectation.
-> Example: The new flat ticks all the boxes — good location, low rent and a big balcony.""",
     {'To irritate everyone unnecessarily': 'is unrelated.',
      'Take all the belongings to a tour': 'is a made-up literal reading.',
      'Get all the grocery items': 'is a literal reading of a checklist.',
      'To satisfy or fulfil everything that is necessary or desired': 'is the correct meaning. Correct.'},
     r"Every box ticked = every need met."),
68: (r"""-> The correct spelling is ‘excessive’: e-x-c-e-s-s-i-v-e.
-> It comes from ‘excess’ (one c, then double s) + ‘-ive’.""",
     {'Excesive': 'has only one ‘s’ — wrong.',
      'Exessive': 'drops the ‘c’ — wrong.',
      'Excessive': 'is the correct spelling. Correct.',
      'Exccessive': 'has a double ‘c’ — wrong.'},
     r"Excess + ive = excessive."),
69: (r"""-> The underlined word ‘pernacious’ is misspelt.
-> The correct word is ‘pernicious’ (harmful in a gradual or hidden way), which fits the effects of smoking.""",
     {'pernicious': 'is the correct spelling. Correct.',
      'pernecious': 'has ‘e’ in place of ‘i’ — wrong.',
      'pernicius': 'drops the ‘o’ in ‘-ious’ — wrong.',
      'No replacement required': 'is wrong — ‘pernacious’ is misspelt.'},
     r"per-NI-cious: like ‘vicious’."),
70: (r"""-> ‘Destruction’ means ruining or damaging something completely.
-> Its opposite is ‘preservation’ — keeping something safe from harm.""",
     {'Preservation': 'is the opposite of destruction. Correct.',
      'Devastation': 'is a synonym of destruction.',
      'Ruin': 'is a synonym of destruction.',
      'Damage': 'is close in meaning to destruction.'},
     r"Destroy ↔ preserve."),
71: (r"""-> ‘Immigration’ means coming into a country to live there.
-> Its opposite is ‘emigration’ — leaving one’s own country to live elsewhere.""",
     {'Influx': 'means a large arrival — similar in sense to immigration.',
      'Emigration': 'is the opposite of immigration. Correct.',
      'Entry': 'means coming in — similar in sense.',
      'Arrival': 'means coming in — similar in sense.'},
     r"Im- = into, E- = out of."),
72: (r"""-> An ‘allusion’ is an indirect reference to something.
-> A writer hints at deeper meanings through clever allusions.""",
     {'allusions': 'means indirect references — fits the sentence. Correct.',
      'illusions': 'means false appearances — does not fit.',
      'elusions': 'means acts of escaping or avoiding — does not fit.',
      'delusions': 'means false beliefs — does not fit.'},
     r"Allude = refer indirectly → allusion."),
73: (r"""-> A person well known for bad deeds is called ‘notorious’.
-> Example: The village was afraid of the notorious dacoit.""",
     {'Indolent': 'means lazy.',
      'Versatile': 'means having many skills.',
      'Eminent': 'means famous for good work — the opposite sense.',
      'Notorious': 'means famous for bad deeds. Correct.'},
     r"Famous for good = eminent; famous for bad = notorious."),
74: (r"""-> ‘Kleptomania’ is a mental condition with an uncontrollable urge to steal.
-> It comes from the Greek ‘kleptes’ (thief) + ‘mania’ (madness).""",
     {'Pyromania': 'is an uncontrollable urge to start fires.',
      'Kleptomania': 'is an uncontrollable urge to steal. Correct.',
      'Bibliomania': 'is an obsession with collecting books.',
      'Anglomania': 'is an excessive admiration for English customs.'},
     r"Klepto = thief; pyro = fire; biblio = book."),
75: (r"""-> The sentence is in the past perfect (interrogative): Had + subject + V3.
-> Passive of the past perfect: Had + object + been + V3 + by + subject.
-> So: Had the final report been submitted by them by the time the director arrived?""",
     {'Was the final report submitted by them by the time the director arrived?': 'changes the tense to simple past — wrong.',
      'Had the final report been submitted by them by the time the director arrived?': 'keeps the past perfect with ‘been’. Correct.',
      'Had the final report submitted by them by the time the director arrived?': 'misses ‘been’ — wrong.',
      'Has the final report been submitted by them by the time the director arrived?': 'changes the tense to present perfect — wrong.'},
     r"Past perfect passive = had been + V3."),
76: (r"""-> The sentence is in the simple present (question with ‘does’).
-> Passive of the simple present: is/am/are + V3. ‘Culprit’ is singular, so ‘is’.
-> So: How is the culprit identified by the detective so easily?""",
     {'How is the culprit identified by the detective so easily?': 'uses is + V3 correctly. Correct.',
      'How does the culprit identified by the detective so easily?': 'keeps ‘does’ — wrong in the passive.',
      'How do the culprit identified by the detective so easily?': 'uses ‘do’ — wrong.',
      'How will the culprit identified by the detective so easily?': 'changes the tense to future and misses ‘be’ — wrong.'},
     r"Do/does question → is/am/are + V3 in the passive."),
77: (r"""-> The passive ‘are preserved’ is in the simple present.
-> In the active, the doer ‘the National Archives’ becomes the subject and the verb stays simple present: preserves.
-> So: The National Archives preserves the heritage manuscripts for future generations.""",
     {'The National Archives preserves the heritage manuscripts for future generations.': 'keeps the simple present. Correct.',
      'The National Archives has preserved the heritage manuscripts for future generations.': 'changes the tense to present perfect — wrong.',
      'The National Archives preserved the heritage manuscripts for future generations.': 'changes the tense to simple past — wrong.',
      'The National Archives is preserving the heritage manuscripts for future generations.': 'changes the tense to present continuous — wrong.'},
     r"are + V3 ↔ simple present active."),
78: (r"""-> ‘Weren’t … intimated’ is the simple past passive, with no doer given.
-> In the active, a general subject ‘they’ is supplied and the verb becomes ‘didn’t intimate’.
-> So: Why didn’t they intimate the authorities about the theft?""",
     {'Why didn’t they intimate the authorities about the theft?': 'keeps the simple past. Correct.',
      'Why haven’t they intimated the authorities about the theft?': 'changes the tense to present perfect — wrong.',
      'Why don’t they intimate the authorities about the theft?': 'changes the tense to simple present — wrong.',
      'Why hasn’t anyone intimated the authorities about the theft?': 'changes the tense to present perfect — wrong.'},
     r"was/were + V3 ↔ did + V1 in the active."),
79: (r"""-> We say ‘on the right’ and ‘on the left’ for a side or direction.
-> So: You will find the mosque on the right.""",
     {'on': 'is the correct preposition (on the right). Correct.',
      'in': 'is wrong — ‘in the right’ means morally correct.',
      'at': 'is not used with ‘the right’ for a direction.',
      'by': 'is not used with ‘the right’ here.'},
     r"On the right / on the left."),
80: (r"""-> ‘Conducive’ always takes ‘to’: conducive to something.
-> After the preposition ‘to’ the verb takes the -ing form (bringing), and stability is brought ‘to’ the system.""",
     {'conducive of bringing stability in': 'uses the wrong preposition ‘of’.',
      'conducive for bringing stability into': 'uses the wrong preposition ‘for’.',
      'conducive to bringing stability to': 'uses ‘conducive to’ + -ing correctly. Correct.',
      'No improvement required': 'is wrong — ‘conducive in bring’ is incorrect.'},
     r"Conducive to + noun / -ing."),
81: (r"""-> ‘Reaction’ is followed by ‘to’ when we mean a response to something.
-> So: the reaction of the farmers to the new policy.""",
     {'for': 'is wrong with ‘reaction’.',
      'about': 'is wrong with ‘reaction’.',
      'in': 'is wrong with ‘reaction’.',
      'to': 'is the correct preposition (reaction to). Correct.'},
     r"Reaction to, response to, reply to."),
82: (r"""-> S1 introduces a young man riding past; D answers who he was — educated by a tender mother.
-> A gives Sir Roger’s comment on the mother; C shows how she spoiled him (reading and writing stopped); B tells what he did instead (riding and hunting), leading to S2.""",
     {'ACBD': 'starts with ‘She’ before the mother is introduced — wrong.',
      'DACB': 'is the logical order D-A-C-B. Correct.',
      'CBDA': 'starts with ‘She’ before the mother is introduced — wrong.',
      'DCAB': 'puts C before A, so ‘She quickly found’ comes before the comment on her care — wrong.'},
     r"Introduce (D) → comment (A) → example (C) → result (B)."),
83: (r"""-> S1 shows the child’s inner struggle; D continues it with his emotion.
-> A describes the swaying watch; C shows his hand finally taking it; B describes the watch now in his hand (face and cases), which leads to S2 ‘In the sunlight it seemed to be all on fire’.""",
     {'DABC': 'describes the watch’s face (B) before he takes it (C), so S2 would follow C instead of the description of the watch — wrong.',
      'ADCB': 'starts with ‘Meanwhile’, which needs an earlier action — wrong.',
      'DACB': 'is the logical order D-A-C-B. Correct.',
      'BDAC': 'describes the watch’s face before the child’s emotion — wrong.'},
     r"Emotion (D) → watch swaying (A) → taking it (C) → describing it (B)."),
84: (r"""-> S1 shows the procession; C introduces the eight men before the altar.
-> B describes them as a powerful group, D adds that they stood speechless, and A names them; S2 continues with what ‘they’ did.""",
     {'CBDA': 'is the order given in the key: C-B-D-A. Correct.',
      'DACB': 'starts with ‘Speechless they stood’ before the men are introduced — wrong.',
      'ACBD': 'starts with ‘They were’ before the men are introduced — wrong.',
      'CADB': 'gives the names before B, but B (“as they stood there”) must follow the first mention of the men — wrong.'},
     r"Introduce the eight men (C) first; ‘They’ sentences follow."),
85: (r"""-> The correct phrase for an event happening is ‘takes place’, not ‘gives place’.
-> Correct: … a large flea market that is in a major city and usually takes place on weekends.""",
     {'He figured that to find a decent': 'has no error.',
      'drum he had to go to a large flea': 'has no error.',
      'market that is in a major city and': 'has no error.',
      'usually gives place on weekends.': 'has the error — ‘gives place’ should be ‘takes place’. Correct.'},
     r"Events take place."),
86: (r"""-> In the sentence the subject ‘The narrative’ itself does the action ‘unfolds’, and ‘characters’ do the action ‘seek’.
-> No form of ‘be’ + V3 is used, so the sentence is in the active voice.""",
     {'Causative voice': 'needs have/get + object + V3 — not present.',
      'Reflexive voice': 'needs a reflexive pronoun like ‘itself’ as object — not present.',
      'Active voice': 'is correct — the subjects do the actions. Correct.',
      'Passive voice': 'needs be + V3 — not present.'},
     r"Subject does the action → active voice."),
87: (r"""-> The passage says the proletarian novel ‘represents the working class’s daily life’.
-> It offers ‘social or moral commentary without fantasy elements’.""",
     {'Related to science and technology': 'describes science fiction, not proletarian.',
      'Focused on romantic relationships': 'describes the romance novel.',
      'Involving working-class life and social issues': 'matches the passage. Correct.',
      'Concentrating on futuristic imagination': 'describes science fiction.'},
     r"Proletariat = working class."),
88: (r"""-> Science fiction is set in futuristic or imaginative worlds.
-> So ‘speculative contexts’ are imagined, theoretical situations that are not real or proven.""",
     {'based on facts and reality': 'is the opposite meaning.',
      'involving careful financial investments': 'is another sense of ‘speculative’, not the one used here.',
      'detailed and comprehensive research': 'does not match.',
      'imaginary or theoretical, not yet proven': 'matches the context. Correct.'},
     r"Speculative here = imagined, theoretical."),
89: (r"""-> In ‘Both genres intrigue readers’, ‘genres’ is the subject and ‘readers’ is the object.
-> ‘Intrigue’ is the action the genres do to the readers, so it is a verb (meaning ‘to arouse curiosity’).""",
     {'Noun': 'is wrong here — ‘intrigue’ is a noun only when it means a secret plot.',
      'Verb': 'is correct — it is the action of the subject. Correct.',
      'Adjective': 'is wrong — it does not describe a noun.',
      'Pronoun': 'is wrong — it does not stand for a noun.'},
     r"Subject + intrigue + object → verb."),
90: (r"""-> The mystery novel centres on a crime committed at the beginning, and characters try to find who did it.
-> Thrillers focus on preventing a future crime, building suspense.""",
     {'Mysteries look back at a crime already committed; thrillers look forward to preventing a future crime.': 'matches the passage. Correct.',
      'Mysteries focus on romance; thrillers focus on technology.': 'mixes up other genres.',
      'Both genres are concerned with romance and happy endings.': 'describes the romance novel.',
      'Thrillers always feature aliens and futuristic settings; mysteries do not.': 'describes science fiction.'},
     r"Mystery = past crime; thriller = future crime."),
}

# Short trick for every Maths question (Q1-20): 2-4 short sentences; the LAST sentence states the answer.
ST = {
1: r"Bracket \( = 41 \) and \( 66 \times 2 = 132 \). Plus terms \( 47 + 58 + 132 = 237 \), minus terms \( 39 + 41 = 80 \). Answer \( = 237 - 80 = 157 \).",
2: r"Bracket \( = 42 \). Plus terms \( 71 + 36 + 95 + 24 = 226 \), minus terms \( 42 + 53 = 95 \). Answer \( = 226 - 95 = 131 \).",
3: r"Multiplying and dividing by 1 changes nothing. Plus terms \( 91 + 28 + 29 + 17 = 165 \), minus terms \( 34 + 26 = 60 \). Answer \( = 165 - 60 = 105 \).",
4: r"After removing 8 L, 32 L is left with acid 24 L and water 8 L. The added 8 L brings acid 2 L and water 6 L. Answer \( = 26:14 = 13:7 \).",
5: r"Per dozen, CP \( = 475 \) and SP \( = 66 \times 12 = 792 \). Profit \( = 317 \) on 475. Answer \( = \dfrac{317}{475} \times 100 \approx 66.74\% \) profit.",
6: r"Multiply across: \( a:c = (3 \times 5):(4 \times 7) \). Answer \( = 15:28 \).",
7: r"Error over correct value \( = \dfrac{9/8 - 19/18}{19/18} = \dfrac{5}{76} \). Answer \( = \dfrac{500}{76} \approx 6.58\% \).",
8: r"Capitals \( 18000:24000 = 3:4 \), the same as the profit ratio. So the times must be equal. Answer \( = 1:1 \).",
9: r"Side \( = \sqrt{36 \times 49} = 6 \times 7 \). Answer \( = 42 \) m.",
10: r"\( 132 = 11 \times 12 = 11^2 + 11 \). Answer \( = 11^2 = 121 \).",
11: r"Savings rise by \( 23 - 0.83 \times 13 = 12.21 \) on a base of 17. Answer \( = \dfrac{12.21}{17} \times 100 \approx 71.82\% \).",
12: r"\( \dfrac{84}{108} = \dfrac{7}{9} \approx 0.78 \). Only \( \dfrac{70}{80} = 0.875 \) is bigger. Answer \( = \dfrac{70}{80} \).",
13: r"Bracket \( = 9.75 - 7.75 = 2 \). Answer \( = 10.5 - 2 = 8.5 \).",
14: r"\( 323 = 18^2 - 1 = 17 \times 19 \). Answer \( = 17 + 19 = 36 \).",
15: r"\( x(x + 1) = 90 = 9 \times 10 \). Answer \( = 9 \).",
16: r"An odd number can never be divisible by 4. 4951 is the only odd option. Answer \( = 4951 \).",
17: r"The odd numbers 8235 and 8491 fail the rule of 4, and 82 is not a multiple of 4. 10320 ends in 20 and has digit sum 6. Answer \( = 10320 \).",
18: r"Average of the first N even numbers \( = N + 1 \). So \( N + 1 = 55 \). Answer \( N = 54 \).",
19: r"Both groups together count the 15th observation twice. \( 15 \times 62 + 16 \times 55 - 30 \times 60 = 930 + 880 - 1800 \). Answer \( = 10 \).",
20: r"The odd numbers 7 to 43 form an AP. Average \( = \dfrac{7 + 43}{2} \). Answer \( = 25 \).",
}
