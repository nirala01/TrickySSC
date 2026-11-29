META = dict(prefix='ssc-mts-2025-05-feb-shift-2', paper='SSC MTS 2025 Feb 05 Shift 2 (held on 05 Feb 2026)',
            date='05/02/2026', shift=2, dd='05', mon='Feb', year=2025, src='05-feb-s2')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {1: 'stem', 2: 'stem', 19: 'stem', 20: 'stem', 32: 'both', 33: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF picture; the rest are black/white rasters
# of the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes)
FIGSRC = {
    1: ('pie_pct', [('A', 20), ('B', 15), ('C', 5), ('D', 25), ('E', 35)], 'Production (in per cent)'),
    2: ('bar2', [('P', 100, 200), ('Q', 80, 120), ('R', 120, 150), ('S', 30, 100), ('T', 50, 100)], 'Number of persons',
        ('H1 (Doctors)', 'H2 (Nurses)')),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    32: ('png', 'raw/q32_stem.png', ['raw/q32_opt1.png', 'raw/q32_opt2.png', 'raw/q32_opt3.png', 'raw/q32_opt4.png']),
    33: ('png', 'raw/q33_stem.png', ['raw/q33_opt1.png', 'raw/q33_opt2.png', 'raw/q33_opt3.png', 'raw/q33_opt4.png']),
}

FB = '[FIGURE-BASED] '
FO = ['(figure 1)', '(figure 2)', '(figure 3)', '(figure 4)']
EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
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

PASSAGE = (86, 90)
PASSAGE_TEXT = ("The Choice-Based Credit System (CBCS) is a dynamic framework revolutionizing the landscape of higher education in India. "
                "Inspired by international educational models, CBCS empowers students with the autonomy to shape their academic journey "
                "according to their interests and aspirations. Unlike traditional education structures, CBCS offers a diverse array of "
                "courses, including interdisciplinary and skill-based ones, alongside core subjects. This system not only enhances the "
                "quality of education but also fosters holistic development by providing students with flexibility and customization "
                "options. As the Indian education system undergoes significant reforms under the New Education Policy (NEP), CBCS emerges "
                "as a pivotal tool recommended by the UGC to align with global standards.")

T = {
 1: (FB + 'The pie chart given below shows the production of 5 mobile brands. The data is presented in terms of per cent.||What is the ratio of the total production of A and B to the total production of D and E?',
     ['\\( 7 : 12 \\)', '\\( 11 : 12 \\)', '\\( 5 : 7 \\)', '\\( 7 : 9 \\)']),
 2: (FB + 'The bar graph given below shows the number of doctors (H1) and nurses (H2) in the given 5 hospitals.||What is the difference between the number of nurses and the number of doctors in hospital Q?',
     ['40', '50', '60', '70']),
 3: ('A and B can complete a work in 15 days and 20 days, respectively. They start together, but on every 3rd day B is absent. In how many days will the work be completed?',
     ['\\( 9\\dfrac{6}{7} \\) days', '20 days', '\\( 12\\dfrac{2}{3} \\) days', '30 days']),
 4: ('A car travels 60 km at \\( x \\) km/h, 90 km at \\( y \\) km/h and 120 km at \\( z \\) km/h. If the average speed is 60 km/h, \\( x = 30 \\) km/h and \\( y = 45 \\) km/h, find \\( z \\).',
     ['40 km/h', '140 km/h', '240 km/h', '340 km/h']),
 5: ('A car travels 60 km at 30 km/h, 90 km at 45 km/h and 150 km at \\( z \\) km/h. If the average speed is 60 km/h, find \\( z \\).',
     ['100 km/h', '150 km/h', '200 km/h', '250 km/h']),
 6: ('A shopkeeper sells a shirt for ₹1200 and incurs a loss of 40%. At what price (in ₹) should he sell the shirt to gain 10%?',
     ['2300', '2400', '2200', '2500']),
 7: ('A dealer professes to sell goods at a loss of 10% but uses a weight of 750 g instead of 1 kg. What is his real gain or loss percentage?',
     ['16.67% profit', '20% profit', '8% loss', '5% profit']),
 8: ('₹1250 is divided between A and B such that the ratio of the amount of A to the amount of B is \\( 12 : 13 \\). What are the amounts received by A and B?',
     ['₹600, ₹650', '₹500, ₹750', '₹550, ₹700', '₹450, ₹800']),
 9: ('Two numbers are in the ratio \\( 5 : 8 \\), and their HCF is 6. Find the numbers.',
     ['30, 48', '25, 40', '20, 32', '15, 24']),
 10: ('Two candidates appeared for an examination. The marks obtained by one candidate exceeded those of the other by 75. Moreover, his score was equivalent to 80% of the combined marks of both candidates. Determine the marks obtained by each candidate.',
      ['45 and 120', '55 and 130', '35 and 110', '25 and 100']),
 11: ('In an election, there were only two candidates. One of the candidates secured 40% of the votes and was defeated by the other candidate by 4,65,104 votes. What is the total number of votes polled?',
      ['23,25,520', '18,25,520', '24,25,520', '22,25,520']),
 12: ('A sum becomes ₹8,400 in 3 years and ₹9,600 in 5 years under simple interest. Find the principal and the annual rate (in % to 3 decimal places).',
      ['Principal = ₹6,600, Rate = 9.091%', 'Principal = ₹6,300, Rate = 10.000%', 'Principal = ₹7,200, Rate = 8.333%', 'Principal = ₹6,400, Rate = 9.375%']),
 13: ('A sum is divided into three parts in the ratio \\( 2 : 3 : 5 \\). These parts are invested for 4 years at 5% p.a., 6% p.a. and 8% p.a. simple interest respectively. If the total simple interest earned from all three investments after 4 years is ₹6,800, find the total sum invested.',
      ['₹22,500', '₹25,000', '₹27,500', '₹20,000']),
 14: ('Rohan sells a bed by giving a 65% discount on its list price. If instead, he had given only a 62% discount, the selling price would have been ₹6,000 more. What is the original marked price of the bed?',
      ['₹4,40,000', '₹3,20,000', '₹2,20,000', '₹2,00,000']),
 15: ('Manish sells a parcel of land for ₹2,20,000 after giving a rebate of 45% on its original listed price. What was the original valuation of the land before the rebate was applied?',
      ['₹3,00,000', '₹4,40,000', '₹4,00,000', '₹4,50,000']),
 16: ('The sides of a triangle are in the ratio \\( 3 : 4 : 5 \\), and its perimeter is 54 cm. Find the area.',
      ['71.5 cm²', '121.5 cm²', '151.5 cm²', '221.5 cm²']),
 17: ('In triangle ABC, AB = 15 cm, AC = 13 cm and \\( \\angle A = 90^\\circ \\). Find its area.',
      ['47.5 cm²', '97.5 cm²', '107.5 cm²', '121.5 cm²']),
 18: (EXPR + '\\( 10\\dfrac{2}{3} + 15\\dfrac{1}{3} - 4\\dfrac{1}{6} = ? \\)',
      ['\\( 21\\dfrac{5}{6} \\)', '\\( 22\\dfrac{1}{6} \\)', '\\( 26\\dfrac{1}{3} \\)', '\\( 20\\dfrac{4}{6} \\)']),
 19: (FB + 'In the given figure, what is the value (in degrees) of \\( (x + y + z) \\)?', ['135', '130', '140', '150']),
 20: (FB + 'In the given figure, AB is parallel to CD and PQ = QR. Angle BQS = 82 degrees. What is the value (in degrees) of angle PRQ?',
      ['82', '98', '92', '102']),
 21: (SER + '||264, 270, 276, 282, 288, 294, ?, 306', ['300', '298', '304', '302']),
 22: (SER + '||−39, −82, −168, −340, −684, ?, −2748, −5500', ['−1371', '−1368', '−1372', '−1376']),
 23: (SER + '||−72, −218, ?, −1970, −5912, −17738', ['−656', '−653', '−659', '−658']),
 24: (SER + '||M, T, A, H, ?, V, C, J', ['L', 'E', 'I', 'O']),
 25: (SER + '||CX, GB, MG, QK, WP, ?, GY, KC', ['AT', 'CT', 'BR', 'AS']),
 26: (SER + '||PP, NL, LH, JD, HZ, ?, DR, BN', ['GT', 'HV', 'FU', 'FV']),
 27: ('Select the option that is related to the second letter-cluster in the same way as the third letter-cluster is related to the fourth letter-cluster and the fifth letter-cluster is related to the sixth letter-cluster.||\\( ? : \\text{VI} :: \\text{DB} : \\text{BY} :: \\text{ZC} : \\text{XX} \\)',
      ['ZR', 'WS', 'XR', 'XO']),
 28: ('If the month of September 2025 started on Wednesday, then which date will be the first Monday of March 2026?', ['7', '2', '4', '5']),
 29: ('The calendar for the year 1995 will be the same as that of which of the following years?', ['2001', '2007', '2006', '2019']),
 30: ('5 persons A, B, C, D and E are sitting around a circular table facing towards the centre (not necessarily in the same order). Only one person is sitting between C and D when counted to the right of D. B is sitting second to the left of D. A is sitting to the immediate right of B.||Who is sitting second to the left of E?',
      ['A', 'B', 'D', 'C']),
 31: ('5 persons P, B, S, V and T are sitting in a row facing north (not necessarily in the same order). V and T are not immediate neighbours. There is only one person to the right of S. P and S are immediate neighbours. No one is sitting to the left of T. P is sitting next to B.||Who is sitting at the right end of the row?',
      ['S', 'V', 'P', 'B']),
 32: (FB + FIGAN, FO),
 33: (FB + FIGAN, FO),
 34: (DICT + '||1. Addition[BR]2. Additive[BR]3. Addiction[BR]4. Addictive[BR]5. Addict', ['35412', '53421', '35421', '53412']),
 35: (DICT + '||1. Adoption[BR]2. Adoptive[BR]3. Adopter[BR]4. Adopting[BR]5. Adopt', ['35421', '53421', '35412', '53412']),
 36: ('Select the option that is related to the second number in the same way as the third number is related to the fourth number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( ? : 5694 :: 3645 : 3598 :: 2739 : 2692 \\)',
      ['5737', '5747', '5741', '5738']),
 37: ('Select the option that is related to the sixth number in the same way as the first number is related to the second number and the third number is related to the fourth number.[BR]' + NOTE + '||\\( 4738 : 4771 :: 3927 : 3960 :: ? : 9025 \\)',
      ['8992', '8994', '8991', '8989']),
 38: ('In a certain code language, ‘denmark and supply theory’ is coded as ‘pm la sa tq’ and ‘theory come under economy’ is coded as ‘ls tq sn mq’. How will ‘theory’ be coded in that code language?',
      ['tq', 'sa', 'mq', 'ls']),
 39: (SER + '||KEY50, HBV75, EYS112.5, ?, YSM253.125', ['XPV169.80', 'BVP168.75', 'VPB169.75', 'PBU168.80']),
 40: (SER + '||MPL100, NRO200, ?, PVU800, QXX1600', ['OTR400', 'NTQ300', 'PSR500', 'OUS400']),
 41: ('In what form was the ‘Vetti’ tax collected during the Chola period?', ['Cash', 'Gold', 'Forced labour', 'Grain']),
 42: ('The ₹20 denomination note was introduced in India in which year?', ['1970', '1974', '1972', '1976']),
 43: ('Under the Zabt system of the Mughal empire, how was tax determined?',
      ['Based on land size alone', 'Based on crop yields, prices and area cultivated', 'Based on fixed percentage of the crop yield', 'Based on fixed annual amount per farmer']),
 44: ('Which of the following parts of the Indian Constitution deals with the Municipalities?', ['Part – IXA', 'Part – XIV', 'Part – XVII', 'Part – XII']),
 45: ('The sun rises about ______ hours earlier in the east (Arunachal Pradesh) than in the west (Gujarat).', ['one', 'two', 'three', 'four']),
 46: ('The longitudinal valley lying between the Lesser Himalaya and the Shiwaliks is known as _______.', ['duns', 'doabs', 'Jabs', 'Ranns']),
 47: ('What is the pressure of blood inside the artery of the human body during ventricular systole called?',
      ['Diastolic pressure', 'Venous pressure', 'Systolic pressure', 'Capillary pressure']),
 48: ('‘Vanji’, identified with present-day Karur in Tamil Nadu, was the capital of which dynasty?', ['Haryanka', 'Pallava', 'Chera', 'Rashtrakuta']),
 49: ('At the age of ____, Siddhartha Gautama asked to be driven through the city in a chariot, and for the first time in his life came across an old man, a sick man and a dead body.',
      ['42', '38', '33', '29']),
 50: ('‘Raibenshe’ is a dance form of which of the following Indian States/Union Territories?', ['Kerala', 'Puducherry', 'West Bengal', 'Maharashtra']),
 51: ('‘Theru Koothu’ is a traditional night-time theatre form of which Indian state?', ['Goa', 'Odisha', 'Tamil Nadu', 'Arunachal Pradesh']),
 52: ('Deo Deepawali celebrated in Bihar is celebrated to mark _______ nirvana.', ['Jesus Christ’s', 'Guru Nanak’s', 'Buddha’s', 'Mahavira’s']),
 53: ('In Gujarat, the ‘Rann Utsav’ is held in which region?', ['Kutch', 'Rajkot', 'Vadodara', 'Gandhinagar']),
 54: ('What happened to Bahadur Shah Zafar after the revolt of 1857 was put down by the British East India Company?',
      ['He was forced to leave the kingdom.', 'He was made a puppet ruler.', 'He was made the emperor again.', 'He voluntarily abdicated the throne.']),
 55: ('Venus is the _______ brightest object in the sky.', ['2nd', '3rd', '4th', '7th']),
 56: ('In which year was the Mahalwari system of land revenue introduced by the British in India?', ['1765', '1793', '1801', '1822']),
 57: ('‘Sanjha’, a melodious folk song usually sung by young girls in groups, is associated with which Indian state?',
      ['Kerala', 'Punjab', 'Telangana', 'Madhya Pradesh']),
 58: ('The raga ‘Sorathi’ derives its name from the region located in _______.', ['Punjab', 'Tripura', 'Gujarat', 'Jammu and Kashmir']),
 59: ('Why are the ceilings of concert halls, conference halls and cinema halls generally curved?',
      ['To ensure sound after reflection reaches all corners of the hall', 'To stop sound waves', 'To focus sound waves in one direction', 'To absorb sound waves']),
 60: ('The entire northern plains of India are made of ______ soil.', ['black', 'laterite', 'yellow', 'alluvial']),
 61: ('In the context of Balance of Payments, the current account records which of the following?',
      ['Foreign institutional investment', 'Foreign direct investment', 'External borrowings', 'Grants']),
 62: ('Who is the author of the book ‘Riot: A Novel’?', ['Shashi Tharoor', 'Samit Basu', 'Anita Nair', 'Shobha Rao']),
 63: ('Who is the author of the book ‘Joseph Anton: A Memoir’?', ['Kiran Desai', 'Chetan Bhagat', 'Salman Rushdie', 'Amit Chaudhuri']),
 64: ('Which of the following best describes Chennai’s architectural character?',
      ['Mughal domes and minarets', 'Rajput palaces', 'Buddhist stupas', 'British influence with cathedrals and tree-lined avenues']),
 65: ('What is the other name used for Ram Setu since the colonial era?', ['Alexander’s Passage', 'Adam’s Bridge', 'Marco’s Causeway', 'Columbus’ Crossing']),
 66: ('Which of the idioms given in the alternatives has the following meaning?||Barely in time; at the last moment.',
      ['Over the schedule', 'Under the wire', 'Under the minute hand', 'Over the clock']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||A fate worse than death.',
      ['A situation or experience that is very pleasant', 'A situation or experience that is very unpleasant',
       'A situation or experience that is very new', 'A situation or experience that is very common']),
 68: ('Choose the correctly spelt word from the given options.', ['Acquaintence', 'Aquaintance', 'Acuaintence', 'Acquaintance']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The political <u>imbraglio</u> that arose over the new law left everyone confused.',
      ['imbroglio', 'imbreglio', 'imbriglio', 'No replacement required']),
 70: ('Choose the word that is the closest synonym to the word ‘guard’.', ['Defence', 'Attack', 'Discard', 'Abandon']),
 71: ('Choose the word that is the closest synonym to the word ‘expectation’.', ['Surprise', 'Disappointment', 'Hope', 'Memory']),
 72: ('Choose the word that is the most appropriate synonym of the word ‘reliable’.', ['Trustworthy', 'Uncertain', 'Untrue', 'False']),
 73: ('Choose the word that is most opposite in meaning to ‘departure’.', ['Advent', 'Exodus', 'Exit', 'Withdrawal']),
 74: ('Choose the word that is the antonym of ‘Giant’.', ['Huge', 'Immense', 'Enormous', 'Tiny']),
 75: (OWS + '||A person who studies insects.', ['Entomologist', 'Zoologist', 'Botanist', 'Pathologist']),
 76: (OWS + '||A person who studies birds.', ['Ornithologist', 'Zoologist', 'Botanist', 'Biologist']),
 77: (OWS + '||One who takes part in an activity for pleasure and not professionally.', ['Novice', 'Apprentice', 'Amateur', 'Veteran']),
 78: (ERR + '||The unprecedented decrease of direct taxes has increased the earning potential of the capitalists.',
      ['The unprecedented', 'decrease of direct taxes has', 'increased the earning', 'potential of the capitalists.']),
 79: (ERR + '||There is an irreparable problem of the ignition system of the car, which has to be addressed immediately.',
      ['There is an', 'irreparable problem', 'of the ignition system of the car,', 'which has to be addressed immediately.']),
 80: (PREP + '||The teacher pulled a book ________ the cupboard.', ['by', 'for', 'out', 'out of']),
 81: (PREP + '||The value of the property is not mentioned ________ the will.', ['out', 'in', 'for', 'of']),
 82: ('A part of the following sentence is underlined. Choose the option which can replace the underlined part to improve the sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.||Each of the representatives from the various states <u>have presented their reports</u> on healthcare reforms.',
      ['have presented their report', 'has presented their reports', 'were presented their reports', 'No improvement required']),
 83: ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.||When scaling the Himalayas, the higher one ascends, <u>the lesser oxygen is available</u>.',
      ['the less oxygen is available', 'the least oxygen is available', 'the oxygen available is lesser', 'No improvement required']),
 84: (PJ + '||S1. Groholsky was still living in the same villa.[BR]A. The poor fellow really did feel awfully happy.[BR]B. Liza sat as before on the veranda, and unaccountably stared with bored eyes at the villa opposite and the trees near it through which there was a peep at the dark blue sea...[BR]C. His hopes and desires, small and unexacting, were still concentrated on the same Liza, on her alone, and on nothing else![BR]D. As before, he could not take his eyes off her, and gloated over the thought: how happy I am![BR]S2. As before, she spent her days for the most part in silence, often in tears and from time to time in putting mustard plasters on Groholsky.',
      ['DCAB', 'ADBC', 'BCDA', 'CDAB']),
 85: (PJ + '||S1. There was a woman on the station platform. A tall scrag of a woman wearing a little round hat with a brown feather that dropped in a draggled fringe over her eyes.[BR]A. The toss and tumble, the hurrying threading rush of movement left her high and dry.[BR]B. Brown button boots showed under the skirt and an end of white petticoat dabbled with mud.[BR]C. Round her neck some indescribable little dead animal bit its own tail, its fur standing up wet and sticky like the fur of a drowned kitten.[BR]D. She was dressed in a brown jacket and a narrow brown skirt and in her bare hands she clutched a broken down-looking leather bag—the outside pockets bulging with what looked like old torn-up envelopes.[BR]S2. She stood as though she were part of the furniture of the station and had been there for years—an old automatic machine that nobody dreamed of slipping a coin into or even troubled to glance at to find out what once it contained—whether a drop of white rose perfume or a cachet or deux cigarettes a la reine d’Egypte.',
      ['BDCA', 'DCBA', 'CABD', 'ADCB']),
 86: ('How does the Choice-Based Credit System (CBCS) differ from the traditional higher education system?',
      ['It allows students to pick courses based on their career goals.', 'It requires students to follow a fixed curriculum with no flexibility.',
       'It limits students to a single discipline and discourages skill development.', 'It focuses solely on memorization and theoretical knowledge.']),
 87: ('What factors contribute to the recognition of the Choice-Based Credit System (CBCS) as a significant reform in Indian higher education?',
      ['It mandates uniform subject selection and does not allow learners to choose subjects based on their interests',
       'It integrates core subjects with skill-based courses for the holistic development of the students',
       'It limits students to traditional academic disciplines and inhibits opportunities for innovation',
       'It overlooks international standards and concentrates solely on indigenous educational practices']),
 88: ('How does CBCS fit into the vision of the New Education Policy (NEP)?',
      ['It goes against NEP by sticking to rigid subject structures and limiting student choice',
       'It ignores NEP recommendations and continues with outdated, one-size-fits-all curricula and discourages learners from thinking out of the box',
       'It slows down NEP implementation by resisting reforms and discouraging skill-based education for the learners',
       'It supports NEP reforms by encouraging flexibility, interdisciplinary learning, and global alignment in higher education']),
 89: ('Why is CBCS considered a step toward global academic standards?',
      ['It separates Indian education from international standards and practices.',
       'It keeps only traditional subjects and does not focus on skill development, which makes education less competitive worldwide. This means students do not learn the skills needed for the future.',
       'It does not accept reforms and uses old teaching methods that do not meet global standards. Because of this, students lose the chance to develop creative thinking skills.',
       'It follows global models by giving students flexibility, interdisciplinary choices, and a credit-based system.']),
 90: ('Which educational philosophy influenced the adoption of CBCS in India?',
      ['Traditional Indian models emphasizing rote learning', 'Government schemes focused solely on vocational training',
       'International frameworks advocating flexibility and learner autonomy', 'Systems designed to reduce academic diversity and specialization']),
}

CONCEPT = {
 1: 'Data Interpretation — Pie Chart (Per cent)', 2: 'Data Interpretation — Double Bar Graph', 3: 'Time & Work — Alternate Absence',
 4: 'Time, Speed & Distance — Average Speed', 5: 'Time, Speed & Distance — Average Speed', 6: 'Profit & Loss — New Selling Price',
 7: 'Profit & Loss — False Weight', 8: 'Ratio & Proportion — Dividing an Amount', 9: 'HCF & LCM — Numbers in a Ratio',
 10: 'Percentage — Marks', 11: 'Percentage — Election', 12: 'Simple Interest — Two Amounts', 13: 'Simple Interest — Sum in Parts',
 14: 'Discount — Difference of Two Discounts', 15: 'Discount — Marked Price', 16: 'Mensuration — Right Triangle Area',
 17: 'Mensuration — Right Triangle Area', 18: 'Simplification — Mixed Fractions', 19: 'Geometry — Exterior Angle of a Triangle',
 20: 'Geometry — Parallel Lines and Isosceles Triangle',
 21: 'Number Series', 22: 'Number Series', 23: 'Number Series', 24: 'Letter Series', 25: 'Letter Series', 26: 'Letter Series',
 27: 'Letter Analogy', 28: 'Calendar — Dates', 29: 'Calendar — Identical Years', 30: 'Seating Arrangement — Circular',
 31: 'Seating Arrangement — Linear', 32: 'Figure Analogy', 33: 'Figure Analogy', 34: 'Dictionary Order', 35: 'Dictionary Order',
 36: 'Number Analogy', 37: 'Number Analogy', 38: 'Coding-Decoding — Word Codes', 39: 'Alphanumeric Series', 40: 'Alphanumeric Series',
 41: 'Medieval History — Chola Administration', 42: 'Economics — Indian Currency', 43: 'Medieval History — Mughal Revenue System',
 44: 'Polity — Parts of the Constitution', 45: 'Geography — Longitude and Time', 46: 'Geography — Himalayas', 47: 'Biology — Blood Pressure',
 48: 'Ancient History — Sangam Age', 49: 'Ancient History — Buddhism', 50: 'Art & Culture — Folk Dances', 51: 'Art & Culture — Folk Theatre',
 52: 'Art & Culture — Fairs and Festivals', 53: 'Art & Culture — Fairs and Festivals', 54: 'Modern History — Revolt of 1857',
 55: 'Geography — Solar System', 56: 'Modern History — Land Revenue Systems', 57: 'Art & Culture — Folk Music', 58: 'Art & Culture — Ragas',
 59: 'Physics — Reflection of Sound', 60: 'Geography — Soils of India', 61: 'Economics — Balance of Payments', 62: 'Books & Authors',
 63: 'Books & Authors', 64: 'Art & Culture — Colonial Architecture', 65: 'Geography — Ram Setu',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Synonyms',
 71: 'Synonyms', 72: 'Synonyms', 73: 'Antonyms', 74: 'Antonyms', 75: 'One Word Substitution', 76: 'One Word Substitution',
 77: 'One Word Substitution', 78: 'Spot the Error — Prepositions', 79: 'Spot the Error — Prepositions', 80: 'Fill in the Blanks — Prepositions',
 81: 'Fill in the Blanks — Prepositions', 82: 'Sentence Improvement — Subject-Verb Agreement', 83: 'Sentence Improvement — Comparatives',
 84: 'Para Jumbles', 85: 'Para Jumbles',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.data-interpretation', 2: 'quant.data-interpretation', 3: 'quant.time-work', 4: 'quant.time-speed-distance', 5: 'quant.time-speed-distance',
 6: 'quant.profit-loss', 7: 'quant.profit-loss', 8: 'quant.ratio-proportion', 9: 'quant.lcm-hcf', 10: 'quant.percentage', 11: 'quant.percentage',
 12: 'quant.simple-interest', 13: 'quant.simple-interest', 14: 'quant.discount', 15: 'quant.discount', 16: 'quant.mensuration',
 17: 'quant.mensuration', 18: 'quant.simplification', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.series', 24: 'reason.series', 25: 'reason.series', 26: 'reason.series',
 27: 'reason.analogy-letter', 28: 'reason.calendar-clock', 29: 'reason.calendar-clock', 30: 'reason.seating-arrangement',
 31: 'reason.seating-arrangement', 32: 'reason.figure-analogy', 33: 'reason.figure-analogy', 34: 'reason.word-formation', 35: 'reason.word-formation',
 36: 'reason.analogy-number', 37: 'reason.analogy-number', 38: 'reason.coding-decoding', 39: 'reason.series', 40: 'reason.series',
 41: 'ga.history-medieval', 42: 'ga.economics', 43: 'ga.history-medieval', 44: 'ga.polity', 45: 'ga.geography-india', 46: 'ga.geography-india',
 47: 'ga.biology', 48: 'ga.history-ancient', 49: 'ga.history-ancient', 50: 'ga.art-culture', 51: 'ga.art-culture', 52: 'ga.art-culture',
 53: 'ga.art-culture', 54: 'ga.history-modern', 55: 'ga.geography-world', 56: 'ga.history-modern', 57: 'ga.art-culture', 58: 'ga.art-culture',
 59: 'ga.physics', 60: 'ga.geography-india', 61: 'ga.economics', 62: 'ga.static-books-authors', 63: 'ga.static-books-authors',
 64: 'ga.art-culture', 65: 'ga.geography-india',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.synonyms', 71: 'eng.synonyms',
 72: 'eng.synonyms', 73: 'eng.antonyms', 74: 'eng.antonyms', 75: 'eng.one-word', 76: 'eng.one-word', 77: 'eng.one-word',
 78: 'eng.error-spotting', 79: 'eng.error-spotting', 80: 'eng.fill-blanks', 81: 'eng.fill-blanks', 82: 'eng.sentence-improvement',
 83: 'eng.sentence-improvement', 84: 'eng.para-jumbles', 85: 'eng.para-jumbles',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q1: pie chart redrawn from the Testbook PDF picture (A 20%, B 15%, C 5%, D 25%, E 35%); the GitHub solution table has A 15, B 20, D 35, E 25 — answer 7 : 12 either way',
    'Q2: double bar graph redrawn from the PDF picture (P 100/200, Q 80/120, R 120/150, S 30/100, T 50/100); the GitHub solution table has different values (Q 460/500) — difference 40 either way',
    'Q18: mixed fractions restored (the PDF text layer prints them as 1023 + 1513 − 416)',
    'Q12, Q13: ₹ sign added to the amounts (dropped in the PDF text)',
    'Q34: word 3 “Addictim” (as printed in the paper) → “Addiction” (not a word; dictionary order unchanged, key D kept)',
    'Q68: the Testbook PDF prints options B and D both as “Acquaintance”; option B kept as “Aquaintance” (GitHub data) so only the key D is correct',
    'Q85: “$1” → “S1” (typo in the instruction)',
    'Q48, Q50, Q51, Q57: missing opening quote fixed; Q42 “Rs. 20” → “₹20”; Q61 “does record” → “records”; Q66 stem tidied',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
# Judge each question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or
# three steps, or a fact from the standard books; hard = long working, a trap, or a fact few candidates know.
DIFF = dict(easy=[1, 2, 8, 9, 11, 15, 17, 18, 21, 24, 34, 35, 36, 37, 38, 45, 46, 47, 53, 60, 67, 70, 71, 72, 73, 74, 75, 76, 86],
            hard=[3, 7, 13, 29, 33, 39, 42, 49, 50, 52, 56, 57, 58, 64, 69])
