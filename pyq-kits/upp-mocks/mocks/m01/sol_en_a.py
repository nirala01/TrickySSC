S = {}
S[1] = dict(raw=r"""Step 1: Simplify the right side
\( \dfrac{3}{2} - \dfrac{3}{10} = \dfrac{15 - 3}{10} = \dfrac{12}{10} = \dfrac{6}{5} \).
Step 2: Write the equation
\( p + \dfrac{2}{5} = \dfrac{6}{5} \).
Step 3: Move the fraction across
\( p = \dfrac{6}{5} - \dfrac{2}{5} \).
Step 4: Subtract
\( p = \dfrac{4}{5} \).""", trick=r"In decimals: \( p = 1.5 - 0.3 - 0.4 = 0.8 = \dfrac{4}{5} \).")
S[2] = dict(raw=r"""Step 1: Change the minutes into hours
36 minutes \( = \dfrac{36}{60} = 0.6 \) hour.
Step 2: Total time
\( 2 + 0.6 = 2.6 \) hours.
Step 3: Formula
\( \text{Speed} = \dfrac{\text{Distance}}{\text{Time}} = \dfrac{156}{2.6} \).
Step 4: Calculate
\( \dfrac{1560}{26} = 60 \). The speed is 60 km/h.""", trick=r"156 minutes = 2 h 36 min, so the car covers 1 km every minute → 60 km/h.")
S[3] = dict(raw=r"""Step 1: Express x in terms of y
\( x - y = 3 \Rightarrow x = y + 3 \).
Step 2: Put it in the first equation
\( 5(y + 3) + 3y = 31 \Rightarrow 8y + 15 = 31 \).
Step 3: Solve for y and x
\( 8y = 16 \Rightarrow y = 2 \), so \( x = 5 \).
Step 4: Required value
\( x + y = 5 + 2 = 7 \).""", trick=r"The numbers differ by 3: try \( x = 5, y = 2 \): \( 25 + 6 = 31 \) ✓, so the sum is 7.")
S[4] = dict(raw=r"""Step 1: Profit
\( 2146 - 1850 = 296 \).
Step 2: Formula
\( \text{Profit}\% = \dfrac{\text{Profit}}{\text{CP}} \times 100 \).
Step 3: Put the values
\( \dfrac{296}{1850} \times 100 \).
Step 4: Calculate
\( \dfrac{29600}{1850} = 16 \). The profit is 16%.""", trick=r"10% of 1850 = 185 and 6% = 111; \( 185 + 111 = 296 \) → 16%.")
S[5] = dict(raw=r"""Step 1: Find the cost price
A loss of 16% means SP is 84% of CP: \( 0.84 \times \text{CP} = 1344 \).
Step 2: Calculate CP
\( \text{CP} = \dfrac{1344 \times 100}{84} = 1600 \).
Step 3: SP for a 12% gain
\( \text{SP} = 1600 \times \dfrac{112}{100} \).
Step 4: Answer
\( 1600 \times 1.12 = 1792 \). He should sell it for ₹1,792.""", trick=r"84% = 1344 → 28% = 448, and \( 112\% = 4 \times 28\% = 4 \times 448 = 1792 \).")
S[6] = dict(raw=r"""Step 1: Sum of the 7 numbers
\( 7 \times 18 = 126 \).
Step 2: Remove the number 12
\( 126 - 12 = 114 \).
Step 3: Numbers left
\( 7 - 1 = 6 \).
Step 4: New average
\( \dfrac{114}{6} = 19 \).""", trick=r"The removed number is 6 below the average; 6 shared by 6 numbers raises the average by 1 → 19.")
S[7] = dict(raw=r"""Step 1: Rule
Profit is shared in the ratio of (investment × time).
Step 2: Find the products
Aman: \( 12000 \times 8 = 96000 \); Bharat: \( 16000 \times 9 = 144000 \).
Step 3: Ratio
\( 96000 : 144000 = 2 : 3 \), total 5 parts.
Step 4: Bharat's share
\( \dfrac{3}{5} \times 8500 = 5100 \). Bharat gets ₹5,100.""", trick=r"Drop the zeros: \( 12 \times 8 : 16 \times 9 = 96 : 144 = 2 : 3 \) → \( \dfrac{3}{5} \) of 8500.")
S[8] = dict(raw=r"""Step 1: Milk and water at first
Total parts \( = 8 \), one part \( = 9 \) litres → milk \( = 45 \) L, water \( = 27 \) L.
Step 2: Milk does not change
In the new ratio \( 5 : 4 \), 5 parts \( = 45 \) L, so one part \( = 9 \) L.
Step 3: New quantity of water
\( 4 \times 9 = 36 \) litres.
Step 4: Water added
\( 36 - 27 = 9 \) litres.""", trick=r"Milk is 5 parts in both ratios, so water rises from 3 to 4 parts: 1 part \( = 72 \div 8 = 9 \) L.")
S[9] = dict(raw=r"""Step 1: Total parts
\( 2 + 3 + 4 = 9 \).
Step 2: Value of one part
\( \dfrac{5400}{9} = 600 \).
Step 3: C's parts
C has 4 parts: \( 4 \times 600 = 2400 \).
Step 4: Check
\( 1200 + 1800 + 2400 = 5400 \) ✓. C gets ₹2,400.""", trick=r"C's share \( = \dfrac{4}{9} \times 5400 = 2400 \).")
S[10] = dict(raw=r"""Step 1: Formula for the perimeter
\( 2(l + b) = 84 \Rightarrow l + b = 42 \).
Step 2: Breadth
\( b = 42 - 24 = 18 \) m.
Step 3: Formula for the area
\( \text{Area} = l \times b \).
Step 4: Calculate
\( 24 \times 18 = 432 \) m².""", trick=r"Half the perimeter minus the length gives the breadth: \( 42 - 24 = 18 \).")
S[11] = dict(raw=r"""Step 1: Formula
\( V = \pi r^{2} h \).
Step 2: Square of the radius
\( 10.5 \times 10.5 = 110.25 \).
Step 3: Put the values
\( V = \dfrac{22}{7} \times 110.25 \times 20 \).
Step 4: Calculate
\( \dfrac{110.25}{7} = 15.75 \); \( 22 \times 15.75 \times 20 = 6930 \) cm³.""", trick=r"Cancel early: \( \dfrac{22}{7} \times 10.5 = 33 \); then \( 33 \times 10.5 \times 20 = 6930 \).")
S[12] = dict(raw=r"""Step 1: Formula
\( A = P\left(1 + \dfrac{r}{100}\right)^{n} \).
Step 2: Put the values
\( A = 12500 \times (1.08)^{2} = 12500 \times 1.1664 \).
Step 3: Amount
\( A = 14580 \).
Step 4: Compound interest
\( 14580 - 12500 = 2080 \). The CI is ₹2,080.""", trick=r"8% for 2 years gives \( 8 + 8 + 0.64 = 16.64\% \); \( 16.64\% \) of 12500 = 2080.")
S[13] = dict(raw=r"""Step 1: Formula
\( \text{SI} = \dfrac{P \times R \times T}{100} \).
Step 2: Interest of one year
\( \dfrac{6400 \times 7.5}{100} = 480 \).
Step 3: Find the time
\( T = \dfrac{1920}{480} \).
Step 4: Answer
\( T = 4 \) years.""", trick=r"Find one year's interest (₹480) and see how many times it fits into ₹1,920 → 4.")
S[14] = dict(raw=r"""Step 1: Use only the unit digit of the base
The unit digit of 3527 is 7.
Step 2: Cycle of 7
The unit digits of \( 7^{1}, 7^{2}, 7^{3}, 7^{4} \) are 7, 9, 3, 1, and then they repeat.
Step 3: Divide the power by 4
\( 42 = 4 \times 10 + 2 \), remainder 2.
Step 4: Answer
The unit digit is the same as that of \( 7^{2} = 49 \), so it is 9.""", trick=r"Power ÷ 4 leaves 2 → take \( 7^{2} = 49 \) → 9.")
S[15] = dict(raw=r"""Step 1: What to find
They meet at the start after a time that is a multiple of 40, 60 and 72 seconds → LCM.
Step 2: Prime factors
\( 40 = 2^{3} \times 5 \), \( 60 = 2^{2} \times 3 \times 5 \), \( 72 = 2^{3} \times 3^{2} \).
Step 3: LCM
\( 2^{3} \times 3^{2} \times 5 = 360 \) seconds.
Step 4: Change into minutes
\( \dfrac{360}{60} = 6 \) minutes.""", trick=r"Start from the largest, 72, and take multiples: 360 is the first one divisible by 40 and 60.")
S[16] = dict(raw=r"""Step 1: Rule
Product of two numbers = HCF × LCM.
Step 2: Put the values
\( 45 \times x = 15 \times 225 \).
Step 3: Solve
\( x = \dfrac{15 \times 225}{45} = \dfrac{225}{3} = 75 \).
Step 4: Check
HCF of 45 and 75 is 15 and their LCM is 225 ✓.""", trick=r"\( 45 = 3 \times 15 \), so the other number \( = 225 \div 3 = 75 \).")
S[17] = dict(raw=r"""Step 1: Change into centimetres
6 m 30 cm = 630 cm; 8 m 40 cm = 840 cm.
Step 2: What to find
The greatest length that measures both exactly is their HCF.
Step 3: HCF
\( 630 = 210 \times 3 \) and \( 840 = 210 \times 4 \), so the HCF is 210.
Step 4: Answer
210 cm = 2 m 10 cm.""", trick=r"The difference is \( 840 - 630 = 210 \), and 210 divides both numbers → HCF = 210.")
S[18] = dict(raw=r"""Step 1: Increase
12% of 25000 \( = \dfrac{12}{100} \times 25000 \).
Step 2: Calculate
\( 12 \times 250 = 3000 \).
Step 3: Add to the old salary
\( 25000 + 3000 = 28000 \).
Step 4: Check
\( 25000 \times 1.12 = 28000 \) ✓. The new salary is ₹28,000.""", trick=r"10% = 2500 and 2% = 500 → add ₹3,000.")
S[19] = dict(raw=r"""Step 1: Division first (from the left)
\( 72 \div 8 = 9 \).
Step 2: Multiplications
\( 9 \times 5 = 45 \) and \( 3 \times 7 = 21 \).
Step 3: Write the expression
\( 45 - 21 + 16 \).
Step 4: From left to right
\( 24 + 16 = 40 \).""", trick=r"Do × and ÷ first, then + and − from left to right: \( 45 - 21 + 16 = 40 \).")
