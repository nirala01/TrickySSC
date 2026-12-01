META = dict(prefix='ssc-mts-2025-11-feb-shift-2', paper='SSC MTS 2025 Feb 11 Shift 2 (held on 11 Feb 2026)',
            date='11/02/2026', shift=2, dd='11', mon='Feb', year=2025, src='11-feb-s2')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {3: 'stem', 4: 'stem', 5: 'stem', 6: 'stem', 7: 'stem', 18: 'stem', 20: 'stem', 31: 'both', 32: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF pictures; Q18, Q20, Q31, Q32 are black/white rasters of the
# PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes).
# Q18: the PDF picture prints 120° at C, but the official answer (100) needs angle DCE = 140° — the label at C was redrawn as 140°.
FIGSRC = {
    3: ('line', [('I1', 45), ('I2', 42), ('I3', 56), ('I4', 50), ('I5', 38)], 'Sales'),
    4: ('line', [('MT1', 132), ('MT2', 176), ('MT3', 214), ('MT4', 246), ('MT5', 298), ('MT6', 321)], "Followers (in '000)"),
    5: ('pie_pct', [('A', 12), ('B', 10), ('C', 15), ('D', 14), ('E', 31), ('F', 18)], 'Milk shops (in %)'),
    6: ('bar', [('Y1', 78), ('Y2', 85), ('Y3', 69), ('Y4', 74), ('Y5', 90)], 'Number of cars'),
    7: ('bar2', [('S1', 100, 120), ('S2', 200, 140), ('S3', 80, 60), ('S4', 120, 140)], 'Number of banks', ('T1', 'T2')),
    18: ('png', 'raw/q18_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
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
SI = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.||'
DAYQ = 'What was the day of the week on {d}?'
WD = ['Thursday', 'Friday', 'Saturday', 'Wednesday']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Post-structuralism emerged in France in the late 1960s. The two figures most closely associated with this emergence are "
                "Roland Barthes and Jacques Derrida (1930–2004). Barthes’s work around this time began to shift in character, moving from a "
                "structuralist to a post-structuralist phase. The difference can be seen by comparing two accounts of the nature of the "
                "narrative by Barthes, one from each phase: namely, the essay ‘The Structural Analysis of Narrative’ (first published in 1966) "
                "and The Pleasure of the Text (1973). The former is detailed, methodological, and forbiddingly technical, while the latter is "
                "really just a series of random comments on narrative, arranged alphabetically, thereby, of course, emphasising the randomness "
                "of the material. Between these two works came the crucial essay ‘The Death of the Author’ (1968), which is the ‘hinge’ around "
                "which Barthes turns from structuralism to post-structuralism. In that essay, he announces the death of the author, which is a "
                "rhetorical way of asserting the independence of the literary text and its immunity to the possibility of being unified or "
                "limited by any notion of what the author might have intended, or ‘crafted’ into the work. Instead, the essay makes a "
                "declaration of radical textual independence: the work is not determined by intention or context. Rather, the text is free by "
                "its very nature of all such restraints.")

T = {
 1: (EXPR + '\\( 94 + 61 - 38 + (27 + 21) \\times 2 - 91 = ? \\)', ['145', '147', '149', '122']),
 2: (EXPR + '\\( 86 + 33 - (29 \\div 1) + 22 \\times 1 + 44 - 16 = ? \\)', ['140', '142', '144', '146']),
 3: (FB + 'The line chart given below shows the sales of 5 items I1, I2, I3, I4 and I5 in a month.||The sales of I4 are what per cent of the total sales of these 5 items?',
     ['29.43%', '17.55%', '25.43%', '21.65%']),
 4: (FB + 'The line chart given below shows the number of followers (in ’000) of a person on Instagram in 6 consecutive months MT1, MT2, MT3, MT4, MT5 and MT6.||What is the average monthly increase in the number of followers of the person on Instagram from MT1 to MT6?',
     ['29200', '33400', '37800', '32600']),
 5: (FB + 'The pie chart given below shows the number of milk shops in 6 towns. The data is presented in terms of per cent.||What is the total central angle (in degrees) formed by the sectors of B, C, D and F?',
     ['168.4', '214.8', '205.2', '184.5']),
 6: (FB + 'The bar graph given below shows the number of cars produced in the given 5 years.[BR]R = Average number of cars produced in the given 5 years.[BR]A = Total number of cars produced in Y2, Y3 and Y4.||What is the value of A − R?',
     ['106.2', '128.4', '148.8', '180.2']),
 7: (FB + 'The bar graph given below shows the number of T1 banks and T2 banks in the given 4 states.||What is the respective ratio of the number of T1 banks to the number of T2 banks in state S2?',
     ['\\( 9 : 7 \\)', '\\( 10 : 7 \\)', '\\( 10 : 3 \\)', '\\( 9 : 2 \\)']),
 8: ('Three numbers are in the ratio \\( 2 : 3 : 5 \\) and their sum is 100. Find the difference between the largest and the smallest numbers.', ['30', '60', '70', '80']),
 9: ('Find the approximate value of the following expression.||\\( \\dfrac{76.91 \\times 143.97}{7.07 \\times 12.01} - \\dfrac{3.93^2 \\times \\sqrt{195.88}}{6.93 \\times 8.03^{\\frac{1}{3}}} = ? \\)',
     ['145', '105', '116', '98']),
 10: ('If \\( 9x - 3y = 96 \\) and \\( 4x : 3y = 20 : 21 \\), then find the value of \\( 2x^2 + 3y^2 \\).', ['2756', '3341', '3152', '2280']),
 11: (EXPR + '\\( 245.36 + 12.475 + 98.24 = ? \\)', ['356.075', '356.750', '356.705', '355.75']),
 12: ('The table given below shows the number of dogs in 8 towns.[BR]A – 140[BR]B – 100[BR]C – 80[BR]D – 120[BR]E – 60[BR]F – 110[BR]G – 70[BR]H – 110||In how many towns is the number of dogs more than 115?',
      ['2', '3', '5', '4']),
 13: ('The table given below shows the marks of 3 students A, B and C in 3 subjects S1, S2 and S3.[BR]A – S1: 50, S2: 90, S3: 80[BR]B – S1: 60, S2: 75, S3: 40[BR]C – S1: 80, S2: 30, S3: 70||The marks scored by A in S3 are how much more than the marks scored by B in S2?',
      ['5', '20', '10', '15']),
 14: ('The sum of three consecutive natural numbers is 18. What is the smallest of the three numbers?', ['6', '8', '7', '5']),
 15: (EXPR + '\\( 6 + 12 + 18 + 24 + \\dots + 612 = ? \\)', ['31518', '35518', '30558', '32550']),
 16: (EXPR + '\\( 14^2 + 16^2 + 24^2 + 2(14 \\times 16 + 16 \\times 24 + 24 \\times 14) = ? \\)', ['3000', '2916', '3200', '2600']),
 17: ('The average of five numbers is 40. If one number is removed, the average becomes 36. What is the removed number?', ['56', '58', '64', '60']),
 18: (FB + 'In the given figure, AB is parallel to CD. Angle BAE = 120 degrees and angle DCE = 140 degrees. What is the value (in degrees) of x?',
      ['90', '100', '110', '120']),
 19: ('There are 24 hats in all, of blue and red colour. The average cost of the blue hats is ₹65 and the average cost of the red hats is ₹35. The average cost of all the hats is ₹50. What is the number of red hats?',
      ['12', '16', '14', '13']),
 20: (FB + 'In the given figure, DE is parallel to BC. Angle ABC = 40 degrees and angle ADE = 130 degrees. What is the value (in degrees) of angle BAD?',
      ['65', '80', '90', '105']),
 21: (SER + '||−24, −95, −379, −1515, ?, −24235', ['−6055', '−4039', '−3030', '−6059']),
 22: (SER + '||V, U, R, M, ?, W, L, Y', ['D', 'C', 'F', 'G']),
 23: ('Select the option that is related to the first letter cluster in the same way as the fourth letter cluster is related to the third letter cluster and the sixth letter cluster is related to the fifth letter cluster.||\\( \\text{OTF} : ? :: \\text{HAC} : \\text{JCE} :: \\text{GVB} : \\text{IXD} \\)',
      ['OVI', 'QVH', 'QQF', 'LTE']),
 24: ('Select the option that is related to the fourth letter cluster in the same way as the first letter cluster is related to the second letter cluster and the fifth letter cluster is related to the sixth letter cluster.||\\( \\text{FPG} : \\text{JTK} :: ? : \\text{NXZ} :: \\text{RYE} : \\text{VCI} \\)',
      ['MTN', 'JQM', 'JTV', 'IVK']),
 25: (SER + '||AZ, YU, WP, UK, SF, QA, ?, MQ', ['OV', 'QV', 'PT', 'OS']),
 26: (DAYQ.format(d='16 January 2003'), WD),
 27: (DAYQ.format(d='15 July 2012'), ['Saturday', 'Sunday', 'Monday', 'Tuesday']),
 28: ('What was the day of the week on the last day of the year 1857?', ['Thursday', 'Friday', 'Wednesday', 'Tuesday']),
 29: ('5 boys J, R, M, B and C are sitting in a row facing south (not necessarily in the same order). R is to the immediate right of M. B is to the immediate left of M. J is to the right of R. C is to the left of M.||Who is at the right end of the row?',
      ['J', 'M', 'B', 'C']),
 30: ('7 teachers A, B, C, D, E, F and G are sitting in a row facing north (not necessarily in the same order). B is fifth to the left of E. A is fifth to the left of G. D is third to the left of E. C is second to the right of D.||How many teachers are sitting between D and G?',
      ['0', '1', '2', '3']),
 31: (FB + FIGAN, FO),
 32: (FB + FIGAN, FO),
 33: ('Select the option that is related to the fifth letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the fourth letter-number cluster is related to the third letter-number cluster.[BR]' + NOTE + '||\\( \\text{MM167} : \\text{LP67} :: \\text{LL197} : \\text{KO97} :: \\text{NN207} : ? \\)',
      ['QM97', 'MQ107', 'QN97', 'NQ107']),
 34: ('Select the option that is related to the third letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.[BR]' + NOTE + '||\\( \\text{AKM420} : \\text{CMO600} :: \\text{LCD100} : ? :: \\text{XTW710} : \\text{ZVY890} \\)',
      ['FEN280', 'NEF280', 'EFM280', 'MEF280']),
 35: ('Select the option that is related to the first number in the same way as the fourth number is related to the third number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 5067 : ? :: 8425 : 8462 :: 6552 : 6589 \\)',
      ['5105', '5108', '5104', '5101']),
 36: ('Select the option that is related to the second number in the same way as the third number is related to the fourth number and the fifth number is related to the sixth number.[BR]' + NOTE + '||\\( ? : 230 :: 705 : 1406 :: 582 : 1160 \\)',
      ['117', '125', '121', '122']),
 37: ('In a certain code language, ‘uniform civil code formed’ is coded as ‘ps pm tq lz’ and ‘goa come under this code’ is coded as ‘pz tq lm zp ab’. How will ‘code’ be coded in that code language?',
      ['lm', 'ab', 'lz', 'tq']),
 38: ('In a certain code language, ‘SCOPE’ is coded as ‘TGMMZ’ and ‘PHASE’ is coded as ‘QLYPZ’. How will ‘BONED’ be coded in the same code language?',
      ['BRNZX', 'CSLBY', 'ESKAX', 'ASNDZ']),
 39: (WRONG + '||KT910, OO824, QJ738, TE652, WZ566, ZU480', ['KT910', 'ZU480', 'TE652', 'OO824']),
 40: (WRONG + '||ZBU500, VGA502, RLG504, MQN505, JVS508, FAY510', ['MQN505', 'FAY510', 'ZBU500', 'VGA502']),
 41: ('Which of the following airlines was/were nationalised in 1953?||I. Bharat Airways[BR]II. Hyderabad Aviation', STAT),
 42: ('Who was the last ruler of the Nanda dynasty?', ['Mahapadma Nanda', 'Dhana Nanda', 'Kaivarta Nanda', 'Panduka Nanda']),
 43: ('What controls the opening and closing of stomata?', ['Root cells', 'Guard cells', 'Stem cells', 'Midrib']),
 44: ('The Vedic concept of ‘kama’ primarily relates to ______.', ['ethical duties', 'selfless service', 'desire and enjoyment', 'detachment from worldly life']),
 45: ('Which article of the Indian Constitution deals with the Secretariat of the State Legislature?', ['Article 187', 'Article 182', 'Article 189', 'Article 185']),
 46: ('Which of the following is a characteristic of liquids?',
      ['Fixed shape and fixed volume', 'No fixed shape but fixed volume', 'Fixed shape but no fixed volume', 'No fixed shape and no fixed volume']),
 47: ('On which occasion is the ‘Pathori Geet’ of Chhattisgarh traditionally sung?',
      ['Birth of a child', 'Holi celebration', 'Worship of Goddess Lakshmi', 'Bidding farewell to a newly-wed bride']),
 48: ('As per NFHS-5, what per cent of the population living in urban areas lives in households with electricity?', ['99.1%', '83.2%', '75.6%', '65.3%']),
 49: ('Who among the following was the Viceroy of India when the Simon Commission came to India?', ['Lord Irwin', 'Lord Chelmsford', 'Lord Willingdon', 'Lord Linlithgow']),
 50: ('Mahatma Gandhi started the famous Salt March accompanied by how many of his trusted volunteers?', ['52', '62', '78', '112']),
 51: ('The 1961 Census of India recorded 1,652 mother tongues, of which SPPEL has identified ______ endangered languages.', ['117', '123', '149', '154']),
 52: ('What is the name of the text-to-speech model launched by Sarvam AI in May 2025?', ['Sparrow v2', 'Bulbul v2', 'Koel v1', 'Mynah A']),
 53: ('A sound wave has a frequency of 5 kHz and a wavelength of 50 cm. How long (in seconds) will it take to travel 5 km?', ['2', '3', '4', '5']),
 54: ('Which of the following statements is/are correct regarding the handloom sector?||I. The handloom sector is capital-intensive.[BR]II. It requires fully skilled workers.', STAT),
 55: ('Which of the following books has been written by Shashi Tharoor?',
      ['The End of Imagination', 'The Great Book Robbery', 'The Night Train at Deoli and Other Stories', 'The Five Dollar Smile and Other Stories']),
 56: ('‘The Oath of the Vayuputras’ is the final book of which famous trilogy by Amish Tripathi?',
      ['The Shiva Trilogy', 'The Bharat Series', 'The Mahabharata Series', 'The Ram Chandra Series']),
 57: ('In the context of the LPG reforms in India, the growth rate of GDP increased from 5.6% during 1980–1991 to ______ during 2007–2012.', ['6%', '6.5%', '8.2%', '12%']),
 58: ('In football, a match lasts for two equal periods of ______ minutes.', ['35', '40', '45', '50']),
 59: ('The ‘Purana Qila’ is situated in ______.', ['Delhi', 'Jharkhand', 'Haryana', 'Jammu and Kashmir']),
 60: ('Which of the following tombs is known for being made entirely of white marble?',
      ['Humayun’s Tomb', 'Jodha Bai’s Tomb', 'Akbar’s Mausoleum', 'Itimad-ud-Daula’s Tomb']),
 61: ('In April 2025, India ended the transshipment facility for exports of which of the following neighbouring countries?', ['Bangladesh', 'Nepal', 'Bhutan', 'Pakistan']),
 62: ('Who received the Major Dhyan Chand Khel Ratna Award in 2024 for chess?', ['Gukesh D', 'Vaishali Rameshbabu', 'Viswanathan Anand', 'R Praggnanandhaa']),
 63: ('In the ICC Champions Trophy 2025, which of the following countries was NOT a part of Group A?', ['Afghanistan', 'Bangladesh', 'Pakistan', 'India']),
 64: ('As per IRENA’s Renewable Energy Statistics 2025, India ranks ______ in solar power capacity.', ['1st', '2nd', '3rd', '4th']),
 65: ('Chittaranjan Das, fondly called ‘Deshbandhu’, was born on 5 November 1870 in which city?', ['Bombay', 'Delhi', 'Calcutta', 'Madras']),
 66: ('Fill in the blank with the correct idiom from the given alternatives.||His inability to nurse his ailing mother was the ________ that stopped him from focusing on his duty.',
      ['sparrow around his neck', 'eagle around his neck', 'albatross around his neck', 'pigeon around his neck']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||King’s ransom',
      ['To demand something or some action from someone by threatening them with a harmful consequence if they do not comply',
       'An opening speech in Parliament', 'Budget session', 'An exorbitant sum of money']),
 68: ('Choose the correctly spelt word from the given options.', ['Necesary', 'Necessary', 'Neccessary', 'Neccesary']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The soldier was known by the <u>sobriquete</u> ‘Iron Hand’ among his comrades.',
      ['sobriquet', 'sobriqette', 'sobrequete', 'No replacement required']),
 70: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The international <u>tribunal</u> ruled against the state for <u>breaching</u> treaties, <u>illegaly</u> detaining prisoners, and <u>suppressing</u> dissent.',
      ['tribunal', 'breaching', 'illegaly', 'suppressing']),
 71: ('Choose the misspelt word from the given options.', ['Innovation', 'Invention', 'Suspention', 'Revelation']),
 72: ('Choose the word that is most opposite in meaning to ‘advance’.', ['Progress', 'Promote', 'Retreat', 'Proceed']),
 73: ('Choose the word that is the antonym of ‘humidity’.', ['Dampness', 'Moisture', 'Wetness', 'Dryness']),
 74: ('Choose the correct word to complete the sentence.||He could not ______ the weight of responsibility on his shoulders.', ['bear', 'bare', 'bier', 'beer']),
 75: ('Choose the correct word to complete the sentence.||The thief tried to ______ the police by hiding in the forest.', ['elude', 'allude', 'illusion', 'allusion']),
 76: (SI + 'Ruby has a genius ______ physics, which is her favourite subject.', ['for', 'at', 'in', 'about']),
 77: (OWS + '||Revealing crucial details of a film’s plot', ['Teaser', 'Spoiler', 'Climax', 'Twister']),
 78: (OWS + '||A word formed by rearranging the letters of another word', ['Acronym', 'Anagram', 'Homonym', 'Synonym']),
 79: (PV + '||Is the technician installing the security system in the building?',
      ['Has the security system been installed by the technician in the building?', 'Was the security system installed by the technician in the building?',
       'Is the security system being installed by the technician in the building?', 'The security system is installed by the technician in the building.']),
 80: (PV + '||The street musician is playing a haunting tune on his flute.',
      ['A haunting tune is being played by the street musician on his flute.', 'A haunting tune is played by the street musician on his flute.',
       'A haunting tune was being played by the street musician on his flute.', 'A haunting tune is playing by the street musician on his flute.']),
 81: (AV + '||Have the rules been explained by the supervisor?',
      ['Did the supervisor explain the rules?', 'Does the supervisor explain the rules?', 'Has the supervisor explained the rules?', 'Have the supervisor explained the rules?']),
 82: (AV + '||Was the letter delivered by the postman yesterday evening?',
      ['Has the postman delivered the letter yesterday evening?', 'Did the postman deliver the letter yesterday evening?',
       'Does the postman deliver the letter yesterday evening?', 'Was the postman delivering the letter yesterday evening?']),
 83: (SI + 'Shakespeare had always been desirous ______ captivating the audience.', ['about', 'by', 'of', 'to']),
 84: (PJ + '||S1. For the first time it occurred to me that if things worked out the way everyone was hoping, I’d be going halfway around the world to live with a man I hadn’t even met.[BR]'
      'A. It would be ungrateful.[BR]'
      'B. Don’t send me so far away, I wanted to cry, but of course I didn’t.[BR]'
      'C. Would I ever see my parents again?[BR]'
      'D. Father had worked so hard to find this match for me.[BR]'
      'S2. Besides, wasn’t it every woman’s destiny, as Mother was always telling me, to leave the known for the unknown?',
      ['ADCB', 'BCDA', 'DCBA', 'CBAD']),
 85: (PJ + '||S1. I was an outsider, and, as I had no special matters to air, I was able to spend the evening independently of the others.[BR]'
      'A. He was tall, rather thin, very serious, and well dressed.[BR]'
      'B. He was the first to attract my attention.[BR]'
      'C. There was another gentleman present who, like myself, had just stumbled upon this affair of domestic bliss.[BR]'
      'D. His appearance was not that of a man of birth or high family.[BR]'
      'S2. Apparently he had no heart for the family festivities.',
      ['CBDA', 'DABC', 'DBCA', 'ADBC']),
 86: ('What marked Roland Barthes’s shift from structuralism to post-structuralism?',
      ['His gradual rejection of narrative theory and complete move into political writing.',
       'His decision to limit his work to classical literature rather than contemporary writing.',
       'The contrast between his technical structuralist essay ‘The Structural Analysis of Narrative’ and the playful style of The Pleasure of the Text.',
       'His adoption of psychological theories to explain literary meaning.']),
 87: ('Why is ‘The Death of the Author’ seen as the turning point in Barthes’s intellectual journey?',
      ['Because it introduced a new type of biography that placed emphasis on the psychological history of authors.',
       'Because it recommended that authors stay away from their personal lives as a source of inspiration for their works.',
       'Because it pushed authors towards unveiling their creative workings through their writing.',
       'Because it symbolically declared that texts should not be tied to the authors’ intentions, thus granting radical freedom to texts.']),
 88: ('What is the central difference between structuralism and post-structuralism in Barthes’s work?',
      ['Structuralism turns down language-based methods, while post-structuralism totally depends on the author’s life.',
       'Structuralism seeks stable meaning, whereas post-structuralism accepts ambiguity and playfulness.',
       'Structuralism puts forward affective interpretation, whereas post-structuralism stimulates ethical readings.',
       'Structuralism is concerned with spontaneous creativity, whereas post-structuralism prefers predetermined rules.']),
 89: ('What is the claim of post-structuralism concerning the text?',
      ['The text is not tied to the author, and the reader can come up with several interpretations.',
       'The meaning of a text is constant and completely controlled by what the author intended.',
       'A text is always a historical document, and subjective reading is not allowed.',
       'Only through the study of the author’s private life can meaning be grasped.']),
 90: ('Why is The Pleasure of the Text viewed as a post-structuralist text?',
      ['It does not provide a strict, linear analysis of narrative systems but presents them in a very fragmented manner that confuses readers.',
       'It claims that only scholars are qualified to ascertain the correct interpretation of a work.',
       'It explains narrative scientifically through the use of models and statistics.',
       'By rejecting strict methodology, the author offers random, alphabetically arranged thoughts, which reveal the text’s unpredictability.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Data Interpretation — Line Chart', 4: 'Data Interpretation — Line Chart',
 5: 'Data Interpretation — Pie Chart (Percentage)', 6: 'Data Interpretation — Bar Graph', 7: 'Data Interpretation — Double Bar Graph',
 8: 'Ratio — Sum of Parts', 9: 'Approximation — Simplification', 10: 'Algebra — Linear Equations with a Ratio', 11: 'Decimals — Addition',
 12: 'Data Interpretation — Table', 13: 'Data Interpretation — Table', 14: 'Number System — Consecutive Numbers', 15: 'Series — Sum of an AP',
 16: 'Algebraic Identity — Square of a Trinomial', 17: 'Average — Removed Number', 18: 'Geometry — Parallel Lines (Bent Line)',
 19: 'Mixture & Alligation — Average Cost', 20: 'Geometry — Parallel Lines (Bent Line)',
 21: 'Number Series — ×4 + 1', 22: 'Letter Series — Odd-Number Gaps', 23: 'Letter Analogy — +2 Shift', 24: 'Letter Analogy — +4 Shift',
 25: 'Letter Series — Letter Pairs', 26: 'Calendar — Day of a Date', 27: 'Calendar — Day of a Date', 28: 'Calendar — Day of a Date',
 29: 'Seating Arrangement — Linear (Facing South)', 30: 'Seating Arrangement — Linear (Facing North)', 31: 'Figure Analogy', 32: 'Figure Analogy',
 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy', 36: 'Number Analogy',
 37: 'Coding-Decoding — Common Words', 38: 'Coding-Decoding — Letter Shifts', 39: 'Wrong Term — Letter-Number Series', 40: 'Wrong Term — Letter-Number Series',
 41: 'Economics — Nationalisation of Airlines', 42: 'Ancient History — Nanda Dynasty', 43: 'Biology — Stomata', 44: 'Ancient History — Purusharthas',
 45: 'Polity — State Legislature', 46: 'Chemistry — States of Matter', 47: 'Art & Culture — Folk Songs', 48: 'Economics — NFHS-5',
 49: 'Modern History — Simon Commission', 50: 'Modern History — Salt March', 51: 'Static GK — Languages', 52: 'Current Affairs — Science & Technology',
 53: 'Physics — Wave Speed', 54: 'Economics — Handloom Sector', 55: 'Books & Authors', 56: 'Books & Authors', 57: 'Economics — LPG Reforms',
 58: 'Sports — Football', 59: 'Medieval History — Monuments', 60: 'Medieval History — Mughal Architecture', 61: 'Current Affairs — International Relations',
 62: 'Sports — Awards', 63: 'Sports — Cricket', 64: 'Current Affairs — Energy', 65: 'Modern History — Freedom Fighters',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correctly Spelt Word', 69: 'Spelling — Replacement', 70: 'Spelling — Misspelt Word',
 71: 'Spelling — Misspelt Word', 72: 'Antonyms', 73: 'Antonyms', 74: 'Homonyms', 75: 'Homonyms', 76: 'Fill in the Blanks — Prepositions',
 77: 'One Word Substitution', 78: 'One Word Substitution', 79: 'Active & Passive Voice', 80: 'Active & Passive Voice', 81: 'Active & Passive Voice',
 82: 'Active & Passive Voice', 83: 'Fill in the Blanks — Prepositions', 84: 'Para Jumbles', 85: 'Para Jumbles',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation', 5: 'quant.data-interpretation',
 6: 'quant.data-interpretation', 7: 'quant.data-interpretation', 8: 'quant.ratio-proportion', 9: 'quant.simplification', 10: 'quant.algebra',
 11: 'quant.decimal-fraction', 12: 'quant.data-interpretation', 13: 'quant.data-interpretation', 14: 'quant.number-system', 15: 'quant.series-ap-gp',
 16: 'quant.algebraic-formula', 17: 'quant.average', 18: 'quant.geometry', 19: 'quant.mixture-alligation', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.analogy-letter', 25: 'reason.series',
 26: 'reason.calendar-clock', 27: 'reason.calendar-clock', 28: 'reason.calendar-clock', 29: 'reason.seating-arrangement', 30: 'reason.seating-arrangement',
 31: 'reason.figure-analogy', 32: 'reason.figure-analogy', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed', 35: 'reason.analogy-number',
 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series', 40: 'reason.series',
 41: 'ga.economics', 42: 'ga.history-ancient', 43: 'ga.biology', 44: 'ga.history-ancient', 45: 'ga.polity', 46: 'ga.chemistry',
 47: 'ga.art-culture', 48: 'ga.economics', 49: 'ga.history-modern', 50: 'ga.history-modern', 51: 'ga.static-misc', 52: 'ga.current-affairs',
 53: 'ga.physics', 54: 'ga.economics', 55: 'ga.static-books-authors', 56: 'ga.static-books-authors', 57: 'ga.economics', 58: 'ga.static-sports',
 59: 'ga.history-medieval', 60: 'ga.history-medieval', 61: 'ga.current-affairs', 62: 'ga.static-awards', 63: 'ga.static-sports',
 64: 'ga.current-affairs', 65: 'ga.history-modern',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.spelling',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.homonyms', 75: 'eng.homonyms', 76: 'eng.fill-blanks', 77: 'eng.one-word', 78: 'eng.one-word',
 79: 'eng.active-passive', 80: 'eng.active-passive', 81: 'eng.active-passive', 82: 'eng.active-passive', 83: 'eng.fill-blanks',
 84: 'eng.para-jumbles', 85: 'eng.para-jumbles',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q3 line chart (I1 45, I2 42, I3 56, I4 50, I5 38), Q4 line chart (MT1 132, MT2 176, MT3 214, MT4 246, MT5 298, MT6 321 thousand), Q5 pie (A 12%, B 10%, C 15%, D 14%, E 31%, F 18%), Q6 bar graph (Y1 78, Y2 85, Y3 69, Y4 74, Y5 90) and Q7 double bar graph (S1 100/120, S2 200/140, S3 80/60, S4 120/140) redrawn from the Testbook PDF pictures; Q18, Q20, Q31, Q32 pictures taken from the PDF',
    'KEY Q5: the Testbook PDF key is A (168.4), but B + C + D + F = 57% = 205.2°; the GitHub key C (205.2) is right and is used',
    'KEY Q63: both sources key A (India), but India was in Group A (India, Pakistan, New Zealand, Bangladesh); Afghanistan was in Group B. Option texts A and D swapped (Afghanistan now A, India D), key A kept — Ashish to confirm',
    'Q18: the PDF picture prints 120° at C, but the official answer 100° needs angle DCE = 140° (as in the Testbook solution); the label at C redrawn as 140° and both angles written into the stem',
    'Q60 option A “Agra Fort” (not a tomb) → “Humayun’s Tomb”; Q64 options “1/2/3/4” → “1st/2nd/3rd/4th”; Q80 options given “on his flute” like the sentence; Q87 options reworded to answer “why” (meaning unchanged)',
    'Q9 approximation, Q10 powers, Q15 AP sum and Q16 squares restored (broken KaTeX in the GitHub text); Q13 table completed from the PDF (cut in the GitHub data); Q12, Q13 tables row by row; Q19 Rs. → ₹; Q21 minus signs; bare-expression stems Q1, Q2, Q11, Q15, Q16 given “Find the value of the following expression.”',
    'Q33 and Q34 cut stems completed from the PDF (NN207 : ? and XTW710 : ZVY890 were missing in the GitHub data); Q28 stem reworded as a day-of-week question',
    'Q69, Q70 underlining restored; Q84, Q85 cut stems completed from the PDF; small grammar tidy-ups in Q3, Q4, Q7, Q12, Q17, Q41, Q45, Q47, Q48, Q53, Q54, Q55, Q57, Q58, Q60, Q61, Q66, Q67, Q85, Q90',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 7, 8, 11, 12, 13, 14, 17, 19, 23, 24, 35, 36, 37, 43, 46, 49, 56, 58, 59, 62, 65, 68, 72, 73, 74, 77, 78, 79, 81, 82, 86, 89],
            hard=[9, 15, 30, 32, 38, 40, 41, 47, 48, 51, 52, 57, 64, 67, 69, 84, 85, 87])
