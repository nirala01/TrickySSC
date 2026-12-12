S = {}
S[1] = dict(raw=r"""Step 1: Add the right side
\( \dfrac{5}{6} + \dfrac{1}{2} = \dfrac{5}{6} + \dfrac{3}{6} = \dfrac{8}{6} = \dfrac{4}{3} \).
Step 2: Write the equation
\( m - \dfrac{2}{3} = \dfrac{4}{3} \).
Step 3: Move the fraction across
\( m = \dfrac{4}{3} + \dfrac{2}{3} = \dfrac{6}{3} \).
Step 4: Simplify and check
\( m = 2 \); check: \( 2 - \dfrac{2}{3} = \dfrac{4}{3} \) ✓.""", trick=r"\( m = \dfrac{5}{6} + \dfrac{1}{2} + \dfrac{2}{3} = \dfrac{5 + 3 + 4}{6} = 2 \).")
S[2] = dict(raw=r"""Step 1: Head start of the first train
From 7 a.m. to 8 a.m. the first train covers \( 35 \times 1 = 35 \) km.
Step 2: Gap left at 8 a.m.
\( 210 - 35 = 175 \) km.
Step 3: Relative speed (opposite directions)
\( 35 + 40 = 75 \) km/h, so time \( = \dfrac{175}{75} = \dfrac{7}{3} \) h \( = 2 \) h 20 min.
Step 4: Meeting time
8 a.m. + 2 h 20 min = 10:20 a.m.""", trick=r"Subtract the head start, then divide by the sum of speeds: \( \dfrac{210 - 35}{75} = 2\tfrac{1}{3} \) h after 8 a.m.")
S[3] = dict(raw=r"""Step 1: Cross-multiply the ratio
\( 9x = 7(x + y) \Rightarrow 9x = 7x + 7y \Rightarrow 2x = 7y \).
Step 2: Express x in terms of y
\( x = \dfrac{7y}{2} \).
Step 3: Put it in the first equation
\( 3 \times \dfrac{7y}{2} - 7y = 14 \Rightarrow \dfrac{21y - 14y}{2} = 14 \Rightarrow \dfrac{7y}{2} = 14 \Rightarrow y = 4 \).
Step 4: Find x and xy
\( x = \dfrac{7 \times 4}{2} = 14 \); \( xy = 14 \times 4 = 56 \).""", trick=r"\( x : y = 7 : 2 \) → take \( x = 7k, y = 2k \): \( 21k - 14k = 14 \Rightarrow k = 2 \), so \( xy = 14 \times 4 = 56 \).")
S[4] = dict(raw=r"""Step 1: Formula for a loss
\( SP = CP \times \dfrac{100 - \text{Loss}\%}{100} \).
Step 2: Put the values
\( SP = 18960 \times \dfrac{85}{100} \).
Step 3: Calculate
\( 18960 \times 0.85 = 16116 \).
Step 4: Check
Loss \( = 18960 - 16116 = 2844 \), and \( \dfrac{2844}{18960} \times 100 = 15\% \) ✓. The SP is ₹16,116.""", trick=r"15% loss → \( 85\% \) of CP: \( 18960 - 2844 = 16116 \).")
S[5] = dict(raw=r"""Step 1: Profit
\( 18060 - 15400 = 2660 \).
Step 2: Profit percent formula
\( \text{Profit}\% = \dfrac{\text{Profit}}{CP} \times 100 \).
Step 3: Put the values
\( \dfrac{2660}{15400} \times 100 = \dfrac{266000}{15400} \).
Step 4: Calculate
\( \approx 17.27\% \). Profit = ₹2,660 and profit % = 17.27%.""", trick=r"The profit alone (₹2,660) already picks the right option; \( \dfrac{2660}{154} \approx 17.27 \) confirms it.")
S[6] = dict(raw=r"""Step 1: Sum of all six
\( 6 \times 12 = 72 \).
Step 2: Sum of the two known pairs
\( 2 \times 6.5 = 13 \) and \( 2 \times 4.5 = 9 \); together \( 22 \).
Step 3: Sum of the remaining two
\( 72 - 22 = 50 \).
Step 4: Their average
\( \dfrac{50}{2} = 25 \).""", trick=r"Remaining sum \( = 72 - 13 - 9 = 50 \) → average 25.")
S[7] = dict(raw=r"""Step 1: Rule
For the same time period, profit is shared in the ratio of investment.
Step 2: Total parts
\( 3 + 2 = 5 \) parts.
Step 3: One part
\( \dfrac{7000}{5} = 1400 \).
Step 4: A's share
\( 3 \times 1400 = 4200 \). A gets ₹4,200.""", trick=r"A's share \( = \dfrac{3}{5} \times 7000 = 4200 \).")
S[8] = dict(raw=r"""Step 1: Total parts
Milk : water \( = 3 : 1 \), so \( 3 + 1 = 4 \) parts.
Step 2: One part
\( \dfrac{48}{4} = 12 \) litres.
Step 3: Milk
\( 3 \times 12 = 36 \) litres.
Step 4: Check
Water \( = 12 \) litres; \( 36 + 12 = 48 \) ✓.""", trick=r"Milk \( = \dfrac{3}{4} \times 48 = 36 \) litres.")
S[9] = dict(raw=r"""Step 1: Simplify the ratio
\( 2 : 4 = 1 : 2 \).
Step 2: Total parts
\( 1 + 2 = 3 \), so one part \( = \dfrac{72}{3} = 24 \).
Step 3: The two numbers
\( 24 \) and \( 2 \times 24 = 48 \).
Step 4: Smaller number
The smaller number is 24 (check: \( 24 + 48 = 72 \) ✓).""", trick=r"Smaller \( = \dfrac{2}{6} \times 72 = 24 \).")
S[10] = dict(raw=r"""Step 1: Second diagonal
Half of 40 is 20, so \( d_2 = 20 + 22 = 42 \) cm.
Step 2: Diagonals of a rhombus bisect at right angles
Half-diagonals are \( 20 \) cm and \( 21 \) cm.
Step 3: Pythagoras
\( \text{side}^{2} = 20^{2} + 21^{2} = 400 + 441 = 841 \).
Step 4: Side
\( \text{side} = \sqrt{841} = 29 \) cm.""", trick=r"20–21–29 is a Pythagorean triplet: side \( = \sqrt{20^{2} + 21^{2}} = 29 \).")
S[11] = dict(raw=r"""Step 1: Formula
\( A = P\left(1 + \dfrac{r}{100}\right)^{n} \).
Step 2: Put the values
\( A = 10000 \times (1.08)^{3} \).
Step 3: Cube of 1.08
\( 1.08^{2} = 1.1664 \); \( 1.1664 \times 1.08 = 1.259712 \).
Step 4: Amount
\( 10000 \times 1.259712 = 12597.12 \). She will have ₹12,597.12.""", trick=r"Year by year: \( 10000 \to 10800 \to 11664 \to 12597.12 \).")
S[12] = dict(raw=r"""Step 1: Formula
\( \text{TSA} = 2(lb + bh + hl) \).
Step 2: The three face areas
\( lb = 11.1 \times 5.5 = 61.05 \); \( bh = 5.5 \times 7.7 = 42.35 \); \( hl = 7.7 \times 11.1 = 85.47 \).
Step 3: Add them
\( 61.05 + 42.35 + 85.47 = 188.87 \).
Step 4: Double
\( 2 \times 188.87 = 377.74 \) cm².""", trick=r"Add the three face areas, then double: \( 2 \times 188.87 = 377.74 \).")
S[13] = dict(raw=r"""Step 1: Take CP = 100
Marked price \( = 100 + 25\% \text{ of } 100 = 125 \).
Step 2: Apply the discount
SP \( = 125 \times \dfrac{90}{100} = 112.5 \).
Step 3: Profit
\( 112.5 - 100 = 12.5 \).
Step 4: Profit percent
\( \dfrac{12.5}{100} \times 100 = 12.5\% \).""", trick=r"Successive change: \( 25 - 10 - \dfrac{25 \times 10}{100} = 12.5\% \).")
S[14] = dict(raw=r"""Step 1: Only the last digit matters
The base ends in 9, so the unit digit is that of \( 9^{n} \).
Step 2: Find the power
\( n = 1 \times 5 \times 2 \times 4 = 40 \).
Step 3: Cyclicity of 9
\( 9^{1} \to 9 \), \( 9^{2} \to 1 \), \( 9^{3} \to 9 \) … odd power ends in 9, even power ends in 1.
Step 4: Apply
40 is even, so the unit digit is 1.""", trick=r"9 raised to an even power always ends in 1.")
S[15] = dict(raw=r"""Step 1: Prime factors
\( 1200 = 2^{4} \times 3 \times 5^{2} \) and \( 75 = 3 \times 5^{2} \).
Step 2: What the second number must supply
75 has no factor 2, so the second number must contain \( 2^{4} = 16 \). It is also a multiple of 15.
Step 3: Test the options
It must be a multiple of \( \text{LCM}(16, 15) = 240 \) and divide 1200. 240 works; 290, 260 and 280 are not multiples of 15.
Step 4: Check
\( \text{LCM}(75, 240) = 2^{4} \times 3 \times 5^{2} = 1200 \) ✓. The second number is 240.""", trick=r"The missing \( 2^{4} \) plus the factor 15 → \( 16 \times 15 = 240 \).")
S[16] = dict(raw=r"""Step 1: Rule
The HCF of two numbers always divides their LCM.
Step 2: So the LCM must be a multiple of 16
Check each value: \( 80 = 16 \times 5 \), \( 112 = 16 \times 7 \), \( 48 = 16 \times 3 \).
Step 3: Test 134
\( 134 \div 16 = 8.375 \) — not a whole number.
Step 4: Conclusion
134 is not a multiple of 16, so it can never be their LCM.""", trick=r"LCM must be a multiple of the HCF — pick the option not divisible by 16.")
S[17] = dict(raw=r"""Step 1: Find the number
\( 20\% \text{ of } x = 50 \Rightarrow x = \dfrac{50 \times 100}{20} = 250 \).
Step 2: Required percent
\( 125\% \text{ of } 250 \).
Step 3: Calculate
\( 250 \times \dfrac{125}{100} = 312.5 \).
Step 4: Check by ratio
\( \dfrac{125}{20} = 6.25 \) and \( 6.25 \times 50 = 312.5 \) ✓.""", trick=r"\( 50 \times \dfrac{125}{20} = 312.5 \).")
S[18] = dict(raw=r"""Step 1: Formula
\( SI = \dfrac{P \times R \times T}{100} \).
Step 2: Put the values
\( SI = \dfrac{49000 \times 11 \times 3}{100} \).
Step 3: Calculate
\( 490 \times 33 = 16170 \).
Step 4: Answer
The simple interest is ₹16,170.""", trick=r"1% of 49,000 is 490; total rate \( 11 \times 3 = 33\% \) → \( 490 \times 33 = 16170 \).")
S[19] = dict(raw=r"""Step 1: Write three consecutive even numbers
\( 2k, 2k + 2, 2k + 4 \).
Step 2: Common factor 2
Each is even, so 2 divides all of them.
Step 3: Test an example
2, 4, 6 → HCF \( = 2 \); 4, 6, 8 → HCF \( = 2 \).
Step 4: Conclusion
\( k, k + 1, k + 2 \) are consecutive and share no common factor, so the HCF is always 2.""", trick=r"Consecutive even numbers = 2 × consecutive integers → HCF is always 2.")
S[20] = dict(raw=r"""-> The repo rate is the rate at which the Reserve Bank of India lends short-term money to commercial banks.
-> It is decided by the RBI's Monetary Policy Committee (MPC), a six-member body headed by the RBI Governor.
-> The MPC was set up in 2016 under an amendment to the RBI Act, 1934, and meets at least four times a year.
-> Raising the repo rate makes loans costlier and helps control inflation; cutting it supports growth.
-> NITI Aayog is a planning think tank, SEBI regulates the securities market and the Finance Ministry handles fiscal policy — none of them fixes the repo rate.
## Exam Facts
-> Reverse repo is the rate at which the RBI borrows from banks; the Standing Deposit Facility (SDF) now forms the floor of the policy corridor.
-> The RBI was set up on 1 April 1935 and nationalised in 1949; its headquarters is in Mumbai.""", trick=r"Repo rate → RBI's Monetary Policy Committee.")
S[21] = dict(raw=r"""-> The Directorate General of Foreign Trade (DGFT) regulates and promotes India's foreign trade.
-> It works under the Ministry of Commerce and Industry and is headquartered in New Delhi.
-> DGFT frames and carries out the Foreign Trade Policy and issues the Importer-Exporter Code (IEC).
-> It also grants import and export licences and runs export promotion schemes.
-> SEBI regulates the capital market, RBI handles monetary policy and foreign exchange, and NABARD finances agriculture and rural development.
## Exam Facts
-> India's current Foreign Trade Policy (FTP 2023) came into force on 1 April 2023 and has no fixed end date.
-> NABARD was set up on 12 July 1982; SEBI got statutory powers in 1992.""", trick=r"Foreign trade licences and the IEC → DGFT.")
S[22] = dict(raw=r"""-> Kanwar Lake (Kabar Taal) is in Begusarai district of Bihar.
-> It is an oxbow lake formed by the meandering of the Burhi Gandak river.
-> It is one of Asia's largest freshwater oxbow lakes and an important stop for migratory birds.
-> In 2020 it became Bihar's first Ramsar site (wetland of international importance).
-> It is not in Madhya Pradesh, West Bengal or Karnataka.
## Exam Facts
-> The Ramsar Convention on wetlands was signed in 1971 at Ramsar, Iran; World Wetlands Day is 2 February.
-> Bhitarkanika (Odisha) and Chilika (Odisha) are other well-known Indian Ramsar sites; Chilika was India's first, in 1981.""", trick=r"Kanwar (Kabar) Taal → Begusarai → Bihar's first Ramsar site.")
S[23] = dict(raw=r"""-> The Gujarat Legislative Assembly passed the Uniform Civil Code Bill, 2026 on 24 March 2026.
-> With this, Gujarat became the second state after Uttarakhand to pass a UCC law.
-> The law sets one civil framework for marriage, divorce, succession and live-in relationships for all communities.
-> It requires registration of live-in relationships and bans bigamy.
-> Uttarakhand passed its UCC Bill in February 2024 and was the first state to do so; Maharashtra and Madhya Pradesh had not passed such a law.
## Exam Facts
-> Article 44 of the Constitution, a Directive Principle, asks the State to try to secure a Uniform Civil Code for all citizens.
-> Goa has had a common civil code since Portuguese rule, continued after it joined India in 1961.""", trick=r"UCC states: Uttarakhand (1st, 2024) → Gujarat (2nd, 2026).")
S[24] = dict(raw=r"""-> The Bureau of Police Research and Development (BPR&D) was set up on 28 August 1970.
-> It works under the Ministry of Home Affairs.
-> Its aim is to modernise the police through research, training and new technology.
-> It studies police problems, suggests reforms and helps train police officers across the country.
-> 1960, 1985 and 1995 are not its founding year.
## Exam Facts
-> The National Crime Records Bureau (NCRB), which publishes "Crime in India", was set up in 1986.
-> The Sardar Vallabhbhai Patel National Police Academy, Hyderabad, trains IPS officers.""", trick=r"BPR&D → 1970 → police modernisation under MHA.")
S[25] = dict(raw=r"""-> The river Seine flows through the heart of Paris, the capital of France.
-> It rises in Burgundy and flows about 775 km into the English Channel at Le Havre.
-> Many famous Paris landmarks, such as Notre-Dame and the Eiffel Tower, stand on or near its banks.
-> The Loire is France's longest river but does not pass through Paris.
-> The Amazon flows in South America and the Danube in central and eastern Europe.
## Exam Facts
-> The Danube passes through four capitals: Vienna, Bratislava, Budapest and Belgrade.
-> The Thames flows through London and the Tiber through Rome.""", trick=r"Paris → Seine; London → Thames; Rome → Tiber.")
S[26] = dict(raw=r"""-> Article 75(1) says the Prime Minister shall be appointed by the President.
-> The other ministers are appointed by the President on the advice of the Prime Minister.
-> Article 75(3) makes the Council of Ministers collectively responsible to the Lok Sabha.
-> Article 72 is the President's power of pardon; Article 79 creates Parliament.
-> Article 87(1) is the President's special address to Parliament.
## Exam Facts
-> Article 74 says there shall be a Council of Ministers headed by the PM to aid and advise the President.
-> The 91st Amendment (2003) limits the size of the Council of Ministers to 15% of the Lok Sabha's strength.""", trick=r"Article 75(1) → PM appointed by the President.")
S[27] = dict(raw=r"""-> LinkedIn is a social network built for professional networking and careers.
-> Users create profiles like a résumé, connect with colleagues and look for jobs.
-> Recruiters use it to search for candidates and post openings.
-> It was launched in 2003 and has been owned by Microsoft since 2016.
-> Instagram and Snapchat focus on photos and short videos, and Facebook on personal social networking.
## Exam Facts
-> Instagram and WhatsApp are owned by Meta (formerly Facebook Inc.).
-> Microsoft bought LinkedIn for about \( 26.2 \) billion US dollars.""", trick=r"Professional networking and jobs → LinkedIn.")
S[28] = dict(raw=r"""-> Greenhouse gases such as carbon dioxide, methane and nitrous oxide trap heat in the atmosphere.
-> Extra emissions from burning fuel, industry and farming strengthen this greenhouse effect.
-> The result is a rise in the Earth's average temperature, called global warming.
-> Ozone depletion is caused mainly by CFCs, and acid rain by sulphur dioxide and nitrogen oxides.
-> Deforestation is a human activity that adds to warming, not a result of greenhouse gases.
## Exam Facts
-> The Paris Agreement (2015) aims to keep warming well below \( 2^{\circ}\mathrm{C} \) and to try for \( 1.5^{\circ}\mathrm{C} \).
-> The Montreal Protocol (1987) phases out ozone-depleting substances.""", trick=r"Greenhouse gases → trapped heat → global warming.")
S[29] = dict(raw=r"""-> The Fourth Schedule allocates Rajya Sabha seats to the States and Union Territories.
-> Seats are given roughly in proportion to population, so Uttar Pradesh has the most (31).
-> The Rajya Sabha can have at most 250 members: 238 elected and 12 nominated by the President.
-> The Fifth Schedule is about Scheduled Areas, the Ninth protects certain land laws, and the Tenth is the anti-defection law.
-> So only the Fourth Schedule deals with Rajya Sabha seat allocation.
## Exam Facts
-> The Constitution has 12 Schedules; the Eighth lists the 22 official languages.
-> Article 80 lays down the composition of the Rajya Sabha.""", trick=r"Fourth Schedule → Rajya Sabha seats; Tenth → anti-defection.")
S[30] = dict(raw=r"""-> The Lascaux Caves are in the Dordogne region of south-western France.
-> They hold famous Palaeolithic paintings of horses, bulls and deer, about 17,000 years old.
-> They were found in 1940 by four teenagers.
-> The original caves were closed to the public in 1963 to protect the paintings; replicas are open instead.
-> They are a UNESCO World Heritage Site with the other Vézère Valley caves (listed 1979).
## Exam Facts
-> Altamira in Spain is another famous Stone Age painted cave.
-> In India, the Bhimbetka rock shelters (Madhya Pradesh) have prehistoric paintings and are a UNESCO site.""", trick=r"Lascaux → France; Altamira → Spain; Bhimbetka → India.")
S[31] = dict(raw=r"""-> Madhubani or Mithila painting comes from the Mithila region of Bihar.
-> It was traditionally painted by women on walls and floors for festivals and weddings.
-> It uses natural colours, bold outlines and no empty space, often with gods, nature and fish.
-> It received a GI (Geographical Indication) tag in 2007.
-> Uttar Pradesh, Jharkhand and West Bengal are not its home.
## Exam Facts
-> Sita Devi and Ganga Devi are famous Madhubani artists; Dulari Devi received the Padma Shri in 2021.
-> Other Bihar art forms include Manjusha and Tikuli painting.""", trick=r"Madhubani → Mithila → Bihar.")
S[32] = dict(raw=r"""-> George Eastman invented the first Kodak camera, sold from 1888.
-> It came loaded with roll film for 100 pictures.
-> Its slogan was "You press the button, we do the rest" — the whole camera went back to the company for developing.
-> It made photography simple enough for ordinary people.
-> Graham Bell is linked to the telephone and Edison to the phonograph and electric bulb; "George Marthon" is not a known inventor.
## Exam Facts
-> Eastman founded the Eastman Kodak Company in Rochester, New York.
-> The Brownie camera (1900) cost one dollar and made photography even more popular.""", trick=r"Kodak 1888 → George Eastman.")
S[33] = dict(raw=r"""-> The Earth behaves like a giant bar magnet with a magnetic field around it.
-> A compass needle is a small magnet free to turn.
-> Its north pole is pulled toward the Earth's magnetic south pole, which lies near the geographic North Pole.
-> So the needle lines up north–south along the Earth's magnetic field.
-> Gravity, nuclear force and friction do not set the direction of a compass needle.
## Exam Facts
-> The angle between true north and magnetic north is called magnetic declination.
-> William Gilbert explained in 1600 that the Earth itself is a magnet.""", trick=r"Compass needle follows the Earth's magnetic field.")
S[34] = dict(raw=r"""-> National Startup Day is celebrated every year on 16 January.
-> It was announced by Prime Minister Narendra Modi in January 2022.
-> The date marks the anniversary of the Startup India initiative launched on 16 January 2016.
-> The day celebrates young entrepreneurs and the startup culture of India.
-> 10 January is World Hindi Day; 17 and 18 February are not linked to startups.
## Exam Facts
-> DPIIT (Department for Promotion of Industry and Internal Trade) recognises startups under Startup India.
-> National Youth Day is 12 January, Swami Vivekananda's birthday.""", trick=r"Startup India launched 16 January 2016 → National Startup Day 16 January.")
S[35] = dict(raw=r"""-> "It's All in the Planets" (2016) is a novel by Preeti Shenoy.
-> It explores love, fate and relationships through characters who believe in astrology.
-> Preeti Shenoy is a best-selling Indian author whose first book was "34 Bubblegums and Candies".
-> Her other novels include "Life Is What You Make It" and "The Secret Wish List".
-> Shashi Tharoor, Sudha Murty and V. S. Naipaul did not write this book.
## Exam Facts
-> Preeti Shenoy was named among Forbes India's most influential celebrities in 2013.
-> Sudha Murty wrote "Wise and Otherwise" and "Gently Falls the Bakula".""", trick=r"It's All in the Planets → Preeti Shenoy.")
S[36] = dict(raw=r"""-> Arunachal Pradesh shares borders with Bhutan (west), China (north) and Myanmar (east).
-> So it is the only option bordering both Myanmar and Bhutan.
-> Himachal Pradesh borders China, Andhra Pradesh has no international border, and Uttar Pradesh borders Nepal.
-> Sikkim, West Bengal and Assam also border Bhutan, but none of them is in the options.
-> Mizoram, Manipur and Nagaland border Myanmar.
## Exam Facts
-> Arunachal Pradesh is the largest state in North-East India by area; its capital is Itanagar.
-> The McMahon Line marks the India–China boundary in Arunachal Pradesh.""", trick=r"Bhutan + Myanmar + China → Arunachal Pradesh.")
S[37] = dict(raw=r"""-> Dhokra is a non-ferrous metal casting craft that uses the lost-wax (cire perdue) technique.
-> A clay core is covered with a wax model, then coated again with clay.
-> When heated, the wax melts and runs out ("is lost"), and molten brass or bronze is poured into the space.
-> The famous Dancing Girl bronze of Mohenjo-daro was made by this method.
-> It is practised by tribal artisans in West Bengal, Odisha, Jharkhand, Chhattisgarh and Madhya Pradesh.
## Exam Facts
-> Bengal Dokra (Bankura) has a GI tag.
-> Chola bronzes of South India were also cast by the lost-wax method.""", trick=r"Dhokra → lost-wax casting → Dancing Girl of Mohenjo-daro.")
S[38] = dict(raw=r"""-> Panini wrote the Ashtadhyayi, the foundational grammar of Sanskrit.
-> "Ashtadhyayi" means "eight chapters"; it has about 4,000 sutras (rules).
-> Panini is generally dated to around the 5th–4th century BCE.
-> Harshacharita is by Banabhatta, Vikramorvashi by Kalidasa and Natyashastra by Bharata Muni.
-> So only the Ashtadhyayi is Panini's work.
## Exam Facts
-> Patanjali wrote the Mahabhashya, a commentary on the Ashtadhyayi.
-> Panini is linked with Gandhara, near present-day Pakistan.""", trick=r"Panini → Ashtadhyayi (8 chapters of grammar).")
S[39] = dict(raw=r"""-> Chlorophyll is the green pigment of plants, found in chloroplasts.
-> It absorbs mainly red and blue light and reflects green, so leaves look green.
-> It traps light energy for photosynthesis.
-> Carotene (orange) and xanthophyll (yellow) are accessory pigments.
-> Haemoglobin is the red pigment in human blood, not in plants.
## Exam Facts
-> A chlorophyll molecule has magnesium at its centre; haemoglobin has iron.
-> Leaves turn yellow in autumn because chlorophyll breaks down and carotenoids show.""", trick=r"Green plants → chlorophyll (Mg); red blood → haemoglobin (Fe).")
S[40] = dict(raw=r"""-> Ballia district in eastern Uttar Pradesh is divided into 6 tehsils.
-> They are Ballia (Sadar), Bansdih, Rasra, Sikandarpur, Belthara Road and Bairia.
-> Ballia lies in the Azamgarh division, at the meeting of the Ganga and Ghaghara rivers.
-> It is called "Baghi Ballia" for its 1942 revolt during the Quit India Movement.
-> 4, 5 and 7 are not the correct count.
## Exam Facts
-> Chittu Pandey led the 1942 uprising, when Ballia briefly declared itself independent.
-> Freedom fighter Mangal Pandey and former Prime Minister Chandra Shekhar were from Ballia.""", trick=r"Ballia → 6 tehsils → Baghi Ballia (1942).")
S[41] = dict(raw=r"""-> The Battle of Plassey was fought on 23 June 1757.
-> It was between the British East India Company under Robert Clive and Siraj-ud-Daulah, the Nawab of Bengal.
-> Mir Jafar, the Nawab's commander, betrayed him, and the Company won.
-> The victory began British political power in India.
-> Allauddin Khilji and Chandragupta Maurya lived centuries earlier, and the Nawab of Hyderabad was not involved.
## Exam Facts
-> The Battle of Buxar (1764) followed; the Treaty of Allahabad (1765) gave the Company the Diwani of Bengal, Bihar and Odisha.
-> Plassey (Palashi) is in Nadia district of West Bengal.""", trick=r"Plassey 1757 → Clive vs Siraj-ud-Daulah (Nawab of Bengal).")
S[42] = dict(raw=r"""-> India's nuclear power programme has 3 stages, planned by Homi J. Bhabha in the 1950s.
-> Stage 1 uses natural uranium in Pressurised Heavy Water Reactors (PHWRs).
-> Stage 2 uses plutonium in Fast Breeder Reactors to breed more fuel.
-> Stage 3 aims to use thorium, of which India has large reserves.
-> One, four or five stages is not the plan.
## Exam Facts
-> The Prototype Fast Breeder Reactor (PFBR) is at Kalpakkam, Tamil Nadu.
-> Tarapur (Maharashtra, 1969) was India's first nuclear power station.""", trick=r"3 stages: natural uranium → plutonium (fast breeder) → thorium.")
