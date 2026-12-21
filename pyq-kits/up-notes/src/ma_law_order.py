# Sheet: Mental Aptitude 1 - Public Interest, Law and Order, Crime Control, Rule of Law. UP Police SI and Constable. English and Hindi.
# Made 21 Dec 2026 from the official Mental Aptitude topic list (14 topics; this sheet covers 4). Builder: lawsheet.py.
# Checked: Qaumi Ekta / NFCH facts (PIB), UP 112, Operation Trinetra (July 2023), Operation Conviction (June 2023), UPCOP 27 services (news 2026);
# BNS / BNSS numbers match si_bns_offences.py and si_bnss_procedure.py. Not re-checked: Ram Manohar Lohia (1966) wording, noise rule hours (as known).
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lawsheet as W

ROL=[
('Meaning|अर्थ','<b>Law is supreme</b>. No person and no officer is above the law, and the government can act only with the power the law gives|<b>क़ानून सर्वोपरि है</b>। कोई व्यक्ति या अधिकारी क़ानून से ऊपर नहीं, और सरकार उतना ही कर सकती है जितनी शक्ति क़ानून देता है','*'),
('Who gave it|किसने दिया','<b>A.V. Dicey</b>, in <b>Law of the Constitution</b> (1885). Three parts: <b>supremacy of law</b>, <b>equality before law</b>, rights protected by ordinary courts|<b>ए.वी. डाइसी</b>, पुस्तक <b>लॉ ऑफ़ द कॉन्स्टिट्यूशन</b> (1885)। तीन भाग: <b>विधि की सर्वोच्चता</b>, <b>विधि के समक्ष समता</b>, अधिकारों की रक्षा सामान्य न्यायालयों से','16 Nov S1 Q61'),
('In the Constitution|संविधान में','<b>Art. 14</b>: equality before law and equal protection of laws. <b>Art. 21</b>: life and liberty taken only by procedure established by law. Rule of law is part of the <b>basic structure</b>|<b>अनु. 14</b>: विधि के समक्ष समता और विधियों का समान संरक्षण। <b>अनु. 21</b>: प्राण और स्वतंत्रता केवल विधि द्वारा स्थापित प्रक्रिया से। विधि का शासन <b>मूल ढाँचे</b> का भाग','*'),
('For a police officer|पुलिसकर्मी के लिए','Act only where the law gives power. Treat <b>everyone equally</b>, rich or poor. Write the reason for every arrest. Never punish: <b>only a court can punish</b>|वहीं कार्रवाई जहाँ क़ानून शक्ति देता है। <b>सबसे समान व्यवहार</b>, अमीर हो या ग़रीब। हर गिरफ़्तारी का कारण लिखें। दंड न दें: <b>दंड केवल न्यायालय देता है</b>','*'),
]
PI=[
('Meaning|अर्थ','The good of the <b>general public</b> comes before the gain of one person, one group or the officer himself|<b>आम जनता</b> का हित किसी एक व्यक्ति, समूह या स्वयं अधिकारी के लाभ से पहले','*'),
('Duty of a public servant|लोक सेवक का कर्तव्य','Honest, impartial, on time, no gift or bribe, no misuse of post. Bribery is punished under the <b>Prevention of Corruption Act, 1988</b>|ईमानदार, निष्पक्ष, समय पर, न उपहार न रिश्वत, पद का दुरुपयोग नहीं। रिश्वत पर <b>भ्रष्टाचार निवारण अधिनियम, 1988</b>','*'),
('Public Interest Litigation|जनहित याचिका (PIL)','Any public-spirited person can go to the <b>Supreme Court (Art. 32)</b> or a <b>High Court (Art. 226)</b> for people who cannot. It came by relaxing the rule of <b>locus standi</b>|कोई भी जन-भावना वाला व्यक्ति उन लोगों के लिए <b>सर्वोच्च न्यायालय (अनु. 32)</b> या <b>उच्च न्यायालय (अनु. 226)</b> जा सकता है जो स्वयं नहीं जा सकते। यह <b>लोकस स्टैंडी</b> के नियम में ढील से आई','23 Nov S2 Q41'),
('Right to Information|सूचना का अधिकार','<b>RTI Act, 2005</b>: reply in <b>30 days</b>; in <b>48 hours</b> if life or liberty is at stake. Openness serves public interest|<b>RTI अधिनियम, 2005</b>: उत्तर <b>30 दिन</b> में; जीवन या स्वतंत्रता का मामला हो तो <b>48 घंटे</b> में। पारदर्शिता जनहित में है','*'),
]
LO=[
('Whose subject|किसका विषय','<b>Police</b> and <b>public order</b> are in the <b>State List</b>. The Centre helps with its armed police forces|<b>पुलिस</b> और <b>लोक व्यवस्था</b> <b>राज्य सूची</b> में हैं। केंद्र अपने सशस्त्र पुलिस बलों से सहायता देता है','23 Nov S2 Q142'),
('Three circles|तीन वृत्त','<b>Law and order</b> (largest) → <b>public order</b> → <b>security of the State</b> (smallest). A small fight breaks law and order; a riot breaks public order (Ram Manohar Lohia case, 1966)|<b>क़ानून-व्यवस्था</b> (सबसे बड़ा) → <b>लोक व्यवस्था</b> → <b>राज्य की सुरक्षा</b> (सबसे छोटा)। छोटा झगड़ा क़ानून-व्यवस्था का, दंगा लोक व्यवस्था का मामला (राम मनोहर लोहिया वाद, 1966)','*'),
('Unlawful assembly|विधिविरुद्ध जमाव','<b>BNS 189</b> (IPC 141): <b>5 or more</b> persons with a common unlawful object|<b>BNS 189</b> (IPC 141): <b>5 या अधिक</b> व्यक्ति, समान अवैध उद्देश्य','*'),
('Rioting|बलवा (दंगा)','<b>BNS 191</b> (IPC 146): force or violence by an unlawful assembly. Up to <b>2 years</b>; with a deadly weapon up to <b>5 years</b>|<b>BNS 191</b> (IPC 146): विधिविरुद्ध जमाव द्वारा बल या हिंसा। <b>2 वर्ष</b> तक; घातक हथियार के साथ <b>5 वर्ष</b> तक','*'),
('Affray|दंगा-फ़साद (अफ़्रे)','<b>BNS 194</b> (IPC 159): <b>2 or more</b> persons fighting in a <b>public place</b> and disturbing the peace|<b>BNS 194</b> (IPC 159): <b>2 या अधिक</b> व्यक्ति <b>सार्वजनिक स्थान</b> पर लड़कर शांति भंग करें','*'),
('Prohibitory order|निषेधाज्ञा','<b>BNSS 163</b> (old <b>CrPC 144</b>): by the DM, SDM or an Executive Magistrate. Valid <b>2 months</b>; the State can extend it up to <b>6 months</b>|<b>BNSS 163</b> (पुरानी <b>CrPC 144</b>): DM, SDM या कार्यपालक मजिस्ट्रेट द्वारा। <b>2 माह</b> तक; राज्य <b>6 माह</b> तक बढ़ा सकता है','*'),
('Dispersing a crowd|भीड़ हटाना','<b>BNSS 148</b> (CrPC 129): an Executive Magistrate or the officer in charge of a police station orders it to disperse; then <b>minimum force</b>, after warning|<b>BNSS 148</b> (CrPC 129): कार्यपालक मजिस्ट्रेट या थाना प्रभारी हटने का आदेश देता है; फिर चेतावनी के बाद <b>न्यूनतम बल</b>','*'),
('Preventive arrest|निवारक गिरफ़्तारी','<b>BNSS 170</b> (CrPC 151): to stop a cognisable offence about to happen; not more than <b>24 hours</b> in custody|<b>BNSS 170</b> (CrPC 151): होने वाले संज्ञेय अपराध को रोकने के लिए; अभिरक्षा <b>24 घंटे</b> से अधिक नहीं','*'),
('Bond to keep the peace|शांति बनाए रखने का बंधपत्र','<b>BNSS 126</b> (CrPC 107), before an Executive Magistrate, up to <b>1 year</b>|<b>BNSS 126</b> (CrPC 107), कार्यपालक मजिस्ट्रेट के सामने, <b>1 वर्ष</b> तक','*'),
('Preventive detention|निवारक निरोध','<b>National Security Act, 1980</b>: detention up to <b>12 months</b>|<b>राष्ट्रीय सुरक्षा अधिनियम, 1980</b>: <b>12 माह</b> तक निरोध','*'),
('UP laws|उ.प्र. के क़ानून','<b>Goondas Act, 1970</b> (externment); <b>Gangsters Act, 1986</b>; <b>Recovery of Damages to Public and Private Property Act, 2020</b> (rioters pay for damage)|<b>गुंडा अधिनियम, 1970</b> (ज़िला बदर); <b>गैंगस्टर अधिनियम, 1986</b>; <b>लोक तथा निजी संपत्ति क्षति वसूली अधिनियम, 2020</b> (नुक़सान की वसूली दंगाइयों से)','*'),
('Loudspeakers|लाउडस्पीकर','Not allowed at night, <b>10 pm to 6 am</b> (Noise Pollution Rules, 2000)|रात <b>10 बजे से सुबह 6 बजे</b> तक वर्जित (ध्वनि प्रदूषण नियम, 2000)','*'),
]
CC=[
('Two sides|दो पक्ष','<b>Prevention</b>: beat patrol, intelligence, CCTV, action against known offenders. <b>Detection</b>: quick FIR, scientific investigation, conviction in court|<b>रोकथाम</b>: बीट गश्त, ख़ुफ़िया सूचना, CCTV, ज्ञात अपराधियों पर कार्रवाई। <b>खोज</b>: तुरंत FIR, वैज्ञानिक विवेचना, न्यायालय में सज़ा','*'),
('Cognisable offence|संज्ञेय अपराध','Police can <b>arrest without a warrant</b> and start investigation without a Magistrate’s order. Non-cognisable: the reverse|पुलिस <b>बिना वारंट गिरफ़्तार</b> कर सकती है और मजिस्ट्रेट के आदेश बिना विवेचना शुरू कर सकती है। असंज्ञेय: इसका उलटा','*'),
('FIR|FIR','<b>First Information Report</b>, <b>BNSS 173</b> (CrPC <b>154</b>). <b>Zero FIR</b> at any police station; <b>e-FIR</b> to be signed within <b>3 days</b>; free copy to the informant|<b>प्रथम सूचना रिपोर्ट</b>, <b>BNSS 173</b> (CrPC <b>154</b>)। <b>ज़ीरो FIR</b> किसी भी थाने में; <b>e-FIR</b> पर <b>3 दिन</b> में हस्ताक्षर; सूचना देने वाले को निःशुल्क प्रति','12 Nov S2 Q45,20 Nov S3 Q64'),
('Beat|बीट','The smallest area of policing, given to a <b>beat constable</b> who knows its people and places|पुलिसिंग की सबसे छोटी इकाई, <b>बीट कांस्टेबल</b> के ज़िम्मे, जो वहाँ के लोगों और स्थानों को जानता है','*'),
('Records|अभिलेख','<b>NCRB</b> (National Crime Records Bureau, 1986): fingerprints, <b>Crime in India</b>, prison statistics. <b>CCTNS</b>: Crime and Criminal Tracking Network and Systems|<b>NCRB</b> (राष्ट्रीय अपराध अभिलेख ब्यूरो, 1986): फ़िंगरप्रिंट, <b>क्राइम इन इंडिया</b>, जेल आँकड़े। <b>CCTNS</b>: अपराध और अपराधी ट्रैकिंग नेटवर्क और सिस्टम','12 Nov S2 Q155,23 Nov S2 Q151,14 Nov S2 Q152,16 Nov S3 Q141'),
('Forensic visit|फ़ोरेंसिक जाँच','A forensic expert <b>must</b> visit the scene for offences punishable with <b>7 years or more</b> (BNSS 176)|<b>7 वर्ष या अधिक</b> दंड वाले अपराधों में फ़ोरेंसिक विशेषज्ञ का घटनास्थल पर जाना <b>अनिवार्य</b> (BNSS 176)','*'),
('New offences in BNS|BNS के नए अपराध','<b>Organised crime</b> (111); <b>petty organised crime</b> (112); <b>mob lynching</b>, murder by 5 or more on grounds like caste or community (103(2))|<b>संगठित अपराध</b> (111); <b>छोटा संगठित अपराध</b> (112); <b>मॉब लिंचिंग</b>, जाति या समुदाय जैसे आधार पर 5 या अधिक द्वारा हत्या (103(2))','*'),
('Helplines|हेल्पलाइन','<b>112</b> emergency; <b>1090</b> Women Power Line; <b>1930</b> cyber fraud; <b>1098</b> child; <b>181</b> women; <b>101</b> fire; <b>108</b> ambulance|<b>112</b> आपात; <b>1090</b> वीमेन पावर लाइन; <b>1930</b> साइबर ठगी; <b>1098</b> बाल; <b>181</b> महिला; <b>101</b> अग्निशमन; <b>108</b> एंबुलेंस','*'),
('UP steps|उ.प्र. के क़दम','<b>Operation Trinetra</b> (July 2023): CCTV cameras with public help. <b>Operation Conviction</b> (June 2023): quick trial and conviction in serious cases. <b>UPCOP</b> app: e-FIR and 27 services|<b>ऑपरेशन त्रिनेत्र</b> (जुलाई 2023): जन सहयोग से CCTV कैमरे। <b>ऑपरेशन कन्विक्शन</b> (जून 2023): गंभीर मामलों में शीघ्र विचारण और सज़ा। <b>UPCOP</b> ऐप: e-FIR और 27 सेवाएँ','*'),
('Community policing|सामुदायिक पुलिसिंग','Police and public as <b>partners</b>: peace committees, village and mohalla watch, school visits|पुलिस और जनता <b>साझेदार</b>: शांति समितियाँ, ग्राम और मोहल्ला निगरानी, विद्यालय भ्रमण','*'),
]
A=[
('Concept of Rule of Law given by|विधि के शासन की अवधारणा किसने दी','<b>A.V. Dicey</b>|<b>ए.वी. डाइसी</b>','16 Nov S1 Q61'),
('Police and public order are in|पुलिस और लोक व्यवस्था किस सूची में','<b>State List</b>|<b>राज्य सूची</b>','23 Nov S2 Q142'),
('PIL came by relaxing the rule of|PIL किस नियम में ढील से आई','<b>Locus standi</b>|<b>लोकस स्टैंडी</b>','23 Nov S2 Q41'),
('FIR: full form; old CrPC section|FIR: पूरा नाम; पुरानी CrPC धारा','<b>First Information Report</b>; <b>154</b> (now BNSS 173)|<b>फ़र्स्ट इन्फ़ॉर्मेशन रिपोर्ट</b>; <b>154</b> (अब BNSS 173)','20 Nov S3 Q64,12 Nov S2 Q45'),
('Fingerprint records and prison statistics kept by|फ़िंगरप्रिंट अभिलेख और जेल आँकड़े कौन रखता है','<b>NCRB</b>|<b>NCRB</b>','12 Nov S2 Q155,14 Nov S2 Q152,23 Nov S2 Q151'),
('CCTNS stands for|CCTNS का पूरा नाम','<b>Crime and Criminal Tracking Network and Systems</b>|<b>क्राइम एंड क्रिमिनल ट्रैकिंग नेटवर्क एंड सिस्टम्स</b>','16 Nov S3 Q141'),
('First State to set up a police reforms committee|पुलिस सुधार समिति बनाने वाला पहला राज्य','<b>Kerala</b>|<b>केरल</b>','02 Dec S1 Q143'),
]
B=[
('CrPC 144 is now|CrPC 144 अब','<b>BNSS 163</b>|<b>BNSS 163</b>','*'),
('Least number for an unlawful assembly; for an affray|विधिविरुद्ध जमाव के लिए न्यूनतम संख्या; अफ़्रे के लिए','<b>5</b>; <b>2</b>|<b>5</b>; <b>2</b>','*'),
('Mob lynching section in BNS|BNS में मॉब लिंचिंग की धारा','<b>103(2)</b>|<b>103(2)</b>','*'),
('Cyber fraud helpline|साइबर ठगी हेल्पलाइन','<b>1930</b>|<b>1930</b>','*'),
('Who can punish an offender|अपराधी को दंड कौन दे सकता है','Only a <b>court</b>|केवल <b>न्यायालय</b>','*'),
]
S=dict(
 title='Mental Aptitude 1: Public Interest, Law and Order, Crime Control, Rule of Law|मानसिक अभिरुचि 1: जनहित, क़ानून-व्यवस्था, अपराध नियंत्रण, विधि का शासन',
 line='UP Police SI and Constable · Mental Aptitude Test|UP पुलिस SI और कांस्टेबल · मानसिक अभिरुचि परीक्षा',
 how='These are 4 of the 14 official Mental Aptitude topics. <b>Part 1</b> gives each idea in one line, with the section number where a law is involved. <b>Part 2</b> lists the facts already asked, then the likely ones. As on <b>21 December 2026</b>.|ये मानसिक अभिरुचि के 14 आधिकारिक विषयों में से 4 हैं। <b>भाग 1</b> में हर बात एक पंक्ति में, जहाँ क़ानून है वहाँ धारा के साथ। <b>भाग 2</b> में पहले पूछे गए तथ्य, फिर संभावित। स्थिति <b>21 दिसंबर 2026</b> की।',
 parts1=[
  ('Rule of Law|विधि का शासन',ROL,['pt','rem'],'w3'),
  ('Public Interest|जनहित',PI,['pt','rem'],'w3'),
  ('Law and Order|क़ानून-व्यवस्था',LO,['pt','rem'],'w3'),
  ('Crime Control|अपराध नियंत्रण',CC,['pt','rem'],'w3')],
 asked=[('Asked in SI papers|SI पेपरों में पूछे गए',A),('Likely next|संभावित',B)],
 trick=('Trick: 5, 2, 163|ट्रिक: 5, 2, 163','Unlawful assembly needs <b>5</b>. Affray needs <b>2</b>. The old Section 144 is now <b>163</b>. In any situation the order is: <b>save life → stop the offence → inform seniors → write it down</b>.|विधिविरुद्ध जमाव के लिए <b>5</b>। अफ़्रे के लिए <b>2</b>। पुरानी धारा 144 अब <b>163</b>। हर स्थिति में क्रम: <b>जान बचाओ → अपराध रोको → वरिष्ठ को सूचना → लिखित में दर्ज</b>।'),
 trap=('Trap|सावधान','“Police and public order” are State subjects, but the <b>CRPF, BSF and CISF are Union forces</b>. And an option where the policeman himself punishes the offender is <b>always wrong</b>.|“पुलिस और लोक व्यवस्था” राज्य के विषय हैं, पर <b>CRPF, BSF और CISF संघ के बल</b> हैं। और जिस विकल्प में पुलिसकर्मी स्वयं अपराधी को दंड दे, वह <b>हमेशा ग़लत</b> है।'),
 constable=True)
W.make(S,'UP-Police-Mental-Aptitude-1-Law-Order-Rule-of-Law')
