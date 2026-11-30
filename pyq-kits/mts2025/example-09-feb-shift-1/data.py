META = dict(prefix='ssc-mts-2025-09-feb-shift-1', paper='SSC MTS 2025 Feb 09 Shift 1 (held on 09 Feb 2026)',
            date='09/02/2026', shift=1, dd='09', mon='Feb', year=2025, src='09-feb-s1')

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
PREP = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.'
PJ = ('Given below are six sentences taken from a paragraph. The first and the last sentences are numbered S1 and S2 and are placed in '
      'the first and last positions respectively and are fixed in their positions. The other four sentences between the first and last '
      'sentences are jumbled up and are numbered A, B, C and D. Rearrange the jumbled sentences in a logical sequence keeping the unity '
      'and coherence of the paragraph intact. Choose the correct alternative that best describes the sequence.')
PV = 'Which of the following options is the most suitable conversion of the following sentence into passive voice?'
AV = 'Which of the following options is the most suitable conversion of the following sentence into active voice?'
SEVEN = ('7 males A, B, C, D, E, F and G are sitting in a row facing north (not necessarily in the same order). Only four males are to '
         'the left of A. B is the immediate neighbour of A and C. D is third to the left of E. F is not the immediate neighbour of E.||')

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Novels are a diverse and expansive category of fiction characterized by lengthy narratives that explore various themes, "
                "characters, and plots. Among the many types of novels, certain genres stand out due to their popularity and distinctive "
                "features.[BR]The mystery novel centers on a crime committed at the beginning of the story, usually a murder or theft. The "
                "narrative unfolds as characters seek to discover who committed the crime. In contrast, thriller novels focus on preventing "
                "a future crime, building suspense as protagonists race against time to stop devastating events. Both genres intrigue "
                "readers but from different narrative perspectives.[BR]The romance novel is dedicated to exploring the development of a "
                "romantic relationship. Typically, the story involves obstacles that lovers must overcome to reach a happy or emotionally "
                "satisfying ending. The science fiction novel transports readers to futuristic or imaginative worlds, incorporating advanced "
                "technology, space exploration, or alien life forms to explore human experience in speculative contexts.[BR]Other types "
                "include the psychological novel, which delves into the mental and emotional states of characters, often highlighting "
                "internal conflicts intertwined with thriller elements. The proletarian novel represents the working class’s daily life, "
                "offering social or moral commentary without fantasy elements.[BR]Each novel type serves a unique purpose, catering to "
                "diverse reader interests and reflecting different aspects of human nature and society.")

T = {
 1: (EXPR + '\\( 47 + 58 - 39 + 66 \\times 2 - (29 + 12) = ? \\)', ['157', '159', '161', '163']),
 2: (EXPR + '\\( 71 + 36 - (28 + 14) + 95 - 53 + 24 = ? \\)', ['131', '133', '135', '137']),
 3: (EXPR + '\\( 91 + (28 \\times 1) - 34 + 29 + 17 \\div 1 - 26 = ? \\)', ['105', '107', '109', '111']),
 4: ('A 40-litre mixture of acid and water contains acid and water in the ratio 3:1. 8 litres of this mixture is removed and replaced with another solution of acid and water in the ratio 1:3. What is the final ratio of acid to water in the resulting mixture?',
     ['1:1', '13:7', '13:5', '5:3']),
 5: ('Rajesh purchases 30 dozen pens at the rate of ₹475 per dozen. He sells each pen for ₹66. What is his total profit or loss percentage?',
     ['66.74%', '65.78%', '64.73%', '56.64%']),
 6: ('If a:b = 3:4 and b:c = 5:7, find the ratio a:c.', ['15:28', '12:21', '10:21', '9:14']),
 7: ('A student was supposed to multiply a number by \\( \\dfrac{19}{18} \\) but instead multiplied it by \\( \\dfrac{9}{8} \\). Find the percentage error in the student’s calculation.',
     ['7.58%', '8.58%', '5.58%', '6.58%']),
 8: ('A and B start a business with investments of ₹18,000 and ₹24,000, respectively. If the profit-sharing ratio is 3:4, determine the ratio of the time periods for which A and B invested.',
     ['1:1', '2:5', '11:17', '7:9']),
 9: ('A square field has an area equal to that of a rectangle of dimensions 36 m × 49 m. Find the side of the square.',
     ['52 metres', '22 metres', '32 metres', '42 metres']),
 10: ('A three-digit number is such that the sum of the number and its square root is 132. Find the number.', ['111', '101', '121', '123']),
 11: ('A man spends 83% of his income. If his income increases by 23% and his expenditure increases by 13%, find the percentage increase in his savings.',
      ['61.82%', '67.82%', '71.82%', '77.82%']),
 12: ('Which of the following is greater than \\( \\dfrac{84}{108} \\)?',
      ['\\( \\dfrac{42}{60} \\)', '\\( \\dfrac{70}{80} \\)', '\\( \\dfrac{14}{25} \\)', '\\( \\dfrac{21}{40} \\)']),
 13: (EXPR + '\\( 10.5 - (9.75 - 4.25 - 3.50) = ? \\)', ['8.0', '7.75', '8.5', '8.25']),
 14: ('The product of two consecutive odd numbers is 323. What is the sum of the two numbers?', ['36', '34', '38', '30']),
 15: ('The sum of a positive number and its square is 90. What is the value of the number?', ['7', '8', '9', '6']),
 16: ('Which of the following numbers is NOT divisible by 4?', ['4844', '4732', '4612', '4951']),
 17: ('Which of the following numbers is divisible by both 3 and 4?', ['8235', '8491', '10320', '7582']),
 18: ('The average of the first ‘N’ even natural numbers is 55. What is the value of ‘N’?', ['54', '56', '52', '50']),
 19: ('The average of 30 observations is 60. The average of the first 15 observations is 62. The average of the last 16 observations is 55. What is the value of the 15th observation?',
      ['14', '7', '10', '12']),
 20: ('What will be the average of all the odd natural numbers between 6 and 44?', ['25', '20', '15', '28']),
 21: (WRONG + '||−203, −206, −209, −212, −215, −218, −221, −226', ['−226', '−215', '−206', '−212']),
 22: (SER + '||Z, T, ?, G, Z, T, M, G, Z', ['P', 'K', 'L', 'M']),
 23: ('Select the option that is related to the fifth letter cluster in the same way as the second letter cluster is related to the first letter cluster and the fourth letter cluster is related to the third letter cluster.||\\( \\text{VD} : \\text{EW} :: \\text{GM} : \\text{TN} :: \\text{KB} : ? \\)',
      ['NW', 'PW', 'MY', 'PY']),
 24: (SER + '||EY, HB, MF, PI, UM, XP, ?, FW', ['ET', 'CS', 'CT', 'FR']),
 25: ('Select the option that is related to the third letter cluster in the same way as the second letter cluster is related to the first letter cluster and the sixth letter cluster is related to the fifth letter cluster.||\\( \\text{EP} : \\text{BK} :: \\text{RK} : ? :: \\text{UC} : \\text{RX} \\)',
      ['OI', 'OF', 'PG', 'MF']),
 26: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the letter clusters of the same set by some logic/rule/relation. From the given alternatives, select a group of letter clusters which follows the same logic/rule/relation.||(LU, OX, RA)[BR](WX, ZA, CD)',
      ['(DQ, HS, KX)', '(AE, EG, HN)', '(BH, EK, HN)', '(AO, FP, IX)']),
 27: ('If 27 May 2024 is a Sunday, then what day will 28 November 2024 be?', ['Thursday', 'Wednesday', 'Friday', 'Tuesday']),
 28: ('The calendar for the year 1986 will be the same as that of which of the following years?', ['1998', '2010', '1997', '2019']),
 29: ('A person was born on 3 October 2019. On which day of the week will his 6th birthday fall?', ['Thursday', 'Friday', 'Wednesday', 'Saturday']),
 30: ('5 boys P, Q, R, S and T are sitting in a row facing north (not necessarily in the same order). Q and R are immediate neighbours. S and R are immediate neighbours. Only P is to the left of Q.||Who is sitting in the middle of the row?',
      ['Q', 'S', 'R', 'T']),
 31: (SEVEN + 'What is the position of F from the right end of the row?', ['Fifth', 'Fourth', 'Sixth', 'Seventh']),
 32: (SEVEN + 'What is the position of D from the left end of the row?', ['First', 'Fourth', 'Fifth', 'Second']),
 33: ('Select the option that is related to the second letter-number cluster in the same way as the third letter-number cluster is related to the fourth letter-number cluster and the fifth letter-number cluster is related to the sixth letter-number cluster.[BR]' + NOTE + '||\\( ? : \\text{AD200} :: \\text{WK500} : \\text{UG300} :: \\text{TO700} : \\text{RK500} \\)',
      ['DH300', 'CH400', 'HD400', 'CG300']),
 34: ('Select the option that is related to the sixth letter-number cluster in the same way as the first letter-number cluster is related to the second letter-number cluster and the third letter-number cluster is related to the fourth letter-number cluster.[BR]' + NOTE + '||\\( \\text{ADK10} : \\text{ZCJ110} :: \\text{BLP60} : \\text{AKO160} :: ? : \\text{RIL190} \\)',
      ['QHK90', 'HKQ90', 'SJM90', 'JSS90']),
 35: ('Select the option that is related to the fifth number in the same way as the second number is related to the first number and the fourth number is related to the third number.[BR]' + NOTE + '||\\( 5165 : 5113 :: 8326 : 8274 :: 1671 : ? \\)',
      ['1622', '1619', '1612', '1618']),
 36: ('Select the option that is related to the third number in the same way as the second number is related to the first number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 948 : 472 :: 702 : ? :: 600 : 298 \\)',
      ['341', '353', '349', '343']),
 37: ('In a certain code language, ‘SEVEN’ is coded as ‘19522514’ and ‘EIGHT’ is coded as ‘597820’. How will ‘GAME’ be coded in that code language?',
      ['57113', '13715', '71315', '71135']),
 38: ('In a certain code language, ‘CAPUT’ is coded as ‘DCSQO’ and ‘ADOBO’ is coded as ‘BFRXJ’. How will ‘DESKS’ be coded in the same code language?',
      ['CFTHN', 'FEXHN', 'EGVGN', 'DIVHP']),
 39: (WRONG + '||CD100, EH214, GM328, IP442, KT556, MX670', ['MX670', 'CD100', 'GM328', 'EH214']),
 40: (WRONG + '||MPL50, OMP320, QJT590, SGX860, UDB1130, UZG1400', ['OMP320', 'UDB1130', 'SGX860', 'UZG1400']),
 41: ('What are the products in a reaction where an acid reacts with a base?', ['Acid and water', 'Base and water', 'Salt and water', 'Gas and water']),
 42: ('Training of Rural Youth for Self-Employment (TRYSEM) was started in which year?', ['1965', '1971', '1979', '1983']),
 43: ('Which of the following glands in the human body is located lowest in the body?', ['Pineal gland', 'Pituitary gland', 'Thyroid gland', 'Adrenal gland']),
 44: ('Who among the following kings acquired the title of ‘Dakshinapatheshvara’ (lord of the south)?', ['Upagupta', 'Kharavela', 'Pulakesin II', 'Mahapadma Nanda']),
 45: ('‘Jhanjhar’ is a popular dance of which of the following Indian states?', ['Jharkhand', 'Madhya Pradesh', 'Maharashtra', 'Kerala']),
 46: ('The ‘International Kite Festival’ in Gujarat coincides with which festival?', ['Holi', 'Diwali', 'Krishna Janmashtami', 'Makar Sankranti']),
 47: ('Who was the commander of Siraj-ud-Daulah who played a significant role in Siraj-ud-Daulah’s defeat at the Battle of Plassey?',
      ['Alivardi Khan', 'Mir Jafar', 'Mulla Qutb Shah', 'Jagat Seth']),
 48: ('Which of the following gases is used as a fuel in vehicles these days?', ['Compressed natural gas', 'Nitrogen gas', 'Argon gas', 'Helium gas']),
 49: ('The International Space Station is a large space station in low Earth orbit at about ____ km from the Earth’s surface.', ['400', '1000', '5000', '22000']),
 50: ('In the 2024 Lok Sabha (general) elections, women made up about ____ of all the candidates contesting in the country.', ['10%', '14%', '16%', '21%']),
 51: ('‘FireSat’, a satellite put into orbit by Elon Musk’s SpaceX, is backed by which tech company?', ['Apple', 'Google', 'Amazon', 'Infosys']),
 52: ('Why does a paper cup not burn when it is filled with water and heated?',
      ['The water evaporates and cools the paper', 'The water absorbs the heat, preventing the paper from reaching its ignition temperature',
       'The paper becomes fireproof when wet', 'The water creates steam, which extinguishes the flame']),
 53: ('Which of the following economic activities is included in the primary sector?', ['Trade and logistics', 'Healthcare', 'Manufacturing', 'Fishing']),
 54: ('India qualified for the ____ FIFA World Cup in Brazil, but the AIFF refused to send a team, citing ‘disagreements over team selection and insufficient practice time’.',
      ['1942', '1962', '1950', '1954']),
 55: ('Which of the following activities is responsible for disturbing the balance between the process of soil formation and soil erosion?',
      ['Deforestation', 'Afforestation', 'Organic farming', 'Intercropping']),
 56: ('The National Capital Goods Policy in India was launched in ____.', ['2013', '2016', '2019', '2021']),
 57: ('Who is the author of the book ‘The Day I Stopped Drinking Milk’, a collection of heartfelt episodes for young adults?',
      ['Sudha Murty', 'Chetan Bhagat', 'Anita Desai', 'Samit Basu']),
 58: ('‘Shakti: The Divine Feminine’ is written by ______.', ['Rupa Bajwa', 'Sudha Murty', 'Arundhati Roy', 'Anuja Chandramouli']),
 59: ('‘Ankle hold’ and ‘Knee hold’ are terms related to which of the following sports?', ['Basketball', 'Gymnastics', 'Swimming', 'Kabaddi']),
 60: ('FX-CLEAR, a forex dealing system, was launched by Clearcorp on 7 August ______.', ['2003', '2005', '2007', '2009']),
 61: ('Where is the ‘Thousand Pillar’ Temple located?', ['Punjab', 'Kerala', 'Gujarat', 'Telangana']),
 62: ('Where is the tomb of Sher Shah Suri located?', ['Sikandra', 'Sasaram', 'Lahore', 'Aurangabad']),
 63: ('In a compound like water, the mass ratio of hydrogen to oxygen is always ______.', ['1:14', '1:8', '1:2', '8:1']),
 64: ('Dmitri Mendeleev was unable to assign the correct position to which element?', ['Helium', 'Hydrogen', 'Oxygen', 'Chlorine']),
 65: ('M.S. Subbulakshmi is the first ____ to be awarded the Bharat Ratna, in 1998.', ['musician', 'sportsperson', 'painter', 'author']),
 66: ('Which of the following idioms given in the alternatives has the given meaning?||To change or reverse something dramatically.',
      ['Turn the tide', 'Buck the tide', 'Swim with the tide', 'Tide one over']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Tick all the boxes.',
      ['To irritate everyone unnecessarily', 'Take all the belongings to a tour', 'Get all the grocery items', 'To satisfy or fulfil everything that is necessary or desired']),
 68: ('Choose the correctly spelt word from the given options.', ['Excesive', 'Exessive', 'Excessive', 'Exccessive']),
 69: ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling in the given sentence is already correct, choose the option ‘No replacement required’.||The <u>pernacious</u> effects of smoking often remain hidden until it’s too late.',
      ['pernicious', 'pernecious', 'pernicius', 'No replacement required']),
 70: ('Choose the word that is most opposite in meaning to ‘destruction’.', ['Preservation', 'Devastation', 'Ruin', 'Damage']),
 71: ('Choose the word that is the antonym of ‘immigration’.', ['Influx', 'Emigration', 'Entry', 'Arrival']),
 72: ('Choose the correct word to complete the sentence.||The writer often used clever ____ to hint at deeper meanings.',
      ['allusions', 'illusions', 'elusions', 'delusions']),
 73: (OWS + '||A person who is well known for their bad deeds.', ['Indolent', 'Versatile', 'Eminent', 'Notorious']),
 74: (OWS + '||A mental condition where a person feels an uncontrollable urge to steal.', ['Pyromania', 'Kleptomania', 'Bibliomania', 'Anglomania']),
 75: (PV + '||Had they submitted the final report by the time the director arrived?',
      ['Was the final report submitted by them by the time the director arrived?', 'Had the final report been submitted by them by the time the director arrived?',
       'Had the final report submitted by them by the time the director arrived?', 'Has the final report been submitted by them by the time the director arrived?']),
 76: (PV + '||How does the detective identify the culprit so easily?',
      ['How is the culprit identified by the detective so easily?', 'How does the culprit identified by the detective so easily?',
       'How do the culprit identified by the detective so easily?', 'How will the culprit identified by the detective so easily?']),
 77: (AV + '||The heritage manuscripts are preserved by the National Archives for future generations.',
      ['The National Archives preserves the heritage manuscripts for future generations.', 'The National Archives has preserved the heritage manuscripts for future generations.',
       'The National Archives preserved the heritage manuscripts for future generations.', 'The National Archives is preserving the heritage manuscripts for future generations.']),
 78: (AV + '||Why weren’t the authorities intimated about the theft?',
      ['Why didn’t they intimate the authorities about the theft?', 'Why haven’t they intimated the authorities about the theft?',
       'Why don’t they intimate the authorities about the theft?', 'Why hasn’t anyone intimated the authorities about the theft?']),
 79: (PREP + '||You will find the mosque __________ the right walking straight along this road.', ['on', 'in', 'at', 'by']),
 80: ('A part of the following sentence is underlined. Choose the option which can replace the underlined part to improve the sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.||The committee concluded that the measures suggested were <u>conducive in bring stability in</u> the financial system.',
      ['conducive of bringing stability in', 'conducive for bringing stability into', 'conducive to bringing stability to', 'No improvement required']),
 81: (PREP + '||We discussed the reaction of the farmers __________ the new policy at length.', ['for', 'about', 'in', 'to']),
 82: (PJ + '||S1. As I was yesterday taking the air with my friend Sir Roger, we were met by a fresh-coloured ruddy young man who rid by us full speed, with a couple of servants behind him.[BR]'
      'A. She is a very good lady, says my friend, but took so much care of her son’s health that she has made him good for nothing.[BR]'
      'B. He was let loose among the woods as soon as he was able to ride on horseback or to carry a gun upon his shoulder.[BR]'
      'C. She quickly found that reading was bad for his eyes and that writing made his head ache.[BR]'
      'D. Upon my inquiry who he was, Sir Roger told me that he was a young gentleman of a considerable estate who had been educated by a tender mother that lived not many miles from the place where we were.[BR]'
      'S2. To be brief, I found, by my friend’s account of him, that he had got a great stock of health, but nothing else; and that if it were a man’s business only to live, there would not be a more accomplished young fellow in the whole country.',
      ['ACBD', 'DACB', 'CBDA', 'DCAB']),
 83: (PJ + '||S1. While speaking he gradually held the watch nearer till it almost touched the child’s pale face, which plainly showed the struggle that was going on in his soul between covetousness and respect for hospitality.[BR]'
      'A. Meanwhile, the watch was slowly swaying and turning, sometimes brushing against his cheek.[BR]'
      'B. The face was light blue; the cases newly burnished.[BR]'
      'C. Finally, his right hand was gradually stretched toward it; the ends of his fingers touched it; then its whole weight was in his hand, the adjutant still keeping hold of the chain.[BR]'
      'D. His breast swelled with emotion; he seemed about to suffocate.[BR]'
      'S2. In the sunlight it seemed to be all on fire.',
      ['DABC', 'ADCB', 'DACB', 'BDAC']),
 84: (PJ + '||S1. The procession was coming from the church in a continuous stream, breaking up into groups at the square.[BR]'
      'A. They were: Giovanni Curo, Ummalido, Mattao, Vincenzo Guanno, Rocco di Ceuzo, Benedette Gallante, Biagio di Clisci and Giovanni Senzapaura.[BR]'
      'B. They presented a powerful group, as they stood there, ears pierced by dangling gold earrings and eyes bright with the gleam of religious fanaticism.[BR]'
      'C. Before the altar, from which Pantaleone had been so recently dethroned, stood eight men, chosen to the rare privilege of raising the statue of St. Gonselvo.[BR]'
      'D. Speechless they stood, conscious of their important duty, and somewhat agitated.[BR]'
      'S2. Now and then they would feel their biceps and pulse as if to try their strength, and sometimes a faint smile would flit over their faces.',
      ['CBDA', 'DACB', 'ACBD', 'CADB']),
 85: ('The following sentence is divided into four parts which are given in the alternatives A, B, C and D. Select the alternative which contains the part of the sentence that has an error.||He figured that to find a decent drum he had to go to a large flea market that is in a major city and usually gives place on weekends.',
      ['He figured that to find a decent', 'drum he had to go to a large flea', 'market that is in a major city and', 'usually gives place on weekends.']),
 86: ('Identify the voice of the sentence.[BR]“The narrative unfolds as characters seek to discover who committed the crime.”',
      ['Causative voice', 'Reflexive voice', 'Active voice', 'Passive voice']),
 87: ('What does the word ‘proletarian’ most nearly mean as used in the passage?',
      ['Related to science and technology', 'Focused on romantic relationships', 'Involving working-class life and social issues', 'Concentrating on futuristic imagination']),
 88: ('The word ‘speculative’ in the phrase ‘speculative contexts’ most nearly means ________.',
      ['based on facts and reality', 'involving careful financial investments', 'detailed and comprehensive research', 'imaginary or theoretical, not yet proven']),
 89: ('In the sentence “Both genres intrigue readers but from different narrative perspectives.”, what part of speech is ‘intrigue’?',
      ['Noun', 'Verb', 'Adjective', 'Pronoun']),
 90: ('According to the passage, how do mystery and thriller novels mainly differ?',
      ['Mysteries look back at a crime already committed; thrillers look forward to preventing a future crime.', 'Mysteries focus on romance; thrillers focus on technology.',
       'Both genres are concerned with romance and happy endings.', 'Thrillers always feature aliens and futuristic settings; mysteries do not.']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS', 3: 'Simplification — BODMAS', 4: 'Mixture & Alligation — Replacement',
 5: 'Profit & Loss — Profit Percentage', 6: 'Ratio & Proportion — Compound Ratio', 7: 'Percentage — Percentage Error',
 8: 'Partnership — Ratio of Time Periods', 9: 'Mensuration — Square and Rectangle', 10: 'Square Roots — Number and its Root',
 11: 'Percentage — Income, Expenditure and Savings', 12: 'Fractions — Comparison', 13: 'Simplification — Decimals',
 14: 'Number System — Consecutive Odd Numbers', 15: 'Number System — Number and its Square', 16: 'Divisibility — Rule of 4',
 17: 'Divisibility — Rules of 3 and 4', 18: 'Average — First N Even Numbers', 19: 'Average — Overlapping Observation',
 20: 'Average — Odd Numbers in a Range',
 21: 'Number Series — Wrong Term', 22: 'Letter Series — Repeating Block', 23: 'Letter Analogy — Opposite Letters', 24: 'Letter Series — Letter Pairs',
 25: 'Letter Analogy — Letter Shifts', 26: 'Letter Cluster Sets — Same Rule', 27: 'Calendar — Day of a Date', 28: 'Calendar — Identical Years',
 29: 'Calendar — Day of a Birthday', 30: 'Seating Arrangement — Linear', 31: 'Seating Arrangement — Linear', 32: 'Seating Arrangement — Linear',
 33: 'Mixed Analogy — Letter-Number Clusters', 34: 'Mixed Analogy — Letter-Number Clusters', 35: 'Number Analogy', 36: 'Number Analogy',
 37: 'Coding-Decoding — Letter Positions', 38: 'Coding-Decoding — Letter Shifts', 39: 'Letter-Number Series — Wrong Term',
 40: 'Letter-Number Series — Wrong Term',
 41: 'Chemistry — Neutralisation', 42: 'Economics — Rural Employment Schemes', 43: 'Biology — Endocrine Glands', 44: 'Ancient History — Chalukyas',
 45: 'Art & Culture — Folk Dances', 46: 'Art & Culture — Fairs and Festivals', 47: 'Modern History — Battle of Plassey', 48: 'Chemistry — Fuels',
 49: 'Physics — Space Science', 50: 'Current Affairs — Elections 2024', 51: 'Current Affairs — Science & Technology',
 52: 'Physics — Heat and Ignition Temperature', 53: 'Economics — Sectors of the Economy', 54: 'Sports — Football',
 55: 'Geography — Soil Erosion', 56: 'Economics — Industrial Policy', 57: 'Books & Authors', 58: 'Books & Authors', 59: 'Sports — Terms',
 60: 'Economics — Forex Market', 61: 'Art & Culture — Temples', 62: 'Medieval History — Sur Dynasty Monuments',
 63: 'Chemistry — Law of Constant Proportions', 64: 'Chemistry — Periodic Table', 65: 'Awards — Bharat Ratna',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Correct Word', 69: 'Spelling — Replacement', 70: 'Antonyms', 71: 'Antonyms',
 72: 'Fill in the Blanks — Confusable Words', 73: 'One Word Substitution', 74: 'One Word Substitution', 75: 'Active & Passive Voice',
 76: 'Active & Passive Voice', 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Fill in the Blanks — Prepositions',
 80: 'Sentence Improvement — Prepositions', 81: 'Fill in the Blanks — Prepositions', 82: 'Para Jumbles', 83: 'Para Jumbles', 84: 'Para Jumbles',
 85: 'Spot the Error — Phrasal Usage',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.simplification', 4: 'quant.mixture-alligation', 5: 'quant.profit-loss',
 6: 'quant.ratio-proportion', 7: 'quant.percentage', 8: 'quant.partnership', 9: 'quant.mensuration', 10: 'quant.square-cube-root',
 11: 'quant.percentage', 12: 'quant.decimal-fraction', 13: 'quant.decimal-fraction', 14: 'quant.number-system', 15: 'quant.number-system',
 16: 'quant.divisibility', 17: 'quant.divisibility', 18: 'quant.average', 19: 'quant.average', 20: 'quant.average',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.analogy-letter', 24: 'reason.series', 25: 'reason.analogy-letter', 26: 'reason.analogy-letter',
 27: 'reason.calendar-clock', 28: 'reason.calendar-clock', 29: 'reason.calendar-clock', 30: 'reason.seating-arrangement',
 31: 'reason.seating-arrangement', 32: 'reason.seating-arrangement', 33: 'reason.analogy-mixed', 34: 'reason.analogy-mixed',
 35: 'reason.analogy-number', 36: 'reason.analogy-number', 37: 'reason.coding-decoding', 38: 'reason.coding-decoding', 39: 'reason.series',
 40: 'reason.series',
 41: 'ga.chemistry', 42: 'ga.economics', 43: 'ga.biology', 44: 'ga.history-ancient', 45: 'ga.art-culture', 46: 'ga.art-culture',
 47: 'ga.history-modern', 48: 'ga.chemistry', 49: 'ga.physics', 50: 'ga.current-affairs', 51: 'ga.current-affairs', 52: 'ga.physics',
 53: 'ga.economics', 54: 'ga.static-sports', 55: 'ga.geography-india', 56: 'ga.economics', 57: 'ga.static-books-authors',
 58: 'ga.static-books-authors', 59: 'ga.static-sports', 60: 'ga.economics', 61: 'ga.art-culture', 62: 'ga.history-medieval',
 63: 'ga.chemistry', 64: 'ga.chemistry', 65: 'ga.static-awards',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.antonyms', 71: 'eng.antonyms',
 72: 'eng.fill-blanks', 73: 'eng.one-word', 74: 'eng.one-word', 75: 'eng.active-passive', 76: 'eng.active-passive', 77: 'eng.active-passive',
 78: 'eng.active-passive', 79: 'eng.fill-blanks', 80: 'eng.sentence-improvement', 81: 'eng.fill-blanks', 82: 'eng.para-jumbles',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.error-spotting',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q5: option A “66.73%” → “66.74%” (9510 ÷ 14250 = 66.737%, which rounds to 66.74%; key A kept); Rs → ₹',
    'Q12: fractions restored from the GitHub data (the PDF text layer prints them as plain digits, e.g. “84108”)',
    'Q45: option D “Himachal Pradesh” → “Kerala” — some state-wise lists also place a Jhanjhar dance in Himachal Pradesh, so the original had two defensible answers (key A Jharkhand kept)',
    'Q48: option C “Liquefied petroleum gas” → “Argon gas” — LPG (auto-LPG) is also a vehicle fuel, so the original had two right answers (key A CNG kept)',
    'Q50: stem reworded to ask for the women’s share of all candidates (797 of 8,337 ≈ 9.6%, about 10%); the original “total number … increased to 10%” mixed a number with a percentage (key A kept)',
    'Q54: missing closing quote added; Q65: option “musicians” → “musician” and stem “first ____ with the Bharat Ratna” → “first ____ to be awarded the Bharat Ratna” (key A kept)',
    'Q84: GitHub stem cut after “S1. The” — completed from the Testbook PDF; stray “?” before the name “Ummalido” removed',
    'Q82: “writing made his headache” → “writing made his head ache” (the original sentence); Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
    'Q27: 27 May 2024 was really a Monday; the question is a supposition, so it is solved from the given Sunday (key B kept)',
    'Small grammar tidy-ups in Q4, Q16, Q17, Q18, Q19, Q29, Q43, Q47, Q53, Q55, Q59, Q60, Q66, Q85, Q89; bare-expression stems Q1–3 and Q13 given “Find the value of the following expression.”',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
DIFF = dict(easy=[1, 2, 3, 6, 9, 13, 14, 15, 16, 17, 20, 21, 22, 30, 35, 37, 41, 46, 47, 49, 53, 55, 62, 66, 68, 70, 71, 73, 74, 79, 86, 87, 90],
            hard=[5, 7, 11, 19, 24, 26, 40, 42, 45, 50, 51, 54, 56, 58, 60, 83, 84])
