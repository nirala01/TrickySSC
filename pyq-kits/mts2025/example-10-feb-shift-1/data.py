META = dict(prefix='ssc-mts-2025-10-feb-shift-1', paper='SSC MTS 2025 Feb 10 Shift 1 (held on 10 Feb 2026)',
            date='10/02/2026', shift=1, dd='10', mon='Feb', year=2025, src='10-feb-s1')

# no figure questions in this shift (solution figure only: Q9, see solfig.py)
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
NUM5 = ('Select the option that is related to the fifth number in the same way as the second number is related to the first number '
        'and the fourth number is related to the third number.[BR]' + NOTE + '||')
STAT = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Iron and calcium are two indispensable minerals required for the healthy growth of the human body, especially in children "
                "and women. Iron plays a crucial role in the production of hemoglobin, the pigment that transports oxygen from the lungs to "
                "various tissues. A deficiency of iron often leads to anemia, which is characterized by fatigue, dizziness, and a weakened "
                "immune system. In children, this deficiency may also result in delayed cognitive development and poor academic "
                "performance.[BR]Calcium, on the other hand, is primarily associated with the formation and maintenance of strong bones and "
                "teeth. Inadequate calcium intake during childhood hampers skeletal growth, while in women it increases the risk of "
                "osteoporosis—a condition where bones become porous and fragile. Pregnant and lactating mothers require additional calcium, "
                "as their bodies support not only their own needs but also those of the growing child.[BR]The causes of these deficiencies "
                "are often linked to poor dietary habits, lack of awareness, and socio-economic factors. Diets deficient in green leafy "
                "vegetables, dairy products, and iron-rich foods such as pulses and lean meat significantly contribute to the problem. "
                "Therefore, it becomes imperative to encourage balanced nutrition, timely medical check-ups, and awareness campaigns. Only "
                "then can society combat the silent yet widespread issue of iron and calcium deficiency, ensuring healthier generations in "
                "the future.")

T = {
 1: (EXPR + '\\( 91 - 49 + 84 - (27 + 21) + 38 \\times 2 = ? \\)', ['154', '156', '158', '160']),
 2: (EXPR + '\\( 84 + 47 - 23 + 19 \\div 1 + (26 \\times 1) - 39 = ? \\)', ['114', '116', '118', '120']),
 3: ('Three people, W, X and Y, together start a business by investing ₹4a, ₹20,000 and ₹5b, respectively. W invested his amount for 10 months, while X and Y invested their amounts for 2 months more than W. One year after starting the business, the sum of the profit shares of X and Y was 35% more than the share of W, and the share of X was 80% of the share of Y. Find the sum of the initial investments of W and Y.',
     ['₹58,000', '₹72,000', '₹46,000', '₹65,000']),
 4: ('A bucket has 60 litres of a solution of sugar and water in the ratio 5:1. If 12 litres of the solution are replaced with water, what is the new ratio of sugar to water?',
     ['2:1', '2:3', '3:1', '3:2']),
 5: ('A shopkeeper mixes two kinds of sugar, one costing ₹30/kg and the other ₹50/kg, in the ratio 3:2 by weight. At what price per kg should he sell the mixture so as to gain a 25% profit?',
     ['₹42', '₹48', '₹46.25', '₹47.50']),
 6: ('In a certain examination, 67% of the candidates passed, while 165 candidates failed. Find the total number of candidates who appeared for the examination.',
     ['550', '700', '600', '500']),
 7: ('A town has a population of 75,000, of which 50% are males. Among the males, 35% are literate. It is further known that 45% of the total population is literate. Find the percentage of literate females in the town.',
     ['43%', '55%', '53%', '54%']),
 8: ('A farmer borrowed ₹10,500 from a village cooperative at 7% simple interest per annum. After 2 years, he repaid the amount along with a processing fee of ₹525. Find the total amount he paid back.',
     ['₹12,495', '₹11,970', '₹12,475', '₹12,500']),
 9: ('The square root of the sum of the squares of two numbers is 25. If one number is 15, find the other number.', ['16', '32', '20', '12']),
 10: ('Find the least number that must be added to 10724 to make it a perfect square. Also, find the square root of the resulting perfect square.',
      ['56, 88', '92, 104', '102, 124', '122, 144']),
 11: ('Which of the following is the largest?',
      ['\\( \\dfrac{11}{12} \\)', '\\( \\dfrac{17}{18} \\)', '\\( \\dfrac{23}{24} \\)', '\\( \\dfrac{21}{24} \\)']),
 12: (EXPR + '\\( \\dfrac{0.12}{0.3} - \\dfrac{0.015}{0.5} = ? \\)', ['0.40', '0.37', '0.43', '0.38']),
 13: ('The product of two prime numbers is 21. What is the sum of the two numbers?', ['10', '8', '6', '12']),
 14: ('The sum of a positive number and its cube is 68. What is the value of the number?', ['3', '4', '6', '7']),
 15: (EXPR + '\\( \\sqrt{(46 + 38)^2 - 4 \\times 46 \\times 38} = ? \\)', ['10', '8', '6', '12']),
 16: ('Which of the following numbers is divisible neither by 3 nor by 4?', ['1272', '1236', '3420', '1265']),
 17: ('There are 7 numbers: 34, 46, X, 22, 55, 25 and Y. The average of X and Y is 17.5. What is the average of these 7 numbers?',
      ['34', '33', '28', '31']),
 18: (EXPR + '\\( 1^2 + 2^2 + 3^2 + \\ldots + 25^2 = ? \\)', ['5520', '5525', '5500', '5555']),
 19: ('19 consecutive natural numbers are given in ascending order. The average of the last 7 numbers is 25. What is the average of all 19 numbers?',
      ['19', '17', '20', '15']),
 20: ('The average of 11 consecutive natural numbers is A. What is the sum of the largest and the smallest numbers?', ['4A', '5A', '2A', '3A']),
 21: (SER + '||D, H, N, ?, X, B, H, L, R', ['O', 'R', 'S', 'P']),
 22: ('Select the option that is related to the second letter cluster in the same way as the third letter cluster is related to the fourth letter cluster and the fifth letter cluster is related to the sixth letter cluster.||\\( ? : \\text{TYS} :: \\text{TKR} : \\text{PGN} :: \\text{MOE} : \\text{IKA} \\)',
      ['SAS', 'XCW', 'TVT', 'QYR']),
 23: (SER + '||TO, ?, ZT, CX, FC, II, LP, OX', ['WQ', 'ZQ', 'WR', 'UN']),
 24: (SER + '||RU, TW, XZ, ?, DE, FG, JJ, LL', ['BB', 'CY', 'ZC', 'ZB']),
 25: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the letter clusters of the same set by some logic/rule/relation. From the given alternatives, select a group of letter clusters which follows the same logic/rule/relation.||(LS, FM, UN)[BR](UX, OR, LI)',
      ['(ZI, QJ, XO)', '(AO, UI, FR)', '(FP, CQ, WK)', '(YB, VC, YU)']),
 26: ('What was the day of the week on 9 May 2022?', ['Friday', 'Saturday', 'Sunday', 'Monday']),
 27: ('A person was born on 19 April 2008. What day of the week will it be on his 22nd birthday?', ['Sunday', 'Friday', 'Saturday', 'Tuesday']),
 28: ('5 boys A, B, C, D and E are sitting in a row facing north (not necessarily in the same order). C is in the middle of the row. D and E are to the right of C. A and B are to the left of C. B and D are not at either end of the row.||How many boys are sitting to the left of D?',
      ['2', '1', '0', '3']),
 29: ('7 women P, Q, R, S, T, U and V are sitting in a row facing south (not necessarily in the same order). V is fifth to the left of P. No one is to the right of P. T is exactly in the middle of the row. U is fourth to the right of V. Q is not to the right of V. S is to the immediate left of T.||How many women are sitting between R and Q?',
      ['4', '2', '3', '5']),
 30: ('7 persons P, Q, R, S, T, W and A are sitting in a row facing north (not necessarily in the same order). Only W and A are to the right of Q. The number of persons to the left of R is the same as the number of persons to the right of Q. P is third to the left of T.||If W is to the left of A, then how many persons are sitting between P and A?',
      ['5', '4', '3', '2']),
 31: ('Select the option that is related to the third letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.[BR]' + NOTE + '||\\( \\text{PQ190} : \\text{NM270} :: \\text{MN120} : ? :: \\text{ZV170} : \\text{XR250} \\)',
      ['LK210', 'KL200', 'KJ200', 'JL220']),
 32: ('Select the option that is related to the fourth letter-number cluster in the same way as the first letter-number cluster is related to the second letter-number cluster and the fifth letter-number cluster is related to the sixth letter-number cluster.[BR]' + NOTE + '||\\( \\text{MS246} : \\text{LR100} :: ? : \\text{KD400} :: \\text{TU846} : \\text{ST700} \\)',
      ['JC546', 'LE546', 'JE254', 'EL254']),
 33: ('Select the option that is related to the sixth letter-number cluster in the same way as the first letter-number cluster is related to the second letter-number cluster and the third letter-number cluster is related to the fourth letter-number cluster.[BR]' + NOTE + '||\\( \\text{TFK89} : \\text{CHQ178} :: \\text{UZX63} : \\text{WUR126} :: ? : \\text{POI148} \\)',
      ['LRS74', 'SRL84', 'LSR74', 'RSL74']),
 34: (NUM5 + '\\( 9039 : 9078 :: 3274 : 3313 :: 6476 : ? \\)', ['6515', '6516', '6513', '6511']),
 35: (NUM5 + '\\( 4398 : 4439 :: 8594 : 8635 :: 1338 : ? \\)', ['1379', '1380', '1383', '1377']),
 36: (NUM5 + '\\( 22 : 66 :: 47 : 141 :: 32 : ? \\)', ['90', '64', '96', '72']),
 37: ('In a certain code language, ‘COVER’ is coded as ‘18522153’ and ‘LOST’ is coded as ‘20191512’. How will ‘AGENCY’ be coded in that code language?',
      ['25314571', '25143571', '25351471', '25314751']),
 38: ('In a certain code language, ‘ROGUE’ is coded as ‘USFRZ’ and ‘FIBRE’ is coded as ‘IMAOZ’. How will ‘LEACH’ be coded in the same code language?',
      ['NHZAA', 'NIZYA', 'OIZZC', 'MIYAD']),
 39: (WRONG + '||MP233, HN340, CL447, XJ554, SH661, ME767', ['CL447', 'SH661', 'ME767', 'MP233']),
 40: (WRONG + '||MSO250, IXU252, ECA254, AHG256, WMM258, RRR260', ['WMM258', 'AHG256', 'RRR260', 'IXU252']),
 41: ('Which of the following is an example of a synthetic indicator?||I. Methyl orange[BR]II. Phenolphthalein', STAT),
 42: ('Coal Mines Authority Limited (CMAL), with headquarters at Calcutta, was set up by the Government in May ______ to manage the non-coking coal mines.',
      ['1969', '1971', '1973', '1977']),
 43: ('The Sambhar Lake is in ______.', ['Rajasthan', 'Punjab', 'Gujarat', 'Haryana']),
 44: ('As a river approaches the sea, the speed of the flowing water decreases and the river begins to break up into a number of streams, each of which is called a ______.',
      ['distributary', 'levee', 'floodplain', 'tributary']),
 45: ('Tracheid is a part of which plant tissue?', ['Xylem', 'Phloem', 'Cuticle', 'Bark']),
 46: ('Who killed the last Shunga ruler and founded the Kanva dynasty?', ['Vasudeva', 'Agnimitra', 'Kalashoka', 'Pushyamitra']),
 47: ('‘Kuki’ is a folk dance of which of the following Indian states?', ['Gujarat', 'Karnataka', 'Telangana', 'Nagaland']),
 48: ('‘Chamfuli’, a popular dance performed by men and women in pairs, belongs to which Indian state/Union Territory?',
      ['Assam', 'Lakshadweep', 'Tamil Nadu', 'Uttarakhand']),
 49: ('Where is the ‘International Mango Festival’ primarily celebrated in India?', ['Delhi', 'Shimla', 'Dispur', 'Mysore']),
 50: ('The U R Rao Satellite Centre is in ______.', ['Chennai', 'Bengaluru', 'Kochi', 'Lucknow']),
 51: ('Which of the following planets appears blue from outer space because most of its surface (about 71%) is covered by water?',
      ['Earth', 'Mercury', 'Venus', 'Uranus']),
 52: ('The ‘Jhumti’ song is associated with which Indian state/UT?', ['Jharkhand', 'Andhra Pradesh', 'Lakshadweep', 'Andaman and Nicobar']),
 53: ('According to the Census 2011, India has about _______ villages.', ['3,40,867', '1,40,867', '6,40,867', '8,40,867']),
 54: ('Which of the following acts gave the government enormous powers and allowed the detention of political prisoners without trial for two years?',
      ['Indian Councils Act 1861', 'Indian Councils Act 1892', 'Morley-Minto Act', 'Rowlatt Act']),
 55: ('The child sex ratio in India was _______ females per thousand males in the 2011 Census.', ['927', '980', '960', '919']),
 56: ('Which Indian initiative uses AI to provide internet and digital services in multiple Indian languages?',
      ['Umang', 'DigiYatra', 'Aarogya Setu', 'BHASHINI']),
 57: ('What causes water droplets to form on the outer surface of a glass containing ice-cold water?',
      ['The ice-cold water is evaporating.', 'Water vapour in the air condenses upon contact with the cold glass.',
       'The glass is absorbing moisture from the air.', 'The glass is heating up the surrounding air.']),
 58: ('Legionnaires’ disease, which caused an outbreak in New York in August 2025, is a form of which illness?',
      ['Asthma', 'Pneumonia', 'Tuberculosis', 'Influenza']),
 59: ('Which of the following countries is NOT a part of the Minerals Security Partnership?', ['Australia', 'Canada', 'India', 'China']),
 60: ('Where were the 2006 Winter Olympics held?', ['Turin', 'Moscow', 'Zurich', 'Dras']),
 61: ('‘The Race of My Life’ is the autobiography of which Indian athlete?', ['P. T. Usha', 'Milkha Singh', 'Neeraj Chopra', 'Abhinav Bindra']),
 62: ('In the context of the LPG reforms in India, the opening of the economy has led to a rapid ______.||I. increase in foreign direct investment[BR]II. decrease in foreign exchange reserves',
      STAT),
 63: ('In handball, the number of players of each team on the court, excluding the goalkeeper, is _____.', ['6', '10', '8', '9']),
 64: ('Which of the following institutions was established by Rabindranath Tagore?', ['Presidency College', 'Santiniketan', 'Fort William College', 'Hindu College']),
 65: ('Which revolutionary freedom fighter is popularly remembered as ‘Shaheed-e-Azam’?',
      ['Bhagat Singh', 'Lala Lajpat Rai', 'Chandrashekhar Azad', 'Abbas Ali']),
 66: ('Choose the correctly spelt word from the given options.', ['Nausious', 'Nauseous', 'Naoseous', 'Nouseous']),
 67: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The project turned into a financial <u>quaghmire</u>, trapping investors in endless losses.',
      ['quakmire', 'quagmire', 'quackmire', 'No replacement required']),
 68: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||Mumbai’s new elevated nature walkway preserves <u>indigenious</u> <u>fauna</u> and <u>flora</u> while ensuring minimal <u>intervention</u> during its eco-friendly construction.',
      ['indigenious', 'fauna', 'flora', 'intervention']),
 69: ('Choose the misspelt word from the given options.', ['Brilliance', 'Defiance', 'Opulance', 'Tolerance']),
 70: ('Choose the word that is most opposite in meaning to ‘Delay’.', ['Hasten', 'Postpone', 'Defer', 'Procrastinate']),
 71: ('Choose the word that is the antonym of ‘Incredible’.', ['Unbelievable', 'Ordinary', 'Amazing', 'Extraordinary']),
 72: ('Choose the correct word to complete the sentence.||The hikers were lost in a dense _____ of narrow lanes.', ['maize', 'maze', 'mess', 'mass']),
 73: (OWS + '||The art of motion-picture photography.', ['Calligraphy', 'Cinematography', 'Lithography', 'Photography']),
 74: (OWS + '||The art of beautiful handwriting.', ['Typography', 'Calligraphy', 'Etymology', 'Lithography']),
 75: ('Select the correct alternative to fill in the blank with the correct preposition/prepositional phrase in the following sentence.||_________ some pain in his belly, he could not go to the office the day before yesterday.',
      ['Owing to', 'Apart from', 'According to', 'Besides']),
 76: (PV + '||The traffic department implements new traffic laws to reduce congestion.',
      ['New traffic laws were implemented by the traffic department to reduce congestion.', 'New traffic laws are being implemented by the traffic department to reduce congestion.',
       'New traffic laws have been implemented by the traffic department to reduce congestion.', 'New traffic laws are implemented by the traffic department to reduce congestion.']),
 77: (PV + '||Why did the baker add salt to the cake batter?',
      ['Why is salt added to the cake batter by the baker?', 'Why are salt added to the cake batter by the baker?',
       'Why was salt added to the cake batter by the baker?', 'Why did salt added to the cake batter by the baker?']),
 78: (AV + '||Major breakthroughs in renewable energy have been achieved by scientists in recent decades.',
      ['Scientists achieve major breakthroughs in renewable energy in recent decades.', 'Scientists are achieving major breakthroughs in renewable energy in recent decades.',
       'Scientists achieved major breakthroughs in renewable energy in recent decades.', 'Scientists have achieved major breakthroughs in renewable energy in recent decades.']),
 79: (AV + '||By whom has this programme been authorised?',
      ['Who has authorised this programme?', 'Whom has authorised this programme?', 'This programme has been authorised by whom?', 'By who is this programme authorised?']),
 80: ('Select the correct alternative to fill in the blank with the correct preposition in the following sentence.||The crops are infested ________ exotic pests unknown to this land.',
      ['by', 'along', 'with', 'for']),
 81: ('A part of the following sentence is underlined. Choose the option which can replace the underlined part to improve the sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.||The report suggested that unless corrective steps are taken immediately, <u>the problem would aggravate into</u> an uncontrollable crisis.',
      ['the problem would alleviate', 'the problem will retaliate with', 'the problem would escalate into', 'No improvement required']),
 82: (PJ + '||S1. But in college Ralph’s goals were still hazy and undefined.[BR]'
      'A. Though he continued to take classes here and there in the sciences and in the Department of Business, he also took some lower-division classes in history and philosophy and English.[BR]'
      'B. He first thought he wanted to be a doctor, or a lawyer, and he took pre-medical courses and courses in history of jurisprudence and business-law before he decided he had neither the emotional detachment necessary for medicine, nor the ability for sustained reading and memorization in the Corpus Iuris Civilis, as well as the more modern texts on property and inheritance.[BR]'
      'C. But it never came.[BR]'
      'D. He continually felt he was on the brink of some kind of momentous discovery about himself.[BR]'
      'S2. It was during this time, his lowest ebb, as he jokingly referred back to it later, that he believed he almost became an alcoholic; he was in a fraternity and he used to get drunk every night.',
      ['ADCB', 'BADC', 'DCBA', 'CBAD']),
 83: (PJ + '||S1. There was plenty of fish in the creek, fresh-water bream, cod, cat-fish, and tailers.[BR]'
      'A. Andy would fish for three hours at a stretch if encouraged by a ‘nibble’ or a ‘bite’ now and then – say once in twenty minutes.[BR]'
      'B. The party were fond of fish, and Andy and Dave of fishing.[BR]'
      'C. However, the creek was low, just a chain of muddy water-holes, from the hole with a few bucketfuls in it to the sizable pool with an average depth of six or seven feet, and they could get fish by baling out the smaller holes or muddying up the water in the larger ones till the fish rose to the surface.[BR]'
      'D. The butcher was always willing to give meat in exchange for fish when they caught more than they could eat; but now it was winter, and these fish wouldn’t bite.[BR]'
      'S2. There was the cat-fish, with spikes growing out of the sides of its head, and if you got pricked you’d know it, as Dave said.',
      ['CDBA', 'ADBC', 'BADC', 'ADCB']),
 84: (PJ + '||S1. I was rich and contented; I found pleasure in everything that appeals to a man of thirty-five.[BR]'
      'A. I married a year ago.[BR]'
      'B. A very beautiful, kindly and cultured young lady was my wife.[BR]'
      'C. It was a love match.[BR]'
      'D. She had been a companion to a countess not far from my estate.[BR]'
      'S2. She loved me, and her heart was full of gratitude.',
      ['ADCB', 'ACBD', 'DCBA', 'CBAD']),
 85: ('The following sentence is divided into four parts which are given in the alternatives A, B, C and D. Select the alternative which contains the part of the sentence that has an error.||If you are looking for a free parking space, you might drive on for hours until you find one.',
      ['If you are looking for', 'a free parking space, you', 'might drive on for hours', 'until you find one.']),
 86: ('Identify the correct verb form in the sentence.[BR]“Calcium, on the other hand, ___ primarily associated with the formation and maintenance of strong bones and teeth.”',
      ['are', 'had', 'was', 'is']),
 87: ('Identify the type of sentence.[BR]“A deficiency of iron often leads to anemia.”', ['Exclamatory', 'Interrogative', 'Declarative', 'Imperative']),
 88: ('The word ‘indispensable’ in the sentence “Iron and calcium are two indispensable minerals required for the healthy growth of the human body …” means ________.',
      ['harmful', 'essential', 'temporary', 'avoidable']),
 89: ('In the sentence “… in women it increases the risk of osteoporosis—a condition where bones become porous and fragile”, the antonym of ‘fragile’ is ________.',
      ['weak', 'delicate', 'brittle', 'strong']),
 90: ('According to the passage, why do pregnant and lactating mothers require additional calcium?',
      ['Because they eat less food', 'Because of their role in household work',
       'Because their bodies support both their own needs and those of the growing child', 'Because they avoid dairy products']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Partnership — Capital × Time', 4: 'Mixture & Alligation — Replacement',
 5: 'Mixture & Alligation — Mean Price and Profit', 6: 'Percentage — Pass and Fail', 7: 'Percentage — Population Literacy',
 8: 'Simple Interest — Amount', 9: 'Square Roots — Sum of Squares', 10: 'Square Roots — Least Number to Add',
 11: 'Fractions — Comparison', 12: 'Simplification — Decimal Division', 13: 'Number System — Prime Numbers',
 14: 'Number System — Number and its Cube', 15: 'Simplification — Algebraic Identity', 16: 'Divisibility — Rules of 3 and 4',
 17: 'Average — Missing Terms', 18: 'Number System — Sum of Squares', 19: 'Average — Consecutive Numbers', 20: 'Average — Consecutive Numbers',
 21: 'Letter Series — Alternating Gaps', 22: 'Letter Analogy — Letter Shifts', 23: 'Letter Series — Letter Pairs', 24: 'Letter Series — Letter Pairs',
 25: 'Letter Cluster Sets — Same Rule', 26: 'Calendar — Day of a Date', 27: 'Calendar — Day of a Birthday', 28: 'Seating Arrangement — Linear',
 29: 'Seating Arrangement — Linear (Facing South)', 30: 'Seating Arrangement — Linear', 31: 'Mixed Analogy — Letter-Number Clusters',
 32: 'Mixed Analogy — Letter-Number Clusters', 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Number Analogy', 35: 'Number Analogy',
 36: 'Number Analogy', 37: 'Coding-Decoding — Letter Positions', 38: 'Coding-Decoding — Letter Shifts', 39: 'Letter-Number Series — Wrong Term',
 40: 'Letter-Number Series — Wrong Term',
 41: 'Chemistry — Acid-Base Indicators', 42: 'Economics — Coal Sector', 43: 'Geography — Lakes of India', 44: 'Geography — River Landforms',
 45: 'Biology — Plant Tissues', 46: 'Ancient History — Kanva Dynasty', 47: 'Art & Culture — Folk Dances', 48: 'Art & Culture — Folk Dances',
 49: 'Art & Culture — Fairs and Festivals', 50: 'Space Organisations — ISRO Centres', 51: 'Geography — Solar System',
 52: 'Art & Culture — Folk Songs', 53: 'Geography — Census 2011', 54: 'Modern History — Rowlatt Act', 55: 'Geography — Census 2011',
 56: 'Government Schemes — Digital India', 57: 'Physics — Condensation', 58: 'Current Affairs — Health 2025',
 59: 'Current Affairs — International Groupings', 60: 'Sports — Olympic Venues', 61: 'Books & Authors — Autobiographies',
 62: 'Economics — LPG Reforms', 63: 'Sports — Number of Players', 64: 'Modern History — Rabindranath Tagore',
 65: 'Modern History — Freedom Fighters',
 66: 'Spelling — Correct Word', 67: 'Spelling — Replacement', 68: 'Spelling — Misspelt Word', 69: 'Spelling — Misspelt Word', 70: 'Antonyms',
 71: 'Antonyms', 72: 'Fill in the Blanks — Confusable Words', 73: 'One Word Substitution', 74: 'One Word Substitution',
 75: 'Fill in the Blanks — Prepositional Phrases', 76: 'Active & Passive Voice', 77: 'Active & Passive Voice', 78: 'Active & Passive Voice',
 79: 'Active & Passive Voice', 80: 'Fill in the Blanks — Prepositions', 81: 'Sentence Improvement — Word Choice', 82: 'Para Jumbles',
 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Spot the Error — Phrasal Verbs',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.partnership', 4: 'quant.mixture-alligation', 5: 'quant.mixture-alligation',
 6: 'quant.percentage', 7: 'quant.percentage', 8: 'quant.simple-interest', 9: 'quant.square-cube-root', 10: 'quant.square-cube-root',
 11: 'quant.decimal-fraction', 12: 'quant.decimal-fraction', 13: 'quant.number-system', 14: 'quant.number-system', 15: 'quant.simplification',
 16: 'quant.divisibility', 17: 'quant.average', 18: 'quant.number-system', 19: 'quant.average', 20: 'quant.average',
 21: 'reason.series', 22: 'reason.analogy-letter', 23: 'reason.series', 24: 'reason.series', 25: 'reason.analogy-letter',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.seating-arrangement', 29: 'reason.seating-arrangement',
 30: 'reason.seating-arrangement', 31: 'reason.analogy-mixed', 32: 'reason.analogy-mixed', 33: 'reason.analogy-mixed',
 34: 'reason.analogy-number', 35: 'reason.analogy-number', 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding',
 39: 'reason.series', 40: 'reason.series',
 41: 'ga.chemistry', 42: 'ga.economics', 43: 'ga.geography-india', 44: 'ga.geography-india', 45: 'ga.biology', 46: 'ga.history-ancient',
 47: 'ga.art-culture', 48: 'ga.art-culture', 49: 'ga.art-culture', 50: 'ga.static-organizations', 51: 'ga.geography-world', 52: 'ga.art-culture',
 53: 'ga.geography-india', 54: 'ga.history-modern', 55: 'ga.geography-india', 56: 'ga.static-schemes', 57: 'ga.physics', 58: 'ga.current-affairs',
 59: 'ga.current-affairs', 60: 'ga.static-sports', 61: 'ga.static-books-authors', 62: 'ga.economics', 63: 'ga.static-sports',
 64: 'ga.history-modern', 65: 'ga.history-modern',
 66: 'eng.spelling', 67: 'eng.spelling', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.antonyms', 71: 'eng.antonyms', 72: 'eng.fill-blanks',
 73: 'eng.one-word', 74: 'eng.one-word', 75: 'eng.fill-blanks', 76: 'eng.active-passive', 77: 'eng.active-passive', 78: 'eng.active-passive',
 79: 'eng.active-passive', 80: 'eng.fill-blanks', 81: 'eng.sentence-improvement', 82: 'eng.para-jumbles', 83: 'eng.para-jumbles',
 84: 'eng.para-jumbles', 85: 'eng.error-spotting',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q33: KEY CLASH — the two example pairs used different letter orders (TFK → HCQ reversed the −3 letters, UZX → WUR did not) and key C “LSR84” broke the ×2 number rule (148 ÷ 2 = 74). Stem pair made consistent as “TFK89 : CHQ178” (each letter −3, arranged 2nd, 3rd, 1st, as in UZX63 : WUR126) and option C “LSR84” → “LSR74”; key C kept — Ashish to confirm',
    'Q55: option A “918” → “927” (the 2001 figure) — 918 is also quoted for the 2011 child sex ratio (Census age data), while 919 is the Primary Census Abstract figure, so the original had two defensible answers (key D 919 kept)',
    'Q54: option B “Indian Councils Act 1891” → “Indian Councils Act 1892” (there is no 1891 Act; the Hindi of the PDF already says 1892); “Morley-Minto act” → “Act”',
    'Q51: “because of its two-thirds surface is covered by water” → “because most of its surface (about 71%) is covered by water” (grammar and the correct share; key Earth kept)',
    'Q44: “streams called ______” → “streams, each of which is called a ______” so that the singular options fit',
    'Q3: Rs. → ₹ and the investors’ names written without quote marks; small grammar tidy-ups in Q4, Q5, Q6, Q7, Q9, Q16, Q17, Q19, Q27, Q28, Q30, Q41, Q42, Q45, Q47, Q53, Q59 (“Minerals Security Partnership”), Q62, Q63; Q53 numbers written with Indian commas',
    'Q11, Q12, Q15, Q18: fractions, square root and squares restored (the source text shows them flat, e.g. “1112”, “12+22+32”); bare-expression stems Q1, Q2, Q12, Q15, Q18 given “Find the value of the following expression.”',
    'Q67, Q68, Q81: underlining restored; Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data), with the dash in “osteoporosis—a condition” restored',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 6, 8, 9, 11, 12, 13, 14, 15, 16, 17, 20, 28, 34, 35, 36, 37, 43, 45, 50, 51, 57, 61, 64, 65, 66, 70, 71, 72, 73, 74,
                  76, 80, 86, 87, 88, 89, 90],
            hard=[3, 7, 10, 19, 25, 29, 33, 40, 42, 47, 48, 52, 53, 55, 59, 82, 83])
