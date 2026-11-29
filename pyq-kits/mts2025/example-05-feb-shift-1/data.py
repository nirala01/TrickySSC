META = dict(prefix='ssc-mts-2025-05-feb-shift-1', paper='SSC MTS 2025 Feb 05 Shift 1 (held on 05 Feb 2026)',
            date='05/02/2026', shift=1, dd='05', mon='Feb', year=2025, src='05-feb-s1')

# no figure questions in this shift
FIG = {}
FIGSRC = {}

EXPR = 'Find the value of the following expression.||'
SER = 'A series is given with one term missing. Select the correct alternative from the given ones that will complete the series.'
NOTE = ('(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into its constituent digits. '
        'E.g. 13 – Operations on 13 such as adding/subtracting/multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 '
        'and then performing mathematical operations on 1 and 3 is not allowed)')
LNC = ('Select the option that is related to the first letter-number cluster in the same way as the fourth letter-number cluster is '
       'related to the third letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.')
DICT = 'Arrange the given words in the sequence in which they occur in the dictionary.'
PREP = 'Select the correct alternative to fill in the blank with the correct preposition in the following sentence.'
OWS = 'Choose the most suitable one-word substitution for the following.'
SPELL = ('Select the option with the correct spelling that can replace the underlined word in the given sentence. If the spelling '
         'in the given sentence is already correct, choose the option ‘No replacement required’.')
ERR = ('In the given question, a sentence is divided into four parts and given in the alternatives (A), (B), (C) and (D). There is '
       'an error in one part. Choose the alternative containing that part of the sentence that has the error.')
SI = ('A part of the following sentence is underlined. Choose the option which can replace the underlined part to improve the '
      'sentence. In case Options A, B and C are not found suitable, choose Option D ‘No improvement required’.')
STMT = 'Which of the following statements is correct regarding '

PASSAGE = (86, 90)
PASSAGE_TEXT = ("Mary Wollstonecraft was a prolific feminist critic and philosopher who achieved prominence with the publication of "
                "A Vindication of the Rights of Women in 1792. When Wollstonecraft died in childbirth, Godwin wrote a memoir that discusses "
                "her love affairs with Henry Fuseli and Gilbert Imlay, which made Wollstonecraft’s private life public and brought disgrace "
                "to her.[BR]Wollstonecraft’s work critiques the position of women in a patriarchal set-up, which is highly misogynistic in "
                "nature. Her writings serve as an example of a proto-feminist approach, which tends to discuss how women accept their "
                "subjugation and accept slavery as a duty. Wollstonecraft stressed the importance of education for women. In A Vindication "
                "of the Rights of Women, Wollstonecraft rejects the conventional approach, which categorised women as naturally weak and "
                "inferior to men. She sees education as the only means to enable women to participate in society and believes that the lack "
                "of education keeps women in a secondary position. Her idea, that women play a crucial role in shaping a society through "
                "their participation in bringing up children, was downrightly rejected by the Marxist-feminist thinkers.")

Q3_D = '130'                   # missing in the GitHub data; from the Testbook PDF

T = {
 1: (EXPR + '\\( 76 \\times 2 - (33 + 15) + 58 - 49 + 27 = ? \\)', ['140', '142', '144', '146']),
 2: (EXPR + '\\( 91 - 33 + 42 \\div 6 + (18 \\text{ of } 3) - 29 + 22 = ? \\)', ['125', '127', '112', '131']),
 3: (EXPR + '\\( 83 + 46 \\div 2 - (12 \\text{ of } 3) + 21 - 18 + 32 = ? \\)', ['105', '126', '128', Q3_D]),
 4: ('P and Q started a business by investing a total of ₹9,600. P invested ₹1,600 less than Q, and P invested for m months less than Q. The total profit earned at the end of the year is ₹9,600 and P’s profit share is ₹2,400. Find the value of m.',
     ['4.5 months', '6.4 months', '2.6 months', '5.4 months']),
 5: ('A solution of milk and water contains 60% milk. How many litres of pure milk must be added to 40 litres of this solution to make the milk content 75%?',
     ['24 L', '20 L', '12 L', '10 L']),
 6: ('A solid metallic hemisphere of radius 7 cm is melted and recast into a cone of base radius 7 cm. Find the height of the cone.',
     ['15 cm', '18 cm', '10 cm', '14 cm']),
 7: ('A hollow spherical shell has an external diameter of 36 cm and an internal diameter of 28 cm. It is melted and recast into spherical balls, each of radius 2 cm. Find the total number of balls formed and the total surface area of all the balls formed.',
     ['314, \\( 6670\\pi \\) cm²', '386, \\( 6176\\pi \\) cm²', '309, \\( 6512\\pi \\) cm²', '378, \\( 6456\\pi \\) cm²']),
 8: ('A square and a rectangle have equal perimeters. If the rectangle is 54 cm by 20 cm, find the area of the square.',
     ['769 cm²', '1069 cm²', '1369 cm²', '1669 cm²']),
 9: ('A rectangular sheet measures 40 cm in length and 25 cm in width. A right-angled triangle with base 12 cm and height 8 cm is cut off from one corner of the rectangle. Find the area of the remaining sheet.',
     ['952 cm²', '812 cm²', '908 cm²', '756 cm²']),
 10: ('A triangle has an area of 240 cm². If the base is increased by 20% and the corresponding height is decreased by 10%, find the percentage change in the area.',
      ['−4%', '2%', '4%', '8%']),
 11: ('The area of an equilateral triangle is \\( 81\\sqrt{3} \\) cm². Find its side and altitude.',
      ['Side = 8 cm, Altitude = \\( \\sqrt{3} \\) cm', 'Side = 18 cm, Altitude = \\( 9\\sqrt{3} \\) cm',
       'Side = 9 cm, Altitude = \\( 9\\sqrt{3} \\) cm', 'Side = 18 cm, Altitude = \\( \\sqrt{3} \\) cm']),
 12: ('A 180 m long train crosses a platform in 36 seconds and a signal pole in 12 seconds. Find the length of the platform.',
      ['300 m', '320 m', '360 m', '400 m']),
 13: ('A man walks from his home to a park at 4 km/h and returns along the same route at 6 km/h. If the total time taken for the entire trip is 1 hour, find the distance between his home and the park.',
      ['2.4 km', '2.8 km', '2.0 km', '3.0 km']),
 14: ('Two cyclists start towards each other from towns A and B, which are 150 km apart. Cyclist A leaves A at 6:00 a.m. with a speed of 20 km/h. Cyclist B leaves B at 7:00 a.m. and they meet at 9:00 a.m. Find the speed of cyclist B (in km/h), rounded to two decimals.',
      ['40.00 km/h', '55.00 km/h', '50.00 km/h', '45.00 km/h']),
 15: (EXPR + '\\( 10\\dfrac{2}{3} + 3\\dfrac{1}{6} - 5\\dfrac{5}{6} - 2\\dfrac{1}{3} = ? \\)',
      ['6', '\\( 5\\dfrac{2}{3} \\)', '8', '\\( 5\\dfrac{1}{3} \\)']),
 16: (EXPR + '\\( \\dfrac{1}{15} + \\dfrac{1}{35} + \\dfrac{1}{63} + \\ldots + \\dfrac{1}{195} = ? \\)',
      ['\\( \\dfrac{3}{15} \\)', '\\( \\dfrac{2}{15} \\)', '\\( \\dfrac{4}{15} \\)', '\\( \\dfrac{6}{15} \\)']),
 17: (EXPR + '\\( 4 \\times 0.5 + 3.5 \\times 0.2 + 5 \\times 0.3 = ? \\)', ['4.4', '4.1', '4.2', '4.3']),
 18: (EXPR + '\\( \\dfrac{(0.5)^4 - (0.4)^4}{(0.5)^2 + (0.4)^2} = ? \\)', ['0.10', '0.12', '0.11', '0.09']),
 19: ('The product of two consecutive odd numbers is 143. Which of the following is the larger of the two numbers?', ['9', '11', '13', '15']),
 20: ('The product of two consecutive odd numbers is 255. Which of the following is the larger of the two numbers?', ['17', '13', '15', '11']),
 21: (SER + '||−297, −294, −291, −288, −285, −282, ?, −276', ['−279', '−278', '−280', '−283']),
 22: (SER + '||−69, −142, ?, −580, −1164, −2332, −4668, −9340', ['−291', '−290', '−288', '−285']),
 23: (SER + '||−33, ?, −202, −405, −1216, −2433, −7300', ['−70', '−64', '−69', '−67']),
 24: (SER + '||Z, ?, J, O, T, Y, D, I', ['E', 'C', 'G', 'F']),
 25: (SER + '||Q, S, V, X, ?, C, F, H', ['B', 'D', 'A', 'Y']),
 26: ('If the 1st of a month is Wednesday, then what will be the day on the 29th of that month?', ['Monday', 'Thursday', 'Wednesday', 'Tuesday']),
 27: ('In the year 1925, which of the following months had 5 Thursdays?', ['May', 'January', 'February', 'March']),
 28: ('Which of the following pairs of years have identical calendars?', ['1911 and 1924', '1906 and 1912', '1914 and 1925', '1911 and 1929']),
 29: ('5 boys A, B, C, D and E are sitting in a row facing north (not necessarily in the same order). No one is to the left of D. Only 3 boys are to the right of B. A is to the immediate left of E and to the immediate right of C.||Who is to the immediate right of B?',
      ['C', 'A', 'E', 'D']),
 30: ('7 boys P, Q, R, S, T, U and V are sitting around a circular table facing towards the centre (not necessarily in the same order). V is second to the right of R. U is to the immediate left of R. P is third to the right of T. S and T are the immediate neighbours of Q.||Who is sitting third to the right of V?',
      ['Q', 'U', 'R', 'T']),
 31: ('7 women A, B, C, D, E, F and G are sitting around a circular table facing towards the centre (not necessarily in the same order). F is second to the right of C. A is third to the left of C. G is third to the left of F. D is not next to F. B is not next to A.||Counting towards the left of A, how many women are sitting between A and E?',
      ['1', '2', '3', '0']),
 32: (LNC + '[BR]' + NOTE + '||\\( \\text{AD120} : ? :: \\text{TQ200} : \\text{US320} :: \\text{KP150} : \\text{LR270} \\)',
      ['FC240', 'FB180', 'BE250', 'BF240']),
 33: (LNC + '[BR]' + NOTE + '||\\( \\text{WSR280} : ? :: \\text{ACZ120} : \\text{ZAW480} :: \\text{YXV310} : \\text{XVS670} \\)',
      ['VQP660', 'OQP680', 'VOQ640', 'VQO640']),
 34: (DICT + '||1. Dairy[BR]2. Daily[BR]3. Dainty[BR]4. Daisy[BR]5. Dais', ['23145', '13245', '23154', '13254']),
 35: (DICT + '||1. Forest[BR]2. Foreign[BR]3. Forego[BR]4. Forever[BR]5. Foretaste', ['32154', '23145', '32145', '23154']),
 36: ('Select the option that is related to the fifth number in the same way as the second number is related to the first number and the fourth number is related to the third number.[BR]' + NOTE + '||\\( 1740 : 1782 :: 7992 : 8034 :: 9866 : ? \\)',
      ['9906', '9908', '9904', '9910']),
 37: ('Select the option that is related to the first number in the same way as the fourth number is related to the third number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 469 : ? :: 667 : 2673 :: 958 : 3837 \\)',
      ['1881', '1888', '1886', '1872']),
 38: ('In a certain code language, ‘SAD’ is coded as ‘27’ and ‘RAID’ is coded as ‘35’. How will ‘TABLE’ be coded in that code language?', ['43', '40', '39', '38']),
 39: ('In a certain code language, ‘MASTER’ is coded as ‘85’ and ‘CARE’ is coded as ‘80’. How will ‘SCHOOL’ be coded in that code language?', ['85', '90', '89', '92']),
 40: ('In a certain code language, ‘academic marks important’ is coded as ‘pd rs ln’, ‘marks shows rank’ is coded as ‘rs tn pq’, and ‘rank generate merit’ is coded as ‘tn lq zx’. How will ‘marks rank’ be coded in that code language?',
      ['rs tn', 'rs zx', 'tn pd', 'pq pd']),
 41: ('Which was the only nationalised bank in India before 1969?', ['SBI', 'Bank of Baroda', 'Central Bank of India', 'Allahabad Bank']),
 42: (STMT + 'the Second Five Year Plan of India?||I. The targeted growth rate was 8.6 per cent.[BR]II. Rapid industrialisation was the objective of this plan.',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 43: ('In India, which of the following statements is correct regarding the Industrial Policy Resolution 1956?||I. It classified industries into three categories.[BR]II. The first category comprised industries that were exclusively reserved for private players.',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 44: ('The average height of the troposphere is ____.', ['13 km', '50 km', '85 km', '90 km']),
 45: ('In the context of the crust, the main mineral constituents of the continental mass are _______.',
      ['silica and alumina', 'nickel and ferrous', 'silica and magnesium', 'nickel and bauxite']),
 46: ('Who became the ruler of the Maurya Empire after Chandragupta Maurya around 297 BC?', ['Ashoka', 'Bindusara', 'Dhanananda', 'Bimbisara']),
 47: ('Which of the following uses a parasitic mode of nutrition?||I. Cuscuta[BR]II. Ticks', ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 48: ('The term ‘Chalcolithic’ literally means _______.', ['Bronze and Stone Age', 'Copper and Stone Age', 'Bronze and Iron Age', 'Silver and Bronze Age']),
 49: ('The traditional folk dance ‘Kunbi’ belongs to which of the following regions?', ['Goa', 'Assam', 'Mizoram', 'Gujarat']),
 50: ('‘Rathawa’ dance, associated with the Rathwa tribe, is a traditional folk dance of which Indian state?', ['Rajasthan', 'Odisha', 'Gujarat', 'Mizoram']),
 51: ('Some plants like the pea plant climb up other plants or fences by means of ______.', ['Thorns', 'Root hair', 'Tendrils', 'Cell sap']),
 52: ('The Kumbh Mela at Prayagraj is held once every how many years?', ['2 years', '5 years', '10 years', '12 years']),
 53: ('Which of the following pairs of festival and the religion it is associated with is correct?',
      ['Mahavir Jayanti – Buddhism', 'Guru Nanak Jayanti – Christianity', 'Buddha Jayanti – Jainism', 'Barah Wafat – Islam']),
 54: ('What is the frictional force exerted by fluids known as?', ['Lift', 'Drag', 'Pressure', 'Load']),
 55: ('What is the minimum temperature at which a solid melts to become a liquid at atmospheric pressure known as?',
      ['Boiling point', 'Melting point', 'Absolute point', 'Vaporisation point']),
 56: ('Which of the following is NOT an example of transfer payments given by the government to the households?',
      ['Pensions', 'Salaries of government employees', 'Scholarships', 'Prizes']),
 57: ('In the context of the Balance of Payments, which of the following is NOT included in the capital account?',
      ['Foreign institutional investment', 'Foreign direct investment', 'External borrowings', 'Remittances']),
 58: ('Who is the author of the book ‘Ladies’ Tailor’?', ['Priya Hajela', 'Bapsi Sidhwa', 'Amrita Pritam', 'Khushwant Singh']),
 59: ('Which of the following Indian states accounted for the highest share of total foreign direct investment equity inflows in 2024-25?',
      ['Bihar', 'Maharashtra', 'Kerala', 'Madhya Pradesh']),
 60: ('The SARFAESI Act in India is related to which of the following sectors?', ['Financial sector', 'Health sector', 'Tourism sector', 'Telecom sector']),
 61: ('Who is the author of the book ‘Anandamath’, which is based on the Sanyasi Revolt?',
      ['Jawaharlal Nehru', 'Bankim Chandra Chattopadhyay', 'Mahatma Gandhi', 'Ishwar Chandra Vidyasagar']),
 62: ('Which of the following monuments is located in Delhi?', ['Humayun’s Tomb', 'Charminar', 'Victoria Memorial', 'Gateway of India']),
 63: ('The architectural pattern of the Panch Mahal in Fatehpur Sikri is based on which of the following?',
      ['Jain temple', 'Buddhist vihara', 'Rajput fortress', 'Persian mosque']),
 64: ('Which of the following groups of musical instruments are known as membranophones?', ['Ghan Vadya', 'Tat Vadya', 'Avanaddha Vadya', 'Sushir Vadya']),
 65: ('Who is the composer of the treatise on music ‘Brihaddeshi’?', ['Matanga', 'Sharangadeva', 'Haripala', 'Ramamatya']),
 66: ('From the given alternatives, choose the correct meaning of the idiom.||What goes around comes around.',
      ['People’s actions have consequences that will eventually return to them', 'People’s pets will eventually return home if they go out',
       'If you throw a stone up, it will fall down', 'A drunkard will eventually return home']),
 67: ('From the alternatives given below, select the correct meaning of the idiom.||Cast the first stone.',
      ['To be the first to criticise someone or something', 'To be the first to give a comment on an Instagram post',
       'To be the first to invent something', 'To be the first to invite someone']),
 68: (SPELL + '||The film’s <u>gratuitous</u> violence was criticised for being unnecessary and excessive.',
      ['gratitous', 'gratutous', 'gratuitus', 'No replacement required']),
 69: (SPELL + '||His comments were not <u>garmane</u> to the topic at hand and distracted from the main issue.',
      ['germiane', 'germane', 'garmian', 'No replacement required']),
 70: ('Choose the word that is the closest synonym of the word ‘aroma’.', ['Noise', 'Fragrance', 'Delight', 'Insight']),
 71: ('Choose the word that is the most appropriate synonym of the word ‘brisk’.', ['Slow', 'Weak', 'Quick', 'Lazy']),
 72: ('Choose the word that is most opposite in meaning to ‘active’.', ['Energetic', 'Agile', 'Lively', 'Passive']),
 73: ('Choose the word that is most opposite in meaning to ‘borrow’.', ['Entrust', 'Usurp', 'Appropriate', 'Lend']),
 74: (OWS + '||A government ruled by nobles.', ['Autocracy', 'Aristocracy', 'Democracy', 'Oligarchy']),
 75: (OWS + '||A government ruled by a king or queen.', ['Autocracy', 'Democracy', 'Monarchy', 'Dictatorship']),
 76: (PREP + '||Robin is the only heir ________ his father’s property.', ['of', 'to', 'for', 'in']),
 77: (PREP + '||Robin Hood was popular ________ poor people.', ['about', 'among', 'in', 'by']),
 78: (ERR + '||It was very stupid about the boy to have spent five thousand rupees on that dictionary.',
      ['It was very', 'stupid about the boy to', 'have spent five thousand', 'rupees on that dictionary.']),
 79: (ERR + '||The Golden Temple was crowded by millions of devotees from all around the world on the day of Baisakhi.',
      ['The Golden Temple was', 'crowded by millions of devotees', 'from all around the world', 'on the day of Baisakhi.']),
 80: (PREP + '||The young man resorted to frequent outings in pursuit _______ happiness.', ['for', 'of', 'by', 'after']),
 81: (PREP + '||The tourists fell victims ________ some antisocial elements.', ['for', 'into', 'to', 'of']),
 82: (SI + '||The economic reforms introduced last year are <u>aimed at bringing up</u> the overall productivity of the nation.',
      ['aimed in bringing forward', 'aimed at bringing about', 'aimed for bringing about', 'No improvement required']),
 83: (SI + '||The members of the club have been waiting eagerly <u>for the chief guest to arrive since two hours</u>.',
      ['to the chief guest’s arrival since two hours', 'for the chief guest to arrive for two hours', 'for the chief guest’s arrival from two hours', 'No improvement required']),
 84: (SI + '||Regular exercise <u>will have the effect of increasing your energy levels</u> and help you feel more refreshed throughout the day.',
      ['will increase your energy levels', 'will have the affect of increasing your energy levels', 'will affect the increase of your energy levels', 'No improvement required']),
 85: (SI + '||It was <u>a once-in-the-lifetime opportunity</u> that many would consider invaluable, but very few got the chance to experience.',
      ['the once-in-a-lifetime', 'an once-in-a-lifetime', 'a once-in-a-lifetime', 'No improvement required']),
 86: ('Why is Mary Wollstonecraft regarded as a foundational figure in feminist theory?',
      ['She wrote extensively about women’s rights and directly challenged the notion that women were naturally weak and inferior',
       'She focused only on her own experiences, without addressing the larger social issues affecting women and their treatment as mere property',
       'She argued that women should stay within domestic roles and avoid intellectual pursuits',
       'She believed women did not need education and supported traditional gender expectations']),
 87: ('What central argument does Wollstonecraft make in A Vindication of the Rights of Woman?',
      ['Women ought to recognise their inferior position as a natural obligation and therefore should not dispute the current social order.',
       'Women’s education is a necessity for their active and equal participation in society, thus overthrowing the male-dominated social structure.',
       'Women are by nature fit for the house and should not engage in the intellect, as the quest for knowledge would disturb the social order.',
       'The advancement of society is dependent on the confinement of women to domestic roles and the maintenance of the male-dominated structure.']),
 88: ('Why did Wollstonecraft face public criticism after her death?',
      ['Her writings were viewed as too radical and were seen as a challenge to established religious beliefs.',
       'She openly rejected motherhood and family life in her published works.',
       'Details of her personal life, including her love affairs, became public.',
       'She advocated Marxist-feminist ideas, which were not widely accepted during her era.']),
 89: ('In what ways did Wollstonecraft’s feminist approach stand in contrast to that of Marxist-feminist thinkers?',
      ['She limited her examination to economic equality, neglecting the cultural and social side of gender discrimination',
       'She maintained that class struggle was a more important factor than gender equity in the pursuit of social justice',
       'She regarded patriarchy as an illusion and considered women to be instinctively suited for the home',
       'She highlighted the importance of motherhood in society’s development, which wasn’t considered by Marxist feminists']),
 90: ('Which idea best reflects Wollstonecraft’s critique of patriarchy?',
      ['Women’s subordination is seen as a moral duty, but through education, they can be made to understand and contest their position.',
       'Women are naturally inferior and should be limited to domestic responsibilities, which include taking care of their family',
       'Gender inequality is so entrenched that it cannot be addressed through social reform; that’s why people should accept the patriarchal setup without any protest',
       'Intellectual pursuits for women only result in family discord, which is why they should not break free from their pre-defined roles']),
}

CONCEPT = {
 1: 'Simplification — BODMAS', 2: 'Simplification — BODMAS (of)', 3: 'Simplification — BODMAS (of)', 4: 'Partnership — Unequal Time',
 5: 'Mixture & Alligation — Adding Pure Component', 6: 'Mensuration — Recasting Solids', 7: 'Mensuration — Recasting Solids',
 8: 'Mensuration — Square and Rectangle', 9: 'Mensuration — Area of Remaining Sheet', 10: 'Mensuration — Percentage Change in Area',
 11: 'Mensuration — Equilateral Triangle', 12: 'Time, Speed & Distance — Trains and Platforms', 13: 'Time, Speed & Distance — Average Speed',
 14: 'Time, Speed & Distance — Meeting Point', 15: 'Simplification — Mixed Fractions', 16: 'Simplification — Telescoping Series',
 17: 'Simplification — Decimals', 18: 'Simplification — Algebraic Identity', 19: 'Number System — Consecutive Odd Numbers',
 20: 'Number System — Consecutive Odd Numbers',
 21: 'Number Series', 22: 'Number Series', 23: 'Number Series', 24: 'Letter Series', 25: 'Letter Series', 26: 'Calendar — Dates',
 27: 'Calendar — Days in a Month', 28: 'Calendar — Identical Years', 29: 'Seating Arrangement — Linear', 30: 'Seating Arrangement — Circular',
 31: 'Seating Arrangement — Circular', 32: 'Mixed Analogy — Letter-Number Clusters', 33: 'Mixed Analogy — Letter-Number Clusters',
 34: 'Dictionary Order', 35: 'Dictionary Order', 36: 'Number Analogy', 37: 'Number Analogy', 38: 'Coding-Decoding — Letter Values',
 39: 'Coding-Decoding — Letter Values', 40: 'Coding-Decoding — Word Codes',
 41: 'Economics — Banking', 42: 'Economics — Five Year Plans', 43: 'Economics — Industrial Policy', 44: 'Geography — Atmosphere',
 45: 'Geography — Interior of the Earth', 46: 'Ancient History — Mauryan Empire', 47: 'Biology — Modes of Nutrition',
 48: 'Ancient History — Chalcolithic Age', 49: 'Art & Culture — Folk Dances', 50: 'Art & Culture — Folk Dances', 51: 'Biology — Plant Movements',
 52: 'Art & Culture — Fairs and Festivals', 53: 'Art & Culture — Fairs and Festivals', 54: 'Physics — Friction', 55: 'Physics — States of Matter',
 56: 'Economics — National Income', 57: 'Economics — Balance of Payments', 58: 'Books & Authors', 59: 'Current Affairs — Economy',
 60: 'Economics — Banking Laws', 61: 'Books & Authors', 62: 'Medieval History — Mughal Architecture', 63: 'Medieval History — Mughal Architecture',
 64: 'Art & Culture — Musical Instruments', 65: 'Art & Culture — Music Treatises',
 66: 'Idioms & Phrases', 67: 'Idioms & Phrases', 68: 'Spelling — Replacement', 69: 'Spelling — Replacement', 70: 'Synonyms', 71: 'Synonyms',
 72: 'Antonyms', 73: 'Antonyms', 74: 'One Word Substitution', 75: 'One Word Substitution', 76: 'Fill in the Blanks — Prepositions',
 77: 'Fill in the Blanks — Prepositions', 78: 'Spot the Error — Prepositions', 79: 'Spot the Error — Prepositions', 80: 'Fill in the Blanks — Prepositions',
 81: 'Fill in the Blanks — Prepositions', 82: 'Sentence Improvement — Phrasal Verbs', 83: 'Sentence Improvement — Since and For',
 84: 'Sentence Improvement — Conciseness', 85: 'Sentence Improvement — Articles',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.simplification', 2: 'quant.simplification', 3: 'quant.simplification', 4: 'quant.partnership', 5: 'quant.mixture-alligation',
 6: 'quant.mensuration', 7: 'quant.mensuration', 8: 'quant.mensuration', 9: 'quant.mensuration', 10: 'quant.mensuration', 11: 'quant.mensuration',
 12: 'quant.time-speed-distance', 13: 'quant.time-speed-distance', 14: 'quant.time-speed-distance', 15: 'quant.simplification',
 16: 'quant.simplification', 17: 'quant.decimal-fraction', 18: 'quant.algebraic-formula', 19: 'quant.number-system', 20: 'quant.number-system',
 21: 'reason.series', 22: 'reason.series', 23: 'reason.series', 24: 'reason.series', 25: 'reason.series', 26: 'reason.calendar-clock',
 27: 'reason.calendar-clock', 28: 'reason.calendar-clock', 29: 'reason.seating-arrangement', 30: 'reason.seating-arrangement',
 31: 'reason.seating-arrangement', 32: 'reason.analogy-mixed', 33: 'reason.analogy-mixed', 34: 'reason.word-formation', 35: 'reason.word-formation',
 36: 'reason.analogy-number', 37: 'reason.analogy-number', 38: 'reason.coding-decoding', 39: 'reason.coding-decoding', 40: 'reason.coding-decoding',
 41: 'ga.economics', 42: 'ga.economics', 43: 'ga.economics', 44: 'ga.geography-world', 45: 'ga.geography-world', 46: 'ga.history-ancient',
 47: 'ga.biology', 48: 'ga.history-ancient', 49: 'ga.art-culture', 50: 'ga.art-culture', 51: 'ga.biology', 52: 'ga.art-culture', 53: 'ga.art-culture',
 54: 'ga.physics', 55: 'ga.physics', 56: 'ga.economics', 57: 'ga.economics', 58: 'ga.static-books-authors', 59: 'ga.current-affairs',
 60: 'ga.economics', 61: 'ga.static-books-authors', 62: 'ga.history-medieval', 63: 'ga.history-medieval', 64: 'ga.art-culture', 65: 'ga.art-culture',
 66: 'eng.idioms-phrases', 67: 'eng.idioms-phrases', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.synonyms', 71: 'eng.synonyms',
 72: 'eng.antonyms', 73: 'eng.antonyms', 74: 'eng.one-word', 75: 'eng.one-word', 76: 'eng.fill-blanks', 77: 'eng.fill-blanks',
 78: 'eng.error-spotting', 79: 'eng.error-spotting', 80: 'eng.fill-blanks', 81: 'eng.fill-blanks', 82: 'eng.sentence-improvement',
 83: 'eng.sentence-improvement', 84: 'eng.sentence-improvement', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q3: the GitHub data has only three options — fourth option “130” taken from the Testbook PDF',
    'Q33: source stem was cut off — completed from the source’s worked solution and confirmed against the Testbook PDF (WSR280 : ? :: ACZ120 : ZAW480 :: YXV310 : XVS670; letters −1, −2, −3 and number +360 → VQO640, key D kept)',
    'Q4: stem reordered so the givens come before “Find the value of m” (same data, key B kept)',
    'Q34: word 3 “Daintly” (as printed in the paper) → “Dainty” (not a word; dictionary order unchanged, key C kept)',
    'Q40: “acodemic” → “academic” (typo; key A kept)',
    'Q56: option B “Interest of National debt” → “Salaries of government employees” — many standard texts also class interest on national debt as a transfer payment, so the original had two defensible answers; salaries are a clear factor payment (key B kept)',
    'Q50: missing opening quote fixed (‘Rathawa’)',
    'Q81: “antisocial factors” → “antisocial elements” (the intended word; key C kept)',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
# Judge each question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or
# three steps, or a fact from the standard books; hard = long working, a trap, or a fact few candidates know.
DIFF = dict(easy=[1, 2, 3, 8, 9, 15, 17, 19, 20, 26, 34, 35, 36, 40, 46, 51, 52, 54, 55, 61, 62, 66, 70, 72, 73, 75, 86],
            hard=[4, 7, 16, 27, 28, 33, 49, 50, 56, 57, 58, 63, 65, 89])
