META = dict(prefix='ssc-mts-2025-10-feb-shift-2', paper='SSC MTS 2025 Feb 10 Shift 2 (held on 10 Feb 2026)',
            date='10/02/2026', shift=2, dd='10', mon='Feb', year=2025, src='10-feb-s2')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {3: 'stem', 4: 'stem', 5: 'stem', 6: 'stem', 7: 'stem', 19: 'stem', 20: 'stem', 31: 'both', 32: 'both', 58: 'stem'}
# charts are our own clean redraws from the values in the Testbook PDF pictures; Q19, Q20, Q31, Q32 are black/white rasters of
# the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes; the Q20 picture had a
# strip of question text baked into its top edge, cropped off); Q58 is the "bowled" photo from the PDF (2-bit greyscale).
FIGSRC = {
    3: ('line', [('I1', 45), ('I2', 42), ('I3', 56), ('I4', 50), ('I5', 38)], 'Sales'),
    4: ('line', [('CR1', 74), ('CR2', 96), ('CR3', 79), ('CR4', 60), ('CR5', 76), ('CR6', 75)], 'Petrol consumption (in litres)'),
    5: ('pie_pct', [('A', 12), ('B', 10), ('C', 15), ('D', 14), ('E', 31), ('F', 18)], 'Milk shops (in %)'),
    6: ('bar', [('A', 120), ('B', 150), ('C', 110), ('D', 180), ('E', 140)], 'Number of laptops sold'),
    7: ('bar', [('A', 660), ('B', 960), ('C', 770), ('D', 1125), ('E', 990), ('F', 600)], 'Selling price (in ₹)'),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    31: ('png', 'raw/q31_stem.png', ['raw/q31_opt1.png', 'raw/q31_opt2.png', 'raw/q31_opt3.png', 'raw/q31_opt4.png']),
    32: ('png', 'raw/q32_stem.png', ['raw/q32_opt1.png', 'raw/q32_opt2.png', 'raw/q32_opt3.png', 'raw/q32_opt4.png']),
    58: ('png', 'raw/q58_stem.png', None),
}

# the Testbook PDF key for Q17 is B (P = 3 makes 6238, and 38 is not divisible by 4); the GitHub copy says C — PDF key used.
KEY_FIX = {17: 'B'}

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
      'sentences are jumbled up and are numbered A, B, C and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
PV = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'
AV = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
LNA = ('Select the option that is related to the {a} letter-number cluster in the same way as the {b} letter-number cluster is related '
       'to the {c} letter-number cluster and the {d} letter-number cluster is related to the {e} letter-number cluster.[BR]')
NUM3 = ('Select the option that is related to the third number in the same way as the second number is related to the first number '
        'and the sixth number is related to the fifth number.[BR]' + NOTE + '||')
ONLY = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Blockchain technology, which was first created for cryptocurrencies like Bitcoin, has the potential to revolutionise the "
                "banking industry by providing a decentralised, safe and open way to handle financial transactions. Blockchain minimises "
                "reliance on middlemen, lowers operating costs and speeds up transactions—especially for international payments—by using a "
                "distributed network. However, there are a number of obstacles to overcome when integrating blockchain technology into "
                "international finance. These include the need for banks to reframe their responsibilities and retrain employees, security "
                "flaws and regulatory uncertainty. To enable safe and effective adoption, strong legal frameworks must be developed. Despite "
                "these challenges, there is still a lot of interest in blockchain technology; estimates suggest that the banking industry’s "
                "blockchain market will grow to $22.5 billion by 2026.")

T = {
 1: (EXPR + '\\( 72 + 18 - (26 + 17) + 44 \\times 2 - 33 = ? \\)', ['102', '106', '108', '110']),
 2: (EXPR + '\\( 79 + 28 - 44 + 17 \\times 2 + (33 \\div 3) + 19 = ? \\)', ['127', '129', '131', '133']),
 3: (FB + 'The line chart given below shows the sales of 5 items I1, I2, I3, I4 and I5 in a month.||The sales of I3 are what per cent of the combined sales of I1 and I4?',
     ['58.95%', '55.61%', '62.43%', '65.45%']),
 4: (FB + 'The line chart given below shows the monthly petrol consumption (in litres) of 6 different cars CR1, CR2, CR3, CR4, CR5 and CR6.[BR]The price of petrol is ₹105 per litre.[BR]P = Total monthly expenditure (in ₹) on petrol for CR1 and CR4.[BR]Q = Total monthly expenditure (in ₹) on petrol for CR3 and CR6.||What is the value (in ₹) of Q − P?',
     ['1575', '2310', '1680', '2100']),
 5: (FB + 'The pie chart given below shows the number of milk shops in 6 towns. The data is presented in terms of per cent.||The number of milk shops in town A is what per cent of the number of milk shops in town F?',
     ['33.33%', '50%', '66.67%', '83.33%']),
 6: (FB + 'The bar graph given below shows the number of laptops sold by the given 5 shops.||What is the total number of laptops sold by these 5 shops?',
     ['690', '720', '840', '700']),
 7: (FB + 'The bar graph given below shows the selling price (in ₹) of 6 given articles.[BR]Selling price = Cost price × [1 + (Profit% ÷ 100)]||The profit earned on article F is 30 per cent. What is the cost price (in ₹) of article F?',
     ['482.36', '461.54', '448.67', '474.32']),
 8: ('The ratio of two numbers is \\( 3 : 4 \\) and their sum is 84. What is the ratio of their squares?', ['9:16', '3:4', '4:9', '27:36']),
 9: ('Find the approximate value of the following expression.||\\( \\dfrac{169.89 \\times 101.96}{16.93 \\times 33.98} + \\dfrac{198.11 \\times 120.87}{32.89 \\times \\sqrt{35.97}} = ? \\)',
     ['123', '151', '178', '144']),
 10: ('If the square of a number is increased by 56, the result is 225. Find the number.', ['14', '22', '8', '13']),
 11: ('The average weight of P, Q and R is 45 kg. If the average weight of P and Q is 40 kg, and that of Q and R is 43 kg, what is the weight of R?',
      ['54 kg', '55 kg', '45 kg', '65 kg']),
 12: ('Which of the following lies between \\( \\dfrac{3}{10} \\) and \\( \\dfrac{7}{10} \\)?',
      ['\\( \\dfrac{8}{9} \\)', '\\( \\dfrac{13}{17} \\)', '\\( \\dfrac{10}{11} \\)', '\\( \\dfrac{7}{11} \\)']),
 13: ('The table given below shows the number of tiffins sold by 6 shops.[BR]M1 – 100[BR]M2 – 120[BR]M3 – 180[BR]M4 – 240[BR]M5 – 200[BR]M6 – 160||The total number of tiffins sold by M1 and M2 is how much less than the total number of tiffins sold by M5 and M6?',
      ['140', '160', '120', '110']),
 14: ('The table given below shows the number of bottles of types B1, B2, B3, B4 and B5 manufactured by 2 companies P and Q.[BR]P – B1: 100, B2: 130, B3: 200, B4: 60, B5: 100[BR]Q – B1: 20, B2: 140, B3: 220, B4: 140, B5: 200[BR]R1 = Average number of B1 bottles manufactured by P and Q.[BR]R2 = Average number of B4 bottles manufactured by P and Q.||What is the value of R2 − R1?',
      ['40', '30', '25', '35']),
 15: ('The sum of three consecutive even numbers is 18. What is the product of the smallest and the largest of the three numbers?', ['36', '32', '30', '26']),
 16: ('Which of the following numbers is NOT divisible by 6?', ['7342', '7482', '7128', '8136']),
 17: ('62P8 is divisible by 4. Which of the following cannot be the value of P?', ['0', '3', '2', '6']),
 18: ('The average of 17 consecutive natural numbers starting with a is x. What will be the average of 17 consecutive natural numbers starting with a + 6?',
      ['x + 2', 'x + 6', 'x + 7', 'x + 3']),
 19: (FB + 'In the following figure, XA is parallel to PQ. What is the value (in degrees) of angle YBP?', ['70', '80', '90', '100']),
 20: (FB + 'In the given figure, AB is parallel to CD. Angle BAE = 65 degrees and angle BEA = 55 degrees. What is the value (in degrees) of angle CDE?',
      ['60', '50', '70', '75']),
 21: (SER + '||\\( -36, -68, -132, -260, ?, -1028, -2052, -4100 \\)', ['−516', '−519', '−515', '−518']),
 22: (SER + '||N, P, ?, U, X, Z, C, E, H', ['R', 'S', 'V', 'U']),
 23: ('Select the option that is related to the sixth letter cluster in the same way as the first letter cluster is related to the second letter cluster and the third letter cluster is related to the fourth letter cluster.||\\( \\text{OLB} : \\text{JGW} :: \\text{CWM} : \\text{XRH} :: ? : \\text{CIK} \\)',
      ['HJW', 'HNP', 'JEV', 'LGZ']),
 24: ('Select the option that is related to the first letter cluster in the same way as the fourth letter cluster is related to the third letter cluster and the sixth letter cluster is related to the fifth letter cluster.||\\( \\text{SEP} : ? :: \\text{WKJ} : \\text{BPO} :: \\text{IQV} : \\text{NVA} \\)',
      ['QBP', 'XJU', 'QEM', 'SFR']),
 25: (SER + '||NZ, PB, RE, TI, VN, XT, ?, BI', ['CA', 'AZ', 'ZY', 'ZA']),
 26: ('If 13 January 2023 was a Monday, then what day of the week would 14 December 2023 be?', ['Saturday', 'Sunday', 'Monday', 'Tuesday']),
 27: ('What will be the sum of the number of Wednesdays in November 2013 and in April 2015?', ['8', '7', '9', '10']),
 28: ('What was the first day of the year 1731?', ['Monday', 'Friday', 'Saturday', 'Sunday']),
 29: ('5 boys R, M, N, B and C are sitting in a row facing north (not necessarily in the same order). Only B and R are to the left of M. N is to the immediate right of M. R is not at either end of the row.||Who is sitting to the right of N?',
      ['M', 'C', 'R', 'B']),
 30: ('7 boys P, Q, R, S, T, U and W are sitting in a row facing north (not necessarily in the same order). No one is to the right of Q. R is fourth to the left of Q. W is second to the left of R. T is fourth to the right of U. P is not second to the right of U.||Who is sitting to the immediate right of P?',
      ['S', 'T', 'R', 'Q']),
 31: (FB + FIGAN, FO),
 32: (FB + FIGAN, FO),
 33: (LNA.format(a='fifth', b='second', c='first', d='fourth', e='third') + NOTE + '||\\( \\text{TK80} : \\text{RG160} :: \\text{FR60} : \\text{DN140} :: \\text{ZW40} : ? \\)',
      ['XS120', 'XT140', 'SX120', 'ST160']),
 34: (LNA.format(a='third', b='second', c='first', d='sixth', e='fifth') + NOTE + '||\\( \\text{TSR60} : \\text{OQS90} :: \\text{ZVT80} : ? :: \\text{WKU100} : \\text{RIV150} \\)',
      ['QTY120', 'YTR160', 'QTY110', 'QYT120']),
 35: (NUM3 + '\\( 5884 : 5920 :: 270 : ? :: 4293 : 4329 \\)', ['305', '310', '303', '306']),
 36: (NUM3 + '\\( 494 : 977 :: 436 : ? :: 752 : 1235 \\)', ['938', '919', '903', '907']),
 37: ('In a certain code language, ‘bike race is excited’ is coded as ‘la me na ps’ and ‘excited people buy ticket’ is coded as ‘mf na lz pq’. How will ‘excited’ be coded in that code language?',
      ['lz', 'na', 'ps', 'pq']),
 38: ('In a certain code language, ‘MOONS’ is coded as ‘NQTLN’ and ‘STRAY’ is coded as ‘TVWYT’. How will ‘TERMS’ be coded in the same code language?',
      ['VFYMP', 'VEUMM', 'UGWKN', 'UFYJL']),
 39: (WRONG + '||TS1, VO8, XK27, ZG64, BC125, EX216', ['BC125', 'ZG64', 'EX216', 'VO8']),
 40: (WRONG + '||BFY253, GLU255, LRQ257, QXM259, VDI261, ZID265', ['GLU255', 'QXM259', 'ZID265', 'BFY253']),
 41: ('The National Coal Development Corporation (NCDC) was formed in ______ with 11 collieries, with the task of exploring new coalfields and speeding up the development of new coal mines.',
      ['1956', '1959', '1955', '1951']),
 42: ('Where is urine stored before it is released from the human body?', ['In the kidneys', 'In the ureters', 'In the urinary bladder', 'In the urethra']),
 43: ('In ancient India, the Vajjis had their capital at Vaishali, which was ruled by the ______.', ['Mallas', 'Kambojas', 'Kurus', 'Lichchhavis']),
 44: ('A ‘Cut Motion’ in the Indian Parliament is related to ______.', ['reducing budget demands', 'removing a judge', 'amending the Constitution', 'dissolving the House']),
 45: ('In which year (AD) did King Harshavardhana die?', ['550', '647', '783', '829']),
 46: ('Which instrument is associated with U. Srinivas?', ['Sitar', 'Mandolin', 'Tambura', 'Nadaswaram']),
 47: ('____ concluded that not only does the Earth attract an apple and the Moon, but all objects in the universe attract each other.',
      ['Albert Einstein', 'Thomas Edison', 'Isaac Newton', 'Galileo Galilei']),
 48: ('At which place was the Prarthana Samaj established in 1867?', ['Patna', 'Bombay', 'Calcutta', 'Lucknow']),
 49: ('As of July 2025, which of the following is NOT a classical language?', ['Kannada', 'Odia', 'Malayalam', 'Hindi']),
 50: ('Mahatma Gandhi organised a Satyagraha to support the peasants of Kheda. Kheda district is located in which of the following states?',
      ['West Bengal', 'Maharashtra', 'Gujarat', 'Uttar Pradesh']),
 51: ('Which of the following states has the lowest population density (per sq km) as per Census 2011?', ['Arunachal Pradesh', 'Tamil Nadu', 'Kerala', 'Goa']),
 52: ('The universal law of gravitation states that the gravitational force between two objects is proportional to ____.',
      ['the difference of the masses', 'the sum of the masses', 'the product of the masses', 'the square of the masses']),
 53: ('Subacute Sclerosing Panencephalitis (SSPE), highlighted during a protest at Mantralaya in early 2025, is a rare, progressive and usually fatal disorder that affects which organ?',
      ['Liver', 'Brain', 'Heart', 'Lungs']),
 54: ('When was radio broadcasting started in India by the Radio Club of Bombay?', ['1909', '1911', '1923', '1934']),
 55: ('Who is the author of the book ‘An Equal Music’?', ['Vikram Seth', 'Zulfikar Ghose', 'Shiva Naipaul', 'Kiran Desai']),
 56: ('‘The Fisher Queen’s Dynasty’ is a book written by ______.', ['Sudha Murty', 'Kavita Kané', 'Jaishree Misra', 'Chitra Banerjee Divakaruni']),
 57: ('Which of the following is/are the objective(s) of India’s Industrial Policy of 1991?[BR]I. To introduce liberalisation.[BR]II. To remove restrictions on foreign direct investment.', ONLY),
 58: (FB + 'The image shows one of the ways in which a batsman can be given “out” in the game of cricket. What is it called?',
      ['Bowled', 'Hit Wicket', 'Stumped', 'LBW']),
 59: ('The Jaigarh Fort is located in which of the following cities?', ['Bikaner', 'Ajmer', 'Udaipur', 'Jaipur']),
 60: ('The “Cancel Coal” case, which was in the news in December 2024, is associated with which of the following countries?',
      ['South Africa', 'India', 'Vietnam', 'Iran']),
 61: ('Indian wrestlers won ____ medals at the Commonwealth Games 2022.', ['12', '10', '8', '6']),
 62: ('The ‘80-pillared hall’ was a part of the palace of which great emperor?', ['Ashoka', 'Samudragupta', 'Chandragupta I', 'Harshavardhana']),
 63: ('Which of the following statements is/are correct regarding doping?[BR]I. EPO is a peptide hormone.[BR]II. EPO is released from the kidneys.', ONLY),
 64: ('Which of the following countries has the largest reserves of iron ore?', ['India', 'Japan', 'Sri Lanka', 'Iran']),
 65: ('Ustad Zakir Hussain, a famous Indian musician, was a maestro of which musical instrument?', ['Sitar', 'Tabla', 'Flute', 'Violin']),
 66: ('Fill in the blank in the following sentence with the correct idiom from the given alternatives.||Digvijay is going to ask his mother which course he should pursue. He is still ________.',
      ['tied to her apron strings', 'tied to her silver string', 'tied to her saree', 'tied to her neck']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Cross one’s palm with silver',
      ['To salute a person in position', 'To pay someone, especially as a bribe', 'To wear a silver bracelet', 'To take something precious secretly']),
 68: ('Choose the correctly spelt word from the given options.', ['Millionnaire', 'Milionaire', 'Millionaire', 'Millionare']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The office was full of <u>sychopants</u> eager to flatter the boss.',
      ['sycopants', 'sycopahnts', 'sycophants', 'No replacement required']),
 70: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The project faced delays due to <u>bureaucratic</u> hurdles, lack of co-ordination, and the <u>inconsistant</u> <u>approach</u> of the <u>contractors</u>.',
      ['bureaucratic', 'inconsistant', 'approach', 'contractors']),
 71: ('Choose the misspelt word from the given options.', ['Confession', 'Dimension', 'Precision', 'Aberrasion']),
 72: ('Choose the word that is the most appropriate antonym of the word ‘angry’.', ['Serene', 'Enraged', 'Mad', 'Irritated']),
 73: ('Choose the word that is the antonym of ‘former’.', ['Previous', 'Current', 'Past', 'Earlier']),
 74: ('Choose the correct option to complete the sentence.||The farmer used a ____ to cut the grass.', ['cite', 'site', 'sight', 'scythe']),
 75: ('Match the words with their correct meanings.||1. Brake — a) To stop motion[BR]2. Break — b) A gap or violation[BR]3. Breach — c) Past tense of break[BR]4. Broke — d) To shatter or damage',
      ['1-b, 2-c, 3-d, 4-a', '1-a, 2-d, 3-b, 4-c', '1-d, 2-a, 3-b, 4-d', '1-c, 2-b, 3-d, 4-a']),
 76: (OWS + '||The main antagonist in a movie', ['Hero', 'Protagonist', 'Villain', 'Sidekick']),
 77: (OWS + '||A false name used by an author instead of their real one', ['Sobriquet', 'Pseudonym', 'Epithet', 'Cognomen']),
 78: (PV + '||The engineers completed the structural analysis before the design phase began.',
      ['The structural analysis is completed by the engineers before the design phase began.',
       'The structural analysis was being completed by the engineers before the design phase began.',
       'The structural analysis had been completed by the engineers before the design phase began.',
       'The structural analysis was completed by the engineers before the design phase began.']),
 79: (PV + '||The volunteers are cleaning the beach after the festival.',
      ['The beach is cleaned by the volunteers after the festival.', 'The beach is being cleaned by the volunteers after the festival.',
       'The beach has been cleaned by the volunteers after the festival.', 'The beach will be cleaned by the volunteers after the festival.']),
 80: (AV + '||New policies are being drafted by the government for immigrants.',
      ['The government drafts new policies for immigrants.', 'The government is drafting new policies for immigrants.',
       'The government has been drafting new policies for immigrants.', 'The government drafted new policies for immigrants.']),
 81: (AV + '||Several key policies have been introduced by the government to promote renewable energy.',
      ['The government has introduced several key policies to promote renewable energy.', 'The government introduces several key policies to promote renewable energy.',
       'The government introduced several key policies to promote renewable energy.', 'The government is introducing several key policies to promote renewable energy.']),
 82: (PREP + '||Sheela is always busy _______ some work or the other.', ['at', 'with', 'for', 'about']),
 83: ('Select the correct alternative to fill in the blank with the correct preposition/prepositional phrase in the following sentence.||Some officers, _______ managers and directors, will attend the marriage ceremony of the clerk.',
      ['including', 'beside', 'not only', 'either']),
 84: (PJ + '||S1. It was long after midnight when we locked up the Englishmen and went to bed ourselves.[BR]A. Noble took it very quietly.[BR]B. I, having thought of the same thing myself (among many others), said no, because it was more than likely the English wouldn’t shoot our men, and anyhow it wasn’t to be supposed the Brigade, who were always up and down with the second battalion and knew the Englishmen well, would be likely to want them bumped off.[BR]C. As I blew out the candle, I told Noble what Jeremiah Donovan had told me.[BR]D. After we had been in bed about an hour, he asked me did I think we ought to tell the Englishmen.[BR]S2. ‘I think so,’ says Noble.',
      ['CABD', 'CADB', 'CBDA', 'CBAD']),
 85: (PJ + '||S1. Then the Spring came, and all over the country there were little blossoms and little birds.[BR]A. The only people who were pleased were the Snow and the Frost.[BR]B. Only in the garden of the Selfish Giant it was still winter.[BR]C. The birds did not care to sing in it as there were no children, and the trees forgot to blossom.[BR]D. Once a beautiful flower put its head out from the grass, but when it saw the notice-board it was so sorry for the children that it slipped back into the ground again and went off to sleep.[BR]S2. “Spring has forgotten this garden,” they cried, “so we will live here all the year round.”',
      ['CDAB', 'BCDA', 'DABC', 'BACD']),
 86: ('Why is blockchain viewed as transformative in the way it offers a decentralised and transparent method of handling transactions?',
      ['It removes the need for intermediaries and increases transaction speed, especially in cross-border payments.',
       'It relies heavily on centralised authorities to validate every financial movement, which speeds up the payment process.',
       'It slows down international payments due to its complex verification process.',
       'It restricts transparency in order to preserve traditional banking secrecy.']),
 87: ('In what way does blockchain adoption require banks to rethink their roles and internal structures?',
      ['It eliminates the need for human employees as all tasks are automated using AI and computers.',
       'It demands new staff training, role redefinition and a shift towards technology-driven operations.',
       'It strengthens traditional banking hierarchies; as a result, new employees are unable to bring the required futuristic changes.',
       'It preserves old processes and avoids any organisational restructuring.']),
 88: ('What challenges stand in the way of blockchain becoming widely used in global banking?',
      ['A lack of interest from international banks and financial companies, which leads to little or no investment.',
       'Operating costs that are too low to encourage further innovation.',
       'Regulatory uncertainty, security weaknesses and the need for institutional restructuring.',
       'Stringent global regulations that reduce the need for adoption.']),
 89: ('Why does the passage say that strong legal frameworks are needed for blockchain adoption?',
      ['Because they wipe out every possible form of operational risk right away.',
       'Because they limit innovations so as not to hurt the conventional banking systems.',
       'Because they mainly serve to regulate the activities of cryptocurrency miners.',
       'Because they ensure safety in implementation and direct institutions towards safe and efficient use.']),
 90: ('What does the projected $22.5 billion blockchain market size in banking suggest?',
      ['There is a strong and growing interest despite existing challenges.',
       'Blockchain adoption is declining across global financial institutions.',
       'Banks are abandoning digital transformation in favour of older systems.',
       'Blockchain will soon replace every bank in the world.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Data Interpretation — Line Chart', 4: 'Data Interpretation — Line Chart',
 5: 'Data Interpretation — Pie Chart (Percentage)', 6: 'Data Interpretation — Bar Graph', 7: 'Data Interpretation — Bar Graph with Profit',
 8: 'Ratio — Squares of Numbers', 9: 'Simplification — Approximation', 10: 'Number System — Squares', 11: 'Average — Groups',
 12: 'Fractions — Comparison', 13: 'Data Interpretation — Table', 14: 'Data Interpretation — Table', 15: 'Number System — Consecutive Even Numbers',
 16: 'Divisibility by 6', 17: 'Divisibility by 4', 18: 'Average — Consecutive Numbers', 19: 'Geometry — Parallel Lines', 20: 'Geometry — Parallel Lines',
 21: 'Number Series', 22: 'Letter Series', 23: 'Letter Analogy', 24: 'Letter Analogy', 25: 'Letter Series', 26: 'Calendar — Day of a Date',
 27: 'Calendar — Counting Days', 28: 'Calendar — Day of a Date', 29: 'Seating Arrangement — Linear', 30: 'Seating Arrangement — Linear',
 31: 'Figure Analogy', 32: 'Figure Analogy', 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters',
 35: 'Number Analogy', 36: 'Number Analogy', 37: 'Coding-Decoding — Word Codes', 38: 'Coding-Decoding — Letter Shift',
 39: 'Wrong Term — Letter-Number Series', 40: 'Wrong Term — Letter-Number Series',
 41: 'Economics — Coal Sector', 42: 'Biology — Excretory System', 43: 'Ancient History — Mahajanapadas', 44: 'Polity — Parliamentary Motions',
 45: 'Ancient History — Harshavardhana', 46: 'Art & Culture — Musicians', 47: 'Physics — Gravitation', 48: 'Modern History — Socio-religious Reform',
 49: 'Art & Culture — Classical Languages', 50: 'Modern History — Gandhian Movements', 51: 'Geography — Census 2011', 52: 'Physics — Gravitation',
 53: 'Current Affairs — Health', 54: 'Modern History — Broadcasting', 55: 'Books & Authors', 56: 'Books & Authors', 57: 'Economics — Industrial Policy',
 58: 'Sports — Cricket', 59: 'Art & Culture — Forts', 60: 'Current Affairs — Climate Litigation', 61: 'Sports — Commonwealth Games',
 62: 'Ancient History — Mauryan Architecture', 63: 'Biology — Hormones and Doping', 64: 'Geography — Mineral Resources', 65: 'Art & Culture — Musicians',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Spelling — Misspelt Word',
 71: 'Spelling — Misspelt Word', 72: 'Antonyms', 73: 'Antonyms', 74: 'Homonyms', 75: 'Homonyms — Matching', 76: 'One Word Substitution',
 77: 'One Word Substitution', 78: 'Active & Passive Voice', 79: 'Active & Passive Voice', 80: 'Active & Passive Voice', 81: 'Active & Passive Voice',
 82: 'Fill in the Blanks — Prepositions', 83: 'Fill in the Blanks — Prepositions', 84: 'Para Jumbles', 85: 'Para Jumbles',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation', 5: 'quant.data-interpretation',
 6: 'quant.data-interpretation', 7: 'quant.data-interpretation', 8: 'quant.ratio-proportion', 9: 'quant.simplification', 10: 'quant.square-cube-root',
 11: 'quant.average', 12: 'quant.decimal-fraction', 13: 'quant.data-interpretation', 14: 'quant.data-interpretation', 15: 'quant.number-system',
 16: 'quant.divisibility', 17: 'quant.divisibility', 18: 'quant.average', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.analogy-letter', 25: 'reason.series',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.calendar-clock', 29: 'reason.seating-arrangement', 30: 'reason.seating-arrangement',
 31: 'reason.figure-analogy', 32: 'reason.figure-analogy', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed', 35: 'reason.analogy-number',
 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series', 40: 'reason.series',
 41: 'ga.economics', 42: 'ga.biology', 43: 'ga.history-ancient', 44: 'ga.polity', 45: 'ga.history-ancient', 46: 'ga.art-culture', 47: 'ga.physics',
 48: 'ga.history-modern', 49: 'ga.art-culture', 50: 'ga.history-modern', 51: 'ga.geography-india', 52: 'ga.physics', 53: 'ga.current-affairs',
 54: 'ga.history-modern', 55: 'ga.static-books-authors', 56: 'ga.static-books-authors', 57: 'ga.economics', 58: 'ga.static-sports',
 59: 'ga.art-culture', 60: 'ga.current-affairs', 61: 'ga.static-sports', 62: 'ga.history-ancient', 63: 'ga.biology', 64: 'ga.geography-world',
 65: 'ga.art-culture',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.spelling',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.homonyms', 75: 'eng.homonyms', 76: 'eng.one-word', 77: 'eng.one-word', 78: 'eng.active-passive',
 79: 'eng.active-passive', 80: 'eng.active-passive', 81: 'eng.active-passive', 82: 'eng.fill-blanks', 83: 'eng.fill-blanks',
 84: 'eng.para-jumbles', 85: 'eng.para-jumbles',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q3 line chart (I1 45, I2 42, I3 56, I4 50, I5 38), Q4 line chart (CR1 74, CR2 96, CR3 79, CR4 60, CR5 76, CR6 75), Q5 pie (A 12%, B 10%, C 15%, D 14%, E 31%, F 18%), Q6 bar graph (A 120, B 150, C 110, D 180, E 140) and Q7 bar graph (A 660, B 960, C 770, D 1125, E 990, F 600) redrawn from the Testbook PDF pictures; Q19, Q20, Q31, Q32 pictures and the Q58 “bowled” photo taken from the PDF (question text baked into the top of the Q20 picture cropped off)',
    'KEY Q17: the GitHub copy keys option C (P = 2), but 6228 is divisible by 4; the Testbook PDF key B (P = 3, 38 is not divisible by 4) is right and is used',
    'Q41: option A “1957” → “1956” — the Ministry of Coal dates the setting up of NCDC to 1956; key A kept',
    'Q64: “in Asia” dropped and options “China”, “Russia” → “Japan”, “Sri Lanka” — by USGS figures Russia and China both hold larger iron-ore reserves than India, so the original question had no clearly right answer; key A (India) kept. Ashish to confirm',
    'Q65 “is a maestro” → “was a maestro” (Ustad Zakir Hussain died in December 2024); Q66 option A “apron string” → “apron strings” (the idiom); Q26 premise written as a supposition (“If 13 January 2023 was a Monday …”; it was actually a Friday)',
    'Q4, Q7 “Rs.” → ₹ and Q7 “(in ₹)” added; Q9 fractions with √35.97 restored (the PDF text prints the expression flat); Q12 fractions; Q13, Q14 tables written row by row; Q1, Q2 bare-expression stems given “Find the value of the following expression.”',
    'Q69, Q70 underlining restored; Q75 matching list set out line by line; Q86 B full stop; Q90 option D (a copy of Q86 option D) → “Blockchain will soon replace every bank in the world.”; small grammar tidy-ups in Q3, Q5, Q6, Q10, Q15, Q16, Q29, Q41, Q44, Q45, Q50, Q53, Q57, Q59, Q60, Q63, Q66, Q67, Q87–Q89',
    'Q34 is solved by the rule reverse the letters then −3, −2, −1 (TSR → R S T → O Q S); the other rule that fits the examples (−5, −2, +1) gives UTU120, which is not an option',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 6, 8, 10, 13, 15, 16, 17, 18, 22, 35, 37, 42, 44, 47, 50, 52, 55, 59, 65, 68, 72, 73, 76, 79, 80, 81, 82, 86, 88, 90],
            hard=[7, 9, 28, 30, 32, 34, 38, 40, 41, 53, 54, 56, 60, 61, 62, 63, 84])
