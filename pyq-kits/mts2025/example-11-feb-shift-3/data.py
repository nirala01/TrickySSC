META = dict(prefix='ssc-mts-2025-11-feb-shift-3', paper='SSC MTS 2025 Feb 11 Shift 3 (held on 11 Feb 2026)',
            date='11/02/2026', shift=3, dd='11', mon='Feb', year=2025, src='11-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {3: 'stem', 4: 'stem', 5: 'stem', 6: 'stem', 18: 'stem', 19: 'stem', 20: 'stem', 30: 'both', 31: 'both', 32: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF pictures; Q18-Q20, Q30-Q32 are black/white rasters of the
# PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes).
FIGSRC = {
    3: ('line', [('C1', 86), ('C2', 89), ('C3', 74), ('C4', 89), ('C5', 73), ('C6', 95)], 'Average marks'),
    4: ('pie_deg', [('S1', 54), ('S2', 126), ('S3', 72), ('S4', 36), ('S5', 48), ('S6', 24)], 'Books (in degrees)'),
    5: ('pie_deg', [('M1', 54), ('M2', 120), ('M3', 72), ('M4', 36), ('M5', 78)], 'Keys (in degrees)'),
    6: ('bar', [('Y1', 78), ('Y2', 85), ('Y3', 69), ('Y4', 74), ('Y5', 90)], 'Number of cars'),
    18: ('png', 'raw/q18_stem.png', None),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    30: ('png', 'raw/q30_stem.png', ['raw/q30_opt1.png', 'raw/q30_opt2.png', 'raw/q30_opt3.png', 'raw/q30_opt4.png']),
    31: ('png', 'raw/q31_stem.png', ['raw/q31_opt1.png', 'raw/q31_opt2.png', 'raw/q31_opt3.png', 'raw/q31_opt4.png']),
    32: ('png', 'raw/q32_stem.png', ['raw/q32_opt1.png', 'raw/q32_opt2.png', 'raw/q32_opt3.png', 'raw/q32_opt4.png']),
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
STAT = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("The rise of job applications through mobile apps and online platforms has created new opportunities for millions seeking "
                "employment. However, this digital revolution has also given fraudsters more chances to exploit job seekers. Scammers design "
                "fake job postings, impersonate recruiters, and conduct sham interviews via messaging apps or social media to extract personal "
                "information and money from innocent candidates.[BR]"
                "Common frauds include fake staffing agencies asking for upfront payments, money laundering schemes involving the misuse of "
                "victims’ bank accounts, and fabricated credit report checks requiring unnecessary fees. Social media platforms like Facebook "
                "and LinkedIn have seen increased misuse, where scammers masquerade as hiring managers offering attractive jobs but ultimately "
                "requesting payment for training or processing fees. Such deceptive practices not only cause financial loss but also expose "
                "victims to identity theft and potential legal trouble.[BR]"
                "Despite widespread awareness campaigns by governments and employment websites, job scams continue growing rapidly and "
                "becoming more sophisticated. Vigilance, verification of job offers through trusted sources, and avoidance of suspicious "
                "upfront payments are essential measures for protection. Understanding how these scams operate can empower job seekers to "
                "navigate digital recruitment safely and securely.")

T = {
 1: (EXPR + '\\( 58 + 79 - (31 + 25) \\times 2 + 61 - 17 = ? \\)', ['69', '71', '73', '75']),
 2: (EXPR + '\\( 69 + (26 \\times 2) - 44 + 31 - 18 + 42 \\div 2 = ? \\)', ['131', '102', '135', '111']),
 3: (FB + 'The line chart given below shows the average marks obtained by each student of 6 classes C1, C2, C3, C4, C5 and C6 in a school.||The average marks of each student of which class are 100% of the average marks of each student of class C2?',
     ['C3', 'C4', 'C5', 'C1']),
 4: (FB + 'The pie chart given below shows the number of books of 6 subjects in a bookstore. The data is presented in terms of degrees.||The number of books of S2 is 252. What is the total number of books of S1 and S5?',
     ['284', '192', '204', '188']),
 5: (FB + 'The pie chart given below shows the number of keys manufactured by 5 machines. The data is presented in terms of degrees.[BR]Average number of keys manufactured by M3 and M5 = 1500.||What is the total number of keys manufactured by the given 5 machines?',
     ['4800', '6000', '8400', '7200']),
 6: (FB + 'The bar graph given below shows the number of cars produced in the given 5 years.||The number of cars produced in Y4 is approximately what per cent more than the number of cars produced in Y3?',
     ['6%', '6.5%', '7.25%', '5%']),
 7: ('The perpendicular distance from the centre of a circle to a chord is 5 cm. If the length of the chord is 24 cm, find the radius of the circle. Also, find the distance of another chord of length 18 cm from the centre.',
     ['8 cm, \\( 3\\sqrt{14} \\) cm', '13 cm, \\( 2\\sqrt{22} \\) cm', '15 cm, \\( 5\\sqrt{15} \\) cm', '9 cm, \\( 2\\sqrt{35} \\) cm']),
 8: ('The ratio of the number of students in Class A to Class B is \\( 4 : 5 \\). If 8 students are transferred from B to A, the ratio becomes \\( 5 : 6 \\). Find the original number of students in each class.',
     ['A – 352, B – 440', 'A – 302, B – 400', 'A – 362, B – 440', 'A – 352, B – 420']),
 9: ('Which of the following is greater than \\( 0.\\overline{51} \\)?',
     ['\\( 0.\\overline{47} \\)', '\\( 0.4\\overline{9} \\)', '\\( 0.\\overline{49} \\)', '\\( 0.5\\overline{3} \\)']),
 10: (EXPR + '\\( 750\\dfrac{1}{3} + 750\\dfrac{1}{15} + 750\\dfrac{1}{35} + \\dots + 750\\dfrac{1}{99} = ? \\)',
      ['\\( 3750\\dfrac{5}{11} \\)', '\\( 3750\\dfrac{4}{9} \\)', '\\( 3750\\dfrac{6}{11} \\)', '\\( 3751\\dfrac{5}{11} \\)']),
 11: ('If \\( \\sqrt{506.25} = 22.5 \\), then what is the value of \\( \\sqrt{0.00050625} \\)?', ['2.25', '0.225', '0.0225', '0.00225']),
 12: ('The product of three consecutive odd numbers is 1287. What is the sum of the largest and the smallest of the three numbers?', ['18', '20', '22', '28']),
 13: ('If \\( a = 3 + \\sqrt{2} \\) and \\( b = 3 - \\sqrt{2} \\), then what is the value of \\( a^2 + b^2 \\)?', ['24', '22', '21', '20']),
 14: ('How many numbers among 1210, 1331, 1442 and 1553 are divisible by 11?', ['1', '2', '3', '4']),
 15: ('Which of the following numbers is divisible by both 9 and 11?', ['7920', '8250', '8020', '8163']),
 16: ('The average of the first N multiples of 3 is 66. What is the value of N?', ['35', '38', '47', '43']),
 17: ('In a class, the average age of 28 boys is 13 years. Two boys whose ages are x years and 21 years leave the class. If the new average age of the class is 13 years, then what is the value of x?',
      ['7', '5', '10', '13']),
 18: (FB + 'In the given figure, angle ABC = 65 degrees and angle ACD = 120 degrees. What is the value (in degrees) of angle BAC?', ['45', '50', '55', '60']),
 19: (FB + 'In the given figure, what is the value (in degrees) of Q?', ['30', '40', '50', '60']),
 20: (FB + 'In the given figure, AB is parallel to EF, ED is parallel to CB and angle APE is 60 degrees. What is the value (in degrees) of angle EQC?',
      ['60', '120', '150', '90']),
 21: ('Select the option that is related to the fourth letter cluster in the same way as the first letter cluster is related to the second letter cluster and the fifth letter cluster is related to the sixth letter cluster.||\\( \\text{TL} : \\text{GO} :: ? : \\text{DJ} :: \\text{SJ} : \\text{HQ} \\)',
      ['WQ', 'WO', 'VQ', 'YO']),
 22: (SER + '||?, AG, XB, UW, RR, OM, LH, IC', ['AL', 'FJ', 'DL', 'DK']),
 23: (SER + '||MY, KX, IV, GS, ?, CJ, AD, YW', ['EO', 'FR', 'BO', 'EM']),
 24: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the other letter clusters of the same set by some logic/rule/relation. From the given alternatives, select the set of letter clusters that follows the same logic/rule/relation.||(HL, CG, XT)[BR](IU, DP, WK)',
      ['(DC, YB, UY)', '(OU, JX, HC)', '(OI, JH, JS)', '(KU, FP, UK)']),
 25: ('If the month of March 2025 started on a Friday, then which date was the first Monday of August 2025?', ['4', '5', '6', '3']),
 26: ('If the month of June 2017 ended on a Monday, then which date was the first Tuesday of November 2017?', ['1', '2', '4', '3']),
 27: ('The calendar for the year 2021 will be the same as that of which of the following years?', ['2033', '2027', '2043', '2045']),
 28: ('5 persons J, K, L, M and N are sitting in a row facing north (not necessarily in the same order). N and M are at the extreme ends of the row. K is the immediate neighbour of J and M. L is to the left of J.||How many persons are sitting to the right of L?',
      ['0', '1', '2', '3']),
 29: ('The prices of 6 bags B, C, D, E, F and G are compared. No two bags have the same price. The number of bags priced less than B is \\( X - 2 \\). The number of bags priced more than D is X. The price of E is the third lowest. The price of C is less than that of F but more than that of G. The price of D is not the lowest.||The price of which bag is more than that of G but less than that of D?',
      ['C', 'E', 'B', 'F']),
 30: (FB + FIGAN, FO),
 31: (FB + FIGAN, FO),
 32: (FB + FIGAN, FO),
 33: ('Select the option that is related to the fourth letter-number cluster in the same way as the first letter-number cluster is related to the second letter-number cluster and the fifth letter-number cluster is related to the sixth letter-number cluster.[BR]' + NOTE + '||\\( \\text{GH300} : \\text{IJ207} :: ? : \\text{WX307} :: \\text{CD600} : \\text{EF507} \\)',
      ['UX400', 'UV400', 'VU400', 'VX400']),
 34: ('Select the option that is related to the fifth letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the fourth letter-number cluster is related to the third letter-number cluster.[BR]' + NOTE + '||\\( \\text{AD40} : \\text{EJ60} :: \\text{EF60} : \\text{IL90} :: \\text{KM80} : ? \\)',
      ['TO160', 'OT160', 'OS120', 'SO120']),
 35: ('Select the option that is related to the fourth number in the same way as the first number is related to the second number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( 6774 : 6823 :: ? : 5088 :: 205 : 254 \\)',
      ['5039', '5043', '5041', '5036']),
 36: ('Select the option that is related to the third number in the same way as the second number is related to the first number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 134 : 258 :: 310 : ? :: 125 : 240 \\)',
      ['616', '613', '610', '601']),
 37: ('In a certain code language, ‘GRASS’ is coded as ‘HSEPN’ and ‘AFORE’ is coded as ‘BGSOZ’. How will ‘FREAK’ be coded in the same code language?',
      ['GSIXF', 'FQKVH', 'HTIZH', 'FTKWD']),
 38: ('In a certain code language, ‘BEST’ is coded as ‘64’ and ‘TAPE’ is coded as ‘68’. How will ‘FILED’ be coded in that code language?',
      ['112', '101', '105', '107']),
 39: (WRONG + '||MJ108, LD181, KV252, JO324, IH396, HA468', ['KV252', 'IH396', 'LD181', 'MJ108']),
 40: (SER + '||BOT76, ?, LYD292, QDI400, VIN508', ['ISW185', 'GTY184', 'FUX187', 'HVZ183']),
 41: ('Which Rashtrakuta chief overthrew his Chalukya overlord and founded the Rashtrakuta dynasty?', ['Dhruva', 'Dantidurga', 'Amoghavarsha', 'Krishna I']),
 42: ('The Second Five Year Plan of India was completed in ______.', ['1956', '1961', '1965', '1969']),
 43: ('Who were the writers of the ‘Tawarikh’ during the Delhi Sultanate period?||I. Administrators[BR]II. Poets and courtiers', STAT),
 44: ('As per the Industrial Policy Statement, 1977, a tiny unit was one with an investment in machinery and equipment of up to ₹______ lakh.', ['0.5', '1', '5', '10']),
 45: ('Which of the following rivers is known as the ‘Dakshin Ganga’?', ['Narmada', 'Godavari', 'Brahmaputra', 'Brahmani']),
 46: ('A piece of land that is surrounded by water on three sides is known as a ______.', ['strait', 'isthmus', 'peninsula', 'gulf']),
 47: ('Lymph carries digested and absorbed fat from the ______ and drains excess fluid from the extracellular space back into the blood.', ['liver', 'intestine', 'kidneys', 'pancreas']),
 48: ('The theory of Anekantavada is related to which of the following?', ['Lord Mahavira', 'Vishnugupta', 'Lord Buddha', 'Samudragupta']),
 49: ('Which of the following is/are part of the Concurrent List of the Indian Constitution?||I. Public health[BR]II. Trade unions', STAT),
 50: ('‘Shad Pliang’, also known as the ‘plate dance’, is a traditional folk dance of which Indian state?', ['Bihar', 'Punjab', 'Meghalaya', 'Maharashtra']),
 51: ('The reference date for Census 2027 for the Union Territory of Ladakh shall be ______.',
      ['1st day of November 2026', '1st day of December 2026', '1st day of April 2026', '1st day of October 2026']),
 52: ('In which Indian state is the festival of ‘Baithki Holi’ traditionally celebrated?', ['Karnataka', 'Maharashtra', 'Uttarakhand', 'Telangana']),
 53: ('The National Space Day of India is celebrated every year on 23 August to commemorate the ______.',
      ['successful soft-landing of the Vikram lander near the south pole of the Moon', 'establishment of the Indian Space Research Organisation',
       'successful launch of the first satellite of India', 'successful launch of India’s first interplanetary mission']),
 54: ('Why should we wear cotton clothes in summer?',
      ['Cotton clothes prevent any evaporation of sweat.', 'Cotton clothes increase the body temperature by trapping heat.',
       'Cotton clothes absorb sweat and help in its evaporation, which cools the body.', 'Cotton clothes are less absorbent and keep sweat on the skin.']),
 55: ('As per the sectoral composition of the workforce in India (Census 2011), what percentage of the total workforce was engaged in the primary sector?',
      ['34.6%', '54.6%', '64.6%', '61.6%']),
 56: ('In June 2025, the startup accelerator platform ‘WaveX’ invited startups to develop an AI-powered real-time multilingual translation solution named ______.',
      ['ShabdSetu', 'VaniSetu', 'BhashaSetu', 'AnuvaadSetu']),
 57: ('Which state is the sole holder of the country’s perlite resources?', ['Gujarat', 'Andhra Pradesh', 'Assam', 'Punjab']),
 58: ('After which of the following countries joined did BRIC become BRICS?', ['Spain', 'Somalia', 'South Africa', 'Serbia']),
 59: ('In which year did the GDP of India cross the 1 trillion-dollar mark?', ['2007', '2008', '2009', '2006']),
 60: ('Which of the following sports events does NOT use a stick?', ['Polo', 'Hockey', 'Pole vault', 'Shot put']),
 61: ('Who is the author of the book ‘Reimagine Your Life’?', ['Jeet Thayil', 'Neel Mukherjee', 'Vivek Shanbhag', 'Vinita Dawra Nangia']),
 62: ('Which of the following is/are specific warm-up exercises for a kho-kho match?||I. Frog jump[BR]II. Zig-zag running', STAT),
 63: ('Around which fort did the city of Chennai develop?', ['Mehrangarh Fort', 'Fort William', 'Fort St. George', 'Sindhudurg Fort']),
 64: ('The advent of Purandaradasa, in the year ______, marked a very important landmark in the development of Carnatic music.', ['1218', '1310', '1576', '1484']),
 65: ('Who was India’s first woman Merchant Navy captain?', ['Radhika Menon', 'Sheetal Devi', 'Aditi Pant', 'Reshma Nilofer Naha']),
 66: ('Which of the idioms given in the alternatives has the following meaning?||An overly elaborate or ostentatious presentation, event or marketing display that, despite its flashy appearance, often lacks substance or real content.',
      ['Shanks’s pony', 'One-trick pony', 'Flog a dead pony', 'A dog and pony show']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Be waiting in the wings',
      ['To restrict one’s freedom, power or full potential', 'To be protected, tutored, nurtured or cared for by one',
       'To suffer harm, defeat or ruin in the pursuit of something risky', 'To be ready and available to help or replace someone']),
 68: ('Choose the correctly spelt word from the given options.', ['Ocurrence', 'Occurrence', 'Occurence', 'Occurrance']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The detective uncovered the criminal’s <u>nefarious</u> scheme to defraud the elderly.',
      ['nifarious', 'nafarious', 'naferious', 'No replacement required']),
 70: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||Data centre developers warn that high <u>electircity</u> prices and <u>gridlock</u> in the energy network <u>threaten</u> the UK’s <u>ability</u> to host AI infrastructure at scale.',
      ['electircity', 'gridlock', 'threaten', 'ability']),
 71: ('Choose the misspelt word from the given options.', ['Carousel', 'Proppel', 'Apparel', 'Laurel']),
 72: ('Choose the word that is most opposite in meaning to ‘delighted’.', ['Elated', 'Jubilant', 'Displeased', 'Overjoyed']),
 73: ('Choose the word that is the antonym of ‘grabbed’.', ['Released', 'Snatched', 'Seized', 'Clutched']),
 74: ('Choose the sentence in which the homonym ‘date’ means a fruit.',
      ['He asked her out on a dinner date.', 'The date on the coin is from 1947.', 'We bought a box of sweet dates from the market.', 'What’s the date today?']),
 75: (OWS + '||A person who lives only for pleasure', ['Hedonist', 'Miser', 'Altruist', 'Monk']),
 76: (OWS + '||A person who rejects all types of government', ['Anarchist', 'Patriot', 'Democrat', 'Socialist']),
 77: (PV + '||They will announce the results tomorrow.',
      ['The results are announced tomorrow.', 'The results will announced tomorrow.', 'The results will be announced tomorrow.', 'The results were announced tomorrow.']),
 78: (PV + '||Do water birds lay eggs in water or on land?',
      ['Are eggs laid by water birds in water or on land?', 'Do eggs laid by water birds in water or on land?',
       'Did eggs laid by water birds in water or on land?', 'Is eggs laid by water birds in water or on land?']),
 79: (AV + '||Was the speech delivered by the prime minister at the international summit?',
      ['Did the prime minister deliver the speech at the international summit?', 'Has the prime minister delivered the speech at the international summit?',
       'Is the prime minister delivering the speech at the international summit?', 'Will the prime minister deliver the speech at the international summit?']),
 80: (AV + '||When were these pamphlets being distributed?',
      ['When were they distributing these pamphlets?', 'When are they distributing these pamphlets?',
       'When will they distribute these pamphlets?', 'When was the distribution of pamphlets happening?']),
 81: ('In the given question, a sentence is divided into four parts that are given as the alternatives. There is an error in one part. Choose the alternative containing the part of the sentence that has the error.||In their study, they tried to find out the relationship among an organism, its habitat, and the predators present there.',
      ['In their study, they tried to', 'find out the relationship', 'among an organism, its habitat,', 'and the predators present there.']),
 82: ('Select the correct alternative to fill in the blank with the correct preposition in the following sentence.||They are cutting down trees ______ the tune of 1000 tons a month.',
      ['on', 'of', 'by', 'to']),
 83: (PJ + '||S1. Sofia did not raise her eyes from her work, and her slim fingers fairly flew over the delicate lace.[BR]'
      'A. She hummed a few bars of a song and recited a verse, but Sofia appeared not to hear.[BR]'
      'B. But Lulu wandered about the room, moving the ornaments on the shelves or opening a drawer to gaze absently into it.[BR]'
      'C. Then Lulu, who was not blessed with too much patience, decided to put the question boldly, and, planting herself in front of her sister, she asked:[BR]'
      'D. It was clear that she wished either to do or to say something but was abashed by her elder sister’s grave manner.[BR]'
      'S2. “Sofia, do you know what Mademoiselle Jeannette told me?”',
      ['ACDB', 'BDAC', 'CDBA', 'BDCA']),
 84: (PJ + '||S1. He remained a day in order to learn the art, because he thought he might be able to turn it to use later on, if by chance he should fail to find other work in Batavia.[BR]'
      'A. Neither on the first nor the second day had he realised how lonely he was, because he was captivated by the grand idea of earning enough money to buy two buffaloes, whereas his father had never had more than one, and was too excited over the prospect of seeing Adinda again to grieve over his departure.[BR]'
      'B. The following day toward evening he thanked his host and departed.[BR]'
      'C. He had left her in anxious hope.[BR]'
      'D. As soon as it was dark, and no one could see him, he took out the Melatti leaves Adinda had given him, for he was sad, thinking that he would not see her for so long.[BR]'
      'S2. The prospect of seeing her again so occupied his heart that on leaving Badoer and passing the tree, he felt something akin to joy, as if the thirty-six moons were already past.',
      ['ADBC', 'CBDA', 'BDAC', 'DBCA']),
 85: ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the sentence. If none of the first three options improves the sentence, choose the option ‘No improvement required’.||She enjoys hiking in the mountains, swimming in the ocean, <u>and to ride her bike in the park</u> every weekend.',
      ['and ride her bike in the park', 'and to ride her bike around the park', 'and riding her bike in the park', 'No improvement required']),
 86: ('Identify the voice of the following sentence from the passage.[BR]“Scammers design fake job postings to exploit job seekers.”', ['Active voice', 'Passive voice', 'Reflexive voice', 'Causative voice']),
 87: ('In the sentence “Scammers masquerade as hiring managers offering attractive jobs,” what is the part of speech of the word ‘masquerade’?',
      ['Noun', 'Verb', 'Adjective', 'Adverb']),
 88: ('What does the word ‘masquerade’ mean as used in the passage?', ['To dress up for a party', 'To pretend to be someone else', 'To disappear suddenly', 'To ask for a favour']),
 89: ('In the phrase “suspicious upfront payments”, the word ‘suspicious’ is closest in meaning to ______.',
      ['trustworthy and clear', 'common and usual', 'doubtful or questionable', 'fast and efficient']),
 90: ('What are the main types of frauds related to job applications mentioned in the passage, and how do they affect job seekers?',
      ['Fake job postings and false promises, causing financial loss and identity theft.', 'Government job alerts and verified recruitment, ensuring job security.',
       'Real job offers with transparent processes, helping job seekers find employment.', 'Online training programmes providing free certifications to all applicants.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Data Interpretation — Line Chart', 4: 'Data Interpretation — Pie Chart (Degrees)',
 5: 'Data Interpretation — Pie Chart (Degrees)', 6: 'Data Interpretation — Bar Graph', 7: 'Geometry — Circle Chords', 8: 'Ratio — Transfer Between Groups',
 9: 'Number System — Recurring Decimals', 10: 'Simplification — Telescoping Fractions', 11: 'Square Root — Decimal Shift', 12: 'Number System — Consecutive Odd Numbers',
 13: 'Algebraic Identity — Sum of Squares', 14: 'Divisibility — Rule of 11', 15: 'Divisibility — Rules of 9 and 11', 16: 'Average — Multiples of a Number',
 17: 'Average — Persons Leaving', 18: 'Geometry — Exterior Angle of a Triangle', 19: 'Geometry — Concave Quadrilateral (Dart)', 20: 'Geometry — Parallel Lines',
 21: 'Letter Analogy — Opposite Letters', 22: 'Letter Series — Letter Pairs', 23: 'Letter Series — Letter Pairs', 24: 'Letter Classification — Sets of Clusters',
 25: 'Calendar — Day of a Date', 26: 'Calendar — Day of a Date', 27: 'Calendar — Repeating Calendars', 28: 'Seating Arrangement — Linear (Facing North)',
 29: 'Ranking — Price Comparison', 30: 'Figure Analogy', 31: 'Figure Analogy', 32: 'Figure Analogy',
 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy', 36: 'Number Analogy',
 37: 'Coding-Decoding — Letter Shifts', 38: 'Coding-Decoding — Letter Values', 39: 'Wrong Term — Letter-Number Series', 40: 'Letter-Number Series',
 41: 'Medieval History — Rashtrakutas', 42: 'Economics — Five Year Plans', 43: 'Medieval History — Delhi Sultanate Sources', 44: 'Economics — Industrial Policy',
 45: 'Geography — Rivers of India', 46: 'Geography — Landforms', 47: 'Biology — Lymph', 48: 'Ancient History — Jainism', 49: 'Polity — Seventh Schedule',
 50: 'Art & Culture — Folk Dances', 51: 'Current Affairs — Census 2027', 52: 'Art & Culture — Festivals', 53: 'Static GK — Important Days',
 54: 'Physics — Evaporation and Cooling', 55: 'Economics — Workforce', 56: 'Current Affairs — Science & Technology', 57: 'Geography — Minerals',
 58: 'Static GK — International Organisations', 59: 'Economics — Indian GDP', 60: 'Sports — Equipment', 61: 'Books & Authors', 62: 'Sports — Kho-Kho',
 63: 'Modern History — Colonial Cities', 64: 'Art & Culture — Carnatic Music', 65: 'Static GK — Firsts in India',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Spelling — Misspelt Word',
 71: 'Spelling — Misspelt Word', 72: 'Antonyms', 73: 'Antonyms', 74: 'Homonyms', 75: 'One Word Substitution', 76: 'One Word Substitution',
 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Active & Passive Voice', 80: 'Active & Passive Voice', 81: 'Spot the Error',
 82: 'Fill in the Blanks — Prepositions', 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation', 5: 'quant.data-interpretation',
 6: 'quant.data-interpretation', 7: 'quant.geometry', 8: 'quant.ratio-proportion', 9: 'quant.decimal-fraction', 10: 'quant.simplification',
 11: 'quant.square-cube-root', 12: 'quant.number-system', 13: 'quant.algebraic-formula', 14: 'quant.divisibility', 15: 'quant.divisibility',
 16: 'quant.average', 17: 'quant.average', 18: 'quant.geometry', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.analogy-letter', 22: 'reason.series', 23: 'reason.series', 24: 'reason.classification-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.seating-arrangement', 29: 'reason.ranking-arrangement',
 30: 'reason.figure-analogy', 31: 'reason.figure-analogy', 32: 'reason.figure-analogy', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed',
 35: 'reason.analogy-number', 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series', 40: 'reason.series',
 41: 'ga.history-medieval', 42: 'ga.economics', 43: 'ga.history-medieval', 44: 'ga.economics', 45: 'ga.geography-india', 46: 'ga.geography-world',
 47: 'ga.biology', 48: 'ga.history-ancient', 49: 'ga.polity', 50: 'ga.art-culture', 51: 'ga.current-affairs', 52: 'ga.art-culture',
 53: 'ga.static-days-events', 54: 'ga.physics', 55: 'ga.economics', 56: 'ga.current-affairs', 57: 'ga.geography-india', 58: 'ga.static-organizations',
 59: 'ga.economics', 60: 'ga.static-sports', 61: 'ga.static-books-authors', 62: 'ga.static-sports', 63: 'ga.history-modern', 64: 'ga.art-culture',
 65: 'ga.static-misc',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.spelling',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.homonyms', 75: 'eng.one-word', 76: 'eng.one-word',
 77: 'eng.active-passive', 78: 'eng.active-passive', 79: 'eng.active-passive', 80: 'eng.active-passive', 81: 'eng.error-spotting',
 82: 'eng.fill-blanks', 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q3 line chart (C1 86, C2 89, C3 74, C4 89, C5 73, C6 95), Q4 pie (S1 54°, S2 126°, S3 72°, S4 36°, S5 48°, S6 24°), Q5 pie (M1 54°, M2 120°, M3 72°, M4 36°, M5 78°) and Q6 bar graph (Y1 78, Y2 85, Y3 69, Y4 74, Y5 90) redrawn from the Testbook PDF pictures; Q18, Q19, Q20, Q30, Q31, Q32 pictures taken from the PDF',
    'Q60 option A “Javelin Throw” → “Polo” (a javelin is a spear, so it also does not use a stick — two answers); key D (Shot put) kept',
    'Q73 options put in the past tense like “grabbed” (Release → Released); Q53 option A “on the south pole” → “near the south pole” (Chandrayaan-3 landed near it); Q48 “Anekatavada” → “Anekantavada”; Q41 “Amoghvarsha” → “Amoghavarsha”; Q80 option D “were the distribution” → “was the distribution” (distractor kept wrong in meaning, not in grammar)',
    'Q6 stem says “approximately” (5/69 = 7.246%); Q44 Rs. → ₹ and “investment in machinery and equipment of up to”; Q7, Q9, Q10, Q11, Q13 maths restored (broken KaTeX in the GitHub text; Q9 options B 0.4(9 recurring) and C 0.(49 recurring) from the GitHub data — the PDF text drops the bars); Q8 ratios in KaTeX; bare-expression stems Q1, Q2, Q10 given “Find the value of the following expression.”',
    'Q25 and Q26 are suppositions (1 March 2025 was really a Saturday and 30 June 2017 a Friday); keys 5 and 4 follow from the given days',
    'Q32: thin logic (the two shapes inside become one symbol; in both pairs the inner shapes also differ by one side) — key A kept',
    'Q33, Q34, Q83, Q84 cut stems completed from the PDF; Q69, Q70, Q85 underlining restored; Q86–Q90 passage taken from the Testbook PDF (missing in the GitHub data); Q88 “means” → “mean”; small grammar tidy-ups in Q3, Q4, Q5, Q24, Q29, Q42, Q45, Q49, Q55, Q58, Q59, Q60, Q62, Q65, Q66, Q74, Q76, Q81',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 3, 11, 13, 15, 21, 27, 35, 36, 45, 46, 54, 58, 60, 63, 68, 71, 72, 73, 74, 75, 76, 77, 79, 86, 87, 88, 89, 90],
            hard=[7, 10, 23, 24, 29, 38, 39, 44, 51, 55, 56, 57, 61, 64, 65, 66, 83, 84])
