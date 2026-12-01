META = dict(prefix='ssc-mts-2025-10-feb-shift-3', paper='SSC MTS 2025 Feb 10 Shift 3 (held on 10 Feb 2026)',
            date='10/02/2026', shift=3, dd='10', mon='Feb', year=2025, src='10-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {3: 'stem', 4: 'stem', 5: 'stem', 6: 'stem', 19: 'stem', 20: 'stem', 30: 'both', 31: 'both', 32: 'both', 61: 'stem', 62: 'stem'}
# charts are our own clean redraws from the values in the Testbook PDF pictures; Q19, Q20, Q30–Q32 are black/white rasters of the
# PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes); Q61 (wicket-keeper) and
# Q62 (basketball hoop) are the PDF photos as 2-bit greyscale (a strip of question text at the top of the Q62 photo cropped off).
# Q31 option 4 in the PDF (and in the repeatermock copy) is the same picture as option 3, so both were right; option 4 is replaced
# by a mirror image of option 1 (two circles only), key C kept.
FIGSRC = {
    3: ('line', [('ST1', 65), ('ST2', 126), ('ST3', 135), ('ST4', 148), ('ST5', 165), ('ST6', 95)], 'Hours of study'),
    4: ('pie_pct', [('P', 10), ('Q', 20), ('R', 18), ('S', 12), ('T', 30), ('U', 10)], 'Milk sold (in %)'),
    5: ('pie_deg', [('A', 54), ('B', 36), ('C', 108), ('D', 72), ('E', 60), ('F', 30)], 'Players (in degrees)'),
    6: ('bar', [('A', 60), ('B', 90), ('C', 75), ('D', 65), ('E', 80)], 'Rainfall (in mm)'),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    30: ('png', 'raw/q30_stem.png', ['raw/q30_opt1.png', 'raw/q30_opt2.png', 'raw/q30_opt3.png', 'raw/q30_opt4.png']),
    31: ('png', 'raw/q31_stem.png', ['raw/q31_opt1.png', 'raw/q31_opt2.png', 'raw/q31_opt3.png', 'raw/q31_opt4.png']),
    32: ('png', 'raw/q32_stem.png', ['raw/q32_opt1.png', 'raw/q32_opt2.png', 'raw/q32_opt3.png', 'raw/q32_opt4.png']),
    61: ('png', 'raw/q61_stem.png', None),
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
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed in '
      'the first and last positions respectively and are fixed in their positions. The other four sentences between the first and last '
      'sentences are jumbled up and are numbered A, B, C and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
PV = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'
AV = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
LNA = ('Select the option that is related to the {a} letter-number cluster in the same way as the {b} letter-number cluster is related '
       'to the {c} letter-number cluster and the {d} letter-number cluster is related to the {e} letter-number cluster.[BR]')

PASSAGE = (86, 90)
PASSAGE_TEXT = ("India’s startup ecosystem has witnessed remarkable growth over the past decade, transforming the country into the "
                "third-largest startup hub globally. With more than 1.5 lakh startups recognised as of early 2025, India stands out due to "
                "its vibrant entrepreneurial spirit and robust support systems. Major cities such as Bengaluru, Mumbai and Hyderabad lead "
                "this surge, while tier-2 and tier-3 cities are increasingly contributing innovators and enterprises. The government’s "
                "flagship initiative, Startup India, launched in 2016, has played a pivotal role in nurturing innovation by providing "
                "startups with financial assistance, mentorship and regulatory ease. Additionally, a growing pool of young, tech-savvy "
                "professionals, combined with widespread internet and smartphone penetration, creates an ideal environment for digital "
                "innovations. This ecosystem has produced over a hundred unicorns, startups valued at over one billion dollars, boosting "
                "India’s economic growth and employment generation substantially. Startups are driving a cultural shift from job seekers "
                "to job creators by fostering entrepreneurial opportunities nationwide. Sectors like fintech, edtech, healthtech and "
                "e-commerce are flourishing and addressing local challenges while gaining global recognition. The synergy among "
                "incubators, accelerators, investors and the government continues to fuel India’s ambition to become a global startup "
                "powerhouse in the years to come.")

T = {
 1: (EXPR + '\\( 48 + (72 + 16) - 34 \\times 2 + 19 + 11 = ? \\)', ['98', '92', '96', '100']),
 2: (EXPR + '\\( 99 - 41 + 18 \\times 2 + (33 \\div 3) - 22 + 16 = ? \\)', ['99', '100', '102', '109']),
 3: (FB + 'The line chart given below shows the number of hours for which 6 students ST1, ST2, ST3, ST4, ST5 and ST6 study in a month.||For the given 6 students, what is the average number of hours of study per student in the given month?',
     ['112.67', '122.33', '116.67', '128.33']),
 4: (FB + 'The pie chart given below shows the quantity of milk sold by 6 shops. The data is presented in terms of per cent.||What is the total central angle (in degrees) formed by the sectors of P and T?',
     ['216', '108', '144', '272']),
 5: (FB + 'The pie chart given below shows the number of players who participated in 6 tournaments. The data is presented in terms of degrees.[BR]Average number of players who participated in A, B and F = 80.||The total number of players who participated in C and D is what per cent of the total number of players who participated in the given 6 tournaments?',
     ['40%', '30%', '25%', '50%']),
 6: (FB + 'The bar graph given below shows the rainfall (in mm) received by 5 cities in a month.||What is the total rainfall (in mm) received by B, D and E?',
     ['215', '235', '195', '205']),
 7: ('A sum of money is to be distributed among P, Q, R and S in the proportion \\( 5 : 2 : 4 : 3 \\). If R gets ₹1,000 more than S, what is the total amount of money?',
     ['₹15,000', '₹14,000', '₹13,000', '₹16,000']),
 8: ('A chord AB of a circle is 30 cm long and its perpendicular distance from the centre is 12 cm. Find the radius of the circle (correct to one decimal place). Also, find the distance from the centre of another chord of length 24 cm.',
     ['19.2 cm, 15 cm', '11.4 cm, 18 cm', '18 cm, 10 cm', '15.5 cm, 16 cm']),
 9: ('Arrange the following values in ascending order.||\\( \\dfrac{17}{4},\\ 4\\dfrac{1}{3},\\ 4\\dfrac{1}{2},\\ \\dfrac{19}{4} \\)',
     ['\\( \\dfrac{17}{4} \\lt 4\\dfrac{1}{3} \\lt 4\\dfrac{1}{2} \\lt \\dfrac{19}{4} \\)', '\\( 4\\dfrac{1}{3} \\lt \\dfrac{17}{4} \\lt 4\\dfrac{1}{2} \\lt \\dfrac{19}{4} \\)',
      '\\( \\dfrac{17}{4} \\lt \\dfrac{19}{4} \\lt 4\\dfrac{1}{3} \\lt 4\\dfrac{1}{2} \\)', '\\( 4\\dfrac{1}{3} \\lt 4\\dfrac{1}{2} \\lt \\dfrac{17}{4} \\lt \\dfrac{19}{4} \\)']),
 10: (EXPR + '\\( 0.4 \\times 0.4 + 0.6 - 0.34 = ? \\)', ['0.42', '0.40', '0.44', '0.46']),
 11: (EXPR + '\\( \\dfrac{\\sqrt{32} + \\sqrt{162}}{\\sqrt{18}} = ? \\)', ['13/3', '3/13', '11/7', '7/11']),
 12: ('The product of three consecutive odd numbers is 315. What is the sum of the largest and the smallest of the three numbers?', ['15', '14', '13', '12']),
 13: ('If \\( (2 + 5\\sqrt{3})^2 = 79 + K\\sqrt{3} \\), then what is the value of K?', ['10', '25', '20', '30']),
 14: ('How many numbers among 9003, 6012, 3330 and 1001 are divisible by 3?', ['0', '1', '2', '3']),
 15: ('47P5 is divisible by 3. Which of the following can be the value of P?', ['3', '5', '7', '9']),
 16: ('The average of the first N odd natural numbers is 21. What is the value of N?', ['21', '23', '19', '17']),
 17: ('Two straight lines CD and AB cut each other at point O. Angle AOD = 80°. What is the value (in degrees) of angle AOC?', ['70', '100', '80', '90']),
 18: ('What will be the average of all the odd natural numbers between 8 and 30?', ['25', '14', '9', '19']),
 19: (FB + 'In the given figure, angle ABC = 70°, angle AEF = 50° and angle CDE = 45°. What is the value (in degrees) of angle ACD?', ['65', '90', '85', '105']),
 20: (FB + 'In the given figure, AB is parallel to CD. Angle PAB = 70 degrees and angle APC = 30 degrees. What is the value (in degrees) of angle DCP?',
      ['90', '100', '110', '95']),
 21: ('Select the option that is related to the sixth letter cluster in the same way as the first letter cluster is related to the second letter cluster and the third letter cluster is related to the fourth letter cluster.||\\( \\text{QH} : \\text{TL} :: \\text{BI} : \\text{EM} :: ? : \\text{UD} \\)',
      ['RY', 'PZ', 'TY', 'RZ']),
 22: (SER + '||HI, ?, ZW, VQ, RK, NE, JY, FS', ['DC', 'DF', 'BZ', 'CC']),
 23: (SER + '||PV, KP, FJ, ?, VX, QR, LL, GF', ['AD', 'ZB', 'CD', 'AE']),
 24: ('In the following question, two sets of letter clusters are given. The letter clusters of each set are related to the other letter clusters of the same set by some logic/rule/relation. From the given alternatives, select the set of letter clusters that follows the same logic/rule/relation.||(HR, AK, ZP)[BR](LO, EH, VS)',
      ['(QO, JL, IN)', '(EV, XO, CL)', '(KH, DH, OP)', '(VR, ON, DK)']),
 25: ('If the month of May 2016 ended on a Sunday, then which date was the first Monday of October 2016?', ['2', '3', '4', '5']),
 26: ('If the month of July 2018 ended on a Tuesday, then which date was the first Wednesday of December 2018?', ['4', '5', '6', '3']),
 27: ('Which of the following pairs of years have identical calendars?', ['1981 and 1988', '1981 and 1987', '1982 and 1988', '1980 and 1991']),
 28: ('5 boys R, S, M, N and P are sitting in a row facing north (not necessarily in the same order). Only N is sitting between S and P. R is to the immediate left of S. R is at one of the ends of the row.||Who is sitting to the immediate right of P?',
      ['N', 'M', 'S', 'R']),
 29: ('7 women A, B, C, D, E, F and G are sitting around a circular table facing the centre (not necessarily in the same order). F is second to the right of C. A is third to the left of C. G is third to the left of F. D is not next to F. B is not next to A.||Who are the immediate neighbours of C?',
      ['D and G', 'B and F', 'B and G', 'F and E']),
 30: (FB + FIGAN, FO),
 31: (FB + FIGAN, FO),
 32: (FB + FIGAN, FO),
 33: (LNA.format(a='second', b='third', c='fourth', d='fifth', e='sixth') + NOTE + '||\\( ? : \\text{TH20} :: \\text{PE12} : \\text{OC24} :: \\text{DK18} : \\text{CI36} \\)',
      ['JV40', 'UL40', 'UJ10', 'JU10']),
 34: (LNA.format(a='sixth', b='first', c='second', d='third', e='fourth') + NOTE + '||\\( \\text{ZWX42} : \\text{BBD84} :: \\text{ALP61} : \\text{CQV122} :: ? : \\text{LMT92} \\)',
      ['JNN84', 'JHN46', 'JHN84', 'JNH46']),
 35: ('Select the option that is related to the fifth number in the same way as the second number is related to the first number and the fourth number is related to the third number.[BR]' + NOTE + '||\\( 9739 : 9697 :: 5302 : 5260 :: 4086 : ? \\)',
      ['4038', '4049', '4040', '4044']),
 36: ('Select the option that is related to the fourth number in the same way as the first number is related to the second number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( 974 : 484 :: ? : 214 :: 1012 : 503 \\)',
      ['434', '439', '424', '435']),
 37: ('In a certain code language, ‘FERAL’ is coded as ‘GFVXG’ and ‘SMEAR’ is coded as ‘TNIXM’. How will ‘PHOTO’ be coded in the same code language?',
      ['PIQQL', 'SHSRJ', 'OKUPJ', 'QISQJ']),
 38: ('In a certain code language, ‘SING’ is coded as ‘57’ and ‘FAIR’ is coded as ‘72’. How will ‘PARTY’ be coded in that code language?', ['53', '55', '57', '61']),
 39: (WRONG + '||DL216, FH343, HD512, KZ720, LV1000, NR1331', ['KZ720', 'HD512', 'FH343', 'DL216']),
 40: (WRONG + '||CAT5, DEA124, EIH243, FNP362, GQV481, HUC600', ['GQV481', 'HUC600', 'CAT5', 'FNP362']),
 41: ('When the Chauhans tried to expand towards the west and the east, from whom did they face opposition?',
      ['Gahadavalas and Turks', 'Chalukyas of Gujarat and Gahadavalas', 'Rajputs and Tughlaqs', 'Khaljis and Chalukyas']),
 42: ('Prasanta Chandra Mahalanobis established the _______.', ['Reserve Bank of India', 'State Bank of India', 'Indian Statistical Institute', 'National Sample Survey Office']),
 43: ('Which one of the following chronological orders (from first to last) of the rule of the early Turkish rulers is correct?',
      ['Qutbuddin Aibak, Shamsuddin Iltutmish, Ghiyasuddin Balban', 'Ghiyasuddin Balban, Qutbuddin Aibak, Shamsuddin Iltutmish',
       'Shamsuddin Iltutmish, Ghiyasuddin Balban, Qutbuddin Aibak', 'Ghiyasuddin Balban, Shamsuddin Iltutmish, Qutbuddin Aibak']),
 44: ('Which of the following Five-Year Plans had the theme “Towards Faster and More Inclusive Growth”?', ['First', 'Fifth', 'Seventh', 'Eleventh']),
 45: ('Sri Lanka is separated from India by the ____.', ['Palk Strait', 'Strait of Malacca', 'Strait of Hormuz', 'Cook Strait']),
 46: ('The landmass of India has an area of ____ million square km.', ['1.28', '2.28', '3.28', '4.38']),
 47: ('The ______ feet high iron pillar at Mehrauli in Delhi speaks volumes about the iron technology of the Gupta period.', ['23', '50', '8', '12']),
 48: ('Which article of the Indian Constitution deals with the power of Parliament to legislate with respect to any matter in the State List while a Proclamation of Emergency is in operation?',
      ['Article 282', 'Article 250', 'Article 263', 'Article 173']),
 49: ('‘Gaarudi Gombe’, performed during major festivals, is a folk dance of which Indian state/Union Territory?', ['West Bengal', 'Karnataka', 'Tripura', 'Jammu and Kashmir']),
 50: ('On the basis of their position in the plant body, meristematic tissues are classified into how many types?', ['2', '3', '4', '5']),
 51: ('In which Indian state/UT is the ‘Three Kings Feast’ celebrated?', ['Goa', 'Ladakh', 'Nagaland', 'Assam']),
 52: ('According to Census 2011, which state had the highest sex ratio in India?', ['Tamil Nadu', 'Kerala', 'Puducherry', 'Goa']),
 53: ('The recoil experienced when a bullet is fired from a gun is an example of ______.',
      ['Newton’s second law of motion', 'Newton’s law of gravitation', 'Newton’s third law of motion', 'Newton’s first law of motion']),
 54: ('In the context of India, which of the following is associated with the “Shiv Shakti Point”?', ['Moon', 'Mars', 'Venus', 'Jupiter']),
 55: ('Which of the following is NOT one of the major categories of workers in India as per Census 2011?',
      ['Cultivators', 'Agricultural Labourers', 'Teachers', 'Household Industry Workers']),
 56: ('Which space agency’s Hubble Space Telescope captured a cosmic ‘bullseye galaxy’ with nine rings?', ['ISRO', 'NASA', 'CNES', 'JAXA']),
 57: ('The principal mineral-bearing belts in __________ are the Vidarbha area and the Konkan area.', ['Maharashtra', 'Goa', 'Madhya Pradesh', 'Gujarat']),
 58: ('The headquarters of the Asian Development Bank is located in __________.', ['the Philippines', 'the USA', 'India', 'China']),
 59: ('In which year was the National Statistical Commission constituted?', ['2006', '2008', '2010', '2012']),
 60: ('Which among the following is a book authored by Jeet Thayil?', ['Fury', 'Low', 'Shame', 'Countdown']),
 61: (FB + 'In cricket, the person seen in the image is called the ______.', ['Batter', 'Bowler', 'Umpire', 'Wicket-keeper']),
 62: (FB + 'The image given below is related to which of the following sports?', ['Badminton', 'Basketball', 'Rugby', 'Cricket']),
 63: ('The construction of the Red Fort began in 1639 and was completed after ____ years.', ['3', '5', '9', '14']),
 64: ('Which of the following is a Sushir Vadya?', ['Hath Ghanti', 'Pena', 'Bargu', 'Sagna']),
 65: ('Whom did Mahatma Gandhi regard as his political mentor?', ['Lala Lajpat Rai', 'Dadabhai Naoroji', 'Subhash Chandra Bose', 'Gopal Krishna Gokhale']),
 66: ('Select the idiom from the given alternatives that has the following meaning.||An offer made without conditions or restrictions, which requires nothing in return',
      ['Keep one on a string', 'Loosen the apron strings', 'With no strings attached', 'Loosen the purse strings']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||The penny drops',
      ['Said when someone suddenly comes to realise or understand something', 'Said when someone suddenly comes to feel angry about something',
       'Said when someone suddenly bends to pick something up', 'Said when someone suddenly comes to feel loved by somebody']),
 68: ('Choose the correctly spelt word from the given options.', ['Conscious', 'Concious', 'Consious', 'Contious']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||He remained <u>nonchallant</u> even when chaos erupted around him, as if nothing could shake his calm.',
      ['nonchalent', 'nonchalant', 'nonchelant', 'No replacement required']),
 70: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||Global health <u>experts</u> warned that the next <u>pandemic</u> could emerge from <u>zoonotick</u> diseases <u>transmitted</u> between animals and humans.',
      ['experts', 'zoonotick', 'pandemic', 'transmitted']),
 71: ('Choose the misspelt word from the given options.', ['Predictable', 'Valuable', 'Sociable', 'Compatable']),
 72: ('Choose the word that is most opposite in meaning to ‘damaged’.', ['Flawless', 'Deteriorated', 'Defaced', 'Broken']),
 73: ('Choose the word that is the antonym of ‘habitual’.', ['Regular', 'Occasional', 'Customary', 'Routine']),
 74: ('Choose the sentence in which the homonym ‘seal’ means a sea animal.',
      ['He put his official seal on the agreement.', 'The lawyer broke the wax seal on the letter.', 'We saw a seal clapping its fins at the zoo.', 'Please seal the envelope properly.']),
 75: (OWS + '||One who rides horses in races professionally', ['Rider', 'Groom', 'Farrier', 'Jockey']),
 76: (OWS + '||The art of preserving an animal’s body by stuffing or mounting it', ['Taxidermy', 'Scrimshaw', 'Oshibana', 'Plastination']),
 77: (PV + '||Shakespeare wrote many plays.',
      ['Many plays were written by Shakespeare.', 'Many plays was written by Shakespeare.', 'Many plays have be written by Shakespeare.', 'Many plays has been written by Shakespeare.']),
 78: (PV + '||Do greenhouse gases cause global warming?',
      ['Is global warming caused by greenhouse gases?', 'Are global warming caused by greenhouse gases?', 'Does global warming caused by greenhouse gases?', 'Do global warming caused by greenhouse gases?']),
 79: (AV + '||Will the project have been completed by the research team before the deadline?',
      ['Has the research team completed the project before the deadline?', 'Is the research team completing the project before the deadline?',
       'Will the research team complete the project before the deadline?', 'Will the research team have completed the project before the deadline?']),
 80: (AV + '||Why aren’t benign tumours rejected by the body?',
      ['Why don’t the body reject benign tumours?', 'Why won’t the body reject benign tumours?', 'Why doesn’t the body reject benign tumours?', 'Why can’t the body reject benign tumours?']),
 81: ('In the given question, a sentence is divided into four parts and given as the alternatives. There is an error in one part. Choose the alternative containing the part of the sentence that has the error.||Between the advantages of being an Indian citizen, freedom to worship one’s own god is of utmost importance for the orthodox.',
      ['Between the advantages of', 'being an Indian citizen,', 'freedom to worship one’s own god is', 'of utmost importance for the orthodox.']),
 82: ('Select the correct alternative to fill in the blank with the correct preposition in the following sentence.||This song is not befitting _______ the Independence Day celebration.',
      ['for', 'to', 'on', 'by']),
 83: (PJ + '||S1. So why develop your financial genius?[BR]A. I can tell you why I have been developing this area of my intelligence.[BR]B. Not because I need to, but because I want to.[BR]C. Only you can answer that.[BR]D. I do it because I want to make money fast.[BR]S2. It is a fascinating learning process.',
      ['BCAD', 'ADBC', 'CADB', 'DBCA']),
 84: (PJ + '||S1. Sofia stood listening to the noise of the departing carriage which bore away her mother and sister.[BR]A. As a child, when some wrong or injustice had been done her, she had cried all alone, when she was in bed, in the dark, and the habit had remained with her.[BR]B. She was left alone, quite alone, as she had always wished to be left.[BR]C. Certainly in these moments of complete solitude the consciousness of a great grief came over her;[BR]D. Now, alone in the great drawing room, beneath the brightly lighted chandelier, her hands inert, her head resting against the back of her chair, her face wore an expression of great sorrow, the vivid reflection of a serious inward conflict.[BR]S2. the sentiment of the reality, long repulsed, became clear, distinct and cruel.',
      ['CBAD', 'BDAC', 'ADCB', 'BADC']),
 85: ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the sentence. If none of the first three options improves the sentence, choose ‘No improvement required’.||If I <u>would be laid off again</u>, I would seriously consider a career switch.',
      ['will be laid off again', 'had been laid off again', 'were to be laid off again', 'No improvement required']),
 86: ('Choose the correct verb form to complete the sentence.[BR]“Startups ______ a cultural shift from job seekers to job creators by fostering entrepreneurial opportunities nationwide.”',
      ['drives', 'drive', 'driving', 'driven']),
 87: ('Choose the correct verb form to complete the sentence from the passage.[BR]“This ecosystem ______ produced over a hundred unicorns, startups valued at over one billion dollars.”',
      ['has', 'have', 'had', 'having']),
 88: ('What does the word ‘synergy’ mean as used in the passage?', ['Conflict', 'Cooperation that leads to a greater effect', 'Separation', 'Competition']),
 89: ('The word ‘flourishing’ in the passage most nearly means ___________.', ['declining', 'ignoring', 'struggling', 'thriving and growing']),
 90: ('Which of the following best summarises the main idea of the passage?',
      ['India’s startup growth is mostly centred in a few large cities with little government support.',
       'The startup ecosystem in India is shrinking due to a lack of innovation.',
       'India’s startup ecosystem is expanding rapidly due to government initiatives, technology adoption and widespread collaboration, contributing significantly to economic and employment growth.',
       'Startups in India only focus on local markets without global ambitions.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Data Interpretation — Line Chart', 4: 'Data Interpretation — Pie Chart (Percentage)',
 5: 'Data Interpretation — Pie Chart (Degrees)', 6: 'Data Interpretation — Bar Graph', 7: 'Ratio — Distribution', 8: 'Geometry — Chords of a Circle',
 9: 'Fractions — Ascending Order', 10: 'Simplification — Decimals', 11: 'Surds — Simplification', 12: 'Number System — Consecutive Odd Numbers',
 13: 'Surds — Square of a Binomial', 14: 'Divisibility by 3', 15: 'Divisibility by 3', 16: 'Average — Odd Natural Numbers', 17: 'Geometry — Lines and Angles',
 18: 'Average — Odd Natural Numbers', 19: 'Geometry — Triangle Angles', 20: 'Geometry — Parallel Lines',
 21: 'Letter Analogy', 22: 'Letter Series', 23: 'Letter Series', 24: 'Letter Cluster Sets', 25: 'Calendar — Date of a Day', 26: 'Calendar — Date of a Day',
 27: 'Calendar — Identical Calendars', 28: 'Seating Arrangement — Linear', 29: 'Seating Arrangement — Circular', 30: 'Figure Analogy', 31: 'Figure Analogy',
 32: 'Figure Analogy', 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy', 36: 'Number Analogy',
 37: 'Coding-Decoding — Letter Shift', 38: 'Coding-Decoding — Letter Values', 39: 'Wrong Term — Letter-Number Series', 40: 'Wrong Term — Letter-Number Series',
 41: 'Medieval History — Rajput Kingdoms', 42: 'Economics — Statistical Institutions', 43: 'Medieval History — Delhi Sultanate', 44: 'Economics — Five-Year Plans',
 45: 'Geography — India and its Neighbours', 46: 'Geography — India: Size and Location', 47: 'Ancient History — Gupta Period', 48: 'Polity — Emergency Provisions',
 49: 'Art & Culture — Folk Dances', 50: 'Biology — Plant Tissues', 51: 'Art & Culture — Festivals', 52: 'Geography — Census 2011', 53: 'Physics — Laws of Motion',
 54: 'Current Affairs — Space', 55: 'Geography — Census 2011', 56: 'Current Affairs — Space', 57: 'Geography — Mineral Resources', 58: 'Static GK — Organisations',
 59: 'Economics — Statistical Institutions', 60: 'Books & Authors', 61: 'Sports — Cricket', 62: 'Sports — Basketball', 63: 'Medieval History — Mughal Architecture',
 64: 'Art & Culture — Musical Instruments', 65: 'Modern History — Freedom Struggle',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Spelling — Misspelt Word',
 71: 'Spelling — Misspelt Word', 72: 'Antonyms', 73: 'Antonyms', 74: 'Homonyms', 75: 'One Word Substitution', 76: 'One Word Substitution',
 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Active & Passive Voice', 80: 'Active & Passive Voice', 81: 'Spot the Error',
 82: 'Fill in the Blanks — Prepositions', 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation', 5: 'quant.data-interpretation',
 6: 'quant.data-interpretation', 7: 'quant.ratio-proportion', 8: 'quant.geometry', 9: 'quant.decimal-fraction', 10: 'quant.simplification',
 11: 'quant.square-cube-root', 12: 'quant.number-system', 13: 'quant.square-cube-root', 14: 'quant.divisibility', 15: 'quant.divisibility',
 16: 'quant.average', 17: 'quant.geometry', 18: 'quant.average', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.analogy-letter', 22: 'reason.series', 23: 'reason.series', 24: 'reason.classification-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.seating-arrangement', 29: 'reason.seating-arrangement', 30: 'reason.figure-analogy',
 31: 'reason.figure-analogy', 32: 'reason.figure-analogy', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed', 35: 'reason.analogy-number',
 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series', 40: 'reason.series',
 41: 'ga.history-medieval', 42: 'ga.economics', 43: 'ga.history-medieval', 44: 'ga.economics', 45: 'ga.geography-india', 46: 'ga.geography-india',
 47: 'ga.history-ancient', 48: 'ga.polity', 49: 'ga.art-culture', 50: 'ga.biology', 51: 'ga.art-culture', 52: 'ga.geography-india', 53: 'ga.physics',
 54: 'ga.current-affairs', 55: 'ga.geography-india', 56: 'ga.current-affairs', 57: 'ga.geography-india', 58: 'ga.static-organizations',
 59: 'ga.economics', 60: 'ga.static-books-authors', 61: 'ga.static-sports', 62: 'ga.static-sports', 63: 'ga.history-medieval', 64: 'ga.art-culture',
 65: 'ga.history-modern',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.spelling',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.homonyms', 75: 'eng.one-word', 76: 'eng.one-word', 77: 'eng.active-passive',
 78: 'eng.active-passive', 79: 'eng.active-passive', 80: 'eng.active-passive', 81: 'eng.error-spotting', 82: 'eng.fill-blanks',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q3 line chart (ST1 65, ST2 126, ST3 135, ST4 148, ST5 165, ST6 95), Q4 pie (P 10%, Q 20%, R 18%, S 12%, T 30%, U 10%), Q5 pie (A 54°, B 36°, C 108°, D 72°, E 60°, F 30°) and Q6 bar graph (A 60, B 90, C 75, D 65, E 80) redrawn from the Testbook PDF pictures; Q19, Q20, Q30–Q32 pictures and the Q61, Q62 photos taken from the PDF (question text at the top of the Q62 photo cropped off)',
    'Q31: option D in the PDF (and in the repeatermock copy) is the same picture as option C, so both were right; option D replaced by a mirror image of option A (the “\\” line with only two circles), key C kept',
    'KEY Q50: the Testbook PDF key is C (4), but meristematic tissues are of three types by position (apical, intercalary, lateral — NCERT Class 9); the GitHub key B (3) is right and is used. Stem given “On the basis of their position in the plant body”',
    'Q69: the underlined word was already spelt correctly (“nonchalant”), so option B and “No replacement required” were both right; the sentence now has “nonchallant”, key B kept',
    'Q15: fourth option “9” from the PDF (the GitHub data had 3 options); stem “What is the value of P?” → “Which of the following can be the value of P?” (2, 5 and 8 all work)',
    'Q8 radius given “correct to one decimal place” (√369 = 19.21); Q28 “to the right of P” → “to the immediate right of P”; Q43 “Aybak” → “Aibak”; Q41 “Khiljis” → “Khaljis”; Q65 “mentor” → “political mentor”; Q55 “occupational categories” → “categories of workers” and “Household Industrial Workers” → “Household Industry Workers” (Census terms)',
    'Q25 premise kept as a supposition (31 May 2016 was actually a Tuesday); Q26 premise is true (31 July 2018 was a Tuesday)',
    'Q9 mixed fractions and Q11, Q13 surds restored (the GitHub text has broken KaTeX and broken Q9 options); Q7 ₹ with commas; Q1, Q2, Q10, Q11 bare-expression stems given “Find the value of the following expression.”; Q24 stem “set of letter clusters are given” → “two sets of letter clusters are given”',
    'Q66 stem reworded; Q67 option C “comes to bends to pick something” → “bends to pick something up”; Q69, Q70, Q85 underlining restored; Q84 cut stem completed from the PDF; small grammar tidy-ups in Q3, Q5, Q6, Q44, Q47, Q48, Q53, Q58, Q59, Q63, Q74, Q75, Q76, Q81, Q85, Q90',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 4, 6, 7, 10, 12, 14, 15, 16, 17, 18, 21, 30, 35, 42, 44, 45, 53, 54, 58, 61, 62, 65, 68, 72, 73, 74, 75, 77, 86, 87, 89, 90],
            hard=[8, 24, 29, 31, 38, 40, 41, 47, 49, 55, 57, 59, 60, 64, 76, 84])
