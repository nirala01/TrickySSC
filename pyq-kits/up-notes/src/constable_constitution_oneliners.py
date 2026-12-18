import core,re
from core import *
core.CSS+='tbody tr:nth-child(-n+2),tbody tr:nth-last-child(2){break-after:avoid}thead{break-after:avoid}p.rule:has(+table){break-after:avoid}'
core.CSS+='.tight th,.tight td{padding:1.8px 7px!important}'
# Sheet 1: Constitution one-liners for UP Police Constable (Hindi and English). Facts only from the 12 corrected chapters.
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
_t=core.tag
# a Constable sheet: papers of other UP Police exams show only "asked"; Constable papers keep their date
plain=lambda x,l: re.sub(r'<span class="tg [ab]">.*?</span>','<span class="tg a">'+('पूछा गया' if l=='hi' else 'Asked')+'</span>',x)
def tag(r,l,c=''):
    if r=='*': return '<span class="tg l">संभावित</span>'
    return plain(_t(r,l,c),l)
R=lambda D:[[a,b,tag(r,'hi',a)] for a,b,r in D]
H=['विषय','एक पंक्ति में','PYQ']

# A. Asked in UP Constable, June 2026 (green)
A=[('प्रधानमंत्री की नियुक्ति','राष्ट्रपति करता है, <b>अनु. 75(1)</b>; प्रायः लोकसभा में बहुमत दल का नेता','13 Nov S1 Q49,17 Nov S2 Q69,C 8 Jun S1 Q26'),
('गिरफ़्तारी और हिरासत से संरक्षण','<b>अनु. 22</b>: आधार बताना, पसंद का वकील, <b>24 घंटे</b> में निकटतम मजिस्ट्रेट के सामने','14 Nov S3 Q129,15 Nov S3 Q138,20 Nov S3 Q142,02 Dec S1 Q122,C 9 Jun S1 Q7'),
('मुख्य चुनाव आयुक्त की नियुक्ति','<b>राष्ट्रपति</b> नियुक्त करता है; चुनाव आयुक्तों को हटाता भी राष्ट्रपति है','13 Nov S1 Q72,20 Nov S2 Q54,C 9 Jun S2 Q115'),
('राष्ट्रपति, राज्यपाल, न्यायाधीशों के वेतन','<b>दूसरी अनुसूची</b>','15 Nov S3 Q57,C 10 Jun S2 Q105'),
('प्रस्तावना में “बंधुता”','<b>व्यक्ति की गरिमा</b> और <b>राष्ट्र की एकता और अखंडता</b> सुनिश्चित करती है','15 Nov S1 Q65,C 9 Jun S1 Q19'),
('राज्यसभा में राज्यों की सीटें','<b>चौथी अनुसूची</b>, जनसंख्या के आधार पर','C 8 Jun S1 Q29'),
('राज्यपाल की न्यूनतम आयु','<b>35 वर्ष</b> (अनु. 157)','C 8 Jun S2 Q61'),
('संविधान दिवस','<b>26 नवंबर</b>: 1949 में इसी दिन संविधान अंगीकृत; 2015 से संविधान दिवस','14 Nov S2 Q47,C 9 Jun S1 Q6'),
('जम्मू-कश्मीर का विशेष दर्जा','<b>अनु. 370</b>; अगस्त 2019 में समाप्त, सर्वोच्च न्यायालय ने 11 दिसंबर 2023 को सही ठहराया','C 8 Jun S2 Q85'),
('विधानसभा में आंग्ल-भारतीय','<b>अनु. 333</b>: राज्यपाल एक सदस्य मनोनीत कर सकता था; जनवरी 2020 में समाप्त (104वाँ संशोधन)','C 9 Jun S2 Q112'),
('नागरिकता पर क़ानून बनाने का अधिकार','<b>अनु. 11</b>: संसद (नागरिकता अधिनियम, 1955)','C 10 Jun S2 Q96'),
('भाग IX-B','<b>सहकारी समितियाँ</b> (97वाँ संशोधन, 2011)','C 10 Jun S1 Q88'),
('सबसे ऊँची GST दर','<b>40%</b> (विलासिता और हानिकारक वस्तुएँ), 22 सितंबर 2025 से; मुख्य दरें 5% और 18%','C 8 Jun S1 Q48'),
('UCC विधेयक 2026 पारित करने वाला राज्य','<b>गुजरात</b> (दूसरा राज्य): विधानसभा ने 24 मार्च 2026 को पारित किया, राष्ट्रपति की स्वीकृति 17 सितंबर 2026 (लागू होने की तिथि अलग से तय होगी)। पहला राज्य उत्तराखंड (27 जनवरी 2025 से लागू)','C 8 Jun S1 Q23')]

# B. Asked in other UP Police papers, grouped
B1=[('संविधान सभा की पहली बैठक','<b>9 दिसंबर 1946</b>; अस्थायी अध्यक्ष डॉ. सच्चिदानंद सिन्हा','16 Nov S3 Q47'),
('संविधान लागू','<b>26 जनवरी 1950</b> (26 जनवरी 1930 पूर्ण स्वराज दिवस था)','15 Mar S2 Q74'),
('प्रस्तावना में संशोधन','केवल एक बार: <b>42वाँ (1976)</b>, “समाजवादी, पंथनिरपेक्ष, अखंडता” जुड़े','16 Nov S1 Q44,15 Nov S3 Q55,12 Nov S3 Q53,02 Dec S1 Q50'),
('“संविधान का हृदय और आत्मा”','<b>अनु. 32</b> (संवैधानिक उपचार), डॉ. अंबेडकर ने कहा','14 Mar S1 Q48,14 Nov S2 Q144'),
('मौलिक अधिकार, न्यायिक पुनर्विलोकन','<b>अमेरिका</b> से','14 Nov S2 Q79,20 Nov S3 Q43'),
('मज़बूत केंद्र वाला संघ','<b>कनाडा</b> से (केंद्र को अवशिष्ट शक्ति भी)','15 Nov S2 Q60,20 Nov S1 Q67'),
('स्वतंत्रता, समता, बंधुता','<b>फ्रांसीसी क्रांति</b> (फ्रांस) से','17 Nov S2 Q42'),
('मॉन्टेग्यू-चेम्सफ़ोर्ड सुधार','<b>भारत सरकार अधिनियम, 1919</b>: केंद्र में अध्यक्ष-उपाध्यक्ष पद; लोक सेवा आयोग (1926)','15 Nov S1 Q58,16 Nov S1 Q64,16 Nov S2 Q61'),
('संघीय न्यायालय','<b>1937</b> में बना (भारत सरकार अधिनियम, 1935; इसका अनुदेश-पत्र नीति निदेशक तत्व बना)','01 Dec S1 Q61,14 Nov S3 Q70'),
('नौवीं अनुसूची','<b>पहला संशोधन, 1951</b>; अनु. 31A और 31B भी इसी से जुड़े','16 Nov S3 Q72,17 Nov S3 Q44,20 Nov S1 Q80'),
('दसवीं अनुसूची','<b>दल-बदल</b> (52वाँ संशोधन, 1985); फ़ैसला सदन का पीठासीन अधिकारी करता है','13 Nov S1 Q78,13 Nov S3 Q77,23 Nov S2 Q55'),
('ग्यारहवीं अनुसूची','<b>पंचायतें, 29 विषय</b> (जैसे गौण वनोपज), 73वाँ संशोधन','13 Nov S3 Q69,16 Nov S1 Q76,16 Nov S3 Q79,17 Nov S3 Q132,17 Nov S3 Q55'),
('बारहवीं अनुसूची','<b>नगरपालिकाएँ, 18 विषय</b>, 74वाँ संशोधन','14 Nov S1 Q51,16 Nov S1 Q80')]
B2=[('मौलिक अधिकार','<b>भाग III</b>, अनु. 12–35','17 Nov S2 Q60,20 Nov S2 Q52'),
('अनु. 14','<b>विधि के समक्ष समता</b> (ब्रिटेन से)','15 Nov S3 Q144,17 Nov S1 Q67'),
('अनु. 17','<b>अस्पृश्यता का अंत</b>','14 Mar S2 Q52,15 Nov S1 Q128'),
('अनु. 19','छह स्वतंत्रताएँ, <b>केवल नागरिकों</b> को: वाक् और अभिव्यक्ति, सभा 19(1)(b), कहीं भी निवास आदि','12 Nov S2 Q51,15 Nov S1 Q44,17 Nov S1 Q137'),
('अनु. 20','<b>दोहरा दंड</b> नहीं 20(2); स्वयं के विरुद्ध गवाही नहीं 20(3)','13 Nov S1 Q71,16 Nov S2 Q134'),
('अनु. 21','जीवन और स्वतंत्रता; <b>सोने का अधिकार</b> भी इसमें','15 Mar S2 Q79'),
('अनु. 21A','<b>6–14 वर्ष</b> मुफ़्त और अनिवार्य शिक्षा (86वाँ संशोधन, 2002)','12 Nov S2 Q66,15 Mar S1 Q59,15 Nov S2 Q49,16 Nov S1 Q58,20 Nov S3 Q56'),
('अनु. 23–24','<b>शोषण के विरुद्ध</b> अधिकार; 14 वर्ष से कम आयु का बच्चा कारखाने या खदान में नहीं','15 Mar S1 Q70,13 Nov S2 Q51,14 Nov S1 Q59'),
('अनु. 25','<b>अंतःकरण</b> की स्वतंत्रता; धर्म मानने, आचरण और <b>प्रचार</b> का अधिकार','01 Dec S1 Q78,16 Nov S2 Q156,20 Nov S3 Q48'),
('अनु. 30','<b>अल्पसंख्यकों</b> को शिक्षा संस्थान बनाने और चलाने का अधिकार','16 Nov S2 Q76,17 Nov S3 Q56,20 Nov S2 Q128'),
('अनु. 33','सशस्त्र बलों और पुलिस के अधिकार सीमित: <b>केवल संसद</b>','16 Nov S3 Q70,20 Nov S2 Q44'),
('अनु. 226','<b>उच्च न्यायालय</b> की रिट','12 Nov S3 Q69,20 Nov S2 Q42'),
('अनु. 300A','<b>संपत्ति का अधिकार</b>: अब केवल क़ानूनी अधिकार (44वाँ, 1978)','02 Dec S1 Q64,13 Nov S2 Q59,16 Nov S3 Q42'),
('अनु. 39A','समान न्याय और <b>मुफ़्त क़ानूनी सहायता</b>','14 Nov S2 Q64,17 Nov S2 Q67'),
('अनु. 39(d)','<b>समान काम, समान वेतन</b> (समान पारिश्रमिक अधिनियम, 1976)','17 Nov S1 Q138,17 Nov S3 Q144'),
('अनु. 42','काम की न्यायसंगत दशाएँ और <b>प्रसूति सहायता</b>','16 Nov S2 Q53,17 Nov S3 Q151'),
('अनु. 45','6 वर्ष तक के बच्चों की <b>प्रारंभिक देखभाल</b> और शिक्षा (86वें संशोधन से बदला)','12 Nov S3 Q137,16 Nov S1 Q58'),
('अनु. 48A','<b>पर्यावरण</b>, वन और वन्यजीवों की रक्षा (42वाँ संशोधन)। इसी संशोधन से वन और वन्यजीव राज्य सूची से <b>समवर्ती सूची</b> में आए','13 Nov S1 Q43,14 Mar S2 Q71,15 Nov S3 Q63'),
('अनु. 51','<b>अंतरराष्ट्रीय शांति</b> और सुरक्षा (भाग IV, नीति निदेशक तत्व)','13 Nov S2 Q127,15 Nov S2 Q42'),
('मौलिक कर्तव्य','<b>1976</b> में 42वें संशोधन से, अनु. 51A','12 Nov S3 Q59,17 Nov S2 Q131,17 Nov S2 Q68')]
B3=[('सशस्त्र बलों का सर्वोच्च सेनापति','<b>राष्ट्रपति</b>','20 Nov S1 Q146'),
('राष्ट्रपति का पद खाली','<b>6 महीने</b> में नया राष्ट्रपति (अनु. 62)','14 Mar S1 Q52'),
('राष्ट्रपति त्यागपत्र देता है','<b>उपराष्ट्रपति</b> को','15 Mar S2 Q70'),
('उपराष्ट्रपति को हटाना','शुरुआत <b>केवल राज्यसभा</b> से','15 Mar S2 Q58'),
('अध्यादेश (अनु. 123)','संसद की दोबारा बैठक से <b>6 सप्ताह</b> में मंज़ूरी','14 Mar S1 Q68'),
('पहले प्रधानमंत्री','<b>जवाहरलाल नेहरू</b> (1947 से 1964)','15 Mar S1 Q58'),
('महान्यायवादी','<b>अनु. 76</b>: देश का सबसे बड़ा विधि अधिकारी; राष्ट्रपति नियुक्त करता है और वेतन भी तय करता है','13 Nov S1 Q54,13 Nov S3 Q56,16 Nov S2 Q58'),
('महाधिवक्ता','<b>अनु. 165</b>; राज्य सरकार का क़ानूनी सलाहकार; राज्यपाल नियुक्त करता और हटाता है; विधानमंडल में बोल सकता है (अनु. 177)','13 Nov S2 Q139,14 Nov S1 Q66,14 Nov S2 Q70,16 Nov S2 Q70'),
('मंत्रिपरिषद उत्तरदायी (राज्य)','<b>विधानसभा</b> के प्रति (अनु. 164)','14 Mar S2 Q66'),
('मंत्रिपरिषद का आकार','सदन का अधिकतम <b>15%</b> (91वाँ संशोधन)','12 Nov S3 Q61'),
('उ.प्र. के पहले राज्यपाल','<b>सरोजिनी नायडू</b> (1947–1949), भारत की पहली महिला राज्यपाल','14 Nov S2 Q56,15 Nov S2 Q76'),
('लोकसभा का कार्यकाल','<b>5 वर्ष</b> (अनु. 83); राज्यसभा सदस्य 6 वर्ष','14 Mar S1 Q54,16 Nov S1 Q69'),
('लोकसभा सदस्य की न्यूनतम आयु','<b>25 वर्ष</b> (राज्यसभा 30)','12 Nov S2 Q41,14 Nov S1 Q45'),
('लोकसभा की गणपूर्ति','दसवाँ भाग: <b>55 सदस्य</b> (राज्यसभा 25)','15 Nov S3 Q73,17 Nov S3 Q79'),
('धन विधेयक','केवल <b>लोकसभा</b> में पेश (अनु. 109); राज्यसभा 14 दिन में लौटाती है','01 Dec S1 Q64,15 Mar S2 Q55'),
('विधान परिषद बनाना या हटाना','<b>संसद</b> (अनु. 169)','14 Nov S1 Q71,20 Nov S2 Q51'),
('उ.प्र. विधानसभा','<b>403</b> निर्वाचित सीटें; पहले <b>1</b> आंग्ल-भारतीय मनोनीत होता था','14 Nov S3 Q61,16 Nov S2 Q79'),
('नीति आयोग','<b>2015</b>; अध्यक्ष प्रधानमंत्री','01 Dec S1 Q54,02 Dec S1 Q60,12 Nov S3 Q52')]
B4=[('संविधान का अंतिम व्याख्याता','<b>सर्वोच्च न्यायालय</b>','12 Nov S3 Q147,15 Mar S1 Q66'),
('पहला उच्च न्यायालय','<b>कलकत्ता</b>, 1862','14 Nov S3 Q59,17 Nov S2 Q143'),
('इलाहाबाद उच्च न्यायालय','<b>चौथा</b> उच्च न्यायालय: 1866 में आगरा में बना, 1869 में इलाहाबाद आया','16 Nov S2 Q72,17 Nov S1 Q42,17 Nov S2 Q75'),
('अनु. 235','निचली अदालतों पर <b>उच्च न्यायालय</b> का नियंत्रण','14 Mar S1 Q42'),
('सांसद या विधायक की चुनाव याचिका','<b>उच्च न्यायालय</b> में','15 Mar S1 Q62'),
('पहला PIL मामला','<b>हुसैनारा ख़ातून</b> (1979): शीघ्र सुनवाई, मुफ़्त क़ानूनी सहायता','12 Nov S3 Q76,15 Nov S3 Q58,15 Mar S2 Q73'),
('केशवानंद भारती (1973)','संसद संविधान बदल सकती है, <b>मूल ढाँचा</b> नहीं; प्रस्तावना संविधान का भाग','14 Mar S1 Q45,14 Nov S1 Q67'),
('अरुणा शानबाग (2011)','<b>निष्क्रिय इच्छामृत्यु</b>','02 Dec S1 Q75,14 Nov S1 Q156'),
('श्रेया सिंघल (2015)','IT अधिनियम की <b>धारा 66A</b> रद्द','01 Dec S1 Q63,14 Mar S1 Q78,16 Nov S1 Q66'),
('के. एस. पुट्टास्वामी (2017)','<b>निजता का अधिकार</b>, अनु. 21','01 Dec S1 Q45,16 Nov S3 Q78'),
('राष्ट्रीय हरित अधिकरण (NGT)','<b>2010</b>; राज्य प्रदूषण नियंत्रण बोर्ड के आदेश के विरुद्ध यहीं अपील','14 Mar S1 Q44,14 Nov S2 Q73,20 Nov S3 Q70')]
B5=[('73वाँ संशोधन (1992)','<b>पंचायतें</b>: भाग IX, महिलाओं को एक-तिहाई सीटें','12 Nov S3 Q131,12 Nov S3 Q135,13 Nov S1 Q57,13 Nov S3 Q69,15 Mar S2 Q67'),
('74वाँ संशोधन (1992)','<b>नगरपालिकाएँ</b>: भाग IX-A (18 अनुच्छेद); लागू 1 जून 1993','01 Dec S1 Q49,12 Nov S2 Q48,15 Nov S2 Q55,16 Nov S2 Q45,17 Nov S2 Q66'),
('ग्राम सभा','<b>अनु. 243A</b>','14 Nov S3 Q42,15 Mar S2 Q42'),
('पंचायत चुनाव','<b>अनु. 243K</b>: राज्य निर्वाचन आयोग; आयुक्त को राज्यपाल नियुक्त करता है','02 Dec S1 Q72,20 Nov S1 Q71'),
('97वाँ संशोधन (2011)','<b>सहकारी समितियाँ</b>: बनाने का अधिकार अनु. 19(1)(c), बढ़ावा अनु. 43B, भाग IX-B; विषय राज्य सूची में','12 Nov S2 Q78,13 Nov S3 Q54,16 Nov S2 Q57,23 Nov S2 Q74'),
('अवशिष्ट शक्ति','<b>संसद</b> (अनु. 248); विचार कनाडा से','14 Mar S2 Q65,15 Nov S2 Q60'),
('पुलिस','<b>राज्य सूची</b>','12 Nov S3 Q47,13 Nov S2 Q147,23 Nov S2 Q142'),
('वित्त आयोग','<b>अनु. 280</b>; राष्ट्रपति गठित करता है','15 Nov S1 Q49,20 Nov S3 Q74'),
('GST परिषद','<b>अनु. 279A</b>; केंद्र के पास एक-तिहाई मत','15 Nov S1 Q61,16 Nov S2 Q47'),
('राष्ट्रीय आपातकाल','<b>अनु. 352</b>; राष्ट्रपति घोषित करता है; पहली बार 1962','12 Nov S2 Q68,13 Nov S1 Q135,17 Nov S2 Q49'),
('राष्ट्रपति शासन','<b>अनु. 356</b>; एक बार में 6 महीने; राज्य राज्यपाल चलाता है','13 Nov S2 Q77,14 Mar S1 Q58,14 Mar S2 Q63,14 Mar S2 Q78'),
('वित्तीय आपातकाल','<b>अनु. 360</b>; 2 महीने में संसद की मंज़ूरी; अब तक कभी नहीं लगा','15 Mar S1 Q80,20 Nov S1 Q74'),
('अखिल भारतीय सेवाएँ','भाग XIV; केवल <b>तीन</b>: IAS, IPS, भारतीय वन सेवा (भारतीय राजस्व सेवा नहीं)','02 Dec S1 Q42,02 Dec S1 Q45,15 Mar S1 Q56'),
('चुनाव आयोग','<b>अनु. 324</b>; राष्ट्रपति, संसद और विधानसभा के चुनाव कराता है','13 Nov S2 Q43,15 Mar S1 Q53,15 Nov S1 Q59,15 Nov S2 Q41,15 Nov S3 Q64'),
('वयस्क मताधिकार','<b>अनु. 326</b>; मतदान आयु 21 से 18 (61वाँ, 1988)','01 Dec S1 Q79,02 Dec S1 Q48,20 Nov S1 Q61'),
('UPSC अध्यक्ष और सदस्य','नियुक्ति और हटाना, दोनों <b>राष्ट्रपति</b> करता है','02 Dec S1 Q43,15 Nov S3 Q65'),
('केंद्रीय सतर्कता आयोग','<b>के. संथानम समिति</b> की सिफ़ारिश पर (1964); आयुक्त को राष्ट्रपति नियुक्त करता है','01 Dec S1 Q154,15 Nov S3 Q75,16 Nov S1 Q129,20 Nov S3 Q46'),
('उत्तराखंड','<b>27वाँ</b> राज्य, 9 नवंबर 2000, उ.प्र. के <b>13 ज़िलों</b> से','15 Nov S3 Q53,17 Nov S3 Q43,12 Nov S2 Q67,16 Nov S3 Q61'),
('संयुक्त प्रांत से उत्तर प्रदेश','<b>24 जनवरी 1950</b>','13 Nov S3 Q50,16 Nov S1 Q54')]

# C. Likely (purple): from the chapters, not yet asked
C=[('भाग IV','<b>नीति निदेशक तत्व</b>, अनु. 36–51; विचार आयरलैंड से','*'),
('नया राज्य, सीमा या नाम','<b>अनु. 3</b>: संसद साधारण क़ानून से','*'),
('क्षमादान','राष्ट्रपति, <b>अनु. 72</b>; राज्यपाल, अनु. 161','*'),
('लोकसभा भंग','<b>राष्ट्रपति</b> (अनु. 85), प्रधानमंत्री की सलाह पर','*'),
('हस्तलिखित प्रति','अंग्रेज़ी सुलेख <b>प्रेम बिहारी नारायण रायज़ादा</b>; 24 जनवरी 1950 को 284 हस्ताक्षर, इनमें 15 महिलाएँ','*'),
('आज का संविधान','<b>25 भाग, 12 अनुसूचियाँ</b>; मूल 395 अनुच्छेद, 22 भाग, 8 अनुसूचियाँ','*'),
('राष्ट्रपति का वेतन','<b>₹5 लाख</b> प्रति माह (दूसरी अनुसूची)','*'),
('107वाँ संशोधन, 2026','<b>12 दिसंबर 2026</b> से लागू; अधिकतम सीटें: लोकसभा 550 से <b>850</b>, विधानसभा 500 से <b>650</b>','*'),
('106वाँ संशोधन (महिला आरक्षण)','<b>16 अप्रैल 2026</b> से लागू; आरक्षण अगले परिसीमन के बाद मिलेगा','*'),
('केरल का नया नाम','<b>केरलम</b>, 25 अगस्त 2026 से (पहली और चौथी अनुसूची)','*'),
('130वाँ संशोधन विधेयक, 2025','<b>विधेयक है, क़ानून नहीं</b>: 30 दिन हिरासत में रहे PM, CM या मंत्री का पद जाएगा; संयुक्त समिति के पास','*'),
('राष्ट्रपति पर महाभियोग','आधार केवल <b>संविधान का उल्लंघन</b> (अनु. 61); किसी भी सदन में शुरू','*'),
('अनु. 361','राष्ट्रपति और राज्यपाल पर पद पर रहते <b>आपराधिक मुक़दमा नहीं</b>','*'),
('नागरिकता के अनुच्छेद','<b>अनु. 5–11</b>; इनमें <b>5 से 9</b> बाक़ी संविधान से पहले, 26 नवंबर 1949 को ही लागू (अनु. 394)','*'),
('भाषा के आधार पर पहला राज्य','<b>आंध्र</b>, 1 अक्टूबर 1953 (तेलुगु)','*'),
('उ.प्र. लोक सेवा आयोग','<b>प्रयागराज</b>, 1 अप्रैल 1937 (अनु. 315)','*'),
('समवर्ती सूची का स्रोत','<b>ऑस्ट्रेलिया</b> (दोनों सदनों की संयुक्त बैठक भी)','*')]

# ---------- English: same rows, same order, same tags ----------
EA=[('Appointment of the Prime Minister','By the President, <b>Art. 75(1)</b>; usually the leader of the majority party in the Lok Sabha'),
('Protection on arrest and detention','<b>Art. 22</b>: told the grounds, lawyer of choice, before the nearest magistrate within <b>24 hours</b>'),
('Appointment of the Chief Election Commissioner','By the <b>President</b>; the President also removes Election Commissioners'),
('Salaries of the President, Governors, judges','<b>Second Schedule</b>'),
('“Fraternity” in the Preamble','Assures the <b>dignity of the individual</b> and the <b>unity and integrity of the Nation</b>'),
('Seats of states in the Rajya Sabha','<b>Fourth Schedule</b>, based on population'),
('Minimum age of a Governor','<b>35 years</b> (Art. 157)'),
('Constitution Day','<b>26 November</b>: Constitution adopted on this day in 1949; Constitution Day since 2015'),
('Special status of Jammu and Kashmir','<b>Art. 370</b>; ended in August 2019, upheld by the Supreme Court on 11 December 2023'),
('Anglo-Indian in the Legislative Assembly','<b>Art. 333</b>: the Governor could nominate one member; ended in January 2020 (104th Amendment)'),
('Power to make laws on citizenship','<b>Art. 11</b>: Parliament (Citizenship Act, 1955)'),
('Part IX-B','<b>Co-operative societies</b> (97th Amendment, 2011)'),
('Highest GST rate','<b>40%</b> (luxury and harmful goods), from 22 September 2025; main rates 5% and 18%'),
('State that passed a UCC Bill in 2026','<b>Gujarat</b> (second state): Assembly passed it on 24 March 2026, President’s assent on 17 September 2026 (start date to be notified separately). First state: Uttarakhand (in force from 27 January 2025)')]
EB1=[('First meeting of the Constituent Assembly','<b>9 December 1946</b>; temporary chairman Dr. Sachchidananda Sinha'),
('Constitution came into force','<b>26 January 1950</b> (26 January 1930 was Purna Swaraj Day)'),
('Amendment of the Preamble','Only once: <b>42nd (1976)</b>, added “socialist, secular, integrity”'),
('“Heart and soul of the Constitution”','<b>Art. 32</b> (constitutional remedies), said Dr. Ambedkar'),
('Fundamental Rights, judicial review','From the <b>USA</b>'),
('Federation with a strong Centre','From <b>Canada</b> (residuary power with the Centre too)'),
('Liberty, equality, fraternity','From the <b>French Revolution</b> (France)'),
('Montagu-Chelmsford Reforms','<b>Government of India Act, 1919</b>: President and Deputy President at the Centre; Public Service Commission (1926)'),
('Federal Court','Set up in <b>1937</b> (Government of India Act, 1935; its Instrument of Instructions became the Directive Principles)'),
('Ninth Schedule','<b>First Amendment, 1951</b>; it also added Arts. 31A and 31B'),
('Tenth Schedule','<b>Anti-defection</b> (52nd Amendment, 1985); decided by the presiding officer of the House'),
('Eleventh Schedule','<b>Panchayats, 29 subjects</b> (such as minor forest produce), 73rd Amendment'),
('Twelfth Schedule','<b>Municipalities, 18 subjects</b>, 74th Amendment')]
EB2=[('Fundamental Rights','<b>Part III</b>, Arts. 12–35'),
('Art. 14','<b>Equality before law</b> (from Britain)'),
('Art. 17','<b>Abolition of untouchability</b>'),
('Art. 19','Six freedoms, for <b>citizens only</b>: speech and expression, assembly 19(1)(b), residence anywhere and others'),
('Art. 20','No <b>double punishment</b> 20(2); no one can be forced to be a witness against himself 20(3)'),
('Art. 21','Life and personal liberty; includes the <b>right to sleep</b>'),
('Art. 21A','Free and compulsory education for <b>6–14 years</b> (86th Amendment, 2002)'),
('Arts. 23–24','Right <b>against exploitation</b>; no child below 14 in a factory or mine'),
('Art. 25','Freedom of <b>conscience</b>; right to profess, practise and <b>propagate</b> religion'),
('Art. 30','Right of <b>minorities</b> to set up and run educational institutions'),
('Art. 33','Limits on the rights of armed forces and police: <b>Parliament only</b>'),
('Art. 226','Writs of the <b>High Court</b>'),
('Art. 300A','<b>Right to property</b>: now only a legal right (44th, 1978)'),
('Art. 39A','Equal justice and <b>free legal aid</b>'),
('Art. 39(d)','<b>Equal pay for equal work</b> (Equal Remuneration Act, 1976)'),
('Art. 42','Just conditions of work and <b>maternity relief</b>'),
('Art. 45','<b>Early childhood care</b> and education up to 6 years (changed by the 86th Amendment)'),
('Art. 48A','Protection of the <b>environment</b>, forests and wildlife (42nd Amendment). The same amendment moved forests and wildlife from the State List to the <b>Concurrent List</b>'),
('Art. 51','<b>International peace</b> and security (Part IV, Directive Principles)'),
('Fundamental Duties','Added in <b>1976</b> by the 42nd Amendment, Art. 51A')]
EB3=[('Supreme Commander of the armed forces','<b>President</b>'),
('Vacancy in the office of President','New President within <b>6 months</b> (Art. 62)'),
('President resigns to','The <b>Vice President</b>'),
('Removal of the Vice President','Starts <b>only in the Rajya Sabha</b>'),
('Ordinance (Art. 123)','Must be approved within <b>6 weeks</b> of Parliament meeting again'),
('First Prime Minister','<b>Jawaharlal Nehru</b> (1947 to 1964)'),
('Attorney General','<b>Art. 76</b>: highest law officer of the country; the President appoints him and fixes his pay'),
('Advocate General','<b>Art. 165</b>; legal adviser to the state government; appointed and removed by the Governor; may speak in the Legislature (Art. 177)'),
('Council of Ministers (state) responsible to','The <b>Legislative Assembly</b> (Art. 164)'),
('Size of the Council of Ministers','At most <b>15%</b> of the House (91st Amendment)'),
('First Governor of UP','<b>Sarojini Naidu</b> (1947–1949), the first woman Governor in India'),
('Term of the Lok Sabha','<b>5 years</b> (Art. 83); a Rajya Sabha member 6 years'),
('Minimum age of a Lok Sabha member','<b>25 years</b> (Rajya Sabha 30)'),
('Quorum of the Lok Sabha','One-tenth: <b>55 members</b> (Rajya Sabha 25)'),
('Money Bill','Introduced only in the <b>Lok Sabha</b> (Art. 109); the Rajya Sabha returns it within 14 days'),
('Creating or abolishing a Legislative Council','<b>Parliament</b> (Art. 169)'),
('UP Legislative Assembly','<b>403</b> elected seats; earlier <b>1</b> Anglo-Indian was nominated'),
('NITI Aayog','<b>2015</b>; chairman is the Prime Minister')]
EB4=[('Final interpreter of the Constitution','<b>Supreme Court</b>'),
('First High Court','<b>Calcutta</b>, 1862'),
('Allahabad High Court','<b>Fourth</b> High Court: set up at Agra in 1866, moved to Allahabad in 1869'),
('Art. 235','Control of the <b>High Court</b> over subordinate courts'),
('Election petition of an MP or MLA','In the <b>High Court</b>'),
('First PIL case','<b>Hussainara Khatoon</b> (1979): speedy trial, free legal aid'),
('Kesavananda Bharati (1973)','Parliament can amend the Constitution but not its <b>basic structure</b>; the Preamble is part of the Constitution'),
('Aruna Shanbaug (2011)','<b>Passive euthanasia</b>'),
('Shreya Singhal (2015)','<b>Section 66A</b> of the IT Act struck down'),
('K. S. Puttaswamy (2017)','<b>Right to privacy</b>, Art. 21'),
('National Green Tribunal (NGT)','<b>2010</b>; appeals against orders of a State Pollution Control Board go here')]
EB5=[('73rd Amendment (1992)','<b>Panchayats</b>: Part IX, one-third of seats for women'),
('74th Amendment (1992)','<b>Municipalities</b>: Part IX-A (18 Articles); in force from 1 June 1993'),
('Gram Sabha','<b>Art. 243A</b>'),
('Panchayat elections','<b>Art. 243K</b>: State Election Commission; the Governor appoints the Commissioner'),
('97th Amendment (2011)','<b>Co-operative societies</b>: right to form them Art. 19(1)(c), promotion Art. 43B, Part IX-B; a State List subject'),
('Residuary power','<b>Parliament</b> (Art. 248); idea from Canada'),
('Police','<b>State List</b>'),
('Finance Commission','<b>Art. 280</b>; set up by the President'),
('GST Council','<b>Art. 279A</b>; the Centre has one-third of the votes'),
('National Emergency','<b>Art. 352</b>; declared by the President; first in 1962'),
('President’s Rule','<b>Art. 356</b>; 6 months at a time; the Governor runs the state'),
('Financial Emergency','<b>Art. 360</b>; approved by Parliament within 2 months; never imposed so far'),
('All India Services','Part XIV; only <b>three</b>: IAS, IPS, Indian Forest Service (not the Indian Revenue Service)'),
('Election Commission','<b>Art. 324</b>; holds elections to the offices of President and Vice President, Parliament and Assemblies'),
('Adult suffrage','<b>Art. 326</b>; voting age from 21 to 18 (61st, 1988)'),
('UPSC chairman and members','Both appointed and removed by the <b>President</b>'),
('Central Vigilance Commission','On the advice of the <b>K. Santhanam Committee</b> (1964); the President appoints the Commissioner'),
('Uttarakhand','<b>27th</b> state, 9 November 2000, from <b>13 districts</b> of UP'),
('United Provinces to Uttar Pradesh','<b>24 January 1950</b>')]
EC=[('Part IV','<b>Directive Principles</b>, Arts. 36–51; idea from Ireland'),
('New state, boundary or name','<b>Art. 3</b>: Parliament, by an ordinary law'),
('Pardon','President, <b>Art. 72</b>; Governor, Art. 161'),
('Dissolving the Lok Sabha','<b>President</b> (Art. 85), on the Prime Minister’s advice'),
('Handwritten copy','English calligraphy by <b>Prem Behari Narain Raizada</b>; 284 signatures on 24 January 1950, 15 of them women'),
('Constitution today','<b>25 Parts, 12 Schedules</b>; originally 395 Articles, 22 Parts, 8 Schedules'),
('President’s salary','<b>₹5 lakh</b> a month (Second Schedule)'),
('107th Amendment, 2026','In force from <b>12 December 2026</b>; maximum seats: Lok Sabha 550 to <b>850</b>, Assembly 500 to <b>650</b>'),
('106th Amendment (women’s reservation)','In force from <b>16 April 2026</b>; the reservation starts after the next delimitation'),
('New name of Kerala','<b>Keralam</b>, from 25 August 2026 (First and Fourth Schedules)'),
('130th Amendment Bill, 2025','<b>A Bill, not a law</b>: a PM, CM or minister held in custody for 30 days would lose office; with a Joint Committee'),
('Impeachment of the President','Only ground: <b>violation of the Constitution</b> (Art. 61); starts in either House'),
('Art. 361','<b>No criminal case</b> against the President or a Governor while in office'),
('Articles on citizenship','<b>Arts. 5–11</b>; of these <b>5 to 9</b> came into force on 26 November 1949, before the rest (Art. 394)'),
('First state based on language','<b>Andhra</b>, 1 October 1953 (Telugu)'),
('UP Public Service Commission','<b>Prayagraj</b>, 1 April 1937 (Art. 315)'),
('Source of the Concurrent List','<b>Australia</b> (also the joint sitting of both Houses)')]
def RE(D,E):
    assert len(D)==len(E); o=[]
    for (a,b,r),(x,y) in zip(D,E): o.append([x,y,'<span class="tg l">Likely</span>' if r=='*' else plain(_t(r,'en',x),'en')])
    return o
def english():
    G=['Topic','In one line','PYQ']
    b='<p class="lg"><span class="tg c">8 Jun 26 S1</span> a Constable 2026 paper · <span class="tg a">Asked</span> in another UP Police paper · <b class="n">×2</b> = asked 2 times.</p>'
    b+=lib.box('key','How to use this chapter','First the <b>green Part A</b>: really asked in the Constable papers of June 2026. Then <b>Part B</b>: asked in other UP Police papers (orange), which can come in Constable too. Last the <b>purple Part C</b>: likely. Every fact is from our 12 corrected Constitution chapters.')
    b+='<div class="part">A. Asked in Constable, June 2026</div>'+T(G,RE(A,EA))
    b+=lib.box('trick','Trick: Schedules in one word each','<b>2</b> salaries · <b>4</b> Rajya Sabha seats · <b>9</b> First Amendment · <b>10</b> defection · <b>11</b> Panchayats (29) · <b>12</b> Municipalities (18). Remember: <b>from 11 to 12, subjects fall from 29 to 18</b>.')
    b+='<div class="part">B. Asked in other UP Police papers</div>'
    for h,d,e in (('1. Making, sources, Preamble, Schedules',B1,EB1),('2. Fundamental Rights, Directive Principles, Duties',B2,EB2),('3. President, Prime Minister, Governor, Parliament',B3,EB3),('4. Courts and cases',B4,EB4),('5. Panchayats, Centre and states, Emergency, commissions, UP',B5,EB5)): b+=f'<h3>{h}</h3>'+T(G,RE(d,e))
    b+='<div class="part">C. Likely</div>'+T(G,RE(C,EC))
    b+=lib.box('trap','Trap','The 24-hour rule of <b>Art. 22</b> does not apply to <b>preventive detention</b>. · Removal of the Vice President starts <b>only in the Rajya Sabha</b>, but impeachment of the President starts in <b>either House</b>. · In GST, <b>40%</b> is the rate for luxury and harmful goods; the main rates are only 5% and 18%.')
    return page('UP Police Constable: Constitution One-Liners','First asked in Constable, then asked in other UP Police papers, then likely','Basic Law and Constitution · with the facts asked in the June 2026 Constable papers',b,'en',tight=True)

b='<p class="lg"><span class="tg c">8 जून 26 S1</span> कांस्टेबल 2026 का पेपर · <span class="tg a">पूछा गया</span> UP पुलिस के दूसरे पेपर में · <b class="n">×2</b> = 2 बार पूछा गया।</p>'
b+=lib.box('key','यह शीट कैसे पढ़ें','पहले <b>हरा भाग A</b>: जून 2026 के कांस्टेबल पेपरों में सच में पूछे गए। फिर <b>भाग B</b>: UP पुलिस के दूसरे पेपरों में पूछे गए (नारंगी), जो कांस्टेबल में भी आ सकते हैं। अंत में <b>बैंगनी भाग C</b>: संभावित। हर तथ्य हमारे 12 संशोधित संविधान अध्यायों से है।')
b+='<div class="part">A. कांस्टेबल जून 2026 में पूछे गए</div>'+T(H,R(A))
b+=lib.box('trick','ट्रिक: अनुसूचियाँ, एक-एक शब्द में','<b>2</b> वेतन · <b>4</b> राज्यसभा की सीटें · <b>9</b> पहला संशोधन · <b>10</b> दल-बदल · <b>11</b> पंचायत (29) · <b>12</b> नगरपालिका (18)। याद रखें: <b>11 से 12 जाते-जाते विषय 29 से 18</b>।')
b+='<div class="part">B. UP पुलिस के दूसरे पेपरों में पूछे गए</div>'
b+='<h3>1. निर्माण, स्रोत, प्रस्तावना, अनुसूचियाँ</h3>'+T(H,R(B1))
b+='<h3>2. मौलिक अधिकार, नीति निदेशक तत्व, कर्तव्य</h3>'+T(H,R(B2))
b+='<h3>3. राष्ट्रपति, प्रधानमंत्री, राज्यपाल, संसद</h3>'+T(H,R(B3))
b+='<h3>4. न्यायपालिका और मुक़दमे</h3>'+T(H,R(B4))
b+='<h3>5. पंचायत, केंद्र-राज्य, आपातकाल, आयोग, उ.प्र.</h3>'+T(H,R(B5))
b+='<div class="part">C. संभावित</div>'+T(H,R(C))
b+=lib.box('trap','यहाँ ग़लती होती है','<b>अनु. 22</b> का 24 घंटे का नियम <b>निवारक निरोध</b> पर लागू नहीं। · उपराष्ट्रपति को हटाने की शुरुआत <b>केवल राज्यसभा</b> से, पर राष्ट्रपति पर महाभियोग <b>किसी भी सदन</b> से। · GST में <b>40%</b> विलासिता और हानिकारक वस्तुओं की दर है, मुख्य दरें केवल 5% और 18%।')
html=page('UP पुलिस कांस्टेबल: संविधान वन-लाइनर','पहले कांस्टेबल में पूछे गए, फिर UP पुलिस के दूसरे पेपरों में पूछे गए, फिर संभावित','मूल विधि और संविधान · कांस्टेबल जून 2026 के पेपरों में पूछे गए तथ्यों के साथ',b,'hi',tight=True)
pdf('UP-Police-Constable-Constitution-One-Liners-HI',html)
pdf('UP-Police-Constable-Constitution-One-Liners-EN',english())
seen=set()
for c,r,d in LOG:
    if (c,r) not in seen: seen.add((c,r)); print(c[:40],'#',r,'#',d[0][:70],'#',d[1][:40])
