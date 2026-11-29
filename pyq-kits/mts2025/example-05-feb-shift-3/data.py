META = dict(prefix='ssc-mts-2025-05-feb-shift-3', paper='SSC MTS 2025 Feb 05 Shift 3 (held on 05 Feb 2026)',
            date='05/02/2026', shift=3, dd='05', mon='Feb', year=2025, src='05-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {5: 'stem', 6: 'stem', 19: 'stem', 20: 'stem', 30: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF picture; the rest are black/white rasters
# of the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes)
FIGSRC = {
    5: ('pie_deg', [('A', 72), ('B', 144), ('C', 108), ('D', 12), ('E', 24)], 'Students (in degrees)'),
    6: ('bar', [('A', 120), ('B', 150), ('C', 100), ('D', 180), ('E', 130)], 'Number of pens sold'),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    30: ('png', 'raw/q30_stem.png', ['raw/q30_opt1.png', 'raw/q30_opt2.png', 'raw/q30_opt3.png', 'raw/q30_opt4.png']),
}

FB = '[FIGURE-BASED] '
FO = ['(figure 1)', '(figure 2)', '(figure 3)', '(figure 4)']
EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
LNC = ('Select the option that is related to the first letter-number cluster in the same way as the fourth letter-number cluster is '
       'related to the third letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.')
DICT = 'Arrange the given words in the sequence in which they occur in the dictionary.'
FIGAN = ('Two figures given on the left side of (::) are related with some logic/rule/relation. Select the missing figure on the '
         'right side of (::) from the given alternatives based on the same logic/rule/relation.')
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed '
      'in the first and last positions respectively. The other four sentences between the first and last sentences are jumbled up '
      'and are numbered A, B, C, and D. Rearrange the jumbled sentences in a logical sequence keeping the unity and coherence of the '
      'paragraph intact. Choose the correct alternative that best describes the sequence.')
PREP = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.'
OWS = 'Choose the most suitable one-word substitution for the following.'
ERR = ('In the given question, a sentence is divided into four parts and given in the alternatives (A), (B), (C) and (D). There is an '
       'error in one part. Choose the alternative containing that part of the sentence that has the error.')
SPELL = ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in '
         'the given sentence is already correct, choose the option ‘No replacement required’.')
IMP = ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the '
       'sentence. In case Options A, B and C do not improve the sentence, choose Option D ‘No improvement required’.')

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Climate change has come to define the twenty-first century, and not merely as an environmental issue. It is equally a "
                "social and ethical challenge. Scientific evidence makes it clear that human activity lies at the heart of rising global "
                "temperatures. Yet the effects of this crisis are far from evenly shared. Communities that have contributed least to "
                "greenhouse gas emissions often suffer the most—through displacement, food insecurity, and the erosion of livelihoods. "
                "This uneven burden brings questions of climate justice and global responsibility to the forefront. Progress, however, "
                "remains slow.[BR]Political hesitation and strong economic interests still slow down real action, which leads to public "
                "frustration and less trust in the institutions meant to handle the crisis. Because of this, we cannot rely only on "
                "technology to solve climate change. We need a shared moral commitment, policies that include everyone and are fair, and "
                "a major change in development priorities so that long-term sustainability comes before short-term profits.")

T = {
 1: (EXPR + '\\( (93 + 14) - 56 \\times 2 + 33 + 15 = ? \\)', ['43', '38', '35', '41']),
 2: (EXPR + '\\( 55 + 61 - 43 + (28 + 19) \\times 2 - 57 = ? \\)', ['111', '113', '110', '117']),
 3: (EXPR + '\\( 74 - 48 + 39 \\text{ of } 2 + 27 \\div 3 - (18 \\times 1) + 16 = ? \\)', ['122', '124', '111', '128']),
 4: (EXPR + '\\( 76 + 41 - 24 + 38 \\div 2 + (27 \\text{ of } 1) - 36 = ? \\)', ['119', '121', '103', '108']),
 5: (FB + 'The pie chart given below shows the number of students studying in 5 sections of a class. The data is presented in terms of degrees. The total number of students studying in sections C and D = 400.||The number of students studying in section E is what per cent of the number of students studying in section D?',
     ['200%', '100%', '50%', '150%']),
 6: (FB + 'The bar graph given below shows the number of pens sold by five given shops.||Which shop has sold the maximum number of pens?',
     ['D', 'C', 'A', 'E']),
 7: ('A, B and C can do a job in 12, 15 and 20 days, respectively. All three work together for 4 days. Then A leaves; B and C continue, but at only \\( \\dfrac{3}{4} \\) of their normal daily hours. How many more days are needed to finish the job?',
     ['\\( 2\\dfrac{1}{7} \\) days', '\\( 2\\dfrac{2}{7} \\) days', '\\( 3\\dfrac{1}{7} \\) days', '\\( 3\\dfrac{3}{7} \\) days']),
 8: ('In an election, there were only two candidates. One of the candidates secured 30% of the votes and was defeated by the other candidate by 3,65,104 votes. What is the total number of votes polled?',
     ['911760', '914760', '912760', '913760']),
 9: ('A lender lends ₹10,000 at 8% per annum simple interest for \\( t \\) years and then lends an additional ₹5,000 at 12% per annum simple interest for the same period \\( t \\). If the total simple interest at the end of \\( t \\) years is ₹5,400, find \\( t \\) (in years).',
     ['3.46 years', '4.46 years', '3.86 years', '4.86 years']),
 10: ('A man borrowed ₹18,000 at 10% per annum simple interest. After 3 years, he repaid the borrowed money along with the interest by giving a motorcycle worth ₹12,000 and the remaining in cash. Find the amount of cash he paid.',
      ['₹11,600', '₹12,000', '₹11,400', '₹11,000']),
 11: ('Manju sold a scooty with a tagged price of ₹1,25,000. After applying a trade concession, the final transaction value became ₹70,000. Calculate the percentage discount given on the marked price.',
      ['42%', '44%', '43%', '46%']),
 12: ('A trader buys an article at ₹3,500 and marks it up by 35%. He gives two successive discounts of 20% and 10%. What is his net profit or loss percentage?',
      ['Profit of 2.8%', 'Profit of 3.8%', 'Loss of 2.8%', 'Loss of 3.8%']),
 13: ('Two cars start from the same point at the same time, moving in the same direction. The first car travels at 60 km/h, and the second car at 90 km/h. After how much time will they be 45 km apart?',
      ['1 hour', '2 hours', '1 hour 15 minutes', '1 hour 30 minutes']),
 14: ('Two cyclists start at the same time from towns A and B, which are 210 km apart, and travel towards each other. The cyclist from A rides at 28 km/h, and the cyclist from B rides at 32 km/h. Find the time (in hours) taken by the cyclist from B to reach town A after meeting.',
      ['3.06 hours', '4.06 hours', '3.45 hours', '4.45 hours']),
 15: ('Two cyclists start from two towns, A and B, which are 180 km apart, and move towards each other. The cyclist from A rides at 40 km/h, while the cyclist from B rides at 50 km/h. However, the cyclist from A starts 45 minutes earlier. Find the time (in hours, rounded to two decimals) after A’s start when they meet.',
      ['2.20 h', '3.20 h', '2.42 h', '3.42 h']),
 16: (EXPR + '\\( 99\\dfrac{1}{5} + 99\\dfrac{4}{5} + 90\\dfrac{1}{5} = ? \\)',
      ['\\( 289\\dfrac{1}{5} \\)', '\\( 288\\dfrac{1}{5} \\)', '\\( 289\\dfrac{4}{5} \\)', '\\( 287\\dfrac{6}{5} \\)']),
 17: (EXPR + '\\( \\dfrac{(3.5)^3 - (0.5)^3 - 8.75}{(3.5)^2 - (0.5)^2 - 3.5} = ? \\)', ['5', '4', '5.125', '4.25']),
 18: (EXPR + '\\( \\sqrt{10.89} + \\sqrt{0.1089} + \\sqrt{0.001089} + \\sqrt{0.00001089} + \\sqrt{0.0000001089} = ? \\)',
      ['3.66665', '3.6663', '3.66663', '3.6661']),
 19: (FB + 'In the given figure, angle BCD = 155 degrees and angle ABC = 85 degrees. What is the value (in degrees) of angle BAC?',
      ['85', '70', '75', '80']),
 20: (FB + 'In the given figure, angle PSQ = 125 degrees and angle PRT = 110 degrees. What is the value (in degrees) of angle SPR?',
      ['45', '35', '40', '55']),
 21: (SER + '||−513, −506, ?, −492, −485, −478, −471, −464', ['−497', '−495', '−502', '−499']),
 22: (SER + '||?, 50, 148, 294, 880, 1758, 5272, 10542', ['29', '30', '28', '26']),
 23: (SER + '||O, V, C, J, Q, ?, E, L', ['Y', 'X', 'V', 'Z']),
 24: (SER + '||T, ?, Z, C, F, I, L, O', ['W', 'X', 'U', 'V']),
 25: ('If the month of November 2026 started on Friday, then which date will be the first Saturday of May 2027?', ['5', '6', '4', '3']),
 26: ('A person was born on 21 September 2018. What day of the week will it be on his 11th birthday?', ['Saturday', 'Sunday', 'Friday', 'Thursday']),
 27: ('5 girls A, B, C, D and E are sitting in a row facing north (not necessarily in the same order). Only E is to the left of D. Only C is to the right of A.||Who is in the middle of the row?',
      ['B', 'A', 'D', 'E']),
 28: ('5 persons A, B, C, D and E are sitting in a row facing north (not necessarily in the same order). C is at the third position from the right end of the row. A is fourth to the left of E. D is to the right of B.||What is the position of D from the left end of the row?',
      ['Second', 'Fourth', 'Third', 'Fifth']),
 29: ('7 boys A, B, C, D, X, Y and Z are sitting around a circular table facing towards the centre (not necessarily in the same order). B is not the immediate neighbour of X. C is fifth to the left of D. C is the immediate neighbour of B and Y. A is the immediate neighbour of Z and D.||Who is sitting fourth to the left of B?',
      ['Z', 'X', 'Y', 'C']),
 30: (FB + FIGAN, FO),
 31: (LNC + '[BR]' + NOTE + '||\\( \\text{AD120} : ? :: \\text{BK220} : \\text{DN720} :: \\text{DL170} : \\text{FO670} \\)',
      ['CG600', 'CG620', 'GC520', 'GD420']),
 32: (LNC + '[BR]' + NOTE + '||\\( \\text{AL400} : ? :: \\text{BM520} : \\text{IJ700} :: \\text{EK710} : \\text{LH890} \\)',
      ['JI620', 'HI580', 'IH580', 'HJ620']),
 33: (DICT + '||1. Finger[BR]2. Fine[BR]3. Finite[BR]4. Five[BR]5. Firm', ['12345', '23145', '12354', '21354']),
 34: (DICT + '||1. Epidemic[BR]2. Epic[BR]3. Episode[BR]4. Episcopal[BR]5. Epidermis', ['21345', '21543', '12354', '13254']),
 35: (DICT + '||1. Voltage[BR]2. Voluble[BR]3. Volt[BR]4. Volley[BR]5. Volume', ['34125', '43125', '34152', '43512']),
 36: ('Select the option that is related to the fourth number in the same way as the first number is related to the second number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( 276 : 506 :: ? : 483 :: 145 : 375 \\)',
      ['249', '258', '247', '253']),
 37: ('Select the option that is related to the fifth number in the same way as the second number is related to the first number and the fourth number is related to the third number.[BR]' + NOTE + '||\\( 9 : 1331 :: 13 : 3375 :: 19 : ? \\)',
      ['9261', '6859', '5836', '8000']),
 38: ('In a certain code language, ‘human react space’ is coded as ‘pa ps tq’ and ‘space has possibilities’ is coded as ‘tq tm pm’. How will ‘space’ be coded in that code language?',
      ['tq', 'pm', 'pa', 'ps']),
 39: ('In a certain code language, ‘RAGE’ is coded as ‘76’ and ‘POINT’ is coded as ‘60’. How will ‘TAIL’ be coded in that code language?',
      ['62', '65', '68', '64']),
 40: (SER + '||ZUY8, WQT12, ?, QIJ27, NEE40.5', ['SMO22', 'TMO18', 'TNO20', 'OMT18']),
 41: ('What is the approximate time period of the second phase of the Green Revolution in India?',
      ['mid-1970s to mid-1980s', 'mid-1980s to mid-1990s', 'mid-1970s to mid-1990s', 'mid-1950s to mid-1960s']),
 42: ('In India, as per the Industrial Policy Resolution 1956, the second category consisted of industries in which the ______.',
      ['private sector could supplement the efforts of public sector', 'only foreign private sector would be entertained',
       'public sector units had no role', 'private sector had sole authority to start new units']),
 43: ('Ionosphere is a part of the _______.', ['Troposphere', 'Stratosphere', 'Thermosphere', 'Exosphere']),
 44: ('Which of the following is INCORRECT about the stratosphere?',
      ['The stratosphere extends up to a height of 50 km.', 'It lies below the troposphere.',
       'This layer is almost free from clouds and associated weather phenomena, making conditions most ideal for flying aeroplanes.',
       'The ozone layer is found in this layer of the atmosphere.']),
 45: ('In humans, rings of cartilage are present in the ___.', ['stomach', 'mouth', 'ear', 'throat']),
 46: ('The Guptas issued a large number of gold coins called ______.', ['Dinaras', 'Tanka', 'Jital', 'Tamrarupa']),
 47: ('Which of the following was NOT a reason for Magadha’s dominance over the other Mahajanapadas?',
      ['Fertile river plains', 'Natural fortifications', 'Rich iron deposits', 'Access to the Arabian Sea']),
 48: ('What name did ancient Chinese texts use for India?', ['Bharat', 'Indica', 'Yintu', 'Sindhu']),
 49: ('‘Loor’ is a popular dance of which of the following Indian states?', ['Haryana', 'Goa', 'Sikkim', 'Kerala']),
 50: ('Which theme is portrayed in the ‘Shikaar Nritya’ folk dance of Gujarat?',
      ['A farming ritual', 'Rain invocation', 'A wedding ceremony', 'Recreation of a hunting scene']),
 51: ('______ is present at the growing tips of stems and roots and increases the length of the stem and the root.',
      ['Apical meristem', 'Parenchyma tissue', 'Intercalary meristem', 'Lateral meristem']),
 52: ('In which part of the plant is the intercalary meristem typically located?',
      ['At the root tip', 'Near the node', 'In the leaves', 'At the base of the flower']),
 53: ('In which Indian state is ‘Syalde Bikhauti Mela’ celebrated?', ['Goa', 'Gujarat', 'Uttarakhand', 'Andhra Pradesh']),
 54: ('‘Chandanakuda Mahotsavam’ in Kerala is a festival celebrated in a _______.', ['temple', 'church', 'masjid', 'Buddhist monastery']),
 55: ('‘Burrakatha’, a traditional ballad that primarily narrates mythological stories, is a folk art of which Indian state?',
      ['Kerala', 'Bihar', 'Madhya Pradesh', 'Andhra Pradesh']),
 56: ('Why do people sprinkle water on roofs or open ground after a hot sunny day?',
      ['To increase the temperature of the surface.', 'To help water absorb the heat.',
       'To utilize the large latent heat of vaporisation of water for cooling.', 'To make the surface more slippery.']),
 57: ('Which of the following language families is the most spoken in India?', ['Indo-European', 'Dravidian', 'Tibeto-Burmese', 'Austro-Asiatic']),
 58: ('What substances were used in the head of early matches to initiate combustion?[BR]I. Antimony trisulphide[BR]II. Potassium chlorate[BR]III. White phosphorus',
      ['Only I and II', 'Only II and III', 'Only I and III', 'I, II and III']),
 59: ('Which of the following is the main tool of monetary policy of the Reserve Bank of India?[BR]I. Reverse repo operations[BR]II. Transfer payments',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 60: ('In 2019, a new ₹20 coin was announced in the budget. The shape of this coin is a ______ edged polygon.', ['12', '10', '20', '6']),
 61: ('The principal minerals produced in _______ are Gold Ore, Iron Ore, Limestone, Manganese Ore, Minor Mineral, and Vermiculite.',
      ['Andhra Pradesh', 'Gujarat', 'Assam', 'Rajasthan']),
 62: ('Who is the author of the book ‘My Dateless Diary’, which is based on the interactions with Americans?',
      ['R.K. Narayan', 'Ruskin Bond', 'Mulk Raj Anand', 'Khushwant Singh']),
 63: ('Which structure in Fatehpur Sikri is considered the most imposing gateway in the world?',
      ['Jama Masjid', 'Dewan-i-Khas', 'Panch Mahal', 'Buland Darwaja']),
 64: ('Which of the following is NOT a way by which insect pests attack plants?',
      ['They cut the root, stem and leaf', 'They suck the cell sap from various parts of the plant', 'They bore into stem and fruits',
       'They help in nitrogen fixation']),
 65: ('Daskathia is a form of ballad singing prevalent in ______.', ['Punjab', 'Tamil Nadu', 'Maharashtra', 'Odisha']),
 66: ('Which of the idioms given in the alternatives has the following meaning?||Indicate an opinion by being present or absent.',
      ['Vote with one’s pocketbook', 'Vote into law', 'Vote with one’s feet', 'Vote with one’s wallet']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Tout de suite',
      ['Slowly', 'Later', 'After the case is over', 'Immediately']),
 68: (SPELL + '||The country’s <u>hegemoney</u> in the region was challenged by the rising power of its neighbour.',
      ['hegemony', 'hagemony', 'heggemony', 'No replacement required']),
 69: (SPELL + '||Her <u>histronic</u> reaction to the minor criticism made the situation feel much more dramatic.',
      ['histranic', 'histrionic', 'histrianic', 'No replacement required']),
 70: ('Choose the correct synonym of the underlined word.||The company invested a <u>considerable</u> amount of money in the new project.',
      ['Tiny', 'Significant', 'Limited', 'Differentiate']),
 71: ('Match the word with its closest synonym.||Word: Amusement', ['Boredom', 'Entertainment', 'Anger', 'Confusion']),
 72: ('Choose the word that is most opposite in meaning to ‘concentrate’.', ['Focus', 'Consolidate', 'Assemble', 'Disperse']),
 73: ('Choose the word that is most opposite in meaning to ‘colorful’.', ['Vivid', 'Monochrome', 'Radiant', 'Vibrant']),
 74: ('Choose the word that is the antonym of ‘Glanced’.', ['Peeked', 'Stared', 'Skimmed', 'Peeped']),
 75: (OWS + '||A government ruled by military.', ['Dictatorship', 'Aristocracy', 'Theocracy', 'Junta']),
 76: (OWS + '||A person who studies fossils.', ['Archaeologist', 'Palaeontologist', 'Geologist', 'Historian']),
 77: (ERR + '||The poet longed over the bygone days and mused over the time spent with friends and relatives.',
      ['The poet longed over the', 'bygone days and mused over the', 'time spent with', 'friends and relatives.']),
 78: (ERR + '||It was rude about the professor’s daughter to have rejected the red rose which was being given by the young student.',
      ['It was rude about the', 'professor’s daughter to have', 'rejected the red rose which was', 'being given by the young student.']),
 79: (PREP + '||The teacher is competent ________ grammar.', ['of', 'in', 'on', 'about']),
 80: (PREP + '||The young man agreed _______ the proposal of the officer.', ['on', 'with', 'in', 'to']),
 81: (PREP + '||Sirisa balked ________ cleaning the bathroom floor.', ['in', 'for', 'against', 'at']),
 82: (PJ + '||S1. Odette continued to look out of the window.[BR]A. It fell near the feet of the singer who, raising his eyes and seeing the fair hair of the girl, kissed the sprig and turned away, though he stopped at every step to look back.[BR]B. She gave thanks to heaven, she knew not why; she felt happy, though she did not suspect the reason of her happiness.[BR]C. She let slip the flower from her hand, still wet with her tears.[BR]D. After he had disappeared, Odette went to her prie-dieu and prayed a long time.[BR]S2. And that night she dreamed a beautiful dream.',
      ['CADB', 'DACB', 'ACBD', 'CBDA']),
 83: (PJ + '||S1. Thereupon Saidjah tore a piece off his much-worn blue turban and gave it to Adinda to keep as a pledge and then left her and Badoer.[BR]A. He had never before seen the like.[BR]B. He walked many days, passing through Rankas-Belong, not yet capital of Lebak, through Warong-Goonoong, the home of the Assistant Resident, and the next day he came to Pamarangand, which lies in a garden.[BR]C. He remained there a day, because he was tired, but in the coolness of the night he went his way, and the following day arrived at Tangerang.[BR]D. The day after, he came to Serang and was astonished at the magnificence and size of the place, and the number of tiled stone houses.[BR]S2. There he bathed in the river and rested at the home of an acquaintance of his father’s who showed him how to make straw hats like those from Manila.',
      ['CABD', 'ABDC', 'BDAC', 'DACB']),
 84: (IMP + '||After reviewing the proposal, <u>the team decided to proceed forward with the project</u>, confident that it would meet the company’s goals.',
      ['the team decided to proceed forth with the project', 'the team decided to proceed with the project',
       'the team decided to proceed onward with the project', 'No improvement required']),
 85: (IMP + '||Since the people who gave me a ride decided to leave the concert early, <u>so I had to take a bus home</u>.',
      ['so I had taken a bus home', 'I had to take a bus home', 'so I had to get a bus home', 'No improvement required']),
 86: ('Why is climate change considered more than an environmental issue?',
      ['It is also a social and ethical issue that affects justice and responsibility', 'It only affects ecosystems and does not impact human societies.',
       'It is just about scientific debates and technology.', 'It is only about economic growth and industrial development.']),
 87: ('Which communities suffer most from climate change impacts?',
      ['Wealthy nations with advanced technology', 'Those that contributed least to greenhouse gas emissions',
       'Industrialized countries with high carbon footprints', 'Urban populations in developed economies']),
 88: ('Name one of the major obstacles to advancing efforts to counter climate change.',
      ['A global unity and support for sustainability for all nations', 'Widespread adoption of renewable energy resources or ‘green’ technology',
       'Political hesitation and powerful economic interests that favor short-term gains',
       'Open government and climate policies that include everyone across all sectors']),
 89: ('According to the passage, what main change in development priorities is being suggested?',
      ['Making economic growth the top priority, even if it harms the environment', 'Increasing industrial growth to keep up with growing global consumer demand',
       'Letting technology replace ethical and social considerations altogether',
       'Focusing on long-term sustainability instead of short-term profits and economic interests']),
 90: ('Why can’t technology alone solve climate change?',
      ['Technology has no role in reducing emissions', 'Technology always increases carbon emissions',
       'It requires moral commitment, fair policies, and priority shifts', 'Innovation and sustainability cannot coexist']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Simplification — BODMAS', 4: 'Simplification — BODMAS',
 5: 'Data Interpretation — Pie Chart (Degrees)', 6: 'Data Interpretation — Bar Graph', 7: 'Time & Work — Reduced Efficiency',
 8: 'Percentage — Election', 9: 'Simple Interest — Two Loans', 10: 'Simple Interest — Amount', 11: 'Discount — Discount Per Cent',
 12: 'Discount — Mark-up and Successive Discounts', 13: 'Time, Speed & Distance — Relative Speed', 14: 'Time, Speed & Distance — Meeting Point',
 15: 'Time, Speed & Distance — Late Start', 16: 'Simplification — Mixed Fractions', 17: 'Simplification — Decimals', 18: 'Square Roots — Decimals',
 19: 'Geometry — Linear Pair and Angle Sum', 20: 'Geometry — Linear Pair and Angle Sum',
 21: 'Number Series', 22: 'Number Series', 23: 'Letter Series', 24: 'Letter Series', 25: 'Calendar — Dates', 26: 'Calendar — Day of a Date',
 27: 'Seating Arrangement — Linear', 28: 'Seating Arrangement — Linear', 29: 'Seating Arrangement — Circular', 30: 'Figure Analogy',
 31: 'Mixed Analogy — Letter-Number Clusters', 32: 'Mixed Analogy — Letter-Number Clusters', 33: 'Dictionary Order', 34: 'Dictionary Order',
 35: 'Dictionary Order', 36: 'Number Analogy', 37: 'Number Analogy', 38: 'Coding-Decoding — Word Codes', 39: 'Coding-Decoding — Letter Values',
 40: 'Alphanumeric Series',
 41: 'Economics — Green Revolution', 42: 'Economics — Industrial Policy Resolution 1956', 43: 'Geography — Layers of the Atmosphere',
 44: 'Geography — Layers of the Atmosphere', 45: 'Biology — Human Respiratory System', 46: 'Ancient History — Gupta Coins',
 47: 'Ancient History — Rise of Magadha', 48: 'Ancient History — Names of India', 49: 'Art & Culture — Folk Dances', 50: 'Art & Culture — Folk Dances',
 51: 'Biology — Plant Tissues', 52: 'Biology — Plant Tissues', 53: 'Art & Culture — Fairs and Festivals', 54: 'Art & Culture — Fairs and Festivals',
 55: 'Art & Culture — Folk Arts', 56: 'Physics — Latent Heat', 57: 'Geography — Language Families of India', 58: 'Chemistry — Matchstick',
 59: 'Economics — Monetary Policy', 60: 'Economics — Indian Coins', 61: 'Geography — Minerals of India', 62: 'Books & Authors',
 63: 'Medieval History — Mughal Architecture', 64: 'Biology — Crop Protection', 65: 'Art & Culture — Folk Arts',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Replacement', 69: 'Spelling — Replacement', 70: 'Synonyms', 71: 'Synonyms',
 72: 'Antonyms', 73: 'Antonyms', 74: 'Antonyms', 75: 'One Word Substitution', 76: 'One Word Substitution',
 77: 'Spot the Error — Prepositions', 78: 'Spot the Error — Prepositions', 79: 'Fill in the Blanks — Prepositions',
 80: 'Fill in the Blanks — Prepositions', 81: 'Fill in the Blanks — Prepositions', 82: 'Para Jumbles', 83: 'Para Jumbles',
 84: 'Sentence Improvement — Redundancy', 85: 'Sentence Improvement — Conjunctions',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.simplification', 4: 'quant.simplification',
 5: 'quant.data-interpretation', 6: 'quant.data-interpretation', 7: 'quant.time-work', 8: 'quant.percentage', 9: 'quant.simple-interest',
 10: 'quant.simple-interest', 11: 'quant.discount', 12: 'quant.discount', 13: 'quant.time-speed-distance', 14: 'quant.time-speed-distance',
 15: 'quant.time-speed-distance', 16: 'quant.simplification', 17: 'quant.simplification', 18: 'quant.square-cube-root',
 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.series', 24: 'reason.series', 25: 'reason.calendar-clock', 26: 'reason.calendar-clock',
 27: 'reason.seating-arrangement', 28: 'reason.seating-arrangement', 29: 'reason.seating-arrangement', 30: 'reason.figure-analogy',
 31: 'reason.analogy-mixed', 32: 'reason.analogy-mixed', 33: 'reason.word-formation', 34: 'reason.word-formation', 35: 'reason.word-formation',
 36: 'reason.analogy-number', 37: 'reason.analogy-number', 38: 'reason.coding-decoding', 39: 'reason.coding-decoding', 40: 'reason.series',
 41: 'ga.economics', 42: 'ga.economics', 43: 'ga.geography-world', 44: 'ga.geography-world', 45: 'ga.biology', 46: 'ga.history-ancient',
 47: 'ga.history-ancient', 48: 'ga.history-ancient', 49: 'ga.art-culture', 50: 'ga.art-culture', 51: 'ga.biology', 52: 'ga.biology',
 53: 'ga.art-culture', 54: 'ga.art-culture', 55: 'ga.art-culture', 56: 'ga.physics', 57: 'ga.geography-india', 58: 'ga.chemistry',
 59: 'ga.economics', 60: 'ga.economics', 61: 'ga.geography-india', 62: 'ga.static-books-authors', 63: 'ga.history-medieval',
 64: 'ga.biology', 65: 'ga.art-culture',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.synonyms', 71: 'eng.synonyms',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.antonyms', 75: 'eng.one-word', 76: 'eng.one-word',
 77: 'eng.error-spotting', 78: 'eng.error-spotting', 79: 'eng.fill-blanks', 80: 'eng.fill-blanks', 81: 'eng.fill-blanks',
 82: 'eng.para-jumbles', 83: 'eng.para-jumbles', 84: 'eng.sentence-improvement', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q5: pie chart redrawn from the Testbook PDF picture (A 72°, B 144°, C 108°, D 12°, E 24°); Q6: bar graph redrawn from the PDF picture (A 120, B 150, C 100, D 180, E 130)',
    'Q1–Q4, Q16–Q18: bare-expression stems given “Find the value of the following expression.”; Q16 mixed fractions, Q17 fraction with powers and Q18 square roots restored (the PDF text layer prints them flat)',
    'Q9, Q10: “Rs.” → ₹ and ₹ added to the bare amounts (5,400 and 12,000); Q60 “Rs. 20” → “₹20”',
    'Q26: “will be on his 11th birthday” → “will it be on his 11th birthday” (the paper gives no starting weekday; the solution works it out from the calendar)',
    'Q49, Q54, Q55: missing opening quote fixed; Q41, Q43, Q44, Q47, Q64, Q66: small grammar tidy-ups (articles, “aero planes” → “aeroplanes”, “Magadh’s” → “Magadha’s”)',
    'Q70: “bold word” → “underlined word” (the word “considerable” is underlined, as bold cannot be shown)',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
# Judge each question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or
# three steps, or a fact from the standard books; hard = long working, a trap, or a fact few candidates know.
DIFF = dict(easy=[1, 2, 3, 4, 6, 8, 10, 11, 13, 16, 19, 21, 24, 27, 33, 34, 35, 38, 46, 51, 63, 64, 70, 71, 76, 84, 86, 87, 90],
            hard=[7, 14, 15, 22, 26, 40, 41, 48, 50, 53, 54, 61, 66, 67, 81])
