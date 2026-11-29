META = dict(prefix='ssc-mts-2025-06-feb-shift-2', paper='SSC MTS 2025 Feb 06 Shift 2 (held on 06 Feb 2026)',
            date='06/02/2026', shift=2, dd='06', mon='Feb', year=2025, src='06-feb-s2')

# figure questions: 'stem' = stem picture only, 'both' = stem picture + 4 option pictures
FIG = {1: 'stem', 2: 'stem', 3: 'stem', 19: 'stem', 20: 'stem', 38: 'both', 39: 'both'}
# charts are our own clean redraws from the values in the Testbook PDF picture; the rest are black/white rasters
# of the PDF pictures (read through Claude in Chrome with pdf.js, thresholded at 185 so the watermark vanishes).
# Q39: the PDF prints the correct picture at B; it is placed at Figure 1 here so the official key letter (A) is right.
FIGSRC = {
    1: ('line', [('DY1', 180), ('DY2', 150), ('DY3', 135), ('DY4', 190), ('DY5', 65), ('DY6', 115)], 'Number of new users'),
    2: ('pie_pct', [('S1', 22), ('S2', 12), ('S3', 18), ('S4', 28), ('S5', 20)], 'Hotels (in per cent)'),
    3: ('pie_deg', [('H1', 54), ('H2', 144), ('H3', 36), ('H4', 72), ('H5', 54)], 'Nurses (in degrees)'),
    19: ('png', 'raw/q19_stem.png', None),
    20: ('png', 'raw/q20_stem.png', None),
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

PASSAGE = (86, 90)
PASSAGE_TEXT = ("A radical vision of mental health care needs to be centered on the ideals of dignity and disability justice. It needs "
                "to be based on the principles of equity, inclusion, and diversity, but it also needs to account for the complexities at "
                "issue. It means simply being there for the person, again and again, through various sufferings, whether it be "
                "relationship suffering, suffering related to the things they need, or suffering related to existential issues. In this "
                "vision, care as the task of addressing adverse life circumstances, relationship issues, or existential issues, while at "
                "the same time addressing needs related to security, relationship, daily accomplishment, or problem-solving, is a "
                "very complicated story.")

T = {
 1: (FB + 'The line chart given below shows the number of new users signing up on an app on 6 consecutive days DY1, DY2, DY3, DY4, DY5 and DY6.||What is the average number of new users on these 6 days?',
     ['139.17', '134.27', '143.31', '129.61']),
 2: (FB + 'The pie chart given below shows the number of hotels in 5 states. The data is presented in terms of per cent. The number of hotels in S1 = 4400.||In which state is the number of hotels 2400?',
     ['S3', 'S1', 'S5', 'S2']),
 3: (FB + 'The pie chart given below shows the number of nurses in 5 hospitals. The data is presented in terms of degrees. The total number of nurses in H5 and H1 = 3240.||The number of nurses in H1 is what per cent less than the number of nurses in H4?',
     ['30%', '20%', '15%', '25%']),
 4: ('In triangle ABC, the bisector of angle A meets side BC at point D. If AB = 28 cm, AC = 42 cm and BC = 50 cm, find the length of BD.',
     ['16 cm', '24 cm', '20 cm', '12 cm']),
 5: ('Kamal and Harshit started a business by investing ₹4,800 and ₹6,000 respectively. After 4 months, Kamal added ₹1,200 more and Harshit withdrew ₹1,200 from their respective initial investments. If the annual profit earned by Harshit was ₹2,600, then find the profit share of Kamal.',
     ['₹2,500', '₹2,000', '₹2,800', '₹2,200']),
 6: ('A watch dealer marks the price of a luxury watch 35% above its cost price. During an annual sale, the dealer offers a primary discount of 20% on the marked price. To attract more buyers, a second successive discount of \\( y\\% \\) is given. If the dealer’s overall profit on the transaction is 8% of the cost price, find the value of the second discount \\( y \\).',
     ['0%', '2%', '1%', '1.3%']),
 7: ('A container holds a mixture of grape juice and water. The ratio of grape juice to water is initially \\( 5 : 2 \\). If 15 litres of pure grape juice is added to the mixture, the new ratio of grape juice to water becomes \\( 8 : 3 \\). What was the initial total volume of the mixture (in litres)?',
     ['125 L', '115 L', '215 L', '315 L']),
 8: ('A sum of ₹1,500 is divided among A, B and C in the ratio \\( 2 : 3 : 5 \\). Find each share.',
     ['A = ₹100, B = ₹550, C = ₹850', 'A = ₹250, B = ₹550, C = ₹700', 'A = ₹300, B = ₹450, C = ₹750', 'A = ₹350, B = ₹450, C = ₹700']),
 9: ('The table given below shows the number of tenants in 6 towns.[BR]T1 – 120[BR]T2 – 100[BR]T3 – 80[BR]T4 – 120[BR]T5 – 100[BR]T6 – 140||What is the total number of tenants in the given 6 towns?',
     ['660', '580', '720', '700']),
 10: ('If \\( x = \\sqrt{144} \\div \\sqrt{36} \\times \\sqrt{49} \\), then what is the value of \\( x^2 \\)?', ['121', '169', '196', '225']),
 11: (EXPR + '\\( (1 + \\sqrt{5})^2 + (1 - \\sqrt{5})^2 - 6 = ? \\)', ['0', '2', '4', '6']),
 12: (EXPR + '\\( (4 + \\sqrt{2})^2 + (4 - \\sqrt{2})^2 - 20 = ? \\)', ['12', '14', '16', '10']),
 13: ('The area of a rectangle is 54 square cm. The length of the rectangle is 9 cm. What is the perimeter (in cm) of the rectangle?',
      ['32', '28', '30', '34']),
 14: ('39P6 is divisible by 3. Which of the following cannot be the value of P?', ['0', '3', '6', '7']),
 15: ('The length of a rectangle is 5 cm. The diagonal of the rectangle is 13 cm. What is the area (in square cm) of the rectangle?',
      ['55', '60', '65', '70']),
 16: ('The perimeter of a rectangle is 64 cm. The length of the rectangle is 3 times its breadth. What is the length (in cm) of its diagonal?',
      ['\\( 8\\sqrt{10} \\)', '\\( 8\\sqrt{7} \\)', '\\( 7\\sqrt{5} \\)', '\\( 6\\sqrt{5} \\)']),
 17: ('The average of 8 consecutive even natural numbers is 57. These numbers are in ascending order. What is the value of the third number?',
      ['50', '54', '52', '56']),
 18: ('The average of 19 consecutive natural numbers is A. What is the sum of the largest and the smallest numbers?',
      ['3A', '\\( \\dfrac{A}{3} \\)', '2A', '\\( \\dfrac{A}{2} \\)']),
 19: (FB + 'In the given figure, AB is parallel to CD. Angle PRB = 74 degrees. What is the value (in degrees) of angle DSQ?',
      ['74', '84', '106', '96']),
 20: (FB + 'In the given figure, \\( \\angle ABC = 120^\\circ \\) and \\( \\angle EDC = 120^\\circ \\). AB is parallel to DE. What is the value (in degrees) of \\( \\angle BCD \\)?',
      ['45', '60', '90', '55']),
 21: (SER + '||500, 494, 486, 476, ?, 450, 434, 416', ['461', '463', '464', '465']),
 22: ('Select the option that is related to the fifth letter cluster in the same way as the second letter cluster is related to the first letter cluster and the fourth letter cluster is related to the third letter cluster.||\\( \\text{ZNV} : \\text{WKS} :: \\text{QIP} : \\text{NFM} :: \\text{TEY} : ? \\)',
      ['YMV', 'QBV', 'ZMS', 'BNX']),
 23: (SER + '||VT, SO, PJ, ME, ?, GU, DP, AK', ['JX', 'GZ', 'LC', 'JZ']),
 24: ('In the following question, sets of letter clusters are given. The letter clusters of each set are related to the letter clusters of the same set by some logic/rule/relation. From the given alternatives, select a group of letter clusters which follows the same logic/rule/relation.||(FA, BV, XQ)[BR](HL, DG, ZB)',
      ['(QV, NU, IM)', '(YG, RA, MX)', '(AQ, YO, TH)', '(GY, CT, YO)']),
 25: ('January 5 of a leap year is Wednesday. How many total Saturdays and Thursdays are there in February of that year?', ['9', '7', '8', '10']),
 26: ('In the year 1924, which of the following months had 5 Thursdays?[BR]I. March[BR]II. May',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 27: ('5 persons C, D, F, G and H are sitting in a row facing north (not necessarily in the same order). Only C and F are to the left of D. Only H is to the right of G. F is at one of the extreme ends of the row.||How many persons are sitting between F and G?',
      ['3', '1', '2', '0']),
 28: ('The heights of 6 girls P, Q, R, S, T and U are compared. No two girls have the same height. R is taller than only four girls. U is taller than both S and P. S and P are both taller than both Q and T.||Which of the following is a possible sequence of their heights?[BR]I. \\( U \\gt R \\gt S \\gt P \\gt T \\gt Q \\)[BR]II. \\( U \\gt R \\gt P \\gt S \\gt Q \\gt T \\)',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 29: ('Select the option that is related to the second letter-number cluster in the same way as the third letter-number cluster is related to the fourth letter-number cluster and the fifth letter-number cluster is related to the sixth letter-number cluster.[BR]' + NOTE + '||\\( ? : \\text{AV60} :: \\text{SK18} : \\text{TM36} :: \\text{BN25} : \\text{CP50} \\)',
      ['ZS15', 'ZT30', 'TZ15', 'TS30']),
 30: ('Select the option that is related to the third letter-number cluster in the same way as the second letter-number cluster is related to the first letter-number cluster and the sixth letter-number cluster is related to the fifth letter-number cluster.[BR]' + NOTE + '||\\( \\text{BI320} : \\text{GB450} :: \\text{DJ110} : ? :: \\text{EK240} : \\text{JD370} \\)',
      ['IC240', 'ID220', 'CI220', 'DI240']),
 31: ('Select the option that is related to the third number in the same way as the second number is related to the first number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 9165 : 9123 :: 5630 : ? :: 874 : 832 \\)',
      ['5593', '5583', '5588', '5589']),
 32: ('Select the option that is related to the third number in the same way as the second number is related to the first number and the sixth number is related to the fifth number.[BR]' + NOTE + '||\\( 910 : 632 :: 415 : ? :: 412 : 134 \\)',
      ['125', '138', '134', '137']),
 33: ('In a certain code language, ‘JAMB’ is coded as ‘KBNC’ and ‘BOND’ is coded as ‘CPOE’. How will ‘COIR’ be coded in the same code language?',
      ['FNKQ', 'DPJS', 'BNIS', 'ENHS']),
 34: ('A series is given with one term wrong. Select that wrong term from the given alternatives.||WP14, XT28, YX42, ZB56, AF70, BK84',
      ['YX42', 'BK84', 'XT28', 'ZB56']),
 35: (SER + '||FAN1000, AVI907, ?, QLY721, LGT628', ['DQV812', 'QDV815', 'VDQ813', 'VQD814']),
 36: ('In 24 hours, how many times do the minute hand and the hour hand of a clock overlap?', ['20', '24', '22', '18']),
 37: ('The angles between the minute hand and the hour hand of a clock at 3:05 and 11:55 are J and K respectively. What is the difference (in degrees) between J and K?',
      ['70', '35', '50', '55']),
 38: (FB + FIGSER, FO),
 39: (FB + FIGSER, FO),
 40: ('The sum of the present ages of S and T is 50 years. The difference of the present ages of S and T is 8 years. 6 years ago, what was the ratio of the age of S to the age of T? (S is elder than T)',
      ['\\( 15 : 23 \\)', '\\( 23 : 15 \\)', '\\( 11 : 29 \\)', '\\( 29 : 11 \\)']),
 41: ('Which of the following is an ore of mercury?', ['Bauxite', 'Magnetite', 'Cinnabar', 'Malachite']),
 42: ('The Durgapur steel plant was set up in collaboration with the government of ____.',
      ['France', 'the United Kingdom', 'the United States of America', 'Russia']),
 43: ('Which of the following is NOT a division of the Himalayas?', ['Himadri', 'Himachal', 'Shiwalik', 'Aravali']),
 44: ('Which metal was unknown to the Harappan people?', ['Iron', 'Gold', 'Silver', 'Copper']),
 45: ('How do plants primarily get rid of excess water?',
      ['By transpiration', 'By shedding their roots', 'By secreting through the stems', 'By storing water in fruits']),
 46: ('Which of the following statements regarding the Fundamental Rights in the Indian Constitution is correct?[BR]I. Article 26 is related to freedom from taxation for promotion of a religion.[BR]II. Article 27 is related to freedom to manage religious affairs.',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 47: ('The last subject mentioned in the Concurrent List of the Indian Constitution is numbered ____.', ['34', '42', '47', '41']),
 48: ('‘Chawng Laizawn’ is a popular dance of which of the following Indian states/Union Territories?',
      ['Mizoram', 'Assam', 'Ladakh', 'Chhattisgarh']),
 49: ('Which Indian state is famous for the folk dance called ‘Kajri’?', ['Assam', 'Punjab', 'Maharashtra', 'Uttar Pradesh']),
 50: ('‘Ganga Dussehra’ is celebrated in the month of _____.', ['January', 'October', 'November', 'June']),
 51: ('As per Census 2011, which among the following states had the highest population?',
      ['Rajasthan', 'West Bengal', 'Karnataka', 'Tamil Nadu']),
 52: ('In the context of the Chandrayaan-3 mission, the SHAPE payload was used to ______.',
      ['detect moonquakes', 'study Earth’s spectral and polarimetric properties from lunar orbit',
       'measure thermal conductivity from lunar surface', 'study the plasma density on lunar surface']),
 53: ('1 kJ = ______ J', ['10', '100', '1000', '10000']),
 54: ('Who wrote ‘Hind Swaraj’ in 1909?', ['Rabindranath Tagore', 'Gopal Krishna Gokhale', 'Bal Gangadhar Tilak', 'Mahatma Gandhi']),
 55: ('Which organisation developed the SCOT mission launched in January 2025?', ['Skyroot Aerospace', 'Agnikul Cosmos', 'Digantara', 'Pixxel']),
 56: ('What is the name of the Large Language Model (LLM) developed by CoRover.ai?', ['IndiaGPT', 'BharatAI', 'BharatGPT', 'DeshGPT']),
 57: ('In the context of population change, if the birth rate is ______ than the death rate, the population will ______.',
      ['less, increase', 'less, decrease', 'more, be same', 'less, be same']),
 58: ('Which of the following economic activities is NOT included in the primary sector?', ['Fishing', 'Mining', 'Manufacturing', 'Forestry']),
 59: ('Who is the author of the book ‘When Love Came Calling’?', ['Aruni Kashyap', 'Preeti Shenoy', 'Chetan Bhagat', 'Tanya Selvaratnam']),
 60: ('Which of the following sectors is NOT covered under the Production Linked Incentive (PLI) scheme?',
      ['Manufacturing of Medical Devices', 'Leather Industry', 'Automobiles and Auto Components', 'Drones and Drone Components']),
 61: ('Which of the following is a type of service in volleyball?[BR]I. Jump serve[BR]II. Floating serve',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 62: ('How many distinct temples are there in the Dilwara Temples complex?', ['2', '3', '5', '7']),
 63: ('What is molecular mass?',
      ['The total number of atoms in a molecule', 'The sum of the valencies of the atoms in a molecule',
       'The sum of the atomic masses of all atoms in a molecule', 'The volume occupied by a molecule']),
 64: ('Which of the following is correct regarding Gitam?[BR]I. It is the simplest type of composition.[BR]II. It is very simple in construction, with an easy and melodious flow of music.',
      ['Only I', 'Only II', 'Both I and II', 'Neither I nor II']),
 65: ('‘EnviStats India 2025: Environment Statistics’ has been released by which of the following?',
      ['Ministry of Statistics & Programme Implementation', 'Ministry of Environment, Forest and Climate Change',
       'Ministry of Home Affairs', 'Ministry of Social Justice and Empowerment']),
 66: ('Which of the idioms given in the alternatives has the following meaning?||Enjoy oneself very much',
      ['Have a nick of a time', 'Have a click of a time', 'Have a whale of a time', 'Have a shell of a time']),
 67: ('Choose the correctly spelt word from the given options.', ['Fasination', 'Fascinacion', 'Fascination', 'Facination']),
 68: (SPELL + '||The doctor diagnosed her with <u>kleptomenia</u>, a disorder that caused her to steal compulsively.',
      ['Kleptominia', 'kleptomania', 'klaptomania', 'No replacement required']),
 69: ('There are four underlined words in the sentence given below. One of them is misspelt. Choose the option with the misspelt word.||The summit emphasised <u>multilateral</u> <u>cooperation</u> to address <u>pressing</u> global issues such as climate change and <u>terrorisim</u>.',
      ['multilateral', 'cooperation', 'pressing', 'terrorisim']),
 70: ('Choose the misspelt word from the given options.', ['Cemetery', 'Punctuate', 'Ludicurous', 'Indolence']),
 71: ('Choose the word that is most opposite in meaning to ‘dig’.', ['Excavate', 'Burrow', 'Fill', 'Unearth']),
 72: ('Choose the word that is the antonym of ‘Get back’.', ['Regain', 'Retrieve', 'Recover', 'Lose']),
 73: ('The word ‘bank’ is a homonym. In which sentence does it mean the side of a river?',
      ['She deposited her salary in the bank.', 'They had a picnic on the bank of the Ganga.',
       'He decided to bank on his friends for support.', 'The central bank controls the country’s money supply.']),
 74: (OWS + '||A person who has no money.', ['Pauper', 'Miser', 'Tycoon', 'Patron']),
 75: (OWS + '||An athletic event comprising ten different events.', ['Decathlon', 'Pentathlon', 'Tetrathlon', 'Heptathlon']),
 76: (PASSIVE + '||People believed that he was innocent.',
      ['It will believe that he was innocent.', 'He was believe to be innocent by people.',
       'It was believed that he was innocent.', 'His innocence was believe by people.']),
 77: (PASSIVE + '||Didn’t the manager inform all the employees about the new rule?',
      ['Weren’t all the employees informed about the new rule by the manager?', 'Wasn’t all the employees informed about the new rule by the manager?',
       'Didn’t all the employees informed about the new rule by the manager?', 'Doesn’t all the employees informed about the new rule by the manager?']),
 78: ('Which of the following options is the most suitable conversion of the following sentence into active voice?||You are requested to come early tomorrow.',
      ['Let you come early tomorrow.', 'Come early tomorrow.', 'Please come early tomorrow.', 'I request your early coming tomorrow.']),
 79: (ERR + '||Johnsy was so angry with the stranger that she threw her sandals to him hurting just above his right eyebrow.',
      ['Johnsy was so', 'angry with the', 'stranger that she threw her sandals to him', 'hurting just above his right eyebrow.']),
 80: (PREP + '||Their surprise gift came ________ the form of a new laptop.', ['on', 'by', 'in', 'of']),
 81: (IMP + '||The prestigious award was given to the scientist for his <u>groundshaking research in genetics</u>.',
      ['groundbraking research in genetics', 'groundshaking research in genetic', 'groundbreaking research in genetics', 'No improvement required']),
 82: (PREP + '||The child wanted to hear the story ________ Vikramaditya.', ['about', 'on', 'for', 'in']),
 83: (PJ + '||S1. At half-past eleven that night he drove up to the entrance of the Paris Hotel.[BR]A. He was admitted.[BR]B. Groholsky was packing his things in a portmanteau, Liza was sitting at the table trying on bracelets.[BR]C. He went noisily upstairs and knocked at the door of Groholsky’s apartments.[BR]D. They were both frightened when Bugrov went in to them.[BR]S2. They fancied that he had come for Liza and had brought back the money which he had taken in haste without reflection.',
      ['ABCD', 'BDAC', 'DABC', 'CABD']),
 84: (PJ + '||S1. Suddenly, in the midst of his distress, he heard footsteps in the corridor.[BR]A. The Count was tall, lanky, freckled, with close-cropped red hair, and a wicked bony face.[BR]B. His knees stuck out from his tightly fitting trousers like two bunions.[BR]C. In a moment the door opened, and in the middle of the diabolical kitchen stood Count Scarlet with threateningly puckered eyebrows.[BR]D. His hands were as large as beefsteaks.[BR]S2. He lifted his aristocratic, hairy red hand, and his tiny pig eyes grinned searchingly: “Well, Maestro!”',
      ['BDAC', 'DCBA', 'CADB', 'ADBC']),
 85: (IMP + '||<u>The employees, having completing the rigorous training program,</u> felt well prepared for the upcoming challenges.',
      ['The rigorous training program, having been completed by the employees', 'Having completed the employees rigorous training program,',
       'Having completed the rigorous training program, the employees', 'No improvement required']),
 86: ('According to the passage, what should a radical vision of mental health care prioritize?',
      ['Respect for the values of dignity and disability justice and provision of constant and compassionate care.',
       'Concerned only with medical intervention, to the point of ignoring the relational-existent aspects.',
       'Reducing care management to short-term crisis interventions.',
       'Refraining from dealing with complex needs and only addressing safety-related concerns.']),
 87: ('Why does the passage refer to mental health care as a “complicated story”?',
      ['Because most of the mental health problems are solved with just one intervention and regular medication.',
       'Because it must address emotional, relational, practical, and existential needs all at once.',
       'Because care should keep away from the real-life situation.',
       'Because mental health is a matter of medical diagnosis only.']),
 88: ('In what ways does the passage explain what “being there” means in mental health care?',
      ['Brief check-ins but not dealing with underlying matters.',
       'Offering consistent support across different kinds of suffering over time.',
       'Overconcern with the basic needs of humans to the point of disregarding the emotional ones.',
       'Restricting contact to life-threatening situations.']),
 89: ('What is the idea that best reflects the attitude of the passage with respect to the needs of individuals in mental health care, such as security, relationships, and a sense of accomplishment?',
      ['These are different from mental health and should be considered individually.',
       'Only security needs have the ability to impact mental health.',
       'The needs are considered irrelevant within a psychological framework that deals with long-term psychological distress.',
       'These needs are interconnected and must be addressed alongside emotional and existential suffering.']),
 90: ('How does the passage infer the existence of suffering within mental health settings?',
      ['It only focuses on the chemical imbalance and biological factors.',
       'This develops from a variety of sources: relational, functional, and existent.',
       'Only treatment by medication and crisis intervention.',
       'It can be effectively tackled by working on one aspect of an individual’s life.']),
}

CONCEPT = {
 1: 'Data Interpretation — Line Chart', 2: 'Data Interpretation — Pie Chart (Per Cent)', 3: 'Data Interpretation — Pie Chart (Degrees)',
 4: 'Geometry — Angle Bisector Theorem', 5: 'Partnership — Changed Investments', 6: 'Discount — Successive Discounts',
 7: 'Mixture — Adding One Component', 8: 'Ratio — Division of a Sum', 9: 'Data Interpretation — Table', 10: 'Square Roots — Simplification',
 11: 'Algebraic Identity — Surds', 12: 'Algebraic Identity — Surds', 13: 'Mensuration — Rectangle', 14: 'Divisibility by 3',
 15: 'Mensuration — Rectangle Diagonal', 16: 'Mensuration — Rectangle Diagonal', 17: 'Average — Consecutive Even Numbers',
 18: 'Average — Consecutive Numbers', 19: 'Geometry — Parallel Lines and Transversal', 20: 'Geometry — Parallel Lines',
 21: 'Number Series', 22: 'Letter Analogy', 23: 'Letter Series', 24: 'Letter Cluster Sets', 25: 'Calendar — Counting Days',
 26: 'Calendar — Day of a Date', 27: 'Seating Arrangement — Linear', 28: 'Ranking — Heights', 29: 'Mixed Analogy — Letter-Number Clusters',
 30: 'Mixed Analogy — Letter-Number Clusters', 31: 'Number Analogy', 32: 'Number Analogy', 33: 'Coding-Decoding — Letter Shift',
 34: 'Alphanumeric Series — Wrong Term', 35: 'Alphanumeric Series', 36: 'Clock — Overlapping Hands', 37: 'Clock — Angle Between Hands',
 38: 'Figure Series', 39: 'Figure Series', 40: 'Ages — Sum and Difference',
 41: 'Chemistry — Ores of Metals', 42: 'Economics — Steel Plants', 43: 'Geography — Divisions of the Himalayas',
 44: 'Ancient History — Harappan Civilisation', 45: 'Biology — Transpiration', 46: 'Polity — Fundamental Rights',
 47: 'Polity — Concurrent List', 48: 'Art & Culture — Folk Dances', 49: 'Art & Culture — Folk Dances', 50: 'Art & Culture — Festivals',
 51: 'Geography — Census 2011', 52: 'Current Affairs — Chandrayaan-3', 53: 'Physics — Units of Energy', 54: 'Modern History — Books',
 55: 'Current Affairs — Space Start-ups', 56: 'Current Affairs — Artificial Intelligence', 57: 'Geography — Population Change',
 58: 'Economics — Sectors of the Economy', 59: 'Books & Authors', 60: 'Government Schemes — PLI', 61: 'Sports — Volleyball',
 62: 'Art & Culture — Temple Architecture', 63: 'Chemistry — Molecular Mass', 64: 'Art & Culture — Carnatic Music',
 65: 'Current Affairs — Reports',
 66: 'Idioms & Phrases', 67: 'Spelling — Correctly Spelt Word', 68: 'Spelling — Replacement', 69: 'Spelling — Misspelt Word',
 70: 'Spelling — Misspelt Word', 71: 'Antonyms', 72: 'Antonyms', 73: 'Homonyms', 74: 'One Word Substitution', 75: 'One Word Substitution',
 76: 'Active & Passive Voice', 77: 'Active & Passive Voice', 78: 'Active & Passive Voice', 79: 'Spot the Error — Prepositions',
 80: 'Fill in the Blanks — Prepositions', 81: 'Sentence Improvement — Vocabulary', 82: 'Fill in the Blanks — Prepositions',
 83: 'Para Jumbles', 84: 'Para Jumbles', 85: 'Sentence Improvement — Participle',
 86: 'Reading Comprehension', 87: 'Reading Comprehension', 88: 'Reading Comprehension', 89: 'Reading Comprehension', 90: 'Reading Comprehension',
}

CHAPTER = {
 1: 'quant.data-interpretation', 2: 'quant.data-interpretation', 3: 'quant.data-interpretation', 4: 'quant.geometry',
 5: 'quant.partnership', 6: 'quant.discount', 7: 'quant.mixture-alligation', 8: 'quant.ratio-proportion', 9: 'quant.data-interpretation',
 10: 'quant.square-cube-root', 11: 'quant.algebraic-formula', 12: 'quant.algebraic-formula', 13: 'quant.mensuration', 14: 'quant.divisibility',
 15: 'quant.mensuration', 16: 'quant.mensuration', 17: 'quant.average', 18: 'quant.average', 19: 'quant.geometry', 20: 'quant.geometry',
 21: 'reason.series', 22: 'reason.analogy-letter', 23: 'reason.series', 24: 'reason.analogy-letter', 25: 'reason.calendar-clock',
 26: 'reason.calendar-clock', 27: 'reason.seating-arrangement', 28: 'reason.ranking-arrangement', 29: 'reason.analogy-mixed',
 30: 'reason.analogy-mixed', 31: 'reason.analogy-number', 32: 'reason.analogy-number', 33: 'reason.coding-decoding', 34: 'reason.series',
 35: 'reason.series', 36: 'reason.calendar-clock', 37: 'reason.calendar-clock', 38: 'reason.figure-series', 39: 'reason.figure-series',
 40: 'quant.ages',
 41: 'ga.chemistry', 42: 'ga.economics', 43: 'ga.geography-india', 44: 'ga.history-ancient', 45: 'ga.biology', 46: 'ga.polity',
 47: 'ga.polity', 48: 'ga.art-culture', 49: 'ga.art-culture', 50: 'ga.art-culture', 51: 'ga.geography-india', 52: 'ga.current-affairs',
 53: 'ga.physics', 54: 'ga.history-modern', 55: 'ga.current-affairs', 56: 'ga.current-affairs', 57: 'ga.geography-world',
 58: 'ga.economics', 59: 'ga.static-books-authors', 60: 'ga.static-schemes', 61: 'ga.static-sports', 62: 'ga.art-culture',
 63: 'ga.chemistry', 64: 'ga.art-culture', 65: 'ga.current-affairs',
 66: 'eng.idioms-phrases', 67: 'eng.spelling', 68: 'eng.spelling', 69: 'eng.spelling', 70: 'eng.spelling', 71: 'eng.antonyms',
 72: 'eng.antonyms', 73: 'eng.homonyms', 74: 'eng.one-word', 75: 'eng.one-word', 76: 'eng.active-passive', 77: 'eng.active-passive',
 78: 'eng.active-passive', 79: 'eng.error-spotting', 80: 'eng.fill-blanks', 81: 'eng.sentence-improvement', 82: 'eng.fill-blanks',
 83: 'eng.para-jumbles', 84: 'eng.para-jumbles', 85: 'eng.sentence-improvement',
 86: 'eng.reading-comprehension', 87: 'eng.reading-comprehension', 88: 'eng.reading-comprehension', 89: 'eng.reading-comprehension',
 90: 'eng.reading-comprehension',
}

# corrections made to the source (reported in the delivery note)
FIXES = [
    'Q5: the given data gives Kamal ₹2,800 (ratio 14 : 13), but the Testbook key points at ₹2,500 — the option texts of A and C are swapped (C is now ₹2,800) so the key letter C is right',
    'Q6: 135 × 0.8 = 108 already gives 8% profit, so y = 0%, but the Testbook key points at 1.3% — the option texts of A and D are swapped (A is now 0%) so the key letter A is right',
    'Q39: the rotation rule gives the picture printed at B in the PDF (arrow to the left, two black circles above, one white below); the Testbook key is A — the pictures of A and B are swapped so the key letter A is right',
    'Q1: line chart redrawn from the Testbook PDF picture (180, 150, 135, 190, 65, 115); Q2 pie (S1 22%, S2 12%, S3 18%, S4 28%, S5 20%) and Q3 pie (H1 54°, H2 144°, H3 36°, H4 72°, H5 54°) redrawn from the PDF pictures',
    'Q10–Q12, Q16: square roots and powers restored (the PDF text layer prints them flat); Q11, Q12 bare-expression stems given “Find the value of the following expression.”; Q5 “Rs.” → ₹',
    'Q67: the PDF prints options C and D both as “Fascination” — D kept as “Facination” (GitHub data)',
    'Q83: “Grohol sky” → “Groholsky” (twice) and full stop added to S1; Q88 option C was cut after “the emotional” — completed as “the emotional ones”',
    'Q89: “needs of mentally healthy individuals” → “needs of individuals in mental health care” (the passage is about people receiving care)',
    'Q42 “United states of America” → “the United States of America”; Q54 “Ravindra Nath Tagore” → “Rabindranath Tagore”; Q52 “Chandrayaan-III” → “Chandrayaan-3”; Q61 “Jump and Serve” → “Jump serve”; small grammar tidy-ups in Q2, Q3, Q24, Q26, Q28, Q36, Q37, Q40, Q43, Q46, Q51, Q55, Q57, Q58, Q60',
    'Q86–Q90: passage taken from the Testbook PDF (missing in the GitHub data)',
]

# difficulty tag of every question: 'easy' / 'hard' lists, everything else is 'moderate' (questions CSV column `difficulty`).
# Judge each question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or
# three steps, or a fact from the standard books; hard = long working, a trap, or a fact few candidates know.
DIFF = dict(easy=[1, 2, 8, 9, 10, 13, 14, 15, 19, 21, 22, 27, 31, 32, 33, 40, 41, 43, 44, 45, 53, 54, 57, 58, 63, 66, 67, 69, 71, 72, 73, 74, 75, 80, 81, 82, 86, 88],
            hard=[5, 26, 38, 39, 47, 48, 52, 55, 60, 64, 84])
