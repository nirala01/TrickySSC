# Sheet: Mental Aptitude 3 - Police System, Professional Information, Contemporary Police Issues, Basic Law,
# Adaptability, Interest in the Profession, Mental Toughness. UP Police SI and Constable. English and Hindi. Made 21 Dec 2026.
# Builder: lawsheet.py. Police system facts are taken from si_police_pil.py (checked there on 21 Dec 2026); BNS / BNSS numbers from the BNS sheets.
# Not re-checked: SMART policing full form (2014, as known), Police Commemoration Day (21 Oct 1959, Hot Springs), UP Police motto.
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lawsheet as W

PS=[
('Whose subject; base law|किसका विषय; आधार क़ानून','<b>State List</b>. The <b>Police Act, 1861</b> is still the base law of the UP Police|<b>राज्य सूची</b>। <b>पुलिस अधिनियम, 1861</b> आज भी UP पुलिस का आधार क़ानून','23 Nov S2 Q142'),
('Ranks, bottom to top|पद, नीचे से ऊपर','Constable → Head Constable → ASI → <b>SI</b> → Inspector → DSP (CO) → Addl. SP → SP / SSP → DIG → IG → ADG → <b>DGP</b>|कांस्टेबल → हेड कांस्टेबल → ASI → <b>SI</b> → इंस्पेक्टर → DSP (CO) → अपर SP → SP / SSP → DIG → IG → ADG → <b>DGP</b>','*'),
('Units, small to large|इकाइयाँ, छोटी से बड़ी','<b>Beat</b> → chowki (outpost) → <b>police station</b> (SHO) → circle (CO) → <b>district</b> (SP / SSP) → range (DIG) → zone (ADG) → State (DGP)|<b>बीट</b> → चौकी → <b>थाना</b> (SHO) → सर्किल (CO) → <b>ज़िला</b> (SP / SSP) → रेंज (DIG) → ज़ोन (ADG) → राज्य (DGP)','*'),
('Commissionerates in UP|उ.प्र. में कमिश्नरेट','<b>7</b>: Lucknow, Gautam Buddh Nagar, Kanpur, Varanasi, Agra, Ghaziabad, Prayagraj. The Commissioner of Police also has magistrate powers|<b>7</b>: लखनऊ, गौतम बुद्ध नगर, कानपुर, वाराणसी, आगरा, ग़ाज़ियाबाद, प्रयागराज। पुलिस आयुक्त के पास मजिस्ट्रेट की शक्तियाँ भी','*'),
('UP Police|UP पुलिस','India’s <b>largest</b> State police; headquarters <b>Lucknow</b>; motto <b>“Suraksha Aapki, Sankalp Hamara”</b>; recruitment by the <b>UPPRPB</b>|भारत की <b>सबसे बड़ी</b> राज्य पुलिस; मुख्यालय <b>लखनऊ</b>; ध्येय वाक्य <b>“सुरक्षा आपकी, संकल्प हमारा”</b>; भर्ती <b>UPPRPB</b> द्वारा','*'),
('Police Commemoration Day|पुलिस स्मृति दिवस','<b>21 October</b>, for the policemen killed at Hot Springs, Ladakh, in 1959|<b>21 अक्टूबर</b>, 1959 में हॉट स्प्रिंग्स, लद्दाख में शहीद पुलिसकर्मियों की स्मृति में','*'),
('Research and training|अनुसंधान और प्रशिक्षण','<b>BPR&D</b>: 1970. <b>SVP National Police Academy</b>, Hyderabad, trains the IPS|<b>BPR&D</b>: 1970। <b>SVP राष्ट्रीय पुलिस अकादमी</b>, हैदराबाद, IPS का प्रशिक्षण','C 8 Jun S1 Q24'),
]
PR=[
('Work of a constable|कांस्टेबल का काम','Beat patrol, guard and escort duty, traffic, serving summons, keeping order at fairs and rallies, collecting information, first help at an accident or crime scene|बीट गश्त, पहरा और एस्कॉर्ट ड्यूटी, यातायात, समन तामील, मेलों और रैलियों में व्यवस्था, सूचना संकलन, दुर्घटना या घटनास्थल पर पहली सहायता','*'),
('Work of a Sub-Inspector|उप निरीक्षक का काम','Registers the FIR, <b>investigates</b>, arrests, files the charge sheet, runs an outpost or a police station|FIR दर्ज करता है, <b>विवेचना</b> करता है, गिरफ़्तारी, आरोप पत्र दाख़िल करना, चौकी या थाने का प्रभार','*'),
('General Diary|जनरल डायरी (रोज़नामचा)','The daily register of a police station: every arrival, departure, complaint and event is written with the time|थाने का दैनिक रजिस्टर: हर आमद, रवानगी, शिकायत और घटना समय के साथ लिखी जाती है','*'),
('FIR and NCR|FIR और NCR','<b>FIR</b> for a cognisable offence (BNSS 173). <b>NCR</b>, non-cognisable report, for a small offence: investigation only with a Magistrate’s order|<b>FIR</b> संज्ञेय अपराध के लिए (BNSS 173)। <b>NCR</b>, असंज्ञेय रिपोर्ट, छोटे अपराध के लिए: विवेचना केवल मजिस्ट्रेट के आदेश से','*'),
('Terms|शब्द','<b>Panchnama</b>: record made before witnesses. <b>Malkhana</b>: store of case property. <b>Hawalat</b>: lock-up. <b>Charge sheet</b>: final police report to the court|<b>पंचनामा</b>: गवाहों के सामने बना अभिलेख। <b>मालख़ाना</b>: मुक़दमे के माल का भंडार। <b>हवालात</b>: लॉक-अप। <b>आरोप पत्र</b>: न्यायालय को पुलिस की अंतिम रिपोर्ट','*'),
]
BL=[
('Arrest|गिरफ़्तारी','Tell the <b>grounds</b> of arrest. Inform a <b>relative or friend</b>. Produce before a Magistrate within <b>24 hours</b> (Art. 22; BNSS 58). Medical check. A lawyer of his choice|गिरफ़्तारी का <b>आधार</b> बताएँ। <b>संबंधी या मित्र</b> को सूचना। <b>24 घंटे</b> में मजिस्ट्रेट के सामने पेश (अनु. 22; BNSS 58)। चिकित्सा जाँच। पसंद का वकील','*'),
('D.K. Basu case|डी.के. बसु वाद','Supreme Court, <b>1997</b>: rules for arrest and custody, such as a name tag on the officer and an arrest memo signed by a witness|सर्वोच्च न्यायालय, <b>1997</b>: गिरफ़्तारी और अभिरक्षा के नियम, जैसे अधिकारी की नाम-पट्टी और गवाह के हस्ताक्षर वाला गिरफ़्तारी मेमो','*'),
('Charge sheet time|आरोप पत्र की समय-सीमा','<b>90 days</b> where the offence carries death, life or 10 years or more; <b>60 days</b> in other cases. After that the accused gets <b>default bail</b> (BNSS 187)|<b>90 दिन</b> जहाँ दंड मृत्यु, आजीवन या 10 वर्ष या अधिक; अन्य में <b>60 दिन</b>। उसके बाद अभियुक्त को <b>डिफ़ॉल्ट ज़मानत</b> (BNSS 187)','*'),
('Private defence|निजी प्रतिरक्षा','Everyone may defend body and property, but only with the <b>force needed</b> (BNS 34 to 44)|हर व्यक्ति शरीर और संपत्ति की रक्षा कर सकता है, पर केवल <b>आवश्यक बल</b> से (BNS 34 से 44)','*'),
('Three new laws|तीन नए क़ानून','In force from <b>1 July 2024</b>: <b>BNS</b> (358 sections) for IPC, <b>BNSS</b> (531) for CrPC, <b>BSA</b> (170) for the Evidence Act|<b>1 जुलाई 2024</b> से लागू: IPC की जगह <b>BNS</b> (358 धाराएँ), CrPC की जगह <b>BNSS</b> (531), साक्ष्य अधिनियम की जगह <b>BSA</b> (170)','*'),
]
CI=[
('Cyber crime|साइबर अपराध','Helpline <b>1930</b>; portal <b>cybercrime.gov.in</b>; <b>I4C</b> under the Home Ministry. “Digital arrest” does <b>not</b> exist in any law|हेल्पलाइन <b>1930</b>; पोर्टल <b>cybercrime.gov.in</b>; गृह मंत्रालय के अधीन <b>I4C</b>। “डिजिटल अरेस्ट” किसी क़ानून में <b>नहीं</b> है','*'),
('SMART policing|SMART पुलिसिंग','Given by the Prime Minister in <b>2014</b>: <b>S</b>trict and sensitive, <b>M</b>odern and mobile, <b>A</b>lert and accountable, <b>R</b>eliable and responsive, <b>T</b>ech-savvy and trained|प्रधानमंत्री ने <b>2014</b> में दिया: <b>S</b> सख़्त और संवेदनशील, <b>M</b> आधुनिक और गतिशील, <b>A</b> सतर्क और जवाबदेह, <b>R</b> विश्वसनीय और तत्पर, <b>T</b> तकनीक-दक्ष और प्रशिक्षित','*'),
('Police reform|पुलिस सुधार','<b>Prakash Singh case, 2006</b>: 7 directions, such as a fixed 2-year term and a Police Complaints Authority. <b>Model Police Act, 2006</b> (Soli Sorabjee)|<b>प्रकाश सिंह वाद, 2006</b>: 7 निर्देश, जैसे 2 वर्ष का निश्चित कार्यकाल और पुलिस शिकायत प्राधिकरण। <b>आदर्श पुलिस अधिनियम, 2006</b> (सोली सोराबजी)','*'),
('Technology|तकनीक','<b>CCTNS</b> links all police stations; <b>e-Sakshya</b> app records the crime scene on video; CCTV, drones, body cameras|<b>CCTNS</b> सभी थानों को जोड़ता है; <b>e-साक्ष्य</b> ऐप घटनास्थल की वीडियो रिकॉर्डिंग करता है; CCTV, ड्रोन, बॉडी कैमरा','16 Nov S3 Q141'),
('Rumours on social media|सोशल मीडिया पर अफ़वाह','Check before you share. Fake news, edited videos and hate posts can start a riot; the police watch and reply with facts|साझा करने से पहले जाँचें। झूठी ख़बर, बदले हुए वीडियो और घृणा वाली पोस्ट दंगा करा सकती हैं; पुलिस निगरानी रखती है और तथ्य बताती है','*'),
('Custody violence|अभिरक्षा में हिंसा','Never allowed. Torture breaks <b>Art. 21</b>; a confession made to a police officer is <b>not evidence</b> (BSA 23)|कभी मान्य नहीं। यातना <b>अनु. 21</b> का उल्लंघन; पुलिस अधिकारी के सामने दी गई संस्वीकृति <b>साक्ष्य नहीं</b> (BSA 23)','*'),
]
AD=[
('Adaptability|अनुकूलन की क्षमता','Doing the duty well in a new place, with new people, at odd hours and with new tools. Learn the local language and customs; learn the new laws and apps|नई जगह, नए लोगों, असमय ड्यूटी और नए साधनों के साथ भी काम अच्छे से करना। स्थानीय भाषा और रीति सीखें; नए क़ानून और ऐप सीखें','*'),
('Interest in the profession|व्यवसाय में रुचि','Policing is a <b>service</b>, not only a job: pride in the uniform, readiness at all hours, wish to help the victim, wish to keep learning|पुलिस सेवा <b>सेवा</b> है, केवल नौकरी नहीं: वर्दी पर गर्व, हर समय तत्परता, पीड़ित की सहायता की इच्छा, सीखते रहने की इच्छा','*'),
('Mental toughness|मानसिक दृढ़ता','Staying <b>calm</b> under abuse, pressure, danger and long hours. No anger, no fear, no favour. Fitness, sleep, discipline and team support build it|गाली, दबाव, ख़तरे और लंबी ड्यूटी में भी <b>शांत</b> रहना। न क्रोध, न भय, न पक्षपात। स्वास्थ्य, नींद, अनुशासन और टीम का साथ इसे बनाते हैं','*'),
('Order of action in any situation|हर स्थिति में कार्रवाई का क्रम','1. <b>Save life</b>, send the injured to hospital. 2. <b>Stop the offence</b>, secure the place. 3. <b>Inform</b> the control room or senior. 4. Take <b>legal action</b> and write it in the diary|1. <b>जान बचाएँ</b>, घायल को अस्पताल भेजें। 2. <b>अपराध रोकें</b>, स्थान सुरक्षित करें। 3. कंट्रोल रूम या वरिष्ठ को <b>सूचना</b> दें। 4. <b>क़ानूनी कार्रवाई</b> करें और डायरी में लिखें','*'),
('The right choice is always|सही विकल्प हमेशा','<b>Lawful, impartial, polite and quick</b>. It uses the least force and helps the weaker side first|<b>क़ानूनी, निष्पक्ष, विनम्र और तुरंत</b>। न्यूनतम बल, और पहले कमज़ोर पक्ष की सहायता','*'),
('The wrong choice is always|ग़लत विकल्प हमेशा','Beating or abusing, taking a gift or bribe, taking a side, ignoring the matter, leaving the post, or waiting for orders while a life is in danger|मारना या गाली देना, उपहार या रिश्वत लेना, पक्ष लेना, अनदेखी करना, ड्यूटी स्थल छोड़ना, या जान ख़तरे में हो तब भी आदेश की प्रतीक्षा करना','*'),
('If a senior gives an illegal order|वरिष्ठ का अवैध आदेश हो तो','Politely refuse, say why, and report it in writing. An illegal order is no defence in court|विनम्रता से मना करें, कारण बताएँ, और लिखित में सूचित करें। अवैध आदेश न्यायालय में बचाव नहीं है','*'),
]
A=[
('Police and public order are in|पुलिस और लोक व्यवस्था किस सूची में','<b>State List</b>|<b>राज्य सूची</b>','23 Nov S2 Q142'),
('BPR&D set up in (Constable 8 June 2026)|BPR&D की स्थापना (कांस्टेबल 8 जून 2026)','<b>1970</b>|<b>1970</b>','C 8 Jun S1 Q24'),
('CCTNS stands for|CCTNS का पूरा नाम','<b>Crime and Criminal Tracking Network and Systems</b>|<b>क्राइम एंड क्रिमिनल ट्रैकिंग नेटवर्क एंड सिस्टम्स</b>','16 Nov S3 Q141'),
('First State to set up a police reforms committee|पुलिस सुधार समिति बनाने वाला पहला राज्य','<b>Kerala</b>|<b>केरल</b>','02 Dec S1 Q143'),
]
B=[
('Three new criminal laws in force from|तीन नए आपराधिक क़ानून कब से लागू','<b>1 July 2024</b>|<b>1 जुलाई 2024</b>','*'),
('Arrested person before a Magistrate within|गिरफ़्तार व्यक्ति मजिस्ट्रेट के सामने कितने समय में','<b>24 hours</b>|<b>24 घंटे</b>','*'),
('Police Commemoration Day|पुलिस स्मृति दिवस','<b>21 October</b>|<b>21 अक्टूबर</b>','*'),
('Commissionerates in UP|उ.प्र. में कमिश्नरेट','<b>7</b>|<b>7</b>','*'),
('“S” in SMART policing|SMART पुलिसिंग में “S”','<b>Strict and sensitive</b>|<b>सख़्त और संवेदनशील</b>','*'),
]
S=dict(
 title='Mental Aptitude 3: Police System, Professional Knowledge, Today’s Police Issues, Adaptability and Mental Toughness|मानसिक अभिरुचि 3: पुलिस व्यवस्था, व्यावसायिक जानकारी, समकालीन पुलिस मुद्दे, अनुकूलन और मानसिक दृढ़ता',
 line='UP Police SI and Constable · Mental Aptitude Test|UP पुलिस SI और कांस्टेबल · मानसिक अभिरुचि परीक्षा',
 how='These are the other 7 of the 14 official Mental Aptitude topics: police system, professional information, contemporary police issues, basic law, adaptability, interest in the profession and mental toughness. <b>Part 1</b> gives each in short rows. The last table shows how to choose the right option in a situation. <b>Part 2</b> lists asked and likely facts. As on <b>21 December 2026</b>.|ये मानसिक अभिरुचि के 14 आधिकारिक विषयों में से शेष 7 हैं: पुलिस व्यवस्था, व्यावसायिक जानकारी, समकालीन पुलिस मुद्दे, मूल विधि, अनुकूलन की क्षमता, व्यवसाय में रुचि और मानसिक दृढ़ता। <b>भाग 1</b> में हर विषय छोटी पंक्तियों में। अंतिम तालिका बताती है कि किसी स्थिति में सही विकल्प कैसे चुनें। <b>भाग 2</b> में पूछे गए और संभावित तथ्य। स्थिति <b>21 दिसंबर 2026</b> की।',
 parts1=[
  ('Police System|पुलिस व्यवस्था',PS,['pt','rem'],'w3'),
  ('Professional Information|व्यावसायिक जानकारी',PR,['pt','rem'],'w3'),
  ('Basic Law|मूल विधि',BL,['pt','rem'],'w3'),
  ('Contemporary Police Issues|समकालीन पुलिस मुद्दे',CI,['pt','rem'],'w3'),
  ('Adaptability, Interest in the Profession, Mental Toughness|अनुकूलन, व्यवसाय में रुचि, मानसिक दृढ़ता',AD,['pt','rem'],'w3')],
 asked=[('Asked in UP Police papers|UP पुलिस पेपरों में पूछे गए',A),('Likely next|संभावित',B)],
 trick=('Trick: L-I-P-Q|ट्रिक: क़ा-नि-वि-तु','The right option is <b>L</b>awful, <b>I</b>mpartial, <b>P</b>olite and <b>Q</b>uick. If an option fails any one of the four, drop it.|सही विकल्प <b>क़ा</b>नूनी, <b>नि</b>ष्पक्ष, <b>वि</b>नम्र और <b>तु</b>रंत होता है। जो विकल्प चार में से एक में भी चूके, उसे छोड़ दें।'),
 trap=('Trap|सावधान','The brave-sounding option is often wrong: “teach him a lesson on the spot” is illegal. So is the lazy one: “it is not my area”. A policeman on duty helps first and settles the area later.|बहादुरी वाला विकल्प अक्सर ग़लत होता है: “वहीं सबक़ सिखा दूँगा” अवैध है। आलस वाला भी ग़लत: “यह मेरा क्षेत्र नहीं”। ड्यूटी पर पुलिसकर्मी पहले सहायता करता है, क्षेत्र बाद में तय होता है।'),
 constable=True)
W.make(S,'UP-Police-Mental-Aptitude-3-Police-Profession-Conduct')
