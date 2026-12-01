META = dict(prefix='ssc-mts-2025-11-feb-shift-1', paper='SSC MTS 2025 Feb 11 Shift 1 (held on 11 Feb 2026)',
            date='11/02/2026', shift=1, dd='11', mon='Feb', year=2025, src='11-feb-s1')

# no figure questions in this shift (solution figure only: Q10, see solfig.py)
FIG = {}
FIGSRC = {}

EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
WRONG = 'A series is given with one term wrong. Select the wrong term from the given alternatives.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
OWS = 'Choose the most suitable one-word substitution for the following.'
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed in '
      'the first and last positions respectively and are fixed in their positions. The other four sentences between the first and last '
      'sentences are jumbled up and are numbered A, B, C and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
PV = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'
AV = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
STAT = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

IDM = 'Select the option that is related to the {a} letter-number cluster in the same way as the first letter-number cluster is related to the second letter-number cluster and the fifth letter-number cluster is related to the sixth letter-number cluster.[BR]' + NOTE + '||'
NUMQ = ('Select the option that is related to the {a} number in the same way as the {b} number is related to the {c} number and the {d} number is related to the {e} number.[BR]' + NOTE + '||')
LET = 'Select the option that is related to the {a} letter cluster in the same way as the {b} letter cluster is related to the {c} letter cluster and the {d} letter cluster is related to the {e} letter cluster.||'
SI = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.||'

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Driving is a responsibility that demands attention, discipline, and patience. Many accidents occur because drivers ignore "
                "basic safety rules. In the past, people often drove without wearing seatbelts or helmets, and such negligence resulted in "
                "serious injuries. Today, governments emphasize strict traffic laws, speed limits, and the use of safety gear to reduce "
                "risks. Drivers are also advised to avoid distractions like mobile phones while driving, as even a second's carelessness "
                "may lead to a disaster.[BR]Equally important is maintaining one's vehicle. A driver who keeps his brakes, headlights, and "
                "tires in proper condition ensures not only his safety but also that of others. The roads are shared spaces; therefore, "
                "courtesy and discipline are as essential as technical skills. Driving under the influence of alcohol or drugs is strictly "
                "prohibited, yet it continues to be a major cause of accidents worldwide.[BR]In the future, with the development of "
                "advanced technology, cars will become safer and more intelligent. However, no machine can replace human responsibility. "
                "If every driver follows rules sincerely, respects pedestrians, and remains alert, the number of road mishaps will decline "
                "significantly. Precautions while driving are not just legal requirements; they are moral duties that protect lives.")

T = {
 1: (EXPR + '\\( 62 + 71 - 49 + 34 \\times 2 - (33 + 14) = ? \\)', ['110', '102', '108', '105']),
 2: (EXPR + '\\( 93 - 46 + 72 - (25 + 18) + 33 \\times 2 = ? \\)', ['142', '144', '146', '148']),
 3: (EXPR + '\\( 83 + (19 \\times 2) - 44 + 37 \\div 1 + 26 - 21 = ? \\)', ['119', '121', '123', '125']),
 4: ('A 120-litre solution of salt and water contains 25% salt. If 30 litres of water are added, what is the new percentage of salt in the solution?',
     ['20%', '22%', '24%', '25%']),
 5: ('A man sells 36 bags for ₹3,600 and suffers a 20% loss. How many bags must he sell for ₹3,200 to make a 60% profit?',
     ['17', '16', '18', '19']),
 6: ('The ratio of the income to the expenditure of a town is 7:6. If the income is ₹3,500, what is the saving?',
     ['₹600', '₹400', '₹500', '₹900']),
 7: ('In an election between two candidates, one got 55% of the total valid votes. If 20% of the votes were invalid and the total number of votes was 9,000, how many valid votes did the other candidate get?',
     ['2240', '2440', '3240', '3440']),
 8: ('A and B start a business with capitals of ₹20,000 and ₹45,000 respectively. If the profit is divided in the ratio 2:3, find the ratio of the time periods of investment of A and B.',
     ['2:5', '3:2', '1:5', '5:2']),
 9: ('Find the least number that must be added to 5600 to make it a perfect square.', ['15', '20', '25', '30']),
 10: ('A square park has an area equal to the area of a rectangle whose length exceeds its breadth by 9 m, and the breadth of the rectangle is half the side of the square. Find the side of the square.',
      ['6 m', '3 m', '5 m', '2 m']),
 11: ('The population of a town increases by 13% annually. If the present population is 43,000, what will it be after 3 years (approximately)?',
      ['72,047', '56,047', '52,047', '62,047']),
 12: ('Which of the following lies between \\( 1\\dfrac{3}{5} \\) and \\( 2\\dfrac{1}{5} \\)?',
      ['\\( \\dfrac{18}{11} \\)', '\\( \\dfrac{14}{9} \\)', '\\( \\dfrac{9}{4} \\)', '\\( \\dfrac{14}{6} \\)']),
 13: (EXPR + '\\( 0.0007 + 0.07 + 0.007 + 0.7 = ? \\)', ['0.7070', '0.7777', '0.0707', '0.7770']),
 14: ('The product of two consecutive even numbers is 624. What is the sum of the two numbers?', ['54', '46', '44', '50']),
 15: ('The difference of the squares of two consecutive odd numbers is 24. What is the sum of the two numbers?', ['10', '12', '14', '16']),
 16: ('Which of the following numbers is NOT divisible by 11?', ['1235', '4862', '1254', '1639']),
 17: ('The number 28P3 is divisible by 11. What is the value of P?', ['3', '5', '7', '9']),
 18: ('The average of the first N odd natural numbers is 27. What is the value of N?', ['23', '25', '27', '29']),
 19: ('The average of 8 consecutive odd natural numbers is 24. Which is the smallest of these 8 numbers?', ['15', '13', '17', '19']),
 20: ('The average of three values is 50. The first value is half of the third value, and the third value is 30 more than the second value. What is the first value?',
      ['36', '42', '30', '28']),
 21: (SER + '||28, 57, 115, 231, 463, 927, ?, 3711', ['1853', '1855', '1856', '1852']),
 22: (SER + '||G, D, X, U, O, L, F, ?', ['C', 'A', 'F', 'D']),
 23: (LET.format(a='fourth', b='first', c='second', d='fifth', e='sixth') + '\\( \\text{ST} : \\text{UW} :: ? : \\text{FJ} :: \\text{QI} : \\text{SL} \\)',
      ['DG', 'GJ', 'DH', 'FG']),
 24: (SER + '||MJ, KF, IB, ?, ET, CP, AL, YH', ['DX', 'GX', 'EZ', 'GY']),
 25: ('Select the option that is related to the fifth letter cluster in the same way as the second letter cluster is related to the first letter cluster and the fourth letter cluster is related to the third letter cluster.||\\( \\text{FO} : \\text{DK} :: \\text{RY} : \\text{PU} :: \\text{QB} : ? \\)',
      ['QX', 'OU', 'OX', 'QY']),
 26: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the letter clusters of the same set by some logic/rule/relation. From the given alternatives, select a group of letter clusters which follows the same logic/rule/relation.||(ND, PF, RH)[BR](QP, SR, UT)',
      ['(GN, IM, KQ)', '(CS, EQ, GV)', '(WN, YT, AT)', '(KJ, ML, ON)']),
 27: ('The 5th of a month is a Tuesday, and this month has 31 days. Which day of the week will the 12th of the next month be?',
      ['Sunday', 'Thursday', 'Saturday', 'Friday']),
 28: ('A person was born on 27 May 2009. Which day of the week will his 23rd birthday fall on?', ['Wednesday', 'Thursday', 'Tuesday', 'Friday']),
 29: ('If 2 January 2400 is supposed to be a Thursday, then which day of the week will 18 May 2403 be?', ['Friday', 'Saturday', 'Thursday', 'Sunday']),
 30: ('5 persons P, B, C, G and H are sitting around a circular table facing the centre (not necessarily in the same order). B is sitting to the immediate left of C. Neither G nor H is an immediate neighbour of C. H is sitting second to the right of P.||Who are the immediate neighbours of H?',
      ['G and P', 'P and C', 'C and B', 'B and G']),
 31: ('The diameters of 6 circles A, B, C, D, E and F are compared. No two circles have the same diameter. The diameter of A is more than that of only E. The diameter of C is more than that of F but less than that of B. The diameter of D is not more than that of F. If the diameter of A is 50, then which of the following can be the diameter of B?',
      ['53', '49', '45', '44']),
 32: ('7 males A, B, C, D, E, F and G are sitting in a row facing north (not necessarily in the same order). Only four males are to the left of A. B is an immediate neighbour of both A and C. D is third to the left of E. F is not an immediate neighbour of E.||Who is sitting between D and G?',
      ['B', 'E', 'F', 'A']),
 33: (IDM.format(a='fourth') + '\\( \\text{QV105} : \\text{RS385} :: ? : \\text{IT700} :: \\text{BT505} : \\text{CQ785} \\)',
      ['HW420', 'HV320', 'WH320', 'WI420']),
 34: (IDM.format(a='fourth') + '\\( \\text{KIH13} : \\text{GED169} :: ? : \\text{FSU196} :: \\text{RTX17} : \\text{NPT289} \\)',
      ['JXX14', 'JWY14', 'JWY12', 'KVY14']),
 35: (NUMQ.format(a='second', b='third', c='fourth', d='fifth', e='sixth') + '\\( ? : 820 :: 7957 : 8007 :: 5442 : 5492 \\)',
      ['768', '767', '770', '775']),
 36: (NUMQ.format(a='sixth', b='first', c='second', d='third', e='fourth') + '\\( 34 : 569 :: 859 : 1394 :: ? : 860 \\)',
      ['305', '325', '303', '324']),
 37: ('In a certain code language, ‘CHIEF’ is coded as ‘28’ and ‘COURT’ is coded as ‘74’. How will ‘REPLY’ be coded in that code language?',
      ['70', '73', '76', '72']),
 38: ('In a certain code language, ‘MOTEL’ is coded as ‘OTSAG’ and ‘FANGS’ is coded as ‘HFMCN’. How will ‘VISIT’ be coded in the same code language?',
      ['ZLTDM', 'XNREO', 'VMTEP', 'ZOQCM']),
 39: (WRONG + '||AB2, CF116, EJ230, GN344, JS459, KV572', ['KV572', 'AB2', 'JS459', 'EJ230']),
 40: (WRONG + '||MAL1300, KDH1114, IGD928, GJZ742, FLW556, CPR370', ['CPR370', 'FLW556', 'IGD928', 'MAL1300']),
 41: ('Which of the following is a natural source of acetic acid?', ['Tomato', 'Orange', 'Tamarind', 'Vinegar']),
 42: ('The Seventh Five Year Plan was started in ______.', ['1972', '1975', '1980', '1985']),
 43: ('In human beings, excretory products in the form of soluble nitrogen compounds are removed by the ______ in the kidneys.',
      ['nephrons', 'urethra', 'ATP', 'xylem']),
 44: ('Chandragupta Maurya defeated the Greek satraps left behind by Alexander in the ______ and integrated the region into an empire that stretched from the northern plains to the Deccan plateau.',
      ['northwest', 'northeast', 'southeast', 'southwest']),
 45: ('The ‘Lion and Peacock’ dance is a folk dance of which Indian State/Union Territory?', ['Ladakh', 'Maharashtra', 'Tamil Nadu', 'Arunachal Pradesh']),
 46: ('Which of the following festivals is known as the ‘100-drum festival’ and is celebrated by the Garo tribe?', ['Wangala', 'Hornbill', 'Chhekar', 'Laru Kaj']),
 47: ('Which of the following rulers was forced to give over half of his territory to the East India Company in 1801?',
      ['Nawab of Awadh', 'Nawab of Bengal', 'Nawab of Bihar', 'Nawab of Orissa']),
 48: ('The motion of the Moon around the Earth is due to the ______.', ['centripetal force', 'magnetic field', 'friction force', 'acceleration']),
 49: ('As of August 2025, Jupiter has ______ moons that are officially recognised by the International Astronomical Union.', ['111', '321', '95', '230']),
 50: ('Which of the following factors affect the distribution of population?||I. Soil[BR]II. Minerals', STAT),
 51: ('In ______, the European Southern Observatory is constructing the Extremely Large Telescope (ELT), poised to be the world’s largest optical telescope.',
      ['Chile', 'India', 'USA', 'France']),
 52: ('Which of the following is correct regarding sound waves?||I. Compression – region of high pressure[BR]II. Rarefaction – region of low pressure', STAT),
 53: ('The ______ port in Andhra Pradesh is a landlocked harbour.', ['Haldia', 'Visakhapatnam', 'Paradip', 'Tuticorin']),
 54: ('When was the first men’s T20 World Cup played?', ['2007', '2008', '2012', '2004']),
 55: ('‘Mission Coking Coal’ aims to increase India’s domestic raw coking coal production to 140 MT by FY ______.', ['2035-36', '2029-30', '2039-40', '2045-46']),
 56: ('Which of the following books has been written by Ruskin Bond?',
      ['The Namesake', 'Book of Humour', 'The Palace of Illusions', 'The Immortals of Meluha']),
 57: ('In India, the Dedicated Freight Corridor (DFC) project was conceived in ______.', ['2001', '2007', '2009', '2005']),
 58: ('Who is the author of the book ‘Being Indian’?', ['Salman Khurshid', 'Pavan K. Varma', 'Anuja Chandramouli', 'Ravi Subramanian']),
 59: ('Which of the following is NOT a type of judo belt?', ['Rainbow Belt', 'Brown Belt', 'Red and White Belt', 'Black colour Belt']),
 60: ('The Chelliah Committee recommended in January ______ that the prevailing rates of import duties be rationalised and lowered.',
      ['1991', '1995', '1996', '1993']),
 61: ('The Lad Khan Temple is located in which of the following States?', ['Karnataka', 'Tamil Nadu', 'Maharashtra', 'Gujarat']),
 62: ('The gateways of the Sanchi Stupa are known for sculptures depicting scenes from the ______.',
      ['Vedas', 'Ramayana', 'Mahavir Jain’s life', 'Jataka stories']),
 63: ('Which of the following is a postulate of Dalton’s atomic theory?||I. All matter is made of very tiny particles called atoms, which participate in chemical reactions.[BR]II. Atoms are indivisible particles, which cannot be created or destroyed in a chemical reaction.',
      STAT),
 64: ('Which subatomic particle was discovered by J. Chadwick in 1932?', ['Proton', 'Electron', 'Neutron', 'Alpha particle']),
 65: ('Arjuna Award winner Pramod Bhagat is associated with which sport?', ['Hockey', 'Para-Athletics', 'Weightlifting', 'Para-Badminton']),
 66: ('Which of the idioms given in the alternatives has the following meaning?||A detrimental circumstance or detail; a drawback.',
      ['A fly in amber', 'A fly in the ointment', 'A fly on the wall', 'A fly on the wheel']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Catch a weasel asleep',
      ['To surprise someone who is normally alert, shrewd, or on guard',
       'To succeed in extricating oneself from some unpleasant or undesirable situation, duty, or responsibility by tricky, sneaky, or deceitful means',
       'To squeeze out of a narrow space', 'To get some sleep']),
 68: ('Choose the correctly spelt word from the given options.', ['Linaeage', 'Linege', 'Leniage', 'Lineage']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The <u>phlegmeatic</u> soldier stood calm even in the middle of the battlefield chaos.',
      ['phlegmetic', 'phlegmiatic', 'phlegmatic', 'No replacement required']),
 70: ('Choose the word that is most opposite in meaning to ‘disappointing’.', ['Frustrating', 'Discouraging', 'Underwhelming', 'Satisfying']),
 71: ('Choose the word or phrase that is the antonym of ‘How much’.', ['How many', 'How often', 'How little', 'How long']),
 72: ('Choose the correct word to complete the sentence.||The fisherman rowed his small ______ to the shore.', ['boat', 'bote', 'bout', 'boot']),
 73: (OWS + '||One who is all-powerful', ['Omnipotent', 'Omniscient', 'Omnipresent', 'Omnivorous']),
 74: (OWS + '||The fear of open spaces or crowds', ['Arachnophobia', 'Agoraphobia', 'Astraphobia', 'Pyrophobia']),
 75: (PV + '||The teacher had praised the hardworking students.',
      ['The hardworking students had praised the teacher.', 'The hardworking students had been praised by the teacher.',
       'The hardworking students were praised by the teacher.', 'The hardworking students have been praised by the teacher.']),
 76: (PV + '||How does he keep all these ancient clocks in working order?',
      ['How do all these ancient clocks kept in working order by him?', 'How are all these ancient clocks kept in working order by him?',
       'How is all these ancient clocks kept in working order by him?', 'How are all these ancient clocks keep in working order by him?']),
 77: (AV + '||Will the final decision be announced by the committee tomorrow afternoon?',
      ['Does the committee announce the final decision tomorrow afternoon?', 'Is the committee announcing the final decision tomorrow afternoon?',
       'Has the committee announced the final decision tomorrow afternoon?', 'Will the committee announce the final decision tomorrow afternoon?']),
 78: (AV + '||Aren’t the packages inspected before dispatch?',
      ['Doesn’t someone inspect the packages before dispatch?', 'Don’t they inspected the packages before dispatch?',
       'Aren’t they inspecting the packages before dispatch?', 'Can’t they inspect the packages before dispatch?']),
 79: (SI + 'You may get ________ touch with your parents if you need any help.', ['with', 'for', 'in', 'upto']),
 80: ('A part of the following sentence is underlined. Choose the option which can replace the underlined part to improve the sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.||The NGO has been <u>putting up with severe criticism</u> for its methods.',
      ['putting across with severe criticism', 'putting out with severe criticism', 'putting in with severe criticism', 'No improvement required']),
 81: (SI + 'There is no room ________ more than four persons in this lift.', ['to', 'for', 'on', 'of']),
 82: (PJ + '||S1. The next morning I went to see her, but when I entered the hut, she, poor thing, was already stark and cold.[BR]'
      'A. They were good folk.[BR]'
      'B. The babies were left alone.[BR]'
      'C. In dying, she had rolled on to this child and crushed her leg.[BR]'
      'D. The village folk came to the hut, washed the body, laid her out, made a coffin, and buried her.[BR]'
      'S2. What was to be done with them?',
      ['CDAB', 'BCDA', 'ACDB', 'DCAB']),
 83: (PJ + '||S1. One day in autumn, on my way back from a remote part of the country, I caught cold and fell ill.[BR]'
      'A. He prescribed me the usual sudorific, ordered a mustard plaster to be put on, very deftly slid a five-ruble note up his sleeve, coughing drily and looking away as he did so, and then was getting up to go home, but somehow fell into talk and remained.[BR]'
      'B. I was exhausted with feverishness; I foresaw a sleepless night and was glad of a little chat with a pleasant companion.[BR]'
      'C. Fortunately, the fever attacked me in the district town at the inn; I sent for the doctor.[BR]'
      'D. In half an hour the district doctor appeared, a thin, dark-haired man of middle height.[BR]'
      'S2. Tea was served.',
      ['ADCB', 'BDAC', 'CDAB', 'DACB']),
 84: (PJ + '||S1. There was another guest who interested me.[BR]'
      'A. He was a personage.[BR]'
      'B. At first glance one could tell he was an honoured guest and stood in the same relation to the host as the host to the gentleman of the whiskers.[BR]'
      'C. But he was of quite a different order.[BR]'
      'D. They called him Julian Mastakovich.[BR]'
      'S2. The host and hostess said no end of amiable things to him, were most attentive, wining him, hovering over him, bringing guests up to be introduced, but never leading him to anyone else.',
      ['ADCB', 'CADB', 'BDCA', 'DACB']),
 85: ('The following sentence is divided into four parts which are given in the alternatives A, B, C and D. Select the alternative which contains the part of the sentence that has an error.||However, on the evening, he returned with one foot limping because his heel was wounded.',
      ['However, on the', 'evening, he returned with', 'one foot limping because', 'his heel was wounded.']),
 86: ('Rewrite the sentence in passive voice.[BR]“Governments emphasize strict traffic laws.”',
      ['Strict traffic laws are emphasized by governments.', 'Governments are emphasized by strict traffic laws.',
       'Governments were emphasizing strict traffic laws.', 'Strict traffic laws emphasize governments.']),
 87: ('Identify the degree of comparison in the phrase “cars will become safer and more intelligent”.',
      ['Positive degree', 'Comparative degree', 'Superlative degree', 'Past degree']),
 88: ('Choose the synonym of ‘negligence’.', ['Carelessness', 'Discipline', 'Attention', 'Strictness']),
 89: ('Identify a word that is a homonym.', ['Every', 'Essential', 'Right', 'Influence']),
 90: ('Why does the passage state that “no machine can replace human responsibility” even though future cars will be safer and more intelligent?',
      ['Because machines are not allowed on all roads', 'Because technology is always unsafe', 'Because pedestrians will not follow rules',
       'Because machines cannot make ethical decisions and drivers must remain alert']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Simplification — BODMAS', 4: 'Mixture & Alligation — Adding Water',
 5: 'Profit & Loss — Number of Articles', 6: 'Ratio & Proportion — Income and Expenditure', 7: 'Percentage — Elections',
 8: 'Partnership — Ratio of Time', 9: 'Square Roots — Least Number to Add', 10: 'Mensuration — Square and Rectangle',
 11: 'Compound Interest — Population Growth', 12: 'Fractions — Comparison', 13: 'Simplification — Decimal Addition',
 14: 'Number System — Consecutive Even Numbers', 15: 'Number System — Consecutive Odd Numbers', 16: 'Divisibility — Rule of 11',
 17: 'Divisibility — Rule of 11', 18: 'Average — First N Odd Numbers', 19: 'Average — Consecutive Odd Numbers', 20: 'Average — Three Values',
 21: 'Number Series — ×2 + 1', 22: 'Letter Series — Alternating Gaps', 23: 'Letter Analogy — Letter Shifts', 24: 'Letter Series — Letter Pairs',
 25: 'Letter Analogy — Letter Shifts', 26: 'Letter Cluster Sets — Same Rule', 27: 'Calendar — Day of a Date', 28: 'Calendar — Day of a Birthday',
 29: 'Calendar — Odd Days', 30: 'Seating Arrangement — Circular', 31: 'Ranking — Comparison of Sizes', 32: 'Seating Arrangement — Linear',
 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy', 36: 'Number Analogy',
 37: 'Coding-Decoding — Letter Positions', 38: 'Coding-Decoding — Letter Shifts', 39: 'Letter-Number Series — Wrong Term',
 40: 'Letter-Number Series — Wrong Term',
 41: 'Chemistry — Natural Sources of Acids', 42: 'Economics — Five Year Plans', 43: 'Biology — Excretory System',
 44: 'Ancient History — Mauryan Empire', 45: 'Art & Culture — Folk Dances', 46: 'Art & Culture — Fairs and Festivals',
 47: 'Modern History — Subsidiary Alliance', 48: 'Physics — Circular Motion', 49: 'Geography — Solar System',
 50: 'Geography — Population Distribution', 51: 'Science & Technology — Telescopes', 52: 'Physics — Sound Waves',
 53: 'Geography — Ports of India', 54: 'Sports — Cricket', 55: 'Economics — Coal Sector', 56: 'Books & Authors',
 57: 'Geography — Transport (Railways)', 58: 'Books & Authors', 59: 'Sports — Judo', 60: 'Economics — Tax Reforms',
 61: 'Art & Culture — Temple Architecture', 62: 'Art & Culture — Buddhist Architecture', 63: 'Chemistry — Atomic Theory',
 64: 'Chemistry — Structure of Atom', 65: 'Sports — Awards and Players',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correct Word', 69: 'Spelling — Replacement', 70: 'Antonyms', 71: 'Antonyms',
 72: 'Fill in the Blanks — Confusable Words', 73: 'One Word Substitution', 74: 'One Word Substitution', 75: 'Active & Passive Voice',
 76: 'Active & Passive Voice', 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Fill in the Blanks — Prepositions',
 80: 'Sentence Improvement — Phrasal Verbs', 81: 'Fill in the Blanks — Prepositions', 82: 'Para Jumbles', 83: 'Para Jumbles', 84: 'Para Jumbles',
 85: 'Spot the Error — Prepositions',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.simplification', 4: 'quant.mixture-alligation', 5: 'quant.profit-loss',
 6: 'quant.ratio-proportion', 7: 'quant.percentage', 8: 'quant.partnership', 9: 'quant.square-cube-root', 10: 'quant.mensuration',
 11: 'quant.compound-interest', 12: 'quant.decimal-fraction', 13: 'quant.decimal-fraction', 14: 'quant.number-system', 15: 'quant.number-system',
 16: 'quant.divisibility', 17: 'quant.divisibility', 18: 'quant.average', 19: 'quant.average', 20: 'quant.average',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.series', 25: 'reason.analogy-letter',
 26: 'reason.analogy-letter', 27: 'reason.calendar-clock', 28: 'reason.calendar-clock', 29: 'reason.calendar-clock',
 30: 'reason.seating-arrangement', 31: 'reason.ranking-arrangement', 32: 'reason.seating-arrangement', 33: 'reason.analogy-mixed',
 34: 'reason.analogy-mixed', 35: 'reason.analogy-number', 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding',
 39: 'reason.series', 40: 'reason.series',
 41: 'ga.chemistry', 42: 'ga.economics', 43: 'ga.biology', 44: 'ga.history-ancient', 45: 'ga.art-culture', 46: 'ga.art-culture',
 47: 'ga.history-modern', 48: 'ga.physics', 49: 'ga.geography-world', 50: 'ga.geography-world', 51: 'ga.static-misc', 52: 'ga.physics',
 53: 'ga.geography-india', 54: 'ga.static-sports', 55: 'ga.economics', 56: 'ga.static-books-authors', 57: 'ga.geography-india',
 58: 'ga.static-books-authors', 59: 'ga.static-sports', 60: 'ga.economics', 61: 'ga.art-culture', 62: 'ga.art-culture', 63: 'ga.chemistry',
 64: 'ga.chemistry', 65: 'ga.static-sports',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.antonyms', 71: 'eng.antonyms',
 72: 'eng.fill-blanks', 73: 'eng.one-word', 74: 'eng.one-word', 75: 'eng.active-passive', 76: 'eng.active-passive', 77: 'eng.active-passive',
 78: 'eng.active-passive', 79: 'eng.fill-blanks', 80: 'eng.sentence-improvement', 81: 'eng.fill-blanks', 82: 'eng.para-jumbles',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.error-spotting',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q81: “no room for more than four persons in this life” → “in this lift” (misprint; key ‘for’ kept)',
    'Q83: cut stem completed from the Testbook PDF (the GitHub data had only the instruction — S1, A–D and S2 were missing)',
    'Q12: mixed fractions restored (the source text shows “1 (3)/(5) & 2 (1)/(5)” and the PDF “135 & 215”); options written as fractions',
    'Q29: kept as a supposition (“If 2 January 2400 is supposed to be a Thursday”) — by the calendar it is a Sunday; the answer only needs the gap of 1232 days (0 odd days), so key Thursday stands',
    'Q5, Q8: Rs → ₹; bare-expression stems Q1, Q2, Q3, Q13 given “Find the value of the following expression.”; analogy and ratio stems KaTeX-wrapped',
    'Q65: “Arjun Award” → “Arjuna Award”; Q47 “rulers forced” → “rulers was forced”; Q50 “factor affect” → “factors affect”; Q56 “book has” → “books has”; Q61 “state” → “States”; Q53 “land locked” → “landlocked”',
    'Q66: “has the meaning?” → “has the following meaning?”; Q69, Q80 underlining restored; Q85 instruction tidied; small grammar tidy-ups in Q7, Q8, Q10, Q11, Q16–Q20, Q26, Q27, Q28, Q30–Q32, Q62',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 3, 4, 6, 9, 13, 14, 16, 18, 21, 23, 35, 36, 41, 42, 43, 48, 52, 54, 56, 64, 68, 70, 72, 73, 74, 75, 77, 79, 81, 86, 88, 90],
            hard=[5, 10, 11, 26, 29, 30, 32, 40, 45, 49, 55, 57, 59, 60, 61, 67, 83])
