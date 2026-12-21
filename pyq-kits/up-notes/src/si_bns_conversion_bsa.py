# Sheet: BNS 3 — IPC to BNS, CrPC to BNSS, and the Bharatiya Sakshya Adhiniyam; legal maxims. UP Police SI, English and Hindi. Made 21 Dec 2026.
# Run from pyq-kits/up-notes/src. Builder: lawsheet.py. Numbers as on 21 December 2026.
# Checked: BSA 170 sections, 24 changed, 2 new sections, 6 sub-sections (PIB NIS July 2026); dates of the three laws (PIB 30 Jul 2024);
# 23rd Law Commission chair (LiveLaw, checked by Duet 21 Dec). Conversion numbers from the official comparative tables as known.
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lawsheet as W

HIST=[
('Old codes|पुरानी संहिताएँ','<b>IPC</b> drafted by the <b>First Law Commission</b> (1834) under <b>Lord Macaulay</b>; passed 1860, in force 1 January 1862. Evidence Act 1872 drafted by <b>James Fitzjames Stephen</b>. CrPC 1898, replaced by <b>CrPC 1973</b> (in force 1 April 1974) on the 41st Law Commission report|<b>IPC</b> का प्रारूप <b>पहले विधि आयोग</b> (1834) ने <b>लॉर्ड मैकाले</b> की अध्यक्षता में बनाया; 1860 में पारित, 1 जनवरी 1862 से लागू। साक्ष्य अधिनियम 1872 का प्रारूप <b>जेम्स फ़िट्ज़जेम्स स्टीफ़न</b> ने बनाया। CrPC 1898 की जगह 41वें विधि आयोग की रिपोर्ट पर <b>CrPC 1973</b> (1 अप्रैल 1974 से लागू)','15 Nov S2 Q121,12 Nov S3 Q42'),
('Law Commissions after 1947|1947 के बाद विधि आयोग','First Law Commission of independent India: <b>1955</b>, chair <b>M.C. Setalvad</b>. 23rd Law Commission (to 30 August 2027): chair Justice <b>Dinesh Maheshwari</b> (from 15 April 2025)|स्वतंत्र भारत का पहला विधि आयोग: <b>1955</b>, अध्यक्ष <b>एम.सी. सीतलवाड़</b>। 23वाँ विधि आयोग (30 अगस्त 2027 तक): अध्यक्ष न्यायमूर्ति <b>दिनेश माहेश्वरी</b> (15 अप्रैल 2025 से)','13 Nov S3 Q141'),
('The three new laws|तीन नए क़ानून','Bills introduced <b>11 August 2023</b>, withdrawn, brought again 12 December 2023; passed by Lok Sabha 20 December and Rajya Sabha 21 December; assent <b>25 December 2023</b>; in force <b>1 July 2024</b> (notified 24 February 2024)|विधेयक <b>11 अगस्त 2023</b> को पेश, वापस, फिर 12 दिसंबर 2023 को; लोकसभा 20 दिसंबर और राज्यसभा 21 दिसंबर को पारित; स्वीकृति <b>25 दिसंबर 2023</b>; लागू <b>1 जुलाई 2024</b> (अधिसूचना 24 फ़रवरी 2024)','*'),
('Sizes|आकार','<b>BNS 358</b> (IPC 511) · <b>BNSS 531</b> (CrPC 484) · <b>BSA 170</b> (Evidence Act 167)|<b>BNS 358</b> (IPC 511) · <b>BNSS 531</b> (CrPC 484) · <b>BSA 170</b> (साक्ष्य अधिनियम 167)','*'),
]
IPC=[
('21','2(28)','Public servant|लोक सेवक','16 Nov S3 Q68'),
('34; 149','3(5); 190','Common intention; common object|सामान्य आशय; सामान्य उद्देश्य',''),
('53','4','Kinds of punishment (5 → 6)|दंड के प्रकार (5 → 6)','12 Nov S2 Q125'),
('82; 83; 84','20; 21; 22','Child under 7; 7–12 immature; unsound mind|7 से कम; 7–12 अपरिपक्व; विकृतचित्त',''),
('96–106; 100','34–44; 38','Private defence; when it extends to causing death|निजी प्रतिरक्षा; मृत्यु कारित करने तक कब','13 Nov S1 Q50'),
('107–120; 120B; 511','45–60; 61; 62','Abetment; criminal conspiracy; attempt|दुष्प्रेरण; आपराधिक षड्यंत्र; प्रयत्न',''),
('121; 124A','147; 152','Waging war; sedition → acts endangering sovereignty|युद्ध छेड़ना; राजद्रोह → संप्रभुता को ख़तरा','12 Nov S3 Q75'),
('141; 146–148; 153A','189; 191; 196','Unlawful assembly; rioting; promoting enmity|विधिविरुद्ध जमाव; बलवा; शत्रुता बढ़ाना',''),
('191–193; 201','227–229; 238','False evidence; destroying evidence|मिथ्या साक्ष्य; साक्ष्य मिटाना',''),
('268; 279; 290','270; 281; 292','Public nuisance; rash driving; nuisance fine|लोक न्यूसेंस; उतावलेपन से वाहन; न्यूसेंस जुर्माना','13 Nov S3 Q72,13 Nov S2 Q56'),
('299; 300; 302','100; 101; 103','Culpable homicide; murder; punishment for murder|आपराधिक मानव वध; हत्या; हत्या का दंड',''),
('304; 304A; 304B','105; 106; 80','Homicide not murder; death by negligence; dowry death|हत्या रहित मानव वध; उपेक्षा से मृत्यु; दहेज मृत्यु','20 Nov S2 Q124'),
('306; 307; 309','108; 109; —','Abetment of suicide; attempt to murder; attempt to suicide (dropped)|आत्महत्या का दुष्प्रेरण; हत्या का प्रयत्न; आत्महत्या का प्रयत्न (हटाया)','02 Dec S1 Q144'),
('323; 325; 326A; 326B','115; 117; 124(1); 124(2)','Hurt; grievous hurt; acid attack; throwing acid|उपहति; घोर उपहति; एसिड हमला; एसिड फेंकना','16 Nov S2 Q69'),
('341; 342','126; 127','Wrongful restraint; wrongful confinement|सदोष अवरोध; सदोष परिरोध','02 Dec S1 Q65'),
('354; 354D; 509','74; 78; 79','Outraging modesty; stalking; insulting a woman|लज्जा भंग; पीछा करना; महिला का अपमान',''),
('361–363; 364A','137; 140','Kidnapping; kidnapping for ransom|व्यपहरण; फिरौती हेतु व्यपहरण','20 Nov S1 Q57'),
('370; 375; 376D','143; 63; 70','Trafficking; rape; gang rape|दुर्व्यापार; बलात्कार; सामूहिक बलात्कार','15 Nov S1 Q140'),
('378–379; 383–384; 390–392; 391–395','303; 308; 309; 310','Theft; extortion; robbery; dacoity|चोरी; उद्दापन; लूट; डकैती','17 Nov S3 Q80,15 Nov S3 Q54'),
('405–406; 410–414; 415–420; 419','316; 317; 318; 319','Breach of trust; stolen property; cheating; personation|न्यासभंग; चुराई संपत्ति; छल; प्रतिरूपण','01 Dec S1 Q58'),
('441–448; 463–465; 489A','329–331; 336; 178','Trespass; forgery; counterfeit notes|अतिचार; कूटरचना; जाली नोट',''),
('498A; 499–500; 503–506','85, 86; 356; 351','Cruelty to wife; defamation; criminal intimidation|पत्नी से क्रूरता; मानहानि; आपराधिक अभित्रास',''),
('310–311; 377; 497','—','Thug; unnatural offences; adultery: no section in BNS|ठग; अप्राकृतिक अपराध; जारकर्म: BNS में कोई धारा नहीं','15 Nov S1 Q53,01 Dec S1 Q134,02 Dec S1 Q53,23 Nov S2 Q42'),
]
CRPC=[
('2(o)','2','Officer in charge of a police station|थाने का भारसाधक अधिकारी','16 Nov S2 Q158'),
('6; 29','6; 23','Classes of criminal courts; Magistrates’ sentences|दांडिक न्यायालयों के वर्ग; मजिस्ट्रेट के दंड',''),
('41; 41A; 41B','35; 35(3); 36','Arrest without warrant; notice of appearance; arrest memo|बिना वारंट गिरफ़्तारी; उपस्थिति सूचना; गिरफ़्तारी ज्ञापन',''),
('46(4); 49','43(5); 46','Woman not arrested at night; no more restraint than needed|रात में महिला की गिरफ़्तारी नहीं; अनावश्यक अवरोध नहीं','16 Nov S2 Q155'),
('50; 50A; 54','47; 48; 53','Grounds told; relative informed; medical examination of the arrested|आधार बताना; संबंधी को सूचना; गिरफ़्तार व्यक्ति की चिकित्सा जाँच','15 Mar S2 Q69'),
('57; 58','58; 59','24 hours before a Magistrate; arrests reported to the Magistrate|24 घंटे में मजिस्ट्रेट; गिरफ़्तारी की रिपोर्ट','15 Nov S3 Q138,14 Nov S3 Q136'),
('82; 83','84; 85','Proclamation; attachment|उद्घोषणा; कुर्की',''),
('125; 144; 145','144; 163; 164','Maintenance; urgent nuisance orders; land dispute|भरण-पोषण; तत्काल आदेश; भूमि विवाद','17 Nov S2 Q76,17 Nov S1 Q48'),
('151; 154; 155','170; 173; 174','Preventive arrest; FIR; non-cognisable information|निवारक गिरफ़्तारी; FIR; असंज्ञेय सूचना','12 Nov S2 Q45'),
('156(3); 157; 161','175(3); 176; 180','Magistrate orders investigation; procedure; witness statements|मजिस्ट्रेट का अन्वेषण आदेश; प्रक्रिया; साक्षी बयान','15 Nov S2 Q57'),
('164; 164A; 167','183; 184; 187','Confessions; medical exam of rape victim; custody|संस्वीकृति; बलात्कार पीड़िता की जाँच; अभिरक्षा','20 Nov S2 Q153'),
('172; 173; 174; 176','192; 193; 194; 196','Case diary; police report; inquest; Magistrate’s inquiry into custodial death|केस डायरी; पुलिस रिपोर्ट; मृत्यु-समीक्षा; अभिरक्षा मृत्यु की जाँच','20 Nov S1 Q127,20 Nov S3 Q124'),
('197; 300; 320','218; 337; 359','Sanction for public servants; no second trial; compounding|लोक सेवक पर स्वीकृति; दोबारा विचारण नहीं; शमन',''),
('357A; 357C; 366; 372','396; 397; 407; 413','Victim compensation; free treatment; confirming death sentence; victim’s appeal|पीड़ित प्रतिकर; मुफ़्त उपचार; मृत्युदंड पुष्टि; पीड़ित की अपील','16 Nov S1 Q50,14 Nov S1 Q73'),
('436; 436A; 437; 438; 439','478; 479; 480; 482; 483','Bail: bailable; maximum detention; non-bailable; anticipatory; HC and Sessions|ज़मानत: ज़मानती; अधिकतम निरोध; अज़मानती; अग्रिम; उच्च न्यायालय और सत्र',''),
('460; 482','506; 528','Irregular acts in good faith; High Court’s inherent power|सद्भाव में अनियमित कार्य; उच्च न्यायालय की अंतर्निहित शक्ति','23 Nov S2 Q59'),
('—','356; 398','New: trial in absentia; witness protection scheme|नया: अनुपस्थिति में विचारण; साक्षी संरक्षण योजना','15 Mar S1 Q61,14 Mar S1 Q71'),
]
BSA=[
('BSA in numbers|BSA संख्या में','<b>170 sections</b> (Evidence Act 167); 24 provisions changed, 2 new sections and 6 sub-sections added, 6 provisions dropped|<b>170 धाराएँ</b> (साक्ष्य अधिनियम 167); 24 प्रावधान बदले, 2 नई धाराएँ और 6 उप-धाराएँ जोड़ी, 6 प्रावधान हटाए','*'),
('Electronic evidence|इलेक्ट्रॉनिक साक्ष्य','<b>Electronic and digital records</b> are documents (2) and can be <b>primary evidence</b> (57); certificate for an electronic record, now with a part signed by an expert: <b>63</b> (old <b>65B</b>). Aim: fit evidence law to <b>forensic and digital technology</b>|<b>इलेक्ट्रॉनिक और डिजिटल अभिलेख</b> दस्तावेज़ (2) और <b>प्राथमिक साक्ष्य</b> हो सकते हैं (57); इलेक्ट्रॉनिक अभिलेख का प्रमाणपत्र, अब विशेषज्ञ के हस्ताक्षर वाले भाग सहित: <b>63</b> (पहले <b>65B</b>)। उद्देश्य: साक्ष्य क़ानून को <b>फ़ोरेंसिक और डिजिटल तकनीक</b> से जोड़ना','14 Mar S2 Q44'),
('Chain of custody|अभिरक्षा की श्रृंखला','Record of how evidence was <b>collected, analysed and kept</b> until it reaches court|साक्ष्य कैसे <b>एकत्र, विश्लेषित और सुरक्षित</b> रहा, न्यायालय तक पहुँचने तक का अभिलेख','16 Nov S3 Q52'),
('Confessions|संस्वीकृति','Confession by inducement, threat or promise: not relevant (<b>22</b>, old 24). Confession to a <b>police officer</b>, or in police custody without a Magistrate: not proved against the accused (<b>23</b>, old 25, 26); but a fact <b>discovered</b> from it can be proved (23 proviso, old 27). Co-accused confession (24, old 30)|प्रलोभन, धमकी या वचन से संस्वीकृति: सुसंगत नहीं (<b>22</b>, पहले 24)। <b>पुलिस अधिकारी</b> के सामने, या मजिस्ट्रेट के बिना पुलिस अभिरक्षा में संस्वीकृति: अभियुक्त के विरुद्ध सिद्ध नहीं (<b>23</b>, पहले 25, 26); पर उससे <b>खोजा गया तथ्य</b> सिद्ध हो सकता है (23 परंतुक, पहले 27)। सह-अभियुक्त की संस्वीकृति (24, पहले 30)',''),
('Dying declaration; experts|मृत्युकालिक कथन; विशेषज्ञ','Statement of a person who has died about the cause of death: <b>26</b> (old 32(1)). Opinion of experts: 39 (old 45)|मृत व्यक्ति का अपनी मृत्यु के कारण पर कथन: <b>26</b> (पहले 32(1))। विशेषज्ञ की राय: 39 (पहले 45)',''),
('Burden of proof|सबूत का भार','<b>104</b> (old 101): whoever asserts a fact must <b>prove it</b>; in a criminal case the prosecution proves guilt <b>beyond reasonable doubt</b>|<b>104</b> (पहले 101): जो तथ्य का दावा करे वही <b>सिद्ध करे</b>; आपराधिक मामले में अभियोजन दोष <b>उचित संदेह से परे</b> सिद्ध करे','14 Mar S2 Q44'),
('Presumptions|उपधारणाएँ','Abetment of suicide of a married woman: <b>117</b> (old 113A); <b>dowry death</b>: <b>118</b> (old 113B); court may presume: 119 (old 114); no consent in certain rape cases: 120 (old 114A); <b>estoppel</b>: 121 (old 115)|विवाहिता की आत्महत्या का दुष्प्रेरण: <b>117</b> (पहले 113A); <b>दहेज मृत्यु</b>: <b>118</b> (पहले 113B); न्यायालय उपधारणा कर सकता है: 119 (पहले 114); कुछ बलात्कार मामलों में सम्मति का अभाव: 120 (पहले 114A); <b>विबंध</b>: 121 (पहले 115)',''),
('Witnesses|साक्षी','Who may testify: <b>124</b> (old 118); a witness who cannot speak may give evidence by writing or signs (125, old 119); an <b>accomplice</b> is a competent witness (138, old 133)|कौन गवाही दे सकता है: <b>124</b> (पहले 118); जो बोल न सके वह लिखकर या संकेत से (125, पहले 119); <b>सह-अपराधी</b> सक्षम साक्षी (138, पहले 133)',''),
]
MAX=[
('Mens rea|आपराधिक मनःस्थिति','<b>Actus non facit reum nisi mens sit rea</b>: an act is not guilty unless the mind is guilty. <b>Strict liability</b> offences need no proof of intent; <b>absolute liability</b> for hazardous industries (<b>M.C. Mehta v. Union of India</b>, 1987); <b>polluter pays</b>|<b>Actus non facit reum nisi mens sit rea</b>: दोषी मन के बिना कृत्य अपराध नहीं। <b>कठोर दायित्व</b> अपराधों में आशय का प्रमाण नहीं चाहिए; ख़तरनाक उद्योगों का <b>पूर्ण दायित्व</b> (<b>एम.सी. मेहता बनाम भारत संघ</b>, 1987); <b>प्रदूषक भुगतान</b>','14 Mar S1 Q65,15 Nov S2 Q58,02 Dec S1 Q54'),
('Two asked maxims|दो पूछे गए सूत्र','<b>Ignorantia juris non excusat</b>: ignorance of law is no excuse. <b>Necessitas publica major est quam privata</b>: public need is greater than private need|<b>Ignorantia juris non excusat</b>: क़ानून की अनभिज्ञता क्षम्य नहीं। <b>Necessitas publica major est quam privata</b>: लोक आवश्यकता निजी से बड़ी','14 Nov S3 Q58,13 Nov S1 Q65'),
('Natural justice|नैसर्गिक न्याय','<b>Audi alteram partem</b>: hear the other side. <b>Nemo judex in causa sua</b>: no one is judge in his own case|<b>Audi alteram partem</b>: दूसरे पक्ष को सुनो। <b>Nemo judex in causa sua</b>: कोई अपने मामले में न्यायाधीश नहीं','*'),
('More maxims|अन्य सूत्र','<b>Res judicata</b>: a decided matter is not tried again; double jeopardy barred (Art. 20(2)). <b>Ubi jus ibi remedium</b>: where there is a right there is a remedy. <b>De minimis non curat lex</b>: law ignores trifles (BNS 33). <b>Doli incapax</b>: a child too young for crime (BNS 20). <b>Volenti non fit injuria</b>: no wrong to one who consents. <b>Salus populi suprema lex</b>: people’s welfare is the highest law|<b>Res judicata</b>: निर्णीत मामला दोबारा नहीं; दोहरा दंड वर्जित (अनु. 20(2))। <b>Ubi jus ibi remedium</b>: जहाँ अधिकार, वहाँ उपचार। <b>De minimis non curat lex</b>: क़ानून तुच्छ बातों पर ध्यान नहीं देता (BNS 33)। <b>Doli incapax</b>: अपराध के लिए बहुत छोटा बालक (BNS 20)। <b>Volenti non fit injuria</b>: सहमति देने वाले के प्रति कोई क्षति नहीं। <b>Salus populi suprema lex</b>: जनकल्याण सर्वोच्च विधि','*'),
('Principles|सिद्धांत','<b>Presumption of innocence</b>: innocent until proven guilty. <b>Rule of Law</b>: <b>A.V. Dicey</b> (1885). <b>Judicial activism</b>: term by <b>Arthur Schlesinger Jr.</b> (1947)|<b>निर्दोषता की उपधारणा</b>: दोष सिद्ध होने तक निर्दोष। <b>विधि का शासन</b>: <b>ए.वी. डायसी</b> (1885)। <b>न्यायिक सक्रियता</b>: शब्द <b>आर्थर श्लेसिंगर जूनियर</b> (1947)','20 Nov S1 Q126,16 Nov S1 Q61,20 Nov S2 Q74'),
('Theories of punishment|दंड के सिद्धांत','<b>Deterrent</b> (fear), <b>retributive</b> (pay back), <b>preventive</b> (stop the offender), <b>reformative</b> (correct him), <b>compensatory</b> (make good the victim’s loss: victim compensation)|<b>निवारक</b> (भय), <b>प्रतिशोधात्मक</b> (बदला), <b>निरोधात्मक</b> (अपराधी को रोकना), <b>सुधारात्मक</b> (सुधारना), <b>क्षतिपूर्ति</b> (पीड़ित की हानि की पूर्ति: पीड़ित प्रतिकर)','20 Nov S2 Q64'),
('Reform report|सुधार प्रतिवेदन','<b>Malimath Committee</b> on reforms of the criminal justice system: set up 2000, report <b>2003</b>|आपराधिक न्याय प्रणाली के सुधार पर <b>मलिमथ समिति</b>: गठन 2000, प्रतिवेदन <b>2003</b>','16 Nov S1 Q154'),
]
A=[
('Burden of proof means|सबूत के भार का अर्थ','Proving one’s claim <b>beyond reasonable doubt</b>|अपना दावा <b>उचित संदेह से परे</b> सिद्ध करना','14 Mar S2 Q44'),
('Crime needing no proof of intent|आशय के प्रमाण बिना अपराध','<b>Strict liability</b> offences|<b>कठोर दायित्व</b> वाले अपराध','14 Mar S1 Q65'),
]
B=[
('IPC drafted under|IPC का प्रारूप किसके अधीन','<b>Lord Macaulay</b> (First Law Commission, 1834)|<b>लॉर्ड मैकाले</b> (पहला विधि आयोग, 1834)','15 Nov S2 Q121,12 Nov S3 Q42'),
('First Law Commission of independent India|स्वतंत्र भारत का पहला विधि आयोग','<b>1955</b>|<b>1955</b>','13 Nov S3 Q141'),
('Ignorantia juris non excusat; Necessitas publica major est quam privata|Ignorantia juris non excusat; Necessitas publica major est quam privata','<b>Ignorance of law is no excuse</b>; <b>public need outweighs private</b>|<b>क़ानून की अनभिज्ञता क्षम्य नहीं</b>; <b>लोक आवश्यकता निजी से बड़ी</b>','14 Nov S3 Q58,13 Nov S1 Q65'),
('Presumption of innocence|निर्दोषता की उपधारणा','<b>Innocent until proven guilty</b>|<b>दोष सिद्ध होने तक निर्दोष</b>','20 Nov S1 Q126'),
('Rule of Law; Judicial activism|विधि का शासन; न्यायिक सक्रियता','<b>A.V. Dicey</b>; <b>Arthur Schlesinger Jr.</b>|<b>ए.वी. डायसी</b>; <b>आर्थर श्लेसिंगर जूनियर</b>','16 Nov S1 Q61,20 Nov S2 Q74'),
('Absolute liability case; pollution cost principle|पूर्ण दायित्व का मामला; प्रदूषण लागत सिद्धांत','<b>M.C. Mehta v. Union of India</b>; <b>polluter pays</b>|<b>एम.सी. मेहता बनाम भारत संघ</b>; <b>प्रदूषक भुगतान</b>','15 Nov S2 Q58,02 Dec S1 Q54'),
('Criminal justice reform report, 2003|आपराधिक न्याय सुधार प्रतिवेदन, 2003','<b>Malimath Committee</b>|<b>मलिमथ समिति</b>','16 Nov S1 Q154'),
('Record of how evidence was collected and kept|साक्ष्य कैसे एकत्र और सुरक्षित रहा उसका अभिलेख','<b>Chain of custody</b>|<b>अभिरक्षा की श्रृंखला</b>','16 Nov S3 Q52'),
]
LK=[
('Section 65B of the Evidence Act is now|साक्ष्य अधिनियम की धारा 65B अब','<b>BSA 63</b> (certificate for electronic records)|<b>BSA 63</b> (इलेक्ट्रॉनिक अभिलेख का प्रमाणपत्र)','*'),
('Confession to police; dying declaration (BSA)|पुलिस के सामने संस्वीकृति; मृत्युकालिक कथन (BSA)','<b>23</b>; <b>26</b>|<b>23</b>; <b>26</b>','*'),
('IPC 420; CrPC 154; CrPC 438 in the new laws|नए क़ानूनों में IPC 420; CrPC 154; CrPC 438','<b>BNS 318(4)</b>; <b>BNSS 173</b>; <b>BNSS 482</b>|<b>BNS 318(4)</b>; <b>BNSS 173</b>; <b>BNSS 482</b>','*'),
]
OLDNEW=['Old|पुरानी','New|नई','What|विषय']
S=dict(
 title='BNS 3: IPC to BNS, CrPC to BNSS, BSA and Legal Maxims|BNS 3: IPC से BNS, CrPC से BNSS, BSA और विधिक सूत्र',
 line='UP Police SI · conversion tables and the Bharatiya Sakshya Adhiniyam, 2023 · 27 SI papers (23 of 2021, 4 of March 2026)|UP पुलिस SI · रूपांतरण तालिकाएँ और भारतीय साक्ष्य अधिनियम, 2023 · 27 SI पेपर (2021 के 23, मार्च 2026 के 4)',
 how='<b>Part 1</b> starts with the history of the codes, then two tables that turn old <b>IPC</b> and <b>CrPC</b> numbers into the new <b>BNS</b> and <b>BNSS</b> numbers, then the BSA (evidence), legal maxims and principles. A tag means a UP Police SI paper asked that fact. <b>Part 2</b> lists the asked facts one per line, then a trick and a trap. Numbers as on <b>21 December 2026</b>. Offences and punishments are in BNS 1; procedure in BNS 2.|<b>भाग 1</b> में पहले संहिताओं का इतिहास, फिर दो तालिकाएँ जो पुरानी <b>IPC</b> और <b>CrPC</b> संख्याओं को नई <b>BNS</b> और <b>BNSS</b> संख्याओं में बदलती हैं, फिर BSA (साक्ष्य), विधिक सूत्र और सिद्धांत। टैग का अर्थ: यह तथ्य UP पुलिस SI पेपर में पूछा गया। <b>भाग 2</b> में पूछे गए तथ्य एक-एक पंक्ति में, फिर एक ट्रिक और एक ट्रैप। संख्याएँ <b>21 दिसंबर 2026</b> की स्थिति की। अपराध और दंड BNS 1 में; प्रक्रिया BNS 2 में।',
 parts1=[
  ('From the old codes to the new laws|पुरानी संहिताओं से नए क़ानूनों तक',HIST,['pt','rem'],''),
  ('IPC → BNS|IPC → BNS',IPC,['IPC','BNS','What|विषय'],'cv'),
  ('CrPC → BNSS|CrPC → BNSS',CRPC,['CrPC','BNSS','What|विषय'],'cv'),
  ('Bharatiya Sakshya Adhiniyam (evidence)|भारतीय साक्ष्य अधिनियम (साक्ष्य)',BSA,['pt','rem'],''),
  ('Legal maxims, principles and theories|विधिक सूत्र, सिद्धांत और दंड सिद्धांत',MAX,['pt','rem'],''),
 ],
 asked=[('Asked in SI March 2026|SI मार्च 2026 में पूछे गए',A),('Asked in SI 2021|SI 2021 में पूछे गए',B),('Likely next|आगे संभावित',LK)],
 trick=('TRICK: THREE BIG JUMPS|ट्रिक: तीन बड़े बदलाव','IPC <b>302 → 103</b>, <b>307 → 109</b>, <b>375 → 63</b>, <b>420 → 318</b>. CrPC <b>154 → 173</b> (add 19), <b>438 → 482</b>. Evidence <b>65B → 63</b>, <b>25 → 23</b>, <b>32 → 26</b>. Say them aloud as pairs: “302-103, 307-109, 154-173”.|IPC <b>302 → 103</b>, <b>307 → 109</b>, <b>375 → 63</b>, <b>420 → 318</b>। CrPC <b>154 → 173</b> (19 जोड़ें), <b>438 → 482</b>। साक्ष्य <b>65B → 63</b>, <b>25 → 23</b>, <b>32 → 26</b>। जोड़ों में बोलकर याद करें: “302-103, 307-109, 154-173”।'),
 trap=('TRAP|ध्यान दें','BNSS <b>482</b> is anticipatory bail, but CrPC <b>482</b> was the High Court’s inherent power (now BNSS 528). Likewise BNSS <b>144</b> is maintenance, while CrPC 144 (now BNSS 163) was the urgent order. Same number, different law.|BNSS <b>482</b> अग्रिम ज़मानत है, पर CrPC <b>482</b> उच्च न्यायालय की अंतर्निहित शक्ति थी (अब BNSS 528)। इसी तरह BNSS <b>144</b> भरण-पोषण है, जबकि CrPC 144 (अब BNSS 163) तत्काल आदेश था। संख्या एक, क़ानून अलग।'),
)
W.make(S,'UP-SI-BNS-3-IPC-CrPC-Conversion-BSA')
