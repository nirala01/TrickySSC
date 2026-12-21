# Sheet: Police Acts, Police System and PIL. UP Police SI (also Constable: 2018/2019/2024/2026 asked rows). English and Hindi. Made 21 Dec 2026.
# Run from pyq-kits/up-notes/src. Builder: lawsheet.py. Facts as on 21 December 2026.
# Checked: UP police commissionerates (7: Lucknow and Gautam Buddh Nagar 13 Jan 2020; Kanpur and Varanasi 26 Mar 2021; Agra, Ghaziabad,
# Prayagraj 25 Nov 2022; still 7 in June 2026, Organiser); UPPRPB chair S.B. Shiradkar (news Nov 2026); UPPRPB does all non-gazetted
# direct recruitment (UPPRPB site); UP Police HQ now Signature Building, Lucknow (earlier Prayagraj); DGP Rajeev Krishna (checked by
# Duet 20 Dec, regular from 31 May 2026). Not re-checked: years of CAPFs and agencies (standard dates), Prakash Singh directions (2006 text as known).
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lawsheet as W

LAW=[
('Police in the Constitution|संविधान में पुलिस','<b>Police</b> and <b>public order</b> are in the <b>State List</b> (List II, entries 2 and 1); the Union keeps its armed police forces, CBI and IB. <b>Art. 33</b> lets Parliament limit the Fundamental Rights of police and armed forces; the IPS is an All India Service (<b>Art. 312</b>)|<b>पुलिस</b> और <b>लोक व्यवस्था</b> <b>राज्य सूची</b> में (सूची II, प्रविष्टि 2 और 1); संघ के पास सशस्त्र पुलिस बल, CBI और IB। <b>अनु. 33</b> से संसद पुलिस और सशस्त्र बलों के मौलिक अधिकार सीमित कर सकती है; IPS अखिल भारतीय सेवा (<b>अनु. 312</b>)','*'),
('Police Act, 1861|पुलिस अधिनियम, 1861','Act V of 1861, made after the revolt of 1857 on the <b>Police Commission of 1860</b>; still the base law of the <b>UP Police</b>, with the UP Police Regulations|1857 के विद्रोह के बाद <b>1860 के पुलिस आयोग</b> की सिफ़ारिश पर बना अधिनियम V; <b>UP पुलिस</b> का आधार क़ानून आज भी, UP पुलिस रेगुलेशन के साथ','*'),
('Laws that limit police rights|पुलिस के अधिकार सीमित करने वाले क़ानून','<b>Police (Incitement to Disaffection) Act, 1922</b>. <b>Police-Forces (Restriction of Rights) Act, 1966</b>: no joining unions or political bodies and no speaking to the press without leave|<b>पुलिस (द्रोह-उद्दीपन) अधिनियम, 1922</b>। <b>पुलिस-बल (अधिकारों का निर्बंधन) अधिनियम, 1966</b>: संघ या राजनीतिक संस्था में शामिल होना और बिना अनुमति प्रेस से बात करना वर्जित','20 Nov S1 Q145'),
('Model Police Act|आदर्श पुलिस अधिनियम','<b>Police Act Drafting Committee</b> set up by the Centre in <b>2005</b> under <b>Soli J. Sorabjee</b>; gave the <b>Model Police Act, 2006</b> to replace the 1861 Act|केंद्र ने <b>2005</b> में <b>सोली जे. सोराबजी</b> की अध्यक्षता में <b>पुलिस अधिनियम मसौदा समिति</b> बनाई; 1861 के अधिनियम की जगह <b>आदर्श पुलिस अधिनियम, 2006</b> दिया','12 Nov S3 Q143'),
]
REF=[
('Police Commission|पुलिस आयोग','1860','Led to the Police Act, 1861|पुलिस अधिनियम, 1861 का आधार','*'),
('Indian Police Commission|भारतीय पुलिस आयोग','1902–03','Under <b>Andrew Fraser</b> (Lord Curzon’s time): set up the <b>CID</b> in provinces|<b>एंड्रयू फ़्रेज़र</b> (लॉर्ड कर्ज़न का समय): प्रांतों में <b>CID</b>',''),
('First State police reform committee after 1947|1947 के बाद पहली राज्य पुलिस सुधार समिति','1959','<b>Kerala</b>|<b>केरल</b>','02 Dec S1 Q143'),
('ARC Working Group on Police|प्रशासनिक सुधार आयोग का पुलिस कार्यदल','1966','First Administrative Reforms Commission|पहला प्रशासनिक सुधार आयोग','13 Nov S3 Q137'),
('Gore Committee|गोरे समिति','1971–73','Police training|पुलिस प्रशिक्षण','*'),
('National Police Commission|राष्ट्रीय पुलिस आयोग','<b>1977</b>','Chair <b>Dharma Vira</b>; <b>8 reports</b> (1979–81)|अध्यक्ष <b>धर्मवीर</b>; <b>8 रिपोर्ट</b> (1979–81)','14 Nov S1 Q150'),
('Ribeiro Committee|रिबेरो समिति','1998','<b>Julio Ribeiro</b>; set up on the Supreme Court’s order to review police reform|<b>जूलियो रिबेरो</b>; सर्वोच्च न्यायालय के आदेश पर पुलिस सुधार की समीक्षा','*'),
('Padmanabhaiah Committee|पद्मनाभैया समिति','<b>January 2000</b>','<b>K. Padmanabhaiah</b>: structural changes so police can meet the challenges of the <b>new millennium</b>|<b>के. पद्मनाभैया</b>: <b>नई सहस्राब्दी</b> की चुनौतियों हेतु पुलिस में संरचनात्मक बदलाव','15 Nov S2 Q131'),
('Malimath Committee|मलिमथ समिति','2000; report <b>2003</b>','<b>V.S. Malimath</b>: reform of the <b>criminal justice system</b>|<b>वी.एस. मलिमथ</b>: <b>आपराधिक न्याय प्रणाली</b> में सुधार','16 Nov S1 Q154'),
('Sorabjee Committee|सोराबजी समिति','<b>2005</b>','Model Police Act, 2006|आदर्श पुलिस अधिनियम, 2006','12 Nov S3 Q143'),
('Second ARC, 5th report|दूसरा प्रशासनिक सुधार आयोग, 5वीं रिपोर्ट','2007','“Public Order” (chair M. Veerappa Moily)|“लोक व्यवस्था” (अध्यक्ष एम. वीरप्पा मोइली)',''),
]
PS=[
('Prakash Singh v. Union of India (2006)|प्रकाश सिंह बनाम भारत संघ (2006)','Supreme Court, <b>22 September 2006</b>, on a PIL of 1996: 7 directions. (1) <b>State Security Commission</b>; (2) <b>DGP</b> chosen from 3 senior officers picked by the <b>UPSC</b>, at least <b>2 years</b> in post; (3) IG, SP and SHO at least 2 years; (4) <b>investigation separate from law and order</b>; (5) <b>Police Establishment Board</b> for postings; (6) <b>Police Complaints Authority</b> at State and district; (7) National Security Commission for central forces|सर्वोच्च न्यायालय, <b>22 सितंबर 2006</b>, 1996 की जनहित याचिका पर: 7 निर्देश। (1) <b>राज्य सुरक्षा आयोग</b>; (2) <b>UPSC</b> द्वारा चुने 3 वरिष्ठ अधिकारियों में से <b>DGP</b>, कम से कम <b>2 वर्ष</b>; (3) IG, SP और SHO कम से कम 2 वर्ष; (4) <b>अन्वेषण, क़ानून-व्यवस्था से अलग</b>; (5) तैनाती हेतु <b>पुलिस स्थापना बोर्ड</b>; (6) राज्य और ज़िले में <b>पुलिस शिकायत प्राधिकरण</b>; (7) केंद्रीय बलों हेतु राष्ट्रीय सुरक्षा आयोग','*'),
]
SYS=[
('Head of the State police|राज्य पुलिस का प्रमुख','<b>Director General of Police (DGP)</b>, the highest-ranking police officer of the State. UP DGP: <b>Rajeev Krishna</b> (regular from 31 May 2026)|<b>पुलिस महानिदेशक (DGP)</b>, राज्य का सर्वोच्च पुलिस अधिकारी। UP के DGP: <b>राजीव कृष्ण</b> (31 मई 2026 से नियमित)','17 Nov S1 Q160,14 Mar S1 Q56'),
('Ranks, bottom to top|पद, नीचे से ऊपर','Constable → Head Constable → ASI → <b>SI</b> → Inspector → DSP (CO) → Addl. SP → SP / SSP → DIG (range) → IG (zone) → ADG → <b>DGP</b>. In a commissionerate: DCP, Addl. CP, Joint CP, <b>Commissioner of Police</b>|कांस्टेबल → हेड कांस्टेबल → ASI → <b>SI</b> → इंस्पेक्टर → DSP (CO) → अपर SP → SP / SSP → DIG (रेंज) → IG (ज़ोन) → ADG → <b>DGP</b>। कमिश्नरेट में: DCP, अपर CP, संयुक्त CP, <b>पुलिस आयुक्त</b>','*'),
('IPS|IPS','All India Service; the Centre recruits <b>IPS</b> officers through the UPSC for the rank of <b>Assistant SP</b>; trained at <b>SVP National Police Academy, Hyderabad</b>; shoulder badges on the <b>UK</b> pattern|अखिल भारतीय सेवा; केंद्र UPSC से <b>सहायक SP</b> पद के लिए <b>IPS</b> अधिकारी भर्ती करता है; प्रशिक्षण <b>सरदार वल्लभभाई पटेल राष्ट्रीय पुलिस अकादमी, हैदराबाद</b>; कंधे के बैज <b>ब्रिटेन (UK)</b> पैटर्न पर','12 Nov S3 Q139,20 Nov S2 Q160'),
('Recruitment|भर्ती','Direct recruitment to <b>non-gazetted</b> ranks: a <b>State Police Recruitment Board</b>; in UP the <b>UP Police Recruitment and Promotion Board</b>, Lucknow (chair <b>S.B. Shiradkar</b>, Nov 2026). In UP <b>50%</b> of SI posts are filled by direct recruitment; <b>Inspector</b> posts <b>100% by promotion</b>. Male Constable PET: <b>4.8 km in 25 minutes</b>|<b>अराजपत्रित</b> पदों पर सीधी भर्ती: <b>राज्य पुलिस भर्ती बोर्ड</b>; उ.प्र. में <b>उत्तर प्रदेश पुलिस भर्ती एवं प्रोन्नति बोर्ड</b>, लखनऊ (अध्यक्ष <b>एस.बी. शिरडकर</b>, नवं. 2026)। उ.प्र. में SI के <b>50%</b> पद सीधी भर्ती से; <b>इंस्पेक्टर</b> के पद <b>100% पदोन्नति</b> से। पुरुष कांस्टेबल दौड़: <b>25 मिनट में 4.8 किमी</b>','20 Nov S3 Q126,15 Nov S3 Q132,14 Nov S2 Q124'),
('Training and records|प्रशिक्षण और अभिलेख','<b>SVPNPA</b>: Mount Abu 1948, <b>Hyderabad</b> 1975, trains <b>IPS</b> officers. North Eastern Police Academy: Shillong. <b>SCRB</b> = <b>State Crime Records Bureau</b>|<b>SVPNPA</b>: माउंट आबू 1948, <b>हैदराबाद</b> 1975, <b>IPS</b> अधिकारियों का प्रशिक्षण। उत्तर-पूर्वी पुलिस अकादमी: शिलांग। <b>SCRB</b> = <b>राज्य अपराध अभिलेख ब्यूरो</b>','15 Nov S1 Q148,23 Nov S2 Q146,17 Nov S3 Q145,14 Nov S3 Q154'),
]
CAPF=[
('CRPF|CRPF','<b>Central Reserve Police Force</b> (1939 as the Crown Representative’s Police; CRPF from 1949): the <b>largest</b> CAPF; units <b>RAF</b> (Rapid Action Force, riots, 1992) and <b>CoBRA</b> (Commando Battalions for Resolute Action, 2008)|<b>केंद्रीय रिज़र्व पुलिस बल</b> (1939 में क्राउन रिप्रेज़ेंटेटिव पुलिस; 1949 से CRPF): <b>सबसे बड़ा</b> CAPF; इकाइयाँ <b>RAF</b> (द्रुत कार्य बल, दंगे, 1992) और <b>CoBRA</b> (कमांडो बटालियन फ़ॉर रिज़ॉल्यूट एक्शन, 2008)','13 Nov S1 Q128,01 Dec S1 Q155,16 Nov S3 Q121'),
('BSF|BSF','<b>Border Security Force</b> (1965): Pakistan and Bangladesh borders|<b>सीमा सुरक्षा बल</b> (1965): पाकिस्तान और बांग्लादेश सीमा','16 Nov S3 Q123'),
('CISF|CISF','<b>Central Industrial Security Force</b> (1969): airports, atomic plants, defence units, oil fields, metro|<b>केंद्रीय औद्योगिक सुरक्षा बल</b> (1969): हवाई अड्डे, परमाणु संयंत्र, रक्षा इकाइयाँ, तेल क्षेत्र, मेट्रो','15 Nov S1 Q146'),
('ITBP; SSB|ITBP; SSB','<b>Indo-Tibetan Border Police</b> (1962): China border. <b>Sashastra Seema Bal</b> (1963): <b>Nepal and Bhutan</b> borders|<b>भारत-तिब्बत सीमा पुलिस</b> (1962): चीन सीमा। <b>सशस्त्र सीमा बल</b> (1963): <b>नेपाल और भूटान</b> सीमा','17 Nov S2 Q144'),
('Assam Rifles; NSG|असम राइफ़ल्स; NSG','<b>Assam Rifles</b> (1835, oldest): Myanmar border. <b>NSG</b> (1984, “Black Cats”): counter-terror. In all <b>7 CAPFs</b> under the Home Ministry|<b>असम राइफ़ल्स</b> (1835, सबसे पुराना): म्यांमार सीमा। <b>NSG</b> (1984, “ब्लैक कैट्स”): आतंक-रोधी। गृह मंत्रालय के अधीन कुल <b>7 CAPF</b>','13 Nov S1 Q125'),
]
AG=[
('IB|IB','<b>Intelligence Bureau</b> (1887): central intelligence agency for <b>internal security</b>: espionage, insurgency, terrorism|<b>आसूचना ब्यूरो</b> (1887): <b>आंतरिक सुरक्षा</b> की केंद्रीय ख़ुफ़िया एजेंसी: जासूसी, उग्रवाद, आतंकवाद','14 Nov S1 Q129'),
('CBI|CBI','<b>Central Bureau of Investigation</b> (1963; DSPE Act 1946): serious crimes with <b>all-India or inter-state</b> reach, corruption|<b>केंद्रीय अन्वेषण ब्यूरो</b> (1963; DSPE अधिनियम 1946): <b>अखिल भारतीय या अंतर-राज्यीय</b> गंभीर अपराध, भ्रष्टाचार','12 Nov S2 Q140'),
('NIA|NIA','<b>National Investigation Agency</b> (Act 2008, after 26/11): India’s <b>central counter-terrorism law enforcement agency</b>|<b>राष्ट्रीय अन्वेषण अभिकरण</b> (अधिनियम 2008, 26/11 के बाद): भारत की <b>केंद्रीय आतंकवाद-रोधी क़ानून प्रवर्तन एजेंसी</b>','17 Nov S3 Q147'),
('SPG|SPG','<b>Special Protection Group</b> (1985; Act 1988): close security of the <b>Prime Minister</b> only (and family living with the PM)|<b>विशेष सुरक्षा दल</b> (1985; अधिनियम 1988): केवल <b>प्रधानमंत्री</b> (और साथ रहने वाले परिवार) की समीपवर्ती सुरक्षा','17 Nov S2 Q149'),
('BPR&D|BPR&D','<b>Bureau of Police Research and Development</b> (<b>1970</b>): studies the <b>needs and problems of the police</b>, modernisation, training|<b>पुलिस अनुसंधान एवं विकास ब्यूरो</b> (<b>1970</b>): <b>पुलिस की ज़रूरतें और समस्याएँ</b>, आधुनिकीकरण, प्रशिक्षण','13 Nov S2 Q135,C 8 Jun S1 Q24'),
('NCRB|NCRB','<b>National Crime Records Bureau</b> (1986): <b>national storehouse of fingerprints</b> of convicts; publishes <b>Crime in India</b>; runs <b>CCTNS</b> (<b>Crime and Criminal Tracking Network and Systems</b>, 2009, a Mission Mode Project of the National e-Governance Plan)|<b>राष्ट्रीय अपराध अभिलेख ब्यूरो</b> (1986): दोषियों के <b>फ़िंगरप्रिंट का राष्ट्रीय भंडार</b>; <b>क्राइम इन इंडिया</b> प्रकाशित; <b>CCTNS</b> (<b>अपराध और अपराधी ट्रैकिंग नेटवर्क और सिस्टम</b>, 2009, राष्ट्रीय ई-शासन योजना का मिशन मोड प्रोजेक्ट) चलाता है','12 Nov S2 Q155,16 Nov S3 Q141'),
('Firsts|पहले','India’s first <b>cyber police station</b>: <b>Bengaluru</b>. UP now has a cyber police station in all 75 districts|भारत का पहला <b>साइबर पुलिस स्टेशन</b>: <b>बेंगलुरु</b>। उ.प्र. में अब सभी 75 ज़िलों में साइबर थाना','*'),
]
UP=[
('UP Police|UP पुलिस','India’s <b>largest</b> State police; HQ now the <b>Signature Building, Gomti Nagar Extension, Lucknow</b> (it was in <b>Prayagraj</b>, the answer in 2019 papers). Emblem shows <b>fish</b>; flag is <b>red and blue</b>|भारत की <b>सबसे बड़ी</b> राज्य पुलिस; मुख्यालय अब <b>सिग्नेचर बिल्डिंग, गोमती नगर विस्तार, लखनऊ</b> (पहले <b>प्रयागराज</b>, 2019 के पेपरों का उत्तर)। प्रतीक चिह्न में <b>मछली</b>; ध्वज <b>लाल और नीला</b>','*'),
('Commissionerates|कमिश्नरेट','Police commissioner with magistrate powers in <b>7</b> districts: <b>Lucknow</b> and <b>Gautam Buddh Nagar</b> (13 Jan 2020); <b>Kanpur</b> and <b>Varanasi</b> (26 Mar 2021); <b>Agra</b>, <b>Ghaziabad</b>, <b>Prayagraj</b> (25 Nov 2022)|<b>7</b> ज़िलों में मजिस्ट्रेट शक्तियों वाले पुलिस आयुक्त: <b>लखनऊ</b> और <b>गौतम बुद्ध नगर</b> (13 जन. 2020); <b>कानपुर</b> और <b>वाराणसी</b> (26 मार्च 2021); <b>आगरा</b>, <b>ग़ाज़ियाबाद</b>, <b>प्रयागराज</b> (25 नवं. 2022)','*'),
('Helplines and units|हेल्पलाइन और इकाइयाँ','<b>UP 112</b> (emergency; earlier UP 100); <b>1090</b> Women Power Line; Mission Shakti (women’s safety, 2020); <b>ATS</b>, with its <b>Special Police Operations Team (SPOT)</b>; STF; PAC (armed police)|<b>UP 112</b> (आपात; पहले UP 100); <b>1090</b> वीमेन पावर लाइन; मिशन शक्ति (महिला सुरक्षा, 2020); <b>ATS</b>, उसकी <b>स्पेशल पुलिस ऑपरेशन्स टीम (SPOT)</b>; STF; PAC (सशस्त्र पुलिस)','17 Nov S1 Q140'),
]
PIL=[
('What PIL is|जनहित याचिका क्या है','A case for the <b>public good</b> filed by anyone, even without personal injury (wider <b>locus standi</b>): in the Supreme Court under <b>Art. 32</b> or a High Court under <b>Art. 226</b>. Rests on <b>social engineering</b>|<b>जनहित</b> में कोई भी व्यक्ति, स्वयं पीड़ित न हो तब भी (व्यापक <b>सुने जाने का अधिकार</b>): सर्वोच्च न्यायालय में <b>अनु. 32</b> या उच्च न्यायालय में <b>अनु. 226</b>। <b>सामाजिक अभियांत्रिकी</b> पर आधारित','12 Nov S3 Q62'),
('Pioneers and first case|अग्रणी और पहला मामला','Pioneered by Justices <b>V.R. Krishna Iyer</b> and <b>P.N. Bhagwati</b>. First recognised in <b>Hussainara Khatoon v. Bihar</b> (1979): undertrials held too long. <b>S.P. Gupta</b> (1981) widened locus standi|न्यायमूर्ति <b>वी.आर. कृष्ण अय्यर</b> और <b>पी.एन. भगवती</b> अग्रणी। पहली बार <b>हुसैनारा ख़ातून बनाम बिहार</b> (1979) में मान्य: लंबे समय से बंद विचाराधीन बंदी। <b>एस.पी. गुप्ता</b> (1981) ने सुने जाने का अधिकार बढ़ाया','02 Dec S1 Q62,15 Mar S2 Q73'),
('Epistolary jurisdiction|पत्र क्षेत्राधिकार','Court treats a <b>letter or postcard</b> as a petition (Sunil Batra, 1980; Bandhua Mukti Morcha, 1984; D.K. Basu, 1997)|न्यायालय <b>पत्र या पोस्टकार्ड</b> को याचिका मानता है (सुनील बत्रा, 1980; बंधुआ मुक्ति मोर्चा, 1984; डी.के. बसु, 1997)','15 Mar S1 Q41'),
('Misuse checked|दुरुपयोग पर रोक','<b>Ashok Kumar Pandey v. West Bengal</b> (2003): no PIL for personal grudge or publicity; <b>Janata Dal v. H.S. Chowdhary</b> (1992); <b>Balwant Singh Chaufal</b> (2010): guidelines for PIL|<b>अशोक कुमार पांडे बनाम पश्चिम बंगाल</b> (2003): निजी द्वेष या प्रचार के लिए PIL नहीं; <b>जनता दल बनाम एच.एस. चौधरी</b> (1992); <b>बलवंत सिंह चौफ़ाल</b> (2010): PIL के दिशानिर्देश','15 Mar S2 Q68'),
('PILs that shaped policing|पुलिस को बदलने वाली PIL','<b>Prakash Singh</b> (2006, police reform); <b>D.K. Basu</b> (1997, arrest rules); <b>Vishaka</b> (1997, workplace harassment); M.C. Mehta (environment)|<b>प्रकाश सिंह</b> (2006, पुलिस सुधार); <b>डी.के. बसु</b> (1997, गिरफ़्तारी नियम); <b>विशाखा</b> (1997, कार्यस्थल उत्पीड़न); एम.सी. मेहता (पर्यावरण)','*'),
]
A=[
('Highest-ranking police officer in UP|उ.प्र. का सर्वोच्च पुलिस अधिकारी','<b>DGP</b>|<b>DGP</b>','14 Mar S1 Q56'),
('Epistolary jurisdiction|पत्र क्षेत्राधिकार','Court acts on <b>letters or postcards</b>|<b>पत्र या पोस्टकार्ड</b> पर न्यायालय की कार्रवाई','15 Mar S1 Q41'),
('PIL not for personal vendetta|निजी बदले के लिए PIL नहीं','<b>Ashok Kumar Pandey v. West Bengal</b>|<b>अशोक कुमार पांडे बनाम पश्चिम बंगाल</b>','15 Mar S2 Q68'),
('First PIL recognised|पहली मान्य PIL','<b>Hussainara Khatoon v. Bihar</b>|<b>हुसैनारा ख़ातून बनाम बिहार</b>','15 Mar S2 Q73'),
]
B=[
('Police-Forces (Restriction of Rights) Act|पुलिस-बल (अधिकारों का निर्बंधन) अधिनियम','<b>1966</b>|<b>1966</b>','20 Nov S1 Q145'),
('First police reform committee after Independence|स्वतंत्रता के बाद पहली पुलिस सुधार समिति','<b>Kerala</b>|<b>केरल</b>','02 Dec S1 Q143'),
('ARC Working Group on Police; National Police Commission|ARC पुलिस कार्यदल; राष्ट्रीय पुलिस आयोग','<b>1966</b>; <b>1977</b>|<b>1966</b>; <b>1977</b>','13 Nov S3 Q137,14 Nov S1 Q150'),
('Committee of January 2000; drafting committee of 2005|जनवरी 2000 की समिति; 2005 की मसौदा समिति','<b>Padmanabhaiah</b>; <b>Soli J. Sorabjee</b>|<b>पद्मनाभैया</b>; <b>सोली जे. सोराबजी</b>','15 Nov S2 Q131,12 Nov S3 Q143'),
('Head of police in UP|उ.प्र. में पुलिस प्रमुख','<b>Director General of Police</b>|<b>पुलिस महानिदेशक</b>','17 Nov S1 Q160'),
('Assistant SP comes from; IPS badges like|सहायक SP किस सेवा से; IPS बैज किस देश जैसे','<b>IPS</b>; <b>United Kingdom</b>|<b>IPS</b>; <b>यूनाइटेड किंगडम</b>','12 Nov S3 Q139,20 Nov S2 Q160'),
('Non-gazetted direct recruitment by; SI direct share in UP; Inspector by promotion|अराजपत्रित सीधी भर्ती; उ.प्र. में SI सीधी भर्ती; इंस्पेक्टर पदोन्नति','<b>State Police Recruitment Board</b>; <b>50%</b>; <b>100%</b>|<b>राज्य पुलिस भर्ती बोर्ड</b>; <b>50%</b>; <b>100%</b>','20 Nov S3 Q126,15 Nov S3 Q132,14 Nov S2 Q124'),
('SVP National Police Academy: city; trains|SVP राष्ट्रीय पुलिस अकादमी: शहर; प्रशिक्षण','<b>Hyderabad</b>; <b>IPS</b>|<b>हैदराबाद</b>; <b>IPS</b>','15 Nov S1 Q148,23 Nov S2 Q146,17 Nov S3 Q145'),
('SCRB; CCTNS|SCRB; CCTNS','<b>State Crime Records Bureau</b>; <b>Crime and Criminal Tracking Network and Systems</b>|<b>राज्य अपराध अभिलेख ब्यूरो</b>; <b>अपराध और अपराधी ट्रैकिंग नेटवर्क और सिस्टम</b>','14 Nov S3 Q154,16 Nov S3 Q141'),
('CAPFs under MHA; largest; RAF; CRPF|गृह मंत्रालय के CAPF; सबसे बड़ा; RAF; CRPF','<b>7</b>; <b>CRPF</b>; <b>Rapid Action Force</b>; <b>Central Reserve Police Force</b>|<b>7</b>; <b>CRPF</b>; <b>द्रुत कार्य बल</b>; <b>केंद्रीय रिज़र्व पुलिस बल</b>','13 Nov S1 Q125,13 Nov S1 Q128,16 Nov S3 Q121,01 Dec S1 Q155'),
('Part of CAPF; guards airports and atomic plants; Nepal-Bhutan border|CAPF का भाग; हवाई अड्डे और परमाणु संयंत्र; नेपाल-भूटान सीमा','<b>BSF</b>; <b>CISF</b>; <b>Sashastra Seema Bal</b>|<b>BSF</b>; <b>CISF</b>; <b>सशस्त्र सीमा बल</b>','16 Nov S3 Q123,15 Nov S1 Q146,17 Nov S2 Q144'),
('Internal security intelligence; all-India crimes; counter-terror agency; PM’s security|आंतरिक सुरक्षा ख़ुफ़िया; अखिल भारतीय अपराध; आतंक-रोधी एजेंसी; PM सुरक्षा','<b>IB</b>; <b>CBI</b>; <b>NIA</b>; <b>SPG</b>|<b>IB</b>; <b>CBI</b>; <b>NIA</b>; <b>SPG</b>','14 Nov S1 Q129,12 Nov S2 Q140,17 Nov S3 Q147,17 Nov S2 Q149'),
('Fingerprint storehouse; police needs and problems|फ़िंगरप्रिंट भंडार; पुलिस की ज़रूरतें और समस्याएँ','<b>NCRB</b>; <b>BPR&D</b>|<b>NCRB</b>; <b>BPR&D</b>','12 Nov S2 Q155,13 Nov S2 Q135'),
('SPOT formed under|SPOT किसके अंतर्गत','<b>Anti-Terror Squad</b> (UP)|<b>आतंकवाद निरोधक दस्ता</b> (उ.प्र.)','17 Nov S1 Q140'),
('PIL rests on; pioneer|PIL का आधार; अग्रणी','<b>Social engineering</b>; <b>V.R. Krishna Iyer</b>|<b>सामाजिक अभियांत्रिकी</b>; <b>वी.आर. कृष्ण अय्यर</b>','12 Nov S3 Q62,02 Dec S1 Q62'),
]
C=[
('BPR&D set up in (Constable 8 June 2026)|BPR&D की स्थापना (कांस्टेबल 8 जून 2026)','<b>1970</b>|<b>1970</b>','C 8 Jun S1 Q24'),
('CoBRA of CRPF stands for (2024)|CRPF का CoBRA (2024)','<b>Commando Battalions for Resolute Action</b>|<b>कमांडो बटालियन फ़ॉर रिज़ॉल्यूट एक्शन</b>',''),
('SVPNPA near; first cyber police station (2018, 2019)|SVPNPA कहाँ; पहला साइबर थाना (2018, 2019)','<b>Hyderabad</b>; <b>Bengaluru</b>|<b>हैदराबाद</b>; <b>बेंगलुरु</b>',''),
('UP Police emblem; flag colours; HQ then (2019)|UP पुलिस प्रतीक; ध्वज रंग; तब मुख्यालय (2019)','<b>Fish</b>; <b>red and blue</b>; <b>Prayagraj</b> (now Lucknow)|<b>मछली</b>; <b>लाल और नीला</b>; <b>प्रयागराज</b> (अब लखनऊ)',''),
('Male Constable PET run; not a selection stage (2019)|पुरुष कांस्टेबल दौड़; चयन का चरण नहीं (2019)','<b>4.8 km in 25 minutes</b>; <b>language test</b>|<b>25 मिनट में 4.8 किमी</b>; <b>भाषा परीक्षा</b>',''),
]
S=dict(
 title='Police Acts, Police System and PIL|पुलिस अधिनियम, पुलिस व्यवस्था और जनहित याचिका',
 constable=True,
 line='UP Police SI and Constable · police laws, reform bodies, forces, UP Police, PIL · 27 SI papers and the Constable papers of 2018 to 2026|UP पुलिस SI और कांस्टेबल · पुलिस क़ानून, सुधार निकाय, बल, UP पुलिस, जनहित याचिका · 27 SI पेपर और 2018 से 2026 के कांस्टेबल पेपर',
 how='<b>Part 1</b> covers police in the Constitution and the police laws, every reform commission and committee with its year, the Prakash Singh directions, ranks and recruitment, the central armed police forces and agencies, the UP Police, and public interest litigation. A tag means a UP Police paper asked that fact. <b>Part 2</b> lists the asked facts one per line, then a trick and a trap. As on <b>21 December 2026</b>.|<b>भाग 1</b> में संविधान में पुलिस और पुलिस क़ानून, हर सुधार आयोग और समिति वर्ष सहित, प्रकाश सिंह निर्देश, पद और भर्ती, केंद्रीय सशस्त्र पुलिस बल और एजेंसियाँ, UP पुलिस, और जनहित याचिका। टैग का अर्थ: यह तथ्य UP पुलिस पेपर में पूछा गया। <b>भाग 2</b> में पूछे गए तथ्य एक-एक पंक्ति में, फिर एक ट्रिक और एक ट्रैप। <b>21 दिसंबर 2026</b> की स्थिति।',
 parts1=[
  ('Police in the Constitution and police laws|संविधान में पुलिस और पुलिस क़ानून',LAW,['pt','rem'],''),
  ('Police reform commissions and committees|पुलिस सुधार आयोग और समितियाँ',REF,['Body|निकाय','Year|वर्ष','Remember|याद रखें'],''),
  ('Prakash Singh directions|प्रकाश सिंह निर्देश',PS,['pt','rem'],''),
  ('Police system, ranks and recruitment|पुलिस व्यवस्था, पद और भर्ती',SYS,['pt','rem'],''),
  ('Central Armed Police Forces|केंद्रीय सशस्त्र पुलिस बल',CAPF,['Force|बल','rem'],'w3'),
  ('Central police agencies|केंद्रीय पुलिस एजेंसियाँ',AG,['Agency|एजेंसी','rem'],'w3'),
  ('UP Police|UP पुलिस',UP,['pt','rem'],''),
  ('Public interest litigation (PIL)|जनहित याचिका (PIL)',PIL,['pt','rem'],''),
 ],
 asked=[('Asked in SI March 2026|SI मार्च 2026 में पूछे गए',A),('Asked in SI 2021|SI 2021 में पूछे गए',B),('Asked in Constable papers|कांस्टेबल पेपरों में पूछे गए',C)],
 trick=('TRICK: REFORM BODIES BY YEAR|ट्रिक: वर्ष से सुधार निकाय','<b>59-66-77-98-2000-03-05</b>: Kerala 1959 → ARC working group 1966 → National Police Commission 1977 (Dharma Vira) → Ribeiro 1998 → Padmanabhaiah Jan 2000 → Malimath report 2003 → Sorabjee 2005. Forces by year: AR 1835, CRPF 1939, ITBP 1962, SSB 1963, BSF 1965, CISF 1969, NSG 1984.|<b>59-66-77-98-2000-03-05</b>: केरल 1959 → ARC कार्यदल 1966 → राष्ट्रीय पुलिस आयोग 1977 (धर्मवीर) → रिबेरो 1998 → पद्मनाभैया जन. 2000 → मलिमथ रिपोर्ट 2003 → सोराबजी 2005। बल वर्ष से: AR 1835, CRPF 1939, ITBP 1962, SSB 1963, BSF 1965, CISF 1969, NSG 1984।'),
 trap=('TRAP|ध्यान दें','Old papers (2019) answer <b>Prayagraj</b> for the UP Police HQ; it is now in <b>Lucknow</b>. <b>CRPF</b> is the largest CAPF, not the BSF. The <b>SPG</b> guards only the Prime Minister; the <b>NSG</b> is the counter-terror force.|पुराने पेपर (2019) में UP पुलिस मुख्यालय का उत्तर <b>प्रयागराज</b>; अब यह <b>लखनऊ</b> में है। सबसे बड़ा CAPF <b>CRPF</b> है, BSF नहीं। <b>SPG</b> केवल प्रधानमंत्री की सुरक्षा करता है; आतंक-रोधी बल <b>NSG</b> है।'),
)
W.make(S,'UP-Police-Police-Acts-System-PIL')
