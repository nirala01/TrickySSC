# Sheet: Mental Aptitude 2 - Communal Harmony, Sensitivity towards Minorities and the Underprivileged, Gender Sensitivity.
# UP Police SI and Constable. English and Hindi. Made 21 Dec 2026 from the official Mental Aptitude topic list. Builder: lawsheet.py.
# Checked: NFCH (19 Feb 1992, under MHA), Qaumi Ekta Week 19-25 Nov with its seven days, Flag Day 25 Nov (PIB); Mission Shakti 17 Oct 2020.
# BNS / BNSS numbers match si_bns_offences.py, si_women_laws.py. Not re-checked: Elderline 14567, 20% women in UP Police recruitment (as known).
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lawsheet as W

CH=[
('Meaning|अर्थ','People of all religions living together in peace and respect. India is a <b>secular</b> State: it has no religion of its own and treats all equally|सभी धर्मों के लोगों का शांति और सम्मान से साथ रहना। भारत <b>पंथनिरपेक्ष</b> राज्य है: उसका अपना कोई धर्म नहीं, सबसे समान व्यवहार','*'),
('In the Constitution|संविधान में','“Secular” added to the Preamble by the <b>42nd Amendment, 1976</b>. <b>Art. 15</b>: no discrimination on religion. <b>Art. 25 to 28</b>: freedom of religion|प्रस्तावना में “पंथनिरपेक्ष” <b>42वें संशोधन, 1976</b> से जुड़ा। <b>अनु. 15</b>: धर्म के आधार पर भेदभाव नहीं। <b>अनु. 25 से 28</b>: धर्म की स्वतंत्रता','*'),
('Duty of every citizen|हर नागरिक का कर्तव्य','<b>Art. 51A(e)</b>: promote <b>harmony and the spirit of common brotherhood</b> among all the people of India|<b>अनु. 51A(e)</b>: भारत के सभी लोगों में <b>समरसता और समान भ्रातृत्व</b> की भावना बढ़ाना','17 Nov S2 Q146'),
('National Foundation for Communal Harmony|राष्ट्रीय सांप्रदायिक सद्भाव प्रतिष्ठान','Set up in <b>1992</b>, an autonomous body under the <b>Ministry of Home Affairs</b>; helps children orphaned in communal, caste or terrorist violence|<b>1992</b> में स्थापित, <b>गृह मंत्रालय</b> के अधीन स्वायत्त संस्था; सांप्रदायिक, जातीय या आतंकी हिंसा में अनाथ हुए बच्चों की सहायता','12 Nov S2 Q139'),
('Communal Harmony Campaign Week|सांप्रदायिक सद्भाव अभियान सप्ताह','<b>19 to 25 November</b>, with <b>Qaumi Ekta Week</b>. 19 Nov is <b>National Integration Day</b>; 25 Nov is <b>Communal Harmony Flag Day</b>|<b>19 से 25 नवंबर</b>, <b>क़ौमी एकता सप्ताह</b> के साथ। 19 नवंबर <b>राष्ट्रीय एकता दिवस</b>; 25 नवंबर <b>सांप्रदायिक सद्भाव झंडा दिवस</b>','15 Nov S1 Q139'),
('Other days|अन्य दिवस','<b>Sadbhavana Diwas</b> 20 August; <b>Rashtriya Ekta Diwas</b> (National Unity Day) 31 October, birthday of Sardar Patel|<b>सद्भावना दिवस</b> 20 अगस्त; <b>राष्ट्रीय एकता दिवस</b> (नेशनल यूनिटी डे) 31 अक्टूबर, सरदार पटेल की जयंती','*'),
('National Integration Council|राष्ट्रीय एकता परिषद','<b>1962</b>; the Prime Minister chairs it|<b>1962</b>; अध्यक्ष प्रधानमंत्री','16 Nov S2 Q51'),
('Laws against communal hatred|सांप्रदायिक घृणा के विरुद्ध क़ानून','<b>BNS 196</b> (IPC 153A): promoting enmity between groups, up to <b>3 years</b>, in a place of worship up to <b>5</b>. <b>BNS 299</b> (IPC 295A): insulting religious feelings on purpose. <b>BNS 298</b> (IPC 295): damaging a place of worship|<b>BNS 196</b> (IPC 153A): समूहों में शत्रुता बढ़ाना, <b>3 वर्ष</b> तक, पूजा स्थल में <b>5</b> तक। <b>BNS 299</b> (IPC 295A): जानबूझकर धार्मिक भावना का अपमान। <b>BNS 298</b> (IPC 295): पूजा स्थल को क्षति','*'),
('Riot control force|दंगा नियंत्रण बल','<b>Rapid Action Force (RAF)</b>, a part of the <b>CRPF</b>, raised in <b>1992</b>|<b>द्रुत कार्य बल (RAF)</b>, <b>CRPF</b> का भाग, <b>1992</b> में गठित','*'),
('What the police must do|पुलिस को क्या करना है','Stay <b>neutral</b>. Reach fast. Stop <b>rumours</b>, on social media too. Call the <b>peace committee</b> of both sides. Protect every place of worship. Arrest by act, never by religion|<b>निष्पक्ष</b> रहें। तुरंत पहुँचें। <b>अफ़वाह</b> रोकें, सोशल मीडिया पर भी। दोनों पक्षों की <b>शांति समिति</b> बुलाएँ। हर पूजा स्थल की रक्षा। गिरफ़्तारी कृत्य देखकर, धर्म देखकर नहीं','*'),
]
MN=[
('Notified minorities|अधिसूचित अल्पसंख्यक','<b>Six</b>: Muslims, Christians, Sikhs, Buddhists, Parsis (1993) and <b>Jains (2014)</b>, notified under the <b>National Commission for Minorities Act, 1992</b>|<b>छह</b>: मुस्लिम, ईसाई, सिख, बौद्ध, पारसी (1993) और <b>जैन (2014)</b>, <b>राष्ट्रीय अल्पसंख्यक आयोग अधिनियम, 1992</b> के अंतर्गत अधिसूचित','20 Nov S3 Q151,20 Nov S3 Q155'),
('Share in population|जनसंख्या में भाग','<b>19.3%</b> (Census 2011)|<b>19.3%</b> (जनगणना 2011)','01 Dec S1 Q137'),
('Their rights|उनके अधिकार','<b>Art. 29</b>: protect language, script and culture. <b>Art. 30</b>: set up and run their own <b>educational institutions</b>|<b>अनु. 29</b>: भाषा, लिपि और संस्कृति की रक्षा। <b>अनु. 30</b>: अपनी <b>शिक्षण संस्थाएँ</b> स्थापित करना और चलाना','16 Nov S2 Q76,17 Nov S3 Q56,20 Nov S2 Q128'),
('Minorities Rights Day|अल्पसंख्यक अधिकार दिवस','<b>18 December</b>. Ministry of Minority Affairs: <b>2006</b>|<b>18 दिसंबर</b>। अल्पसंख्यक कार्य मंत्रालय: <b>2006</b>','*'),
('Untouchability|अस्पृश्यता','Abolished by <b>Art. 17</b>. <b>Protection of Civil Rights Act, 1955</b>; <b>SC and ST (Prevention of Atrocities) Act, 1989</b>|<b>अनु. 17</b> से समाप्त। <b>सिविल अधिकार संरक्षण अधिनियम, 1955</b>; <b>SC और ST (अत्याचार निवारण) अधिनियम, 1989</b>','14 Mar S2 Q52,15 Nov S1 Q128'),
('Weaker sections|कमज़ोर वर्ग','<b>Art. 46</b>: the State must promote the education and economic interests of SCs, STs and weaker sections. Commissions: <b>Art. 338</b> (SC), <b>338A</b> (ST), <b>338B</b> (Backward Classes)|<b>अनु. 46</b>: राज्य SC, ST और कमज़ोर वर्गों की शिक्षा और आर्थिक हितों को बढ़ाए। आयोग: <b>अनु. 338</b> (SC), <b>338A</b> (ST), <b>338B</b> (पिछड़ा वर्ग)','*'),
('Children|बच्चे','Childline <b>1098</b>; <b>POCSO Act, 2012</b>; <b>Juvenile Justice Act, 2015</b>. A child is never kept in a police lock-up|चाइल्डलाइन <b>1098</b>; <b>POCSO अधिनियम, 2012</b>; <b>किशोर न्याय अधिनियम, 2015</b>। बच्चे को कभी पुलिस हवालात में नहीं रखा जाता','*'),
('Old and disabled persons|वृद्ध और दिव्यांग','<b>Senior Citizens Act, 2007</b>; Elderline <b>14567</b>. <b>Rights of Persons with Disabilities Act, 2016</b>: 21 kinds of disability|<b>वरिष्ठ नागरिक अधिनियम, 2007</b>; एल्डरलाइन <b>14567</b>। <b>दिव्यांगजन अधिकार अधिनियम, 2016</b>: 21 प्रकार की दिव्यांगता','*'),
('What the police must do|पुलिस को क्या करना है','Listen first. Speak with <b>respect</b>, never by caste or community name. Write the complaint at once. Give extra care to those who cannot speak for themselves|पहले सुनें। <b>सम्मान</b> से बात करें, जाति या समुदाय के नाम से कभी नहीं। शिकायत तुरंत लिखें। जो अपनी बात नहीं रख सकते उनका विशेष ध्यान','*'),
]
GS=[
('Meaning|अर्थ','<b>Sex</b> is by birth; <b>gender</b> is the role society gives. Gender sensitivity means equal respect and no fixed ideas about what women or men can do|<b>लिंग (सेक्स)</b> जन्म से; <b>जेंडर</b> समाज की दी हुई भूमिका। जेंडर संवेदनशीलता: समान सम्मान, और यह धारणा नहीं कि महिला या पुरुष क्या कर सकते हैं','*'),
('In the Constitution|संविधान में','<b>Art. 14, 15, 16</b>: equality. <b>Art. 15(3)</b>: special provisions for <b>women and children</b>. <b>Art. 39(d)</b>: equal pay. <b>Art. 42</b>: maternity relief. <b>Art. 51A(e)</b>: give up practices insulting to women|<b>अनु. 14, 15, 16</b>: समता। <b>अनु. 15(3)</b>: <b>महिलाओं और बच्चों</b> के लिए विशेष उपबंध। <b>अनु. 39(d)</b>: समान वेतन। <b>अनु. 42</b>: प्रसूति सहायता। <b>अनु. 51A(e)</b>: महिलाओं के सम्मान के विरुद्ध प्रथाओं का त्याग','02 Dec S1 Q160'),
('Seats for women|महिलाओं के लिए सीटें','Panchayats: one-third, <b>Art. 243D</b> (<b>73rd Amendment</b>). Lok Sabha and Assemblies: one-third by the <b>106th Amendment, 2023</b>|पंचायत: एक-तिहाई, <b>अनु. 243D</b> (<b>73वाँ संशोधन</b>)। लोक सभा और विधान सभा: एक-तिहाई, <b>106वाँ संशोधन, 2023</b>','14 Nov S2 Q137,12 Nov S3 Q131'),
('Dowry|दहेज','<b>Dowry Prohibition Act, 1961</b>. <b>Dowry death</b>: within <b>7 years</b> of marriage, <b>BNS 80</b> (IPC 304B). Cruelty by husband or relatives: <b>BNS 85</b> (IPC 498A)|<b>दहेज प्रतिषेध अधिनियम, 1961</b>। <b>दहेज मृत्यु</b>: विवाह के <b>7 वर्ष</b> के भीतर, <b>BNS 80</b> (IPC 304B)। पति या संबंधियों द्वारा क्रूरता: <b>BNS 85</b> (IPC 498A)','13 Nov S1 Q155,17 Nov S2 Q148,13 Nov S1 Q60,20 Nov S2 Q124'),
('Other laws|अन्य क़ानून','<b>Domestic Violence Act, 2005</b>; <b>POSH Act, 2013</b> (after Vishaka, 1997); <b>PCPNDT Act, 1994</b> (no sex test before birth); triple talaq ended by the <b>Muslim Women Act, 2019</b>|<b>घरेलू हिंसा अधिनियम, 2005</b>; <b>POSH अधिनियम, 2013</b> (विशाखा, 1997 के बाद); <b>PCPNDT अधिनियम, 1994</b> (जन्म से पहले लिंग जाँच नहीं); तीन तलाक़ <b>मुस्लिम महिला अधिनियम, 2019</b> से समाप्त','17 Nov S1 Q139'),
('Third gender|तृतीय लिंग','Recognised by the Supreme Court in <b>2014</b> (NALSA case). <b>Transgender Persons (Protection of Rights) Act, 2019</b>|सर्वोच्च न्यायालय ने <b>2014</b> में मान्यता दी (NALSA वाद)। <b>उभयलिंगी व्यक्ति (अधिकारों का संरक्षण) अधिनियम, 2019</b>','20 Nov S1 Q137'),
('World level|विश्व स्तर','<b>CEDAW</b> (1979): the international bill of rights for women. UN Declaration on violence against women: <b>1993</b>. <b>Global Gender Gap Index</b>: World Economic Forum|<b>CEDAW</b> (1979): महिलाओं का अंतर्राष्ट्रीय अधिकार-पत्र। महिलाओं के विरुद्ध हिंसा पर UN घोषणा: <b>1993</b>। <b>ग्लोबल जेंडर गैप इंडेक्स</b>: विश्व आर्थिक मंच','15 Nov S3 Q122,16 Nov S1 Q150,12 Nov S3 Q64'),
('India|भारत','<b>National Commission for Women</b>: 1992. <b>National Policy for the Empowerment of Women</b>: <b>2001</b>|<b>राष्ट्रीय महिला आयोग</b>: 1992। <b>राष्ट्रीय महिला सशक्तीकरण नीति</b>: <b>2001</b>','14 Nov S2 Q148'),
('Rules for the police|पुलिस के लिए नियम','A woman is <b>not arrested after sunset and before sunrise</b> except with a Magistrate’s written leave, and only by a woman officer (BNSS 43). Her statement is written by a <b>woman officer</b>. The name of a rape victim is <b>never disclosed</b> (BNS 72)|महिला की गिरफ़्तारी <b>सूर्यास्त के बाद और सूर्योदय से पहले नहीं</b>, सिवाय मजिस्ट्रेट की लिखित अनुमति के, और केवल महिला अधिकारी द्वारा (BNSS 43)। उसका बयान <b>महिला अधिकारी</b> लिखती है। बलात्कार पीड़िता का नाम <b>कभी प्रकट नहीं</b> (BNS 72)','*'),
('UP steps|उ.प्र. के क़दम','<b>Mission Shakti</b> (17 October 2020); <b>1090</b> Women Power Line; <b>181</b>; women help desk in every police station; Anti-Romeo squads (2017); <b>20%</b> posts for women in police recruitment|<b>मिशन शक्ति</b> (17 अक्टूबर 2020); <b>1090</b> वीमेन पावर लाइन; <b>181</b>; हर थाने में महिला हेल्प डेस्क; एंटी-रोमियो दस्ते (2017); पुलिस भर्ती में महिलाओं के लिए <b>20%</b> पद','*'),
]
A=[
('National Foundation for Communal Harmony set up in|राष्ट्रीय सांप्रदायिक सद्भाव प्रतिष्ठान की स्थापना','<b>1992</b>|<b>1992</b>','12 Nov S2 Q139'),
('Communal Harmony Campaign Week|सांप्रदायिक सद्भाव अभियान सप्ताह','<b>19 to 25 November</b>|<b>19 से 25 नवंबर</b>','15 Nov S1 Q139'),
('Book “The Way to Communal Harmony”|पुस्तक “द वे टू कम्युनल हार्मनी”','<b>M.K. Gandhi</b>|<b>एम.के. गांधी</b>','16 Nov S1 Q135'),
('“Communal harmony is the basic building block of our country”|“सांप्रदायिक सद्भाव हमारे देश की बुनियाद है”','<b>Dr Manmohan Singh</b>|<b>डॉ. मनमोहन सिंह</b>','20 Nov S1 Q128'),
('“India is known for communal harmony, we work together, live together”|“भारत सांप्रदायिक सद्भाव के लिए जाना जाता है”','<b>Ratan Tata</b>|<b>रतन टाटा</b>','17 Nov S3 Q139'),
('Harmony and brotherhood is a duty under|समरसता और भ्रातृत्व किस अनुच्छेद का कर्तव्य','<b>Art. 51A</b>|<b>अनु. 51A</b>','17 Nov S2 Q146'),
('National Integration Council formed in|राष्ट्रीय एकता परिषद का गठन','<b>1962</b>|<b>1962</b>','16 Nov S2 Q51'),
('Minorities notified under; Jains added in|अल्पसंख्यक किस अधिनियम में अधिसूचित; जैन कब जुड़े','<b>NCM Act, 1992</b>; <b>2014</b>|<b>NCM अधिनियम, 1992</b>; <b>2014</b>','20 Nov S3 Q151,20 Nov S3 Q155'),
('Minority educational institutions; untouchability|अल्पसंख्यक शिक्षण संस्थाएँ; अस्पृश्यता','<b>Art. 30</b>; <b>Art. 17</b>|<b>अनु. 30</b>; <b>अनु. 17</b>','16 Nov S2 Q76,17 Nov S3 Q56,20 Nov S2 Q128,14 Mar S2 Q52,15 Nov S1 Q128'),
('Special provisions for women and children|महिलाओं और बच्चों के लिए विशेष उपबंध','<b>Art. 15(3)</b>|<b>अनु. 15(3)</b>','02 Dec S1 Q160'),
('Dowry Prohibition Act; dowry death within|दहेज प्रतिषेध अधिनियम; दहेज मृत्यु कितने वर्ष में','<b>1961</b>; <b>7 years</b>|<b>1961</b>; <b>7 वर्ष</b>','13 Nov S1 Q155,17 Nov S2 Q148,13 Nov S1 Q60'),
('Third gender recognised in|तृतीय लिंग को मान्यता','<b>2014</b>|<b>2014</b>','20 Nov S1 Q137'),
('Sex test before birth leads to|जन्म से पहले लिंग जाँच से क्या बढ़ा','<b>Natality inequality</b>|<b>जन्म (नैटैलिटी) असमानता</b>','16 Nov S1 Q157'),
('CEDAW is called|CEDAW को क्या कहते हैं','<b>International bill of rights for women</b>|<b>महिलाओं का अंतर्राष्ट्रीय अधिकार-पत्र</b>','15 Nov S3 Q122'),
('National Policy for the Empowerment of Women|राष्ट्रीय महिला सशक्तीकरण नीति','<b>2001</b>|<b>2001</b>','14 Nov S2 Q148'),
]
B=[
('Communal Harmony Flag Day|सांप्रदायिक सद्भाव झंडा दिवस','<b>25 November</b>|<b>25 नवंबर</b>','*'),
('Sadbhavana Diwas; Minorities Rights Day|सद्भावना दिवस; अल्पसंख्यक अधिकार दिवस','<b>20 August</b>; <b>18 December</b>|<b>20 अगस्त</b>; <b>18 दिसंबर</b>','*'),
('Promoting enmity between groups, in BNS|समूहों में शत्रुता बढ़ाना, BNS में','<b>Section 196</b>|<b>धारा 196</b>','*'),
('Mission Shakti of UP began on|उ.प्र. का मिशन शक्ति कब शुरू','<b>17 October 2020</b>|<b>17 अक्टूबर 2020</b>','*'),
('One-third seats for women in Lok Sabha by|लोक सभा में महिलाओं को एक-तिहाई सीटें','<b>106th Amendment, 2023</b>|<b>106वाँ संशोधन, 2023</b>','*'),
]
S=dict(
 title='Mental Aptitude 2: Communal Harmony, Minorities and the Weaker Sections, Gender Sensitivity|मानसिक अभिरुचि 2: सांप्रदायिक सद्भाव, अल्पसंख्यक और वंचित वर्ग, जेंडर संवेदनशीलता',
 line='UP Police SI and Constable · Mental Aptitude Test|UP पुलिस SI और कांस्टेबल · मानसिक अभिरुचि परीक्षा',
 how='These are 3 of the 14 official Mental Aptitude topics. <b>Part 1</b> gives the idea, the Articles and laws, the days and bodies, and what a policeman must do. <b>Part 2</b> lists the facts already asked, then the likely ones. As on <b>21 December 2026</b>.|ये मानसिक अभिरुचि के 14 आधिकारिक विषयों में से 3 हैं। <b>भाग 1</b> में विचार, अनुच्छेद और क़ानून, दिवस और संस्थाएँ, और पुलिसकर्मी को क्या करना है। <b>भाग 2</b> में पहले पूछे गए तथ्य, फिर संभावित। स्थिति <b>21 दिसंबर 2026</b> की।',
 parts1=[
  ('Communal Harmony|सांप्रदायिक सद्भाव',CH,['pt','rem'],'w3'),
  ('Minorities and the Weaker Sections|अल्पसंख्यक और वंचित वर्ग',MN,['pt','rem'],'w3'),
  ('Gender Sensitivity|जेंडर संवेदनशीलता',GS,['pt','rem'],'w3')],
 asked=[('Asked in SI papers|SI पेपरों में पूछे गए',A),('Likely next|संभावित',B)],
 trick=('Trick: 19 to 25|ट्रिक: 19 से 25','One week holds three answers: it starts on <b>19 November</b> (National Integration Day), it is the <b>Communal Harmony Campaign Week</b>, and it ends on <b>25 November</b> (Flag Day). Articles: <b>17</b> untouchability, <b>29 and 30</b> minorities, <b>15(3)</b> women and children.|एक सप्ताह में तीन उत्तर: शुरुआत <b>19 नवंबर</b> (राष्ट्रीय एकता दिवस), यही <b>सांप्रदायिक सद्भाव अभियान सप्ताह</b>, और समाप्ति <b>25 नवंबर</b> (झंडा दिवस)। अनुच्छेद: <b>17</b> अस्पृश्यता, <b>29 और 30</b> अल्पसंख्यक, <b>15(3)</b> महिलाएँ और बच्चे।'),
 trap=('Trap|सावधान','National <b>Integration</b> Day is <b>19 November</b>; National <b>Unity</b> Day is <b>31 October</b>. In Hindi both are called राष्ट्रीय एकता दिवस, so read the date. And the right option never takes a side: the police act on the <b>act</b>, not on religion, caste or gender.|National <b>Integration</b> Day <b>19 नवंबर</b> को; National <b>Unity</b> Day <b>31 अक्टूबर</b> को। हिंदी में दोनों “राष्ट्रीय एकता दिवस” कहलाते हैं, इसलिए तारीख़ देखें। और सही विकल्प कभी पक्ष नहीं लेता: पुलिस <b>कृत्य</b> पर कार्रवाई करती है, धर्म, जाति या जेंडर पर नहीं।'),
 constable=True)
W.make(S,'UP-Police-Mental-Aptitude-2-Communal-Harmony-Gender')
