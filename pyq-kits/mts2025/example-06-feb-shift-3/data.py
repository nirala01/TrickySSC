META = dict(prefix='ssc-mts-2025-06-feb-shift-3', paper='SSC MTS 2025 Feb 06 Shift 3 (held on 06 Feb 2026)',
            date='06/02/2026', shift=3, dd='06', mon='Feb', year=2025, src='06-feb-s3')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {1: 'stem', 2: 'stem', 3: 'stem', 4: 'stem', 19: 'stem', 20: 'stem', 29: 'both', 30: 'both', 38: 'both', 39: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF picture; the rest are black/white rasters
# of the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes).
FIGSRC = {
    1: ('pie_pct', [('P', 15), ('Q', 25), ('R', 12), ('S', 25), ('T', 23)], 'Production of wheat (in per cent)'),
    2: ('pie_pct', [('B1', 20), ('B2', 12), ('B3', 15), ('B4', 18), ('B5', 35)], 'Soldiers (in per cent)'),
    3: ('bar', [('C1', 80), ('C2', 100), ('C3', 90), ('C4', 70), ('C5', 110)], 'Number of buses'),
    4: ('bar2', [('D1', 100, 120), ('D2', 200, 180), ('D3', 140, 160), ('D4', 80, 120), ('D5', 120, 140)], 'Number of employees', ('M', 'F')),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
    29: ('png', 'raw/q29_stem.png', ['raw/q29_opt1.png', 'raw/q29_opt2.png', 'raw/q29_opt3.png', 'raw/q29_opt4.png']),
    30: ('png', 'raw/q30_stem.png', ['raw/q30_opt1.png', 'raw/q30_opt2.png', 'raw/q30_opt3.png', 'raw/q30_opt4.png']),
    38: ('png', 'raw/q38_stem.png', ['raw/q38_opt1.png', 'raw/q38_opt2.png', 'raw/q38_opt3.png', 'raw/q38_opt4.png']),
    39: ('png', 'raw/q39_stem.png', ['raw/q39_opt1.png', 'raw/q39_opt2.png', 'raw/q39_opt3.png', 'raw/q39_opt4.png']),
}

FB = '[FIGURE-BASED] '
FO = ['(figure 1)', '(figure 2)', '(figure 3)', '(figure 4)']
EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
FIGSER = ('In the following figure series, select the figure which can be placed at the sign of question mark (?) from the given '
          'alternatives.')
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
PASSIVE = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'

ACTIVE = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
FIGAN = ('Two figures given on the left side of (::) are related by some logic/rule/relation. Select the missing figure on the right side '
         'of (::) from the given alternatives based on the same logic/rule/relation.')
NUMAN = ('Select the option that is related to the third number in the same way as the second number is related to the first number '
         'and the sixth number is related to the fifth number.[BR]')
LNAN = ('Select the option that is related to the fifth letter-number cluster in the same way as the second letter-number cluster is '
        'related to the first letter-number cluster and the fourth letter-number cluster is related to the third letter-number cluster.[BR]')
ONLY = ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Bertolt Brecht began writing plays in the 1920s, but they didn’t gain recognition in the West until the mid-20th century, "
                "when people began rejecting Stanislavsky-oriented realism and the presentation of well-made plays on stage. Epic theatre "
                "is based on the theories and practices developed by Brecht in the twenties. ‘Epic theatre, German episches Theater, a mode "
                "of instructive theatre showing a number of not so tightly knit scenes that refrained from creating an illusion and "
                "frequently broke the plot to talk to the spectators in a direct manner with analysis, argument, or evidence.’ It follows "
                "the episodic structure and didactic style of Expressionist drama directed by Erwin Piscator. In these plays, Brecht makes "
                "use of the ‘alienation effect’ to dissuade the audience from empathizing with characters and focus objectively on the "
                "action and argument and draw a conclusion. This theatre also shows Chinese theatre influence, as the actors kept a "
                "distance from the characters they impersonated on stage.")

T = {
 1: (FB + 'The pie chart given below shows the production of wheat by 5 factories P, Q, R, S and T. The data is presented in terms of per cent.||What is the ratio of the production of wheat by P to the total production of wheat by Q and S?',
     ['\\( 2 : 7 \\)', '\\( 3 : 10 \\)', '\\( 5 : 11 \\)', '\\( 6 : 11 \\)']),
 2: (FB + 'The pie chart given below shows the number of soldiers in 5 barracks B1, B2, B3, B4 and B5. The data is presented in terms of per cent. The number of soldiers in B1 = 2340.||The number of soldiers in another barrack B6 is 30 per cent more than the total number of soldiers in B2 and B4. What is the number of soldiers in B6?',
     ['4387', '4563', '4184', '4279']),
 3: (FB + 'The bar graph given below shows the number of buses in 5 cities C1, C2, C3, C4 and C5.||What is the difference between the maximum number of buses in a city and the minimum number of buses in a city among the given cities?',
     ['30', '40', '50', '60']),
 4: (FB + 'The bar graph given below shows the number of males (M) and females (F) working in 5 departments D1, D2, D3, D4 and D5 of a company.||In which department is the total number of males and females together the maximum?',
     ['D1', 'D4', 'D5', 'D2']),
 5: ('A can do a job in 20 days and B can do it in 30 days. They work on alternate days, with A starting the job. In how many days is the job finished?',
     ['23', '23.5', '24', '24.5']),
 6: ('A chef prepares 100 litres of soup in which the ratio of tomato puree to water is \\( 3 : 2 \\). Later, 20 litres of this soup is removed and replaced with pure tomato puree. What is the new ratio of tomato puree to water?',
     ['\\( 4 : 1 \\)', '\\( 17 : 8 \\)', '\\( 5 : 2 \\)', '\\( 13 : 7 \\)']),
 7: ('A dealer gives a 20% discount on the marked price of a book. If the selling price of the book is ₹840, what is its marked price?',
     ['₹950', '₹980', '₹1,050', '₹1,080']),
 8: ('X, Y and Z invest ₹12,000, ₹15,000 and ₹18,000 respectively. X invests for 12 months, Y for 8 months and Z for 10 months. If the total profit is ₹22,000, calculate Y’s share.',
     ['₹5,085.65', '₹5,525.55', '₹5,945.95', '₹5,125.25']),
 9: ('A mixture contains 15% of substance A and 85% of substance B. If you add more of A so that the new mixture contains 35% of A, by what percentage did the quantity of A increase?',
     ['155.13%', '205.13%', '185.13%', '125.13%']),
 10: ('Arrange the following values in descending order.||\\( 3\\dfrac{5}{6}, \\quad \\dfrac{25}{6}, \\quad 3\\dfrac{1}{2}, \\quad \\dfrac{22}{6} \\)',
      ['\\( \\dfrac{25}{6} \\gt 3\\dfrac{5}{6} \\gt 3\\dfrac{1}{2} \\gt \\dfrac{22}{6} \\)', '\\( \\dfrac{25}{6} \\gt 3\\dfrac{5}{6} \\gt \\dfrac{22}{6} \\gt 3\\dfrac{1}{2} \\)',
       '\\( \\dfrac{25}{6} \\gt \\dfrac{22}{6} \\gt 3\\dfrac{5}{6} \\gt 3\\dfrac{1}{2} \\)', '\\( 3\\dfrac{1}{2} \\gt \\dfrac{22}{6} \\gt 3\\dfrac{5}{6} \\gt \\dfrac{25}{6} \\)']),
 11: ('The sum of the squares of two consecutive natural numbers is 313. What is the larger of the two numbers?', ['13', '12', '9', '11']),
 12: (EXPR + '\\( \\dfrac{1}{6 + \\sqrt{3}} + \\dfrac{1}{6 - \\sqrt{3}} = ? \\)',
      ['\\( \\dfrac{5}{11} \\)', '\\( \\dfrac{7}{13} \\)', '\\( \\dfrac{4}{11} \\)', '\\( \\dfrac{9}{11} \\)']),
 13: ('The product of three consecutive odd numbers is 693. What is the sum of the largest and the smallest of the three numbers?',
      ['18', '14', '15', '17']),
 14: (EXPR + '\\( (\\sqrt{3} + \\sqrt{2}) + \\dfrac{1}{\\sqrt{3} - \\sqrt{2}} = ? \\)',
      ['\\( \\dfrac{3}{2}(\\sqrt{3} + \\sqrt{2}) \\)', '\\( \\dfrac{5}{2}(\\sqrt{3} + \\sqrt{2}) \\)', '\\( \\dfrac{1}{2}(\\sqrt{3} + \\sqrt{2}) \\)', '\\( 2(\\sqrt{3} + \\sqrt{2}) \\)']),
 15: ('Which least number should be subtracted from 5678 to make it divisible by 6?', ['4', '5', '3', '2']),
 16: (EXPR + '\\( 11^2 + 12^2 + 13^2 + \\dots + 45^2 = ? \\)', ['31020', '33030', '32020', '31010']),
 17: ('The average of 10 numbers is X and one of these numbers is 54. If 54 is replaced with 20, then what will be the new average?',
      ['\\( X + 3 \\)', '\\( X - 3.4 \\)', '\\( X - 4.2 \\)', '\\( X + 2.8 \\)']),
 18: ('What is the average of the first 25 prime numbers?', ['64.25', '42.4', '46.5', '37.5']),
 19: (FB + 'In the given figure, AB is parallel to CD. Angle PRB = 82 degrees. What is the value (in degrees) of angle QSC?',
      ['108', '98', '82', '72']),
 20: (FB + 'In the given figure, AB is parallel to DE. Angle BAC = 32 degrees and angle CDE = 43 degrees. What is the value (in degrees) of angle ACD?',
      ['85', '75', '90', '95']),
 21: (SER + '||D, A, V, S, N, ?, F, C', ['N', 'K', 'M', 'J']),
 22: ('Select the option that is related to the sixth letter cluster in the same way as the first letter cluster is related to the second letter cluster and the third letter cluster is related to the fourth letter cluster.||\\( \\text{DPT} : \\text{IUY} :: \\text{ICR} : \\text{NHW} :: ? : \\text{SXP} \\)',
      ['NSK', 'IRZ', 'KRY', 'KUZ']),
 23: (SER + '||AM, XI, ?, RA, OW, LS, IO, FK', ['RE', 'UE', 'XD', 'UF']),
 24: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the letter clusters of the same set by some logic/rule/relation. From the given alternatives, select a group of letter clusters which follows the same logic/rule/relation.||(KF, IC, GZ)[BR](FW, DT, BQ)',
      ['(QY, OV, MS)', '(HR, FP, DM)', '(PI, NG, HD)', '(DV, BT, BQ)']),
 25: ('What will be the sum of the number of Sundays in the months of March and December of 2019?', ['9', '7', '10', '8']),
 26: ('In the year 1910, which of the following months had 5 Thursdays?[BR]I. March[BR]II. May', ONLY),
 27: ('The heights of 5 students J, K, L, M and N are compared. No two students have the same height. K is shorter than L but taller than J. No one is shorter than N. L is not the tallest among them.||How many students are shorter than L but taller than N?',
      ['3', '2', '1', '0']),
 28: ('7 girls G1, G2, G3, G4, G5, G6 and G7 are sitting around a circular table facing away from the centre (not necessarily in the same order). G4 is not next to G6. G2 is not next to G1. G6 is second to the left of G3. G1 is third to the right of G3. G7 is third to the right of G6.||Counting towards the left of G4, how many girls are sitting between G4 and G6?',
      ['2', '4', '3', '1']),
 29: (FB + FIGAN, FO),
 30: (FB + FIGAN, FO),
 31: (LNAN + NOTE + '||\\( \\text{QF20} : \\text{RH40} :: \\text{LX15} : \\text{MZ30} :: \\text{GP12} : ? \\)', ['HR24', 'IQ24', 'HS24', 'HR14']),
 32: (LNAN + NOTE + '||\\( \\text{ADJ120} : \\text{NHE280} :: \\text{RKI130} : \\text{MOV290} :: \\text{LVT160} : ? \\)',
      ['ZPX300', 'PXZ340', 'XZP320', 'PZX320']),
 33: ('Arrange the given words in the sequence in which they occur in the dictionary.[BR]1. Discriminate[BR]2. Discrepancy[BR]3. Discreet[BR]4. Discredit[BR]5. Discuss',
      ['43251', '12345', '43215', '43125']),
 34: (NUMAN + NOTE + '||\\( 5077 : 5034 :: 1558 : ? :: 3323 : 3280 \\)', ['1519', '1510', '1515', '1514']),
 35: (NUMAN + NOTE + '||\\( 871 : 550 :: 397 : ? :: 630 : 309 \\)', ['84', '56', '76', '61']),
 36: ('In a certain code language, ‘BUCK’ is coded as ‘DYZF’ and ‘FLOW’ is coded as ‘HPLR’. How will ‘HANK’ be coded in the same code language?',
      ['IGJF', 'HFKG', 'IEJE', 'JEKF']),
 37: ('At what time (in PM) will the angle between the hour hand and the minute hand of a clock be 100 degrees?', ['6:15', '1:55', '7:20', '3:00']),
 38: (FB + FIGSER, FO),
 39: (FB + FIGSER, FO),
 40: ('The present ages of A and B are 11 years and 15 years respectively. What was the ratio of the ages of A and B 6 years ago?',
      ['\\( 9 : 5 \\)', '\\( 5 : 9 \\)', '\\( 11 : 9 \\)', '\\( 5 : 11 \\)']),
 41: ('Which of the following is an example of a gas-in-solid (solid foam) type of colloid?', ['Milk', 'Mist', 'Milk of magnesia', 'Sponge']),
 42: ('In India, what was the share of the industrial sector in GDP in 1950–51?', ['5%', '13%', '50%', '65%']),
 43: ('Which of the following pairs is NOT correctly matched?[BR]I. The Panchayats – Part X[BR]II. Official Language – Part XVII', ONLY),
 44: ('The Coriolis force deflects winds towards the right in the northern hemisphere and towards the left in the southern hemisphere. This is known as _______.',
      ['Ferrel’s law', 'Wagner’s law', 'Homes’s law', 'Davis’s law']),
 45: ('How many chambers are there in the heart of amphibians?', ['2', '3', '4', '5']),
 46: ('The term ‘Samyakcharitra’ in Jainism refers to ____.', ['Right faith', 'Right conduct', 'Right meditation', 'Right knowledge']),
 47: ('Which of the following dances is traditionally performed in the state of Nagaland?', ['Shon', 'Leshalaptu', 'Phulpati', 'Lezim']),
 48: ('Which of the following organs secretes adrenaline in animals?', ['Pituitary gland', 'Thyroid gland', 'Adrenal gland', 'Thymus gland']),
 49: ('The ‘Pushkar fair’ is held in which of the following Indian states?', ['Rajasthan', 'Kerala', 'Punjab', 'Bihar']),
 50: ('In 1600, which English Queen granted a charter to the East India Company, giving it exclusive trading rights with the East?',
      ['Queen Victoria', 'Queen Mary', 'Queen Anne', 'Queen Elizabeth I']),
 51: ('In which Indian state is the ‘Bushu’ festival traditionally celebrated?', ['Bihar', 'Punjab', 'Nagaland', 'Karnataka']),
 52: ('The galaxies are spread over vast distances, which are measured in ____.', ['light years', 'kilometres', 'metres', 'nanometres']),
 53: ('Which of the following incidents took place on 13 April 1919?',
      ['Ahmedabad Mill Workers Movement', 'Jallianwala Bagh Massacre', 'Chauri-Chaura incident', 'Champaran Satyagraha Movement']),
 54: ('What are the names of the two spacecraft involved in the Proba-3 mission?',
      ['SunSat and EarthSat', 'Proba-A and Proba-B', 'Ocra and Nexus', 'Coronagraph and Occulter']),
 55: ('As per the 5th report of the National Family Health Survey (2019–21), the sex ratio of the total population of India (females per 1000 males) is _____.',
      ['1020', '990', '950', '1080']),
 56: ('The kinetic energy of an object increases with its _____.', ['speed', 'friction', 'volume', 'density']),
 57: ('In March 2025, which country’s government was accused of using a ‘sonic weapon’, a device that emits painful sound waves, against protestors?',
      ['Serbia', 'Egypt', 'Greece', 'Madagascar']),
 58: ('India aims to increase its wind energy capacity from 42 GW to 140 GW by ______.', ['2030', '2035', '2040', '2050']),
 59: ('Which of the following ports is located 105 km downstream from Kolkata and has been constructed to reduce the congestion at Kolkata port?',
      ['Paradip', 'Kandla', 'Jawaharlal Nehru', 'Haldia']),
 60: ('Who is the author of the book ‘In the Footsteps of Mahatma… Gandhi and Sanitation’?',
      ['Raja Rao', 'Arun Shourie', 'Sudarshan Iyengar', 'Kamala Das']),
 61: ('All branches of Vijaya Bank and Dena Bank started to function as branches of Bank of Baroda from April 1, ______.',
      ['2019', '2021', '2023', '2017']),
 62: ('According to the laws of table tennis, a player can win a game of table tennis by scoring ______ points (if there is no tie at 10-10).',
      ['11', '9', '12', '15']),
 63: ('Who built ‘Dinpanah’ on the mound of ancient Indraprastha?', ['Bakhtiyar Khilji', 'Akbar', 'Humayun', 'Mohammed Bin Tughlaq']),
 64: ('Which of the following is a Tat Vadya?', ['Para', 'Dandia', 'Dilruba', 'Flute']),
 65: ('Which country is ranked 1st in the Global Firepower Index 2025 with the lowest Power Index score of 0.0744?', ['USA', 'Russia', 'China', 'India']),
 66: ('From the alternatives given below, select the correct meaning of the idiom.||Make one’s toes curl',
      ['To be and remain active, alert, and focused',
       'To insult, offend, or upset someone, especially by involving oneself in that which is someone else’s responsibility',
       'To cause one an acute feeling of disgust, shame, embarrassment, or anguish',
       'To tentatively begin or get involved in a new experience']),
 67: ('Choose the correctly spelt word from the given options.', ['Embarasment', 'Embarrasment', 'Embarassment', 'Embarrassment']),
 68: (SPELL + '||His <u>laconec</u> response to the detailed question frustrated the interviewer, who expected more elaboration.',
      ['laconic', 'lakonic', 'lacounic', 'No replacement required']),
 69: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The central bank <u>stressed</u> the importance of <u>prudance</u> in <u>fiscal</u> policy to maintain stability and avoid unnecessary pressure on the national <u>currency</u>.',
      ['stressed', 'prudance', 'fiscal', 'currency']),
 70: ('Choose the misspelt word from the given options.', ['Critisism', 'Optimism', 'Pessimism', 'Egotism']),
 71: ('Choose the word that is most opposite in meaning to ‘cosy’.', ['Uncomfortable', 'Homely', 'Comfortable', 'Snug']),
 72: ('Choose the word that is the antonym of ‘Go on’.', ['Proceed', 'Continue', 'Persist', 'Stop']),
 73: ('Choose the correct word to complete the sentence.||The old castle was said to be haunted by a ______.', ['night', 'knight', 'nigh', 'knit']),
 74: (OWS + '||A person who opposes war.', ['Sadist', 'Pacifist', 'Terrorist', 'Nihilist']),
 75: (PASSIVE + '||They have built a new bridge across the river.',
      ['A new bridge has been built across the river.', 'A new bridge was being built across the river.',
       'A new bridge is built across the river.', 'A new bridge will be built across the river.']),
 76: (PASSIVE + '||Couldn’t the mechanic identify the problem?',
      ['Can’t the problem be identified by the mechanic?', 'Couldn’t the problem be identified by the mechanic?',
       'Couldn’t the problem identified by the mechanic?', 'Couldn’t the problem be identify by the mechanic?']),
 77: (ACTIVE + '||Had the concert tickets already been sold out by the event organisers?',
      ['Have the event organisers already sold out the concert tickets?', 'Did the event organisers already sell out the concert tickets?',
       'Were the event organisers already selling out the concert tickets?', 'Had the event organisers already sold out the concert tickets?']),
 78: (ERR + '||I want to spend some time in the forest passing with trees and enjoying the natural beauty.',
      ['I want to spend', 'some time in the', 'forest passing with trees', 'and enjoying the natural beauty.']),
 79: (ACTIVE + '||When was the money transferred to you by her?',
      ['When does she transfer the money to you?', 'When did she transferred the money to you?',
       'When did she transfer the money to you?', 'When was she transferring the money to you?']),
 80: (PREP + '||There is a sports car available _______ sale in Bapuji Nagar.', ['on', 'for', 'to', 'through']),
 81: (IMP + '||The review panel concluded that the policy was <u>replete in inconsistencies and therefore required</u> immediate revision.',
      ['replete with inconsistencies and therefore required', 'replete of inconsistencies and therefore requiring',
       'replete by inconsistencies and therefore requires', 'No improvement required']),
 82: (PREP + '||The athlete has no chance _______ winning this match.', ['on', 'of', 'for', 'by']),
 83: (PJ + '||S1. He surveyed the way over to the terrace from which the archers had fired.[BR]A. Going to the side of the bridge, he judged distances and how difficult it would be to reach that terrace, drew the Blades of Athena, and then leaped into space.[BR]B. The archers had to be guarding something important.[BR]C. That provided him as good a direction to explore as any.[BR]D. And if he approached cautiously enough, he might find a way to declare his intentions of speaking with the Sisters of Fate so he would not have to fight his way through a phalanx of other guards.[BR]S2. The blades dug into the ornate stonework facing the palace wall.',
      ['ACBD', 'BDAC', 'DBAC', 'CBDA']),
 84: (PJ + '||S1. Twilight was descending like a rain of gray ashes.[BR]A. A minute later Lulu entered like a whirlwind, slamming doors, overturning chairs that she might hurry more.[BR]B. It was the hour in which the Via Toledo becomes dangerous because of the great number of large and small carriages that pass up and down in a continuous stream.[BR]C. Sofia, standing at the window that opened out onto the balcony, was gazing down into the crowded, noisy street.[BR]D. Sofia seemed looking for someone; suddenly a vivid flush passed over her face, she bent her head slightly, then suddenly paled and turned back into the room.[BR]S2. “What are you doing here, Donna Sofia Santangelo? Are you reading?”',
      ['BDAC', 'CBDA', 'CBAD', 'DACB']),
 85: (IMP + '||<u>The reason why I am confused is because</u> they are giving me mixed signals.',
      ['Why am I confused is because', 'The reason for my confusion is because', 'I am confused because', 'No improvement required']),
 86: ('Why did Brecht’s plays gain recognition in the West only in the mid-20th century?',
      ['The audiences started to reject the realism of Stanislavsky and the well-made plays and looked for new theatrical forms.',
       'Brecht changed his style and began writing romantic dramas, which were easier to digest by the public.',
       'An explanation for this is that his plays were not allowed in Europe until the end of World War II.',
       'Another reason for this is that he deserted political matters and solely concentrated on entertainment.']),
 87: ('What is the defining feature of Epic Theatre according to Brecht’s theory?',
      ['A plot that is closely woven together and thus conjures up a strong illusion of reality along with emotional identification',
       'An emphasis on melodrama and sentimental storytelling in order to evoke empathy',
       'A series of loosely connected scenes that break the illusion and encourage critical thinking',
       'The use of improvisation as the only means of communication without any structured narrative']),
 88: ('Which theatrical technique did Brecht use to prevent audience empathy and maintain critical distance?',
      ['Alienation effect, keeps the audience critical', 'Catharsis, from Greek tragedy',
       'Stream-of-consciousness, from modernist fiction', 'Method acting, by Stanislavsky']),
 89: ('What was the factor that contributed to Brecht’s concept that performers ought to maintain a certain amount of detachment from their roles?',
      ['The realistic acting approach practised by Stanislavsky', 'The spontaneous methods used in the Italian commedia dell’arte',
       'The emotional truthfulness in Chekhov’s plays',
       'The significant movements of the Chinese theatre, where players do not completely identify with their character']),
 90: ('Which of the following best distinguishes Epic Theatre from traditional realist drama?',
      ['It presents the story in an episodic manner and interacts with the audience directly to provoke their critical thinking',
       'It seeks to encourage the audience’s emotional release by making the illusion of reality more convincing.',
       'It avoids addressing social issues and primarily explores internal psychological conflicts.',
       'It emphasizes ornate sets and costumes specifically to heighten the illusion of reality.']),
}

CONCEPT = {
 1: 'Data Interpretation — Pie Chart (Per Cent)', 2: 'Data Interpretation — Pie Chart (Per Cent)', 3: 'Data Interpretation — Bar Graph',
 4: 'Data Interpretation — Double Bar Graph', 5: 'Time & Work — Alternate Days', 6: 'Mixture — Replacement', 7: 'Discount — Marked Price',
 8: 'Partnership — Different Time Periods', 9: 'Mixture — Adding One Component', 10: 'Fractions — Ordering', 11: 'Number System — Consecutive Numbers',
 12: 'Simplification — Surds', 13: 'Number System — Consecutive Odd Numbers', 14: 'Simplification — Rationalisation', 15: 'Divisibility by 6',
 16: 'Simplification — Sum of Squares', 17: 'Average — Replacement', 18: 'Average — Prime Numbers', 19: 'Geometry — Parallel Lines and Transversal',
 20: 'Geometry — Parallel Lines',
 21: 'Letter Series', 22: 'Letter Analogy', 23: 'Letter Series', 24: 'Letter Cluster Sets', 25: 'Calendar — Counting Days',
 26: 'Calendar — Day of a Date', 27: 'Ranking — Heights', 28: 'Seating Arrangement — Circular', 29: 'Figure Analogy', 30: 'Figure Analogy',
 31: 'Mixed Analogy — Letter-Number Clusters', 32: 'Mixed Analogy — Letter-Number Clusters', 33: 'Dictionary Order', 34: 'Number Analogy',
 35: 'Number Analogy', 36: 'Coding-Decoding — Letter Shift', 37: 'Clock — Angle Between Hands', 38: 'Figure Series', 39: 'Figure Series',
 40: 'Ages — Ratio',
 41: 'Chemistry — Colloids', 42: 'Economics — Sectors of the Economy', 43: 'Polity — Parts of the Constitution', 44: 'Geography — Winds',
 45: 'Biology — Heart of Vertebrates', 46: 'Ancient History — Jainism', 47: 'Art & Culture — Folk Dances', 48: 'Biology — Endocrine Glands',
 49: 'Art & Culture — Fairs', 50: 'Modern History — East India Company', 51: 'Art & Culture — Festivals', 52: 'Physics — Units of Distance',
 53: 'Modern History — Jallianwala Bagh', 54: 'Current Affairs — Space Missions', 55: 'Geography — Population (NFHS-5)',
 56: 'Physics — Kinetic Energy', 57: 'Current Affairs — World', 58: 'Current Affairs — Renewable Energy', 59: 'Geography — Ports of India',
 60: 'Books & Authors', 61: 'Economics — Bank Mergers', 62: 'Sports — Table Tennis', 63: 'Medieval History — Humayun',
 64: 'Art & Culture — Musical Instruments', 65: 'Current Affairs — Indices',
 66: 'Idioms & Phrases', 67: 'Spelling — Correctly Spelt Word', 68: 'Spelling — Replacement', 69: 'Spelling — Misspelt Word',
 70: 'Spelling — Misspelt Word', 71: 'Antonyms', 72: 'Antonyms', 73: 'Homonyms', 74: 'One Word Substitution', 75: 'Active & Passive Voice',
 76: 'Active & Passive Voice', 77: 'Active & Passive Voice', 78: 'Spot the Error', 79: 'Active & Passive Voice',
 80: 'Fill in the Blanks — Prepositions', 81: 'Sentence Improvement — Prepositions', 82: 'Fill in the Blanks — Prepositions',
 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement — Redundancy',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.data-interpretation', 2: 'quant.data-interpretation', 3: 'quant.data-interpretation', 4: 'quant.data-interpretation',
 5: 'quant.time-work', 6: 'quant.mixture-alligation', 7: 'quant.discount', 8: 'quant.partnership', 9: 'quant.mixture-alligation',
 10: 'quant.decimal-fraction', 11: 'quant.number-system', 12: 'quant.simplification', 13: 'quant.number-system', 14: 'quant.simplification',
 15: 'quant.divisibility', 16: 'quant.simplification', 17: 'quant.average', 18: 'quant.average', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.analogy-letter', 23: 'reason.series', 24: 'reason.analogy-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.ranking-arrangement', 28: 'reason.seating-arrangement', 29: 'reason.figure-analogy',
 30: 'reason.figure-analogy', 31: 'reason.analogy-mixed', 32: 'reason.analogy-mixed', 33: 'reason.word-formation', 34: 'reason.analogy-number',
 35: 'reason.analogy-number', 36: 'reason.coding-decoding', 37: 'reason.calendar-clock', 38: 'reason.figure-series', 39: 'reason.figure-series',
 40: 'quant.ages',
 41: 'ga.chemistry', 42: 'ga.economics', 43: 'ga.polity', 44: 'ga.geography-world', 45: 'ga.biology', 46: 'ga.history-ancient',
 47: 'ga.art-culture', 48: 'ga.biology', 49: 'ga.art-culture', 50: 'ga.history-modern', 51: 'ga.art-culture', 52: 'ga.physics',
 53: 'ga.history-modern', 54: 'ga.current-affairs', 55: 'ga.geography-india', 56: 'ga.physics', 57: 'ga.current-affairs',
 58: 'ga.current-affairs', 59: 'ga.geography-india', 60: 'ga.static-books-authors', 61: 'ga.economics', 62: 'ga.static-sports',
 63: 'ga.history-medieval', 64: 'ga.art-culture', 65: 'ga.current-affairs',
 66: 'eng.idioms-phrases', 67: 'eng.spelling', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.antonyms',
 72: 'eng.antonyms', 73: 'eng.homonyms', 74: 'eng.one-word', 75: 'eng.active-passive', 76: 'eng.active-passive', 77: 'eng.active-passive',
 78: 'eng.error-spotting', 79: 'eng.active-passive', 80: 'eng.fill-blanks', 81: 'eng.sentence-improvement', 82: 'eng.fill-blanks',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

FIXES = [
    'Q42: option B is “13%” as printed in the Testbook PDF (the GitHub data has “11.8%”); the current NCERT gives 13 per cent for 1950–51, the older edition gave 11.8 per cent — same key',
    'Q1, Q2 pies (P 15%, Q 25%, R 12%, S 25%, T 23%; B1 20%, B2 12%, B3 15%, B4 18%, B5 35%), Q3 bar graph (C1 80, C2 100, C3 90, C4 70, C5 110) and Q4 double bar graph (D1 100/120, D2 200/180, D3 140/160, D4 80/120, D5 120/140) redrawn from the Testbook PDF pictures',
    'Q10 mixed fractions, Q12 and Q14 fractions with square roots, Q16 squares restored (the PDF text layer prints them flat); Q12, Q14, Q16 bare-expression stems given “Find the value of the following expression.”; Q7, Q8 “Rs.” → ₹',
    'Q18: “first 25 prime natural numbers” → “first 25 prime numbers”; Q28: “facing opposite to the centre” → “facing away from the centre”; Q41: “gas-solid foam type of colloid” → “gas-in-solid (solid foam) type of colloid”',
    'Q87 option D: “comunication” → “communication”; Q89 option A: “practiced” → “practised”; passage: “Well-made” → “well-made”, “episches Theatre” → “episches Theater”',
    'small grammar tidy-ups in Q2, Q4, Q9, Q11, Q25, Q26, Q27, Q37, Q40, Q43, Q44, Q48, Q49, Q54, Q57, Q59',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
# Judge each question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or
# three steps, or a fact from the standard books; hard = long working, a trap, or a fact few candidates know.
DIFF = dict(easy=[1, 3, 4, 7, 11, 13, 15, 17, 19, 21, 22, 31, 34, 35, 36, 40, 45, 48, 49, 50, 52, 53, 56, 62, 67, 70, 71, 72, 74, 75, 80, 82, 86, 88],
            hard=[9, 16, 18, 26, 28, 42, 47, 51, 54, 57, 60, 83])
