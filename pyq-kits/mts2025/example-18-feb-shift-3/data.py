META = dict(prefix='ssc-mts-2025-18-feb-shift-3', paper='SSC MTS 2025 Feb 18 Shift 3 (held on 18 Feb 2026)',
            date='18/02/2026', shift=3, dd='18', mon='Feb', year=2025, src='18-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {2: 'stem', 13: 'stem', 14: 'stem', 27: 'both', 28: 'both', 37: 'both', 38: 'both'}
# No Testbook PDF exists for this shift. The pictures come from Adda247's "SSC MTS Similar Paper Held on 18 Feb 2026 S3" PDF
# (the same 90 questions in another order, same keys), read through Claude in Chrome with pdf.js and thresholded to black/white.
# Q2 line chart is our own clean redraw from the values in that picture; Q5's table is typed into the stem (row by row).
FIGSRC = {
    2: ('line', [('B1', 90), ('B2', 130), ('B3', 100), ('B4', 75), ('B5', 60)], "Loan amount (in ₹ '00000)"),
    13: ('png', 'raw/q13_stem.png', None),
    14: ('png', 'raw/q14_stem.png', None),
    27: ('png', 'raw/q27_stem.png', ['raw/q27_opt1.png', 'raw/q27_opt2.png', 'raw/q27_opt3.png', 'raw/q27_opt4.png']),
    28: ('png', 'raw/q28_stem.png', ['raw/q28_opt1.png', 'raw/q28_opt2.png', 'raw/q28_opt3.png', 'raw/q28_opt4.png']),
    37: ('png', 'raw/q37_stem.png', ['raw/q37_opt1.png', 'raw/q37_opt2.png', 'raw/q37_opt3.png', 'raw/q37_opt4.png']),
    38: ('png', 'raw/q38_stem.png', ['raw/q38_opt1.png', 'raw/q38_opt2.png', 'raw/q38_opt3.png', 'raw/q38_opt4.png']),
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
FIGSER = 'In the following figure series, select the figure which can be placed at the sign of question mark (?) from the given alternatives.'
OWS = 'Choose the most suitable one-word substitution for the following.'
PREP = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.'
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed in '
      'the first and last positions respectively and are fixed in their positions. The other four sentences between the first and last '
      'sentences are jumbled up and are numbered A, B, C and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
STAT = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("The growing number of young people who are unable to find a job has become one of our society's most pressing issues. "
                "Young people, despite having access to higher education than ever before, commonly remain outside the workforce in areas "
                "of stable and meaningful employment as a result of mismatches between labour market skills and the education level, the "
                "role of automation, and the lack of job creation. The inability of youth to obtain jobs creates lost productivity, "
                "contributes to psychological distress, and creates a sense of alienation from society. Long-term unemployment will result "
                "in delays in financial independence and limit upward mobility. Addressing this issue requires a systematic and structured "
                "approach that links educational institutions with the demands of the labour market, increases access to vocational and "
                "digital training, and provides access to inclusive economic opportunities. Any successful policy intervention must "
                "therefore combine education, business, and government in order to produce young people who possess the academic "
                "knowledge to work as well as the skills necessary for sustained social and economic growth.")

T = {
 1: (EXPR + '\\( 61 + (16 \\text{ of } 2) - 18 + 36 \\div 6 + 25 \\times 2 - 43 = ? \\)', ['84', '88', '92', '96']),
 2: (FB + "The line chart given below shows the total loan amount (in ₹ '00000) disbursed by 5 different banks B1, B2, B3, B4 and B5 in the year 2024.||The number of loans given by B1 is 1800 and all of them are of equal value. What is the value (in ₹) of each loan?",
     ['5250', '4750', '4500', '5000']),
 3: ('Compute the average of Sundar’s scores across five subjects — English (99 marks), Mathematics (75 marks), Physics (52 marks), Chemistry (97 marks) and Biology (34 marks) — each evaluated out of a maximum of 100.',
     ['73.4', '71.4', '72.6', '82.3']),
 4: ('Which of the following is smaller than \\( \\dfrac{17}{24} \\)?',
     ['\\( \\dfrac{13}{18} \\)', '\\( \\dfrac{5}{7} \\)', '\\( \\dfrac{7}{11} \\)', '\\( \\dfrac{11}{15} \\)']),
 5: ('The table given below shows the import (R1) and export (R2) of vehicles manufactured by 5 companies A, B, C, D and E.[BR]A – R1: 1000, R2: 500[BR]B – R1: 2000, R2: 1000[BR]C – R1: 5000, R2: 500[BR]D – R1: 3000, R2: 1500[BR]E – R1: 8000, R2: 5000||What are the total imports of the vehicles manufactured by the given 5 companies?',
     ['19000', '20000', '17000', '16000']),
 6: ('If \\( \\sqrt{x} = \\dfrac{80}{\\sqrt{4900}} \\), then what is the value of x?',
     ['\\( \\dfrac{64}{49} \\)', '\\( \\dfrac{25}{49} \\)', '\\( \\dfrac{36}{49} \\)', '\\( \\dfrac{81}{49} \\)']),
 7: ('If \\( (6 + 7\\sqrt{2})^2 = 134 + K\\sqrt{2} \\), then what is the value of K?', ['84', '78', '90', '72']),
 8: ('Which least number should be subtracted from 4505 to make it divisible by 8?', ['1', '2', '6', '4']),
 9: (EXPR + '\\( 2[(425)^2 + (375)^2] - (425 + 375)^2 = ? \\)', ['2100', '2500', '3000', '3600']),
 10: ('The average of 7 consecutive even natural numbers is 12. The next 4 consecutive even natural numbers after these 7 even natural numbers are also included. What is the sum of the newly added numbers?',
      ['98', '104', '92', '84']),
 11: ('What is the Highest Common Factor of \\( \\dfrac{9}{14} \\), \\( \\dfrac{27}{35} \\) and \\( \\dfrac{45}{70} \\)?',
      ['\\( \\dfrac{9}{35} \\)', '\\( \\dfrac{9}{14} \\)', '\\( \\dfrac{9}{70} \\)', '\\( \\dfrac{27}{35} \\)']),
 12: ('198 chips and 330 toffees are to be distributed among the maximum number of boys. Each boy gets the same number of chips, and each boy gets the same number of toffees. How many chips does each boy get?',
      ['2', '5', '3', '4']),
 13: (FB + 'In the given figure, AB is parallel to CD and angle ARP = 115 degrees. What is the value (in degrees) of angle DSQ?', ['105', '115', '75', '65']),
 14: (FB + 'In the given figure, PQ = QR and PS = SR. What is the value (in degrees) of angle RSQ?', ['120', '105', '125', '130']),
 15: ('An article is sold at a profit of ₹180. The profit percentage is 40%. What is the selling price of the article?', ['₹620', '₹630', '₹750', '₹700']),
 16: ('Which number is 50% less than 40% of 900?', ['190', '210', '170', '180']),
 17: ('10 men can complete a work in 30 days. How many men can complete \\( \\dfrac{1}{2} \\) of the same work in 15 days?', ['8', '20', '10', '12']),
 18: ('X alone can do a work in 15 days, Y alone can do the same work in 20 days and Z alone can do the same work in 30 days. All three together completed the work. Out of the total wages received by X, Y and Z, X received ₹6,000. What are the total wages (in ₹) received by Y and Z?',
      ['7000', '7200', '7500', '7800']),
 19: ('The lengths of trains A and B are 200 metres and 400 metres respectively. They are running in opposite directions and cross each other in 30 seconds. The speed of train A is 15 m/s. What is the speed (in m/s) of train B?',
      ['15', '5', '25', '10']),
 20: ('The ratio of the downstream speed to the upstream speed of a boat is \\( 9 : 4 \\). What is the ratio of the speed of the boat in still water to the speed of the stream?',
      ['\\( 10 : 3 \\)', '\\( 13 : 5 \\)', '\\( 11 : 2 \\)', '\\( 9 : 7 \\)']),
 21: (SER + '||VV, QP, LJ, GD, BX, ?, RL, MF', ['ZP', 'WR', 'XR', 'WO']),
 22: (SER + '||XY, VV, TR, ?, PG, NZ, LR, JI', ['RJ', 'RM', 'UM', 'SO']),
 23: ('Select the option that is related to the fifth letter cluster in the same way as the second letter cluster is related to the first letter cluster and the fourth letter cluster is related to the third letter cluster.||\\( \\text{PT} : \\text{LG} :: \\text{LY} : \\text{HB} :: \\text{HA} : ? \\)',
      ['FC', 'DZ', 'BZ', 'DW']),
 24: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the other letter clusters of the same set by some logic/rule/relation. From the given alternatives, select the set of letter clusters that follows the same logic/rule/relation.||(IP, CJ, VC)[BR](GR, AL, TE)',
      ['(EF, YX, ST)', '(KM, EG, XZ)', '(SU, MI, GD)', '(AF, UU, OO)']),
 25: ('What will be the sum of the number of Thursdays, Fridays and Sundays in November 2025?', ['13', '12', '14', '15']),
 26: ('The calendar for the year 2007 will be the same as that of which of the following years?', ['2013', '2019', '2031', '2018']),
 27: (FB + FIGAN, FO),
 28: (FB + FIGAN, FO),
 29: ('Select the option that is related to the third letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.[BR]' + NOTE + '||\\( \\text{AK160} : \\text{CO100} :: \\text{BP240} : ? :: \\text{CQ180} : \\text{EU120} \\)',
      ['DT180', 'TC300', 'DU180', 'CU320']),
 30: ('Select the option that is related to the fifth letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the fourth letter-number cluster is related to the third letter-number cluster.[BR]' + NOTE + '||\\( \\text{AMR10} : \\text{CPM99} :: \\text{BKP13} : \\text{DNK168} :: \\text{RTW25} : ? \\)',
      ['WTR625', 'TWR624', 'WRT626', 'TRW624']),
 31: ('In a certain code language, ‘DUDS’ is coded as ‘EWCO’ and ‘SLUM’ is coded as ‘TNTI’. How will ‘MUCH’ be coded in the same language?',
      ['LWDC', 'OYCD', 'OXCF', 'NWBD']),
 32: ('In a certain code language, ‘create brings girls cares’ is coded as ‘nlg tmf nkf khk’, ‘every girls fear above’ is coded as ‘nmh tmf toj wip’ and ‘blood fear cover roads’ is coded as ‘qnd ifl zhd wip’. How will ‘girls fear’ be coded in that language?',
      ['nlg tmf', 'wip nlg', 'qnd wip', 'tmf wip']),
 33: (WRONG + '||ZR150, WW244, TB338, QG432, NL526, JR621', ['ZR150', 'TB338', 'JR621', 'QG432']),
 34: (SER + '||NOT108, STY216, XYD324, ?, HIN540', ['ECI432', 'BEI430', 'CDI432', 'DFI430']),
 35: ('At what time (approximately) between 5 PM and 6 PM will the angle between the hour hand and the minute hand of a clock be \\( 130^\\circ \\) for the first time?',
      ['5:01 PM', '5:04 PM', '5:08 PM', '5:09 PM']),
 36: ('A clock is 5 minutes fast at 11:30 AM and 11 minutes fast at 11:30 PM on the same day. It gains time at a uniform rate. At what time (in AM) on that day did it show the correct time?',
      ['1:30', '2:30', '2:00', '3:00']),
 37: (FB + FIGSER, FO),
 38: (FB + FIGSER, FO),
 39: ('The difference between the present ages of A and B is 10 years. 3 years ago, the ratio of the ages of A and B was \\( 22 : 17 \\). What is the present age of B?',
      ['15 years', '20 years', '37 years', '40 years']),
 40: ('The father’s age 10 years ago was 2 times the age of his son 8 years ago. The son’s age 3 years from now will be 32 years. What is the sum of the present ages of the father and the son?',
      ['81 years', '76 years', '70 years', '74 years']),
 41: ('Which Five Year Plan of India came after the Annual Plans of 1966–1969?', ['Second', 'Fourth', 'Sixth', 'Seventh']),
 42: ('Which of the following was a major issue at the beginning of the First Five Year Plan of India?||I. Influx of refugees[BR]II. Severe food shortage', STAT),
 43: ('What is the name of the devotional philosophy promoted by Sankardeva?',
      ['Dvaita Vedanta', 'Advaita Vedanta', 'Achintya Bheda Abheda', 'Eka Sarana Nama Dharma']),
 44: ('What role do teeth play in the digestion of food?',
      ['They secrete enzymes', 'They crush and grind the food into smaller particles', 'They produce saliva', 'They absorb nutrients from the food']),
 45: ('The breakdown of pyruvate using oxygen takes place in the ______ of a cell.', ['cytoplasm', 'lysosome', 'mitochondria', 'cell membrane']),
 46: ('In which Veda is the river Sarasvati mentioned for the first time?', ['Sama Veda', 'Yajur Veda', 'Atharva Veda', 'Rig Veda']),
 47: ('‘Khupielilie’ is a folk dance of which of the following Indian states?', ['Karnataka', 'Kerala', 'Nagaland', 'Himachal Pradesh']),
 48: ('The ‘Lava’ dance, performed only by males, is a popular folk dance of which Indian Union Territory?',
      ['Chandigarh', 'Ladakh', 'Lakshadweep', 'Andaman and Nicobar Islands']),
 49: ('The Namdapha National Park is in ______.', ['Assam', 'Arunachal Pradesh', 'Karnataka', 'Kerala']),
 50: ('The ‘Madai festival’ is celebrated in which of the following Indian states?', ['Haryana', 'Goa', 'Chhattisgarh', 'Gujarat']),
 51: ('Which festival is a major religious celebration of the Jaintia community in Meghalaya?', ['Kang', 'Bumchu', 'Chaitrual', 'Behdienkhlam']),
 52: ('In which of the following years did Maharaja Ranjit Singh die?', ['1839', '1842', '1845', '1851']),
 53: ('A geostationary satellite completes one revolution around the Earth in approximately ______ hours.', ['6', '12', '24', '48']),
 54: ('What is the first law of motion also known as?', ['Law of acceleration', 'Law of action and reaction', 'Law of momentum', 'Law of inertia']),
 55: ('Which of the following space missions of India was credited with reviving interest in the presence of water on the Moon?',
      ['Chandrayaan-1', 'Chandrayaan-2', 'Chandrayaan-3', 'Aditya-L1']),
 56: ('In the context of the ‘Rasiya’ folk songs of Uttar Pradesh, what does the word ‘bumb’ refer to?',
      ['Mini guitars', 'Soft flutes', 'Heavy cymbals', 'Large drums']),
 57: ('What is the amount of solute present in a given amount of solution known as?', ['Dilution', 'Saturation', 'Concentration', 'Diffusion']),
 58: ('The Tuticorin port is in ______.', ['Tamil Nadu', 'Kerala', 'Goa', 'Maharashtra']),
 59: ('When fruit or vegetable vendors sell farm produce to household consumers, this type of economic activity is included in the ______ sector of the economy.',
      ['Primary', 'Secondary', 'Tertiary', 'Quinary']),
 60: ('Which of the following institutions is the custodian of the foreign exchange reserves in India?',
      ['Ministry of External Affairs', 'Ministry of Finance', 'Ministry of Corporate Affairs', 'Reserve Bank of India']),
 61: ('Which among the following is a book authored by Amitav Ghosh?', ['War Talk', 'Selection Day', 'Gun Island', 'Midnight’s Children']),
 62: ('Who wrote the book ‘Unhappy India’ as a reply to the biased views of the journalist Katherine Mayo?',
      ['Lala Lajpat Rai', 'Rajendra Prasad', 'Bipin Chandra Pal', 'Bal Gangadhar Tilak']),
 63: ('Which of the following is a UNESCO World Heritage Site?',
      ['Kamakhya Temple', 'Meenakshi Temple', 'Kashi Vishwanath Temple', 'Gangaikonda Cholapuram Temple']),
 64: ('The Chhatrapati Shivaji Maharaj Terminus is located in which of the following cities?', ['Mumbai', 'Kolkata', 'Delhi', 'Ahmedabad']),
 65: ('Which of the following is/are correct use(s) of electromagnets?||I. In separating magnetic material from junk[BR]II. In sharpening pencils', STAT),
 66: ('Which of the idioms given in the alternatives has the following meaning?||To take advantage of a set of rules, procedures or structures to achieve a personal or institutional goal, often in a way that is clever, slightly dishonest or exploits loopholes.',
      ['Buck the system', 'Get something out of one’s system', 'Get something out of your system', 'Work the system']),
 67: ('Which of the idioms given in the alternatives has the following meaning?||Describing the shortest, most direct path between two points, measured in a straight line and disregarding any obstacles like roads, rivers or mountains.',
      ['Pull a crow with one', 'As the crow flies', 'Stone the crows', 'Crow about something']),
 68: ('From the alternatives given below, select the correct meaning of the idiom.||A bigger bang for one’s buck',
      ['To begin to put forth more effort in some area', 'To be very healthy',
       'To make money quickly and/or without effort, often through dishonest, unscrupulous or ethically dubious means', 'Greater value for the amount of money one is spending']),
 69: ('Choose the correctly spelt word from the given options.', ['Ocasional', 'Ocassional', 'Occasional', 'Ocasionnal']),
 70: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||His actions were considered an <u>anathima</u> to the entire community, leading to his exile.',
      ['anethema', 'anathama', 'anathema', 'No replacement required']),
 71: ('Match the word with its closest synonym.||Word: Solace', ['Comfort', 'Sorrow', 'Anger', 'Distress']),
 72: ('Which of the following words is the closest synonym of the word ‘special’?', ['Common', 'Ordinary', 'Unique', 'Usual']),
 73: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The minister described the reforms as <u>indispensible</u>, <u>transformative</u> and <u>strategic</u>, though some critics called them <u>premature</u>.',
      ['indispensible', 'transformative', 'strategic', 'premature']),
 74: ('Choose the word that is most opposite in meaning to ‘accompany’.', ['Escort', 'Follow', 'Abandon', 'Attend']),
 75: ('Choose the word that is the antonym of ‘pleasure’.', ['Enjoyment', 'Delight', 'Happiness', 'Pain']),
 76: (OWS + '||A person who studies plants', ['Zoologist', 'Botanist', 'Biologist', 'Horticulturist']),
 77: (OWS + '||One who tells anecdotes in a skilful and amusing way', ['Raconteur', 'Sybarite', 'Martinet', 'Epicurean']),
 78: (PREP + '||Nobody wants to part ______ their money.', ['with', 'from', 'on', 'away']),
 79: (PREP + '||The children ate pancakes ______ burgers for breakfast today.', ['instead of', 'because of', 'owing to', 'again']),
 80: (PREP + '||The poor and the downtrodden were deprived ______ their basic necessities.', ['of', 'up', 'for', 'about']),
 81: ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the sentence. If none of the first three options improves the sentence, choose the option ‘No improvement required’.||The witness was unable to provide a statement <u>consistent to the facts presented earlier</u> in the court.',
      ['consistent with the facts presented earlier', 'consistent on the facts presented earlier', 'consistent of the facts presented earlier', 'No improvement required']),
 82: (PJ + '||S1. Flaw Number Two is that deterrence is premised on fear.[BR]'
      'A. On the contrary, it is the endless, tireless, confrontational work of people who have had the courage to openly denounce them, the marches, the demonstrations, the films, the outrage — that is what has averted, or perhaps only postponed, nuclear war.[BR]'
      'B. It is not some inherent, mystical attribute of nuclear bombs that they automatically inspire thoughts of peace.[BR]'
      'C. But fear is premised on knowledge.[BR]'
      'D. On an understanding of the true extent and scale of the devastation that nuclear war will wreak.[BR]'
      'S2. Deterrence will not and cannot work given the levels of ignorance and illiteracy that hang over our two countries like dense, impenetrable veils.',
      ['ADBC', 'BDAC', 'CDBA', 'BACD']),
 83: (PJ + '||S1. As temperatures climbed, the trees proliferated and came into competition with each other.[BR]'
      'A. Each banyan spread out farther, sometimes doubling back on itself for safety.[BR]'
      'B. Under pressure, it evolved and adapted.[BR]'
      'C. Always it grew higher and crept wider, protecting its parent stem as its rivals multiplied, dropping down trunk after trunk, throwing out branch after branch, until at last it learnt the trick of growing into its neighbour banyan, forming a thicket against which no other tree could strive.[BR]'
      'D. On this continent, the banyan, thriving in the heat and using its complex system of self-rooting branches, gradually established ascendancy over the other species.[BR]'
      'S2. Their complexity became unrivalled, their immortality established.',
      ['BADC', 'DBAC', 'BDCA', 'ABDC']),
 84: (PJ + '||S1. In the village of Sittendorf in Germany there dwelt, a long time ago, a poor but worthy man whose name was Peter Klaus.[BR]'
      'A. He could not have been persuaded for all the money in the world to spend his days in a shop tinkering at a trade.[BR]'
      'B. He liked to be out of doors.[BR]'
      'C. All the people for miles around knew Peter.[BR]'
      'D. He was not fond of hard work.[BR]'
      'S2. He liked to wander at his ease in the fields and the woods, enjoying the sunlight and the flowers and the songs of the birds.',
      ['DBAC', 'CDAB', 'BCDA', 'CABD']),
 85: ('A part of the following sentence is underlined. Choose the option that can replace the underlined part to improve the sentence. If none of the first three options improves the sentence, choose the option ‘No improvement required’.||We must ensure that all the stakeholders are <u>in the same page</u> before beginning the negotiations.',
      ['on the same page', 'on the same plate', 'in the same boat', 'No improvement required']),
 86: ('Which factor contributes to youth unemployment?',
      ['Over-supply of jobs', 'Decline in higher education access', 'Mismatch between skills and market needs', 'Excessive vocational training']),
 87: ('How does long-term unemployment affect young people?',
      ['Prolonged unemployment results in delays in financial independence and limits upward mobility',
       'Prolonged unemployment encourages young individuals to continue on to college or graduate school',
       'Prolonged unemployment builds resiliency and flexibility when entering the highly competitive job market',
       'Prolonged unemployment provides opportunities for young individuals to start their own businesses']),
 88: ('What systematic approach does the passage recommend to address youth unemployment?',
      ['To align education with labour market demands and provide vocational and digital training',
       'To add more theory courses in college, but reduce the number of practical courses',
       'To encourage students to do well in school, but not help them gain other skills',
       'To limit collaboration between educational institutions, businesses and government agencies']),
 89: ('What is the primary reason why collaboration among educational institutions, businesses and government is essential?',
      ['Students are often required to take part in learning activities that require them to memorise large amounts of theoretical information',
       'It produces young people who have both academic knowledge and practical skills for sustained growth',
       'Private businesses can create job opportunities for young people',
       'The government does not work with other partners, but instead provides funding and support to industries by itself']),
 90: ('What underlying principle guides the proposed solutions to youth unemployment?',
      ['New jobs should be created only through automation and new technology.',
       'Colleges and universities should not connect with job training or skills programmes.',
       'Government rules should focus more on theory than on teaching practical skills.',
       'Education should adapt to market needs while promoting inclusive economic opportunities.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Data Interpretation — Line Chart', 3: 'Average — Simple Average', 4: 'Fractions — Comparison',
 5: 'Data Interpretation — Table', 6: 'Surds — Square Roots', 7: 'Surds — Square of a Binomial', 8: 'Divisibility — Rule of 8',
 9: 'Algebraic Identity — Square of a Difference', 10: 'Average — Consecutive Even Numbers', 11: 'HCF of Fractions', 12: 'HCF — Equal Distribution',
 13: 'Geometry — Parallel Lines', 14: 'Geometry — Kite (Congruent Triangles)', 15: 'Profit and Loss — Profit Percentage', 16: 'Percentage — Percentage Less',
 17: 'Time and Work — Man-Days', 18: 'Time and Work — Sharing Wages', 19: 'Trains — Opposite Directions', 20: 'Boats and Streams — Ratio of Speeds',
 21: 'Letter Series — Letter Pairs', 22: 'Letter Series — Letter Pairs', 23: 'Letter Analogy — Opposite Letters', 24: 'Letter Classification — Sets of Clusters',
 25: 'Calendar — Days in a Month', 26: 'Calendar — Repeating Calendars', 27: 'Figure Analogy', 28: 'Figure Analogy',
 29: 'Mixed Analogy — Letter-Number Clusters', 30: 'Mixed Analogy — Letter-Number Clusters', 31: 'Coding-Decoding — Letter Shifts', 32: 'Coding-Decoding — Word Codes',
 33: 'Wrong Term — Letter-Number Series', 34: 'Letter-Number Series', 35: 'Clock — Angle Between the Hands', 36: 'Clock — Fast Clocks',
 37: 'Figure Series', 38: 'Figure Series', 39: 'Problems on Ages — Ratio', 40: 'Problems on Ages',
 41: 'Economics — Five Year Plans', 42: 'Economics — Five Year Plans', 43: 'Medieval History — Bhakti Movement', 44: 'Biology — Human Digestion',
 45: 'Biology — Respiration', 46: 'Ancient History — Vedic Age', 47: 'Art & Culture — Folk Dances', 48: 'Art & Culture — Folk Dances',
 49: 'Geography — National Parks', 50: 'Art & Culture — Festivals', 51: 'Art & Culture — Festivals', 52: 'Modern History — Sikh Empire',
 53: 'Physics — Satellites', 54: 'Physics — Laws of Motion', 55: 'Science & Technology — Space Missions', 56: 'Art & Culture — Folk Music',
 57: 'Chemistry — Solutions', 58: 'Geography — Ports of India', 59: 'Economics — Sectors of the Economy', 60: 'Economics — Reserve Bank of India',
 61: 'Books & Authors', 62: 'Books & Authors', 63: 'Art & Culture — World Heritage Sites', 64: 'Art & Culture — World Heritage Sites', 65: 'Physics — Electromagnets',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Idioms & Phrases', 69: 'Spelling — Correctly Spelt Word', 70: 'Spelling — Replacement',
 71: 'Synonyms', 72: 'Synonyms', 73: 'Spelling — Misspelt Word', 74: 'Antonyms', 75: 'Antonyms', 76: 'One Word Substitution', 77: 'One Word Substitution',
 78: 'Fill in the Blanks — Prepositions', 79: 'Fill in the Blanks — Prepositions', 80: 'Fill in the Blanks — Prepositions', 81: 'Sentence Improvement',
 82: 'Para Jumbles', 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.data-interpretation', 3: 'quant.average', 4: 'quant.decimal-fraction', 5: 'quant.data-interpretation',
 6: 'quant.square-cube-root', 7: 'quant.algebraic-formula', 8: 'quant.divisibility', 9: 'quant.algebraic-formula', 10: 'quant.average',
 11: 'quant.lcm-hcf', 12: 'quant.lcm-hcf', 13: 'quant.geometry', 14: 'quant.geometry', 15: 'quant.profit-loss',
 16: 'quant.percentage', 17: 'quant.time-work', 18: 'quant.time-work', 19: 'quant.time-speed-distance', 20: 'quant.boat-stream',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.classification-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.figure-analogy', 28: 'reason.figure-analogy', 29: 'reason.analogy-mixed', 30: 'reason.analogy-mixed',
 31: 'reason.coding-decoding', 32: 'reason.coding-decoding', 33: 'reason.series', 34: 'reason.series', 35: 'reason.calendar-clock',
 36: 'reason.calendar-clock', 37: 'reason.figure-series', 38: 'reason.figure-series', 39: 'quant.ages', 40: 'quant.ages',
 41: 'ga.economics', 42: 'ga.economics', 43: 'ga.history-medieval', 44: 'ga.biology', 45: 'ga.biology', 46: 'ga.history-ancient',
 47: 'ga.art-culture', 48: 'ga.art-culture', 49: 'ga.geography-india', 50: 'ga.art-culture', 51: 'ga.art-culture', 52: 'ga.history-modern',
 53: 'ga.physics', 54: 'ga.physics', 55: 'ga.current-affairs', 56: 'ga.art-culture', 57: 'ga.chemistry', 58: 'ga.geography-india',
 59: 'ga.economics', 60: 'ga.economics', 61: 'ga.static-books-authors', 62: 'ga.static-books-authors', 63: 'ga.art-culture', 64: 'ga.art-culture',
 65: 'ga.physics',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.idioms-phrases', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.synonyms',
 72: 'eng.synonyms', 73: 'eng.spelling', 74: 'eng.antonyms', 75: 'eng.antonyms', 76: 'eng.one-word', 77: 'eng.one-word',
 78: 'eng.fill-blanks', 79: 'eng.fill-blanks', 80: 'eng.fill-blanks', 81: 'eng.sentence-improvement',
 82: 'eng.para-jumbles', 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'No Testbook PDF exists for this shift: stems, the passage and all pictures were checked against Adda247’s “SSC MTS Similar Paper Held on 18 Feb 2026 S3” PDF (the same 90 questions in another order; all 90 keys agree with the GitHub keys and with our own solving)',
    'Q2 line chart redrawn from that PDF’s picture (B1 90, B2 130, B3 100, B4 75, B5 60); Q5 table typed into the stem (A 1000/500, B 2000/1000, C 5000/500, D 3000/1500, E 8000/5000); Q13, Q14, Q27, Q28, Q37, Q38 pictures taken from the PDF (Q28 options 2 and 3 scaled to the size of the other two)',
    'Q36 “At what time will it show the correct time?” → “did it show” on that day, and “gains time at a uniform rate” added (5 minutes fast at 11:30 AM and gaining 0.5 min an hour, it was right at 1:30 AM); key 1:30 kept',
    'Q35 “for the first time” added and options written as times with PM (5:04 PM is the first time; 130° comes again at about 5:51 PM, not an option)',
    'Q82 stem (missing in the GitHub data) and Q84 cut stem completed from the Adda247 PDF; Q86–Q90 passage and the five question lines (cut in the GitHub data) from the same PDF; Q89 question reworded to one reason (“What is the primary reason why … is essential?”) and option B “graduates” → “young people” as in the passage',
    'Q60 option A “Ministry of Foreign Affairs” → “Ministry of External Affairs” (India’s name for it); Q55 options as Chandrayaan-1/-2/-3 and Aditya-L1; Q48 option D “Andaman and Nicobar Islands”; Q46 “Sam Veda” → “Sama Veda”; Q43 “Shankardeva” → “Sankardeva”',
    'Q6, Q7, Q9, Q11, Q17 maths restored (broken KaTeX in the GitHub text); Q15 Rs. → ₹; Q2 “(in Rs. ’00000)” → ₹; ratios in Q20, Q39 in KaTeX; bare-expression stems Q1 and Q9 given “Find the value of the following expression.”; Q70, Q73, Q81, Q85 underlining restored; opening quotes in Q47, Q50; small grammar tidy-ups in Q10, Q12, Q18, Q19, Q20, Q39, Q40, Q41, Q45, Q52, Q55, Q59, Q60, Q64, Q65, Q66, Q67',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 3, 5, 8, 13, 15, 16, 17, 19, 26, 32, 41, 44, 45, 53, 54, 57, 58, 60, 64, 69, 71, 72, 74, 75, 76, 78, 80, 85, 86, 87],
            hard=[18, 22, 24, 30, 33, 35, 36, 43, 47, 48, 50, 56, 77, 82, 83])
