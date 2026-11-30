META = dict(prefix='ssc-mts-2025-09-feb-shift-3', paper='SSC MTS 2025 Feb 09 Shift 3 (held on 09 Feb 2026)',
            date='09/02/2026', shift=3, dd='09', mon='Feb', year=2025, src='09-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {3: 'stem', 4: 'stem', 5: 'stem', 6: 'stem', 18: 'stem', 19: 'stem', 20: 'stem', 30: 'both', 31: 'both', 32: 'both', 62: 'stem'}
# charts are our own clean redraws from the values in the Testbook PDF pictures; Q18-Q20, Q30-Q32 are black/white rasters of
# the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes); Q62 is the
# umpire photo from the PDF. Q31: pictures 3 and 4 are swapped (see FIXES) so that the key letter C stays right.
FIGSRC = {
    3: ('line', [('ST1', 65), ('ST2', 126), ('ST3', 135), ('ST4', 148), ('ST5', 165), ('ST6', 95)], 'Number of hours'),
    4: ('pie_deg', [('S1', 54), ('S2', 126), ('S3', 72), ('S4', 36), ('S5', 48), ('S6', 24)], 'Books (in degrees)'),
    5: ('pie_pct', [('P1', 20), ('P2', 10), ('P3', 15), ('P4', 12), ('P5', 43)], 'Production (in %)'),
    6: ('bar', [('M1', 800), ('M2', 950), ('M3', 600), ('M4', 700), ('M5', 850)], 'Number of visitors'),
    18: ('png', 'raw/q18_stem.png', None),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    30: ('png', 'raw/q30_stem.png', ['raw/q30_opt1.png', 'raw/q30_opt2.png', 'raw/q30_opt3.png', 'raw/q30_opt4.png']),
    31: ('png', 'raw/q31_stem.png', ['raw/q31_opt1.png', 'raw/q31_opt2.png', 'raw/q31_opt3.png', 'raw/q31_opt4.png']),
    32: ('png', 'raw/q32_stem.png', ['raw/q32_opt1.png', 'raw/q32_opt2.png', 'raw/q32_opt3.png', 'raw/q32_opt4.png']),
    62: ('png', 'raw/q62_stem.png', None),
}

FB = '[FIGURE-BASED] '
FO = ['(figure 1)', '(figure 2)', '(figure 3)', '(figure 4)']
EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
WRONG = 'A series is given with one term wrong. Select the wrong term from the given alternatives.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
FIGAN = ('Two figures given on the left side of (::) are related by some logic/rule/relation. Select the missing figure on the right side '
         'of (::) from the given alternatives based on the same logic/rule/relation.')
OWS = 'Choose the most suitable one-word substitution for the following.'
PREP = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.'
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed in '
      'the first and last positions respectively and are fixed in their positions. The other four sentences between the first and last '
      'sentences are jumbled up and are numbered A, B, C, and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
PV = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'
AV = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
ERR = ('In the given question, a sentence is divided into four parts and given in the alternatives (A), (B), (C) and (D). There is an '
       'error in one part. Choose the alternative containing that part of the sentence that has the error.')
SPELL = ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in '
         'the given sentence is already correct, choose the option ‘No replacement required’.')
IMP = ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the '
       'sentence. In case Options A, B and C do not improve the sentence, choose Option D ‘No improvement required’.')
LNA = ('Select the option that is related to the {a} letter-number cluster in the same way as the {b} letter-number cluster is related '
       'to the {c} letter-number cluster and the {d} letter-number cluster is related to the {e} letter-number cluster.[BR]')
ONLY = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("In the annals of human achievement, the development of the spaceship stands as a monumental testament to the ingenuity "
                "and perseverance of scientists. Unlike any other invention, spaceships have revolutionized our understanding of the cosmos, "
                "allowing us to venture beyond Earth’s atmosphere and unlock the mysteries of the universe. These vehicles are not merely "
                "mechanical constructs but intricate systems composed of advanced technology, engineering precision, and sheer human "
                "determination.[BR]Spaceships require a confluence of various scientific disciplines. Aerospace engineers meticulously "
                "design the structure, ensuring the spacecraft can withstand the extreme conditions of space, including vacuum, radiation, "
                "and temperature fluctuations. Astrophysicists provide crucial insights into celestial bodies and cosmic phenomena, guiding "
                "mission trajectories and objectives. Meanwhile, biologists study how living organisms can survive and adapt to the hostile "
                "environment beyond our planet, which is crucial for manned missions.[BR]Scientists who work on spaceship development often "
                "grapple with challenges that extend beyond terrestrial experiences. The absence of gravity affects both the mechanical "
                "operations of the spacecraft and the physiological well-being of astronauts. Communication delays, sometimes spanning "
                "minutes, complicate real-time decision-making. Despite these formidable obstacles, the collective efforts of "
                "multidisciplinary teams have repeatedly demonstrated triumph over adversity, pushing the very boundaries of human "
                "exploration.[BR]As humanity stands on the cusp of deeper interstellar journeys, the collaboration between centres of "
                "research, innovation, and space agencies worldwide is more vital than ever. These centres not only foster technological "
                "advancements but also cultivate the next generation of scientists who will carry the beacon of space exploration forward.")

T = {
 1: (EXPR + '\\( 96 + 58 - 63 + (35 + 17) \\times 2 - 89 = ? \\)', ['102', '106', '108', '128']),
 2: (EXPR + '\\( 72 + 28 - (22 \\div 2) + 33 \\times 1 + 19 \\text{ of } 1 - 16 = ? \\)', ['130', '135', '125', '139']),
 3: (FB + 'The line chart given below shows the number of hours for which 6 students ST1, ST2, ST3, ST4, ST5 and ST6 study in a month.||The number of hours of ST5 is what per cent more than the number of hours of ST2?',
     ['25.47%', '27.13%', '33.43%', '30.95%']),
 4: (FB + 'The pie chart given below shows the number of books of 6 subjects in a bookstore. The data is presented in terms of degrees.||The total number of books of S3 and S5 is what per cent of the total number of books of the given 6 subjects?',
     ['16.67%', '25%', '30%', '33.33%']),
 5: (FB + 'The pie chart given below shows the production of 5 articles by a company. The data is presented in terms of per cent.[BR]Total production of P1, P2 and P3 = 9000.||What is the production of P5?',
     ['8600', '7800', '8200', '7400']),
 6: (FB + 'The bar graph given below shows the number of visitors to the given 5 museums.||Which museum has the minimum number of visitors?',
     ['M2', 'M3', 'M4', 'M1']),
 7: ('The ratio of two numbers is \\( 3 : 2 \\) and their product is 726. Find the larger number and also the difference between the two numbers.',
     ['33, 11', '34, 12', '35, 13', '23, 12']),
 8: ('A chord of length 20 cm subtends an angle of 90° at the centre of a circle. Find the radius of the circle and the distance of this chord from the centre.',
     ['\\( 12\\sqrt{2} \\) cm, 16 cm', '\\( 10\\sqrt{2} \\) cm, 8 cm', '\\( 7\\sqrt{2} \\) cm, 12 cm', '\\( 10\\sqrt{2} \\) cm, 10 cm']),
 9: (EXPR + '\\( 7\\dfrac{3}{5} + 6\\dfrac{2}{5} - 3\\dfrac{1}{5} - 5\\dfrac{4}{5} = ? \\)', ['8', '6', '5', '7']),
 10: ('Which of the following options has the sum \\( \\dfrac{7}{8} \\)?',
      ['\\( \\dfrac{1}{8} + \\dfrac{1}{2} \\)', '\\( \\dfrac{1}{2} + \\dfrac{3}{8} \\)', '\\( \\dfrac{1}{2} + \\dfrac{1}{4} \\)', '\\( \\dfrac{3}{4} + \\dfrac{1}{4} \\)']),
 11: ('The difference of the squares of two consecutive odd numbers is 64. What is the smaller of the two numbers?', ['17', '15', '13', '11']),
 12: (EXPR + '\\( \\dfrac{\\sqrt{8} + \\sqrt{50}}{\\sqrt{18}} = ? \\)',
      ['\\( \\dfrac{5}{3} \\)', '\\( \\dfrac{9}{7} \\)', '\\( \\dfrac{7}{3} \\)', '\\( \\dfrac{5}{11} \\)']),
 13: ('If \\( a = 4 + \\sqrt{7} \\) and \\( b = 4 - \\sqrt{7} \\), then what is the value of \\( a^2 + b^2 \\)?', ['48', '46', '50', '44']),
 14: ('Which of the following numbers is NOT divisible by 8?', ['2736', '5237', '4360', '5536']),
 15: ('Which of the following numbers is divisible neither by 3 nor by 11?', ['3234', '2871', '4567', '3003']),
 16: ('The average of the consecutive natural numbers from 20 to N is 44. What is the value of N? (N is a natural number.)', ['75', '73', '68', '70']),
 17: ('In a class, the average age of 28 boys is 23 years. Two boys whose ages are x years and 27 years leave the class. If the new average age of the class is 23 years, then what is the value of x?',
      ['19', '23', '27', '14']),
 18: (FB + 'In the given figure, AB is parallel to CD. What is the value (in degrees) of x?', ['120', '110', '100', '130']),
 19: (FB + 'In the given figure, AB is parallel to CD. Angle PAB = 70 degrees and angle DCP = 110 degrees. What is the value (in degrees) of angle APC?',
      ['30', '45', '50', '40']),
 20: (FB + 'In the given figure, PQ is parallel to BC. Angle CPQ = 45 degrees and angle APQ = 75 degrees. What is the value (in degrees) of angle CPB?',
      ['50', '60', '45', '55']),
 21: (SER + '||JW, ?, FK, DE, BY, ZS, XM, VG', ['GO', 'HQ', 'HS', 'EQ']),
 22: (SER + '||BQ, XL, TG, PB, LW, HR, ?, ZH', ['DK', 'FN', 'GM', 'DM']),
 23: ('Select the option that is related to the first letter cluster in the same way as the fourth letter cluster is related to the third letter cluster and the sixth letter cluster is related to the fifth letter cluster.||\\( \\text{RM} : ? :: \\text{DY} : \\text{BB} :: \\text{NO} : \\text{LL} \\)',
      ['ON', 'PP', 'OL', 'PN']),
 24: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the other letter clusters of the same set by some logic/rule/relation. From the given alternatives, select the set of letter clusters that follows the same logic/rule/relation.||(TS, QM, NG)[BR](EQ, BK, YE)',
      ['(YP, VM, SG)', '(AB, XV, UP)', '(GD, DA, YU)', '(JH, GE, XY)']),
 25: ('What will be the sum of the number of Thursdays, Saturdays and Sundays in September 2021?', ['12', '14', '13', '15']),
 26: ('If the month of February 2024 started on a Thursday, then on which date was the first Sunday of July 2024?', ['5', '6', '7', '4']),
 27: ('What was the last day of the year 1961?', ['Tuesday', 'Monday', 'Saturday', 'Sunday']),
 28: ('The runs scored by 5 boys R, B, C, L and Q are compared. No two boys scored the same runs. B scored fewer runs than Q but more than C. L scored more runs than R but fewer than C. How many boys scored more runs than L?',
      ['4', '3', '2', '1']),
 29: ('7 friends A, B, C, D, E, F and G are sitting around a circular table facing the centre (not necessarily in the same order). F is an immediate neighbour of A, but is not to the immediate left of A. G is not an immediate neighbour of F or C. E is an immediate neighbour of both A and D.||Which two friends are immediate neighbours of each other?',
      ['B and A', 'C and B', 'D and B', 'G and E']),
 30: (FB + FIGAN, FO),
 31: (FB + FIGAN, FO),
 32: (FB + FIGAN, FO),
 33: (LNA.format(a='fourth', b='first', c='second', d='fifth', e='sixth') + NOTE + '||\\( \\text{HS777} : \\text{EO377} :: ? : \\text{KC267} :: \\text{LP987} : \\text{IL587} \\)',
      ['NG567', 'GN667', 'GN167', 'NG667']),
 34: (LNA.format(a='third', b='second', c='first', d='sixth', e='fifth') + NOTE + '||\\( \\text{LPS120} : \\text{MQT480} :: \\text{ADW80} : ? :: \\text{KRT110} : \\text{LSU470} \\)',
      ['CFX420', 'BEX440', 'BFY420', 'CEX440']),
 35: ('Select the option that is related to the second number in the same way as the third number is related to the fourth number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( ? : 8492 :: 9940 : 9896 :: 3420 : 3376 \\)',
      ['8531', '8530', '8540', '8536']),
 36: ('Select the option that is related to the sixth number in the same way as the first number is related to the second number and the third number is related to the fourth number.[BR]' + NOTE + '||\\( 930 : 467 :: 1248 : 626 :: ? : 284 \\)',
      ['573', '571', '559', '564']),
 37: ('In a certain code language, ‘PILED’ is coded as ‘RMQAY’ and ‘CYCLE’ is coded as ‘ECHHZ’. How will ‘PLANS’ be coded in the same code language?',
      ['RPFJN', 'TNEIO', 'SQGJN', 'TPGKO']),
 38: ('In a certain code language, ‘HEIGHT’ is coded as ‘103’ and ‘ALLOW’ is coded as ‘70’. How will ‘FAME’ be coded in that code language?',
      ['75', '83', '81', '79']),
 39: (WRONG + '||RT203, WA205, BH207, GO209, MW211', ['BH207', 'MW211', 'WA205', 'RT203']),
 40: (SER + '||PRI107, OQH221, ?, MOF449, LNE563', ['GPN395', 'PNG346', 'NPG335', 'GNP394']),
 41: ('What was the period of the reign of Qutbuddin Aibak?', ['1188–1199', '1199–1205', '1206–1210', '1210–1216']),
 42: ('In which of the following years was the Nizam State Railway taken over by the Centre?', ['1952', '1950', '1956', '1954']),
 43: ('In which region was the Khokhar tribe very influential during the thirteenth and fourteenth centuries?', ['Assam', 'Gujarat', 'Bengal', 'Punjab']),
 44: ('In _____, the life insurance sector was nationalised and the Life Insurance Corporation came into existence in the same year.',
      ['1961', '1949', '1956', '1951']),
 45: ('Which of the following rivers is NOT a tributary of the Ganga?', ['Ghaghara', 'Kosi', 'Mahadayi', 'Gandak']),
 46: ('The Tropic of Cancer passes through which of the following states of India?', ['Maharashtra', 'Mizoram', 'Andhra Pradesh', 'Goa']),
 47: ('What is the name of the food pipe that takes food from the mouth to the stomach in humans?', ['Bladder', 'Oesophagus', 'Intestine', 'Spleen']),
 48: ('In which modern-day region of India was the ‘Panchala’ Mahajanapada located?',
      ['Punjab', 'Andhra Pradesh', 'Eastern Uttar Pradesh', 'Western Uttar Pradesh']),
 49: ('As per the provisions of the Inter-State River Water Disputes (ISRWD) Act, 1956, the Tribunal shall consist of a Chairman and two other members nominated by the _______.',
      ['President of India', 'Chief Ministers of the concerned States', 'Central Government after consultation with the State Governments', 'Chief Justice of India']),
 50: ('‘Titodo’ is a traditional folk dance performed by unmarried people in which Indian state?', ['Gujarat', 'Karnataka', 'Meghalaya', 'West Bengal']),
 51: ('The ‘Saptak Music Festival’ in Gujarat is celebrated in which city?', ['Surat', 'Rajkot', 'Vadodara', 'Ahmedabad']),
 52: ('Which of the following approaches to human development is associated with Amartya Sen?',
      ['Capability Approach', 'Basic Needs Approach', 'Welfare Approach', 'Income Approach']),
 53: ('The North Eastern Space Applications Centre is located in which of the following states?', ['Meghalaya', 'Assam', 'Nagaland', 'Arunachal Pradesh']),
 54: ('As per Census 2011, which of the following states recorded a decline in its rural population compared to 2001?',
      ['Kerala', 'Gujarat', 'Karnataka', 'Andhra Pradesh']),
 55: ('In May 2025, which country launched the first AI satellites to build the world’s first supercomputer in orbit?', ['India', 'China', 'USA', 'South Korea']),
 56: ('Which of the following is an example of an object moving in (nearly) uniform circular motion?[BR]I. Motion of the Moon around the Earth[BR]II. Motion of the Earth around the Sun', ONLY),
 57: ('What is the total length (in km) of National Waterway-2?', ['451', '891', '1108', '1720']),
 58: ('The 7th Asia-Pacific Regional Committee meeting of the International Solar Alliance was held in _______.', ['Bangkok', 'New Delhi', 'Colombo', 'Male']),
 59: ('The National Green Hydrogen Mission of India aims at a green hydrogen production capacity of ____ million tonnes per annum by 2030.',
      ['2', '3', '5', '7']),
 60: ('Who is the author of the book ‘India Divided’?', ['Jawaharlal Nehru', 'Rajendra Prasad', 'B. R. Ambedkar', 'Vallabhbhai Patel']),
 61: ('In women’s artistic gymnastics, ____ apparatus are used during competitions.', ['2', '8', '6', '4']),
 62: (FB + 'The image shows one of the signals given by an umpire in the game of cricket. What does this signal indicate?',
      ['Decision change', 'Four', 'Dead ball', 'Short run']),
 63: ('Which Mughal emperor began the architectural development of Fatehpur Sikri?', ['Babur', 'Akbar', 'Jahangir', 'Shah Jahan']),
 64: ('In Haripala’s ‘Sangeeta Sudhakara’, written in the ____ century AD, the terms Carnatic and Hindustani are found for the first time.',
      ['6th', '14th', '18th', '8th']),
 65: ('Who was the first Indian astronaut to travel into space?', ['Rakesh Sharma', 'Raja Chari', 'Sirisha Bandla', 'Ravish Malhotra']),
 66: ('Which of the following idioms has the given meaning?||Slightly unwell or in low spirits.',
      ['Keep a weather eye out', 'Weather the storm', 'Break in the weather', 'Under the weather']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Wear out one’s welcome.',
      ['To greet someone very happily and eagerly; to give someone a very warm, enthusiastic welcome',
       'To remain a guest in a place, especially someone’s home, for too long, to the point where the host no longer wishes one to stay',
       'To welcome one with an extensive or elaborate display of friendliness and hospitality',
       'An expression of glib commiseration used when one shares some unpleasant condition or situation with one or more other people']),
 68: ('Choose the correctly spelt word from the given options.', ['Existance', 'Existense', 'Existence', 'Existanse']),
 69: (SPELL + '||Her <u>ostentateous</u> jewellery drew attention at the party, though it lacked genuine elegance.',
      ['ostentatius', 'ostentatious', 'ostentious', 'No replacement required']),
 70: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The Royal Academy urges <u>governerce</u> for data centres to report energy, water use and carbon <u>emissions</u>, ensuring <u>accountable</u> AI <u>deployments</u>.',
      ['emissions', 'accountable', 'governerce', 'deployments']),
 71: ('Choose the misspelt word from the given options.', ['Credible', 'Inevitible', 'Invisible', 'Plausible']),
 72: ('Choose the word that is most opposite in meaning to ‘delicious’.', ['Tasty', 'Delectable', 'Distasteful', 'Savoury']),
 73: ('Choose the word that is the antonym of ‘hardly ever’.', ['Occasionally', 'Rarely', 'Seldom', 'Frequently']),
 74: ('Choose the correct word to complete the sentence.||The deer ran swiftly across the open _____.', ['plane', 'plain', 'plan', 'plaid']),
 75: (OWS + '||A person who cuts precious stones.', ['Gemologist', 'Polyglot', 'Lapidist', 'Drover']),
 76: (OWS + '||The study of mountains.', ['Mycology', 'Entomology', 'Virology', 'Orology']),
 77: (PV + '||Will the committee approve the new policy tomorrow?',
      ['Has the new policy been approved by the committee tomorrow?', 'Will the new policy be approved by the committee tomorrow?',
       'Will the new policy be approving by the committee tomorrow?', 'Was the new policy approved by the committee tomorrow?']),
 78: (PV + '||Did the Romans defeat the Greeks?',
      ['Was the Greeks defeated by the Romans?', 'Did the Greeks defeated by the Romans?', 'Are the Greeks defeated by the Romans?',
       'Were the Greeks defeated by the Romans?']),
 79: (AV + '||Were the examination papers being checked by the teachers until late at night?',
      ['Are the teachers checking the examination papers until late at night?', 'Were the teachers checking the examination papers until late at night?',
       'Did the teachers check the examination papers until late at night?', 'Have the teachers checked the examination papers until late at night?']),
 80: (AV + '||Couldn’t the cancer be stopped from spreading further by the doctors?',
      ['Couldn’t the doctors stop the cancer from spreading further?', 'Can’t the doctors stop the cancer from spreading further?',
       'Won’t the doctors stop the cancer from spreading further?', 'Shouldn’t the doctors stop the cancer from spreading further?']),
 81: (ERR + '||Let’s move all the books kept on this shelf on the upper one and make space for the new books purchased from the market today.',
      ['Let’s move all the books kept on this', 'shelf on the upper one and', 'make space for the new books', 'purchased from the market today.']),
 82: (PREP + '||Thousands of students consume drugs ________ violation of the law.', ['for', 'of', 'in', 'by']),
 83: (PJ + '||S1. Do you see that man with the scarlet cloak, the white plume in his hat and the gold-embroidered vest?[BR]A. Well, that is the Marquis of Mascoso, lover of the widow, the Countess of Villapineda.[BR]B. They say that before he began paying court to her, he had sought the hand of a very wealthy man’s daughter, but the girl’s father, who they say is a trifle close-fisted — but hush! Speaking of the devil — do you see that man closely wrapped in his cloak coming on foot under the arch of San Felipe?[BR]C. Well, he is the father in question.[BR]D. I mean the one just getting out of his litter and going to greet that lady — the one coming along after those four pages who are carrying torches?[BR]S2. Everybody in Seville knows him on account of his immense fortune.',
      ['DBAC', 'CBDA', 'DCBA', 'DABC']),
 84: (PJ + '||S1. But the voice of Sofia did not change as she said these words.[BR]A. Even this evening, passed alone with this strange girl, seemed to him something predestined and long awaited.[BR]B. Her face wore such a frank expression, her tone was so simple, so pure, so convinced, that Roberto felt no surprise at hearing her discuss love with such sureness.[BR]C. When they separated they gazed directly into each other’s faces, as though they wished to be sure of recognising each other again.[BR]D. Nothing now surprised him; everything seemed natural, to be expected.[BR]S2. Sofia held out her hand, Roberto took it and bowed over it; a portière fell heavily behind him.',
      ['ACDB', 'BDCA', 'DACB', 'BDAC']),
 85: (IMP + '||We must <u>take the bull by the head</u> and resolve all pending issues if we want progress.',
      ['take the bull by the tail', 'pull the bull by its ears', 'take the bull by the horns', 'No improvement required']),
 86: ('Choose the option that correctly fills in the blank in the sentence below.[BR]‘Scientists who work on spaceship development often _____ with challenges that extend beyond terrestrial experiences.’',
      ['grappled', 'grappling', 'grapple', 'grapples']),
 87: ('Choose the correct form of the verb to fill in the blank in the sentence from the passage.[BR]‘The absence of gravity _____ both the mechanical operations of the spacecraft and the physiological well-being of astronauts.’',
      ['affects', 'affect', 'were affecting', 'affected']),
 88: ('What does the word ‘confluence’ mean in the passage?', ['Separation', 'Gathering or coming together', 'Conflict', 'Expansion']),
 89: ('In the context of the passage, what does the word ‘formidable’ most nearly mean?',
      ['Easy to overcome', 'Inspiring wonder or respect', 'Difficult to deal with', 'Small or insignificant']),
 90: ('Which of the following best summarises the main idea of the passage?',
      ['Spaceships are simple machines designed only by aerospace engineers.',
       'The challenges faced by spaceship scientists are minimal due to advanced technology.',
       'The development of spaceships is a complex, collaborative effort involving multiple scientific fields to overcome extraordinary challenges.',
       'Human space exploration is limited and has not progressed due to difficulties.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Data Interpretation — Line Chart', 4: 'Data Interpretation — Pie Chart (Degrees)',
 5: 'Data Interpretation — Pie Chart (Percentage)', 6: 'Data Interpretation — Bar Graph', 7: 'Ratio — Product of Numbers', 8: 'Geometry — Chord of a Circle',
 9: 'Simplification — Mixed Fractions', 10: 'Fractions — Addition', 11: 'Number System — Consecutive Odd Numbers', 12: 'Surds — Simplification',
 13: 'Surds — Algebraic Identity', 14: 'Divisibility by 8', 15: 'Divisibility by 3 and 11', 16: 'Average — Consecutive Numbers',
 17: 'Average — Removal of Members', 18: 'Geometry — Parallel Lines', 19: 'Geometry — Parallel Lines', 20: 'Geometry — Parallel Lines in a Triangle',
 21: 'Letter Series', 22: 'Letter Series', 23: 'Letter Analogy', 24: 'Letter Analogy — Sets', 25: 'Calendar — Counting Days', 26: 'Calendar — Day of a Date',
 27: 'Calendar — Day of a Date', 28: 'Ranking — Comparison', 29: 'Seating Arrangement — Circular', 30: 'Figure Analogy', 31: 'Figure Analogy',
 32: 'Figure Analogy', 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy',
 36: 'Number Analogy', 37: 'Coding-Decoding — Letter Shift', 38: 'Coding-Decoding — Reverse Positions', 39: 'Wrong Term — Letter-Number Series',
 40: 'Letter-Number Series',
 41: 'Medieval History — Delhi Sultanate', 42: 'Modern History — Railways', 43: 'Medieval History — Delhi Sultanate', 44: 'Economics — Nationalisation',
 45: 'Geography — Rivers', 46: 'Geography — Tropic of Cancer', 47: 'Biology — Digestive System', 48: 'Ancient History — Mahajanapadas',
 49: 'Polity — Inter-State Water Disputes', 50: 'Art & Culture — Folk Dances', 51: 'Art & Culture — Festivals', 52: 'Economics — Human Development',
 53: 'Geography — Space Institutions', 54: 'Geography — Census 2011', 55: 'Current Affairs — Space', 56: 'Physics — Circular Motion',
 57: 'Geography — National Waterways', 58: 'Current Affairs — International Solar Alliance', 59: 'Government Schemes — Green Hydrogen',
 60: 'Books & Authors', 61: 'Sports — Gymnastics', 62: 'Sports — Cricket Signals', 63: 'Medieval History — Mughal Architecture',
 64: 'Art & Culture — Music', 65: 'Static GK — Space Firsts',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Spelling — Misspelt Word',
 71: 'Spelling — Misspelt Word', 72: 'Antonyms', 73: 'Antonyms', 74: 'Homonyms', 75: 'One Word Substitution', 76: 'One Word Substitution',
 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Active & Passive Voice', 80: 'Active & Passive Voice', 81: 'Spot the Error — Prepositions',
 82: 'Fill in the Blanks — Prepositions', 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement — Idioms',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation', 5: 'quant.data-interpretation',
 6: 'quant.data-interpretation', 7: 'quant.ratio-proportion', 8: 'quant.geometry', 9: 'quant.simplification', 10: 'quant.decimal-fraction',
 11: 'quant.number-system', 12: 'quant.square-cube-root', 13: 'quant.algebraic-formula', 14: 'quant.divisibility', 15: 'quant.divisibility',
 16: 'quant.average', 17: 'quant.average', 18: 'quant.geometry', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.analogy-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.ranking-arrangement', 29: 'reason.seating-arrangement',
 30: 'reason.figure-analogy', 31: 'reason.figure-analogy', 32: 'reason.figure-analogy', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed',
 35: 'reason.analogy-number', 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series',
 40: 'reason.series',
 41: 'ga.history-medieval', 42: 'ga.history-modern', 43: 'ga.history-medieval', 44: 'ga.economics', 45: 'ga.geography-india', 46: 'ga.geography-india',
 47: 'ga.biology', 48: 'ga.history-ancient', 49: 'ga.polity', 50: 'ga.art-culture', 51: 'ga.art-culture', 52: 'ga.economics',
 53: 'ga.geography-india', 54: 'ga.geography-india', 55: 'ga.current-affairs', 56: 'ga.physics', 57: 'ga.geography-india',
 58: 'ga.current-affairs', 59: 'ga.static-schemes', 60: 'ga.static-books-authors', 61: 'ga.static-sports', 62: 'ga.static-sports',
 63: 'ga.history-medieval', 64: 'ga.art-culture', 65: 'ga.static-misc',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.spelling',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.homonyms', 75: 'eng.one-word', 76: 'eng.one-word', 77: 'eng.active-passive',
 78: 'eng.active-passive', 79: 'eng.active-passive', 80: 'eng.active-passive', 81: 'eng.error-spotting', 82: 'eng.fill-blanks',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q3 line chart (ST1 65, ST2 126, ST3 135, ST4 148, ST5 165, ST6 95), Q4 pie (S1 54°, S2 126°, S3 72°, S4 36°, S5 48°, S6 24°), Q5 pie (P1 20%, P2 10%, P3 15%, P4 12%, P5 43%) and Q6 bar graph (M1 800, M2 950, M3 600, M4 700, M5 850) redrawn from the Testbook PDF pictures; Q18–Q20, Q30–Q32 pictures and the Q62 umpire photo taken from the PDF',
    'KEY CLASH Q31: the rule (corner symbols swap, the two inner letters swap, the inner diamond stays) gives the picture printed as figure 4 (F, E with YX in a diamond); figure 3, the official key, has YX in a square and is the same as figure 2. Pictures 3 and 4 swapped so figure 3 (key C) is the diamond — key C kept. Ashish to confirm',
    'KEY CLASH Q61: women’s artistic gymnastics uses 4 apparatus (vault, uneven bars, balance beam, floor) — Testbook’s own solution says 4 but its key is option D “8”. Option texts B and D swapped (options now 2, 8, 6, 4) so key D = 4. Ashish to confirm',
    'Q34: the PDF drops the third cluster ADW80 (cut stem) — restored from the GitHub data: LPS120 : MQT480 :: ADW80 : ? :: KRT110 : LSU470',
    'Q56 statements made exact: “Motion of the Moon around the Earth”, “Motion of the Earth around the Sun”, and “(nearly)” added before uniform circular motion (both orbits are slightly elliptical) — key Both I and II kept',
    'Q2 “19 of 1”, Q9 mixed fractions, Q10 fractions, Q12 surds, Q13 surds and squares, Q8 options with \\( \\sqrt{2} \\) restored (the PDF text layer prints them flat); Q1, Q2, Q9, Q12 bare-expression stems given “Find the value of the following expression.”; Q64 options written as 6th/14th/18th/8th',
    'Q41 “Qutubuddin Aybak” → “Qutbuddin Aibak”; Q83 “San Felipet” → “San Felipe”; Q72 option D “Savory” → “Savoury”; Q70, Q85 underlining restored; Q90 option B “advanced tech” → “advanced technology”',
    'small grammar tidy-ups in Q3, Q4, Q5, Q6, Q7, Q8, Q10, Q14, Q15, Q16, Q23, Q24, Q26, Q28, Q29, Q42, Q45, Q46, Q49, Q52, Q53, Q54, Q58, Q59, Q61, Q62, Q66, Q89',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 6, 10, 14, 28, 35, 36, 39, 44, 46, 47, 57, 60, 63, 65, 66, 68, 72, 73, 74, 82, 86, 87, 88, 89],
            hard=[8, 15, 29, 31, 34, 38, 43, 49, 50, 55, 61, 64, 67, 76, 83, 84])
